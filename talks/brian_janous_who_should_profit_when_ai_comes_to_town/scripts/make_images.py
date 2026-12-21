import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Risograph illustrations for Brian Janous, 'Who should profit when AI comes to town?'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)


# ── small drawing helpers ─────────────────────────────────────────────
def data_center(ax, x, y, w=30, h=18, fc="white", ec=INK):
    """Low flat building with server-rack stripes and status lights."""
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=2.2))
    ax.add_patch(Rectangle((x - 1, y + h), w + 2, 2, fc=ec, ec=ec, lw=1))
    n = int(w // 6)
    for i in range(n):
        rx = x + 2 + i * (w - 4) / n
        rw = (w - 4) / n - 1.5
        ax.add_patch(Rectangle((rx, y + 2), rw, h - 5, fc=BLUE, ec=INK, lw=1.2))
        for k in range(3):
            ax.add_patch(Circle((rx + rw / 2, y + 5 + k * (h - 8) / 3), 0.55, fc=YELLOW, ec=YELLOW))


def house(ax, x, y, s=1.0, fc=TINT_ORANGE):
    ax.add_patch(Rectangle((x, y), 10 * s, 7 * s, fc=fc, ec=INK, lw=1.8))
    ax.add_patch(Polygon([(x - 1 * s, y + 7 * s), (x + 5 * s, y + 12 * s), (x + 11 * s, y + 7 * s)],
                         fc=PINK, ec=INK, lw=1.8))
    ax.add_patch(Rectangle((x + 4 * s, y), 2.4 * s, 4 * s, fc=INK, ec=INK))


def school(ax, x, y, s=1.0):
    ax.add_patch(Rectangle((x, y), 18 * s, 9 * s, fc=TINT_YELLOW, ec=INK, lw=1.8))
    ax.add_patch(Polygon([(x - 1 * s, y + 9 * s), (x + 9 * s, y + 14 * s), (x + 19 * s, y + 9 * s)],
                         fc=ORANGE, ec=INK, lw=1.8))
    ax.plot([x + 9 * s, x + 9 * s], [y + 14 * s, y + 18 * s], color=INK, lw=1.5)
    ax.add_patch(Polygon([(x + 9 * s, y + 18 * s), (x + 13 * s, y + 17 * s), (x + 9 * s, y + 16 * s)],
                         fc=PINK, ec=INK, lw=1))
    for k in range(3):
        ax.add_patch(Rectangle((x + 2 * s + k * 5.5 * s, y + 4 * s), 3 * s, 3 * s, fc=BLUE, ec=INK, lw=1))


def tree(ax, x, y, s=1.0):
    ax.add_patch(Rectangle((x - 0.7 * s, y), 1.4 * s, 4 * s, fc=BROWN, ec=BROWN))
    ax.add_patch(Circle((x, y + 6 * s), 3.5 * s, fc=GREEN, ec=INK, lw=1.5))


def coin(ax, x, y, r=2.6, fc=YELLOW):
    ax.add_patch(Circle((x, y), r, fc=fc, ec=INK, lw=1.6))
    ax.text(x, y, "$", ha="center", va="center", fontsize=r * 4.2, color=INK, weight="bold")


def person(ax, x, y, s=1.0, fc=PINK):
    ax.add_patch(Circle((x, y + 7 * s), 2 * s, fc=fc, ec=INK, lw=1.5))
    ax.add_patch(FancyBboxPatch((x - 2.4 * s, y), 4.8 * s, 4.6 * s, boxstyle="round,pad=0,rounding_size=1.2",
                                fc=fc, ec=INK, lw=1.5))


def factory(ax, x, y, s=1.0):
    ax.add_patch(Rectangle((x, y), 22 * s, 10 * s, fc=TINT_ORANGE, ec=INK, lw=1.8))
    for k in range(3):
        ax.add_patch(Polygon([(x + k * 7.3 * s, y + 10 * s), (x + k * 7.3 * s, y + 15 * s),
                              (x + (k + 1) * 7.3 * s, y + 10 * s)], fc=ORANGE, ec=INK, lw=1.5))
    ax.add_patch(Rectangle((x + 17 * s, y + 10 * s), 3 * s, 11 * s, fc=BROWN, ec=INK, lw=1.5))


# 1 ─ cover: the whole idea
def img_cover():
    fig, ax = canvas()
    title(ax, "Who should profit when AI comes to town?", "AI 来到小镇，谁应该从中获利？")
    # ground line
    ax.plot([4, 156], [20, 20], color=INK, lw=2)
    # data center (left)
    data_center(ax, 8, 20, 42, 24)
    ax.text(29, 13, "AI data center\nAI 数据中心", ha="center", va="center", fontsize=13, color=INK, linespacing=1.3)
    # trust in the middle: a jar of coins
    jx = 80
    ax.add_patch(FancyBboxPatch((jx - 11, 20), 22, 28, boxstyle="round,pad=0,rounding_size=3",
                                fc="white", ec=GREEN, lw=3))
    ax.add_patch(Rectangle((jx - 8, 48), 16, 3.5, fc=GREEN, ec=INK, lw=1.5))
    for i, (dx, dy) in enumerate([(-5, 25), (0, 25), (5, 25), (-2.5, 30), (2.5, 30), (0, 35)]):
        coin(ax, jx + dx, dy, 2.3)
    ax.text(jx, 13, "digital community trust\n数字社区信托", ha="center", va="center", fontsize=13,
            color=GREEN, weight="bold", linespacing=1.3)
    arrow(ax, (52, 36), (67, 36), INK, lw=3)
    ax.text(59.5, 40.5, "funds · 出资", ha="center", fontsize=10.5, color=INK)
    arrow(ax, (93, 36), (106, 36), INK, lw=3)
    ax.text(99.5, 40.5, "runs · 管理", ha="center", fontsize=10.5, color=INK)
    # town (right)
    school(ax, 110, 20, 1.0)
    house(ax, 133, 20, 1.0)
    house(ax, 146, 20, 0.8, fc=TINT_YELLOW)
    tree(ax, 131, 34, 0.9)
    tree(ax, 152, 33, 0.8)
    for px in (112, 118, 124):
        person(ax, px, 46, 0.8, fc=TINT_PINK)
    ax.text(133, 13, "the community\n社区", ha="center", va="center", fontsize=13, color=INK, linespacing=1.3)
    # banner
    box(ax, 22, 56, 116, 11, TINT_YELLOW, INK, lw=1.8)
    ax.text(80, 61.5, "Communities are stewards and shareholders  ·  社区是守护者，也是股东",
            ha="center", va="center", fontsize=13.5, color=INK, weight="bold")
    ax.text(80, 4, "funded by the industry · administered by the communities   由行业出资 · 由社区管理",
            ha="center", va="center", fontsize=11.5, color=MUTED)
    save(fig, OUT / "01_community_trust.jpg")


# 2 ─ the facts are more encouraging
def img_facts():
    fig, ax = canvas()
    title(ax, "The facts are more encouraging", "事实要令人鼓舞得多")
    xs = [6, 59, 112]
    heads = [("Water · 用水", BLUE), ("The grid · 电网", ORANGE), ("Land & taxes · 土地与税", GREEN)]
    for x, (h, col) in zip(xs, heads):
        box(ax, x, 6, 42, 64, "white", col, lw=3)
        box(ax, x, 61, 42, 9, col, r=2.5)
        ax.text(x + 21, 65.5, h, ha="center", va="center", fontsize=13.5, color="white", weight="bold")

    # card 1: closed-loop cooling (a loop of arrows around a pipe)
    cx, cy = 27, 40
    ax.add_patch(Circle((cx, cy), 11, fc="white", ec=BLUE, lw=4))
    for ang in (90, 210, 330):
        a = np.radians(ang)
        p = (cx + 11 * np.cos(a), cy + 11 * np.sin(a))
        q = (cx + 11 * np.cos(a + 0.5), cy + 11 * np.sin(a + 0.5))
        arrow(ax, p, q, BLUE, lw=3, rad=0.25)
    ax.add_patch(Polygon([(cx, cy + 5), (cx - 3.5, cy - 1), (cx + 3.5, cy - 1)], fc=BLUE, ec=BLUE))
    ax.add_patch(Circle((cx, cy - 1.5), 3.5, fc=BLUE, ec=BLUE))
    ax.text(27, 20, "closed-loop cooling:\nfill once, reuse the water", ha="center", va="center",
            fontsize=11, color=INK, linespacing=1.3)
    ax.text(27, 11, "闭环冷却：注满一次，\n循环使用同一批水", ha="center", va="center", fontsize=11,
            color=MUTED, linespacing=1.3)

    # card 2: bigger denominator
    ax.text(80, 48, "grid costs", ha="center", va="center", fontsize=13, color=INK)
    ax.plot([67, 93], [44, 44], color=INK, lw=2.5)
    ax.text(80, 39.5, "homes + 24/7 loads", ha="center", va="center", fontsize=12, color=ORANGE, weight="bold")
    ax.text(80, 33, "电网成本 ÷（家庭 + 全天候负荷）", ha="center", va="center", fontsize=10.5, color=INK)
    ax.text(80, 20, "a larger denominator\ncan ease rate increases", ha="center", va="center",
            fontsize=11, color=INK, linespacing=1.3)
    ax.text(80, 11, "分母更大，\n有助于抑制电价上涨", ha="center", va="center", fontsize=11,
            color=MUTED, linespacing=1.3)

    # card 3: Loudoun County 4% vs 40%
    bx = 117
    for i, (lab, v, col) in enumerate([("land 土地", 4, GREEN), ("property tax\n房产税", 40, ORANGE)]):
        y = 49 - i * 12
        ax.text(bx, y + 4.2, lab, ha="left", va="bottom", fontsize=10, color=INK, linespacing=1.1)
        ax.add_patch(Rectangle((bx, y), 30, 3.6, fc="white", ec=INK, lw=1.2))
        ax.add_patch(Rectangle((bx, y), 30 * v / 40, 3.6, fc=col, ec=INK, lw=1.2))
        ax.text(bx + 30 * v / 40 + (1 if v < 40 else -1), y + 1.8, f"{v}%",
                ha="left" if v < 40 else "right", va="center", fontsize=11,
                color=INK if v < 40 else "white", weight="bold")
    ax.text(133, 20, "Loudoun County, VA:\ntax rates fell every year", ha="center", va="center",
            fontsize=11, color=INK, linespacing=1.3)
    ax.text(133, 11, "弗吉尼亚州劳登县：\n10 年来税率年年下降", ha="center", va="center", fontsize=11,
            color=MUTED, linespacing=1.3)
    save(fig, OUT / "02_facts.jpg")


# 3 ─ Monroe County's choice
def img_monroe():
    fig, ax = canvas()
    title(ax, "“I intend for it to stay rural”", "“我希望它一直是个农村县”")
    xs = [6, 59, 112]
    for x, col in zip(xs, (PINK, PINK, GREEN)):
        box(ax, x, 6, 42, 64, "white", col, lw=3)
    # card 1: distribution center + trucks
    ax.add_patch(Rectangle((12, 44), 30, 13, fc=TINT_ORANGE, ec=INK, lw=1.8))
    for k in range(4):
        ax.add_patch(Rectangle((14 + k * 7, 44), 5, 7, fc="white", ec=INK, lw=1.2))
    for tx in (11, 27):
        ax.add_patch(Rectangle((tx, 36), 10, 5, fc=PINK, ec=INK, lw=1.5))
        ax.add_patch(Rectangle((tx + 10, 36), 4, 3.8, fc=PINK, ec=INK, lw=1.5))
        for wx in (tx + 2, tx + 11):
            ax.add_patch(Circle((wx, 35.5), 1.3, fc=INK))
    ax.text(27, 62.5, "Distribution center", ha="center", fontsize=12.5, color=INK, weight="bold")
    ax.text(27, 27, "traffic 24 hours a day", ha="center", va="center", fontsize=11.5, color=INK)
    ax.text(27, 21, "物流配送中心：\n全天 24 小时车流", ha="center", va="center", fontsize=11, color=MUTED,
            linespacing=1.3)
    ax.text(27, 11, "✗", ha="center", va="center", fontsize=20, color=PINK, weight="bold")

    # card 2: factory + 5,000 people + new high school
    factory(ax, 63, 38, 0.85)
    school(ax, 85, 38, 0.6)
    ax.text(91, 52.5, "NEW", ha="center", fontsize=9, color=PINK, weight="bold")
    ax.text(80, 62.5, "Factory", ha="center", fontsize=12.5, color=INK, weight="bold")
    ax.text(80, 27, "5,000 people move in →\nbuild a new high school", ha="center", va="center", fontsize=11,
            color=INK, linespacing=1.3)
    ax.text(80, 17.5, "工厂：5000 人搬来 → 新建高中", ha="center", va="center", fontsize=10.5, color=MUTED)
    ax.text(80, 11, "✗", ha="center", va="center", fontsize=20, color=PINK, weight="bold")

    # card 3: data center + same school gets better
    data_center(ax, 116, 38, 18, 12)
    school(ax, 137, 38, 0.55)
    ax.text(142, 52, "★", ha="center", fontsize=14, color=ORANGE)
    ax.text(133, 62.5, "Data center", ha="center", fontsize=12.5, color=INK, weight="bold")
    ax.text(133, 27, "a few newcomers; the school\nwe have just gets better", ha="center", va="center",
            fontsize=11, color=INK, linespacing=1.3)
    ax.text(133, 17.5, "数据中心：人来得不多，现有高中更好", ha="center", va="center", fontsize=9.5, color=MUTED)
    ax.text(133, 11, "✓", ha="center", va="center", fontsize=20, color=GREEN, weight="bold")
    save(fig, OUT / "03_monroe_choice.jpg")


# 4 ─ the company town: capital left, labor followed
def town_panel(ax, x0, capital, labor, col):
    box(ax, x0, 8, 70, 58, "white", col, lw=3)
    ax.plot([x0 + 4, x0 + 66], [22, 22], color=INK, lw=2)
    factory(ax, x0 + 6, 22, 0.9)
    for k in range(3):
        house(ax, x0 + 34 + k * 11, 22, 0.85, fc=TINT_ORANGE if labor else "white")
    if capital:
        for k in range(4):
            coin(ax, x0 + 10 + k * 5.5, 50, 2.2)
    else:
        for k in range(2):
            coin(ax, x0 + 58 + k * 5.5, 50, 2.2)
        arrow(ax, (x0 + 30, 50), (x0 + 54, 50), INK, lw=2.5)
    if labor:
        for k in range(4):
            person(ax, x0 + 36 + k * 7, 38, 0.8, fc=PINK)
    else:
        for k in range(2):
            person(ax, x0 + 56 + k * 6, 38, 0.8, fc=PINK)
        arrow(ax, (x0 + 36, 41), (x0 + 53, 41), INK, lw=2.5)


def img_company_town():
    fig, ax = canvas()
    title(ax, "The company-town story", "“企业城镇”的故事")
    town_panel(ax, 6, True, True, GREEN)
    town_panel(ax, 84, False, False, PINK)
    ax.text(41, 60, "Capital + labor in town", ha="center", fontsize=13, color=GREEN, weight="bold")
    ax.text(41, 14, "资本与劳动力扎根本地 → 中产阶级兴旺", ha="center", va="center", fontsize=11.5, color=INK)
    ax.text(119, 60, "Capital left, labor followed", ha="center", fontsize=13, color=PINK, weight="bold")
    ax.text(119, 14, "并购、杠杆收购 → 资本离开，劳动力随之而去", ha="center", va="center", fontsize=11, color=INK)
    arrow(ax, (77, 37), (83, 37), INK, lw=3)
    ax.text(80, 3, "So when a data center comes to town, people are skeptical · 所以数据中心一来，人们自然心存怀疑",
            ha="center", va="center", fontsize=11.5, color=MUTED)
    save(fig, OUT / "04_company_town.jpg")


# 5 ─ how a trust works
def img_trust_flow():
    fig, ax = canvas()
    title(ax, "How a digital community trust works", "数字社区信托如何运作")
    steps = [("Megawatts\ndeployed", "部署的兆瓦数", "MW", BLUE),
             ("Industry pays\ninto the trust", "行业向信托出资", "$", ORANGE),
             ("Community\ndecides", "社区决定用途", "✓", GREEN)]
    for i, (en, zh, sym, col) in enumerate(steps):
        x = 6 + i * 36
        box(ax, x, 30, 30, 40, "white", col, lw=3)
        ax.add_patch(Circle((x + 15, 59), 6, fc=col, ec=col))
        ax.text(x + 15, 59, sym, ha="center", va="center", fontsize=15 if sym == "MW" else 20,
                color="white", weight="bold")
        ax.text(x + 15, 44, en, ha="center", va="center", fontsize=12, color=INK, linespacing=1.3)
        ax.text(x + 15, 35, zh, ha="center", va="center", fontsize=11.5, color=MUTED)
        if i < 2:
            arrow(ax, (x + 30.5, 50), (x + 35.5, 50), INK)
    arrow(ax, (112, 50), (118, 50), INK)
    uses = [("schools 学校", YELLOW), ("roads 道路", ORANGE), ("sanitation 卫生系统", PINK),
            ("parks 公园", GREEN)]
    for k, (u, c) in enumerate(uses):
        y = 62 - k * 9.5
        box(ax, 119, y, 36, 7.5, "white", c, lw=2.5, r=1.5)
        ax.text(137, y + 3.75, u, ha="center", va="center", fontsize=11.5, color=INK)
    ax.text(137, 22, "whatever the priorities are\n由社区自定优先事项", ha="center", va="center", fontsize=10.5,
            color=MUTED, linespacing=1.3)
    # scale examples
    box(ax, 6, 5, 102, 18, TINT_YELLOW, INK, lw=1.5)
    ax.text(57, 17.5, "Modest data center → tens of millions of dollars · 中等规模 → 数千万美元",
            ha="center", va="center", fontsize=11, color=INK)
    ax.text(57, 10.5, "Gigawatt-scale data center → hundreds of millions · 吉瓦级 → 数亿美元",
            ha="center", va="center", fontsize=11, color=INK)
    ax.text(137, 10, "Cloverleaf: $10M Alabama\n+ $10M Oklahoma", ha="center", va="center", fontsize=10.5,
            color=INK, linespacing=1.3)
    save(fig, OUT / "05_trust_flow.jpg")


# 6 ─ renewable energy precedent
def img_renewables():
    fig, ax = canvas()
    title(ax, "We've done this before: renewable energy", "我们做过：可再生能源的先例")
    ax.plot([10, 150], [40, 40], color=INK, lw=2.5)
    stages = [("15 years ago", "15 年前", "very few buyers", "极少有人买", 1),
              ("then one did…", "后来有一家", "", "", 1),
              ("…then another", "接着又一家", "", "", 2),
              ("customers, staff,\ninvestors expect it", "客户、员工、\n投资者都期待", "", "", 4),
              ("table stakes", "入场基本门槛", "", "", 6),
              ("largest buyers\non the planet", "全球最大买家", "", "", 8)]
    for i, (en, zh, _, _, n) in enumerate(stages):
        x = 16 + i * 25.6
        ax.add_patch(Circle((x, 40), 1.8, fc=GREEN, ec=INK, lw=1.5))
        # stack of solar panels / wind turbines = number of buyers
        for k in range(n):
            col_, row = k % 2, k // 2
            px, py = x - 5 + col_ * 5.5, 45 + row * 5
            ax.add_patch(Polygon([(px, py), (px + 4.5, py), (px + 5.5, py + 3.5), (px + 1, py + 3.5)],
                                 fc=BLUE, ec=INK, lw=1.2))
        ax.text(x, 31, en, ha="center", va="top", fontsize=10.5, color=INK, linespacing=1.2)
        ax.text(x, 20, zh, ha="center", va="top", fontsize=10.5, color=MUTED, linespacing=1.2)
    # sun
    ax.add_patch(Circle((136, 68), 3.5, fc=YELLOW, ec=ORANGE, lw=2))
    ax.text(80, 5, "So we can do this as an industry · 所以，我们这个行业做得到", ha="center", va="center",
            fontsize=13, color=GREEN, weight="bold")
    save(fig, OUT / "06_renewables.jpg")


# 7 ─ Alaska Permanent Fund
def fish(ax, x, y, s=1.0, fc=PINK):
    ax.add_patch(Ellipse((x, y), 12 * s, 6 * s, fc=fc, ec=INK, lw=1.6))
    ax.add_patch(Polygon([(x - 5.5 * s, y), (x - 10 * s, y + 3.5 * s), (x - 10 * s, y - 3.5 * s)],
                         fc=fc, ec=INK, lw=1.6))
    ax.add_patch(Circle((x + 3.2 * s, y + 0.8 * s), 0.7 * s, fc=INK))


def img_alaska():
    fig, ax = canvas()
    title(ax, "Jay Hammond's idea: resources belong to the community", "杰伊·哈蒙德：资源属于社区")
    # panel 1 fish tax
    box(ax, 4, 8, 46, 60, "white", BLUE, lw=3)
    ax.text(27, 62, "late 1960s · Bristol Bay", ha="center", fontsize=11.5, color=BLUE, weight="bold")
    ax.add_patch(Rectangle((8, 30), 38, 14, fc=TINT_GREEN, ec=TINT_GREEN))
    fish(ax, 20, 37, 0.9)
    fish(ax, 36, 37, 0.9)
    coin(ax, 28, 50, 2.6)
    ax.text(27, 22, "a tax on every fish\n(never implemented)", ha="center", va="center", fontsize=11,
            color=INK, linespacing=1.3)
    ax.text(27, 13, "每条鱼征税（未实施）", ha="center", va="center", fontsize=11, color=MUTED)
    arrow(ax, (51, 38), (57, 38), INK, lw=3)
    # panel 2: oil & gas
    box(ax, 58, 8, 44, 60, "white", ORANGE, lw=3)
    ax.text(80, 62, "Governor · a bigger fish", ha="center", fontsize=11.5, color=ORANGE, weight="bold")
    # oil derrick
    ax.add_patch(Polygon([(74, 30), (86, 30), (80, 54)], fc="white", ec=INK, lw=2))
    ax.plot([76, 84], [38, 38], color=INK, lw=1.5)
    ax.plot([77.5, 82.5], [46, 46], color=INK, lw=1.5)
    ax.add_patch(Ellipse((80, 30), 16, 3, fc=INK, ec=INK))
    ax.text(80, 22, "share of oil & gas\nrevenue → Alaskans", ha="center", va="center", fontsize=11,
            color=INK, linespacing=1.3)
    ax.text(80, 13, "州长：油气收入返还居民", ha="center", va="center", fontsize=11, color=MUTED)
    arrow(ax, (103, 38), (109, 38), INK, lw=3)
    # panel 3: numbers
    box(ax, 110, 8, 46, 60, "white", GREEN, lw=3)
    ax.text(133, 62, "Alaska Permanent Fund", ha="center", fontsize=11.5, color=GREEN, weight="bold")
    ax.text(133, 57, "阿拉斯加永久基金", ha="center", fontsize=10.5, color=INK)
    nums = [("$90B", "fund today · 基金规模"), ("$32B", "dividends since 1982\n1982 年以来分红"),
            (">½", "of state general revenue\n州一般收入的一半以上")]
    for k, (n, lab) in enumerate(nums):
        y = 47 - k * 14
        ax.text(116, y, n, ha="left", va="center", fontsize=17, color=GREEN, weight="bold")
        ax.text(132, y, lab, ha="left", va="center", fontsize=9.5, color=INK, linespacing=1.2)
    save(fig, OUT / "07_alaska_fund.jpg")


# 8 ─ closing: stewards and shareholders
def img_stewards():
    fig, ax = canvas()
    title(ax, "Not a means to capital accumulation", "社区不是资本积累的手段")
    # left: crossed-out view — people as a means
    box(ax, 6, 10, 62, 58, "white", PINK, lw=3)
    for k in range(4):
        person(ax, 18 + k * 9, 36, 1.0, fc=TINT_PINK)
    arrow(ax, (37, 30), (37, 22), INK, lw=2)
    for k in range(3):
        coin(ax, 30 + k * 7, 18, 2.4)
    ax.text(37, 61, "people as a means to wealth", ha="center", fontsize=12, color=INK)
    ax.text(37, 55, "把人当作获取财富的手段", ha="center", fontsize=11.5, color=MUTED)
    ax.plot([10, 64], [14, 50], color=PINK, lw=5)
    # right: stewards + shareholders
    box(ax, 76, 10, 78, 58, "white", GREEN, lw=3)
    # steward: person holding a tree (protects)
    person(ax, 94, 36, 1.4, fc=TINT_GREEN)
    tree(ax, 102, 34, 1.2)
    ax.text(97, 25, "Stewards", ha="center", fontsize=14, color=GREEN, weight="bold")
    ax.text(97, 18, "守护者：保护资源", ha="center", fontsize=11.5, color=INK)
    # shareholder: person with a share certificate / pie slice
    person(ax, 128, 36, 1.4, fc=TINT_YELLOW)
    ax.add_patch(Circle((140, 44), 6, fc=TINT_YELLOW, ec=INK, lw=1.6))
    ax.add_patch(Wedge((140, 44), 6, 20, 100, fc=ORANGE, ec=INK, lw=1.6))
    ax.text(133, 25, "Shareholders", ha="center", fontsize=14, color=ORANGE, weight="bold")
    ax.text(133, 18, "股东：分享价值", ha="center", fontsize=11.5, color=INK)
    ax.text(115, 61, "Communities are…", ha="center", fontsize=12.5, color=INK)
    ax.text(115, 55, "社区是……", ha="center", fontsize=11.5, color=MUTED)
    save(fig, OUT / "08_stewards.jpg")


FIGURES = [img_cover, img_facts, img_monroe, img_company_town, img_trust_flow, img_renewables,
           img_alaska, img_stewards]

if __name__ == "__main__":
    # optional: pass figure numbers after the output folder to draw only those, e.g. "... images 2 5"
    pick = [int(a) for a in sys.argv[2:]] or range(1, len(FIGURES) + 1)
    for n in pick:
        FIGURES[n - 1]()
