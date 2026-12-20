---
name: ted-bilingual-page
description: Turn a TED talk into a bilingual English + Chinese (中英对照) study web page. Use Python to fetch the English transcript from ted.com, add a Chinese translation under every paragraph, draw Risograph-style illustrations of the talk's key ideas, and build one HTML reading page with EN / 中文 / both toggles. Use this skill whenever the user gives a ted.com talk link, or asks for a TED transcript or script with Chinese, a 中英对照 or parallel-text page for a talk, illustrated speech notes, or English-learning material from a talk or speech, even if they don't say "skill", "web page" or "Risograph".
---

# TED talk → bilingual illustrated page

Make a page that an English learner reads paragraph by paragraph: the English original, its Chinese translation right under it, and Risograph-print illustrations placed beside the ideas they explain. All the mechanical steps are Python scripts in `scripts/`. Your own work is the translation, the section headings, and designing the pictures.

## Output layout (inside the user's project)

```
data/transcript_en.json   # fetched: {title, speaker, url, paragraphs[]}
data/transcript_zh.json   # you write: same paragraph count, same order
data/layout.json          # you write: section headings + where each figure goes
scripts/make_images.py    # you write: the talk's illustrations
site/images/*.jpg         # generated
site/index.html           # generated
```

Copy `scripts/fetch_transcript.py`, `scripts/riso.py`, `scripts/riso_kit.py` and `scripts/build_page.py` from this skill into the project's `scripts/`, so the user can re-run everything later without the skill. Set `SKILL=<this skill's directory>` in your shell to copy them. Needs `pip install requests beautifulsoup4 matplotlib numpy pillow` and a CJK font (`fc-list | grep -i -E "wqy|cjk"`; else `apt-get install -y fonts-wqy-zenhei`).

## Step 1 — Fetch the transcript

```bash
python scripts/fetch_transcript.py <ted-url> data/transcript_en.json
```

The script reads the transcript from the page's `__NEXT_DATA__` JSON (`transcriptData.translation.paragraphs[].cues[].text`) and falls back to TED's GraphQL. If ted.com is blocked by the network, say so and ask for access; don't type out a transcript from memory, because a talk quoted from memory is not the talk. Print the paragraphs and read the whole talk before going on.

## Step 2 — Chinese translation

First check whether TED has an official Simplified Chinese version: fetch the page with `?language=zh-cn` and look at the `internalLanguageCode` in it. If there is one, prefer it and credit the translator. Otherwise translate it yourself, and say so in `translator_note`:

```json
{"title": "…中文标题…", "speaker": "中文名（English Name）",
 "translator_note": "中文译文由 Claude 根据 TED 英文原稿逐段翻译，非 TED 官方译本。",
 "paragraphs": ["…", "（笑声）", "…"]}
```

- Keep **exactly one Chinese paragraph per English paragraph**, in the same order and including `(Laughter)` → `（笑声）`. The builder pairs them by index and checks that the counts match.
- Translate for a reader studying the English: faithful and natural, not word-for-word. Keep the speaker's jokes and rhythm. For terms of art, add the English in brackets the first time (e.g. 词元（token）, 计算机模拟实验（in silico）).
- Keep numbers and names exact (1 亿 = 100 million, 2000 亿 = 200 billion).

## Step 3 — Layout

`data/layout.json`, with keys as paragraph indices in `transcript_en.json` (counting from 0, reactions included):

```json
{"sections": {"0": ["Language is our superpower", "语言是我们的超能力"]},
 "figures":  {"0": ["01_mind_readers.jpg", "English caption.", "中文图注。"]}}
```

- Put 5–8 section headings where the talk changes topic. Each heading says what that part is about.
- Put 6–8 figures, each after the paragraph whose idea it shows. Choose the talk's key ideas: its central claim, a striking example, a mechanism or process, a comparison of numbers, and its closing call to action.

## Step 4 — Illustrations (Risograph style)

Write `scripts/make_images.py` for this talk using `riso_kit` (read its docstring). `references/example_make_images.py` is a complete worked example from a talk about AI and language: heads with sound waves, a sentence tree, three-card comparisons, a step pipeline, before/after panels, a bar chart, and question cards. Borrow its patterns, but draw *this* talk's content.

What makes them work:
- **Show the idea and not just its words.** Draw the talk's own example (its walrus, its numbers, its steps). Label everything in place, in English with Chinese below or beside it, so the picture reads without a legend.
- **Riso inks only:** `INK`, `BLUE`, `PINK`, `YELLOW`, `ORANGE`, `GREEN`, `BROWN`, plus the `TINT_*` constants and `"white"` (= bare paper). `riso.py` turns each colour into one ink layer, prints tints as halftone dots, and adds grain, offset layers and overprinting. Any other colour gets pushed to the nearest ink.
- **No alpha or gradients.** A semi-transparent fill becomes a dot screen, which makes text unreadable. To show something fading, change the ink colour instead.
- **Text on tints:** only on `TINT_YELLOW` or paper. Dense blue or pink dots swallow black text.
- **Numbers:** a comparison of numbers gets a real chart (e.g. `ax.barh`) with values labelled directly. If the difference is huge, let the small bar be tiny and say so in its label. Don't fake the scale.

Run it and look at every image (open the .jpg files) before building the page. Check for overlapping labels, text cut off at the edges, and anything that came out as unreadable dots. Fix those and re-run.

```bash
python scripts/make_images.py site/images
```

## Step 5 — Build and check the page

```bash
python scripts/build_page.py data site
```

The builder numbers the paragraphs, leaves out audience reactions like (Laughter), places the headings and figures, and adds the EN + 中文 / English / 中文 buttons, dark mode and a phone layout. Take a screenshot (Playwright, if available) to check the result, then show the user the page. If the session can publish artifacts, publish `site/index.html` and `site/images/*` together so it can be viewed by link.

## Tell the user

- Whether the Chinese is TED's official translation or yours.
- Which ideas each picture shows.
- The commands to rebuild everything.
