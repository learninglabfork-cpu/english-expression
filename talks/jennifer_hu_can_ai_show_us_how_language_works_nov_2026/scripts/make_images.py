"""Draw illustrations for the talk 'Can AI show us how language works?'.

Usage: python scripts/make_images.py [out_dir]   (default: site/images)
Every image is drawn from shapes with matplotlib, so no external assets are needed.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import logging
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
from matplotlib import font_manager
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle, Wedge

# Fonts: a CJK font so English + Chinese labels render in one image.
for f in font_manager.findSystemFonts():
    if "wqy-zenhei" in f.lower():
        font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = ["WenQuanYi Zen Hei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
# flat, aliased render: every pixel is one ink, so riso.py separates cleanly
for k in ("patch.antialiased", "lines.antialiased", "text.antialiased"):
    plt.rcParams[k] = False

# Risograph spot-colour inks (see scripts/riso.py); tints become halftone dots.
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso import INKS, PAPER, risograph  # noqa: E402

INK = INKS["black"]
MUTED = INKS["blue"]        # secondary text printed in blue ink
BG = PAPER
BLUE = INKS["blue"]
ORANGE = INKS["orange"]
GREEN = INKS["green"]
MATCHA = "#86cfa3"          # ~50% green tint
BROWN = INKS["brown"]
RED = INKS["fluo_pink"]
YELLOW = INKS["yellow"]
SKIN_1 = "#f9b9d9"          # ~35% fluorescent pink tint
SKIN_2 = "#fbb998"          # ~45% orange tint

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)


def canvas(w=12, h=6.75):
    fig = plt.figure(figsize=(w, h), facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 160)
    ax.set_ylim(0, 90)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def title(ax, en, zh, y=83):
    ax.text(80, y, en, ha="center", va="center", fontsize=21, color=INK, weight="bold")
    ax.text(80, y - 6, zh, ha="center", va="center", fontsize=15, color=MUTED)


def box(ax, x, y, w, h, fc, ec=None, r=2.5, lw=2, alpha=1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec or fc, lw=lw, alpha=alpha))


def arrow(ax, p, q, color=INK, lw=2.5, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=22, color=color,
                                 lw=lw, connectionstyle=f"arc3,rad={rad}"))


def save(fig, name):
    """Render flat colours, then print it Riso-style to a .jpg."""
    flat = OUT / name
    fig.savefig(flat, dpi=260, facecolor=BG)  # 2x, halved after printing
    plt.close(fig)
    dst = flat.with_suffix(".jpg")
    risograph(flat, dst)
    flat.unlink()
    print("wrote", dst)


def head(ax, cx, cy, s=1.0, facing=1, color=SKIN_1):
    """Simple side-profile head; facing=1 looks right, -1 looks left."""
    ax.add_patch(Circle((cx, cy), 9 * s, fc=color, ec=INK, lw=2))
    ax.add_patch(Polygon([(cx + facing * 8.3 * s, cy + 1 * s), (cx + facing * 11 * s, cy - 2 * s),
                          (cx + facing * 8 * s, cy - 3 * s)], fc=color, ec=INK, lw=2))
    ax.add_patch(Circle((cx + facing * 4.5 * s, cy + 2.5 * s), 0.9 * s, fc=INK))
    ax.add_patch(Rectangle((cx - 4 * s, cy - 18 * s), 8 * s, 9.5 * s, fc=color, ec=INK, lw=2))


def bulb(ax, cx, cy, s=1.0):
    ax.add_patch(Circle((cx, cy), 4 * s, fc=YELLOW, ec=INK, lw=2))
    ax.add_patch(Rectangle((cx - 1.8 * s, cy - 6.5 * s), 3.6 * s, 3 * s, fc="#b8b8b8", ec=INK, lw=2))
    for dx, dy in [(-7, 0), (7, 0), (0, 7), (-5, 5), (5, 5)]:
        ax.plot([cx + dx * 0.75 * s, cx + dx * s], [cy + dy * 0.75 * s, cy + dy * s], color=ORANGE, lw=2.5)


# 1 ─ "You are all mind readers"
def img_mind_readers():
    fig, ax = canvas()
    title(ax, "You are all mind readers", "你们每个人都是读心者")
    head(ax, 30, 38, 1.4, 1)
    head(ax, 130, 38, 1.4, -1, color=SKIN_2)
    bulb(ax, 24, 62, 1.2)
    bulb(ax, 136, 62, 1.2)
    for i, r in enumerate([6, 11, 16, 21, 26]):
        ax.add_patch(Wedge((50, 37), r, -35, 35, width=0.9, fc=BLUE, alpha=1 - i * 0.12))
        ax.add_patch(Wedge((110, 37), r, 145, 215, width=0.9, fc=BLUE, alpha=0.4 + i * 0.12))
    import numpy as np
    t = np.linspace(62, 98, 300)
    ax.plot(t, 37 + 3 * np.sin((t - 62) / 2.2), color=BLUE, lw=3)
    ax.text(30, 8, "idea → sounds\n想法 → 声音", ha="center", fontsize=13, color=INK)
    ax.text(80, 12, "just vibrations in the air\n不过是空气中的振动", ha="center", fontsize=13, color=MUTED)
    ax.text(130, 8, "sounds → meaning\n声音 → 意义", ha="center", fontsize=13, color=INK)
    save(fig, "01_mind_readers.png")


# 2 ─ in vivo vs in silico
def img_three_ways():
    fig, ax = canvas()
    title(ax, "How can we experiment on language?", "我们如何对语言做实验？")
    cards = [
        ("Human experiments", "人类实验", "Can't isolate people\nfrom language since birth", "无法让人从出生起\n与语言隔绝", ORANGE, "limited · 受限"),
        ("Animal models", "动物模型", "Animals aren't writing\nsonnets or learning French", "动物不会写十四行诗\n也不会学法语", RED, "not possible · 行不通"),
        ("AI · in silico", "AI · 计算机模拟实验", "Train models on text,\nthen experiment on them", "用文本训练模型，\n再对模型做实验", GREEN, "new option · 新选择"),
    ]
    for i, (en, zh, d_en, d_zh, col, tag) in enumerate(cards):
        x = 8 + i * 50
        box(ax, x, 8, 44, 60, "white", col, lw=3)
        box(ax, x, 58, 44, 10, col, r=2.5)
        ax.text(x + 22, 63, en, ha="center", va="center", fontsize=15, color="white", weight="bold")
        ax.text(x + 22, 52, zh, ha="center", va="center", fontsize=14, color=INK, weight="bold")
        ax.text(x + 22, 40, d_en, ha="center", va="center", fontsize=12, color=INK, linespacing=1.4)
        ax.text(x + 22, 27, d_zh, ha="center", va="center", fontsize=12, color=MUTED, linespacing=1.4)
        mark = "✓" if i == 2 else ("✗" if i == 1 else "~")
        ax.text(x + 22, 14, f"{mark}  {tag}", ha="center", va="center", fontsize=13, color=col, weight="bold")
    save(fig, "02_in_vivo_in_silico.png")


# 3 ─ compositional structure vs scrambled words
def img_structure():
    fig, ax = canvas(12, 7.6)
    ax.set_ylim(0, 101)
    title(ax, "Words → phrases → sentence", "单词 → 短语 → 句子：语言的结构", y=95)
    words = ["The", "green", "walrus", "sneezed", "the", "foam", "off", "my", "matcha", "latte"]
    xs = [8 + i * 16 for i in range(len(words))]
    y_w = 52
    for x, w in zip(xs, words):
        box(ax, x - 7, y_w - 3.5, 14, 7, "white", BLUE, lw=1.8, r=1.5)
        ax.text(x, y_w, w, ha="center", va="center", fontsize=12, color=INK)
    phrases = [((0, 2), "noun phrase\n名词短语", 66), ((3, 3), "verb\n动词", 66), ((4, 5), "noun phrase\n名词短语", 66),
               ((6, 9), "prepositional phrase\n介词短语", 66)]
    mids = []
    for (a, b), lab, y in phrases:
        xm = (xs[a] + xs[b]) / 2
        mids.append(xm)
        for k in range(a, b + 1):
            ax.plot([xs[k], xm], [y_w + 3.5, y - 3], color=BLUE, lw=1.5)
        hw = (xs[b] - xs[a]) / 2 + 7.5
        box(ax, xm - hw, y - 3, 2 * hw, 9, "#f6ef9a", BLUE, lw=1.5, r=1.5)
        ax.text(xm, y + 1.5, lab, ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.1)
    for xm in mids:
        ax.plot([xm, 80], [72, 79], color=BLUE, lw=1.5)
    box(ax, 62, 79, 36, 7, BLUE, r=2)
    ax.text(80, 82.5, "sentence · 句子  ✓", ha="center", va="center", fontsize=13, color="white", weight="bold")
    ax.text(80, 43, "“绿色的海象一个喷嚏，把我抹茶拿铁上的奶泡喷掉了。” — we understand it instantly",
            ha="center", fontsize=12, color=MUTED)

    # scrambled version
    rev = list(reversed([w.lower() for w in words]))
    rev[0] = "Latte"
    y_r = 24
    for x, w in zip(xs, rev):
        box(ax, x - 7, y_r - 3.5, 14, 7, "white", RED, lw=1.8, r=1.5)
        ax.text(x, y_r, w, ha="center", va="center", fontsize=12, color=INK)
    ax.text(80, 12, "✗  Reversed: no structure can be applied → no meaning\n倒过来：无法套用任何结构 → 毫无意义",
            ha="center", va="center", fontsize=13, color=RED, linespacing=1.4)
    ax.plot([2, 158], [36, 36], color="#d9d4ca", lw=1.5, ls="--")
    save(fig, "03_structure.png")


# 4 ─ finite brain, infinite sentences
def img_infinite():
    fig, ax = canvas()
    title(ax, "Finite resources, infinite sentences", "有限的资源，无限的句子")
    ax.add_patch(Ellipse((40, 40), 44, 34, fc=SKIN_1, ec=INK, lw=2.5))
    for dx in (-12, 0, 12):
        ax.plot([40 + dx - 4, 40 + dx + 2, 40 + dx - 2], [52, 42, 30], color=RED, lw=2)
    ax.text(40, 15, "finite words + rules\n有限的单词 + 规则", ha="center", fontsize=13, color=INK)
    arrow(ax, (66, 40), (86, 40), BLUE, lw=3)
    sents = ["The green walrus sneezed…", "A purple cat sang…", "My latte dreamed of…", "Seven owls debated…",
             "绿色的海象打了个喷嚏…", "Il pleut des chats…", "Tomorrow, the moon…"]
    for i, s in enumerate(sents):
        y = 66 - i * 7.5
        ax.text(92 + (i % 2) * 6, y, s, fontsize=12.5, color=[INK, BLUE, RED, GREEN, ORANGE, BLUE, RED][i], va="center")
    ax.text(140, 12, "∞", fontsize=48, color=BLUE, ha="center", va="center")
    save(fig, "04_finite_infinite.png")


# 5 ─ the research recipe
def img_recipe():
    fig, ax = canvas()
    title(ax, "The recipe: learning purely through association", "研究配方：纯粹通过联想学习")
    steps = [
        ("1  Train", "训练", "on books & news\n用书籍和新闻文本", BLUE),
        ("2  Predict", "预测", "next words,\nlike autocomplete\n像手机自动补全", ORANGE),
        ("3  Test", "测试", "which structures\nwere learned?\n学到了哪些结构？", GREEN),
    ]
    for i, (en, zh, d, col) in enumerate(steps):
        x = 10 + i * 50
        box(ax, x, 20, 40, 46, "white", col, lw=3)
        ax.text(x + 20, 58, en, ha="center", va="center", fontsize=17, color=col, weight="bold")
        ax.text(x + 20, 51, zh, ha="center", va="center", fontsize=14, color=INK)
        ax.text(x + 20, 36, d, ha="center", va="center", fontsize=12, color=INK, linespacing=1.4)
        if i < 2:
            arrow(ax, (x + 41, 43), (x + 49, 43), INK)
    # tiny network drawing in step 1 box corner
    ax.text(30, 25, "“green” ✓   “walrus” ✓\n“green walrus” ✗ never seen", ha="center", fontsize=9.5, color=MUTED)
    ax.text(80, 10, "Models are blank slates — nothing forces them to learn structure.\n"
                    "模型是一张白纸——没有任何东西强制它们学习结构。",
            ha="center", va="center", fontsize=12.5, color=INK, linespacing=1.5)
    save(fig, "05_recipe.png")


def walrus(ax, cx, cy, s, body):
    ax.add_patch(Ellipse((cx, cy), 30 * s, 22 * s, fc=body, ec=INK, lw=2))
    ax.add_patch(Circle((cx + 10 * s, cy + 9 * s), 8 * s, fc=body, ec=INK, lw=2))
    ax.add_patch(Ellipse((cx + 14 * s, cy + 6 * s), 9 * s, 6 * s, fc="#fde9a0", ec=INK, lw=1.5))
    for dx in (12, 16):
        ax.add_patch(Polygon([(cx + dx * s, cy + 4 * s), (cx + (dx + 1.5) * s, cy + 4 * s),
                              (cx + (dx + 0.8) * s, cy - 4 * s)], fc="white", ec=INK, lw=1.2))
    ax.add_patch(Circle((cx + 11 * s, cy + 12 * s), 1.1 * s, fc=INK))
    ax.add_patch(Ellipse((cx - 13 * s, cy - 9 * s), 10 * s, 4 * s, angle=-20, fc=body, ec=INK, lw=1.5))


def latte(ax, cx, cy, s, drink):
    ax.add_patch(Polygon([(cx - 6 * s, cy + 7 * s), (cx + 6 * s, cy + 7 * s), (cx + 4.5 * s, cy - 7 * s),
                          (cx - 4.5 * s, cy - 7 * s)], fc=drink, ec=INK, lw=2))
    ax.add_patch(Ellipse((cx, cy + 7 * s), 12 * s, 3 * s, fc="#fdf6e6", ec=INK, lw=1.5))
    ax.add_patch(Wedge((cx + 6 * s, cy + 1 * s), 3.2 * s, -90, 90, width=1 * s, fc=INK))


# 6 ─ association failure
def img_walrus_fail():
    fig, ax = canvas()
    title(ax, "When associations beat structure", "当联想压倒了结构")
    ax.text(80, 68, "Prompt · 提示词：“a green walrus sneezing the foam off a matcha latte”",
            ha="center", fontsize=12.5, color=INK, style="italic")
    for x0, col, label, zh in [(6, GREEN, "Asked for · 想要的", "绿色的海象 + 绿色抹茶拿铁"),
                               (84, RED, "What the model gave · 模型给出的", "✗ 棕色的海象 + 绿色抹茶拿铁")]:
        box(ax, x0, 13, 70, 49, "white", col, lw=3)
        ax.text(x0 + 35, 56, label, ha="center", fontsize=13.5, color=col, weight="bold")
        ax.text(x0 + 35, 16, zh, ha="center", fontsize=12.5, color=INK)
    walrus(ax, 30, 33, 0.95, GREEN)
    latte(ax, 62, 27, 1.0, MATCHA)
    for k in range(4):
        ax.add_patch(Circle((50 + k * 2.5, 41 - k * 1.5), 1.2, fc="white", ec=MUTED, lw=1))
    walrus(ax, 108, 33, 0.95, BROWN)
    latte(ax, 140, 27, 1.0, MATCHA)
    ax.text(80, 1.5, "Internet data: brown walruses, green matcha → strongest associations win\n"
                   "网上数据：海象多为棕色、抹茶多为绿色 → 最强的联想胜出",
            ha="center", va="bottom", fontsize=11, color=MUTED, linespacing=1.4)
    save(fig, "06_walrus_association.png")


# 7 ─ data gap: humans get more from less
def img_data_gap():
    fig = plt.figure(figsize=(12, 6.75), facecolor=BG)
    ax = fig.add_axes([0.2, 0.2, 0.66, 0.52], facecolor=BG)
    vals = [100e6, 200e9]
    labels = ["10-year-old child\n10 岁儿童", "GPT-3 training data\nGPT-3 训练数据"]
    ax.barh([1, 0], vals, height=0.42, color=[ORANGE, BLUE])
    ax.set_yticks([1, 0], labels, fontsize=13, color=INK)
    ax.set_xlim(0, 225e9)
    ax.set_xticks([0, 50e9, 100e9, 150e9, 200e9], ["0", "50B", "100B", "150B", "200B"], fontsize=11, color=MUTED)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#cfc9bd")
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="x", color="#e7e2d8", lw=1)
    ax.set_axisbelow(True)
    ax.text(3e9, 1, "≈ 100 million words · 约 1 亿个单词 (barely visible · 几乎看不见)",
            va="center", fontsize=12.5, color=INK)
    ax.text(202e9, 0, "200 billion tokens\n2000 亿词元", va="center", fontsize=12.5, color=INK)
    ax.set_xlabel("words / tokens of text seen · 接触到的文本量（单词 / 词元）", fontsize=12, color=MUTED)
    fig.text(0.5, 0.9, "Humans get more from less", ha="center", fontsize=21, color=INK, weight="bold")
    fig.text(0.5, 0.83, "人类以少获多：GPT-3 的训练数据 ≈ 2,000 倍，相当于人类 2 万年的阅读量",
             ha="center", fontsize=14, color=MUTED)
    fig.text(0.5, 0.05, "Sources: figures as stated in the talk (≈100M words by age 10; GPT-3 ≈ 200B tokens).",
             ha="center", fontsize=10, color=MUTED)
    save(fig, "07_data_gap.png")


# 8 ─ questions to ask next time you use AI
def img_questions():
    fig, ax = canvas()
    title(ax, "Next time you talk to an AI, ask yourself…", "下次与 AI 互动时，问问自己……")
    qs = [("What feels like\nhuman intelligence?", "哪些行为像人类智能？", BLUE),
          ("How did the model\nlearn these behaviors?", "它是如何学会的？", ORANGE),
          ("What does that say about\nits biases & limits?", "这揭示了哪些偏见与局限？", GREEN)]
    for i, (en, zh, col) in enumerate(qs):
        x = 8 + i * 50
        box(ax, x, 16, 44, 50, "white", col, lw=3)
        ax.add_patch(Circle((x + 22, 54), 6, fc=col))
        ax.text(x + 22, 54, "?", ha="center", va="center", fontsize=24, color="white", weight="bold")
        ax.text(x + 22, 37, en, ha="center", va="center", fontsize=13, color=INK, linespacing=1.4)
        ax.text(x + 22, 23, zh, ha="center", va="center", fontsize=13, color=MUTED)
    ax.text(80, 7, "Not a magical oracle or black box · 不是神奇的先知，也不是黑箱", ha="center",
            fontsize=13, color=INK, weight="bold")
    save(fig, "08_questions.png")


if __name__ == "__main__":
    img_mind_readers()
    img_three_ways()
    img_structure()
    img_infinite()
    img_recipe()
    img_walrus_fail()
    img_data_gap()
    img_questions()
