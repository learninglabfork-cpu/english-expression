"""Risograph illustrations for 'Why my lab keeps donated human organs alive' (Greg Tietjen).

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def kidney(ax, cx, cy, s=1.0, fc=TINT_PINK, bg=BG):
    """Bean shape: an ellipse with a notch on the right."""
    ax.add_patch(Ellipse((cx, cy), 14 * s, 20 * s, fc=fc, ec=INK, lw=2.5))
    ax.add_patch(Ellipse((cx + 6.5 * s, cy), 6 * s, 7 * s, fc=bg, ec=bg, lw=0))
    ax.plot([cx + 2 * s, cx + 8 * s], [cy, cy], color=BLUE, lw=3)


def drop(ax, cx, cy, s=1.0, fc=BLUE):
    ax.add_patch(Circle((cx, cy), 1.4 * s, fc=fc, ec=fc))
    ax.add_patch(Polygon([(cx - 1.35 * s, cy + 0.3 * s), (cx + 1.35 * s, cy + 0.3 * s), (cx, cy + 3 * s)],
                         fc=fc, ec=fc))


# 1 ─ cover: a donated organ kept alive in a perfusion chamber, as a test bed
def img_cover():
    fig, ax = canvas()
    title(ax, "Keeping donated organs alive to test medicine", "让捐献的器官“活着”，用来测试药物")
    # chamber
    box(ax, 50, 14, 60, 50, TINT_YELLOW, INK, r=4)
    ax.text(80, 59, "organ chamber · 器官培养舱", ha="center", fontsize=12, color=INK)
    kidney(ax, 76, 36, 1.6, bg=TINT_YELLOW)
    # perfusion tubes
    ax.plot([30, 50], [44, 44], color=PINK, lw=5)
    ax.plot([110, 130], [30, 30], color=BLUE, lw=5)
    ax.plot([70, 70, 50], [40, 44, 44], color=PINK, lw=5)
    ax.plot([90, 90, 110], [32, 30, 30], color=BLUE, lw=5)
    arrow(ax, (18, 44), (32, 44), PINK)
    arrow(ax, (128, 30), (142, 30), BLUE)
    ax.text(18, 50, "oxygen + nutrients\n氧气 + 养分", ha="left", fontsize=11, color=INK)
    ax.text(142, 36, "measure\n检测", ha="right", fontsize=11, color=INK)
    # syringe = new drug
    ax.add_patch(Rectangle((96, 44), 4, 12, fc="white", ec=INK, lw=2, angle=35))
    ax.plot([91.5, 88], [43, 39.5], color=INK, lw=2.5)
    ax.text(103, 52, "new drug\n新药", ha="left", fontsize=11, color=INK)
    # donor heart
    ax.text(25, 18, "donated for research\n捐献用于科研", ha="center", fontsize=12, color=BLUE)
    ax.add_patch(Circle((22, 28), 2.5, fc=PINK, ec=PINK))
    ax.add_patch(Circle((27, 28), 2.5, fc=PINK, ec=PINK))
    ax.add_patch(Polygon([(19.6, 27.2), (29.4, 27.2), (24.5, 21.8)], fc=PINK, ec=PINK))
    ax.text(135, 18, "fail fast — safely\n安全地快速失败", ha="center", fontsize=12, color=INK)
    save(fig, OUT / "01_organ_lab.jpg")


# 2 ─ fail fast vs glacial
def img_fast_slow():
    fig, ax = canvas()
    title(ax, "Fail fast vs. glacial pace", "快速失败 vs. 慢如冰川")
    box(ax, 6, 8, 70, 62, TINT_YELLOW, INK)
    box(ax, 84, 8, 70, 62, "white", BLUE)
    ax.text(41, 64, "Technology · 科技", ha="center", fontsize=15, color=INK)
    ax.text(119, 64, "Medicine: glacial · 医学：慢如冰川", ha="center", fontsize=15, color=BLUE)
    # loop: try -> fail -> learn
    steps = [("try\n尝试", 41, 50), ("fail\n失败", 60, 30), ("learn\n学习", 22, 30)]
    for t, x, y in steps:
        ax.add_patch(Circle((x, y), 7, fc="white", ec=INK, lw=2))
        ax.text(x, y, t, ha="center", va="center", fontsize=11, color=INK)
    arrow(ax, (47, 46), (57, 36), ORANGE, rad=-0.2)
    arrow(ax, (53, 28), (29, 28), ORANGE, rad=-0.2)
    arrow(ax, (24, 37), (35, 47), ORANGE, rad=-0.2)
    ax.text(41, 13, "many loops a day, faster with AI\n每天多次循环，有了 AI 更快", ha="center", fontsize=11, color=INK)
    # glacier + snail
    ax.add_patch(Polygon([(92, 22), (104, 50), (114, 40), (124, 54), (146, 22)], fc="white", ec=BLUE, lw=2.5))
    ax.plot([92, 146], [22, 22], color=BLUE, lw=2.5)
    ax.add_patch(Circle((112, 27), 3.2, fc=BROWN, ec=INK, lw=1.5))
    ax.plot([108, 118], [24, 24], color=INK, lw=2.5)
    ax.text(119, 15, "a mistake can cost a life\n一次失误就可能让人丧命", ha="center", fontsize=11, color=PINK)
    save(fig, OUT / "02_fast_vs_slow.jpg")


# 3 ─ drug development numbers
def img_odds():
    fig, ax = canvas()
    title(ax, "The cost of going slow", "放慢脚步的代价")
    stats = [("10–15 yrs", "years per new drug\n每种新药耗时", BLUE),
             ("$2B+", "to bring one drug through\n一种新药的花费", ORANGE)]
    for i, (big, small, c) in enumerate(stats):
        y = 52 - i * 30
        box(ax, 6, y, 54, 24, "white", c)
        ax.text(33, y + 16, big, ha="center", va="center", fontsize=24, color=c)
        ax.text(33, y + 6, small, ha="center", va="center", fontsize=11, color=INK)
    # 100 pills, 10 succeed
    ax.text(110, 66, "Of 100 drugs that start clinical trials…", ha="center", fontsize=12, color=INK)
    ax.text(110, 61, "每 100 种进入临床试验的药物……", ha="center", fontsize=11, color=BLUE)
    for k in range(100):
        r, c = divmod(k, 10)
        x, y = 72 + c * 6.8, 54 - r * 4.3
        col = GREEN if k < 10 else PINK
        ax.add_patch(FancyBboxPatch((x, y), 5, 2.6, boxstyle="round,pad=0,rounding_size=1.3",
                                    fc=col, ec=col))
    ax.add_patch(Rectangle((70, 4), 3, 3, fc=GREEN, ec=GREEN))
    ax.text(75, 5.5, "≈10 succeed 成功", va="center", fontsize=11, color=INK)
    ax.add_patch(Rectangle((113, 4), 3, 3, fc=PINK, ec=PINK))
    ax.text(118, 5.5, "≈90 fail 失败", va="center", fontsize=11, color=INK)
    save(fig, OUT / "03_drug_odds.jpg")


# 4 ─ organs keep doing their job
def img_organs():
    fig, ax = canvas()
    title(ax, "Give an organ what it needs, it does its job", "给器官所需，它就会各司其职")
    box(ax, 8, 10, 66, 58, TINT_YELLOW, INK)
    box(ax, 86, 10, 66, 58, TINT_YELLOW, INK)
    kidney(ax, 30, 42, 1.5, bg=TINT_YELLOW)
    ax.text(41, 62, "Kidney · 肾脏", ha="center", fontsize=14, color=INK)
    for i in range(4):
        drop(ax, 52 + (i % 2) * 6, 50 - i * 6, 1.1, BLUE)
    arrow(ax, (50, 26), (62, 20), BLUE)
    ax.text(41, 16, "filters blood · 过滤血液", ha="center", fontsize=12, color=INK)
    # liver: wedge-ish polygon
    ax.add_patch(Polygon([(92, 46), (102, 56), (128, 54), (136, 44), (118, 32), (100, 34)],
                         fc=BROWN, ec=INK, lw=2.5))
    ax.text(119, 62, "Liver · 肝脏", ha="center", fontsize=14, color=INK)
    for i, (x, y) in enumerate([(140, 50), (144, 42), (138, 36)]):
        ax.add_patch(Circle((x, y), 2, fc=PINK, ec=INK, lw=1.2))
    drop(ax, 112, 22, 1.5, GREEN)
    ax.text(119, 16, "makes proteins (pink) and bile (green)", ha="center", fontsize=12, color=INK)
    ax.text(119, 11.8, "合成蛋白质、分泌胆汁", ha="center", fontsize=11, color=BLUE)
    save(fig, OUT / "04_organs_at_work.jpg")


# 5 ─ signal vs noise
def img_signal():
    fig, ax = canvas()
    title(ax, "Turn the volume up on the signal", "把信号的“音量”调大")
    rng = np.random.default_rng(3)
    t = np.linspace(0, 60, 400)
    sig = 3 * np.sin(t / 2.5)
    box(ax, 6, 8, 70, 60, "white", INK)
    box(ax, 84, 8, 70, 60, "white", INK)
    ax.text(41, 62, "Patient: blood sample", ha="center", fontsize=13, color=INK)
    ax.text(41, 57, "病人：血样", ha="center", fontsize=12, color=BLUE)
    ax.text(119, 62, "Isolated organ", ha="center", fontsize=13, color=INK)
    ax.text(119, 57, "离体器官", ha="center", fontsize=12, color=BLUE)
    noisy = sig * 0.35 + rng.normal(0, 2.2, t.size)
    ax.plot(11 + t, 34 + noisy, color=PINK, lw=1.5)
    ax.plot(89 + t, 34 + sig * 2.2, color=BLUE, lw=3)
    ax.text(41, 15, "signal from everywhere = noise\n全身各处的信号 = 噪声", ha="center", fontsize=11, color=INK)
    ax.text(119, 15, "clear, loud signal\n清晰响亮的信号", ha="center", fontsize=11, color=INK)
    save(fig, OUT / "05_signal_noise.jpg")


# 6 ─ targeted delivery
def img_target():
    fig, ax = canvas()
    title(ax, "Straight into the tumor", "把药物直接送进肿瘤")
    box(ax, 6, 8, 70, 60, "white", PINK)
    box(ax, 84, 8, 70, 60, TINT_YELLOW, GREEN)
    ax.text(41, 62, "Chemo circulates · 化疗全身循环", ha="center", fontsize=12, color=INK)
    ax.text(119, 62, "Direct delivery · 直接递送", ha="center", fontsize=12, color=INK)
    # body outline left
    ax.add_patch(Circle((41, 50), 5, fc="white", ec=INK, lw=2))
    box(ax, 33, 18, 16, 26, "white", INK, r=4)
    rng = np.random.default_rng(1)
    for _ in range(26):
        x, y = rng.uniform(30, 52), rng.uniform(16, 54)
        ax.add_patch(Circle((x, y), 0.9, fc=PINK, ec=PINK))
    ax.text(41, 11, "hits the whole body\n波及全身", ha="center", fontsize=11, color=INK)
    # lung with tumor right
    ax.add_patch(Ellipse((112, 34), 16, 30, fc=TINT_PINK, ec=INK, lw=2.5))
    ax.add_patch(Circle((114, 30), 4, fc=BROWN, ec=INK, lw=2))
    ax.text(100, 20, "tumor 肿瘤", ha="right", fontsize=11, color=INK)
    ax.plot([101, 110], [21, 28], color=INK, lw=1.5)
    ax.add_patch(Rectangle((134, 40), 4, 13, fc="white", ec=INK, lw=2, angle=45))
    ax.plot([128.5, 118], [39.5, 32], color=GREEN, lw=3)
    for x, y in [(115, 31), (113, 29), (115.5, 28.5)]:
        ax.add_patch(Circle((x, y), 0.9, fc=GREEN, ec=GREEN))
    ax.text(119, 11, "only where it's needed\n只作用于需要的地方", ha="center", fontsize=11, color=INK)
    save(fig, OUT / "06_targeted_delivery.jpg")


# 7 ─ digital → physical → patient
def img_digital():
    fig, ax = canvas()
    title(ax, "Digital first, then organ, then patient", "先数字，再器官，最后到病人")
    steps = [("1 Digital model", "数字模型", "run simulated tests\n运行模拟测试", BLUE, TINT_YELLOW),
             ("2 Physical organ", "实体器官", "confirm the result\n验证结果", PINK, "white"),
             ("3 Patient", "病人", "only after both\n两步之后才进行", GREEN, "white")]
    for i, (en, zh, note, c, fc) in enumerate(steps):
        x = 6 + i * 52
        box(ax, x, 22, 44, 44, fc, c, lw=3)
        ax.text(x + 22, 60, en, ha="center", fontsize=13, color=INK)
        ax.text(x + 22, 55, zh, ha="center", fontsize=12, color=c if c != GREEN else INK)
        ax.text(x + 22, 27, note, ha="center", fontsize=11, color=INK)
        if i < 2:
            arrow(ax, (x + 45, 44), (x + 51, 44), INK)
    # icons
    for r in range(3):
        for c in range(4):
            ax.add_patch(Rectangle((16 + c * 6, 36 + r * 5), 4, 3, fc=BLUE, ec=BLUE))
    kidney(ax, 80, 42, 0.9, bg="white")
    ax.add_patch(Circle((132, 47), 4, fc=TINT_PINK, ec=INK, lw=2))
    box(ax, 126, 34, 12, 9, TINT_PINK, INK, r=3)
    ax.text(80, 12, "every organ adds to the model of human biology → massive scale",
            ha="center", fontsize=12, color=INK)
    ax.text(80, 6.5, "每个器官都在充实人类生物学模型 → 大规模扩展", ha="center", fontsize=11, color=BLUE)
    save(fig, OUT / "07_digital_first.jpg")


# 8 ─ universe of data, stewardship
def img_universe():
    fig, ax = canvas()
    title(ax, "One gift, a universe of data", "一份馈赠，一整个数据宇宙")
    rng = np.random.default_rng(7)
    for _ in range(60):
        ang, rad = rng.uniform(0, 2 * np.pi), rng.uniform(14, 30)
        x, y = 80 + rad * np.cos(ang) * 1.6, 38 + rad * np.sin(ang) * 0.9
        ax.add_patch(Circle((x, y), rng.uniform(0.6, 1.4), fc=str(rng.choice([BLUE, PINK, ORANGE])), ec="none"))
    kidney(ax, 79, 38, 1.4)
    ax.text(18, 46, "a grieving family\n一个悲痛的家庭", ha="center", fontsize=12, color=BLUE)
    ax.add_patch(Circle((15, 30), 2.4, fc=PINK, ec=PINK))
    ax.add_patch(Circle((21, 30), 2.4, fc=PINK, ec=PINK))
    ax.add_patch(Polygon([(12.7, 29.2), (23.3, 29.2), (18, 23.5)], fc=PINK, ec=PINK))
    ax.text(142, 46, "new questions\n全新的问题", ha="center", fontsize=12, color=INK)
    ax.text(142, 30, "?", ha="center", va="center", fontsize=34, color=ORANGE)
    ax.text(80, 9, "stewardship: turning loss into knowledge · 守护：把失去化为知识",
            ha="center", fontsize=12, color=INK)
    save(fig, OUT / "08_universe_of_data.jpg")


if __name__ == "__main__":
    ALL = (img_cover, img_fast_slow, img_odds, img_organs, img_signal, img_target, img_digital, img_universe)
    only = sys.argv[2:]   # optional: draw only these function names (saves memory)
    for f in ALL:
        if not only or f.__name__ in only:
            f()
