"""Build site/work/index.html: 100 UK workplace scenarios with professional English expressions.

Usage: python scripts/build_work.py
Reads every data/work_english/*.txt file, in name order. Line format (fields split by " | "):

    ## Category EN | Category ZH            starts a category
    # Scenario title EN | title ZH          starts a scenario
    > Context EN | context ZH               when to use it
    - Sample sentence EN | sentence ZH      starts a sample
    * word | part of speech | meaning EN | meaning ZH       a key word in that sample
    + Example EN | example ZH               another example of that word

Every scenario needs at least 5 samples and every sample at least one key word with an example.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "work_english"
OUT = ROOT / "site" / "work" / "index.html"


def parse():
    cats, errors = [], []
    cat = scen = sample = word = None
    for f in sorted(SRC.glob("*.txt")):
        for n, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            line = raw.strip()
            if not line:
                continue
            tag, _, rest = line.partition(" ")
            parts = [p.strip() for p in rest.split(" | ")]
            where = f"{f.name}:{n}"
            want = {"##": 2, "#": 2, ">": 2, "-": 2, "*": 4, "+": 2}.get(tag)
            if want is None or len(parts) != want or not all(parts):
                errors.append(f"{where}: expected {want} fields after '{tag}': {line[:80]}")
                continue
            if tag == "##":
                cat = {"en": parts[0], "zh": parts[1], "scenarios": []}
                cats.append(cat)
            elif tag == "#":
                scen = {"en": parts[0], "zh": parts[1], "ctx": ["", ""], "samples": [], "at": where}
                cat["scenarios"].append(scen)
            elif tag == ">":
                scen["ctx"] = parts
            elif tag == "-":
                sample = {"en": parts[0], "zh": parts[1], "words": []}
                scen["samples"].append(sample)
            elif tag == "*":
                word = {"w": parts[0], "pos": parts[1], "en": parts[2], "zh": parts[3], "ex": []}
                sample["words"].append(word)
            elif tag == "+":
                word["ex"].append(parts)
    n = 0
    for c in cats:
        for s in c["scenarios"]:
            n += 1
            s["id"] = n
            if len(s["samples"]) < 5:
                errors.append(f"{s['at']}: '{s['en']}' has {len(s['samples'])} samples (need 5)")
            for sm in s["samples"]:
                if not sm["words"] or not all(w["ex"] for w in sm["words"]):
                    errors.append(f"{s['at']}: a sample in '{s['en']}' lacks a key word or example")
            del s["at"]
    return cats, errors


PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Work English · 英国职场英语 100 场景</title>
<meta name="claude:search" content="A bilingual English and Chinese phrasebook of 100 UK workplace scenarios, from first days and meetings to emails, feedback, clients and handing in your notice. Each scenario has at least five professional English expressions with Chinese translations, and each expression explains its advanced vocabulary in English and Chinese with more example sentences. Browse by category, search, or switch languages. Like a pocket business-English phrasebook for working in Britain.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f3ede0,#16171b);--paper:light-dark(#fffaf0,#212228);--ink:light-dark(#2a2828,#eeeae2);
--muted:light-dark(#5d5a55,#a5a29b);--blue:light-dark(#0078bf,#4aa8e8);--pink:#ff48b0;--yellow:#ffe800;--green:light-dark(#00825a,#3cc493);
--rule:light-dark(#ddd4c2,#33343a);--hl:light-dark(#fff3a0,#4a4320)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Archivo,"PingFang SC","Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;overflow-x:clip}
a{color:var(--blue)}
.top{background:var(--ink);color:var(--bg)}
.top .in{max-width:1240px;margin:0 auto;padding:0 20px;display:flex;gap:4px;flex-wrap:wrap}
.top a{color:inherit;text-decoration:none;padding:12px 14px;font-size:14px;font-weight:600;border-bottom:3px solid transparent}
.top a[aria-current=page]{border-bottom-color:var(--yellow)}
header{background:var(--green);color:#fff}
.hero{max-width:1240px;margin:0 auto;padding:44px 20px 36px}
h1{font-size:clamp(32px,5.2vw,54px);line-height:1.05;margin:0 0 14px;font-weight:800}
h1 span{display:block;color:var(--yellow)}
.hero p{margin:0;max-width:70ch;font-size:17px;opacity:.95}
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
.cat{margin:0 0 34px}
.cat h2{font-size:24px;margin:0 0 12px;font-weight:800;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.cat h2 small{font-size:17px;color:var(--blue);font-weight:600}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,270px),1fr));gap:14px}
.card{display:flex;gap:12px;background:var(--paper);border:2px solid var(--ink);border-radius:8px;padding:14px 16px;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
.card:hover{transform:translate(-3px,-3px);box-shadow:5px 5px 0 var(--green)}
.num{font-weight:800;font-size:22px;line-height:1.1;color:var(--pink);flex:none;width:2.2em}
.card b{display:block;font-size:16px;line-height:1.3}
.card span{display:block;color:var(--blue);font-size:14px;margin-top:2px}
.card em{display:block;font-style:normal;color:var(--muted);font-size:13px;margin-top:6px}
.empty{padding:40px;text-align:center;color:var(--muted)}
/* scenario view */
.crumbs{font-size:14px;margin-bottom:14px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.crumbs a{font-weight:600}
.shead{border-bottom:2px solid var(--ink);padding-bottom:16px;margin-bottom:22px}
.shead .k{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--green)}
.shead h2{font-size:clamp(26px,4vw,40px);line-height:1.15;margin:6px 0 2px;font-weight:800}
.shead .zh-t{font-size:clamp(19px,2.6vw,24px);color:var(--blue);margin:0 0 10px}
.ctx{background:var(--paper);border-left:6px solid var(--yellow);padding:10px 14px;border-radius:4px;max-width:80ch}
.ctx p{margin:0}
.samples{display:flex;flex-direction:column;gap:18px;max-width:900px}
.sample{background:var(--paper);border:2px solid var(--ink);border-radius:8px;padding:16px 18px;position:relative}
.sample .n{position:absolute;top:-14px;left:14px;background:var(--pink);color:#fff;font-weight:800;font-size:13px;border-radius:999px;padding:2px 10px}
.en{font-size:19px;line-height:1.5;margin:6px 0 4px;font-weight:600}
.zhs{font-size:17px;color:var(--blue);margin:0 0 10px}
mark{background:var(--hl);color:inherit;padding:0 2px;border-radius:3px;box-shadow:inset 0 -2px 0 var(--pink)}
.say{font:inherit;font-size:13px;border:1px solid var(--rule);background:transparent;color:var(--muted);border-radius:999px;padding:2px 10px;cursor:pointer;margin-left:6px;vertical-align:middle}
.word{border-top:1px dashed var(--rule);padding-top:10px;margin-top:8px}
.word h3{margin:0 0 4px;font-size:17px;display:flex;gap:8px;align-items:baseline;flex-wrap:wrap}
.word h3 .pos{font-size:13px;font-weight:400;color:var(--muted);font-style:italic}
.def{margin:0 0 2px;font-size:15px}
.def.z{color:var(--blue)}
.ex{margin:8px 0 0;padding:0;list-style:none}
.ex li{padding:4px 0 4px 14px;border-left:3px solid var(--green);margin-bottom:6px;font-size:15px}
.ex li .z{display:block;color:var(--blue);font-size:14px}
.lab{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:28px;max-width:900px;flex-wrap:wrap}
.pager a{flex:1 1 240px;border:2px solid var(--ink);border-radius:8px;padding:10px 14px;text-decoration:none;color:inherit;background:var(--paper)}
.pager a small{display:block;color:var(--muted);font-size:12px}
.pager a.next{text-align:right}
body[data-lang=en] .zh-only,body[data-lang=en] .zhs,body[data-lang=en] .z,body[data-lang=en] .zh-t{display:none}
body[data-lang=zh] .en-only,body[data-lang=zh] .ex li .e{display:none}
body[data-lang=zh] .en{font-size:16px;font-weight:400;color:var(--muted)}
body.scen header{display:none}
footer{max-width:1240px;margin:0 auto;padding:0 20px 48px;font-size:13px;color:var(--muted)}
@media(prefers-reduced-motion:reduce){.card{transition:none}.card:hover{transform:none}}
@media print{.top,.bar,.pager,.say{display:none}.sample{break-inside:avoid}}
</style>
</head>
<body data-lang="both">
<nav class="top" aria-label="Site"><div class="in">
  <a href="../index.html">TED 中英对照</a>
  <a href="index.html" aria-current="page">Work English · 职场英语</a>
  <a href="../news/index.html">Hot Topics · 时事热点</a>
</div></nav>
<header><div class="hero">
  <h1>Professional English for UK work<span>英国职场英语 · 100 个场景</span></h1>
  <p>Real things people say at work in Britain — meetings, emails, feedback, clients, annual leave and more. Every expression comes with Chinese, and its key word is explained in both languages with extra examples. 英国职场常用表达，逐句中英对照，并用中英文讲解重点词汇、附更多例句。</p>
  <div class="stats"><div><b>__NSCEN__</b><small>scenarios · 场景</small></div><div><b>__NSAMP__</b><small>expressions · 表达</small></div><div><b>__NWORD__</b><small>key words · 重点词汇</small></div></div>
</div></header>
<nav class="bar" aria-label="Tools"><div class="in">
  <input id="q" type="search" placeholder="Search scenarios, phrases, words · 搜索场景、句子、词汇" aria-label="Search">
  <div class="seg" role="group" aria-label="Language">
    <button data-l="both" aria-pressed="true">EN + 中文</button>
    <button data-l="en" aria-pressed="false">English</button>
    <button data-l="zh" aria-pressed="false">中文</button>
  </div>
</div></nav>
<main id="main"></main>
<footer>Expressions, translations and explanations written by Claude for study use; British English spelling and usage. 内容由 Claude 编写，供学习使用，采用英式英语拼写与用法。</footer>
<script id="data" type="application/json">__DATA__</script>
<script>
{
const CATS = JSON.parse(document.getElementById('data').textContent);
const ALL = CATS.flatMap((c, ci) => c.scenarios.map(s => ({...s, ci, cat: c})));
const main = document.getElementById('main'), q = document.getElementById('q');
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let catFilter = -1;
const hay = s => [s.en, s.zh, s.ctx.join(' '), ...s.samples.flatMap(m => [m.en, m.zh, ...m.words.flatMap(w => [w.w, w.zh, w.en])])].join(' ').toLowerCase();
ALL.forEach(s => s.hay = hay(s));

// highlight the key word inside the sentence: match its words in order, allowing
// inflections ("taking" for "take"), irregular forms ("went" for "go") and short gaps
const IRR = {make:'made making',go:'went gone going goes',come:'came coming',meet:'met',break:'broke broken',
  have:"had has got 've having",take:'took taken taking',mean:'meant',give:'gave given',get:'got gotten',find:'found',
  bring:'brought',hold:'held',keep:'kept',leave:'left',run:'ran',stick:'stuck',think:'thought',fall:'fell fallen',
  lose:'lost',pay:'paid',say:'said',tell:'told',stand:'stood',learn:'learnt learned',write:'wrote written',
  speak:'spoke spoken',put:'putting',cut:'cutting',set:'setting',sit:'sat',win:'won',throw:'threw thrown'};
const SKIP = new Set(['someone',"someone's",'something','your','yourself','you','be','one','sb','sth']);
const same = (k, w) => {
  if (k === w) return true;
  if ((IRR[k] || '').split(' ').includes(w)) return true;
  if (k.length < 4) return false;
  const n = Math.max(3, k.length - 2);
  return w.slice(0, n) === k.slice(0, n);
};
function mark(text, words) {
  const toks = [...text.matchAll(/[A-Za-z][A-Za-z'’-]*/g)].map(m => ({w: m[0].toLowerCase().replace('’', "'"), i: m.index, e: m.index + m[0].length}));
  const spans = [];
  for (const kw of words) {
    const keys = kw.w.replace(/\(.*?\)/g, ' ').toLowerCase().split(/[\s\/]+/).filter(k => k && !SKIP.has(k));
    if (!keys.length) continue;
    let best = null;
    // first pass: span starts at the first key word; second pass: at the second (first one inflected oddly)
    for (let pass = 0; pass < Math.min(2, keys.length) && !best; pass++)
    for (let s = 0; s < toks.length && !best; s++) {
      if (!same(keys[pass], toks[s].w)) continue;
      let hit = 1, last = s, ki = pass + 1;
      for (; ki < keys.length; ki++) {
        for (let j = last + 1; j <= Math.min(toks.length - 1, last + 3); j++)
          if (same(keys[ki], toks[j].w)) { last = j; hit++; break; }
      }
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

function home() {
  const s = q.value.trim().toLowerCase();
  const chips = `<div class="chips" role="group" aria-label="Category">` +
    `<button class="chip" data-c="-1" aria-pressed="${catFilter < 0}">All · 全部</button>` +
    CATS.map((c, i) => `<button class="chip" data-c="${i}" aria-pressed="${catFilter === i}">${esc(c.en)} · ${esc(c.zh)}</button>`).join('') + `</div>`;
  let html = '', shown = 0;
  CATS.forEach((c, ci) => {
    if (catFilter >= 0 && catFilter !== ci) return;
    const list = c.scenarios.filter(x => !s || ALL[x.id - 1].hay.includes(s));
    if (!list.length) return;
    shown += list.length;
    html += `<section class="cat"><h2>${esc(c.en)} <small>${esc(c.zh)}</small></h2><div class="grid">` +
      list.map(x => `<a class="card" href="#s${x.id}"><div class="num">${x.id}</div><div><b>${esc(x.en)}</b><span class="zh-only">${esc(x.zh)}</span><em>${x.samples.length} expressions · ${x.samples.map(m => m.words.map(w => w.w).join(', ')).slice(0, 3).join(' · ')}…</em></div></a>`).join('') +
      `</div></section>`;
  });
  main.innerHTML = chips + (html || '<p class="empty">No scenarios match. 没有匹配的场景。</p>');
}

function scenario(id) {
  const s = ALL[id - 1];
  if (!s) return home();
  const prev = ALL[id - 2], next = ALL[id];
  const samples = s.samples.map((m, i) => `<article class="sample"><span class="n">${i + 1}</span>
    <p class="en">${mark(m.en, m.words)}${sayBtn(m.en)}</p>
    <p class="zhs">${esc(m.zh)}</p>
    ${m.words.map(w => `<div class="word">
      <h3>${esc(w.w)} <span class="pos">${esc(w.pos)}</span></h3>
      <p class="def"><span class="lab">Meaning</span> ${esc(w.en)}</p>
      <p class="def z"><span class="lab">释义</span> ${esc(w.zh)}</p>
      <ul class="ex">${w.ex.map(e => `<li><span class="e">${esc(e[0])}</span><span class="z">${esc(e[1])}</span></li>`).join('')}</ul>
    </div>`).join('')}
  </article>`).join('');
  main.innerHTML = `<div class="crumbs"><a href="#">← All scenarios · 全部场景</a><span>/</span><span>${esc(s.cat.en)} · ${esc(s.cat.zh)}</span></div>
    <div class="shead"><div class="k">Scenario ${s.id} of ${ALL.length}</div><h2>${esc(s.en)}</h2><p class="zh-t">${esc(s.zh)}</p>
    <div class="ctx"><p class="en-only">${esc(s.ctx[0])}</p><p class="z">${esc(s.ctx[1])}</p></div></div>
    <div class="samples">${samples}</div>
    <div class="pager">${prev ? `<a href="#s${prev.id}"><small>← Previous · 上一个</small>${prev.id}. ${esc(prev.en)}</a>` : '<span></span>'}
    ${next ? `<a class="next" href="#s${next.id}"><small>Next · 下一个 →</small>${next.id}. ${esc(next.en)}</a>` : ''}</div>`;
}

function route() {
  const m = location.hash.match(/^#s(\d+)$/);
  document.body.classList.toggle('scen', !!m);
  if (m) { scenario(+m[1]); scrollTo(0, 0); document.title = `${ALL[+m[1] - 1]?.en || 'Work English'} · 职场英语`; }
  else { home(); document.title = 'Work English · 英国职场英语 100 场景'; }
}
main.addEventListener('click', e => {
  const c = e.target.closest('[data-c]');
  if (c) { catFilter = +c.dataset.c; home(); return; }
  const b = e.target.closest('[data-say]');
  if (b) speak(b.dataset.say);
});
q.addEventListener('input', () => { if (location.hash) history.pushState(null, '', location.pathname); home(); });
document.querySelectorAll('.seg button').forEach(b => b.addEventListener('click', () => {
  document.body.dataset.lang = b.dataset.l;
  document.querySelectorAll('.seg button').forEach(x => x.setAttribute('aria-pressed', x === b));
}));
addEventListener('hashchange', route);
addEventListener('claude:export', e => e.detail.setRows('#main', ALL.flatMap(s => s.samples.map((m, i) => ({
  Scenario: `${s.id}. ${s.en}`, '场景': s.zh, '#': i + 1, English: m.en, '中文': m.zh,
  'Key word': m.words.map(w => w.w).join('; '), '词义': m.words.map(w => w.zh).join('; ')})))));
route();
}
</script>
</body>
</html>
"""


def main():
    cats, errors = parse()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    scen = [s for c in cats for s in c["scenarios"]]
    samples = [m for s in scen for m in s["samples"]]
    words = [w for m in samples for w in m["words"]]
    data = json.dumps(cats, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (PAGE.replace("__DATA__", data).replace("__NSCEN__", str(len(scen)))
            .replace("__NSAMP__", str(len(samples))).replace("__NWORD__", str(len(words))))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT}: {len(cats)} categories, {len(scen)} scenarios, {len(samples)} samples, {len(words)} key words")


if __name__ == "__main__":
    main()
