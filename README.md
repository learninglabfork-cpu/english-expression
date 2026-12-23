# english-expression

Bilingual (English + 中文) study pages built from TED talk transcripts.

## Latest 30 TED talks

Open `site/index.html` in a browser: one card per talk, with filters (All / Bilingual / Coming soon) and search. Each ready card opens `site/talks/<slug>/index.html`, a bilingual page with **EN + 中文 / English / 中文** toggles and 7–8 Risograph illustrations. Talks that TED has not published a transcript for yet are shown as "coming soon" cards linking to ted.com.

```bash
pip install requests beautifulsoup4 matplotlib numpy pillow
python scripts/fetch_latest.py            # data/latest_talks.json -> talks/<slug>/data/transcript_en.json
# per talk: write talks/<slug>/data/transcript_zh.json and layout.json, then
python talks/<slug>/scripts/make_images.py site/talks/<slug>/images
python scripts/build_page.py talks/<slug>/data site/talks/<slug> ../../index.html
python scripts/build_index.py             # main card page + placeholder covers
```

| File | What it does |
|---|---|
| `data/latest_talks.json` | The 30 newest talks (from TED's GraphQL API) |
| `scripts/fetch_latest.py` | Downloads each talk's English transcript (and TED's official zh-cn one, if any) |
| `scripts/fetch_transcript.py` | Downloads one transcript from ted.com (Next.js page data, GraphQL fallback) |
| `talks/<slug>/data/transcript_zh.json` | Paragraph-aligned Chinese (TED's official translation where one exists, otherwise written by Claude) |
| `talks/<slug>/data/layout.json` | Section headings and where each illustration goes |
| `talks/<slug>/scripts/make_images.py` | Draws the talk's illustrations with matplotlib + `scripts/riso_kit.py` |
| `scripts/riso.py` | Prints each illustration in Risograph style: spot-colour inks, halftone dots, grain, misregistration, overprint |
| `scripts/build_page.py` | Merges EN + ZH + layout + images into one talk page |
| `scripts/build_index.py` | Builds the main card page `site/index.html` |

## Work English · 英国职场英语

`site/work/index.html` (linked from the top bar of the main page) is a bilingual phrasebook of **100 UK workplace scenarios** in 10 categories: starting a job, meetings, emails, calls, projects, feedback & career, diplomacy & negotiation, presentations, clients, and work life & HR. Each scenario has 5 professional expressions in English and Chinese; each expression's key word is explained in English and Chinese with two more example sentences. Browse by category, search everything, switch EN + 中文 / English / 中文, and play any sentence aloud in a British voice (browser speech).

The content lives in plain text files, one per category, in `data/work_english/*.txt` (format described at the top of `scripts/build_work.py`). After editing, rebuild:

```bash
python scripts/build_work.py
```

The script refuses to build if a scenario has fewer than 5 samples or a sample has no key word or example.

## Hot Topics · 时事热点

`site/news/index.html` (in the top bar of every page) has bilingual briefings on **10 current news stories** from late 2026, each tied to the TED talks on this site: AI data centres and power bills, COP31 in Antalya, record battery storage, AI and graduate jobs, AI-powered cyberattacks, AI shopping agents, polygenic embryo screening, the Hinton–LeCun regulation debate, salmon returning to the Klamath, and direct air capture.

Each briefing has, in English and Chinese:

- **Key facts**, each with a numbered citation naming its source, with a link where one exists (a source without a link is still named and marked "no direct link")
- **Different perspectives**: at least three sides, each with its own sourced argument
- **Analysis & commentary**: balanced editorial notes, labelled as opinion
- **Related TED talks**: links to the bilingual pages (or ted.com for talks not yet translated)
- **Talk about it in English**: 4 expressions with key words explained in both languages, plus examples and a ▶ Listen button
- **Discuss**: questions for class or self-study, and a full source list

The sources were found by web search on 22 Dec 2026 (`UPDATED` in `scripts/build_news.py`). One plain-text file per topic lives in `data/hot_topics/*.txt` (the format is described at the top of `scripts/build_news.py`). After editing, rebuild:

```bash
python scripts/build_news.py
```

The script refuses to build if a topic has fewer than 3 sourced facts or 3 perspectives, lacks an analysis or a related talk, or has an expression without a key word and example.

### Publish on GitHub Pages

`.github/workflows/pages.yml` deploys `site/` to GitHub Pages on every push to `main` that changes `site/` (or run it by hand from the Actions tab). One-time setup: **Settings → Pages → Build and deployment → Source: GitHub Actions**. The site then lives at `https://<owner>.github.io/<repo>/`. All links are relative, so it works under that sub-path.

Talks are © TED (CC BY-NC-ND 4.0). These pages are for private study only.

## Skill: `ted-bilingual-page`

The whole workflow is packaged as a Claude Code skill in `.claude/skills/ted-bilingual-page/`.
In this repo, ask Claude for any TED talk, e.g. "make a 中英对照 page for https://www.ted.com/talks/…", and the skill loads automatically.
