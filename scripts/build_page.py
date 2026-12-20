"""Build a bilingual (English + Chinese) reading page from the transcript JSON files.

Usage: python scripts/build_page.py [data_dir] [site_dir]
Reads data/transcript_en.json + data/transcript_zh.json, writes site/index.html.
Images (from make_images.py) are placed after the paragraph they illustrate.
"""
import html
import json
import re
import sys
from pathlib import Path

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else "data")
SITE = Path(sys.argv[2] if len(sys.argv) > 2 else "site")

# paragraph index -> (image file, English caption, Chinese caption)
FIGURES = {
    0: ("01_mind_readers.png", "Sounds are just vibrations in the air, yet listeners recover the speaker's idea.",
        "声音只是空气中的振动，听众却能还原说话者的想法。"),
    5: ("02_in_vivo_in_silico.png", "Three ways to experiment on language — and why AI offers a new one.",
        "研究语言的三种实验途径，以及 AI 为何提供了新选择。"),
    10: ("03_structure.png", "The same ten words: with structure they mean something; reversed, they mean nothing.",
         "同样十个词：有结构就有意义，倒过来就毫无意义。"),
    11: ("04_finite_infinite.png", "A finite set of words and rules yields an infinite number of sentences.",
         "有限的单词和规则，能生成无限多的句子。"),
    17: ("05_recipe.png", "The research recipe: train, predict, then test what structures were learned.",
         "研究配方：训练、预测，再测试模型学到了哪些结构。"),
    20: ("06_walrus_association.png", "Strong associations (walrus → brown) can override the structure “green walrus”.",
         "强烈的联想（海象 → 棕色）会压倒“绿色的海象”这一结构。"),
    21: ("07_data_gap.png", "≈100 million words for a 10-year-old vs. ≈200 billion tokens for GPT-3.",
         "10 岁儿童约 1 亿个单词，GPT-3 约 2000 亿个词元。"),
    22: ("08_questions.png", "Three questions to ask the next time you use an AI.",
         "下次使用 AI 时可以问自己的三个问题。"),
}

SECTIONS = {  # paragraph index -> section heading (en, zh)
    0: ("Language is our superpower", "语言是我们的超能力"),
    3: ("Why language is hard to study", "为什么语言难以研究"),
    6: ("What it means to know a language", "懂一门语言意味着什么"),
    12: ("How we learn language", "我们如何学习语言"),
    17: ("Experiments in silico", "在计算机里做实验"),
    21: ("Humans get more from less", "人类以少获多"),
    22: ("Ask better questions about AI", "向 AI 提出更好的问题"),
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} · {title_zh}</title>
<meta name="claude:search" content="A bilingual English and Chinese reading page for a TED talk about what AI can reveal about how human language works. Each transcript paragraph is shown in English with its Chinese translation, with illustrations of the key ideas. Buttons switch between both languages, English only, or Chinese only. Like a parallel-text study transcript.">
<style>
:root {{
  --bg: #fbf8f3; --paper: #ffffff; --ink: #1f2330; --muted: #6b7080; --rule: #e7e2d8;
  --accent: #257de0; --accent-2: #f47230; --zh: #3b3f4d;
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme=light]) {{ --bg: #16181d; --paper: #1f2229; --ink: #ecebe7; --muted: #9a9ea9; --rule: #2e323b;
          --accent: #4b97ef; --zh: #c9cbd2; }}
  :root:not([data-theme=light]) figure img {{ filter: brightness(.92); }}
}}
:root[data-theme=dark] {{ --bg: #16181d; --paper: #1f2229; --ink: #ecebe7; --muted: #9a9ea9; --rule: #2e323b;
  --accent: #4b97ef; --zh: #c9cbd2; }}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{ margin: 0; background: var(--bg); color: var(--ink);
  font: 18px/1.7 Georgia, "Iowan Old Style", "Times New Roman", serif; }}
.zh, .zh-ui {{ font-family: "PingFang SC", "Hiragino Sans GB", "Noto Sans SC", "Microsoft YaHei", sans-serif; }}
header {{ max-width: 860px; margin: 0 auto; padding: 64px 24px 24px; }}
.kicker {{ font: 600 13px/1 system-ui, sans-serif; letter-spacing: .14em; text-transform: uppercase; color: var(--accent-2); }}
h1 {{ font-size: clamp(32px, 5vw, 48px); line-height: 1.15; margin: 14px 0 6px; font-weight: 700; }}
h1 + .zh {{ font-size: clamp(22px, 3.4vw, 30px); color: var(--muted); margin: 0 0 18px; }}
.meta {{ font: 15px/1.6 system-ui, sans-serif; color: var(--muted); }}
.meta a {{ color: var(--accent); }}
.toolbar {{ position: sticky; top: 0; z-index: 5; background: color-mix(in srgb, var(--bg) 92%, transparent);
  backdrop-filter: blur(6px); border-bottom: 1px solid var(--rule); }}
.toolbar .in {{ max-width: 860px; margin: 0 auto; padding: 10px 24px; display: flex; gap: 8px; align-items: center;
  font: 14px system-ui, sans-serif; }}
.toolbar button {{ border: 1px solid var(--rule); background: var(--paper); color: var(--ink); padding: 6px 14px;
  border-radius: 999px; cursor: pointer; font: inherit; }}
.toolbar button[aria-pressed="true"] {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.toolbar .sp {{ flex: 1; }}
.toolbar .count {{ color: var(--muted); }}
main {{ max-width: 860px; margin: 0 auto; padding: 8px 24px 80px; }}
h2 {{ font-size: 26px; margin: 56px 0 4px; line-height: 1.3; }}
h2 .zh {{ display: block; font-size: 18px; color: var(--muted); font-weight: 500; }}
.para {{ display: grid; grid-template-columns: 44px 1fr; gap: 0 12px; padding: 18px 0; border-bottom: 1px solid var(--rule); }}
.num {{ font: 600 12px/2.4 system-ui, sans-serif; color: var(--muted); text-align: right; }}
.para p {{ margin: 0; }}
.para .zh {{ margin-top: 10px; font-size: 17px; line-height: 1.9; color: var(--zh); }}
.para.reaction {{ grid-template-columns: 44px 1fr; padding: 8px 0; }}
.para.reaction p {{ font: italic 15px/1.6 system-ui, sans-serif; color: var(--muted); display: inline; }}
.para.reaction .zh {{ display: inline; margin: 0 0 0 10px; font-size: 15px; }}
body.only-en .zh:not(h1 + .zh):not(h2 .zh) {{ display: none; }}
body.only-zh .en {{ display: none; }}
body.only-zh .para .zh {{ margin-top: 0; font-size: 18px; }}
body.only-zh h2 .zh {{ font-size: 26px; color: var(--ink); font-weight: 700; }}
body.only-zh .para.reaction .zh {{ margin-left: 0; }}
figure {{ margin: 32px -24px; background: var(--paper); border: 1px solid var(--rule); border-radius: 14px; overflow: hidden; }}
figure img {{ display: block; width: 100%; height: auto; }}
figcaption {{ padding: 12px 18px 14px; font: 14px/1.55 system-ui, sans-serif; color: var(--muted); }}
figcaption .zh {{ display: block; }}
footer {{ max-width: 860px; margin: 0 auto; padding: 0 24px 64px; font: 13px/1.6 system-ui, sans-serif; color: var(--muted); }}
@media (max-width: 640px) {{
  body {{ font-size: 17px; }}
  .para {{ grid-template-columns: 1fr; }}
  .num {{ text-align: left; line-height: 1.6; }}
  figure {{ margin: 24px 0; }}
}}
</style>
</head>
<body>
<header>
  <div class="kicker">TED · Bilingual transcript · 中英对照</div>
  <h1 class="en-title">{title_en}</h1>
  <div class="zh">{title_zh}</div>
  <div class="meta">Speaker · 演讲者：{speaker_en}（{speaker_zh}）<br>
    Source · 来源：<a href="{url}">{url}</a></div>
</header>
<nav class="toolbar" aria-label="Language view">
  <div class="in zh-ui">
    <button data-mode="both" aria-pressed="true">EN + 中文</button>
    <button data-mode="only-en" aria-pressed="false">English</button>
    <button data-mode="only-zh" aria-pressed="false">中文</button>
    <span class="sp"></span><span class="count">{n} paragraphs · {nfig} illustrations</span>
  </div>
</nav>
<main>
{body}
</main>
<footer>
  English transcript © TED, retrieved from ted.com. {translator_note}
  Illustrations generated with Python (matplotlib) for study purposes.
</footer>
<script>
document.querySelectorAll('.toolbar button').forEach(b => b.addEventListener('click', () => {{
  document.body.classList.remove('only-en', 'only-zh');
  if (b.dataset.mode !== 'both') document.body.classList.add(b.dataset.mode);
  document.querySelectorAll('.toolbar button').forEach(x => x.setAttribute('aria-pressed', x === b));
}}));
</script>
</body>
</html>
"""


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def build():
    en = json.loads((DATA / "transcript_en.json").read_text(encoding="utf-8"))
    zh = json.loads((DATA / "transcript_zh.json").read_text(encoding="utf-8"))
    assert len(en["paragraphs"]) == len(zh["paragraphs"]), "EN/ZH paragraph counts differ"

    parts, num = [], 0
    for i, (e, z) in enumerate(zip(en["paragraphs"], zh["paragraphs"])):
        if i in SECTIONS:
            se, sz = SECTIONS[i]
            parts.append(f'<h2><span class="en">{esc(se)}</span><span class="zh">{esc(sz)}</span></h2>')
        if re.fullmatch(r"\(.*\)", e):  # audience reactions such as (Laughter)
            parts.append(f'<div class="para reaction"><span class="num"></span>'
                         f'<div><p class="en">{esc(e)}</p><p class="zh">{esc(z)}</p></div></div>')
        else:
            num += 1
            parts.append(f'<div class="para" id="p{num}"><span class="num">{num:02d}</span>'
                         f'<div><p class="en">{esc(e)}</p><p class="zh">{esc(z)}</p></div></div>')
        if i in FIGURES:
            img, ce, cz = FIGURES[i]
            assert (SITE / "images" / img).exists(), f"missing image {img}; run make_images.py first"
            parts.append(f'<figure><img src="images/{img}" alt="{html.escape(ce)}" loading="lazy">'
                         f'<figcaption><span class="en">{esc(ce)}</span><span class="zh">{esc(cz)}</span>'
                         f'</figcaption></figure>')

    page = TEMPLATE.format(
        title_en=esc(en["title"]), title_zh=esc(zh["title"]),
        speaker_en=esc(en["speaker"]), speaker_zh=esc(zh["speaker"].split("（")[0]),
        url=html.escape(en["url"]), n=num, nfig=len(FIGURES),
        translator_note=esc(zh.get("translator_note", "")), body="\n".join(parts))
    SITE.mkdir(parents=True, exist_ok=True)
    (SITE / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote {SITE / 'index.html'} ({num} paragraphs, {len(FIGURES)} figures)")


if __name__ == "__main__":
    build()
