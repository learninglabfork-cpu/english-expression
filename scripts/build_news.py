"""Build site/news/index.html: current-affairs briefings linked to the TED talks, in English and Chinese.

Usage: python scripts/build_news.py
Reads every data/hot_topics/*.txt file, in name order: one topic per file. Line format
(fields split by " | "; a URL of "-" means the source has no direct link, but it is still named):

    ## Headline EN | headline ZH                      starts a topic
    @ When | Theme EN | Theme ZH                      date of the news, and its theme
    > Summary EN | summary ZH                         what happened, in two sentences
    = Fact EN | fact ZH | Source name | URL           a key fact and where it comes from
    ? Viewpoint EN | viewpoint ZH                     starts one perspective (who holds it)
    . Argument EN | argument ZH | Source name | URL   that side's case, with its source
    ! Analysis EN | analysis ZH                       a paragraph of balanced commentary
    ~ talk_slug | Why it is related EN | ZH           a related TED talk from data/latest_talks.json
    - Sentence EN | sentence ZH                       an expression for talking about the topic
    * word | part of speech | meaning EN | meaning ZH       its key word
    + Example EN | example ZH                         another example of that word
    Q Question EN | question ZH                       a discussion question

Every topic needs a summary, at least 3 sourced facts, at least 3 perspectives each with a
sourced argument, an analysis, a related talk, 4 expressions and 2 questions.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "hot_topics"
SITE = ROOT / "site"
OUT = SITE / "news" / "index.html"
TALKS = {t["slug"]: t for t in json.loads((ROOT / "data" / "latest_talks.json").read_text(encoding="utf-8"))}
UPDATED = ("22 Dec 2026", "2026 年 12 月 22 日")  # when the sources were gathered; change it when you refresh the topics
FIELDS = {"##": 2, "@": 3, ">": 2, "=": 4, "?": 2, ".": 4, "!": 2, "~": 3, "-": 2, "*": 4, "+": 2, "Q": 2}


def src(name, url):
    return {"name": name, "url": "" if url == "-" else url}


def talk(slug, why_en, why_zh):
    t = TALKS[slug]
    zh_p = ROOT / "talks" / slug / "data" / "transcript_zh.json"
    zh = json.loads(zh_p.read_text(encoding="utf-8")) if zh_p.exists() else {}
    imgs = sorted((SITE / "talks" / slug / "images").glob("*.jpg"))
    ready = (SITE / "talks" / slug / "index.html").exists()
    cover = imgs[0] if ready and imgs else SITE / "covers" / f"{slug}.jpg"
    return {"slug": slug, "title": t["title"], "title_zh": zh.get("title", ""), "speaker": t["presenterDisplayName"],
            "ready": ready, "href": f"../talks/{slug}/index.html" if ready else f"https://www.ted.com/talks/{slug}",
            "cover": "../" + cover.relative_to(SITE).as_posix() if cover.exists() else "",
            "why": [why_en, why_zh]}


def parse():
    topics, errors = [], []
    for f in sorted(SRC.glob("*.txt")):
        tp = view = sample = word = None
        for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            line = raw.strip()
            if not line:
                continue
            tag, _, rest = line.partition(" ")
            parts = [p.strip() for p in rest.split(" | ")]
            where = f"{f.name}:{n}"
            want = FIELDS.get(tag)
            if want is None or len(parts) != want or not all(parts):
                errors.append(f"{where}: expected {want} fields after '{tag}': {line[:80]}")
                continue
            if tag != "##" and tp is None:
                errors.append(f"{where}: line before the topic's '##' headline")
                continue
            if tag == "##":
                tp = {"en": parts[0], "zh": parts[1], "file": f.stem, "facts": [], "views": [], "analysis": [],
                      "talks": [], "samples": [], "qs": [], "at": where}
                topics.append(tp)
            elif tag == "@":
                tp["when"], tp["theme"] = parts[0], parts[1:]
            elif tag == ">":
                tp["lead"] = parts
            elif tag == "=":
                tp["facts"].append({"en": parts[0], "zh": parts[1], "src": src(*parts[2:])})
            elif tag == "?":
                view = {"en": parts[0], "zh": parts[1], "args": []}
                tp["views"].append(view)
            elif tag == ".":
                if view is None:
                    errors.append(f"{where}: argument before any '?' viewpoint")
                    continue
                view["args"].append({"en": parts[0], "zh": parts[1], "src": src(*parts[2:])})
            elif tag == "!":
                tp["analysis"].append(parts)
            elif tag == "~":
                if parts[0] not in TALKS:
                    errors.append(f"{where}: unknown talk slug {parts[0]}")
                    continue
                tp["talks"].append(talk(*parts))
            elif tag == "-":
                sample = {"en": parts[0], "zh": parts[1], "words": []}
                tp["samples"].append(sample)
            elif tag == "*":
                if sample is None:
                    errors.append(f"{where}: key word before any '-' expression")
                    continue
                word = {"w": parts[0], "pos": parts[1], "en": parts[2], "zh": parts[3], "ex": []}
                sample["words"].append(word)
            elif tag == "+":
                if word is None:
                    errors.append(f"{where}: example before any '*' key word")
                    continue
                word["ex"].append(parts)
            elif tag == "Q":
                tp["qs"].append(parts)
    for i, tp in enumerate(topics, 1):
        tp["id"] = i
        at = tp.pop("at")
        checks = [("lead" in tp and "when" in tp, "a '>' summary and an '@' date line"),
                  (len(tp["facts"]) >= 3, "at least 3 '=' facts"),
                  (len(tp["views"]) >= 3 and all(v["args"] for v in tp["views"]), "3 perspectives, each with an argument"),
                  (tp["analysis"], "a '!' analysis"), (tp["talks"], "a '~' related talk"),
                  (len(tp["samples"]) >= 4 and all(s["words"] and all(w["ex"] for w in s["words"]) for s in tp["samples"]),
                   "4 expressions, each with a key word and an example"),
                  (len(tp["qs"]) >= 2, "2 'Q' questions")]
        errors += [f"{at}: '{tp['en']}' needs {msg}" for ok, msg in checks if not ok]
        # number the sources in order of first use, for the citation marks and the source list
        seen = {}
        for item in tp["facts"] + [a for v in tp["views"] for a in v["args"]]:
            key = (item["src"]["name"], item["src"]["url"])
            item["n"] = seen.setdefault(key, len(seen) + 1)
        tp["sources"] = [{"name": k[0], "url": k[1]} for k in seen]
    return topics, errors


PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hot Topics · 时事热点</title>
<meta name="claude:search" content="Bilingual English and Chinese briefings on current news and hot topics from late 2026: AI data centres and power bills, the COP31 climate summit, record battery storage, AI and graduate jobs, AI-powered cyberattacks, AI shopping agents, embryo screening, the AI regulation debate, salmon returning to the Klamath River and direct air capture. Each briefing gives key facts with named sources, several perspectives, balanced commentary, related TED talks, useful English expressions explained in both languages, and discussion questions. Like a weekly current-affairs reader for English learners.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f3ede0,#16171b);--paper:light-dark(#fffaf0,#212228);--ink:light-dark(#2a2828,#eeeae2);
--muted:light-dark(#5d5a55,#a5a29b);--blue:light-dark(#0078bf,#4aa8e8);--pink:#ff48b0;--yellow:#ffe800;--green:light-dark(#00825a,#3cc493);
--red:light-dark(#d0342c,#ff6b5e);--rule:light-dark(#ddd4c2,#33343a);--hl:light-dark(#fff3a0,#4a4320)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Archivo,"PingFang SC","Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;overflow-x:clip}
a{color:var(--blue)}
.top{background:var(--ink);color:var(--bg)}
.top .in{max-width:1240px;margin:0 auto;padding:0 20px;display:flex;gap:4px;flex-wrap:wrap}
.top a{color:inherit;text-decoration:none;padding:12px 14px;font-size:14px;font-weight:600;border-bottom:3px solid transparent}
.top a[aria-current=page]{border-bottom-color:var(--yellow)}
header{background:var(--red);color:#fff}
.hero{max-width:1240px;margin:0 auto;padding:44px 20px 36px}
h1{font-size:clamp(32px,5.2vw,54px);line-height:1.05;margin:0 0 14px;font-weight:800}
h1 span{display:block;color:var(--yellow)}
.hero p{margin:0;max-width:72ch;font-size:17px;opacity:.95}
.stats{display:flex;gap:28px;margin-top:20px;flex-wrap:wrap}
.stats b{display:block;font-size:34px;line-height:1;font-weight:800;color:var(--yellow)}
.stats small{font-size:13px}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--rule)}
.bar .in{max-width:1240px;margin:0 auto;padding:10px 20px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.bar button,.chip{font:inherit;font-size:14px;border:2px solid var(--ink);background:transparent;color:var(--ink);border-radius:999px;padding:6px 14px;min-height:40px;cursor:pointer}
.bar button[aria-pressed=true],.chip[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.bar input{font:inherit;font-size:16px;flex:1 1 220px;min-height:40px;padding:6px 14px;border:2px solid var(--ink);border-radius:999px;background:var(--paper);color:var(--ink)}
.seg{display:flex;gap:6px}
:focus-visible{outline:3px solid var(--pink);outline-offset:2px}
main{max-width:1240px;margin:0 auto;padding:24px 20px 64px}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:18px}
.card{display:flex;flex-direction:column;background:var(--paper);border:2px solid var(--ink);border-radius:8px;overflow:hidden;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translate(-3px,-3px);box-shadow:5px 5px 0 var(--red)}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;border-bottom:2px solid var(--ink);background:#f3ede0}
.card .body{padding:12px 16px 16px}
.meta{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--red)}
.card b{display:block;font-size:18px;line-height:1.3;margin-top:4px}
.card span{display:block;color:var(--blue);font-size:15px;margin-top:2px}
.card em{display:block;font-style:normal;color:var(--muted);font-size:14px;margin-top:8px}
.empty{padding:40px;text-align:center;color:var(--muted)}
/* topic view */
article.topic{max-width:920px}
.crumbs{font-size:14px;margin-bottom:14px;display:flex;gap:8px;flex-wrap:wrap}
.crumbs a{font-weight:600}
.thead{border-bottom:2px solid var(--ink);padding-bottom:18px;margin-bottom:8px}
.thead h2{font-size:clamp(26px,4vw,40px);line-height:1.15;margin:6px 0 2px;font-weight:800}
.zh-t{font-size:clamp(19px,2.6vw,24px);color:var(--blue);margin:0 0 12px}
.lead{background:var(--paper);border-left:6px solid var(--yellow);padding:12px 16px;border-radius:4px}
.lead p{margin:0 0 6px}.lead p:last-child{margin:0}
section.part{margin-top:30px}
section.part>h3{font-size:22px;margin:0 0 12px;font-weight:800;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
section.part>h3 small{font-size:16px;color:var(--blue);font-weight:600}
.facts{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
.facts li{background:var(--paper);border:1px solid var(--rule);border-radius:6px;padding:10px 14px}
.e{margin:0}.z{margin:2px 0 0;color:var(--blue)}
.cite{font-size:13px;color:var(--muted);margin-top:4px}
.cite a,.cite span{font-weight:600}
sup a{text-decoration:none;font-size:12px;font-weight:800;color:var(--red);padding:0 2px}
.views{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px}
.view{background:var(--paper);border:2px solid var(--ink);border-radius:8px;padding:14px 16px;border-top-width:8px}
.view:nth-child(3n+1){border-top-color:var(--blue)}.view:nth-child(3n+2){border-top-color:var(--pink)}.view:nth-child(3n){border-top-color:var(--green)}
.view h4{margin:0 0 6px;font-size:17px;line-height:1.3}
.view h4 small{display:block;color:var(--blue);font-weight:600;font-size:15px}
.view p{font-size:15px}
.analysis{border-left:6px solid var(--red);padding:2px 0 2px 16px}
.analysis div{margin-bottom:14px}
.talks{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:14px}
.talk{display:flex;flex-direction:column;background:var(--paper);border:2px solid var(--ink);border-radius:8px;overflow:hidden;color:inherit;text-decoration:none}
.talk img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;border-bottom:2px solid var(--ink)}
.talk div{padding:10px 14px 12px;font-size:14px}
.talk b{display:block;font-size:16px;line-height:1.3}
.talk .tag{display:inline-block;font-size:11px;font-weight:800;border-radius:999px;padding:1px 8px;margin-bottom:6px;background:var(--yellow);color:#2a2828}
.talk .tag.ted{background:var(--rule);color:var(--ink)}
.samples{display:flex;flex-direction:column;gap:18px}
.sample{background:var(--paper);border:2px solid var(--ink);border-radius:8px;padding:16px 18px;position:relative}
.sample .n{position:absolute;top:-14px;left:14px;background:var(--pink);color:#fff;font-weight:800;font-size:13px;border-radius:999px;padding:2px 10px}
.en{font-size:19px;line-height:1.5;margin:6px 0 4px;font-weight:600}
.zhs{font-size:17px;color:var(--blue);margin:0 0 10px}
mark{background:var(--hl);color:inherit;padding:0 2px;border-radius:3px;box-shadow:inset 0 -2px 0 var(--pink)}
.say{font:inherit;font-size:13px;border:1px solid var(--rule);background:transparent;color:var(--muted);border-radius:999px;padding:2px 10px;cursor:pointer;margin-left:6px;vertical-align:middle}
.word{border-top:1px dashed var(--rule);padding-top:10px;margin-top:8px}
.word h5{margin:0 0 4px;font-size:17px;display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.word h5 .pos{font-size:13px;font-weight:400;color:var(--muted);font-style:italic}
.def{margin:0 0 2px;font-size:15px}
.ex{margin:8px 0 0;padding:0;list-style:none}
.ex li{padding:4px 0 4px 14px;border-left:3px solid var(--green);margin-bottom:6px;font-size:15px}
.ex li .z{display:block;font-size:14px}
.lab{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.qs{margin:0;padding-left:22px}
.qs li{margin-bottom:10px}
.srcs{font-size:14px;margin:0;padding-left:26px}
.srcs li{margin-bottom:4px;word-break:break-word}
.srcs .nolink{color:var(--muted)}
.note{font-size:13px;color:var(--muted);margin-top:10px}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:30px;flex-wrap:wrap}
.pager a{flex:1 1 240px;border:2px solid var(--ink);border-radius:8px;padding:10px 14px;text-decoration:none;color:inherit;background:var(--paper)}
.pager a small{display:block;color:var(--muted);font-size:12px}
.pager a.next{text-align:right}
body[data-lang=en] .z,body[data-lang=en] .zhs,body[data-lang=en] .zh-t,body[data-lang=en] small.z{display:none}
body[data-lang=zh] .e,body[data-lang=zh] .ex li .e{display:none}
body[data-lang=zh] .en{font-size:16px;font-weight:400;color:var(--muted)}
body.topic-view header{display:none}
footer{max-width:1240px;margin:0 auto;padding:0 20px 48px;font-size:13px;color:var(--muted)}
@media(prefers-reduced-motion:reduce){.card{transition:none}.card:hover{transform:none}}
@media print{.top,.bar,.pager,.say{display:none}.sample,.view{break-inside:avoid}}
</style>
</head>
<body data-lang="both">
<nav class="top" aria-label="Site"><div class="in">
  <a href="../index.html">TED 中英对照</a>
  <a href="../work/index.html">Work English · 职场英语</a>
  <a href="index.html" aria-current="page">Hot Topics · 时事热点</a>
</div></nav>
<header><div class="hero">
  <h1>Hot topics, explained in two languages<span>时事热点 · 中英双语评析</span></h1>
  <p>The news behind the TED talks: what happened, the key facts with their sources, how different sides see it, a balanced commentary, and the English you need to discuss it. 与 TED 演讲相关的时事：发生了什么、注明出处的关键事实、各方观点、平衡的评析，以及讨论所需的英语表达。</p>
  <div class="stats"><div><b>__NTOP__</b><small>topics · 话题</small></div><div><b>__NVIEW__</b><small>perspectives · 观点</small></div><div><b>__NSRC__</b><small>sources · 信息来源</small></div><div><b>__NSAMP__</b><small>expressions · 表达</small></div></div>
</div></header>
<nav class="bar" aria-label="Tools"><div class="in">
  <input id="q" type="search" placeholder="Search topics, facts, words · 搜索话题、事实、词汇" aria-label="Search">
  <div class="seg" role="group" aria-label="Language">
    <button data-l="both" aria-pressed="true">EN + 中文</button>
    <button data-l="en" aria-pressed="false">English</button>
    <button data-l="zh" aria-pressed="false">中文</button>
  </div>
</div></nav>
<main id="main"></main>
<footer>Briefings compiled by Claude from web sources found on __BUILT_EN__; every fact and viewpoint names its source, with a link where one exists. Commentary is editorial and tries to give each side its strongest case; check the original sources before quoting figures. 内容由 Claude 根据 __BUILT_ZH__ 检索到的网络资料整理；每条事实和观点均注明来源，有链接的附链接。评析为编者观点，力求呈现各方最有力的论据；引用数据前请核对原始来源。</footer>
<script id="data" type="application/json">__DATA__</script>
<script>
{
const T = JSON.parse(document.getElementById('data').textContent);
const main = document.getElementById('main'), q = document.getElementById('q');
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pair = (x, tagE = 'p', tagZ = 'p') => `<${tagE} class="e">${esc(x[0])}</${tagE}><${tagZ} class="z">${esc(x[1])}</${tagZ}>`;
T.forEach(t => t.hay = JSON.stringify([t.en, t.zh, t.theme, t.lead, t.facts, t.views, t.analysis, t.samples, t.talks.map(k => k.title)]).toLowerCase());
let theme = '';

// highlight the key word inside the sentence (same approach as Work English)
const IRR = {go:'went gone going goes',take:'took taken taking',bear:'bore borne',fall:'fell fallen',have:'had has',keep:'kept',cut:'cutting',make:'made'};
const SKIP = new Set(['someone',"someone's",'something','your','you','be','one','to']);
const same = (k, w) => k === w || (IRR[k] || '').split(' ').includes(w) || (k.length >= 4 && w.slice(0, Math.max(3, k.length - 2)) === k.slice(0, Math.max(3, k.length - 2)));
function mark(text, words) {
  const toks = [...text.matchAll(/[A-Za-z][A-Za-z'’-]*/g)].map(m => ({w: m[0].toLowerCase(), i: m.index, e: m.index + m[0].length}));
  const spans = [];
  for (const kw of words) {
    const keys = kw.w.replace(/\(.*?\)/g, ' ').toLowerCase().split(/[\s\/]+/).filter(k => k && !SKIP.has(k));
    let best = null;
    // start at the first key word, or at the second if the first is missing ("want the final say")
    for (let pass = 0; pass < Math.min(2, keys.length) && !best; pass++)
    for (let s = 0; s < toks.length && !best; s++) {
      if (!same(keys[pass], toks[s].w)) continue;
      let hit = 1, last = s;
      for (let ki = pass + 1; ki < keys.length; ki++)
        for (let j = last + 1; j <= Math.min(toks.length - 1, last + 3); j++) if (same(keys[ki], toks[j].w)) { last = j; hit++; break; }
      if (hit >= Math.ceil(keys.length / 2)) best = [toks[s].i, toks[last].e];
    }
    if (best) spans.push(best);
  }
  spans.sort((a, b) => a[0] - b[0]);
  let out = '', pos = 0;
  for (const [a, b] of spans) { if (a < pos) continue; out += esc(text.slice(pos, a)) + '<mark>' + esc(text.slice(a, b)) + '</mark>'; pos = b; }
  return out + esc(text.slice(pos));
}
const speakOK = 'speechSynthesis' in window;
function speak(t) {
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; u.rate = .95;
  const v = speechSynthesis.getVoices().find(v => v.lang === 'en-GB'); if (v) u.voice = v;
  speechSynthesis.speak(u);
}
const sayBtn = t => speakOK ? `<button class="say" data-say="${esc(t)}" aria-label="Listen">▶ Listen</button>` : '';
const srcName = s => s.url ? `<a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.name)}</a>` : `<span>${esc(s.name)}</span> <span class="nolink">(no direct link · 无直接链接)</span>`;
const cite = (t, x) => `<div class="cite"><sup><a href="#t${t.id}-src${x.n}" aria-label="Source ${x.n}">[${x.n}]</a></sup> Source · 来源: ${srcName(x.src)}</div>`;

function home() {
  const s = q.value.trim().toLowerCase();
  const themes = [...new Set(T.map(t => t.theme[0]))];
  const chips = `<div class="chips" role="group" aria-label="Theme"><button class="chip" data-th="" aria-pressed="${!theme}">All · 全部</button>` +
    themes.map(th => { const z = T.find(t => t.theme[0] === th).theme[1]; return `<button class="chip" data-th="${esc(th)}" aria-pressed="${theme === th}">${esc(th)} · ${esc(z)}</button>`; }).join('') + `</div>`;
  const list = T.filter(t => (!theme || t.theme[0] === theme) && (!s || t.hay.includes(s)));
  main.innerHTML = chips + (list.length ? `<div class="grid">` + list.map(t => {
    const img = t.talks.find(k => k.cover)?.cover;
    return `<a class="card" href="#t${t.id}">${img ? `<img src="${esc(img)}" alt="" loading="lazy">` : ''}<div class="body">
      <div class="meta">${esc(t.when)} · ${esc(t.theme[0])} · ${esc(t.theme[1])}</div>
      <b>${esc(t.en)}</b><span class="z">${esc(t.zh)}</span>
      <em>${t.views.length} perspectives · ${t.sources.length} sources · TED: ${esc(t.talks[0].speaker)}</em></div></a>`;
  }).join('') + `</div>` : '<p class="empty">No topics match. 没有匹配的话题。</p>');
}

function topic(id) {
  const t = T[id - 1];
  if (!t) return home();
  const prev = T[id - 2], next = T[id];
  main.innerHTML = `<article class="topic">
  <div class="crumbs"><a href="#">← All topics · 全部话题</a><span>/</span><span>${esc(t.theme[0])} · ${esc(t.theme[1])}</span></div>
  <div class="thead"><div class="meta">Topic ${t.id} of ${T.length} · ${esc(t.when)}</div><h2>${esc(t.en)}</h2><p class="zh-t">${esc(t.zh)}</p>
    <div class="lead">${pair(t.lead)}</div></div>
  <section class="part"><h3>Key facts <small class="z">关键事实</small></h3>
    <ul class="facts">${t.facts.map(f => `<li>${pair([f.en, f.zh])}${cite(t, f)}</li>`).join('')}</ul></section>
  <section class="part"><h3>Different perspectives <small class="z">多方观点</small></h3>
    <div class="views">${t.views.map(v => `<div class="view"><h4>${esc(v.en)}<small class="z">${esc(v.zh)}</small></h4>
      ${v.args.map(a => `${pair([a.en, a.zh])}${cite(t, a)}`).join('')}</div>`).join('')}</div></section>
  <section class="part"><h3>Analysis &amp; commentary <small class="z">分析与评论</small></h3>
    <div class="analysis">${t.analysis.map(a => `<div>${pair(a)}</div>`).join('')}</div>
    <p class="note">Editorial commentary based on the sources below, not a statement of fact. 以下来源为依据的编者评论，并非事实陈述。</p></section>
  <section class="part"><h3>Related TED talks <small class="z">相关 TED 演讲</small></h3>
    <div class="talks">${t.talks.map(k => `<a class="talk" href="${esc(k.href)}"${k.ready ? '' : ' target="_blank" rel="noopener"'}>${k.cover ? `<img src="${esc(k.cover)}" alt="" loading="lazy">` : ''}<div>
      <span class="tag${k.ready ? '' : ' ted'}">${k.ready ? '中英对照 · Bilingual page' : 'ted.com · 中文版即将推出'}</span>
      <b>${esc(k.title)}</b>${k.title_zh ? `<span class="z">${esc(k.title_zh)}</span>` : ''}<p class="lab">${esc(k.speaker)}</p>${pair(k.why)}</div></a>`).join('')}</div></section>
  <section class="part"><h3>Talk about it in English <small class="z">用英语聊这个话题</small></h3>
    <div class="samples">${t.samples.map((m, i) => `<div class="sample"><span class="n">${i + 1}</span>
      <p class="en">${mark(m.en, m.words)}${sayBtn(m.en)}</p><p class="zhs">${esc(m.zh)}</p>
      ${m.words.map(w => `<div class="word"><h5>${esc(w.w)} <span class="pos">${esc(w.pos)}</span></h5>
        <p class="def e"><span class="lab">Meaning</span> ${esc(w.en)}</p><p class="def z"><span class="lab">释义</span> ${esc(w.zh)}</p>
        <ul class="ex">${w.ex.map(x => `<li><span class="e">${esc(x[0])}</span><span class="z">${esc(x[1])}</span></li>`).join('')}</ul></div>`).join('')}
    </div>`).join('')}</div></section>
  <section class="part"><h3>Discuss <small class="z">讨论</small></h3>
    <ol class="qs">${t.qs.map(x => `<li>${pair(x)}</li>`).join('')}</ol></section>
  <section class="part"><h3>Sources <small class="z">信息来源</small></h3>
    <ol class="srcs">${t.sources.map((s, i) => `<li id="t${t.id}-src${i + 1}">${srcName(s)}${s.url ? `<br><small>${esc(s.url)}</small>` : ''}</li>`).join('')}</ol>
    <p class="note">Gathered by web search on __BUILT_EN__. Figures are as reported by each source; forecasts and surveys from companies with a stake in the outcome are labelled as such where relevant. 资料于 __BUILT_ZH__ 通过网络检索获得。数据以各来源的报道为准；来自利益相关公司的预测和调查已在相关处注明。</p></section>
  <div class="pager">${prev ? `<a href="#t${prev.id}"><small>← Previous · 上一个</small>${esc(prev.en)}</a>` : '<span></span>'}
  ${next ? `<a class="next" href="#t${next.id}"><small>Next · 下一个 →</small>${esc(next.en)}</a>` : ''}</div></article>`;
}

function route() {
  const m = location.hash.match(/^#t(\d+)/);
  document.body.classList.toggle('topic-view', !!m);
  if (m) { topic(+m[1]); if (!location.hash.includes('-src')) scrollTo(0, 0); document.title = `${T[+m[1] - 1]?.en || 'Hot Topics'} · 时事热点`; }
  else { home(); document.title = 'Hot Topics · 时事热点'; }
}
main.addEventListener('click', e => {
  const c = e.target.closest('[data-th]');
  if (c) { theme = c.dataset.th; home(); return; }
  const b = e.target.closest('[data-say]');
  if (b) { e.preventDefault(); speak(b.dataset.say); return; }
  const a = e.target.closest('sup a');
  if (a) { e.preventDefault(); document.getElementById(a.getAttribute('href').slice(1))?.scrollIntoView({block: 'center'}); }
});
q.addEventListener('input', () => { if (location.hash) history.pushState(null, '', location.pathname); home(); });
document.querySelectorAll('.seg button').forEach(b => b.addEventListener('click', () => {
  document.body.dataset.lang = b.dataset.l;
  document.querySelectorAll('.seg button').forEach(x => x.setAttribute('aria-pressed', x === b));
}));
addEventListener('hashchange', route);
addEventListener('claude:export', e => e.detail.setRows('#main', T.flatMap(t => [
  ...t.facts.map(f => ({Topic: t.en, '话题': t.zh, Type: 'Fact', English: f.en, '中文': f.zh, Source: f.src.name, URL: f.src.url})),
  ...t.views.flatMap(v => v.args.map(a => ({Topic: t.en, '话题': t.zh, Type: 'View: ' + v.en, English: a.en, '中文': a.zh, Source: a.src.name, URL: a.src.url})))])));
route();
}
</script>
</body>
</html>
"""


def main():
    topics, errors = parse()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    built = UPDATED
    nsrc = len({(s["name"], s["url"]) for t in topics for s in t["sources"]})
    data = json.dumps(topics, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (PAGE.replace("__DATA__", data).replace("__NTOP__", str(len(topics)))
            .replace("__NVIEW__", str(sum(len(t["views"]) for t in topics))).replace("__NSRC__", str(nsrc))
            .replace("__NSAMP__", str(sum(len(t["samples"]) for t in topics))).replace("__BUILT_EN__", built[0]).replace("__BUILT_ZH__", built[1]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT}: {len(topics)} topics, {nsrc} sources")


if __name__ == "__main__":
    main()
