import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Illustrations for Scott Reich, 'Could this ancient Greek idea make us better citizens?'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)


def person(ax, cx, cy, s=1.0, color=TINT_PINK, ec=INK):
    """Simple standing figure: head + rounded body. (cx, cy) = feet centre."""
    box(ax, cx - 4 * s, cy, 8 * s, 11 * s, color, ec, r=3 * s, lw=2)
    ax.add_patch(Circle((cx, cy + 14.5 * s), 3.4 * s, fc=color, ec=ec, lw=2))


def column(ax, x, y, w, h, fc="white", ec=INK):
    """Greek column: capital, fluted shaft, base."""
    ax.add_patch(Rectangle((x - 1, y + h - 2), w + 2, 2, fc=fc, ec=ec, lw=2))
    ax.add_patch(Rectangle((x, y + 2), w, h - 4, fc=fc, ec=ec, lw=2))
    for i in range(1, 3):
        xx = x + w * i / 3
        ax.plot([xx, xx], [y + 3, y + h - 3], color=ec, lw=1.5)
    ax.add_patch(Rectangle((x - 1, y), w + 2, 2, fc=fc, ec=ec, lw=2))


def temple(ax, x, y, w, h, fc="white", roof=ORANGE):
    """A small Greek temple (pediment, columns, steps)."""
    n = 4
    cw = w / (2 * n - 1)
    for i in range(n):
        column(ax, x + i * 2 * cw, y + 2, cw, h - 2, fc)
    ax.add_patch(Rectangle((x - 2, y), w + 4, 2, fc=fc, ec=INK, lw=2))
    ax.add_patch(Polygon([(x - 2, y + h), (x + w + 2, y + h), (x + w / 2, y + h + h * 0.35)],
                         fc=roof, ec=INK, lw=2))


def house(ax, x, y, s=1.0, fc=TINT_YELLOW, roof=PINK):
    ax.add_patch(Rectangle((x, y), 10 * s, 8 * s, fc=fc, ec=INK, lw=2))
    ax.add_patch(Polygon([(x - 1.5 * s, y + 8 * s), (x + 11.5 * s, y + 8 * s), (x + 5 * s, y + 13 * s)],
                         fc=roof, ec=INK, lw=2))
    ax.add_patch(Rectangle((x + 4 * s, y), 2.5 * s, 4.5 * s, fc=BLUE, ec=INK, lw=1.5))


# 1 ─ Cover: three foundings + the missing fourth
def img_fourth_founding():
    fig, ax = canvas()
    title(ax, "America's missing fourth founding", "美国缺失的第四次建国")
    ax.plot([8, 152], [40, 40], color=INK, lw=3)
    items = [
        (24, "1776", "Declaration\n《独立宣言》", "equality\n平等的信条", BLUE),
        (60, "1787", "Constitution\n《宪法》", "framework\n共和国的框架", GREEN),
        (96, "1865", "Civil War\n南北战争", "expand freedom\n扩展自由", BROWN),
    ]
    for x, yr, name, what, c in items:
        ax.add_patch(Circle((x, 40), 3.2, fc=c, ec=INK, lw=2))
        ax.text(x, 50, yr, ha="center", va="center", fontsize=20, color=c, weight="bold")
        ax.text(x, 61, name, ha="center", va="center", fontsize=12, color=INK)
        ax.text(x, 27, what, ha="center", va="center", fontsize=12, color=INK)
    # the fourth: dashed slot with citizens
    box(ax, 116, 12, 38, 56, TINT_YELLOW, PINK, lw=3)
    ax.add_patch(Circle((135, 40), 3.6, fc=PINK, ec=INK, lw=2))
    ax.text(135, 62, "4th founding?", ha="center", va="center", fontsize=15, color=PINK, weight="bold")
    ax.text(135, 56.5, "第四次建国？", ha="center", va="center", fontsize=13, color=INK)
    for dx, c in [(-10, TINT_PINK), (0, TINT_ORANGE), (10, TINT_GREEN)]:
        person(ax, 135 + dx, 44.5, 0.55, c)
    ax.text(135, 26, "shapes citizens\nthemselves", ha="center", va="center", fontsize=12, color=INK)
    ax.text(135, 17, "重塑公民本身", ha="center", va="center", fontsize=12, color=BLUE)
    # Athens source
    temple(ax, 6, 4, 14, 10, roof=ORANGE)
    ax.text(25, 9, "idea from Athens, 2,500 years ago  ·  源自 2500 年前的雅典", ha="left", va="center",
            fontsize=11.5, color=INK)
    arrow(ax, (95, 9), (114, 16), color=PINK, rad=0.2)
    save(fig, OUT / "01_fourth_founding.jpg")


# 2 ─ The Ephebeia pipeline
def img_ephebeia():
    fig, ax = canvas()
    title(ax, "Athens: citizens are made, not born", "雅典：公民是培养出来的，不是生出来的")
    steps = [
        (4, "Age 18", "18 岁入营", PINK),
        (43, "2 years of training", "两年训练", GREEN),
        (82, "The oath", "宣誓", ORANGE),
        (121, "Full civic rights", "完整公民权", BLUE),
    ]
    for x, en, zh, c in steps:
        box(ax, x, 22, 35, 46, "white", c, lw=4)
        ax.text(x + 17.5, 63, en, ha="center", va="center", fontsize=13, color=INK, weight="bold")
        ax.text(x + 17.5, 58, zh, ha="center", va="center", fontsize=12, color=INK)
    for x in (39.5, 78.5, 117.5):
        arrow(ax, (x, 45), (x + 3.5, 45), lw=3)
    # step 1: young people
    for dx in (-8, 0, 8):
        person(ax, 21.5 + dx, 30, 0.75, TINT_PINK)
    # step 2: law scroll + shield
    ax.add_patch(Rectangle((49, 34), 11, 15, fc="white", ec=INK, lw=2))
    for yy in (45, 42, 39, 36.5):
        ax.plot([51, 58], [yy, yy], color=INK, lw=1.5)
    ax.add_patch(Polygon([(64, 49), (73, 49), (73, 41), (68.5, 34), (64, 41)], fc=BLUE, ec=INK, lw=2))
    ax.text(60.5, 27, "laws + judgment\n法律与判断力", ha="center", va="center", fontsize=10.5, color=INK)
    # step 3: oath speech bubble
    box(ax, 85, 33, 29, 19, TINT_YELLOW, INK)
    ax.text(99.5, 45.5, "“not less,\nbut greater”", ha="center", va="center", fontsize=11, color=INK)
    ax.text(99.5, 36.5, "不是更弱，而是更伟大", ha="center", va="center", fontsize=9.5, color=BLUE)
    ax.text(99.5, 27, "leave the city greater\n让城邦更伟大", ha="center", va="center", fontsize=10.5, color=INK)
    # step 4: temple
    temple(ax, 130, 30, 17, 13, roof=PINK)
    ax.text(138.5, 25.5, "citizen\n公民", ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(80, 12, "“Democracy is not self-executing.”", ha="center", va="center", fontsize=15, color=INK)
    ax.text(80, 5.5, "民主不会自动运转。 —— 公元前四世纪起的“青年训练团”（Ephebeia）", ha="center",
            va="center", fontsize=12, color=BLUE)
    save(fig, OUT / "02_ephebeia.jpg")


# 3 ─ The circle of care around Eli
def img_circle_of_care():
    fig, ax = canvas()
    title(ax, "A society works when we feel responsible for one another",
          "当人们彼此负责，社会才能运转", y=84)
    cx, cy = 80, 37
    ax.add_patch(Circle((cx, cy), 27, fc="white", ec=PINK, lw=3, ls="--"))
    ax.add_patch(Circle((cx, cy), 10, fc=TINT_YELLOW, ec=INK, lw=2))
    ax.add_patch(Circle((cx, cy + 2.5), 3, fc=TINT_PINK, ec=INK, lw=2))
    ax.text(cx, cy - 4.5, "Eli 伊莱", ha="center", va="center", fontsize=11, color=INK)
    ring = [
        (cx - 50, cy + 18, "Therapists", "治疗师", "week after week\n一周又一周", TINT_GREEN),
        (cx + 50, cy + 18, "Teachers", "老师", "progress in inches\n进步以“寸”计", TINT_ORANGE),
        (cx - 50, cy - 20, "Neighbors", "邻居", "cookies on the doorstep\n门口的饼干", TINT_PINK),
        (cx + 50, cy - 20, "Families", "家庭", "networks of support\n互助网络", TINT_GREEN),
    ]
    for x, y, en, zh, note, c in ring:
        person(ax, x - 13, y - 7, 0.7, c)
        ax.text(x - 4, y + 3, en, ha="left", va="center", fontsize=13, color=INK, weight="bold")
        ax.text(x - 4, y - 2, zh, ha="left", va="center", fontsize=12, color=BLUE)
        ax.text(x - 4, y - 9, note, ha="left", va="center", fontsize=10, color=INK)
    for x, y in [(cx - 25, cy + 13), (cx + 25, cy + 13), (cx - 25, cy - 13), (cx + 25, cy - 13)]:
        arrow(ax, (x, y), (cx + (x - cx) * 0.48, cy + (y - cy) * 0.48), color=PINK, lw=2.5)
    ax.text(cx, cy + 19, "community\n社区", ha="center", va="center", fontsize=10.5, color=PINK)
    save(fig, OUT / "03_circle_of_care.jpg")


# 4 ─ The GI Bill: a two-way promise
def img_gi_bill():
    fig, ax = canvas()
    title(ax, "The GI Bill: a two-way promise", "《退伍军人权利法案》：双向的承诺")
    # citizens
    for dx in (-7, 0, 7):
        person(ax, 22 + dx, 40, 0.8, TINT_PINK)
    ax.text(22, 34, "Citizens\n公民", ha="center", va="top", fontsize=13, color=INK)
    # nation (capitol-like temple)
    temple(ax, 124, 40, 22, 15, roof=BLUE)
    ax.text(135, 34, "Nation\n国家", ha="center", va="top", fontsize=13, color=INK)
    arrow(ax, (38, 60), (120, 60), color=GREEN, lw=4, rad=-0.15)
    ax.text(80, 69, "citizens serve the nation  ·  公民为国家服务", ha="center", va="center",
            fontsize=12.5, color=INK)
    arrow(ax, (120, 44), (38, 44), color=ORANGE, lw=4, rad=-0.15)
    ax.text(80, 43, "the nation serves citizens in return\n国家反过来为公民服务", ha="center",
            va="center", fontsize=12.5, color=INK)
    # results
    box(ax, 12, 4, 136, 18, TINT_YELLOW, INK)
    ax.text(20, 13, "Results\n成果", ha="left", va="center", fontsize=12, color=INK, weight="bold")
    house(ax, 40, 8, 0.8)
    ax.text(51, 13, "home ownership\n拥有住房", ha="left", va="center", fontsize=11, color=INK)
    # graduation cap
    ax.add_patch(Polygon([(80, 15), (87, 18), (94, 15), (87, 12)], fc=INK, ec=INK))
    ax.add_patch(Rectangle((83.5, 9), 7, 4.5, fc=INK))
    ax.text(97, 13, "education\n教育机会", ha="left", va="center", fontsize=11, color=INK)
    for i, h in enumerate((5, 8, 11)):
        ax.add_patch(Rectangle((116 + i * 3.2, 7), 2.6, h, fc=BLUE, ec=INK, lw=1.2))
    ax.text(127, 13, "middle class\n现代中产阶级", ha="left", va="center", fontsize=11, color=INK)
    save(fig, OUT / "04_gi_bill_deal.jpg")


# 5 ─ Rights without routines
def img_rights_without_routines():
    fig, ax = canvas()
    title(ax, "Rights guaranteed, routines missing", "权利有保障，日常实践却缺失")
    # roof = rights, with missing pillars
    ax.add_patch(Polygon([(14, 56), (86, 56), (50, 70)], fc=BLUE, ec=INK, lw=2))
    ax.text(50, 60.5, "RIGHTS  权利", ha="center", va="center", fontsize=13, color="white", weight="bold")
    ax.add_patch(Rectangle((12, 52), 76, 4, fc=BLUE, ec=INK, lw=2))
    for i, x in enumerate((18, 34, 58, 74)):
        if i in (0, 3):
            column(ax, x, 14, 8, 38, fc=TINT_YELLOW)
        else:
            ax.add_patch(Rectangle((x, 14), 8, 38, fc="white", ec=PINK, lw=2, ls="--"))
            ax.text(x + 4, 33, "?", ha="center", va="center", fontsize=22, color=PINK)
    ax.add_patch(Rectangle((10, 10), 80, 4, fc=BROWN, ec=INK, lw=2))
    ax.text(50, 5, "civic routines needed to sustain it  ·  维系它所需的公民日常实践", ha="center",
            va="center", fontsize=11, color=INK)
    # crisis list
    ax.text(124, 64, "A crisis of connection\n连接的危机", ha="center", va="center", fontsize=14,
            color=INK, weight="bold")
    words = [("loneliness", "孤独"), ("distrust", "不信任"), ("polarization", "两极分化"),
             ("eroding belonging", "归属感流失")]
    for i, (en, zh) in enumerate(words):
        y = 50 - i * 8
        box(ax, 100, y - 3, 48, 6.5, TINT_YELLOW, INK, r=1.5)
        ax.text(103, y + 0.2, en, ha="left", va="center", fontsize=11.5, color=INK)
        ax.text(145, y + 0.2, zh, ha="right", va="center", fontsize=11.5, color=BLUE)
    ax.text(124, 10, "“cynical patriotism”\n“犬儒式爱国主义”", ha="center", va="center", fontsize=12,
            color=PINK)
    save(fig, OUT / "05_rights_without_routines.jpg")


# 6 ─ The proposal: a year of service and a reciprocal promise
def img_year_of_service():
    fig, ax = canvas()
    title(ax, "A year of service, a promise in return", "服务一年，国家回报承诺")
    # left: young people
    box(ax, 4, 18, 32, 50, "white", PINK, lw=4)
    ax.text(20, 63, "Ages 18–24", ha="center", va="center", fontsize=13, color=INK, weight="bold")
    ax.text(20, 58, "18–24 岁", ha="center", va="center", fontsize=12, color=INK)
    for dx in (-7, 0, 7):
        person(ax, 20 + dx, 30, 0.65, TINT_PINK)
    ax.text(20, 23, "all young\nAmericans\n所有年轻人", ha="center", va="center", fontsize=9.5, color=INK)
    arrow(ax, (37, 43), (45, 43), lw=3)
    # middle: service options
    box(ax, 46, 18, 50, 50, TINT_YELLOW, ORANGE, lw=4)
    ax.text(71, 63, "1 year of service", ha="center", va="center", fontsize=13, color=INK, weight="bold")
    ax.text(71, 58, "一年服务", ha="center", va="center", fontsize=12, color=INK)
    opts = [("military", "军队"), ("classrooms", "教室"), ("local government", "地方政府"),
            ("charities", "慈善组织"), ("disaster relief", "救灾")]
    for i, (en, zh) in enumerate(opts):
        y = 51 - i * 6.6
        ax.add_patch(Circle((50.5, y), 1.2, fc=GREEN, ec=INK, lw=1))
        ax.text(53, y, en, ha="left", va="center", fontsize=11, color=INK)
        ax.text(93, y, zh, ha="right", va="center", fontsize=11, color=BLUE)
    arrow(ax, (97, 43), (105, 43), lw=3)
    # right: return
    box(ax, 106, 18, 50, 50, "white", GREEN, lw=4)
    ax.text(131, 63, "In return", ha="center", va="center", fontsize=13, color=INK, weight="bold")
    ax.text(131, 58, "国家的回报", ha="center", va="center", fontsize=12, color=INK)
    rets = [("education", "教育途径"), ("job training", "职业培训"), ("home ownership", "获得住房")]
    for i, (en, zh) in enumerate(rets):
        y = 50 - i * 8
        ax.add_patch(Rectangle((110, y - 2), 3, 3, fc=ORANGE, ec=INK, lw=1))
        ax.text(116, y - 0.5, en, ha="left", va="center", fontsize=11.5, color=INK)
        ax.text(152, y - 0.5, zh, ha="right", va="center", fontsize=11.5, color=BLUE)
    ax.text(131, 25, "independence · connection\n· purpose  独立·联结·意义", ha="center", va="center",
            fontsize=9.5, color=INK)
    # building blocks
    ax.text(80, 12, "Building blocks already exist  ·  基石已经存在", ha="center", va="center",
            fontsize=12, color=INK, weight="bold")
    blocks = ["Teach For America", "ROTC", "AmeriCorps", "conservation 自然保护"]
    xs = [8, 50, 78, 112]
    ws = [38, 24, 30, 40]
    for x, w, b in zip(xs, ws, blocks):
        box(ax, x, 2, w, 6, TINT_YELLOW, ORANGE, r=1, lw=3)
        ax.text(x + w / 2, 5, b, ha="center", va="center", fontsize=10.5, color=INK)
    save(fig, OUT / "06_year_of_service.jpg")


# 7 ─ Emmy's cohort
def img_emmys_cohort():
    fig, ax = canvas()
    title(ax, "Emmy's cohort: strangers become a team", "艾米的同期伙伴：陌生人成为团队")
    people = [
        (18, "Emmy, 19", "艾米，19 岁", "Phoenix\n凤凰城", PINK),
        (49, "rural Iowa", "艾奥瓦乡村", "", TINT_GREEN),
        (80, "the Bronx", "布朗克斯", "first-generation\nstudent 第一代大学生", TINT_ORANGE),
        (111, "from Nigeria", "父母移民自尼日利亚", "immigrant parents", TINT_PINK),
        (142, "West Virginia", "西弗吉尼亚", "for generations\n世代居住", BLUE),
    ]
    for x, en, zh, note, c in people:
        person(ax, x, 40, 1.05, c)
        ax.text(x, 35, en, ha="center", va="center", fontsize=12, color=INK, weight="bold")
        ax.text(x, 30.5, zh, ha="center", va="center", fontsize=11, color=BLUE)
        if note:
            ax.text(x, 24.5, note, ha="center", va="center", fontsize=9.5, color=INK)
    ax.plot([10, 150], [40, 40], color=INK, lw=2)
    # shared work strip
    box(ax, 6, 3, 148, 14, TINT_YELLOW, INK)
    ax.text(80, 13.5, "working side by side, not through screens  ·  并肩工作，而非隔着屏幕",
            ha="center", va="center", fontsize=11.5, color=INK, weight="bold")
    tasks = "tutoring 辅导孩子  ·  restoring wetlands 修复湿地  ·  helping patients 帮助病人  ·  digital access 数字接入"
    ax.text(80, 7, tasks, ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(80, 67.5, "→  confidence & ownership of the country's future  ·  自信与对国家未来的主人翁意识",
            ha="center", va="center", fontsize=11, color=PINK)
    save(fig, OUT / "07_emmys_cohort.jpg")


# 8 ─ Not less, but greater
def img_greater():
    fig, ax = canvas()
    title(ax, "Leave it not less, but greater", "留下的不是更弱，而是更伟大")
    # received: small temple
    ax.text(30, 64, "what we received\n我们接手的", ha="center", va="center", fontsize=13, color=INK)
    temple(ax, 21, 19, 18, 14, roof=BROWN)
    ax.add_patch(Rectangle((8, 16), 44, 3, fc=INK))
    # arrow with generations
    arrow(ax, (58, 34), (92, 34), color=PINK, lw=4)
    ax.text(75, 41, "shared service\n共同服务", ha="center", va="center", fontsize=12, color=INK)
    for dx in (-8, 0, 8):
        person(ax, 75 + dx, 18, 0.6, TINT_ORANGE)
    # left: big temple
    ax.text(127, 67, "what we leave\n我们留下的", ha="center", va="center", fontsize=13, color=INK)
    temple(ax, 106, 19, 42, 30, roof=PINK)
    ax.add_patch(Rectangle((98, 16), 58, 3, fc=INK))
    ax.text(80, 7, "practice citizenship together, not merely possess it  ·  一起践行公民美德，而不只是拥有公民身份",
            ha="center", va="center", fontsize=11, color=BLUE)
    save(fig, OUT / "08_greater_than_received.jpg")


if __name__ == "__main__":
    img_fourth_founding()
    img_ephebeia()
    img_circle_of_care()
    img_gi_bill()
    img_rights_without_routines()
    img_year_of_service()
    img_emmys_cohort()
    img_greater()
