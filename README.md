# english-expression

Bilingual (English + 中文) study pages built from TED talk transcripts.

## Can AI show us how language works? — Jennifer Hu

Open `site/index.html` in a browser. Toggle **EN + 中文 / English / 中文** at the top.

Rebuild everything with Python:

```bash
pip install requests beautifulsoup4 matplotlib
python scripts/fetch_transcript.py https://www.ted.com/talks/jennifer_hu_can_ai_show_us_how_language_works_nov_2026 data/transcript_en.json
python scripts/make_images.py site/images
python scripts/build_page.py data site
```

| File | What it does |
|---|---|
| `scripts/fetch_transcript.py` | Downloads the English transcript from ted.com (Next.js page data, GraphQL fallback) |
| `data/transcript_zh.json` | Paragraph-aligned Chinese translation (written by Claude; not an official TED translation) |
| `scripts/make_images.py` | Draws 8 illustrations of the talk's ideas with matplotlib |
| `scripts/riso.py` | Prints each illustration in Risograph style: spot-colour inks, halftone dots, grain, misregistration, overprint |
| `data/layout.json` | Section headings and where each illustration goes |
| `scripts/build_page.py` | Merges EN + ZH + layout + images into `site/index.html` |

## Skill: `ted-bilingual-page`

The whole workflow is packaged as a Claude Code skill in `.claude/skills/ted-bilingual-page/`.
In this repo, ask Claude for any TED talk, e.g. "make a 中英对照 page for https://www.ted.com/talks/…", and the skill loads automatically.
