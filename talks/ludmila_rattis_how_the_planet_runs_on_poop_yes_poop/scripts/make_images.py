import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Risograph illustrations for 'How the planet runs on poop (yes, poop)' by Ludmila Rattis.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)


# ── small drawing helpers ──────────────────────────────────────────────
def poop(ax, cx, cy, s=1.0, color=BROWN):
    for i, (w, h) in enumerate([(12, 4.2), (9, 3.6), (6, 3.2)]):
        ax.add_patch(Ellipse((cx, cy + i * 3.0 * s), w * s, h * s, fc=color, ec=INK, lw=1.5))
    ax.add_patch(Polygon([(cx - 1.4 * s, cy + 7.6 * s), (cx + 1.4 * s, cy + 7.6 * s), (cx + 0.3 * s, cy + 10 * s)],
                         fc=color, ec=INK, lw=1.5))


def seedling(ax, x, y, s=1.0):
    ax.plot([x, x], [y, y + 5 * s], color=GREEN, lw=2.5)
    ax.add_patch(Ellipse((x - 1.8 * s, y + 5.5 * s), 3.6 * s, 1.8 * s, angle=25, fc=GREEN, ec=INK, lw=1))
    ax.add_patch(Ellipse((x + 1.8 * s, y + 5.5 * s), 3.6 * s, 1.8 * s, angle=-25, fc=GREEN, ec=INK, lw=1))


def tree(ax, x, y, s=1.0, crown=GREEN, fruit=True):
    ax.add_patch(Rectangle((x - 1.2 * s, y), 2.4 * s, 9 * s, fc=BROWN, ec=INK, lw=1.5))
    ax.add_patch(Circle((x, y + 13 * s), 7 * s, fc=crown, ec=INK, lw=1.5))
    if fruit:
        for dx, dy in [(-3, 14), (2.5, 16), (3, 11), (-1.5, 10)]:
            ax.add_patch(Circle((x + dx * s, y + dy * s), 1.1 * s, fc=ORANGE, ec=INK, lw=1))


def tapir(ax, cx, cy, s=1.0, color=INK):
    ax.add_patch(Ellipse((cx, cy), 26 * s, 13 * s, fc=color, ec=INK, lw=2))
    ax.add_patch(Ellipse((cx + 14 * s, cy + 1 * s), 10 * s, 8 * s, fc=color, ec=INK, lw=2))
    ax.add_patch(Polygon([(cx + 18 * s, cy + 3 * s), (cx + 24 * s, cy + 0.5 * s), (cx + 24 * s, cy - 1.5 * s),
                          (cx + 18 * s, cy - 2 * s)], fc=color, ec=INK, lw=2))
    ax.add_patch(Ellipse((cx + 11 * s, cy + 5.5 * s), 3 * s, 4 * s, fc=color, ec=INK, lw=1.5))
    ax.add_patch(Circle((cx + 15.5 * s, cy + 2.5 * s), 0.9 * s, fc="white"))
    for dx in (-9, -4, 4, 9):
        ax.add_patch(Rectangle((cx + dx * s - 1.4 * s, cy - 10.5 * s), 2.8 * s, 6 * s, fc=color, ec=INK, lw=1.5))


def fish(ax, cx, cy, s=1.0, body=GREEN, fin=PINK, facing=1):
    s0 = s
    f = facing
    P = lambda pts: [(cx + f * x * s, cy + y * s) for x, y in pts]
    ax.add_patch(Ellipse((cx, cy), 22 * s, 11 * s, fc=body, ec=INK, lw=2))
    ax.add_patch(Polygon(P([(-10, 0), (-17, 6), (-17, -6)]), fc=fin, ec=INK, lw=2))
    ax.add_patch(Polygon(P([(9.5, 2), (14, 0), (9.5, -2)]), fc="white", ec=INK, lw=1.5))  # parrot-like beak
    ax.add_patch(Circle((cx + f * 6 * s, cy + 2 * s), 1.1 * s, fc=INK))
    ax.add_patch(Polygon(P([(-3, 5), (3, 5), (-1, 9)]), fc=fin, ec=INK, lw=1.5))


def whale(ax, cx, cy, s=1.0, angle=0):
    t = np.radians(angle)
    rot = lambda pts: [(cx + (x * np.cos(t) - y * np.sin(t)) * s, cy + (x * np.sin(t) + y * np.cos(t)) * s)
                       for x, y in pts]
    ax.add_patch(Ellipse((cx, cy), 34 * s, 12 * s, angle=angle, fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Polygon(rot([(-16, 0), (-24, 6), (-22, 0), (-24, -6)]), fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Polygon(rot([(2, -4), (8, -11), (10, -4)]), fc=BLUE, ec=INK, lw=1.5))
    ex, ey = rot([(11, 1.5)])[0]
    ax.add_patch(Circle((ex, ey), 0.9 * s, fc="white"))


def bacterium(ax, x, y, s=1.0, angle=0):
    ax.add_patch(FancyBboxPatch((x - 3 * s, y - 1.2 * s), 6 * s, 2.4 * s,
                                boxstyle=f"round,pad=0,rounding_size={1.2 * s}", fc=GREEN, ec=INK, lw=1.5))


def bubble(ax, x, y, r=2.2, label=True):
    ax.add_patch(Circle((x, y), r, fc="white", ec=BLUE, lw=1.8))
    if label:
        ax.text(x, y, "O₂", ha="center", va="center", fontsize=8, color=BLUE)


def earth(ax, cx, cy, r):
    ax.add_patch(Circle((cx, cy), r, fc=BLUE, ec=INK, lw=2.5))
    for dx, dy, w, h, a in [(-5, 5, 12, 8, 20), (6, -4, 10, 12, -30), (-3, -9, 6, 4, 0), (8, 8, 5, 4, 0)]:
        ax.add_patch(Ellipse((cx + dx * r / 16, cy + dy * r / 16), w * r / 16, h * r / 16, angle=a,
                             fc=GREEN, ec=INK, lw=1.5))


def label(ax, x, y, en, zh, size=12, color=INK, ha="center", gap=4.2):
    ax.text(x, y, en, ha=ha, va="center", fontsize=size, color=color)
    ax.text(x, y - gap, zh, ha=ha, va="center", fontsize=size - 1, color=MUTED)


# 1 ─ cover: one cycle, four poop stories
def img_cover():
    fig, ax = canvas()
    title(ax, "The planet runs on poop", "地球靠便便运转：“废物”让生命循环不息")
    earth(ax, 80, 40, 15)
    cards = [  # x, y, en, zh, icon
        (4, 46, "Bacteria fart → oxygen", "细菌的屁 → 氧气", "bact"),
        (116, 46, "Tapir poop → new trees", "貘的便便 → 新树", "tapir"),
        (116, 8, "Whale poop → food at surface", "鲸鱼便便 → 表层养分", "whale"),
        (4, 8, "Fish poop → beach sand", "鱼的便便 → 海滩沙子", "fish"),
    ]
    for x, y, en, zh, icon in cards:
        box(ax, x, y, 40, 24, "white", INK, lw=2)
        ax.text(x + 20, y + 7, en, ha="center", va="center", fontsize=10.5, color=INK)
        ax.text(x + 20, y + 3, zh, ha="center", va="center", fontsize=10, color=MUTED)
        cx, cy = x + 20, y + 16
        if icon == "bact":
            for dx, dy in [(-8, 0), (-2, 2), (-6, -3)]:
                bacterium(ax, cx + dx, cy + dy, 0.9)
            for dx, dy in [(4, 1), (9, 3), (13, -1)]:
                bubble(ax, cx + dx, cy + dy, 2.0)
        elif icon == "tapir":
            tapir(ax, cx - 8, cy + 1, 0.42)
            poop(ax, cx + 6, cy - 3.5, 0.5)
            seedling(ax, cx + 6, cy + 1, 0.6)
            tree(ax, cx + 14, cy - 4.5, 0.42, fruit=False)
        elif icon == "whale":
            whale(ax, cx - 4, cy + 1, 0.45)
            for dx, dy, r in [(8, -2, 2.2), (11, 1, 1.8), (13, -3, 1.6), (9.5, 2.5, 1.3)]:
                ax.add_patch(Circle((cx + dx, cy + dy), r, fc=ORANGE, ec=BROWN, lw=1))
        else:
            fish(ax, cx - 5, cy + 1, 0.42)
            for k in range(7):
                ax.add_patch(Circle((cx + 2 + k * 1.6, cy - 2 - (k % 2) * 1.0), 0.6, fc=BROWN))
            ax.add_patch(Polygon([(cx + 4, cy - 5), (cx + 16, cy - 5), (cx + 10, cy - 1)], fc=TINT_ORANGE,
                                 ec=INK, lw=1))
    # cycle arrows around the Earth
    arrow(ax, (45, 62), (115, 62), INK, rad=-0.25)
    arrow(ax, (140, 45), (140, 33), INK)
    arrow(ax, (115, 16), (45, 16), INK, rad=-0.25)
    arrow(ax, (20, 33), (20, 45), INK)
    box(ax, 59, 18.5, 42, 4.5, TINT_YELLOW, r=1.2)
    ax.text(80, 20.75, "waste = a resource for life · 废物即资源", ha="center", va="center", fontsize=10, color=INK)
    save(fig, OUT / "01_planet_runs_on_poop.jpg")


# 2 ─ oxygen began as a bacteria fart
def img_oxygen():
    fig, ax = canvas()
    title(ax, "Oxygen began as a bacteria fart", "氧气最初是细菌放的“屁”")
    panels = [(6, "1 · Make food from sunlight", "利用阳光制造食物"),
              (58, "2 · O₂ builds up in the air", "氧气在大气中慢慢积累"),
              (110, "3 · You breathe it today", "今天你正在呼吸它")]
    for x, en, zh in panels:
        box(ax, x, 22, 44, 48, "white", BLUE, lw=2.5)
        ax.text(x + 22, 65, en, ha="center", va="center", fontsize=11.5, color=INK)
        ax.text(x + 22, 60.5, zh, ha="center", va="center", fontsize=11, color=MUTED)
    # panel 1: sun, bacteria, bubbles
    ax.add_patch(Circle((16, 50), 5, fc=YELLOW, ec=INK, lw=1.5))
    for a in range(0, 360, 45):
        r = np.radians(a)
        ax.plot([16 + 6.5 * np.cos(r), 16 + 8.5 * np.cos(r)], [50 + 6.5 * np.sin(r), 50 + 8.5 * np.sin(r)],
                color=ORANGE, lw=2)
    for bx, by in [(26, 34), (34, 30), (30, 38), (40, 34)]:
        bacterium(ax, bx, by, 1.0)
    for bx, by in [(36, 44), (42, 49), (34, 52)]:
        bubble(ax, bx, by, 2.4)
    ax.text(28, 26, "byproduct: O₂ · 副产品：氧气", ha="center", va="center", fontsize=10, color=GREEN)
    # panel 2: atmosphere jars filling over time
    for i, n in enumerate([3, 8, 16]):
        x0 = 62 + i * 13.5
        ax.add_patch(Rectangle((x0, 28), 10, 26, fc="white", ec=INK, lw=1.5))
        rng = np.random.default_rng(i + 2)
        for k in range(n):
            bubble(ax, x0 + 2 + (k % 3) * 3, 30.5 + (k // 3) * 4.3, 1.3, label=False)
    ax.text(80, 25, "over hundreds of millions of years · 历经数亿年", ha="center", va="center",
            fontsize=9.5, color=INK)
    # panel 3: a person breathing in
    ax.add_patch(Circle((128, 44), 8, fc=TINT_PINK, ec=INK, lw=2))
    ax.add_patch(Polygon([(135.5, 45), (138.5, 42), (135.5, 41)], fc=TINT_PINK, ec=INK, lw=2))
    ax.add_patch(Circle((131, 47), 0.9, fc=INK))
    ax.add_patch(Rectangle((124.5, 28), 7, 8.5, fc=TINT_PINK, ec=INK, lw=2))
    for bx, by in [(146, 46), (143, 40), (148, 36)]:
        bubble(ax, bx, by, 2.2)
    arrow(ax, (141, 43), (137.5, 43), BLUE, lw=2)
    # timeline
    ax.plot([8, 152], [13, 13], color=INK, lw=2.5)
    for x, en, zh in [(28, "≈2.5 billion years ago", "约 25 亿年前"), (80, "hundreds of millions of years", "数亿年"),
                      (132, "right now", "此刻")]:
        ax.add_patch(Circle((x, 13), 1.4, fc=ORANGE, ec=INK, lw=1.2))
        ax.text(x, 8.5, en, ha="center", va="center", fontsize=10.5, color=INK)
        ax.text(x, 4.3, zh, ha="center", va="center", fontsize=10, color=MUTED)
    arrow(ax, (150, 13), (157, 13), INK)
    save(fig, OUT / "02_bacteria_oxygen.jpg")


# 3 ─ parrotfish turn coral into beach sand
def img_parrotfish():
    fig, ax = canvas()
    title(ax, "Beaches are made of fish poop", "海滩上的沙子，有一部分是鱼的便便")
    # coral
    for x0, h in [(12, 26), (20, 34), (28, 22)]:
        ax.plot([x0, x0], [22, 22 + h], color=PINK, lw=6, solid_capstyle="round")
        for k, dy in enumerate(range(8, h, 7)):
            d = 5 if k % 2 else -5
            ax.plot([x0, x0 + d], [22 + dy, 22 + dy + 4], color=PINK, lw=4, solid_capstyle="round")
    label(ax, 21, 14, "1 · bites coral", "啃食珊瑚", size=12)
    fish(ax, 56, 46, 1.25, facing=-1)
    ax.text(56, 34, "parrotfish · 鹦嘴鱼", ha="center", va="center", fontsize=12, color=INK)
    label(ax, 62, 14, "2 · grinds it, poops sand", "磨碎后拉出沙子", size=12)
    # sand stream from the tail to the beach
    rng = np.random.default_rng(3)
    for k in range(70):
        t = rng.random()
        x = 78 + t * 28 + rng.normal(0, 1.0)
        y = 44 - t * 17 + rng.normal(0, 1.3)
        ax.add_patch(Circle((x, y), 0.55, fc=BROWN))
    # beach + sand castle
    ax.add_patch(Polygon([(98, 22), (158, 22), (158, 28), (104, 26)], fc=TINT_ORANGE, ec=INK, lw=1.5))
    cx = 132
    ax.add_patch(Rectangle((cx - 12, 27), 24, 12, fc=TINT_ORANGE, ec=INK, lw=2))
    ax.add_patch(Rectangle((cx - 5, 39), 10, 9, fc=TINT_ORANGE, ec=INK, lw=2))
    for dx in (-12, -6.5, 1, 6.5):
        ax.add_patch(Rectangle((cx + dx, 39), 5.5, 2.5, fc=TINT_ORANGE, ec=INK, lw=1.5))
    ax.add_patch(Rectangle((cx - 2, 27), 4, 6, fc=BROWN, ec=INK, lw=1.5))
    ax.plot([cx, cx], [48, 55], color=INK, lw=1.5)
    ax.add_patch(Polygon([(cx, 55), (cx + 6, 53), (cx, 51)], fc=PINK, ec=INK, lw=1.2))
    label(ax, 132, 14, "3 · we build castles with it", "我们用它堆沙堡", size=12)
    box(ax, 22, 63, 116, 7, TINT_YELLOW, r=1.5)
    ax.text(80, 66.5, "One big parrotfish: ≈1,000 lb (≈450 kg) of sand a year — not “4,000 grains”!",
            ha="center", va="center", fontsize=11, color=INK)
    ax.text(80, 4, "一条大鹦嘴鱼一年能产出约 1000 磅（约 450 公斤）沙子", ha="center", va="center",
            fontsize=11.5, color=INK)
    save(fig, OUT / "03_parrotfish_sand.jpg")


# 4 ─ the whale pump
def img_whale():
    fig, ax = canvas()
    title(ax, "Whales lift nutrients to the surface", "鲸鱼把深海养分带到海面")
    xs = np.linspace(0, 160, 200)
    ax.plot(xs, 70 + 0.8 * np.sin(xs / 3), color=BLUE, lw=2.5)
    ax.add_patch(Polygon([(0, 4), (160, 4), (160, 9)] + [(x, 9 + 2 * np.sin(x / 9)) for x in np.linspace(160, 0, 40)],
                         fc=BROWN, ec=INK, lw=1.5))
    # nutrients on the bottom
    rng = np.random.default_rng(7)
    for k in range(40):
        ax.add_patch(Circle((rng.uniform(4, 156), rng.uniform(12, 16)), 0.8, fc=ORANGE, ec=INK, lw=0.6))
    ax.text(4, 66, "sunlit surface · 阳光照射的表层", ha="left", va="center", fontsize=10.5, color=INK)
    ax.text(156, 21, "deep ocean floor: nutrients sit here · 深海底部：养分沉积于此", ha="right", va="center",
            fontsize=10.5, color=INK)
    # whale diving down (left), feeding, coming up (right)
    whale(ax, 28, 40, 0.75, angle=-55)
    arrow(ax, (40, 30), (50, 22), INK)
    label(ax, 4, 26, "1 · dives & feeds", "下潜觅食", size=11, ha="left")
    whale(ax, 82, 26, 0.7, angle=0)
    arrow(ax, (100, 30), (108, 44), INK, rad=0.2)
    label(ax, 124, 44, "2 · comes up to breathe", "浮上来换气", size=11, ha="left")
    whale(ax, 118, 58, 0.75, angle=0)
    # rust-coloured poop cloud spreading at the surface
    for k in range(22):
        ax.add_patch(Circle((96 - k * 1.6 + rng.normal(0, 1.5), 54 + rng.normal(0, 1.8)), rng.uniform(1.2, 2.6),
                            fc=ORANGE if k % 3 else BROWN, ec=None))
    label(ax, 64, 66, "3 · poops a rust-coloured cloud", "拉出一团铁锈色的“云”", size=11)
    # plankton feeding on it
    for k in range(14):
        x, y = rng.uniform(56, 100), rng.uniform(43, 47)
        ax.add_patch(Circle((x, y), 0.9, fc=GREEN, ec=INK, lw=0.6))
    ax.text(78, 38, "small sun-dependent creatures eat it · 依赖阳光的小生物得到养分", ha="center", va="center",
            fontsize=10, color=GREEN)
    save(fig, OUT / "04_whale_pump.jpg")


# 5 ─ tapirs plant degraded forests
def img_tapir():
    fig, ax = canvas()
    title(ax, "Tapirs plant new forests", "貘在帮森林重新种树")
    ax.plot([2, 158], [20, 20], color=INK, lw=2)
    ax.plot([72, 72], [20, 56], color=INK, lw=1.5, ls="--")
    for x, s in [(9, 1.0), (22, 1.1), (35, 0.9), (48, 1.05), (61, 0.95)]:
        tree(ax, x, 20, s)
    label(ax, 36, 64, "Healthy forest: eats fruit", "健康森林：在这里吃果子", size=12, color=GREEN)
    # degraded forest: stumps and one sparse tree
    for x in (132, 154):
        ax.add_patch(Rectangle((x - 2, 20), 4, 4, fc=BROWN, ec=INK, lw=1.5))
    tree(ax, 124, 20, 0.7, crown=TINT_GREEN, fruit=False)
    label(ax, 116, 64, "Degraded forest: poops seeds", "退化森林：在这里拉出种子", size=12, color=BROWN)
    tapir(ax, 86, 30, 0.75)
    for k in range(4):
        ax.add_patch(Circle((108 + k * 3.2, 40), 0.7, fc=INK))
    arrow(ax, (120, 40), (136, 34), INK, rad=-0.3)
    poop(ax, 144, 21, 1.0)
    for dx in (-3, 0.5, 4):
        seedling(ax, 144 + dx, 30 + abs(dx) * 0.2, 0.9)
    ax.text(144, 47, "seedlings! · 幼苗！", ha="center", va="center", fontsize=11, color=GREEN)
    label(ax, 80, 12, "Tapirs cross from one forest to another, carrying seeds in their gut",
          "貘从一片森林走到另一片森林，肚子里带着种子", size=12)
    save(fig, OUT / "05_tapir_seed_dispersal.jpg")


# 6 ─ how many seeds in one tapir poop?
def img_seed_count():
    fig = plt.figure(figsize=(12, 6.75), facecolor=BG)
    ax = fig.add_axes([0.24, 0.17, 0.62, 0.58], facecolor=BG)
    names = ["Guess: 50\n猜：50", "Guess: 60\n猜：60", "Guess: 100\n猜：100", "Guess: 200\n猜：200",
             "Actual average\n实际平均数"]
    vals = [50, 60, 100, 200, 736]
    ys = list(range(len(vals)))[::-1]
    ax.barh(ys, vals, height=0.55, color=[TINT_ORANGE] * 4 + [GREEN], edgecolor=INK, linewidth=1.5)
    ax.set_yticks(ys, names, fontsize=12, color=INK)
    ax.set_xlim(0, 850)
    ax.set_xticks([0, 200, 400, 600, 800], ["0", "200", "400", "600", "800"], fontsize=11, color=MUTED)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    for y, v in zip(ys[:-1], vals[:-1]):
        ax.text(v + 12, y, f"{v}", va="center", fontsize=13, color=INK)
    ax.text(748, 0, "736 seeds\n736 颗种子", va="center", ha="left", fontsize=13, color=GREEN)
    ax.set_xlabel("seeds in one tapir poop · 一坨貘便便里的种子数", fontsize=12, color=MUTED)
    fig.text(0.5, 0.9, "How many seeds in one tapir poop?", ha="center", fontsize=21, color=INK)
    fig.text(0.5, 0.835, "一坨貘的便便里有多少颗种子？孩子们的猜测 vs. 实际平均数", ha="center", fontsize=14, color=MUTED)
    fig.text(0.5, 0.045, "(One more guess, 12,000, was far too high · 另一个猜测“一万两千”则高得离谱)",
             ha="center", fontsize=11, color=INK)
    save(fig, OUT / "06_seed_count.jpg")


# 7 ─ stop wasting waste
def img_cycle():
    fig, ax = canvas()
    title(ax, "Stop wasting waste", "别再浪费“废物”，让它回到循环里")
    # left: a line that ends in a pile
    box(ax, 4, 10, 66, 58, "white", PINK, lw=3)
    ax.text(37, 62, "✗ Pile it up → we get stuck", ha="center", va="center", fontsize=12.5, color=PINK)
    ax.text(37, 57.5, "堆积起来 → 系统停滞", ha="center", va="center", fontsize=11.5, color=MUTED)
    for i, (en, zh) in enumerate([("take", "取用"), ("use", "使用"), ("throw away", "丢弃")]):
        x = 13 + i * 18
        box(ax, x - 7, 40, 14, 9, TINT_YELLOW, INK, lw=1.5, r=1.5)
        ax.text(x, 46, en, ha="center", va="center", fontsize=10, color=INK)
        ax.text(x, 42.5, zh, ha="center", va="center", fontsize=9.5, color=MUTED)
        if i < 2:
            arrow(ax, (x + 7.5, 44.5), (x + 10.5, 44.5), INK, lw=2)
    arrow(ax, (49, 39), (49, 32), INK)
    for k, (dx, dy, c) in enumerate([(-8, 0, INK), (0, 0, BROWN), (8, 0, BLUE), (-4, 4, ORANGE), (4, 4, INK),
                                     (0, 8, PINK), (-12, 0, ORANGE), (12, 0, INK)]):
        ax.add_patch(Rectangle((47 + dx, 16 + dy), 6, 4, fc=c, ec=INK, lw=1))
    ax.text(22, 22, "waste piles\n废物堆积", ha="center", va="center", fontsize=11, color=INK)
    # right: nature's cycle
    box(ax, 90, 10, 66, 58, "white", GREEN, lw=3)
    ax.text(123, 62, "✓ Cycle like nature does", ha="center", va="center", fontsize=12.5, color=GREEN)
    ax.text(123, 57.5, "像大自然一样循环", ha="center", va="center", fontsize=11.5, color=MUTED)
    cx, cy, R = 123, 36, 12
    nodes = [(90, "animal", "动物"), (0, "poop", "便便"), (-90, "soil & microbes", "土壤与微生物"),
             (180, "plant", "植物")]
    pts = []
    for a, en, zh in nodes:
        r = np.radians(a)
        pts.append((cx + R * np.cos(r), cy + R * np.sin(r)))
    for p, q in [((131, 47.5), (137.5, 41.5)), ((138.5, 30.5), (135.5, 25.5)),
                 ((110.5, 25.5), (107.5, 30.5)), ((108.5, 41.5), (114.5, 47.5))]:
        arrow(ax, p, q, GREEN, lw=2.5, rad=-0.3)
    for (x, y), (a, en, zh) in zip(pts, nodes):
        w = 22 if len(en) > 8 else 14
        box(ax, x - w / 2, y - 4.5, w, 9, TINT_YELLOW, INK, lw=1.5, r=1.5)
        ax.text(x, y + 1.6, en, ha="center", va="center", fontsize=10, color=INK)
        ax.text(x, y - 2, zh, ha="center", va="center", fontsize=9.5, color=MUTED)
    ax.text(123, 13.5, "recycle · compost · reuse  回收 · 堆肥 · 再利用", ha="center", va="center",
            fontsize=10.5, color=INK)
    save(fig, OUT / "07_stop_wasting_waste.jpg")


ALL = [img_cover, img_oxygen, img_parrotfish, img_whale, img_tapir, img_seed_count, img_cycle]

if __name__ == "__main__":
    # optional extra args pick figures by number, e.g. "... images 2 5"
    pick = [int(a) for a in sys.argv[2:]] or range(1, len(ALL) + 1)
    for n in pick:
        ALL[n - 1]()
