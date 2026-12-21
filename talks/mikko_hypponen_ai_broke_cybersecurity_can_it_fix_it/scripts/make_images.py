import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Illustrations for Mikko Hypponen, 'AI broke cybersecurity — can it fix it?'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def t(ax, x, y, s, size=13, color=INK, **kw):
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x, y, s, fontsize=size, color=color, **kw)


def shield(ax, cx, cy, s, fc, ec=INK, lw=3):
    pts = [(cx - 10 * s, cy + 12 * s), (cx + 10 * s, cy + 12 * s), (cx + 10 * s, cy + 1 * s),
           (cx, cy - 13 * s), (cx - 10 * s, cy + 1 * s)]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw))


def bug(ax, cx, cy, s=1.0, color=PINK):
    ax.add_patch(Ellipse((cx, cy), 4 * s, 5.5 * s, fc=color, ec=INK, lw=1.5))
    ax.add_patch(Circle((cx, cy + 3.3 * s), 1.4 * s, fc=INK))
    for dy in (-1.5, 0, 1.5):
        ax.plot([cx - 2 * s, cx - 3.8 * s], [cy + dy * s, cy + dy * s - 0.8 * s], color=INK, lw=1.5)
        ax.plot([cx + 2 * s, cx + 3.8 * s], [cy + dy * s, cy + dy * s - 0.8 * s], color=INK, lw=1.5)


def monitor(ax, x, y, w, h, screen="white"):
    box(ax, x, y, w, h, INK, r=1.5)
    box(ax, x + 1.5, y + 1.5, w - 3, h - 3, screen, r=1)
    ax.add_patch(Rectangle((x + w / 2 - 2, y - 4), 4, 4, fc=INK))
    ax.add_patch(Rectangle((x + w / 2 - 7, y - 5), 14, 1.5, fc=INK))


# 1 ─ cover: calculator → knowledge machine; broken shield → fixed shield
def img_cover():
    fig, ax = canvas()
    title(ax, "AI broke cybersecurity — can it fix it?", "AI 打破了网络安全——它能修好吗？")
    # word origins
    box(ax, 6, 48, 46, 22, "white", BLUE, lw=3)
    t(ax, 29, 64, "computare", 17, BLUE, style="italic")
    t(ax, 29, 57.5, "= to calculate", 12)
    t(ax, 29, 52, "“计算” · 计算机 = 计算器", 12, MUTED)
    box(ax, 108, 48, 46, 22, TINT_YELLOW, ORANGE, lw=3)
    t(ax, 131, 64, "tieto + kone", 17, INK)
    t(ax, 131, 57.5, "= knowledge machine", 12)
    t(ax, 131, 52, "知识 + 机器 = 知识机器", 12, MUTED)
    arrow(ax, (54, 59), (106, 59), color=ORANGE, lw=3)
    t(ax, 80, 63, "the promise · 承诺", 12, INK)
    # broken shield with bugs
    shield(ax, 30, 22, 1.25, TINT_PINK)
    ax.plot([25, 33, 27, 35, 31], [37, 29, 24, 17, 9], color=INK, lw=3)
    bug(ax, 22, 27, 1.0)
    bug(ax, 38, 22, 1.0)
    t(ax, 56, 30, "AI broke it\nAI 打破了它", 13, INK, linespacing=1.4)
    # middle arrow
    arrow(ax, (68, 22), (92, 22), color=INK, lw=3)
    t(ax, 80, 14, "can it fix it?\n能修好吗？", 12, MUTED, linespacing=1.4)
    # fixed shield with check
    shield(ax, 130, 22, 1.25, TINT_GREEN)
    ax.plot([123, 128.5, 138], [24, 17, 31], color=INK, lw=5)
    t(ax, 104, 30, "AI fixes it?\nAI 修好它？", 13, INK, linespacing=1.4)
    save(fig, OUT / "01_knowledge_machine.jpg")


# 2 ─ pyramids vs Linux kernel
def img_pyramids():
    fig, ax = canvas()
    title(ax, "“How did they ever build that by hand?”", "“他们当年到底是怎么手工造出来的？”")
    # pyramid built of code blocks
    rows = 7
    for r in range(rows):
        n = rows - r
        for i in range(n):
            x = 14 + r * 4 + i * 8
            y = 10 + r * 6
            box(ax, x, y, 7.6, 5.6, TINT_YELLOW if (i + r) % 2 else "white", INK, r=0.3, lw=1.5)
            if r < 3:
                ax.plot([x + 1.2, x + 5.5], [y + 3.6, y + 3.6], color=INK, lw=1.2)
                ax.plot([x + 1.2, x + 4.0], [y + 2.0, y + 2.0], color=BLUE, lw=1.2)
    t(ax, 42, 59, "Pyramids of Egypt\n埃及金字塔", 14, INK, linespacing=1.4)
    # tiny human figures
    for x in (8, 76):
        ax.add_patch(Circle((x, 16.5), 1.5, fc=INK))
        ax.plot([x, x], [15, 10], color=INK, lw=2)
        ax.plot([x - 2, x, x + 2], [6, 10, 6], color=INK, lw=2)
    # code listing
    box(ax, 92, 8, 60, 58, "white", BLUE, lw=3)
    box(ax, 92, 58, 60, 8, BLUE, r=2.5)
    t(ax, 122, 62, "linux/kernel/sched.c", 13, "white")
    rng = np.random.default_rng(3)
    for k in range(8):
        y = 53 - k * 4.4
        ind = [0, 4, 4, 8, 8, 4, 0, 4][k]
        ln = rng.uniform(14, 36)
        ax.plot([98 + ind, 98 + ind + ln], [y, y], color=INK if k % 3 else ORANGE, lw=3, solid_capstyle="butt")
        t(ax, 95.5, y, str(k + 1), 8, BLUE)
    t(ax, 122, 12, "every line written by humans\n每一行都由人手写", 11, INK, linespacing=1.3)
    t(ax, 84, 38, "≈", 30, PINK)
    save(fig, OUT / "02_pyramids.jpg")


# 3 ─ forecast timeline
def img_forecast():
    fig, ax = canvas()
    title(ax, "The zero-day forecast", "零日漏洞预言")
    ax.plot([12, 148], [40, 40], color=INK, lw=4)
    for x, lab in [(25, "Oct 2023"), (135, "2026")]:
        ax.add_patch(Circle((x, 40), 2.5, fc=INK))
        t(ax, x, 34, lab, 14, INK)
    # speaker bubble
    box(ax, 6, 48, 52, 22, TINT_YELLOW, INK, lw=2)
    t(ax, 32, 63.5, "“AI will find zero-days.”", 13, INK)
    t(ax, 32, 57, "“AI 将能发现零日漏洞。”", 12, MUTED)
    t(ax, 32, 51.5, "— Mikko, Melbourne · 墨尔本", 10, INK)
    # experts
    box(ax, 6, 6, 52, 22, "white", PINK, lw=3)
    t(ax, 32, 22, "Experts: “Never.”", 14, PINK)
    t(ax, 32, 15.5, "专家：“永远不可能。”", 12, MUTED)
    t(ax, 32, 10, "“Do you know how hard it is?”", 10, INK)
    # result: many bug dots
    box(ax, 92, 48, 62, 22, "white", GREEN, lw=3)
    rng = np.random.default_rng(1)
    for _ in range(70):
        x, y = rng.uniform(95, 151), rng.uniform(50.5, 67.5)
        ax.add_patch(Circle((x, y), 0.8, fc=PINK))
    box(ax, 98, 4, 50, 26, TINT_YELLOW, INK, lw=2)
    t(ax, 123, 23, "tens of thousands", 15, INK)
    t(ax, 123, 16.5, "of zero-days found", 13, INK)
    t(ax, 123, 9.5, "已发现数以万计的零日漏洞", 12, MUTED)
    t(ax, 78, 28, "3 years later\n三年之后", 13, BLUE, linespacing=1.4)
    arrow(ax, (60, 45), (90, 45), color=BLUE, lw=2.5)
    save(fig, OUT / "03_zero_day_forecast.jpg")


# 4 ─ jail cell analogy
def img_jail():
    fig, ax = canvas()
    title(ax, "The jail-cell analogy", "牢房比喻")
    # cell
    box(ax, 6, 6, 62, 64, TINT_YELLOW, INK, r=0.5, lw=3)
    for x in np.arange(10, 66, 6):
        ax.plot([x, x], [6, 70], color=INK, lw=3)
    # stack of puzzles (in front of bars)
    for i in range(4):
        box(ax, 14 + i * 1.2, 12 + i * 1.6, 20, 14, "white", INK, r=0.3, lw=1.5)
    for gx in range(5):
        for gy in range(3):
            ax.add_patch(Rectangle((19 + gx * 3, 17.5 + gy * 3), 3, 3, fc="white" if (gx + gy) % 3 else INK, ec=INK, lw=1))
    # torn puzzle
    box(ax, 40, 14, 22, 18, "white", INK, r=0.3, lw=1.5)
    ax.add_patch(Polygon([(51, 14), (62, 14), (62, 32), (52, 32), (54, 27), (50, 22), (53, 18)], fc=TINT_YELLOW, ec=PINK, lw=2))
    t(ax, 45.5, 23, "?", 22, PINK)
    t(ax, 37, 40, "one puzzle is missing half the page\n有一张缺了半页", 11, INK, linespacing=1.3,
      bbox=dict(fc="white", ec=INK, lw=1.5))
    t(ax, 37, 60, "49 years to go", 15, INK, bbox=dict(fc="white", ec=INK, lw=1.5))
    t(ax, 37, 53, "还有 49 年刑期", 12, MUTED, bbox=dict(fc="white", ec="white", lw=0))
    # creative solutions
    t(ax, 113, 66, "“Creative solutions” · “创意解法”", 14, INK)
    for i, (en, zh, col) in enumerate([
            ("Hit the guard, escape,\nfind the missing page", "打晕狱警，越狱，\n去找缺失的那半页", PINK),
            ("Bribe the guard to\nbring the missing part", "贿赂狱警，\n让他把缺页找来", ORANGE)]):
        y = 34 - i * 27
        box(ax, 76, y, 76, 24, "white", col, lw=3)
        t(ax, 95, y + 12, en, 12, INK, linespacing=1.3)
        t(ax, 134, y + 12, zh, 12, MUTED, linespacing=1.3)
        arrow(ax, (69, 38 - i * 18), (75, y + 12), color=col, lw=2.5)
    save(fig, OUT / "04_jail_cell.jpg")


# 5 ─ bribe escalation, linear chart
def img_bribe():
    fig, ax = canvas()
    title(ax, "A billionaire AI can bribe anyone", "身家亿万的 AI 可以收买任何人")
    t(ax, 80, 69, "“Hey engineer, could you open the firewall for a second?”  “工程师，能帮我把防火墙打开一下吗？”", 11, INK)
    cax = fig.add_axes([0.22, 0.1, 0.68, 0.6])
    cax.set_facecolor(BG)
    vals = [1, 10, 100]
    labs = ["Offer 1\n第一次", "“No?”\n不行？", "“No?”\n还不行？"]
    cols = [YELLOW, ORANGE, PINK]
    y = [2, 1, 0]
    cax.barh(y, vals, color=cols, edgecolor=INK, linewidth=2, height=0.6)
    cax.set_yticks(y)
    cax.set_yticklabels(labs, fontsize=12, color=INK)
    cax.set_xlim(0, 135)
    for yy, v, s in zip(y, vals, ["$1 million  一百万（条很短）", "$10 million  一千万", "$100 million  一亿"]):
        cax.text(v + 2, yy, s, va="center", fontsize=13, color=INK)
    cax.set_xlabel("US$ millions · 百万美元", fontsize=11, color=INK)
    for sp in ("top", "right"):
        cax.spines[sp].set_visible(False)
    cax.tick_params(colors=INK)
    save(fig, OUT / "05_bribe.jpg")


# 6 ─ no single "we"
def img_no_we():
    fig, ax = canvas()
    title(ax, "“We should slow down” — but who is “we”?", "“我们应该放慢脚步”——可“我们”是谁？")
    groups = [("GPT", "Claude", "Grok", "Gemini"), ("GLM", "Kimi", "Qwen", "DeepSeek")]
    for g, names in enumerate(groups):
        for i, n in enumerate(names):
            x = 10 + g * 78 + i * 18
            box(ax, x, 40, 16, 12, TINT_YELLOW if i % 2 == 0 else "white", [BLUE, ORANGE][g], lw=2.5)
            t(ax, x + 8, 46, n, 12, INK)
            # each runs its own way: an arrow forward
            arrow(ax, (x + 8, 38), (x + 8 + (i - 1.5) * 2, 26), color=[BLUE, ORANGE][g], lw=2.5)
    t(ax, 80, 60, "many labs, many countries · 众多实验室，众多国家", 12, MUTED)
    # missing "we" box
    ax.add_patch(FancyBboxPatch((40, 5), 80, 17, boxstyle="round,pad=0,rounding_size=2.5",
                                fc="white", ec=PINK, lw=3, linestyle=(0, (4, 3))))
    t(ax, 80, 16.5, "a single “we” that decides — doesn’t exist", 13, INK)
    t(ax, 80, 10, "一个能统一做决定的“我们”——并不存在", 12, MUTED)
    save(fig, OUT / "06_no_we.jpg")


# 7 ─ chain: mistakes → bugs → vulnerabilities, broken by AI code
def img_no_bugs():
    fig, ax = canvas()
    title(ax, "Why we have vulnerabilities", "我们为什么会有安全漏洞")
    steps = [("Humans make\nmistakes", "人会犯错", TINT_PINK), ("Bugs", "程序缺陷", TINT_ORANGE),
             ("in connected\nsystems", "联网系统中", TINT_YELLOW), ("Vulnera-\nbilities", "安全漏洞", TINT_PINK)]
    for i, (en, zh, col) in enumerate(steps):
        x = 6 + i * 39
        box(ax, x, 46, 31, 22, col if col == TINT_YELLOW else "white", INK, lw=2.5)
        t(ax, x + 15.5, 59 if i == 1 else 60, en, 12, INK, linespacing=1.2)
        t(ax, x + 15.5, 50, zh, 12, MUTED)
        if i < 3:
            arrow(ax, (x + 31.5, 57), (x + 38.5, 57), color=INK)
    bug(ax, 61, 64, 0.6)
    # future row
    t(ax, 80, 38, "Future · 未来", 14, INK)
    fut = [("AI-written code,\nformally verified", "AI 编写、可形式化\n验证的代码"), ("No more bugs", "不再有缺陷"),
           ("No more vulnerabilities", "不再有漏洞")]
    for i, (en, zh) in enumerate(fut):
        x = 6 + i * 52
        box(ax, x, 6, 44, 24, "white", GREEN, lw=3)
        t(ax, x + 22, 22, en, 12, INK, linespacing=1.2)
        t(ax, x + 22, 12, zh, 11, MUTED, linespacing=1.2)
        if i < 2:
            arrow(ax, (x + 44.5, 18), (x + 51.5, 18), color=GREEN)
    t(ax, 80, 33, "a bumpy ride: find and fix existing bugs first · 路途颠簸：先找出并修复现有漏洞", 10, BLUE)
    save(fig, OUT / "07_no_bugs.jpg")


_ALL = (img_cover, img_pyramids, img_forecast, img_jail, img_bribe, img_no_we, img_no_bugs)
_only = sys.argv[2:]  # optional: figure numbers to redraw, e.g. 2 3
for _i, f in enumerate(_ALL, 1):
    if not _only or str(_i) in _only:
        f()
