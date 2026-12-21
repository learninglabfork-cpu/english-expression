"""Risograph illustrations for 'How I found a home on the dance floor' (Tushrik Fredericks).

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def limb(ax, pts, color, lw=7):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="round", solid_joinstyle="round")


def dancer(ax, cx, cy, s=1.0, color=INK, pose=0, flip=1, head_fc=None):
    """A flowing dancer figure; (cx, cy) is the hip. pose picks arm/leg positions."""
    f = flip
    P = lambda dx, dy: (cx + f * dx * s, cy + dy * s)
    poses = [
        # arms (L, R), legs (L, R)
        ([(0, 14), (-7, 19), (-12, 27)], [(0, 14), (8, 18), (11, 12)], [(0, 0), (-5, -8), (-6, -16)], [(0, 0), (6, -7), (10, -14)]),
        ([(0, 14), (-8, 12), (-13, 17)], [(0, 14), (7, 21), (5, 29)], [(0, 0), (-7, -6), (-12, -13)], [(0, 0), (3, -9), (2, -17)]),
        ([(0, 14), (-9, 15), (-15, 13)], [(0, 14), (9, 15), (15, 18)], [(0, 0), (-4, -9), (-3, -17)], [(0, 0), (7, -5), (13, -8)]),
    ]
    al, ar, ll, lr = poses[pose]
    lw = 7 * s
    limb(ax, [P(0, 0), P(0, 14)], color, lw * 1.25)           # torso
    for seg in (al, ar, ll, lr):
        limb(ax, [P(*p) for p in seg], color, lw)
    ax.add_patch(Circle(P(1, 20), 4.2 * s, fc=head_fc or color, ec=color, lw=2))


def wave(ax, x0, x1, y, amp, per, color, lw=3, phase=0):
    t = np.linspace(x0, x1, 400)
    ax.plot(t, y + amp * np.sin((t - x0) / per + phase), color=color, lw=lw)


def headphones(ax, cx, cy, s, color=BLUE):
    ax.add_patch(Wedge((cx, cy), 5.6 * s, 10, 170, width=1.1 * s, fc=color))
    for dx in (-5.3, 5.3):
        box(ax, cx + dx * s - 1.4 * s, cy - 2.5 * s, 2.8 * s, 5 * s, color, r=1)


# 1 - cover: music in, movement out, home + connection
def img_cover():
    fig, ax = canvas()
    title(ax, "A home on the dance floor", "在舞池中找到归属")
    # floor
    box(ax, 6, 6, 148, 10, TINT_YELLOW, ORANGE, r=2, lw=2)
    ax.text(80, 11, "Johannesburg house music · 约翰内斯堡浩室音乐", ha="center", va="center", fontsize=12, color=INK)
    # music waves coming from the left speaker
    box(ax, 10, 18, 14, 26, INK, r=1.5)
    for yy in (36, 26):
        ax.add_patch(Circle((17, yy), 4, fc="white", ec="white"))
        ax.add_patch(Circle((17, yy), 1.6, fc=INK))
    for i, col in enumerate([PINK, BLUE, ORANGE]):
        wave(ax, 27, 58, 34 + (i - 1) * 6, 2.2, 2.0, col, lw=3, phase=i)
    ax.text(42, 47, "feel the sound\n感受声音", ha="center", fontsize=12, color=INK, linespacing=1.2)
    # central dancer, eyes closed
    dancer(ax, 76, 37, 1.15, PINK, pose=0, head_fc=PINK)
    headphones(ax, 77.15, 60, 1.15)
    # house roof over dancer (home)
    ax.plot([58, 77, 96], [65, 71.5, 65], color=BLUE, lw=4, solid_capstyle="round")
    # second dancer: connection
    dancer(ax, 128, 34, 1.0, BLUE, pose=1, flip=-1)
    arrow(ax, (100, 44), (114, 44), GREEN, lw=3, rad=-0.3)
    arrow(ax, (114, 38), (100, 38), GREEN, lw=3, rad=-0.3)
    ax.text(107, 24, "see & be seen\n看见与被看见", ha="center", fontsize=12, color=INK, linespacing=1.2)
    save(fig, OUT / "01_home_on_the_dance_floor.jpg")


# 2 - in body, out of body
def img_body():
    fig, ax = canvas()
    title(ax, "So in your body, you're out of your body", "太沉浸于身体，以至于跳出了身体")
    # left: ego
    box(ax, 8, 8, 62, 62, "white", INK, lw=2.5)
    ax.text(39, 64.5, "Self-conscious · 拘谨", ha="center", fontsize=13, color=INK)
    dancer(ax, 39, 30, 0.9, INK, pose=2)
    box(ax, 20, 53.5, 38, 7, TINT_YELLOW, INK, r=4, lw=1.5)
    ax.text(39, 57, "“How do I look?” 我看起来怎样？", ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(39, 10, "ego in charge · 自我主导", ha="center", fontsize=11.5, color=BLUE)
    arrow(ax, (73, 39), (87, 39), INK, lw=3)
    ax.text(80, 31, "dissolve\nthe ego\n消融自我", ha="center", va="top", fontsize=10.5, color=INK, linespacing=1.2)
    # right: body takes over; ghost outline echoes = out-of-body
    box(ax, 90, 8, 62, 62, "white", PINK, lw=2.5)
    ax.text(121, 64.5, "Body takes over · 身体接管", ha="center", fontsize=13, color=INK)
    dancer(ax, 115, 29, 0.9, TINT_PINK, pose=1)
    dancer(ax, 121, 31, 0.9, PINK, pose=0)
    for r in (20, 23):
        ax.add_patch(Wedge((121, 34), r, 20, 160, width=0.8, fc=ORANGE))
    ax.text(121, 10, "glide · groove · play  滑行·律动·玩耍", ha="center", fontsize=11.5, color=BLUE)
    save(fig, OUT / "02_in_body_out_of_body.jpg")


# 3 - layers of a house track
def img_track():
    fig, ax = canvas()
    title(ax, "Inside a house track", "一首浩室曲目的内部")
    layers = [
        (16, "Drums: the base · 鼓点：基础", INK, "beat"),
        (36, "Vocals added · 加入人声", BLUE, "wave"),
        (56, "Nuances · 细微变化", PINK, "spark"),
    ]
    for y, lab, col, kind in layers:
        box(ax, 8, y, 92, 15, "white", col, lw=2.5)
        ax.text(12, y + 12, lab, fontsize=11.5, color=INK, va="center")
        if kind == "beat":
            for i in range(10):
                h = 7 if i % 2 == 0 else 4
                ax.add_patch(Rectangle((14 + i * 8.4, y + 2), 4.5, h, fc=INK))
        elif kind == "wave":
            wave(ax, 14, 96, y + 5.5, 2.8, 2.6, BLUE, lw=3)
        else:
            for i in range(12):
                x = 16 + i * 7
                yy = y + 3 + (i * 37 % 6)
                ax.plot([x - 1.5, x + 1.5], [yy, yy], color=PINK, lw=2.5)
                ax.plot([x, x], [yy - 1.5, yy + 1.5], color=PINK, lw=2.5)
    arrow(ax, (103, 43), (114, 43), INK, lw=3)
    # soul / home
    ax.plot([118, 135, 152], [52, 66, 52], color=ORANGE, lw=4, solid_capstyle="round")
    box(ax, 121, 16, 28, 36, TINT_YELLOW, ORANGE, r=1, lw=3)
    ax.add_patch(Circle((135, 36), 5, fc=PINK))
    ax.add_patch(Polygon([(130.2, 34.5), (139.8, 34.5), (135, 27)], fc=PINK))
    ax.text(135, 22, "home 家", ha="center", va="center", fontsize=12, color=INK)
    ax.text(135, 8, "feels like home in my soul\n灵魂里感到回家", ha="center", fontsize=11, color=BLUE, linespacing=1.2)
    save(fig, OUT / "03_house_track.jpg")


# 4 - seeing each other, being seen
def img_seen():
    fig, ax = canvas()
    title(ax, "Dancing with others: to see and be seen", "与他人共舞：看见彼此，也被看见")
    dancer(ax, 48, 37, 1.2, BLUE, pose=0)
    dancer(ax, 112, 37, 1.2, PINK, pose=1, flip=-1)
    arrow(ax, (64, 58), (96, 58), GREEN, lw=3, rad=-0.25)
    arrow(ax, (96, 51), (64, 51), ORANGE, lw=3, rad=-0.25)
    ax.text(80, 66, "flow toward & past each other", ha="center", fontsize=11.5, color=INK)
    ax.text(80, 42, "朝彼此流动，又擦肩而过", ha="center", fontsize=11.5, color=BLUE)
    words = [("beauty", "美", YELLOW), ("vulnerability", "脆弱", PINK), ("honesty", "真诚", GREEN), ("generosity", "慷慨", ORANGE)]
    for i, (en, zh, col) in enumerate(words):
        x = 8 + i * 37
        box(ax, x, 5, 33, 11, TINT_YELLOW, col, r=5, lw=3)
        ax.text(x + 16.5, 10.5, f"{en} · {zh}", ha="center", va="center", fontsize=11, color=INK)
    save(fig, OUT / "04_seen_and_be_seen.jpg")


# 5 - how to start: people should dance
def img_start():
    fig, ax = canvas()
    title(ax, "People should dance: how to start", "人们应该跳舞：如何开始")
    steps = [("Headphones on", "戴上耳机", BLUE), ("Close your eyes", "闭上眼睛", PINK),
             ("Follow the sound", "跟随声音", ORANGE), ("Any movement", "任何动作都行", GREEN)]
    for i, (en, zh, col) in enumerate(steps):
        x = 7 + i * 38
        box(ax, x, 14, 32, 52, "white", col, lw=3)
        ax.text(x + 16, 59, str(i + 1), ha="center", va="center", fontsize=20, color=col)
        cx, cy = x + 16, 40
        if i == 0:
            ax.add_patch(Circle((cx, cy), 6, fc=TINT_YELLOW, ec=INK, lw=2))
            headphones(ax, cx, cy, 1.4, BLUE)
        elif i == 1:
            ax.add_patch(Circle((cx, cy), 8, fc=TINT_YELLOW, ec=INK, lw=2))
            for dx in (-3.5, 3.5):
                ax.add_patch(Wedge((cx + dx, cy + 1), 2, 200, 340, width=0.6, fc=INK))
            ax.add_patch(Wedge((cx, cy - 2.5), 2.5, 200, 340, width=0.6, fc=PINK))
        elif i == 2:
            wave(ax, cx - 11, cx + 11, cy, 3, 1.6, ORANGE, lw=3)
            arrow(ax, (cx + 6, cy - 8), (cx + 12, cy - 8), ORANGE, lw=2.5)
        else:
            dancer(ax, cx, cy - 4, 0.6, GREEN, pose=0)
        ax.text(x + 16, 24, en, ha="center", va="center", fontsize=11.5, color=INK)
        ax.text(x + 16, 18.5, zh, ha="center", va="center", fontsize=11.5, color=BLUE)
        if i < 3:
            arrow(ax, (x + 32.5, 40), (x + 37.5, 40), INK, lw=2)
    ax.text(80, 6, "No specific look. Go back to the feeling.  不拘形式，回到感受本身。", ha="center", va="center", fontsize=12.5, color=INK)
    save(fig, OUT / "05_people_should_dance.jpg")


if __name__ == "__main__":
    img_cover(); img_body(); img_track(); img_seen(); img_start()
