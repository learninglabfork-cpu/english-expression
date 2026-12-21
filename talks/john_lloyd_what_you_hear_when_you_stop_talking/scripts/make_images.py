"""Risograph illustrations for John Lloyd, 'What you hear when you stop talking'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def waves(ax, cx, cy, start, end, n=4, r0=4, dr=4, color=BLUE):
    for i in range(n):
        ax.add_patch(Wedge((cx, cy), r0 + i * dr, start, end, width=0.9, fc=color))


# 1 - cover: two ears, one tongue
def img_cover():
    fig, ax = canvas()
    title(ax, "What you hear when you stop talking", "当你停止说话时，你会听到什么")
    cx, cy = 80, 40
    # ears
    for s in (-1, 1):
        ax.add_patch(Ellipse((cx + s * 19, cy + 2), 8, 14, fc=TINT_PINK, ec=INK, lw=2))
        ax.add_patch(Ellipse((cx + s * 19.5, cy + 2), 3.5, 8, fc="white", ec=INK, lw=1.5))
    # face
    ax.add_patch(Circle((cx, cy), 18, fc=TINT_ORANGE, ec=INK, lw=2.5))
    for s in (-1, 1):
        ax.add_patch(Circle((cx + s * 6.5, cy + 5), 1.6, fc=INK))
    # closed mouth, finger on lips
    ax.plot([cx - 5, cx + 5], [cy - 8, cy - 8], color=INK, lw=3)
    box(ax, cx - 1.3, cy - 14, 2.6, 11, TINT_PINK, INK, r=1.2, lw=1.8)
    # sound waves going IN to both ears
    waves(ax, cx - 24, cy + 2, 150, 210, n=3, r0=3, dr=3.3)
    waves(ax, cx + 24, cy + 2, -30, 30, n=3, r0=3, dr=3.3)
    # ratio panels
    box(ax, 8, 22, 36, 34, "white", BLUE, lw=3)
    ax.text(26, 49, "2 ears", ha="center", fontsize=18, color=INK)
    ax.text(26, 43, "两只耳朵", ha="center", fontsize=14, color=MUTED)
    for i in range(2):
        box(ax, 14 + i * 13, 27, 10, 10, BLUE, r=1.5)
    ax.text(26, 23.5, "listen ×2 · 听 ×2", ha="center", fontsize=12, color=INK)
    box(ax, 116, 22, 36, 34, "white", PINK, lw=3)
    ax.text(134, 49, "1 tongue", ha="center", fontsize=18, color=INK)
    ax.text(134, 43, "一条舌头", ha="center", fontsize=14, color=MUTED)
    box(ax, 129, 27, 10, 10, PINK, r=1.5)
    ax.text(134, 23.5, "speak ×1 · 说 ×1", ha="center", fontsize=12, color=INK)
    box(ax, 22, 3, 116, 12, TINT_YELLOW, r=2)
    ax.text(80, 11, "You never learn anything by talking, only by listening.", ha="center", va="center", fontsize=13, color=INK)
    ax.text(80, 6, "说话学不到任何东西，只有倾听才能。 —— Epictetus 爱比克泰德", ha="center", va="center", fontsize=11, color=INK)
    save(fig, OUT / "01_two_ears_one_tongue.jpg")


# 2 - counting senses, emotions, colours, smells ... and sounds?
def img_counting():
    fig, ax = canvas()
    title(ax, "Scientists have counted almost everything…", "科学家几乎什么都数过……")
    data = [("senses 感官", 33, "22–33"), ("emotions 情绪", 34_000, "≈34,000"),
            ("colours 颜色", 10e6, "10 million · 1000 万"), ("smells 气味", 1e12, "1 trillion · 1 万亿")]
    cols = [GREEN, ORANGE, BLUE, PINK]
    sub = fig.add_axes([0.25, 0.27, 0.68, 0.55], facecolor=BG)
    y = np.arange(len(data))[::-1]
    sub.barh(y, [d[1] for d in data], color=cols, height=0.62)
    sub.set_xscale("log"); sub.set_xlim(1, 1e15)
    sub.set_yticks(y); sub.set_yticklabels([d[0] for d in data], fontsize=13, color=INK)
    for yy, d in zip(y, data):
        sub.text(d[1] * 1.6, yy, d[2], va="center", fontsize=12, color=INK)
    sub.tick_params(axis="x", colors=INK, labelsize=10)
    for s in ("top", "right"):
        sub.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        sub.spines[s].set_color(INK)
    sub.set_xlabel("how many (log scale, each step ×10)  数量（对数刻度，每格 ×10）", fontsize=11, color=MUTED)
    box(ax, 22, 2, 116, 11, TINT_YELLOW, r=2)
    ax.text(80, 9.6, "sounds?  Nobody has even tried to count them.", ha="center", va="center", fontsize=14, color=INK)
    ax.text(80, 4.6, "声音有多少种？至今没人尝试数过。（英格兰的教堂钟就有 59,329 口）", ha="center", va="center", fontsize=11, color=INK)
    save(fig, OUT / "02_counting_senses.jpg")


# 3 - only one frog goes "ribbit"
def img_ribbit():
    fig, ax = canvas()
    title(ax, "7,954 frog species — only one goes “ribbit”", "7,954 种青蛙，只有一种“呱呱”叫")
    for r in range(10):
        for c in range(20):
            ax.add_patch(Circle((8 + c * 4.6, 64 - r * 4.6), 1.8, fc=GREEN))
    ax.text(52, 14, "each dot ≈ 40 species · 每个点 ≈ 40 种", ha="center", fontsize=12, color=INK)
    ax.text(52, 8, "2005: 4,360 known species → today: 7,954", ha="center", fontsize=12, color=MUTED)
    ax.text(52, 3, "2005 年已知 4,360 种 → 如今 7,954 种", ha="center", fontsize=11, color=MUTED)
    # the one frog
    box(ax, 104, 12, 50, 58, "white", PINK, lw=3)
    ax.add_patch(Ellipse((129, 34), 16, 10, fc=TINT_GREEN, ec=INK, lw=2))
    for s in (-1, 1):
        ax.add_patch(Circle((129 + s * 4.5, 40), 2.6, fc="white", ec=INK, lw=2))
        ax.add_patch(Circle((129 + s * 4.5, 40), 1.0, fc=INK))
    ax.plot([124, 134], [31, 31], color=INK, lw=2)
    box(ax, 133, 46, 18, 8, PINK, r=2)
    ax.add_patch(Polygon([(135, 46.5), (139, 46.5), (133, 42)], fc=PINK))
    ax.text(142, 50, "ribbit!", ha="center", va="center", fontsize=13, color="white")
    ax.text(129, 24, "Pacific tree frog", ha="center", fontsize=13, color=INK)
    ax.text(129, 19.5, "太平洋树蛙 · 1 species", ha="center", fontsize=11, color=MUTED)
    ax.text(129, 15, "lives in Hollywood 住在好莱坞", ha="center", fontsize=11, color=INK)
    ax.text(129, 62, "the only “ribbit” frog", ha="center", fontsize=12, color=INK)
    ax.text(129, 57, "唯一“呱呱”叫的青蛙", ha="center", fontsize=11, color=MUTED)
    save(fig, OUT / "03_ribbit.jpg")


# 4 - sound is where the meaning is
def img_sound_meaning():
    fig, ax = canvas()
    title(ax, "On a film set, sound decides", "在片场，声音说了算")
    # picture panel
    box(ax, 8, 12, 68, 56, "white", BLUE, lw=3)
    ax.text(42, 61, "Picture ruined  画面毁了", ha="center", fontsize=15, color=INK)
    box(ax, 16, 32, 52, 20, INK, r=0.5)
    for i in range(5):
        box(ax, 19 + i * 10, 35, 8, 14, TINT_YELLOW, r=0.3)
        ax.plot([20 + i * 10, 25 + i * 10], [48, 36], color=PINK, lw=2)
    for i in range(13):
        box(ax, 17 + i * 4, 50, 2, 1.4, "white", r=0.2); box(ax, 17 + i * 4, 32.6, 2, 1.4, "white", r=0.2)
    ax.text(42, 22, "✓ you can still screen it", ha="center", fontsize=14, color=GREEN)
    ax.text(42, 16, "往往还能放映", ha="center", fontsize=13, color=MUTED)
    # sound panel
    box(ax, 84, 12, 68, 56, "white", PINK, lw=3)
    ax.text(118, 61, "Sound no good  声音不行", ha="center", fontsize=15, color=INK)
    t = np.linspace(90, 146, 400)
    rng = np.random.default_rng(3)
    ax.plot(t, 42 + 3 * np.sin((t - 90) / 1.5) + rng.normal(0, 2.2, t.size), color=BLUE, lw=1.6)
    ax.text(118, 22, "✗ bin the lot", ha="center", fontsize=14, color=PINK)
    ax.text(118, 16, "整条只能扔掉", ha="center", fontsize=13, color=MUTED)
    ax.text(80, 4, "Ask the sound recordist — the only one paying attention to the content.  问录音师：只有他们关注内容本身。",
            ha="center", fontsize=11, color=INK)
    save(fig, OUT / "04_sound_is_meaning.jpg")


# 5 - how well we hear
def img_hearing():
    fig, ax = canvas()
    title(ax, "We are exceptionally good at hearing", "我们听见的能力好得惊人")
    xs = [6, 58, 110]
    for x, col in zip(xs, [BLUE, ORANGE, GREEN]):
        box(ax, x, 6, 46, 64, "white", col, lw=3)
    # panel 1: eardrum moves < atom width
    ax.text(29, 63, "Tiniest sound", ha="center", fontsize=14, color=INK)
    ax.text(29, 58, "最轻的声音", ha="center", fontsize=12, color=MUTED)
    ax.add_patch(Ellipse((22, 38), 5, 18, fc=TINT_PINK, ec=INK, lw=2))
    ax.add_patch(Ellipse((25, 38), 5, 18, fc="none", ec=PINK, lw=2, ls="--"))
    ax.add_patch(Circle((38, 38), 3.5, fc=BLUE))
    ax.text(38, 30, "atom 原子", ha="center", fontsize=11, color=INK)
    ax.text(22, 25, "eardrum 鼓膜", ha="center", fontsize=11, color=INK)
    ax.text(29, 16, "moves the eardrum less\nthan an atom's width", ha="center", fontsize=11, color=INK)
    ax.text(29, 9, "鼓膜位移不到一个原子宽", ha="center", fontsize=10.5, color=MUTED)
    # panel 2: range quiet->loud
    ax.text(81, 63, "Quiet → loud", ha="center", fontsize=14, color=INK)
    ax.text(81, 58, "从轻到响的范围", ha="center", fontsize=12, color=MUTED)
    box(ax, 64, 20, 9, 2, ORANGE, INK, r=0.3, lw=1.5)
    ax.text(68.5, 15, "a paperback\n一本平装书", ha="center", fontsize=10, color=INK)
    for i in range(14):
        box(ax, 85, 20 + i * 2.2, 9, 2, ORANGE if i % 2 else BROWN, r=0.3)
    ax.plot([89.5, 97], [51.5, 53.5], color=INK, lw=1.5, ls=":")
    ax.add_patch(Circle((100, 54), 3, fc=TINT_YELLOW, ec=INK, lw=1.5))
    ax.text(99, 44, "moon\n月球", ha="center", fontsize=9.5, color=INK)
    ax.text(89.5, 15, "books to the moon\n书堆到月球", ha="center", fontsize=10, color=INK)
    ax.text(81, 9, "(stack not to scale 未按比例)", ha="center", fontsize=9.5, color=MUTED)
    # panel 3: 96% hot vs cold water
    ax.text(133, 63, "Hot or cold water?", ha="center", fontsize=14, color=INK)
    ax.text(133, 58, "热水还是冷水？", ha="center", fontsize=12, color=MUTED)
    for i in range(100):
        r, c = divmod(i, 10)
        ax.add_patch(Circle((119.5 + c * 3, 51 - r * 3), 1.1, fc=GREEN if i < 96 else PINK))
    ax.text(133, 16, "96 of 100 people can\nhear the difference", ha="center", fontsize=11, color=INK)
    ax.text(133, 9, "100 人中 96 人听得出区别", ha="center", fontsize=10.5, color=MUTED)
    save(fig, OUT / "05_how_well_we_hear.jpg")


# 6 - Foley tricks
def img_foley():
    fig, ax = canvas()
    title(ax, "What you hear isn't what made the sound", "你听到的，并不是真正发声的东西")
    ax.text(36, 69, "On screen  银幕上", ha="center", fontsize=14, color=INK)
    ax.text(122, 69, "Actually recorded  实际录的是", ha="center", fontsize=14, color=INK)
    rows = [("Velociraptor barks", "迅猛龙的吠叫 ·《侏罗纪公园》", "mating tortoises", "交配中的乌龟", GREEN),
            ("The Balrog's roar", "炎魔的声音 ·《指环王》", "a breeze block dragged\nacross a wooden floor", "煤渣砖拖过木地板", ORANGE),
            ("BBC horse-race hooves", "BBC 赛马转播的马蹄声", "a slowed-down\nbuffalo stampede", "放慢的野牛奔腾", BROWN)]
    for i, (a, az, b, bz, col) in enumerate(rows):
        y = 50 - i * 21
        box(ax, 6, y, 60, 16, "white", col, lw=3)
        ax.text(36, y + 10.5, a, ha="center", va="center", fontsize=14, color=INK)
        ax.text(36, y + 4.5, az, ha="center", va="center", fontsize=11.5, color=MUTED)
        box(ax, 94, y, 60, 16, TINT_YELLOW, col, lw=3)
        ax.text(124, y + 10, b, ha="center", va="center", fontsize=12.5, color=INK, linespacing=1.1)
        ax.text(124, y + 3, bz, ha="center", va="center", fontsize=11.5, color=INK)
        arrow(ax, (91, y + 8), (69, y + 8), color=col, lw=3)
    save(fig, OUT / "06_foley.jpg")


# 7 - silence
def img_silence():
    fig, ax = canvas()
    title(ax, "If you have nothing to say, say nothing", "没什么可说，就什么都别说")
    box(ax, 8, 26, 66, 44, "white", PINK, lw=3)
    ax.add_patch(Ellipse((30, 48), 20, 10, fc=PINK, ec=INK, lw=2))
    ax.plot([21, 39], [48, 48], color=INK, lw=2)
    ax.add_patch(Polygon([(50, 58), (56, 50), (52, 50), (58, 40), (48, 50), (52, 50)], fc=YELLOW, ec=INK, lw=1.5))
    ax.text(41, 34, "mouth → trouble", ha="center", fontsize=14, color=INK)
    ax.text(41, 29, "嘴巴会惹麻烦", ha="center", fontsize=12, color=MUTED)
    box(ax, 86, 26, 66, 44, "white", BLUE, lw=3)
    ax.add_patch(Ellipse((104, 49), 10, 16, fc=TINT_PINK, ec=INK, lw=2))
    ax.add_patch(Ellipse((104.5, 49), 4.5, 9, fc="white", ec=INK, lw=1.5))
    waves(ax, 112, 49, -35, 35, n=4, r0=4, dr=4)
    ax.text(140, 49, "learn\n学习", ha="center", va="center", fontsize=14, color=INK)
    ax.text(119, 34, "ears never get you\ninto trouble", ha="center", fontsize=13, color=INK, linespacing=1.1)
    ax.text(119, 28.5, "耳朵永远不会惹麻烦", ha="center", fontsize=12, color=MUTED)
    box(ax, 14, 4, 132, 16, TINT_YELLOW, r=2)
    ax.text(80, 15, "“A man's silence is wonderful to listen to.” — Thomas Hardy", ha="center", va="center", fontsize=14, color=INK)
    ax.text(80, 8.5, "“一个男人的沉默，听起来妙不可言。” —— 托马斯·哈代", ha="center", va="center", fontsize=12, color=INK)
    save(fig, OUT / "07_silence.jpg")


if __name__ == "__main__":
    img_cover(); img_counting(); img_ribbit(); img_sound_meaning(); img_hearing(); img_foley(); img_silence()
