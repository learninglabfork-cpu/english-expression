"""Fetch the English transcript (and TED's official zh-cn one, if it exists) for every
talk in data/latest_talks.json into talks/<slug>/data/.

Usage: python scripts/fetch_latest.py
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fetch_transcript import from_page  # noqa: E402

talks = json.loads(Path("data/latest_talks.json").read_text(encoding="utf-8"))
for t in talks:
    d = Path("talks") / t["slug"] / "data"
    d.mkdir(parents=True, exist_ok=True)
    en_p, zh_p = d / "transcript_en.json", d / "transcript_zh_official.json"
    if not en_p.exists():
        try:
            en = from_page(t["slug"], "en")
            en_p.write_text(json.dumps(en, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            print("EN FAIL", t["slug"], e)
            continue
    en = json.loads(en_p.read_text(encoding="utf-8"))
    if not zh_p.exists():
        try:
            zh = from_page(t["slug"], "zh-cn")
            if zh["language"] == "zh-cn" and zh["paragraphs"]:
                zh_p.write_text(json.dumps(zh, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as e:  # noqa: BLE001
            print("ZH check failed", t["slug"], e)
    words = sum(len(p.split()) for p in en["paragraphs"])
    print(f'{len(en["paragraphs"]):3d} paras {words:5d} words  zh={"yes" if zh_p.exists() else "no "}  {t["slug"][:60]}')
    time.sleep(0.5)
