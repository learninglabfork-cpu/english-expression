import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
"""Illustrations for Tonya Hicks, 'The skilled workers that the economy is overlooking'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)


def worker(ax, cx, cy, s=1.0, body=BLUE, skin=TINT_ORANGE, hat=YELLOW, arms="down"):
    """Simple front-facing worker with a hard hat. (cx, cy) = feet centre."""
    # legs
    ax.add_patch(Rectangle((cx - 3.2 * s, cy), 2.6 * s, 9 * s, fc=INK, ec=INK, lw=1))
    ax.add_patch(Rectangle((cx + 0.6 * s, cy), 2.6 * s, 9 * s, fc=INK, ec=INK, lw=1))
    # torso
    box(ax, cx - 4.5 * s, cy + 8.5 * s, 9 * s, 11 * s, body, INK, r=1.5 * s, lw=1.5)
    # arms
    if arms == "down":
        ax.plot([cx - 4.5 * s, cx - 6 * s], [cy + 18 * s, cy + 10 * s], color=INK, lw=3 * s)
        ax.plot([cx + 4.5 * s, cx + 6 * s], [cy + 18 * s, cy + 10 * s], color=INK, lw=3 * s)
    elif arms == "out":
        ax.plot([cx - 4.5 * s, cx - 9 * s], [cy + 17.5 * s, cy + 15 * s], color=INK, lw=3 * s)
        ax.plot([cx + 4.5 * s, cx + 9 * s], [cy + 17.5 * s, cy + 15 * s], color=INK, lw=3 * s)
    elif arms == "reach":
        ax.plot([cx - 4.5 * s, cx - 6 * s], [cy + 18 * s, cy + 10 * s], color=INK, lw=3 * s)
        ax.plot([cx + 4.5 * s, cx + 11 * s], [cy + 17.5 * s, cy + 17.5 * s], color=INK, lw=3 * s)
    elif arms == "point":
        ax.plot([cx - 4.5 * s, cx - 6 * s], [cy + 18 * s, cy + 10 * s], color=INK, lw=3 * s)
        ax.plot([cx + 4.5 * s, cx + 10 * s], [cy + 18 * s, cy + 22 * s], color=INK, lw=3 * s)
    # head
    ax.add_patch(Circle((cx, cy + 23.5 * s), 3.8 * s, fc=skin, ec=INK, lw=1.5))
    # hard hat
    if hat:
        ax.add_patch(Wedge((cx, cy + 25 * s), 4.3 * s, 0, 180, fc=hat, ec=INK, lw=1.5))
        ax.add_patch(Rectangle((cx - 5.5 * s, cy + 24.4 * s), 11 * s, 1.2 * s, fc=hat, ec=INK, lw=1.2))


def bolt(ax, cx, cy, s=1.0, color=YELLOW):
    pts = [(0, 6), (-3, 0), (-0.5, 0), (-2, -6), (3, 1), (0.5, 1), (2, 6)]
    ax.add_patch(Polygon([(cx + x * s, cy + y * s) for x, y in pts], fc=color, ec=INK, lw=1.5))


def bubble(ax, x, y, w, h, en, zh, tail, fc="white", ec=INK, fs=12):
    box(ax, x, y, w, h, fc, ec, r=2, lw=2)
    tx, ty = tail
    base = (x + w * 0.3, y) if ty < y else (x + w * 0.3, y + h)
    ax.add_patch(Polygon([(base[0] - 2, base[1]), (base[0] + 2, base[1]), (tx, ty)], fc=fc, ec=ec, lw=2))
    ax.plot([base[0] - 1.7, base[0] + 1.7], [base[1], base[1]], color=fc, lw=3)
    ax.text(x + w / 2, y + h * 0.64, en, ha="center", va="center", fontsize=fs, color=INK)
    ax.text(x + w / 2, y + h * 0.28, zh, ha="center", va="center", fontsize=fs - 1, color=MUTED)


# 1 ─ cover: me → we
def img_cover():
    fig, ax = canvas()
    title(ax, "The skilled workers the economy is overlooking", "被经济忽视的技术工人")
    # left: alone, judged
    box(ax, 6, 8, 44, 62, TINT_YELLOW, r=3)
    worker(ax, 28, 20, 1.3, body=PINK, skin=BROWN)
    for x, y, t in [(13, 62, "traffic?"), (40, 64, "cleaning?"), (16, 54, "交通协管？"), (41, 56, "保洁？")]:
        ax.text(x, y, t, ha="center", va="center", fontsize=11 if "?" in t else 11,
                color=INK if t.isascii() else MUTED)
    ax.text(28, 13, "“me”  我", ha="center", fontsize=16, color=INK, weight="bold")
    ax.text(28, 9.5, "3.5% of electricians are women", ha="center", fontsize=9, color=INK)
    arrow(ax, (53, 40), (66, 40), color=ORANGE, lw=4)
    # right: crew
    box(ax, 69, 8, 85, 62, "white", BLUE, r=3, lw=3)
    xs = [80, 95, 111.5, 128, 143]
    for i, x in enumerate(xs):
        if i == 2:
            worker(ax, x, 20, 1.3, body=PINK, skin=BROWN, arms="out")
        else:
            worker(ax, x, 20, 1.15, body=BLUE, skin=TINT_ORANGE if i % 2 else TINT_PINK, arms="out")
    bolt(ax, 111.5, 62, 1.3)
    ax.text(111.5, 13, "“we”  我们", ha="center", fontsize=16, color=INK, weight="bold")
    ax.text(111.5, 9.5, "union brothers standing beside her · 工会兄弟站在她身旁", ha="center", fontsize=9, color=MUTED)
    save(fig, OUT / "01_me_to_we.jpg")


# 2 ─ "I need five electricians, and I only see four"
def img_five():
    fig, ax = canvas()
    title(ax, "“I need five electricians, and I only see four.”", "“我要五个电工，可我只看到四个。”")
    # engineer at left, with clipboard
    worker(ax, 16, 10, 1.25, body=GREEN, skin=TINT_PINK, hat="white")
    ax.text(16, 5, "engineer · 工程师", ha="center", fontsize=10, color=INK)
    # electricians
    xs = [42, 58, 74, 90]
    for i, x in enumerate(xs):
        worker(ax, x, 14, 1.1, body=BLUE, skin=TINT_ORANGE if i % 2 else TINT_PINK)
        ax.add_patch(Circle((x, 50), 3.2, fc=YELLOW, ec=INK, lw=1.5))
        ax.text(x, 50, str(i + 1), ha="center", va="center", fontsize=13, color=INK, weight="bold")
    # her: stepping back, uncounted
    worker(ax, 112, 14, 1.1, body=PINK, skin=BROWN)
    ax.add_patch(Circle((112, 50), 3.2, fc="white", ec=PINK, lw=2))
    ax.text(112, 50, "?", ha="center", va="center", fontsize=14, color=PINK, weight="bold")
    ax.text(112, 7, "not counted · 没被算进去", ha="center", fontsize=10, color=PINK)
    ax.text(66, 7, "counted · 被算进去的", ha="center", fontsize=10, color=INK)
    # union brother speaks up
    bubble(ax, 112, 56, 44, 15, "“If you don't see her,\nnone of us work for you.”",
           "“你看不见她，我们就都不干了。”", tail=(92, 44), fc=TINT_YELLOW, fs=11)
    ax.text(150, 30, "5th-year\napprentice\n第五年学徒", ha="center", va="center", fontsize=10, color=INK)
    arrow(ax, (144, 30), (120, 30), color=INK, lw=1.8)
    save(fig, OUT / "02_five_electricians.jpg")


# 3 ─ tolerance vs belonging
def img_belonging():
    fig, ax = canvas()
    title(ax, "Belonging is more than being tolerated", "归属感不只是被容忍")
    # left panel
    box(ax, 6, 8, 70, 62, "white", INK, r=3, lw=2)
    ax.text(41, 64, "Tolerated · 被容忍", ha="center", fontsize=15, color=INK, weight="bold")
    worker(ax, 18, 22, 1.0, body=PINK, skin=BROWN)
    for i, x in enumerate([44, 56, 68]):
        worker(ax, x, 22, 1.0, body=BLUE, skin=TINT_PINK)
    ax.plot([30, 30], [20, 52], color=INK, lw=2, ls=(0, (4, 3)))
    ax.text(41, 15, "they put up with your presence", ha="center", fontsize=11, color=INK)
    ax.text(41, 10.5, "别人只是忍受你的存在", ha="center", fontsize=11, color=MUTED)
    # right panel
    box(ax, 84, 8, 70, 62, TINT_YELLOW, ORANGE, r=3, lw=3)
    ax.text(119, 64, "Belonging · 归属", ha="center", fontsize=15, color=INK, weight="bold")
    for i, x in enumerate([94, 106.5, 131.5, 144]):
        worker(ax, x, 22, 0.85, body=BLUE, skin=TINT_ORANGE if i % 2 else TINT_PINK, arms="out")
    worker(ax, 119, 22, 0.85, body=PINK, skin=BROWN, arms="out")
    # shield over the group: "put something at risk"
    ax.text(119, 56, "they put their own job at risk", ha="center", fontsize=11, color=INK)
    ax.text(119, 52, "他们拿自己的工作冒险", ha="center", fontsize=11, color=MUTED)
    ax.text(119, 15, "so you can stand beside them", ha="center", fontsize=11, color=INK)
    ax.text(119, 10.5, "让你有权利站在他们身旁", ha="center", fontsize=11, color=MUTED)
    save(fig, OUT / "03_belonging.jpg")


# 4 ─ respect: earn, demand, wait
def img_respect():
    fig, ax = canvas()
    title(ax, "Respect is not freely given", "尊重不是白白给的")
    cards = [("Earn it", "赢得它", "show your skill\non the job", "在工作中\n证明实力", BLUE),
             ("Demand it", "争取它", "speak up:\n“I can help.”", "开口说：\n“我可以帮忙。”", PINK),
             ("Value yourself\n& wait", "珍视自己，等待", "“I knew you'd\nbe back.”", "“我知道你\n会回来的。”", ORANGE)]
    for i, (en, zh, d_en, d_zh, col) in enumerate(cards):
        x = 8 + i * 50
        box(ax, x, 8, 44, 62, "white", col, lw=3)
        box(ax, x, 56, 44, 14, col, r=2.5)
        ax.text(x + 22, 63, en, ha="center", va="center", fontsize=14, color="white", weight="bold",
                linespacing=1.1)
        ax.text(x + 22, 50, zh, ha="center", va="center", fontsize=14, color=INK, weight="bold")
        cx, cy = x + 22, 37
        if i == 0:   # stairs going up
            for k in range(4):
                ax.add_patch(Rectangle((cx - 12 + k * 6, cy - 6), 6, 3 + k * 3, fc=TINT_YELLOW, ec=INK, lw=1.5))
            arrow(ax, (cx - 12, cy - 1), (cx + 12, cy + 8), color=INK, lw=2)
        elif i == 1:  # megaphone
            ax.add_patch(Polygon([(cx - 10, cy - 2), (cx - 10, cy + 2), (cx + 4, cy + 7), (cx + 4, cy - 7)],
                                 fc=TINT_YELLOW, ec=INK, lw=2))
            ax.add_patch(Rectangle((cx - 13, cy - 2.5), 3, 5, fc=INK))
            for r in (7, 10):
                ax.add_patch(Wedge((cx + 4, cy), r, -35, 35, width=0.8, fc=PINK))
        else:         # hourglass
            ax.add_patch(Polygon([(cx - 7, cy + 8), (cx + 7, cy + 8), (cx, cy), (cx + 7, cy - 8), (cx - 7, cy - 8),
                                  (cx, cy)], fc=TINT_YELLOW, ec=INK, lw=2))
            ax.add_patch(Polygon([(cx - 4, cy - 8), (cx + 4, cy - 8), (cx, cy - 4)], fc=ORANGE))
            ax.plot([cx - 9, cx + 9], [cy + 8.5, cy + 8.5], color=INK, lw=3)
            ax.plot([cx - 9, cx + 9], [cy - 8.5, cy - 8.5], color=INK, lw=3)
        ax.text(x + 22, 22, d_en, ha="center", va="center", fontsize=12, color=INK, linespacing=1.3)
        ax.text(x + 22, 13, d_zh, ha="center", va="center", fontsize=11, color=MUTED, linespacing=1.3)
    save(fig, OUT / "04_respect.jpg")


# 5 ─ four rooms, everybody partly right
def img_rooms():
    fig, ax = canvas()
    title(ax, "In enough rooms, everybody is partly right", "进过足够多的会议室，就知道每个人都有一部分道理")
    rooms = [("Utilities", "公用事业公司", "reliability", "供电可靠性", BLUE, 8, 40),
             ("Developers", "开发商", "capital", "资金", GREEN, 84, 40),
             ("Workers", "工人", "job opportunities", "就业机会", ORANGE, 8, 6),
             ("Communities", "社区", "public resources\n& affordability", "公共资源与可负担性", PINK, 84, 6)]
    for en, zh, w_en, w_zh, col, x, y in rooms:
        box(ax, x, y, 68, 30, "white", col, lw=3)
        box(ax, x, y + 20, 68, 10, col, r=2.5)
        ax.text(x + 34, y + 25, f"{en} · {zh}", ha="center", va="center", fontsize=13, color="white", weight="bold")
        ax.text(x + 40, y + 13, "worried about", ha="center", fontsize=10, color=INK)
        ax.text(x + 40, y + 8.5 if "\n" not in w_en else y + 5.5, w_en, ha="center", fontsize=12,
                color=INK, weight="bold", linespacing=1.1)
        ax.text(x + 40, y + 2 if "\n" in w_en else y + 3.5, w_zh, ha="center", fontsize=11, color=MUTED)
        ix, iy = x + 12, y + 10
        if en == "Utilities":
            bolt(ax, ix, iy, 1.1)
        elif en == "Developers":
            ax.add_patch(Circle((ix, iy), 6, fc=YELLOW, ec=INK, lw=1.5))
            ax.text(ix, iy, "$", ha="center", va="center", fontsize=16, color=INK, weight="bold")
        elif en == "Workers":
            ax.add_patch(Wedge((ix, iy - 2), 6, 0, 180, fc=YELLOW, ec=INK, lw=1.5))
            ax.add_patch(Rectangle((ix - 8, iy - 3), 16, 1.6, fc=YELLOW, ec=INK, lw=1.2))
        else:
            ax.add_patch(Polygon([(ix - 7, iy), (ix, iy + 6), (ix + 7, iy)], fc=TINT_YELLOW, ec=INK, lw=1.5))
            ax.add_patch(Rectangle((ix - 5, iy - 6), 10, 6, fc=TINT_YELLOW, ec=INK, lw=1.5))
            ax.add_patch(Rectangle((ix - 1.3, iy - 6), 2.6, 3.5, fc=INK))
    save(fig, OUT / "05_rooms.jpg")


# 6 ─ Gilded Age: innovation outpaces inclusion
def img_gilded():
    fig, ax = canvas()
    title(ax, "When innovation outpaces inclusion", "当创新跑在包容前面")
    x0, x1, yb = 14, 150, 14
    ax.plot([x0, x1], [yb, yb], color=INK, lw=2)
    ax.plot([x0, x0], [yb, 68], color=INK, lw=2)
    t = np.linspace(0, 1, 200)
    xs = x0 + t * (x1 - x0)
    innov = yb + 4 + 48 * t ** 1.6
    incl = yb + 3 + 16 * t
    ax.fill_between(xs, incl, innov, color=TINT_YELLOW)
    ax.plot(xs, innov, color=BLUE, lw=4)
    ax.plot(xs, incl, color=PINK, lw=4)
    ax.text(126, 69, "innovation · 创新", fontsize=13, color=BLUE, weight="bold", ha="center")
    ax.text(140, 26, "inclusion\n包容", fontsize=12, color=PINK, weight="bold", ha="center")
    ax.text(88, 64, "left out: not everybody\ngot a chance to take part", ha="center", va="center", fontsize=11, color=INK)
    ax.text(88, 56.5, "被落下：不是每个人都有机会参与", ha="center", va="center", fontsize=10, color=MUTED)
    arrow(ax, (96, 53), (118, 40), color=INK, lw=2)
    # eras
    ax.text(40, 9, "1st Gilded Age: steel, railroads · 第一个镀金时代：钢铁、铁路", ha="center", fontsize=10, color=INK)
    ax.text(124, 9, "today: a new Gilded Age · 今天：新的镀金时代", ha="center", fontsize=10, color=INK)
    # brief window
    box(ax, 20, 44, 44, 16, "white", GREEN, lw=3)
    ax.text(42, 55, "a brief window to change it", ha="center", va="center", fontsize=11, color=INK)
    ax.text(42, 49, "改变这一切的短暂窗口期", ha="center", va="center", fontsize=11, color=MUTED)
    ax.text(16, 70, "(illustrative · 示意图)", fontsize=9, color=INK)
    save(fig, OUT / "06_gilded_age.jpg")


# 7 ─ bring somebody with you
def img_bring():
    fig, ax = canvas()
    title(ax, "When you're on the inside, bring somebody with you", "当你身在圈内时，带上一个人一起进来")
    # inside zone
    box(ax, 70, 8, 84, 62, TINT_YELLOW, ORANGE, r=3, lw=3)
    ax.text(112, 64, "inside · 圈内", ha="center", fontsize=13, color=INK, weight="bold")
    # door frame
    ax.add_patch(Rectangle((66, 14), 8, 44, fc="white", ec=INK, lw=2))
    ax.text(40, 64, "outside · 圈外", ha="center", fontsize=13, color=INK, weight="bold")
    worker(ax, 30, 18, 1.15, body=GREEN, skin=TINT_PINK, hat=None, arms="reach")
    worker(ax, 52, 18, 1.15, body=ORANGE, skin=BROWN, hat=None, arms="reach")
    worker(ax, 90, 18, 1.15, body=PINK, skin=BROWN, arms="out")
    worker(ax, 112, 18, 1.15, body=BLUE, skin=TINT_ORANGE, arms="out")
    worker(ax, 134, 18, 1.15, body=BLUE, skin=TINT_PINK, arms="out")
    arrow(ax, (62, 52), (84, 52), color=INK, lw=2.5)
    ax.text(112, 13.5, "train them · make sure they benefit", ha="center", fontsize=11, color=INK)
    ax.text(112, 9.5, "培训他们 · 确保他们真正受益", ha="center", fontsize=10, color=MUTED)
    ax.text(40, 12, "Let's get to work! 我们开工吧！", ha="center", fontsize=11, color=INK, weight="bold")
    ax.text(112, 54, "“me” → “we”  我 → 我们", ha="center", fontsize=13, color=INK)
    save(fig, OUT / "07_bring_somebody.jpg")


for f in (img_cover, img_five, img_belonging, img_respect, img_rooms, img_gilded, img_bring):
    f()
