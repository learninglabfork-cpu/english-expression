"""Risograph illustrations for 'Meet the chemists saving endangered animals' (Tim Cernak).

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


# ---------- small drawings ----------
def hexagon(ax, cx, cy, r, ec=INK, fc="none", lw=2.5, inner=True):
    pts = [(cx + r * np.cos(np.pi / 6 + k * np.pi / 3), cy + r * np.sin(np.pi / 6 + k * np.pi / 3)) for k in range(6)]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw))
    if inner:
        ax.add_patch(Circle((cx, cy), r * 0.55, fc="none", ec=ec, lw=lw * 0.8))


def turtle(ax, cx, cy, s=1.0, shell=GREEN, tumors=False, skin=TINT_GREEN):
    for dx, dy in [(-7, -4.5), (7, -4.5), (-7, 4.5), (7, 4.5)]:
        ax.add_patch(Ellipse((cx + dx * s, cy + dy * s), 6 * s, 3 * s, angle=30 * np.sign(dx * dy), fc=skin, ec=INK, lw=1.8))
    ax.add_patch(Circle((cx + 11 * s, cy), 3 * s, fc=skin, ec=INK, lw=1.8))
    ax.add_patch(Circle((cx + 12 * s, cy + 1 * s), 0.6 * s, fc=INK))
    ax.add_patch(Ellipse((cx, cy), 18 * s, 13 * s, fc=shell, ec=INK, lw=2))
    hexagon(ax, cx, cy, 3.2 * s, ec=INK, inner=False, lw=1.5)
    if tumors:
        for dx, dy, r in [(-4, 3, 1.6), (3, -3.5, 1.3), (5, 3, 1.1), (-6, -2, 1.0), (10, -2.5, 1.0)]:
            ax.add_patch(Circle((cx + dx * s, cy + dy * s), r * s, fc=PINK, ec=INK, lw=1.2))


def frog(ax, cx, cy, s=1.0, fc=YELLOW):
    ax.add_patch(Ellipse((cx - 6 * s, cy - 4 * s), 8 * s, 4 * s, fc=fc, ec=INK, lw=1.8))
    ax.add_patch(Ellipse((cx + 6 * s, cy - 4 * s), 8 * s, 4 * s, fc=fc, ec=INK, lw=1.8))
    ax.add_patch(Ellipse((cx, cy), 14 * s, 10 * s, fc=fc, ec=INK, lw=2))
    for dx in (-3.5, 3.5):
        ax.add_patch(Circle((cx + dx * s, cy + 5 * s), 2.2 * s, fc=fc, ec=INK, lw=1.8))
        ax.add_patch(Circle((cx + dx * s, cy + 5.3 * s), 0.9 * s, fc=INK))
    ax.plot([cx - 3 * s, cx, cx + 3 * s], [cy + 1 * s, cy, cy + 1 * s], color=INK, lw=1.6)


def gila(ax, cx, cy, s=1.0):
    body = Ellipse((cx, cy), 26 * s, 9 * s, fc=ORANGE, ec=INK, lw=2)
    ax.add_patch(body)
    ax.add_patch(Polygon([(cx - 12 * s, cy + 2 * s), (cx - 24 * s, cy - 1 * s), (cx - 12 * s, cy - 3 * s)], fc=ORANGE, ec=INK, lw=2))
    ax.add_patch(Ellipse((cx + 15 * s, cy + 0.5 * s), 9 * s, 6 * s, fc=ORANGE, ec=INK, lw=2))
    ax.add_patch(Circle((cx + 17 * s, cy + 2 * s), 0.7 * s, fc=INK))
    for dx in (-8, -2, 4, 9):
        ax.add_patch(Ellipse((cx + dx * s, cy + 0.5 * s), 3.5 * s, 5 * s, fc=INK))
    for dx in (-7, 7):
        ax.plot([cx + dx * s, cx + (dx - 2) * s], [cy - 4 * s, cy - 8 * s], color=INK, lw=3)


def seal(ax, cx, cy, s=1.0, fc="#b8b8b8"):
    ax.add_patch(Ellipse((cx, cy), 16 * s, 8 * s, fc=fc, ec=INK, lw=1.8))
    ax.add_patch(Circle((cx + 7 * s, cy + 3 * s), 3.6 * s, fc=fc, ec=INK, lw=1.8))
    ax.add_patch(Circle((cx + 8.3 * s, cy + 4 * s), 0.6 * s, fc=INK))
    ax.add_patch(Polygon([(cx - 8 * s, cy), (cx - 12 * s, cy + 3 * s), (cx - 12 * s, cy - 3 * s)], fc=fc, ec=INK, lw=1.5))


def bird(ax, cx, cy, s=1.0, fc=BROWN):
    ax.add_patch(Ellipse((cx, cy), 10 * s, 14 * s, fc=fc, ec=INK, lw=2))
    ax.add_patch(Circle((cx, cy + 9 * s), 4.5 * s, fc=fc, ec=INK, lw=2))
    ax.add_patch(Circle((cx + 1.8 * s, cy + 10 * s), 1.1 * s, fc=YELLOW, ec=INK, lw=1))
    ax.add_patch(Polygon([(cx + 4 * s, cy + 9.5 * s), (cx + 7.5 * s, cy + 8 * s), (cx + 4 * s, cy + 7 * s)], fc=YELLOW, ec=INK, lw=1.5))
    ax.add_patch(Polygon([(cx - 5 * s, cy + 3 * s), (cx - 13 * s, cy - 4 * s), (cx - 4 * s, cy - 5 * s)], fc=fc, ec=INK, lw=1.8))


def tree(ax, cx, cy, s=1.0):
    ax.add_patch(Rectangle((cx - 1.5 * s, cy - 14 * s), 3 * s, 7 * s, fc=BROWN, ec=INK, lw=1.5))
    for i, w in enumerate([18, 14, 10]):
        y0 = cy - 8 * s + i * 7 * s
        ax.add_patch(Polygon([(cx - w / 2 * s, y0), (cx + w / 2 * s, y0), (cx, y0 + 10 * s)], fc=GREEN, ec=INK, lw=1.8))


def pill(ax, cx, cy, s=1.0, a=PINK, b="white", ang=30):
    t = np.deg2rad(ang)
    d = np.array([np.cos(t), np.sin(t)]) * 3.5 * s
    ax.add_patch(FancyBboxPatch((cx - 3.5 * s, cy - 2.5 * s), 7 * s, 5 * s, boxstyle=f"round,pad=0,rounding_size={2.4*s}",
                                fc=b, ec=INK, lw=2, transform=ax.transData))
    ax.add_patch(FancyBboxPatch((cx - 3.5 * s, cy - 2.5 * s), 3.5 * s, 5 * s, boxstyle=f"round,pad=0,rounding_size={2.4*s}",
                                fc=a, ec=INK, lw=2))


def label(ax, x, y, en, zh, fs=13, color=INK, ha="center", gap=4.5):
    ax.text(x, y, en, ha=ha, va="center", fontsize=fs, color=color)
    ax.text(x, y - gap, zh, ha=ha, va="center", fontsize=fs - 1, color=MUTED)


# 1 ─ cover: conservation chemistry
def img_cover():
    fig, ax = canvas()
    title(ax, "Conservation chemistry", "保护化学：为濒危动物造药")
    # medicine side
    box(ax, 6, 14, 46, 54, TINT_YELLOW, INK, lw=2)
    hexagon(ax, 22, 46, 7)
    hexagon(ax, 34.1, 53, 7, inner=False)
    ax.plot([34.1, 34.1], [60, 64], color=INK, lw=2.5)
    ax.text(36, 65.5, "OH", fontsize=11, color=INK, va="center")
    pill(ax, 37, 34, 1.4)
    label(ax, 29, 22, "modern medicine", "现代医学", fs=13)
    arrow(ax, (55, 41), (73, 41), color=PINK, lw=4)
    ax.text(64, 47, "fast", ha="center", fontsize=12, color=INK)
    ax.text(64, 34, "快速", ha="center", fontsize=11, color=MUTED)
    # animals side
    box(ax, 76, 14, 78, 54, "white", GREEN, lw=3)
    turtle(ax, 96, 50, 0.95, tumors=True)
    frog(ax, 136, 51, 1.0)
    gila(ax, 113, 29, 0.85)
    label(ax, 96, 37.5, "sea turtle", "海龟", fs=11, gap=3.8)
    label(ax, 136, 39, "golden frog", "金蛙", fs=11, gap=3.8)
    label(ax, 113, 19.5, "Gila monster", "希拉毒蜥", fs=11, gap=3.8)
    ax.text(80, 6, "Make medicines fast enough to prevent extinction  ·  以足够快的速度造药，阻止物种灭绝",
            ha="center", fontsize=12.5, color=INK)
    save(fig, OUT / "01_conservation_chemistry.jpg")


# 2 ─ three waves that sped up medicine
def img_faster():
    fig, ax = canvas()
    title(ax, "A golden era of medicine", "医学的黄金时代：研发越来越快")
    waves = [("Genomics", "基因组学", BLUE), ("Robotics", "机器人技术", ORANGE), ("Artificial intelligence", "人工智能", PINK)]
    for i, (en, zh, c) in enumerate(waves):
        x = 10 + i * 50
        h = 16 + i * 14
        box(ax, x, 16, 40, h, c, INK, r=1.5)
        ax.text(x + 20, 16 + h + 9, en, ha="center", fontsize=15, color=INK)
        ax.text(x + 20, 16 + h + 3.5, zh, ha="center", fontsize=13, color=MUTED)
        ax.text(x + 20, 16 + h / 2, f"{i+1}", ha="center", va="center", fontsize=26, color="white")
        if i < 2:
            arrow(ax, (x + 41, 16 + h / 2), (x + 49, 16 + h / 2 + 7), color=INK)
    ax.plot([6, 154], [16, 16], color=INK, lw=2.5)
    ax.text(80, 8, "first  →  then  →  today      speed of inventing medicines  ·  新药研发的速度",
            ha="center", fontsize=12.5, color=INK)
    save(fig, OUT / "02_faster_medicine.jpg")


# 3 ─ sea turtle tumour → protein target → matched drug
def img_turtle_target():
    fig, ax = canvas()
    title(ax, "From a sick turtle to a drug target", "从病龟到药物靶点")
    turtle(ax, 26, 46, 1.4, tumors=True)
    label(ax, 26, 24, "Bellatrix: riddled in tumours", "贝拉特丽克丝：满身肿瘤", fs=12)
    arrow(ax, (48, 46), (60, 46))
    # protein ribbon (folded by AI)
    t = np.linspace(0, 1, 400)
    xs = 80 + 13 * np.sin(2 * np.pi * 2.2 * t) * (1 - 0.3 * t) + 4 * np.cos(9 * np.pi * t)
    ys = 30 + 32 * t + 3 * np.sin(14 * np.pi * t)
    ax.plot(xs, ys, color=BLUE, lw=5, solid_capstyle="round")
    ax.add_patch(Wedge((92, 48), 6, 100, 260, width=2.2, fc=TINT_YELLOW, ec=INK, lw=1.5))
    label(ax, 80, 22, "tumour protein, folded by AI", "肿瘤蛋白（AI 折叠预测）", fs=12)
    arrow(ax, (100, 46), (112, 46))
    hexagon(ax, 126, 50, 6, ec=PINK, lw=3)
    hexagon(ax, 136.4, 44, 6, ec=PINK, lw=3, inner=False)
    ax.text(131, 62, "?  candidate medicine", ha="center", fontsize=12, color=INK)
    label(ax, 131, 22, "match a winning molecule", "匹配有效的分子", fs=12)
    ax.text(80, 8, "Cancer is the main reason sea turtles strand on US beaches  ·  癌症是美国海龟搁浅的首要原因",
            ha="center", fontsize=12, color=INK)
    save(fig, OUT / "03_turtle_target.jpg")


# 4 ─ outbreaks in the wild
def img_threats():
    fig, ax = canvas()
    title(ax, "Pandemics in the wild", "野外的大流行病")
    # left: elephant seal pups, >95% lost
    box(ax, 5, 8, 72, 62, "white", BLUE, lw=3)
    label(ax, 41, 64, "Avian flu · Argentina", "禽流感 · 阿根廷", fs=13)
    for k in range(20):
        r, c = divmod(k, 5)
        x, y = 18 + c * 12.5, 50 - r * 8.5
        seal(ax, x, y, 0.5, fc=TINT_ORANGE if k == 19 else "#b8b8b8")
        if k != 19:
            ax.plot([x - 4, x + 4], [y - 2.5, y + 2.5], color=PINK, lw=2.5)
    label(ax, 41, 15.5, ">95% of elephant seal pups lost", "超过 95% 的象海豹幼崽死亡", fs=12)
    # right: chytrid
    box(ax, 83, 8, 72, 62, "white", GREEN, lw=3)
    label(ax, 119, 64, "Chytrid fungus", "壶菌感染", fs=13)
    ax.add_patch(Circle((108, 42), 6, fc=TINT_GREEN, ec=INK, lw=2))
    tt = np.linspace(0, 1, 100)
    ax.plot(102 - 14 * tt, 42 + 2.5 * np.sin(tt * 4 * np.pi), color=INK, lw=2.2)
    label(ax, 102, 28, "it swims!", "它会游泳！", fs=12)
    frog(ax, 136, 44, 1.0, fc=YELLOW)
    ax.plot([129, 143], [37, 51], color=PINK, lw=3)
    ax.plot([129, 143], [51, 37], color=PINK, lw=3)
    label(ax, 136, 28, "frog species", "蛙类物种", fs=12)
    label(ax, 119, 15.5, "hundreds of species already extinct", "已致数百种蛙类灭绝", fs=12)
    save(fig, OUT / "04_wildlife_threats.jpg")


# 5 ─ the Gila monster paradox
def img_gila():
    fig, ax = canvas()
    title(ax, "The Gila monster paradox", "希拉毒蜥悖论")
    gila(ax, 80, 54, 1.0)
    ax.text(80, 42, "Pebbles  佩布尔斯", ha="center", fontsize=13, color=INK)
    # left: what it gave us
    box(ax, 6, 8, 58, 30, TINT_YELLOW, INK, lw=2)
    label(ax, 35, 31, "Its saliva → first weight-loss drug", "唾液 → 第一种减肥药", fs=12.5)
    ax.text(35, 18, "$ multibillion-dollar empire", ha="center", fontsize=13, color=INK)
    ax.text(35, 13, "数十亿美元的制药帝国", ha="center", fontsize=12, color=MUTED)
    # right: what it got
    box(ax, 96, 8, 58, 30, "white", PINK, lw=3)
    label(ax, 125, 31, "Cryptosporidium infection", "感染隐孢子虫", fs=12.5)
    ax.text(125, 18, "−30% body weight · no treatment", ha="center", fontsize=12.5, color=INK)
    ax.text(125, 13, "体重下降约 30% · 无药可治", ha="center", fontsize=12, color=MUTED)
    arrow(ax, (64, 58), (40, 40), color=ORANGE, rad=0.2)
    arrow(ax, (96, 58), (120, 40), color=PINK, rad=-0.2)
    ax.text(26, 58, "gave us", ha="center", fontsize=12, color=INK); ax.text(26, 53.5, "给了我们", ha="center", fontsize=11, color=MUTED)
    ax.text(134, 58, "got back", ha="center", fontsize=12, color=INK); ax.text(134, 53.5, "它得到的", ha="center", fontsize=11, color=MUTED)
    save(fig, OUT / "05_gila_paradox.jpg")


# 6 ─ the rescue pipeline
def img_rescue():
    fig, ax = canvas()
    title(ax, "How Pebbles was saved", "佩布尔斯获救记")
    steps = [("Poop sample", "粪便样本", "from the\nCreature Conservancy", "来自生灵保护所", BROWN),
             ("Extract parasite", "提取寄生虫", "C. varanii —\nbleach can't kill it", "漂白剂也杀不死", BLUE),
             ("AI agent", "AI 智能体", "scours the whole\nmedical literature", "检索全部医学文献", ORANGE),
             ("Paromomycin", "巴龙霉素", "dissolves its\nprotective layer", "溶解其保护层", PINK),
             ("Recovery", "康复", "tests negative,\nweight regained", "检测阴性，体重回升", GREEN)]
    for i, (en, zh, d, dz, c) in enumerate(steps):
        x = 4 + i * 31.5
        box(ax, x, 12, 27, 56, "white", c, lw=3)
        box(ax, x, 58, 27, 10, c)
        ax.text(x + 13.5, 63, f"{i+1}", ha="center", va="center", fontsize=16, color="white")
        ax.text(x + 13.5, 52, en, ha="center", va="center", fontsize=12, color=INK)
        ax.text(x + 13.5, 47, zh, ha="center", va="center", fontsize=12, color=MUTED)
        ax.text(x + 13.5, 34, d, ha="center", va="center", fontsize=10, color=INK, linespacing=1.3)
        ax.text(x + 13.5, 23, dz, ha="center", va="center", fontsize=10, color=MUTED)
        if i < 4:
            arrow(ax, (x + 27.3, 40), (x + 31.3, 40), lw=2)
    ax.text(80, 5, "Now in remission for a full year  ·  已缓解整整一年", ha="center", fontsize=13, color=INK)
    save(fig, OUT / "06_pebbles_rescue.jpg")


# 7 ─ projects in the lab today
def img_projects():
    fig, ax = canvas()
    title(ax, "Precision medicine for any patient", "精准医学，适用于任何患者")
    cards = [("Raptors", "猛禽", "avian flu → precision antivirals", "禽流感 → 精准抗病毒药", BROWN),
             ("Eastern hemlock", "铁杉", "invasive sap-sucker →\nselective insecticide", "入侵吸汁昆虫 → 选择性杀虫剂", GREEN),
             ("Panamanian golden frog", "巴拿马金蛙", "chytrid → potent antifungals\n(last seen wild: 2009)", "壶菌 → 强效抗真菌药", ORANGE)]
    for i, (en, zh, d, dz, c) in enumerate(cards):
        x = 6 + i * 51
        box(ax, x, 8, 46, 62, "white", c, lw=3)
        cx = x + 23
        if i == 0:
            bird(ax, cx, 46, 0.95)
        elif i == 1:
            tree(ax, cx, 50, 0.95)
        else:
            frog(ax, cx, 48, 1.1)
        ax.text(cx, 32, en, ha="center", fontsize=13, color=INK)
        ax.text(cx, 27, zh, ha="center", fontsize=12, color=MUTED)
        ax.text(cx, 18.5, d, ha="center", va="center", fontsize=10, color=INK, linespacing=1.3)
        ax.text(cx, 11.5, dz, ha="center", va="center", fontsize=10, color=MUTED)
    ax.text(80, 72.5, "two legs, four legs, feathers or a shell  ·  两条腿、四条腿、羽毛还是甲壳", ha="center", fontsize=11.5, color=INK)
    save(fig, OUT / "07_lab_projects.jpg")


# 8 ─ refuse to accept both
def img_both():
    fig, ax = canvas()
    title(ax, "Refuse to accept both", "拒绝接受两者并存")
    box(ax, 6, 22, 64, 46, TINT_YELLOW, INK, lw=2)
    label(ax, 38, 61, "Golden era of medicine", "医学的黄金时代", fs=14)
    pill(ax, 24, 40, 1.6)
    pill(ax, 38, 44, 1.4, a=BLUE)
    hexagon(ax, 54, 41, 6)
    box(ax, 90, 22, 64, 46, "white", PINK, lw=3)
    label(ax, 122, 61, "Mass extinction", "大灭绝", fs=14)
    turtle(ax, 103, 40, 0.65, shell="#b8b8b8", skin="#b8b8b8")
    frog(ax, 124, 41, 0.75, fc="#b8b8b8")
    seal(ax, 143, 39, 0.65)
    ax.text(122, 28, "fading species", ha="center", fontsize=12, color=INK)
    ax.text(122, 24, "正在消失的物种", ha="center", fontsize=11, color=MUTED)
    ax.text(80, 45, "+", ha="center", va="center", fontsize=30, color=INK)
    box(ax, 50, 3, 60, 11, GREEN)
    arrow(ax, (38, 21), (49, 10), color=GREEN, rad=0.3)
    arrow(ax, (122, 21), (111, 10), color=GREEN, rad=-0.3)
    ax.text(80, 10.5, "Conservation chemistry", ha="center", va="center", fontsize=13, color="white")
    ax.text(80, 5.8, "保护化学", ha="center", va="center", fontsize=12, color="white")
    save(fig, OUT / "08_refuse_both.jpg")


if __name__ == "__main__":
    for f in (img_cover, img_faster, img_turtle_target, img_threats, img_gila, img_rescue, img_projects, img_both):
        f()
