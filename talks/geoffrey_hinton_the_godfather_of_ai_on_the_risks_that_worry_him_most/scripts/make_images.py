import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Risograph illustrations for 'The "godfather of AI" on the risks that worry him most'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def t2(ax, x, y, en, zh, size=12, col=INK, zcol=MUTED, gap=4.2, ha="center", bold=False):
    """English line with its Chinese line just below."""
    ax.text(x, y, en, ha=ha, va="center", fontsize=size, color=col, weight="bold" if bold else "normal")
    ax.text(x, y - gap, zh, ha=ha, va="center", fontsize=size - 1, color=zcol)


def robot(ax, cx, cy, s=1.0, body=TINT_YELLOW):
    ax.add_patch(FancyBboxPatch((cx - 7 * s, cy - 6 * s), 14 * s, 12 * s,
                                boxstyle=f"round,pad=0,rounding_size={2 * s}", fc=body, ec=INK, lw=2))
    ax.add_patch(Circle((cx - 3 * s, cy + 1 * s), 1.4 * s, fc=INK))
    ax.add_patch(Circle((cx + 3 * s, cy + 1 * s), 1.4 * s, fc=INK))
    ax.plot([cx - 3 * s, cx + 3 * s], [cy - 3 * s, cy - 3 * s], color=INK, lw=2)
    ax.plot([cx, cx], [cy + 6 * s, cy + 9 * s], color=INK, lw=2)
    ax.add_patch(Circle((cx, cy + 9.5 * s), 1.2 * s, fc=PINK, ec=INK, lw=1.5))
    ax.add_patch(Rectangle((cx - 5 * s, cy - 16 * s), 10 * s, 9 * s, fc=body, ec=INK, lw=2))


def elephant(ax, cx, cy, s=1.0, fc=PINK, ec=INK):
    ax.add_patch(Ellipse((cx, cy), 14 * s, 9 * s, fc=fc, ec=ec, lw=1.8))
    ax.add_patch(Circle((cx - 7 * s, cy + 2 * s), 4.2 * s, fc=fc, ec=ec, lw=1.8))
    ax.add_patch(Ellipse((cx - 5 * s, cy + 2.5 * s), 4 * s, 5.5 * s, fc=fc, ec=ec, lw=1.5))
    ax.plot([cx - 10.5 * s, cx - 12 * s, cx - 11 * s], [cy + 1 * s, cy - 4 * s, cy - 6 * s], color=ec, lw=2.5 * s)
    ax.add_patch(Circle((cx - 8.5 * s, cy + 3.3 * s), 0.6 * s, fc=INK))
    for dx in (-4.5, -1.5, 2, 5):
        ax.add_patch(Rectangle((cx + dx * s - 1 * s, cy - 8 * s), 2 * s, 4.5 * s, fc=fc, ec=ec, lw=1.5))


def hen(ax, cx, cy, s=1.0, fc="white", angry=False):
    ax.add_patch(Ellipse((cx, cy), 9 * s, 7 * s, fc=fc, ec=INK, lw=1.6))
    ax.add_patch(Circle((cx + 4 * s, cy + 3.5 * s), 2.4 * s, fc=fc, ec=INK, lw=1.6))
    ax.add_patch(Polygon([(cx + 6.2 * s, cy + 4 * s), (cx + 8.2 * s, cy + 3.3 * s), (cx + 6.2 * s, cy + 2.6 * s)],
                         fc=ORANGE, ec=INK, lw=1))
    ax.add_patch(Wedge((cx + 4 * s, cy + 5.6 * s), 1.4 * s, 0, 180, fc=PINK, ec=PINK))
    ax.add_patch(Circle((cx + 4.6 * s, cy + 4 * s), 0.45 * s, fc=INK))
    if angry:
        ax.plot([cx + 3.6 * s, cx + 5.4 * s], [cy + 5.2 * s, cy + 4.6 * s], color=INK, lw=1.6)


def egg(ax, x, y, s=1.0):
    ax.add_patch(Ellipse((x, y), 2.4 * s, 3.2 * s, fc=TINT_YELLOW, ec=INK, lw=1.2))


# 1 ─ cover: the hierarchy of risks
def img_risks():
    fig, ax = canvas()
    title(ax, "The risks that worry Geoffrey Hinton most", "“AI 教父”杰弗里·辛顿最担心的风险", y=84)
    cols = [
        ("Bad actors", "恶意行为者", PINK, TINT_PINK,
         [("cyberattacks", "网络攻击"), ("biological viruses", "生物病毒"), ("fake election videos", "假视频干扰选举")]),
        ("Side effects", "副作用", ORANGE, TINT_ORANGE,
         [("chatbots harming teens", "聊天机器人伤害青少年"), ("massive unemployment", "大规模失业"),
          ("profit first", "唯利是图")]),
        ("Existential threat", "生存威胁", BLUE, TINT_YELLOW,
         [("AI taking over", "AI 取代人类"), ("smarter than us", "比我们更聪明"), ("hard to understand", "难以看懂")]),
    ]
    for i, (en, zh, col, tint, items) in enumerate(cols):
        x = 6 + i * 51
        box(ax, x, 12, 46, 58, "white", col, lw=3)
        box(ax, x, 59, 46, 11, col, r=2.5)
        ax.text(x + 23, 64.5, en, ha="center", va="center", fontsize=15, color="white", weight="bold")
        ax.text(x + 23, 54, zh, ha="center", va="center", fontsize=14, color=INK, weight="bold")
        for k, (ie, iz) in enumerate(items):
            y = 43 - k * 11
            box(ax, x + 3, y - 4.6, 40, 9.2, TINT_YELLOW if col != BLUE else "white", col, lw=1.5, r=1.5)
            ax.text(x + 23, y + 1.6, ie, ha="center", va="center", fontsize=11.5, color=INK)
            ax.text(x + 23, y - 2.4, iz, ha="center", va="center", fontsize=10, color=MUTED)
    ax.text(31, 5.5, "short-term · 短期", ha="center", fontsize=12, color=PINK, weight="bold")
    ax.text(129, 5.5, "long-term · 长期", ha="center", fontsize=12, color=BLUE, weight="bold")
    arrow(ax, (50, 7.5), (108, 7.5), INK, lw=2.5)
    ax.text(79, 3, "his one rule for a superintelligence: “Be nice to people.” · 善待人类",
            ha="center", va="center", fontsize=10.5, color=INK)
    save(fig, OUT / "01_risk_hierarchy.jpg")


# 2 ─ predictions, right and wrong
def img_predictions():
    fig, ax = canvas()
    title(ax, "Hinton's predictions: two hits, one famous miss", "辛顿的预测：两次说中，一次出名的失误")
    ax.plot([10, 150], [44, 44], color=INK, lw=3)
    events = [
        (25, "50 yrs ago", "Neural nets will take over\nfrom symbolic AI", "神经网络将取代符号 AI", GREEN, "✓ right · 说中"),
        (80, "2009", "NeurIPS: “Buy Nvidia chips”\n(Jensen: not until 2012)", "“去买英伟达芯片”\n（黄仁勋 2012 年才想到）", GREEN,
         "✓ right · 说中"),
        (135, "hospital talk", "Radiologists will be\ngone by now", "放射科医生到现在会消失", PINK, "✗ wrong · 说错"),
    ]
    for x, yr, en, zh, col, tag in events:
        ax.add_patch(Circle((x, 44), 3.2, fc=col, ec=INK, lw=2))
        ax.text(x, 52, yr, ha="center", va="center", fontsize=15, color=INK, weight="bold")
        box(ax, x - 24, 9, 48, 28, "white", col, lw=2.5)
        ax.text(x, 30, en, ha="center", va="center", fontsize=11, color=INK, linespacing=1.3)
        ax.text(x, 20.5, zh, ha="center", va="center", fontsize=10, color=MUTED, linespacing=1.3)
        ax.text(x, 12.5, tag, ha="center", va="center", fontsize=12, color=col, weight="bold")
        ax.plot([x, x], [37, 40.8], color=INK, lw=2)
    ax.text(135, 62, "said “off the cuff, half as a joke”\n随口一说，半开玩笑", ha="center", va="center",
            fontsize=10.5, color=PINK, linespacing=1.3)
    ax.text(48, 62, "Jensen Huang: “all his predictions\nhave been wrong” · “他的预测全错了”", ha="center",
            va="center", fontsize=10.5, color=INK, linespacing=1.3)
    save(fig, OUT / "02_predictions.jpg")


# 3 ─ the black box and the falling leaf
def img_leaf():
    fig, ax = canvas()
    title(ax, "Levels of understanding: the falling leaf", "理解的层次：飘落的树叶")
    # network on the left
    layers = [(10, 4), (24, 6), (38, 6), (52, 3)]
    pts = []
    for x, n in layers:
        ys = [22 + (46 - 22) * (k + 0.5) / n for k in range(n)]
        pts.append([(x, y) for y in ys])
    for a, b in zip(pts[:-1], pts[1:]):
        for p in a:
            for q in b:
                ax.plot([p[0], q[0]], [p[1], q[1]], color=BLUE, lw=0.8)
    for li, layer in enumerate(pts):
        for p in layer:
            fc = TINT_YELLOW if li in (0, 3) else INK
            ax.add_patch(Circle(p, 1.7, fc=fc, ec=INK, lw=1.4))
    ax.text(10, 15, "pixels\n像素", ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.2)
    ax.text(31, 58, "hidden layers: ~1 trillion weights\n隐藏层：约一万亿个权重", ha="center", va="center",
            fontsize=10.5, color=PINK, linespacing=1.3, weight="bold")
    ax.text(54, 15, "cat · dog\n猫 · 狗", ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.2)
    ax.text(10, 50, "✓ readable", ha="center", fontsize=10.5, color=GREEN, weight="bold")
    ax.text(54, 50, "✓ readable", ha="center", fontsize=10.5, color=GREEN, weight="bold")
    ax.text(31, 6, "Neural net · 神经网络", ha="center", fontsize=13, color=INK, weight="bold")
    ax.plot([72, 72], [6, 72], color=INK, lw=1.5, ls=(0, (3, 3)))
    # tree + leaf on the right
    ax.add_patch(Rectangle((90, 8), 5, 30, fc=BROWN, ec=INK, lw=2))
    for cx, cy, r in [(92, 50, 13), (83, 43, 9), (102, 43, 9)]:
        ax.add_patch(Circle((cx, cy), r, fc=GREEN, ec=INK, lw=2))
    t = np.linspace(0, 1, 200)
    xs = 110 + 22 * t + 4 * np.sin(t * 14)
    ys = 52 - 40 * t
    ax.plot(xs, ys, color=ORANGE, lw=2, ls=(0, (2, 2)))
    ax.add_patch(Ellipse((110, 53), 5, 2.8, angle=30, fc=ORANGE, ec=INK, lw=1.5))
    ax.add_patch(Ellipse((132, 11), 5, 2.8, angle=-20, fc=ORANGE, ec=INK, lw=1.5))
    ax.text(128, 13.5, "?", fontsize=22, color=PINK, weight="bold", ha="center")
    ax.text(122, 62, "✓ why it flutters\n能解释为何这样飘", ha="center", va="center", fontsize=11, color=GREEN,
            linespacing=1.3, weight="bold")
    ax.text(148, 30, "✗ where it\nwill land\n无法预测\n落在哪里", ha="center", va="center", fontsize=11,
            color=PINK, linespacing=1.3, weight="bold")
    ax.text(116, 3.5, "We can understand a lot, but never predict each answer\n能理解很多，但永远无法预测每个答案",
            ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    save(fig, OUT / "03_falling_leaf.jpg")


# 4 ─ pink elephants: inner theater vs counterfactual world
def img_elephants():
    fig, ax = canvas()
    title(ax, "Little pink elephants: two ways to explain them", "粉色小象：两种解释")
    # left: inner theater
    box(ax, 5, 8, 72, 62, "white", INK, lw=2.5)
    ax.text(41, 64, "✗  “An inner theater of qualia”", ha="center", va="center", fontsize=13, color=INK,
            weight="bold")
    ax.text(41, 59, "错误模型：心中有座“感受质剧场”", ha="center", va="center", fontsize=11.5, color=MUTED)
    ax.add_patch(Rectangle((16, 18), 50, 30, fc=TINT_YELLOW, ec=INK, lw=2))
    ax.add_patch(Polygon([(16, 48), (24, 48), (16, 30)], fc=PINK, ec=INK, lw=1.5))
    ax.add_patch(Polygon([(66, 48), (58, 48), (66, 30)], fc=PINK, ec=INK, lw=1.5))
    elephant(ax, 43, 30, 1.0, fc=PINK)
    ax.text(41, 51.5, "“my mind” · 我的心智", ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(41, 13, "made of “pink qualia” + “qualia glue”?\n由“粉色感受质”加“感受质胶水”组成？",
            ha="center", va="center", fontsize=10, color=INK, linespacing=1.3)
    # right: counterfactual
    box(ax, 83, 8, 72, 62, "white", BLUE, lw=2.5)
    ax.text(119, 64, "✓  A hypothetical state of the world", ha="center", va="center", fontsize=13,
            color=BLUE, weight="bold")
    ax.text(119, 59, "辛顿：世界的一种假设（反事实）状态", ha="center", va="center", fontsize=11.5, color=MUTED)
    # head
    ax.add_patch(Circle((97, 34), 7, fc=TINT_PINK, ec=INK, lw=2))
    ax.add_patch(Circle((100, 35.5), 0.9, fc=INK))
    ax.add_patch(Rectangle((94, 18), 6, 9, fc=TINT_PINK, ec=INK, lw=2))
    ax.plot([104, 116], [35, 35], color=BLUE, lw=2, ls=(0, (2, 2)))
    for k, (ex, ey) in enumerate([(132, 42), (140, 28)]):
        elephant(ax, ex, ey, 0.75, fc="white", ec=PINK)
    ax.text(97, 49, "“My perception is lying\nto me, I believe…”", ha="center", va="center", fontsize=9.5,
            color=INK, linespacing=1.2)
    ax.text(119, 13, "“…if it weren't, they'd be out there in the world.”\n如果没骗我，世界上就真有粉色小象",
            ha="center", va="center", fontsize=10, color=INK, linespacing=1.3)
    save(fig, OUT / "04_pink_elephants.jpg")


# 5 ─ the chatbot with a prism
def img_prism():
    fig, ax = canvas()
    title(ax, "A chatbot with a prism has subjective experience", "镜头前放了棱镜的聊天机器人也有主观体验")
    robot(ax, 20, 40, 1.3)
    # camera
    ax.add_patch(Rectangle((29, 39), 6, 6, fc=INK))
    # prism
    ax.add_patch(Polygon([(48, 30), (58, 30), (53, 50)], fc=TINT_YELLOW, ec=BLUE, lw=2.5))
    ax.text(53, 25, "prism · 棱镜", ha="center", va="center", fontsize=11, color=BLUE, weight="bold")
    # real object in front
    ax.add_patch(Circle((118, 42), 5, fc=GREEN, ec=INK, lw=2))
    ax.text(118, 32, "real object\n真实位置", ha="center", va="center", fontsize=10.5, color=GREEN,
            weight="bold", linespacing=1.2)
    ax.plot([35, 50], [42, 41], color=ORANGE, lw=2.2)
    ax.plot([56, 113], [41, 42], color=ORANGE, lw=2.2)
    # where it seems to be
    ax.add_patch(Circle((112, 64), 5, fc="white", ec=PINK, lw=2, ls=(0, (2, 1.5))))
    ax.text(124, 67, "where it seems\n看起来的位置", ha="left", va="center", fontsize=10.5, color=PINK,
            weight="bold", linespacing=1.2)
    ax.plot([56, 108], [44, 61], color=PINK, lw=2, ls=(0, (3, 2)))
    # arm points wrong
    ax.plot([26, 38, 46], [29, 38, 54], color=INK, lw=3)
    ax.add_patch(Circle((46, 54), 1.5, fc=INK))
    # speech bubble
    box(ax, 66, 6, 88, 18, TINT_YELLOW, INK, lw=2)
    ax.text(110, 18.5, "“The prism bent the light rays, so the object is actually there,", ha="center",
            va="center", fontsize=10, color=INK)
    ax.text(110, 14.5, "but I had the subjective experience it was there.”", ha="center", va="center",
            fontsize=10, color=INK)
    ax.text(110, 9.5, "“棱镜使光线偏折……但我的主观体验是它在那边。”", ha="center", va="center", fontsize=10,
            color=MUTED)
    ax.add_patch(Polygon([(66, 16), (60, 21), (66, 20)], fc=TINT_YELLOW, ec=INK, lw=1.5))
    save(fig, OUT / "05_prism_chatbot.jpg")


# 6 ─ smarter vs kinder: orthogonal axes
def img_kinder():
    fig, ax = canvas()
    title(ax, "Smarter and kinder are different directions", "更聪明与更善良是两个不同的方向")
    ox, oy = 22, 12
    arrow(ax, (ox, oy), (ox + 80, oy), BLUE, lw=3)
    arrow(ax, (ox, oy), (ox, oy + 58), PINK, lw=3)
    ax.text(ox + 80, oy - 5, "smarter · 更聪明", ha="right", va="center", fontsize=13, color=BLUE, weight="bold")
    ax.text(ox - 3, oy + 60, "kinder · 更善良", ha="left", va="bottom", fontsize=13, color=PINK, weight="bold")
    # today's race
    arrow(ax, (ox + 4, oy + 6), (ox + 74, oy + 10), ORANGE, lw=3)
    ax.text(ox + 40, oy + 13, "today: racing to be smarter\n如今：争相让 AI 更聪明", ha="center", va="bottom",
            fontsize=10.5, color=ORANGE, weight="bold", linespacing=1.2)
    # goal
    arrow(ax, (ox + 4, oy + 6), (ox + 60, oy + 50), GREEN, lw=3)
    ax.text(ox + 28, oy + 50, "equal effort on\nkindness\n同样努力让它更善良", ha="center", va="center",
            fontsize=10.5, color=GREEN, weight="bold", linespacing=1.2)
    # right panel: one rule
    box(ax, 112, 44, 44, 26, TINT_YELLOW, INK, lw=2.5)
    ax.text(134, 63.5, "One rule for a superintelligence", ha="center", va="center", fontsize=9.5, color=INK)
    ax.text(134, 59.5, "给超级智能的一条规则", ha="center", va="center", fontsize=9.5, color=MUTED)
    ax.text(134, 52.5, "“Be nice to people.”", ha="center", va="center", fontsize=13.5, color=INK, weight="bold")
    ax.text(134, 47.5, "“善待人类。”", ha="center", va="center", fontsize=12, color=PINK, weight="bold")
    box(ax, 112, 8, 44, 30, "white", BLUE, lw=2.5)
    ax.text(124, 28, "China", ha="center", va="center", fontsize=12, color=PINK, weight="bold")
    ax.text(144, 28, "US", ha="center", va="center", fontsize=12, color=BLUE, weight="bold")
    ax.text(134, 28, "+", ha="center", va="center", fontsize=14, color=INK, weight="bold")
    ax.text(134, 19.5, "can share how to make it kinder\nwithout revealing how to make it smarter",
            ha="center", va="center", fontsize=8.8, color=INK, linespacing=1.3)
    ax.text(134, 12, "中美可合作研究“更善良”\n而不透露“更聪明”的方法", ha="center", va="center", fontsize=8.8,
            color=MUTED, linespacing=1.3)
    save(fig, OUT / "06_smarter_kinder.jpg")


# 7 ─ three decenterings of humanity
def img_decentering():
    fig, ax = canvas()
    title(ax, "The decentering of humanity", "人类一次次失去中心地位")
    # 1 Copernicus
    x = 28
    ax.add_patch(Circle((x, 44), 7, fc=YELLOW, ec=INK, lw=2))
    for r in (13, 19):
        ax.add_patch(Circle((x, 44), r, fc="none", ec=INK, lw=1, ls=(0, (2, 2))))
    ax.add_patch(Circle((x + 19, 44), 3, fc=BLUE, ec=INK, lw=1.5))
    t2(ax, x, 18, "Copernicus", "哥白尼", 13, bold=True)
    ax.text(x, 9, "Earth isn't the centre\n地球不是宇宙中心", ha="center", va="center", fontsize=10, color=INK,
            linespacing=1.2)
    # 2 Darwin
    x = 80
    for k, (h, col) in enumerate([(10, BROWN), (14, BROWN), (19, ORANGE)]):
        bx = x - 14 + k * 11
        ax.add_patch(Circle((bx, 30 + h + 3), 3, fc=TINT_ORANGE, ec=INK, lw=1.5))
        ax.add_patch(Rectangle((bx - 2.2, 30), 4.4, h, fc=col, ec=INK, lw=1.5))
    ax.plot([60, 100], [30, 30], color=INK, lw=2)
    t2(ax, x, 18, "Darwin", "达尔文", 13, bold=True)
    ax.text(x, 9, "we are animals\n我们是动物", ha="center", va="center", fontsize=10, color=INK, linespacing=1.2)
    # 3 AI
    x = 132
    ax.add_patch(Circle((x - 8, 43), 5, fc=TINT_PINK, ec=INK, lw=1.8))
    ax.add_patch(Rectangle((x - 11, 28), 6, 10, fc=TINT_PINK, ec=INK, lw=1.8))
    robot(ax, x + 8, 47, 0.9)
    ax.text(x + 8, 60, "smarter\n更聪明", ha="center", va="center", fontsize=10, color=BLUE, weight="bold",
            linespacing=1.1)
    t2(ax, x, 18, "AI", "人工智能", 13, bold=True)
    ax.text(x, 9, "not the smartest beings\n不再是最聪明的存在", ha="center", va="center", fontsize=10,
            color=INK, linespacing=1.2)
    for a in (52, 106):
        arrow(ax, (a, 44), (a + 6, 44), INK)
    ax.text(80, 66, "Make it the kind of being we'd like to share the planet with · 造出愿与之共享地球的存在",
            ha="center", va="center", fontsize=10.5, color=PINK, weight="bold")
    save(fig, OUT / "07_decentering.jpg")


# 8 ─ battery hens: reward the individual vs the group
def img_hens():
    fig, ax = canvas()
    title(ax, "Lesson from battery hens: reward the group", "养鸡的启示：奖励整个群体")
    panels = [
        (5, PINK, "✗ Breed the hen that lays most", "选产蛋最多的那只母鸡", True,
         "she pecks the others · 啄伤同伴", "= AI agents with individual goals\n= 只追求个体目标的 AI 智能体"),
        (83, GREEN, "✓ Breed from the cage that lays most", "选产蛋最多的那一笼", False,
         "friendly, shared food · 和睦分食", "= reward the community of agents\n= 奖励整个智能体群体"),
    ]
    for x0, col, en, zh, angry, mid, bottom in panels:
        box(ax, x0, 6, 72, 64, "white", col, lw=3)
        ax.text(x0 + 36, 64, en, ha="center", va="center", fontsize=12.5, color=col, weight="bold")
        ax.text(x0 + 36, 59, zh, ha="center", va="center", fontsize=11, color=INK)
        # cage
        ax.add_patch(Rectangle((x0 + 8, 26), 56, 26, fc=TINT_YELLOW, ec=INK, lw=2))
        for k in range(1, 7):
            ax.plot([x0 + 8 + k * 8, x0 + 8 + k * 8], [26, 52], color=INK, lw=0.8)
        if angry:
            hen(ax, x0 + 20, 36, 1.4, fc="white", angry=True)
            for k, hx in enumerate([x0 + 38, x0 + 48, x0 + 57]):
                hen(ax, hx, 33, 0.85, fc=TINT_ORANGE)
            for e in range(5):
                egg(ax, x0 + 12 + e * 3, 28.5)
            ax.text(x0 + 33, 44, "peck!", fontsize=11, color=PINK, weight="bold")
        else:
            for k, hx in enumerate([x0 + 17, x0 + 31, x0 + 45, x0 + 57]):
                hen(ax, hx, 36, 0.95, fc="white")
                egg(ax, hx - 2, 28.5)
                egg(ax, hx + 1.5, 28.5)
        ax.text(x0 + 36, 21, mid, ha="center", va="center", fontsize=10.5, color=col, weight="bold")
        ax.text(x0 + 36, 12.5, bottom, ha="center", va="center", fontsize=10, color=INK, linespacing=1.3)
    save(fig, OUT / "08_battery_hens.jpg")


if __name__ == "__main__":
    for f in (img_risks, img_predictions, img_leaf, img_elephants, img_prism, img_kinder, img_decentering,
              img_hens):
        f()
