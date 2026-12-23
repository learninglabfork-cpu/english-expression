"""Build site/index.html: a card grid of the latest TED talks.

Usage: python scripts/build_index.py
Reads data/latest_talks.json. A talk with a built page (site/talks/<slug>/index.html)
gets a card linking to it, using its first illustration as cover. A talk without a
transcript yet gets a Riso-printed placeholder cover and links to ted.com.
"""
import html
import json
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

SITE = ROOT / "site"
TALKS = json.loads((ROOT / "data/latest_talks.json").read_text(encoding="utf-8"))
COVER_INKS = ["BLUE", "PINK", "ORANGE", "GREEN"]


def placeholder_cover(t, i, dst):
    """A Riso card for a talk without a transcript: speaker, title, 'coming soon'."""
    import riso_kit as rk
    fig, ax = rk.canvas()
    col = getattr(rk, COVER_INKS[i % len(COVER_INKS)])
    ax.add_patch(rk.Circle((128, 52), 34, fc=col, ec=col))
    ax.add_patch(rk.Circle((150, 18), 16, fc=rk.YELLOW, ec=rk.YELLOW))
    ax.text(12, 74, t["presenterDisplayName"], fontsize=20, color=rk.INK, va="center")
    ax.text(12, 44, "\n".join(textwrap.wrap(t["title"], 26)[:4]), fontsize=31, color=rk.INK,
            va="center", linespacing=1.15)
    rk.box(ax, 12, 7, 74, 11, rk.INK, r=2)
    ax.text(49, 12.5, "Transcript coming soon · 文字稿即将上线", fontsize=14, color="white",
            ha="center", va="center")
    rk.save(fig, dst)


def card_data():
    cards = []
    for i, t in enumerate(TALKS):
        slug = t["slug"]
        page = SITE / "talks" / slug / "index.html"
        zh_p = ROOT / "talks" / slug / "data" / "transcript_zh.json"
        zh = json.loads(zh_p.read_text(encoding="utf-8")) if zh_p.exists() else {}
        ready = page.exists()
        if ready:
            for stale in (SITE / "covers").glob(f"{slug}*"):  # placeholder no longer needed
                stale.unlink()
            imgs = sorted((SITE / "talks" / slug / "images").glob("01_*.jpg")) or \
                sorted((SITE / "talks" / slug / "images").glob("*.jpg"))
            cover = imgs[0].relative_to(SITE).as_posix() if imgs else ""
            href = f"talks/{slug}/index.html"
        else:
            cov = SITE / "covers" / f"{slug}.jpg"
            if not cov.exists():
                placeholder_cover(t, i, cov)
            cover = cov.relative_to(SITE).as_posix()
            href = f"https://www.ted.com/talks/{slug}"
        note = zh.get("translator_note", "")
        official = "官方" in note and "非" not in note
        cards.append({
            "title": t["title"], "title_zh": zh.get("title", ""), "speaker": t["presenterDisplayName"],
            "date": t["publishedAt"][:10], "min": round(t["duration"] / 60),
            "event": t.get("videoContext") or "", "topics": t.get("topics", [])[:3],
            "ready": ready, "official": official, "href": href, "cover": cover,
        })
    return cards


PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TED 中英对照 · Latest talks</title>
<meta name="claude:search" content="A card library of the newest TED talks, each opening a bilingual English and Chinese study page with Risograph-style illustrations. Cards show the cover print, English and Chinese titles, speaker, date and length. Filter by status or search by title, speaker or topic. Like a bookshop shelf of parallel-text readers.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f3ede0,#16171b);--paper:light-dark(#fffaf0,#212228);--ink:light-dark(#2a2828,#eeeae2);
--muted:light-dark(#5d5a55,#a5a29b);--blue:light-dark(#0078bf,#4aa8e8);--pink:#ff48b0;--yellow:#ffe800;--rule:light-dark(#ddd4c2,#33343a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Archivo,"PingFang SC","Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;overflow-x:clip}
header{background:var(--blue);color:#fff}
.hero{max-width:1240px;margin:0 auto;padding:48px 20px 40px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:32px;align-items:center}
h1{font-size:clamp(34px,5.4vw,56px);line-height:1.05;margin:0 0 14px;font-weight:800}
h1 span{display:block;color:var(--yellow)}
.hero p{margin:0;max-width:60ch;font-size:17px;opacity:.95}
.stats{display:flex;gap:28px;margin-top:22px;flex-wrap:wrap}
.stats b{display:block;font-size:34px;line-height:1;font-weight:800;color:var(--yellow)}
.stats small{font-size:13px}
.top{background:var(--ink);color:var(--bg)}
.top .in{max-width:1240px;margin:0 auto;padding:0 20px;display:flex;gap:4px;flex-wrap:wrap}
.top a{color:inherit;text-decoration:none;padding:12px 14px;font-size:14px;font-weight:600;border-bottom:3px solid transparent}
.top a[aria-current=page]{border-bottom-color:var(--yellow)}
.hero img{width:100%;border-radius:6px;display:block;box-shadow:8px 8px 0 var(--pink)}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--rule)}
.bar .in{max-width:1240px;margin:0 auto;padding:12px 20px;display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.bar button{font:inherit;font-size:15px;border:2px solid var(--ink);background:transparent;color:var(--ink);border-radius:999px;padding:8px 16px;min-height:44px;cursor:pointer}
.bar button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.bar input{font:inherit;font-size:16px;flex:1 1 220px;min-height:44px;padding:8px 14px;border:2px solid var(--ink);border-radius:999px;background:var(--paper);color:var(--ink)}
:focus-visible{outline:3px solid var(--pink);outline-offset:2px}
main{max-width:1240px;margin:0 auto;padding:28px 20px 64px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:22px}
.card{display:flex;flex-direction:column;background:var(--paper);border:2px solid var(--ink);border-radius:8px;overflow:hidden;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translate(-3px,-3px);box-shadow:6px 6px 0 var(--blue)}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;border-bottom:2px solid var(--ink);background:#f3ede0}
.body{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.meta{font-size:13px;color:var(--muted)}
.card h2{font-size:19px;line-height:1.25;margin:0;font-weight:800}
.zh{font-size:15px;color:var(--blue)}
.who{font-size:14px;font-weight:600}
.tags{display:flex;gap:6px;flex-wrap:wrap;margin-top:auto;padding-top:8px}
.tags span{font-size:13px;border:1px solid var(--rule);border-radius:999px;padding:2px 10px;color:var(--muted)}
.tags .st{border-color:var(--ink);color:var(--ink);font-weight:600}
.tags .st.ok{background:var(--yellow);border-color:var(--yellow);color:#2a2828}
.card.soon{opacity:.8}
.empty{padding:40px;text-align:center;color:var(--muted)}
footer{max-width:1240px;margin:0 auto;padding:0 20px 48px;font-size:13px;color:var(--muted)}
@media(max-width:760px){.hero{grid-template-columns:1fr}.hero img{max-width:460px}}
@media(prefers-reduced-motion:reduce){.card{transition:none}.card:hover{transform:none}}
</style>
</head>
<body>
<nav class="top" aria-label="Site"><div class="in">
  <a href="index.html" aria-current="page">TED 中英对照</a>
  <a href="work/index.html">Work English · 职场英语</a>
  <a href="news/index.html">Hot Topics · 时事热点</a>
</div></nav>
<header><div class="hero">
  <div>
    <h1>Read TED in two languages<span>TED 中英对照精读</span></h1>
    <p>The newest TED talks, each as a bilingual study page: English original, Chinese under every paragraph, and Risograph prints of the key ideas. 最新 TED 演讲，逐段中英对照，配 Risograph 风格插图。</p>
    <div class="stats"><div><b>__READY__</b><small>bilingual pages · 中英对照</small></div><div><b>__TOTAL__</b><small>newest talks · 最新演讲</small></div><div><b>__MIN__</b><small>minutes · 分钟</small></div></div>
  </div>
  <img src="__HERO__" alt="Riso illustration from the newest talk">
</div></header>
<nav class="bar" aria-label="Filter talks"><div class="in">
  <button data-f="all" aria-pressed="true">All · 全部</button>
  <button data-f="ready" aria-pressed="false">Bilingual · 中英对照</button>
  <button data-f="soon" aria-pressed="false">Coming soon · 即将上线</button>
  <input id="q" type="search" placeholder="Search title, speaker, topic · 搜索" aria-label="Search talks">
</div></nav>
<main><div class="grid" id="grid"></div><p class="empty" id="empty" hidden>No talks match. 没有匹配的演讲。</p></main>
<footer>Talks and English transcripts © TED (ted.com), listed newest first as of __ASOF__. Chinese is Claude's translation unless marked 官方译文 (TED's official translation). Illustrations generated with Python.</footer>
<script id="data" type="application/json">__DATA__</script>
<script>
{
const cards = JSON.parse(document.getElementById('data').textContent);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const grid = document.getElementById('grid'), q = document.getElementById('q'), empty = document.getElementById('empty');
let filter = 'all';
const card = c => `<a class="card${c.ready ? '' : ' soon'}" href="${esc(c.href)}"${c.ready ? '' : ' target="_blank" rel="noopener"'}>
  <img src="${esc(c.cover)}" alt="" loading="lazy">
  <div class="body">
    <div class="meta">${esc(c.date)} · ${esc(c.min)} min${c.event ? ' · ' + esc(c.event) : ''}</div>
    <h2>${esc(c.title)}</h2>
    ${c.title_zh ? `<div class="zh">${esc(c.title_zh)}</div>` : ''}
    <div class="who">${esc(c.speaker)}</div>
    <div class="tags">${c.ready ? `<span class="st ok">${c.official ? '官方译文' : '中英对照'}</span>` : '<span class="st">Coming soon · 即将上线</span>'}${c.topics.map(t => `<span>${esc(t)}</span>`).join('')}</div>
  </div></a>`;
function draw() {
  const s = q.value.trim().toLowerCase();
  const shown = cards.filter(c => (filter === 'all' || (filter === 'ready') === c.ready) &&
    (!s || [c.title, c.title_zh, c.speaker, c.event, ...c.topics].join(' ').toLowerCase().includes(s)));
  grid.innerHTML = shown.map(card).join('');
  empty.hidden = shown.length > 0;
}
document.querySelectorAll('.bar button').forEach(b => b.addEventListener('click', () => {
  filter = b.dataset.f;
  document.querySelectorAll('.bar button').forEach(x => x.setAttribute('aria-pressed', x === b));
  draw();
}));
q.addEventListener('input', draw);
addEventListener('claude:export', e => e.detail.setRows('#grid', cards.map(c => ({
  Title: c.title, '中文标题': c.title_zh, Speaker: c.speaker, Date: c.date, Minutes: c.min,
  Status: c.ready ? 'Bilingual page' : 'Coming soon', Link: c.href}))));
draw();
}
</script>
</body>
</html>
"""


def main():
    cards = card_data()
    ready = [c for c in cards if c["ready"]]
    hero = ready[0]["cover"] if ready else cards[0]["cover"]
    data = json.dumps(cards, ensure_ascii=False).replace("</", "<\\/")
    page = (PAGE.replace("__DATA__", data).replace("__READY__", str(len(ready)))
            .replace("__TOTAL__", str(len(cards))).replace("__MIN__", str(sum(c["min"] for c in cards)))
            .replace("__HERO__", html.escape(hero)).replace("__ASOF__", TALKS[0]["publishedAt"][:10]))
    (SITE / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote {SITE / 'index.html'}: {len(ready)} bilingual pages, {len(cards) - len(ready)} coming soon")


if __name__ == "__main__":
    main()
