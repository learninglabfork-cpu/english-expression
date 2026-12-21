"""Illustrations for 'What we can learn from parents with disabilities' (Marjorie Aunos).

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)
SKIN = TINT_PINK
SKIN2 = TINT_ORANGE


def person(ax, x, y, s=1.0, color=BLUE, skin=SKIN):
    """Standing figure; (x, y) = feet."""
    ax.add_patch(Rectangle((x - 2.2 * s, y), 1.6 * s, 7 * s, fc=INK))
    ax.add_patch(Rectangle((x + 0.6 * s, y), 1.6 * s, 7 * s, fc=INK))
    box(ax, x - 3.5 * s, y + 7 * s, 7 * s, 9 * s, color, INK, r=1.5 * s)
    ax.add_patch(Circle((x, y + 19.5 * s), 3.3 * s, fc=skin, ec=INK, lw=2))


def wheelchair_user(ax, x, y, s=1.0, shirt=PINK, skin=SKIN):
    """Seated figure in a wheelchair facing right; (x, y) = ground under big wheel."""
    ax.add_patch(Circle((x, y + 6 * s), 6 * s, fc="white", ec=INK, lw=2.5))
    ax.add_patch(Circle((x, y + 6 * s), 1 * s, fc=INK))
    ax.add_patch(Circle((x + 8 * s, y + 1.5 * s), 1.5 * s, fc="white", ec=INK, lw=2))
    ax.plot([x - 3 * s, x + 7 * s], [y + 9 * s, y + 9 * s], color=INK, lw=3)        # seat
    ax.plot([x - 3 * s, x - 3 * s], [y + 9 * s, y + 19 * s], color=INK, lw=3)       # back
    ax.plot([x + 7 * s, x + 8 * s], [y + 9 * s, y + 3 * s], color=INK, lw=3)        # front
    box(ax, x - 2.5 * s, y + 10 * s, 6 * s, 9 * s, shirt, INK, r=1.5 * s)           # torso
    ax.add_patch(Rectangle((x + 1 * s, y + 9.2 * s), 6.5 * s, 2 * s, fc=INK))       # thighs
    ax.add_patch(Rectangle((x + 6 * s, y + 3.5 * s), 1.8 * s, 6 * s, fc=INK))       # shins
    ax.add_patch(Circle((x + 0.5 * s, y + 22.5 * s), 3.3 * s, fc=skin, ec=INK, lw=2))
    ax.add_patch(Wedge((x + 0.5 * s, y + 22.8 * s), 3.6 * s, 60, 200, fc=BROWN))    # hair


def child(ax, x, y, s=1.0, color=GREEN):
    person(ax, x, y, s * 0.6, color, SKIN2)


def bulb(ax, cx, cy, s=1.0):
    ax.add_patch(Circle((cx, cy), 4 * s, fc=YELLOW, ec=INK, lw=2))
    ax.add_patch(Rectangle((cx - 1.8 * s, cy - 6.5 * s), 3.6 * s, 3 * s, fc="white", ec=INK, lw=2))
    for dx, dy in [(-7, 0), (7, 0), (0, 7), (-5, 5), (5, 5)]:
        ax.plot([cx + dx * 0.75 * s, cx + dx * s], [cy + dy * 0.75 * s, cy + dy * s], color=ORANGE, lw=2.5)


# 1 ─ cover: less time on problems, more on solutions
def img_cover():
    fig, ax = canvas()
    title(ax, "Learn from parents with disabilities", "向残障父母学习")
    # left: problem — tangled scribble with question marks
    box(ax, 6, 10, 50, 56, "white", INK)
    ax.text(31, 60, "Focus on problems\n盯着问题", ha="center", va="top", fontsize=14, color=INK)
    import numpy as np
    t = np.linspace(0, 6 * np.pi, 400)
    ax.plot(31 + 13 * np.sin(1.7 * t) * np.cos(t / 3), 32 + 9 * np.sin(2.3 * t), color=BLUE, lw=2.5)
    for qx, qy in [(17, 44), (44, 45), (20, 20), (43, 21)]:
        ax.text(qx, qy, "?", fontsize=20, color=PINK, ha="center", va="center", weight="bold")
    ax.text(31, 13, "Why? 为什么？", ha="center", fontsize=12, color=MUTED)
    # right: solution — parent in wheelchair + child holding scarf, bulb
    box(ax, 66, 10, 88, 56, TINT_YELLOW, INK)
    ax.text(110, 60, "Find solutions\n寻找解决办法", ha="center", va="top", fontsize=14, color=INK)
    wheelchair_user(ax, 92, 14, 1.1)
    child(ax, 115, 14, 1.2)
    ax.plot([94, 106, 112], [34, 30, 27], color=ORANGE, lw=4)   # scarf to child's hand
    bulb(ax, 138, 38, 1.4)
    ax.text(138, 18, "What works?\n什么办法可行？", ha="center", fontsize=12, color=INK)
    arrow(ax, (57, 38), (65, 38), INK)
    save(fig, OUT / "01_solutions_not_problems.jpg")


# 2 ─ the thrown block
def img_new_rules():
    fig, ax = canvas()
    title(ax, "New rules to this game", "这个游戏有了新规则")
    # hospital bed
    box(ax, 8, 24, 62, 10, "white", INK, r=1.5)
    ax.plot([10, 10], [8, 24], color=INK, lw=3); ax.plot([68, 68], [8, 24], color=INK, lw=3)
    box(ax, 10, 34, 14, 6, "white", INK, r=2)  # pillow
    ax.add_patch(Circle((22, 42), 4.5, fc=SKIN, ec=INK, lw=2))
    ax.add_patch(Wedge((22, 42.3), 4.9, 60, 200, fc=BROWN))
    box(ax, 26, 34, 40, 6, BLUE, INK, r=2)    # blanket
    # shrug marks
    ax.plot([15, 13], [48, 51], color=PINK, lw=3); ax.plot([29, 31], [48, 51], color=PINK, lw=3)
    ax.text(22, 54, "shrug 耸肩", ha="center", fontsize=12, color=INK)
    # high chair
    ax.plot([96, 92], [8, 30], color=INK, lw=3); ax.plot([112, 116], [8, 30], color=INK, lw=3)
    box(ax, 88, 30, 32, 3, BROWN, INK, r=0.5)   # tray
    for i, c in enumerate([YELLOW, PINK, GREEN]):
        box(ax, 92 + i * 5, 33, 4, 4, c, INK, r=0.3)
    person(ax, 106, 26, 0.7, GREEN, SKIN2)
    # thrown block with dashed path
    ax.plot([118, 124, 128], [40, 38, 12], color=INK, lw=2, ls=(0, (2, 2)))
    box(ax, 126, 7, 5, 5, ORANGE, INK, r=0.3)
    ax.text(134, 18, "block on the floor\n积木掉在地上", ha="left", fontsize=12, color=INK)
    ax.text(106, 52, "He waits to see\nhow I respond\n他等着看我如何回应", ha="center", fontsize=12, color=MUTED)
    ax.text(80, 4, "Rules we reinvent on our own  ·  需要我们自己重新发明的规则", ha="center", fontsize=12, color=INK)
    save(fig, OUT / "02_new_rules.jpg")


# 3 ─ stroller timeline
def img_stroller():
    fig, ax = canvas()
    title(ax, "Solving the problem took too long", "解决问题花的时间太久")
    ax.plot([12, 148], [40, 40], color=INK, lw=3)
    arrow(ax, (140, 40), (150, 40))
    for x, lab in [(20, "Rehab: \"I want to push\nmy baby in a stroller\"\n康复期：想推婴儿车"),
                   (80, "Months of attaching the\nstroller to the wheelchair\n几个月研究如何固定"),
                   (135, "Problem solved…\nbut baby is now a toddler\n问题解决了……孩子却长大了")]:
        ax.add_patch(Circle((x, 40), 2, fc=PINK, ec=INK, lw=2))
        ax.text(x, 34, lab, ha="center", va="top", fontsize=11, color=INK)
    # small baby in stroller on left
    box(ax, 14, 50, 12, 7, BLUE, INK, r=3)
    ax.add_patch(Circle((17, 48), 1.8, fc="white", ec=INK, lw=2)); ax.add_patch(Circle((24, 48), 1.8, fc="white", ec=INK, lw=2))
    ax.add_patch(Circle((20, 60), 2.5, fc=SKIN2, ec=INK, lw=2))
    # wrenches/gears in the middle
    for gx in (72, 82, 92):
        ax.add_patch(Circle((gx, 54), 4, fc=TINT_YELLOW, ec=INK, lw=2))
        ax.add_patch(Circle((gx, 54), 1.2, fc=INK))
    # big toddler on right
    person(ax, 135, 44, 0.95, GREEN, SKIN2)
    ax.text(80, 8, "Focused on the problem, not the outcome  ·  关注了问题，而不是结果", ha="center", fontsize=13, color=MUTED)
    save(fig, OUT / "03_stroller_timeline.jpg")


# 4 ─ problem-focused vs solution-focused
def img_two():
    fig, ax = canvas()
    title(ax, "Two ways to ask the question", "提问的两种方式")
    for x0, fc, h_en, h_zh, q, a in [
        (6, "white", "Problem-focused", "以问题为中心",
         "\"How do I attach a stroller\nto my wheelchair?\"\n“怎样把婴儿车装到轮椅上？”",
         "months · needs both arms\n几个月 · 需要腾出双手"),
        (84, TINT_YELLOW, "Solution-focused", "以解决为中心",
         "\"How can my son and I go out\nin our community on our own?\"\n“我和儿子怎样自己出门走走？”",
         "walk beside, hold my scarf\n走在旁边，拉着围巾")]:
        box(ax, x0, 6, 70, 64, fc, INK)
        ax.text(x0 + 35, 64, h_en, ha="center", va="center", fontsize=16, color=INK, weight="bold")
        ax.text(x0 + 35, 58.5, h_zh, ha="center", va="center", fontsize=13, color=MUTED)
        ax.text(x0 + 35, 51, q, ha="center", va="top", fontsize=11, color=INK)
        ax.text(x0 + 35, 9, a, ha="center", va="bottom", fontsize=11, color=INK)
    # left drawing: chair + stroller chained, cross
    wheelchair_user(ax, 26, 18, 0.7)
    box(ax, 40, 22, 10, 6, BLUE, INK, r=2.5)
    ax.add_patch(Circle((42, 20), 1.5, fc="white", ec=INK, lw=2)); ax.add_patch(Circle((48, 20), 1.5, fc="white", ec=INK, lw=2))
    ax.plot([33, 40], [25, 25], color=INK, lw=3)
    ax.text(58, 28, "✗", fontsize=26, color=PINK, ha="center", va="center")
    # right drawing: chair + walking child
    wheelchair_user(ax, 108, 18, 0.7)
    child(ax, 126, 18, 0.9)
    ax.plot([109, 118, 124], [32, 29, 27], color=ORANGE, lw=3.5)
    ax.text(140, 28, "✓", fontsize=26, color=GREEN, ha="center", va="center")
    save(fig, OUT / "04_two_approaches.jpg")


# 5 ─ steps of a solution-focused approach
def img_steps():
    fig, ax = canvas()
    title(ax, "A solution-focused approach", "以解决为中心的方法")
    steps = [("1", "Name the goal", "确定目标", YELLOW),
             ("2", "Look at strengths\n& resources", "看到长处与资源", ORANGE),
             ("3", "Tailor it to your\nvalues & lifestyle", "贴合价值观与生活方式", GREEN)]
    for i, (n, en, zh, c) in enumerate(steps):
        x = 6 + i * 52
        box(ax, x, 36, 44, 30, "white", c, lw=4)
        ax.add_patch(Circle((x + 7, 59), 4.5, fc=c, ec=INK, lw=2))
        ax.text(x + 7, 59, n, fontsize=18, color=INK, weight="bold", ha="center", va="center")
        ax.text(x + 22, 52, en, ha="center", va="center", fontsize=13, color=INK)
        ax.text(x + 22, 40, zh, ha="center", va="center", fontsize=12, color=INK)
        if i < 2:
            arrow(ax, (x + 45, 51), (x + 51, 51))
    ax.text(80, 29, "Studies in psychotherapy show it brings  ·  心理治疗研究表明它带来：",
            ha="center", fontsize=12, color=MUTED)
    for i, (en, zh) in enumerate([("more positive emotions", "更多积极情绪"),
                                  ("more self-efficacy", "更强的自我效能感"),
                                  ("less frustration, more control", "更少挫败，更多掌控")]):
        x = 6 + i * 52
        box(ax, x, 6, 44, 17, "white", BLUE)
        ax.text(x + 22, 17, en, ha="center", va="center", fontsize=11.5, color=INK)
        ax.text(x + 22, 10.5, zh, ha="center", va="center", fontsize=11.5, color=MUTED)
    save(fig, OUT / "05_solution_steps.jpg")


# 6 ─ hockey rink, carried like Cleopatra
def img_hockey():
    fig, ax = canvas()
    title(ax, "I need a solution now", "我现在就需要一个办法")
    # rink entrance with stairs and icy ramp
    box(ax, 104, 8, 50, 58, "white", INK, r=1)
    ax.text(129, 60, "ARENA  冰球场", ha="center", va="center", fontsize=14, color=INK, weight="bold")
    box(ax, 112, 30, 34, 22, BLUE, INK, r=1)
    ax.plot([116, 142], [41, 41], color="white", lw=2)
    ax.add_patch(Circle((129, 41), 4, fc=BLUE, ec="white", lw=2))
    ax.text(129, 24, "son's game\n儿子的比赛", ha="center", va="top", fontsize=11, color=INK)
    for k in range(4):  # stairs
        ax.add_patch(Rectangle((88 + k * 4, 8), 4, 3 + k * 3, fc=TINT_YELLOW, ec=INK, lw=1.5))
    ax.text(94, 26, "stairs\n楼梯", ha="center", fontsize=11, color=INK)
    ax.add_patch(Polygon([(62, 8), (88, 8), (88, 12)], fc=TINT_GREEN, ec=INK, lw=1.5))
    ax.text(76, 16, "icy ramp ❄ 结冰坡道", ha="center", fontsize=11, color=INK)
    # dads carrying the chair
    for dx in (12, 40):
        person(ax, dx, 8, 1.0, BROWN if dx == 12 else GREEN)
    box(ax, 10, 33, 34, 3, ORANGE, INK, r=0.5)  # carrying litter
    ax.add_patch(Circle((27, 42), 3, fc=SKIN, ec=INK, lw=2))
    ax.add_patch(Wedge((27, 42.3), 3.3, 60, 200, fc=BROWN))
    box(ax, 23, 36, 8, 3, PINK, INK, r=0.5)
    ax.add_patch(Polygon([(23, 45), (25, 49), (27, 46), (29, 49), (31, 45)], fc=YELLOW, ec=INK, lw=1.5))  # crown
    ax.text(27, 54, "carried in \"like Cleopatra\"\n像埃及艳后一样被抬进去", ha="center", fontsize=11, color=MUTED)
    arrow(ax, (48, 24), (84, 24), PINK)
    ax.text(66, 30, "Why is the ramp icy?\nDoesn't matter now.\n坡道为何结冰？现在不重要", ha="center", fontsize=10, color=INK)
    save(fig, OUT / "06_hockey_cleopatra.jpg")


# 7 ─ three creative solutions
def img_creative():
    fig, ax = canvas()
    title(ax, "Creative solutions from disabled parents", "残障父母的创意解决办法")
    cards = [("Bells on sneakers", "运动鞋上系铃铛", "mom with a vision impairment\n视力障碍的妈妈"),
             ("A tutor from church", "教会里找家教", "mom with an intellectual disability\n智力障碍的妈妈"),
             ("Bubbles at bath time", "用泡泡引去洗澡", "Marjorie and Thomas\n玛乔丽与托马斯")]
    for i, (en, zh, who) in enumerate(cards):
        x = 6 + i * 51
        box(ax, x, 6, 46, 64, TINT_YELLOW if i != 1 else "white", INK)
        ax.text(x + 23, 64, en, ha="center", va="center", fontsize=13, color=INK, weight="bold")
        ax.text(x + 23, 58.5, zh, ha="center", va="center", fontsize=12, color=MUTED)
        ax.text(x + 23, 9, who, ha="center", va="bottom", fontsize=10, color=INK)
    # card 1: sneaker + bells + sound arcs
    ax.add_patch(Polygon([(12, 26), (12, 36), (22, 36), (34, 30), (42, 28), (42, 26)], fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Rectangle((12, 23), 30, 3, fc="white", ec=INK, lw=2))
    for bx in (22, 28):
        ax.add_patch(Wedge((bx, 38), 3, 0, 180, fc=YELLOW, ec=INK, lw=2))
        ax.add_patch(Circle((bx, 37.6), 0.8, fc=INK))
    for r in (6, 9):
        ax.add_patch(Wedge((25, 40), r, 40, 140, width=0.7, fc=ORANGE))
    # card 2: math book + two people
    box(ax, 64, 36, 20, 14, "white", INK, r=0.5)
    ax.text(74, 43, "2+3=?\n7×4=?", ha="center", va="center", fontsize=10, color=INK)
    person(ax, 92, 20, 0.7, GREEN, SKIN2)
    person(ax, 76, 18, 0.55, PINK, SKIN)
    # card 3: table, child under it, bubbles
    box(ax, 112, 34, 30, 3, BROWN, INK, r=0.3)
    ax.plot([114, 114], [20, 34], color=INK, lw=3); ax.plot([140, 140], [20, 34], color=INK, lw=3)
    ax.add_patch(Circle((135, 25), 3, fc=SKIN2, ec=INK, lw=2))
    for bx, by, r in [(122, 44, 3), (130, 48, 2), (117, 50, 2.3), (126, 41, 1.6), (136, 44, 1.8)]:
        ax.add_patch(Circle((bx, by), r, fc="white", ec=BLUE, lw=2))
    save(fig, OUT / "07_creative_solutions.jpg")


# 8 ─ one problem, many family solutions
def img_sleep():
    fig, ax = canvas()
    title(ax, "Not sleeping through the night?", "孩子夜里睡不好？")
    # moon + child center
    ax.add_patch(Circle((80, 48), 11, fc=TINT_YELLOW, ec=INK, lw=2))
    ax.add_patch(Circle((85, 52), 9, fc=BG))
    ax.text(80, 30, "Your family needs rest\n你的家人需要休息", ha="center", va="center", fontsize=13, color=INK, weight="bold")
    opts = [((8, 52), "Co-sleeping", "和孩子同睡"),
            ((8, 18), "Sleep training", "睡眠训练"),
            ((112, 52), "Hire a sleep nanny", "请睡眠保姆"),
            ((112, 18), "Your own solution", "你自己的办法")]
    cols = [ORANGE, GREEN, PINK, BLUE]
    for ((x, y), en, zh), c in zip(opts, cols):
        box(ax, x, y, 40, 16, "white", c, lw=4)
        ax.text(x + 20, y + 10.5, en, ha="center", va="center", fontsize=12, color=INK)
        ax.text(x + 20, y + 4.5, zh, ha="center", va="center", fontsize=11.5, color=INK)
    for p, q in [((66, 48), (49, 58)), ((66, 34), (49, 27)), ((94, 48), (111, 58)), ((94, 34), (111, 27))]:
        arrow(ax, p, q, BLUE, lw=2)
    ax.text(80, 8, "Ask: which creative solutions are they using right now?\n问一问：他们此刻在用哪些有创意的办法？",
            ha="center", va="center", fontsize=12, color=MUTED)
    save(fig, OUT / "08_sleep_solutions.jpg")


for f in (img_cover, img_new_rules, img_stroller, img_two, img_steps, img_hockey, img_creative, img_sleep):
    f()
