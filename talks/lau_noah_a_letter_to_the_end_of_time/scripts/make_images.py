"""Risograph illustrations for Lau Noah, 'A letter to the end of time'.

Usage: python talks/lau_noah_a_letter_to_the_end_of_time/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


# ---------- shared shapes ----------
def heart(ax, cx, cy, s=1.0, fc=PINK, ec=INK, lw=2.5):
    t = np.linspace(0, 2 * np.pi, 200)
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    ax.add_patch(Polygon(np.c_[cx + x * s, cy + y * s], fc=fc, ec=ec, lw=lw))


def cherry(ax, x, y, r=1.6, stem=True):
    if stem:
        ax.plot([x, x + 1.2], [y + r * 0.8, y + r * 3], color=INK, lw=1.6)
    ax.add_patch(Circle((x, y), r, fc=PINK, ec=INK, lw=1.4))


def tree(ax, x, y, s=1.0, canopy=GREEN, cherries=True, bloom=False, bare=False):
    """Trunk base at (x, y)."""
    ax.add_patch(Polygon([(x - 2 * s, y), (x + 2 * s, y), (x + 1.2 * s, y + 14 * s),
                          (x - 1.2 * s, y + 14 * s)], fc=BROWN, ec=INK, lw=2))
    if bare:
        for a, b, c, d in [(0, 12, -8, 22), (0, 12, 8, 23), (0, 14, 0, 26), (-4, 17, -10, 19),
                           (4, 18, 11, 20)]:
            ax.plot([x + a * s, x + c * s], [y + b * s, y + d * s], color=BROWN, lw=4 * s)
        return
    blobs = [(0, 22, 9), (-8, 18, 7), (8, 18, 7), (-5, 27, 6.5), (5, 27, 6.5)]
    for dx, dy, r in blobs:
        ax.add_patch(Circle((x + dx * s, y + dy * s), r * s, fc=canopy, ec=INK, lw=2))
    for dx, dy, r in blobs:  # cover inner outlines
        ax.add_patch(Circle((x + dx * s, y + dy * s), (r - 1.1) * s, fc=canopy, ec=canopy, lw=0))
    if bloom:
        rng = np.random.default_rng(3)
        for _ in range(26):
            a, rr = rng.uniform(0, 2 * np.pi), rng.uniform(0, 12)
            ax.add_patch(Circle((x + np.cos(a) * rr * s, y + (21 + np.sin(a) * rr * 0.8) * s),
                                1.3 * s, fc="white", ec=PINK, lw=1.4))
    if cherries:
        for dx, dy in [(-7, 16), (6, 15), (-2, 24), (9, 22), (-10, 22), (2, 18)]:
            cherry(ax, x + dx * s, y + dy * s, 1.3 * s)


def person(ax, x, y, s=1.0, color=TINT_PINK, dress=ORANGE):
    """Small standing child; feet at (x, y)."""
    ax.add_patch(Polygon([(x - 3 * s, y), (x + 3 * s, y), (x, y + 8 * s)], fc=dress, ec=INK, lw=1.8))
    ax.add_patch(Circle((x, y + 10.5 * s), 2.8 * s, fc=color, ec=INK, lw=1.8))


def star(ax, x, y, r=2.5, fc=YELLOW):
    pts = []
    for k in range(10):
        a = np.pi / 2 + k * np.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((x + rr * np.cos(a), y + rr * np.sin(a)))
    ax.add_patch(Polygon(pts, fc=fc, ec=INK, lw=1.5))


def stone(ax, x, y, s=1.0, fc="white"):
    ax.add_patch(Ellipse((x, y), 5 * s, 3.6 * s, angle=15, fc=fc, ec=INK, lw=1.8))


def pit(ax, x, y, s=1.0):
    ax.add_patch(Ellipse((x, y), 4.2 * s, 5 * s, fc=TINT_ORANGE, ec=INK, lw=1.8))
    ax.plot([x, x], [y - 2.2 * s, y + 2.2 * s], color=BROWN, lw=1.4)


def waves(ax, y0, y1, x0=0, x1=160, fc=BLUE):
    xs = np.linspace(x0, x1, 300)
    top = y1 + 1.2 * np.sin(xs / 3)
    ax.add_patch(Polygon(np.r_[np.c_[xs, top], [(x1, y0), (x0, y0)]], fc=fc, ec=fc, lw=0))


# 1 ─ cover: heartbeat → a heart with a cherry pit that grows a tree
def img_cover():
    fig, ax = canvas()
    title(ax, "A letter to the end of time", "写给时间尽头的一封信")
    # heartbeat line
    xs = np.linspace(6, 70, 400)
    ys = np.full_like(xs, 34.0)
    for c in (16, 34, 52):
        m = np.abs(xs - c) < 4
        ys[m] = 34 + 9 * np.sin((xs[m] - c + 4) / 8 * 2 * np.pi) * np.exp(-((xs[m] - c) / 3) ** 2)
    ax.plot(xs, ys, color=PINK, lw=3.5)
    for c in (16, 34, 52):
        ax.text(c, 49, "doom", ha="center", fontsize=12, color=INK)
    ax.text(38, 18, "“one day … it ends”\n“总有一天……一切都会结束”", ha="center", fontsize=13, color=MUTED)
    # heart with pit, tree sprouting
    heart(ax, 108, 28, 1.05, fc=TINT_PINK)
    pit(ax, 108, 27, 1.5)
    ax.plot([108, 108], [30, 41], color=GREEN, lw=4)
    tree(ax, 108, 38, 0.95, bloom=True)
    ax.text(140, 24, "a cherry pit\n in the heart\n心中的樱桃核", ha="center", fontsize=12, color=INK)
    arrow(ax, (130, 26), (114, 27), color=INK, lw=2)
    ax.text(80, 5, "a song · a fairy tale · a goodbye     一首歌 · 一则童话 · 一次告别",
            ha="center", fontsize=13, color=INK)
    save(fig, OUT / "01_letter_end_of_time.jpg")


# 2 ─ the song "go easy": three things handed over
def img_go_easy():
    fig, ax = canvas()
    title(ax, "“Take my …” — three things to let go", "“带走我的……”——放下的三样东西")
    cards = [("my breath", "我的呼吸", "in the evening,\nwhen hard days are done", "在傍晚，艰难的日子结束时"),
             ("my tired hands", "我疲惫的双手", "they turn into feathers\nand keep their warmth", "化作羽毛，依然温暖"),
             ("my sins", "我的罪", "lonely times drowned\nin dreams of success", "用成功的梦想淹没孤独")]
    for i, (en, zh, d_en, d_zh) in enumerate(cards):
        x = 6 + i * 44
        box(ax, x, 22, 38, 46, "white", INK)
        ax.text(x + 19, 62, en, ha="center", fontsize=14, color=INK)
        ax.text(x + 19, 57, zh, ha="center", fontsize=12, color=MUTED)
        cx, cy = x + 19, 44
        if i == 0:
            for k, yy in enumerate((40, 44, 48)):
                xx = np.linspace(cx - 12, cx + 12, 100)
                ax.plot(xx, yy + 1.5 * np.sin(xx / 2 + k), color=BLUE, lw=3)
        elif i == 1:
            ax.add_patch(Ellipse((cx - 4, cy - 2), 7, 13, angle=12, fc=TINT_ORANGE, ec=INK, lw=2))
            ax.add_patch(Ellipse((cx + 3, cy - 2), 7, 13, angle=-12, fc=TINT_ORANGE, ec=INK, lw=2))
            for fx, fy, an in [(cx + 10, cy + 6, 30), (cx + 13, cy - 3, -20), (cx - 12, cy + 4, -35)]:
                ax.add_patch(Ellipse((fx, fy), 2.6, 7.5, angle=an, fc="white", ec=BLUE, lw=1.8))
                a = np.radians(an + 90)
                ax.plot([fx - 4.5 * np.cos(a), fx + 3.5 * np.cos(a)], [fy - 4.5 * np.sin(a), fy + 3.5 * np.sin(a)],
                        color=BLUE, lw=1.6)
        else:
            heart(ax, cx, cy, 0.42, fc=TINT_PINK)
            for k in range(3):
                star(ax, cx - 9 + k * 9, cy + 9, 1.6)
        ax.text(x + 19, 30, d_en, ha="center", va="center", fontsize=10.5, color=INK)
        ax.text(x + 19, 25, d_zh, ha="center", va="center", fontsize=10, color=MUTED)
        if i < 2:
            arrow(ax, (x + 38.5, 45), (x + 43.5, 45), lw=2)
    box(ax, 40, 6, 80, 10, TINT_YELLOW, INK)
    ax.text(80, 11, "“… and know that I can go easy.”  我知道我可以安然离去。",
            ha="center", va="center", fontsize=13, color=INK)
    save(fig, OUT / "02_go_easy.jpg")


# 3 ─ the cherry tree on the mountain, Stella, the town, the sea
def img_tree_mountain():
    fig, ax = canvas()
    title(ax, "The cherry tree on the mountain", "山顶上的樱桃树")
    ax.add_patch(Polygon([(0, 20), (25, 20), (58, 46), (91, 20), (100, 20)], fc=TINT_GREEN, ec=INK, lw=2))
    tree(ax, 58, 45, 0.75)
    person(ax, 67, 56.5, 0.7)
    ax.text(24, 56, "the cherry tree\n樱桃树", ha="center", fontsize=12.5, color=INK)
    arrow(ax, (35, 59), (49, 61), lw=1.8)
    ax.text(84, 58, "little Stella\n小斯黛拉", ha="left", fontsize=12.5, color=INK)
    arrow(ax, (83, 60), (71, 63), lw=1.8)
    # town by the sea
    for k, x in enumerate((98, 106, 114)):
        ax.add_patch(Rectangle((x, 20), 6, 7, fc=[ORANGE, YELLOW, TINT_PINK][k], ec=INK, lw=1.6))
        ax.add_patch(Polygon([(x - 0.5, 27), (x + 6.5, 27), (x + 3, 31)], fc=BROWN, ec=INK, lw=1.6))
    ax.add_patch(Rectangle((120, 19), 14, 2, fc=BROWN, ec=INK, lw=1.4))
    ax.text(108, 34, "town · 小镇", ha="center", fontsize=11, color=INK)
    waves(ax, 0, 19, x0=88)
    ax.add_patch(Polygon([(140, 21), (152, 21), (150, 17.5), (142, 17.5)], fc="white", ec=INK, lw=1.6))
    ax.plot([146, 146], [21, 27], color=INK, lw=1.6)
    ax.text(146, 30, "fishermen · 渔夫", ha="center", fontsize=10, color=INK)
    # hidden thing under water
    ax.add_patch(Ellipse((125, 9), 12, 5, fc="white", ec=INK, lw=2))
    ax.add_patch(Circle((125, 9), 1.8, fc=INK))
    box(ax, 4, 3, 74, 13, TINT_YELLOW, INK)
    ax.text(41, 9.5, "Every afternoon she tells him her dreams.\nHe fears something hides under the sea.\n"
            , ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(41, 5.2, "她每天讲梦想；他担心海底藏着可怕的东西。", ha="center", va="center",
            fontsize=10.5, color=INK)
    save(fig, OUT / "03_tree_on_the_mountain.jpg")


# 4 ─ Sadness swaps dreams for stones
def img_sadness_swap():
    fig, ax = canvas()
    title(ax, "Sadness trades dreams for stones", "“悲伤”用石子换走梦想")
    # left: child's heart before
    heart(ax, 22, 42, 0.75, fc=TINT_PINK)
    for dx, dy in [(-4, 3), (4, 3), (0, -3)]:
        star(ax, 22 + dx, 42 + dy, 2.2)
    ax.text(22, 20, "night before the\n7th birthday\n七岁生日前夜", ha="center", fontsize=11, color=INK)
    # middle: Sadness with basket
    ax.add_patch(Polygon([(72, 24), (88, 24), (84, 52), (76, 52)], fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Circle((80, 56), 5, fc=TINT_PINK, ec=INK, lw=2))
    ax.plot([77.5, 79], [55, 54.4], color=INK, lw=1.6)
    ax.plot([81, 82.5], [54.4, 55], color=INK, lw=1.6)
    ax.add_patch(Wedge((95, 34), 6, 180, 360, fc=BROWN, ec=INK, lw=2))
    for dx in (-3, 0, 3):
        stone(ax, 95 + dx, 35, 0.6)
    ax.text(80, 17, "the goddess Sadness\n“悲伤”女神", ha="center", fontsize=11, color=INK)
    arrow(ax, (40, 50), (68, 50), color=INK, lw=2, rad=-0.2)
    ax.text(54, 58, "takes the dreams\n偷走梦想", ha="center", fontsize=11, color=INK)
    arrow(ax, (68, 34), (40, 34), color=INK, lw=2, rad=-0.2)
    ax.text(54, 25, "leaves a stone\n放下一颗石子", ha="center", fontsize=11, color=INK)
    # right: dreams on the waves
    waves(ax, 22, 36, x0=108, x1=156)
    for x, y in [(116, 40), (128, 43), (140, 39), (150, 44)]:
        star(ax, x, y, 2.4)
    ax.text(132, 52, "dreams sprinkled on the waves\n梦想被撒在海浪上", ha="center", fontsize=11, color=INK)
    ax.text(132, 14, "keeps the ocean's mystery alive\n让大海的神秘永存", ha="center", fontsize=11,
            color=MUTED)
    box(ax, 20, 2, 120, 8, TINT_YELLOW, INK)
    ax.text(80, 6, "By morning, the children don't know anything has changed.   孩子们醒来，浑然不觉。",
            ha="center", va="center", fontsize=11.5, color=INK)
    save(fig, OUT / "04_sadness_swaps_dreams.jpg")


# 5 ─ stone vs cherry pit
def img_pit_vs_stone():
    fig, ax = canvas()
    title(ax, "A stone or a cherry pit?", "是石子，还是樱桃核？")
    for x, kind in ((40, "stone"), (120, "pit")):
        heart(ax, x, 46, 0.95, fc="white")
        if kind == "stone":
            stone(ax, x, 45, 2.2)
        else:
            pit(ax, x, 45, 2.0)
            for dx, dy in [(-9, 52 - 46), (9, 52 - 46), (0, 56 - 46)]:
                star(ax, x + dx, 46 + dy, 2.0)
    ax.text(40, 22, "most hearts: a stone\n dreams taken", ha="center", fontsize=12.5, color=INK)
    ax.text(40, 14, "多数人的心：一颗石子，梦想已被偷走", ha="center", fontsize=11.5, color=MUTED)
    ax.text(120, 22, "Stella's heart: a cherry pit\n dreams kept", ha="center", fontsize=12.5, color=INK)
    ax.text(120, 14, "斯黛拉的心：一颗樱桃核，梦想留了下来", ha="center", fontsize=11.5, color=MUTED)
    ax.text(80, 50, "looks the same\n to Sadness\n在“悲伤”眼里\n一模一样", ha="center", va="center",
            fontsize=12, color=INK)
    arrow(ax, (68, 46), (62, 46), lw=2)
    arrow(ax, (92, 46), (98, 46), lw=2)
    box(ax, 30, 3, 100, 7, TINT_YELLOW, INK)
    ax.text(80, 6.5, "She swallowed a pit while telling the tree her greatest dream.  她讲着最大的梦想，吞下了樱桃核。",
            ha="center", va="center", fontsize=10.5, color=INK)
    save(fig, OUT / "05_stone_or_cherry_pit.jpg")


# 6 ─ winter hours → blossom
def img_winter_bloom():
    fig, ax = canvas()
    title(ax, "Cherry trees need the dead of winter", "樱桃树要熬过严冬才会开花")
    ax.add_patch(Rectangle((0, 0), 160, 18, fc=TINT_YELLOW, ec=TINT_YELLOW))
    tree(ax, 35, 18, 1.25, bare=True)
    rng = np.random.default_rng(1)
    for _ in range(30):
        x, y = rng.uniform(8, 64), rng.uniform(22, 66)
        ax.plot([x - 0.8, x + 0.8], [y, y], color=BLUE, lw=1.5)
        ax.plot([x, x], [y - 0.8, y + 0.8], color=BLUE, lw=1.5)
    ax.text(35, 9, "winter · alone\n寒冬 · 孤独", ha="center", va="center", fontsize=12.5, color=INK)
    arrow(ax, (68, 40), (92, 40), lw=3)
    ax.text(80, 46, "hours · 时辰", ha="center", fontsize=11, color=INK)
    tree(ax, 125, 18, 1.25, canopy=TINT_PINK, cherries=False, bloom=True)
    ax.text(125, 9, "blossom · a miracle\n开花 · 一个奇迹", ha="center", va="center", fontsize=12.5,
            color=INK)
    save(fig, OUT / "06_winter_to_blossom.jpg")


# 7 ─ Stella becomes a tree; three gifts
def img_three_gifts():
    fig, ax = canvas()
    title(ax, "Stella becomes a cherry tree", "斯黛拉变成了一棵樱桃树")
    ax.add_patch(Rectangle((0, 0), 56, 6, fc=TINT_GREEN, ec=TINT_GREEN))
    tree(ax, 24, 6, 1.25)
    person(ax, 40, 6, 0.85, dress=BLUE)
    ax.text(28, 64, "she whispers to a little boy:\n“Make sure, as you dream about your life…”",
            ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(28, 57.5, "她对小男孩低语：\n“在你梦想人生的时候……”", ha="center", va="center", fontsize=10.5, color=MUTED)
    gifts = [("a sweet tooth", "一颗爱甜的心"), ("a listening friend", "一位倾听的朋友"),
             ("a tender heart", "一颗温柔的心")]
    for i, (en, zh) in enumerate(gifts):
        y = 54 - i * 20
        box(ax, 62, y, 92, 16, "white", INK)
        cx, cy = 74, y + 8
        if i == 0:
            cherry(ax, cx - 2, cy - 1.5, 2.4)
            cherry(ax, cx + 3, cy - 2.5, 2.4)
        elif i == 1:
            ax.add_patch(Ellipse((cx, cy), 7, 10, fc=TINT_ORANGE, ec=INK, lw=2))
            ax.add_patch(Ellipse((cx + 0.8, cy), 3, 5, fc="white", ec=INK, lw=1.6))
        else:
            heart(ax, cx, cy, 0.3, fc=PINK)
        ax.text(86, cy + 2.2, en, ha="left", va="center", fontsize=15, color=INK)
        ax.text(86, cy - 3.2, zh, ha="left", va="center", fontsize=12.5, color=MUTED)
    save(fig, OUT / "07_three_gifts.jpg")


if __name__ == "__main__":
    for f in (img_cover, img_go_easy, img_tree_mountain, img_sadness_swap, img_pit_vs_stone,
              img_winter_bloom, img_three_gifts):
        f()
