"""Fetch the English transcript of a TED talk and save it as JSON paragraphs.

Usage:
    python scripts/fetch_transcript.py <talk-slug-or-url> [out.json]

TED transcript pages are Next.js pages: the transcript is embedded in the
<script id="__NEXT_DATA__"> JSON. If that fails, the public GraphQL endpoint
is tried as a fallback.
"""
import json
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup

UA = {"User-Agent": "Mozilla/5.0 (transcript-fetcher)"}


def slug_of(arg: str) -> str:
    m = re.search(r"ted\.com/talks/([^/?#]+)", arg)
    return m.group(1) if m else arg.strip("/")


def paragraphs_from_transcript(tr: dict) -> list[str]:
    paras = []
    for p in tr.get("paragraphs", []):
        text = " ".join(c["text"].strip() for c in p.get("cues", []))
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            paras.append(text)
    return paras


def find_key(obj, key):
    """Depth-first search for the first dict value under `key`."""
    if isinstance(obj, dict):
        if key in obj and obj[key]:
            return obj[key]
        for v in obj.values():
            r = find_key(v, key)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = find_key(v, key)
            if r is not None:
                return r
    return None


def from_page(slug: str, lang: str = "en") -> dict:
    url = f"https://www.ted.com/talks/{slug}/transcript?language={lang}"
    html = requests.get(url, headers=UA, timeout=30).text
    soup = BeautifulSoup(html, "html.parser")
    tag = soup.find("script", id="__NEXT_DATA__")
    data = json.loads(tag.string)
    td = find_key(data, "transcriptData") or {}
    if isinstance(td, str):  # sometimes double-encoded
        td = json.loads(td)
    tr = td.get("translation") or find_key(data, "translation") or {}
    got = ((tr.get("language") or {}).get("internalLanguageCode")) or lang
    translator = (tr.get("translator") or {}).get("name") if isinstance(tr.get("translator"), dict) else None
    video = find_key(data, "videoData") or {}
    if isinstance(video, str):
        video = json.loads(video)
    return {
        "title": video.get("title") or (soup.title.string if soup.title else slug),
        "speaker": video.get("presenterDisplayName", ""),
        "url": f"https://www.ted.com/talks/{slug}",
        "language": got,
        "translator": translator,
        "paragraphs": paragraphs_from_transcript(tr),
    }


def from_graphql(slug: str) -> dict:
    q = """query($id:ID!){ video(slug:$id){ title presenterDisplayName }
      translation(videoId:$id, language:"en"){ paragraphs{ cues{ text } } } }"""
    r = requests.post("https://www.ted.com/graphql",
                      json={"query": q, "variables": {"id": slug}},
                      headers={**UA, "Content-Type": "application/json"}, timeout=30)
    d = r.json()["data"]
    return {
        "title": d["video"]["title"],
        "speaker": d["video"]["presenterDisplayName"],
        "url": f"https://www.ted.com/talks/{slug}",
        "paragraphs": paragraphs_from_transcript(d["translation"]),
    }


def main():
    slug = slug_of(sys.argv[1])
    out = Path(sys.argv[2] if len(sys.argv) > 2 else "data/transcript_en.json")
    try:
        talk = from_page(slug)
        if not talk["paragraphs"]:
            raise ValueError("empty transcript")
    except Exception as e:  # noqa: BLE001
        print(f"page parse failed ({e}); trying GraphQL", file=sys.stderr)
        talk = from_graphql(slug)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(talk, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{talk['title']} — {len(talk['paragraphs'])} paragraphs -> {out}")


if __name__ == "__main__":
    main()
