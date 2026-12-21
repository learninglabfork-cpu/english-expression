import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Illustrations for 'What countries with young democracies can teach the world'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def person(ax, cx, cy, s=1.0, color=TINT_PINK):
    ax.add_patch(Circle((cx, cy + 6 * s), 3 * s, fc=color, ec=INK, lw=1.8))
    ax.add_patch(FancyBboxPatch((cx - 3.6 * s, cy - 4 * s), 7.2 * s, 7.4 * s,
                                boxstyle=f"round,pad=0,rounding_size={1.5 * s}", fc=color, ec=INK, lw=1.8))


# 1 ─ cover: democracy rests on conditions
def img_cover():
    fig, ax = canvas()
    title(ax, "Democracy runs on conditions", "民主靠条件运转")
    # roof
    ax.add_patch(Polygon([(22, 59), (138, 59), (80, 74)], fc=BLUE, ec=INK, lw=2))
    ax.text(80, 63.5, "DEMOCRACY  民主", ha="center", va="center", fontsize=17, color="white")
    # beam with principles
    box(ax, 24, 52.5, 112, 6, TINT_YELLOW, INK, r=0.8)
    ax.text(80, 55.5, "principles: rules · elections · institutions   原则：规则 · 选举 · 机构",
            ha="center", va="center", fontsize=10.5, color=INK)
    # pillars = conditions
    pillars = [(44, "strong institutions\nthat outlast\ngovernments", "比政府更长久的\n强大机构", TINT_PINK),
               (80, "economic security\nto speak freely", "敢于发声的\n经济保障", TINT_ORANGE),
               (116, "social trust\nbetween groups\nwho disagree", "分歧群体间的\n社会信任", TINT_GREEN)]
    for x, en, zh, c in pillars:
        ax.add_patch(Rectangle((x - 13, 24), 26, 28.5, fc="white", ec=INK, lw=2))
        ax.add_patch(Rectangle((x - 13, 24), 4, 28.5, fc=c, ec=INK, lw=1.5))
        ax.add_patch(Rectangle((x + 9, 24), 4, 28.5, fc=c, ec=INK, lw=1.5))
        ax.text(x, 46, en, ha="center", va="center", fontsize=9.3, color=INK, linespacing=1.15)
        ax.text(x, 32, zh, ha="center", va="center", fontsize=9.3, color=MUTED, linespacing=1.15)
    # foundation
    box(ax, 20, 17, 120, 7, BROWN, INK, r=0.8)
    ax.text(80, 20.5, "CONDITIONS, built over decades   条件：花几十年建立", ha="center", va="center",
            fontsize=12, color="white")
    ax.text(80, 8, "Not just principles, but conditions.   民主不只靠原则，更靠条件。", ha="center",
            fontsize=12.5, color=INK)
    save(fig, OUT / "01_conditions_cover.jpg")


# 2 ─ Guyana facts + elections timeline
def img_guyana():
    fig, ax = canvas()
    title(ax, "Guyana: a democracy in progress", "圭亚那：建设中的民主")
    # rough South America silhouette with Guyana marked
    sa = [(20, 66), (32, 70), (42, 66), (48, 58), (46, 48), (40, 40), (34, 30), (30, 18),
          (27, 10), (24, 18), (22, 30), (16, 42), (12, 54), (14, 62)]
    ax.add_patch(Polygon(sa, fc=TINT_GREEN, ec=INK, lw=1.8))
    ax.add_patch(Polygon([(30, 69.3), (35, 69), (36, 63), (31, 62)], fc=PINK, ec=INK, lw=1.8))
    ax.annotate("Guyana 圭亚那", xy=(34, 66), xytext=(48, 70), fontsize=11, color=INK,
                arrowprops=dict(arrowstyle="-", color=INK, lw=1.5))
    box(ax, 21, 33, 16, 14, "white", INK, r=1, lw=1.2)
    ax.text(29, 40, "South\nAmerica\n南美洲", ha="center", va="center", fontsize=10, color=INK, linespacing=1.15)
    facts = [("former British colony", "前英国殖民地"),
             ("fewer than 1 million people", "人口不到 100 万"),
             ("small, polarized society", "规模小、两极分化的社会")]
    for i, (en, zh) in enumerate(facts):
        y = 58 - i * 9
        ax.add_patch(Circle((63, y + 0.5), 1.4, fc=BLUE))
        ax.text(67, y + 1.6, en, fontsize=12, color=INK, va="center")
        ax.text(67, y - 2.4, zh, fontsize=11, color=MUTED, va="center")
    # timeline
    ax.plot([60, 152], [20, 20], color=INK, lw=2.5)
    ax.add_patch(Circle((66, 20), 2.2, fc=PINK, ec=INK, lw=1.5))
    ax.text(66, 26, "1992", ha="center", fontsize=13, color=INK, weight="bold")
    ax.text(66, 10.5, "first free & fair\nelection in decades\n数十年来首次\n自由公正选举", ha="center",
            fontsize=8.8, color=INK, linespacing=1.1)
    for k, x in enumerate(np.linspace(84, 146, 6)):
        ax.add_patch(Rectangle((x - 2.5, 18), 5, 5, fc=TINT_YELLOW, ec=INK, lw=1.5))
        ax.plot([x - 1.2, x + 1.2], [23, 23], color=INK, lw=2)
    ax.text(115, 28, "elections every 5 years since   此后每 5 年一次选举", ha="center", fontsize=11, color=INK)
    ax.text(115, 12, "…but still “unevolved”\n……却依然“没怎么进化”", ha="center", fontsize=11, color=BLUE,
            linespacing=1.2)
    save(fig, OUT / "02_guyana.jpg")


# 3 ─ same seed, different soil
def img_seed():
    fig, ax = canvas()
    title(ax, "Same seed, different soil", "同样的种子，不同的土壤")
    for x0, good in ((10, False), (88, True)):
        ax.add_patch(Rectangle((x0, 14), 62, 16, fc=BROWN if good else TINT_ORANGE, ec=INK, lw=2))
        cx = x0 + 31
        if good:
            ax.plot([cx, cx], [30, 62], color=GREEN, lw=4)
            for dy, side in ((40, 1), (47, -1), (54, 1)):
                ax.add_patch(Ellipse((cx + side * 6, dy), 11, 4.5, angle=side * 25, fc=GREEN, ec=INK, lw=1.5))
            ax.add_patch(Circle((cx, 64), 3.5, fc=YELLOW, ec=INK, lw=1.5))
            ax.text(cx, 24, "institutions · security · trust", ha="center", fontsize=10, color="white")
            ax.text(cx, 18.5, "机构 · 保障 · 信任", ha="center", fontsize=10, color="white")
            ax.text(cx, 6, "stable democracy   稳定的民主", ha="center", fontsize=12, color=INK)
        else:
            xs = [cx, cx + 1, cx + 4, cx + 8]
            ys = [30, 37, 42, 44]
            ax.plot(xs, ys, color=BROWN, lw=3)
            ax.add_patch(Ellipse((cx + 10, 43), 6, 2.6, angle=-20, fc=ORANGE, ec=INK, lw=1.5))
            box(ax, cx - 22, 16, 44, 11.5, "white", INK, r=1, lw=1.2)
            ax.text(cx, 24, "weak institutions · little trust", ha="center", fontsize=10, color=INK)
            ax.text(cx, 18.5, "机构薄弱 · 信任不足", ha="center", fontsize=10, color=INK)
            ax.text(cx, 6, "conditions missing   缺失条件", ha="center", fontsize=12, color=INK)
        ax.add_patch(Ellipse((cx, 30.2), 3, 2, fc=INK))
    ax.text(41, 60, "“failure”?", ha="center", fontsize=16, color=PINK, weight="bold")
    ax.text(41, 54, "or a system working\nas its conditions allow\n还是制度在条件允许的\n范围内正常运转？",
            ha="center", va="top", fontsize=10, color=INK, linespacing=1.15)
    ax.text(80, 40, "democracy\n民主", ha="center", fontsize=10, color=MUTED)
    arrow(ax, (75, 35), (52, 31), color=MUTED, lw=1.8)
    arrow(ax, (85, 35), (114, 31), color=MUTED, lw=1.8)
    save(fig, OUT / "03_same_seed.jpg")


# 4 ─ state advertising and the independent paper
def img_ads():
    fig, ax = canvas()
    title(ax, "When the state is the biggest advertiser", "当国家是最大的广告主")
    # state building
    ax.add_patch(Polygon([(8, 52), (40, 52), (24, 62)], fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Rectangle((10, 30), 28, 22, fc="white", ec=INK, lw=2))
    for x in (14, 21, 28, 34):
        ax.add_patch(Rectangle((x - 1, 32), 2.4, 18, fc=BLUE))
    ax.add_patch(Rectangle((8, 27), 32, 3, fc=INK))
    ax.text(24, 21, "the state\n国家", ha="center", va="top", fontsize=12, color=INK)
    # step 1: ads flow
    arrow(ax, (44, 48), (66, 48), color=GREEN, lw=3)
    ax.text(55, 52, "ad money\n广告费", ha="center", fontsize=10, color=INK)
    # newspaper (open)
    box(ax, 68, 32, 26, 30, "white", INK, r=1)
    ax.text(81, 57.5, "THE PAPER", ha="center", fontsize=10, color=INK, weight="bold")
    for i in range(5):
        ax.plot([71, 91], [52 - i * 3.6, 52 - i * 3.6], color=INK, lw=1.2)
    box(ax, 71, 34, 20, 4, TINT_YELLOW, INK, r=0.5)
    ax.text(81, 36, "AD 广告", ha="center", va="center", fontsize=8.5, color=INK)
    ax.text(81, 26, "independent paper\n独立报纸", ha="center", va="top", fontsize=11, color=INK)
    # step 2: withdrawn
    arrow(ax, (98, 47), (116, 47), color=PINK, lw=3)
    ax.plot([104, 110], [44, 50], color=PINK, lw=3)
    ax.plot([104, 110], [50, 44], color=PINK, lw=3)
    ax.text(107, 53, "ads pulled\n撤回广告", ha="center", fontsize=10, color=INK)
    # closed paper
    box(ax, 120, 32, 30, 30, TINT_ORANGE, INK, r=1)
    ax.add_patch(Rectangle((122, 42), 26, 9, fc=PINK, ec=INK, lw=1.5, angle=0))
    ax.text(135, 46.5, "CLOSED", ha="center", va="center", fontsize=14, color="white", weight="bold")
    ax.text(135, 26, "closed after nearly\nfour decades\n近四十年后停刊", ha="center", va="top", fontsize=11,
            color=INK, linespacing=1.15)
    ax.text(80, 6, "People learn fast where the incentives lie.   人们很快就明白利益所在。", ha="center",
            fontsize=11.5, color=BLUE)
    save(fig, OUT / "04_state_ads.jpg")


# 5 ─ free but not fair: tilted field
def img_field():
    fig, ax = canvas()
    title(ax, "Free, but not always fair", "自由，但不总是公平")
    # tilted field
    ang = np.deg2rad(9)
    L = 120
    x0, y0 = 20, 22
    x1, y1 = x0 + L * np.cos(ang), y0 + L * np.sin(ang)
    ax.add_patch(Polygon([(x0, y0), (x1, y1), (x1, y1 - 6), (x0, y0 - 6)], fc=TINT_GREEN, ec=INK, lw=2))
    ax.add_patch(Polygon([(76.5, 14), (83.5, 14), (80, 25.8)], fc=INK))  # fulcrum-ish post
    ax.plot([x0, x1], [y0, y1], color=INK, lw=2)
    # incumbent on low side with money pile
    def pt(t):
        return x0 + t * np.cos(ang), y0 + t * np.sin(ang)
    px, py = pt(18)
    person(ax, px, py + 4.5, 1.3, TINT_PINK)
    ax.text(px, py + 18, "incumbent\n现任者", ha="center", fontsize=11, color=INK)
    for i in range(3):
        mx, my = pt(32 + i * 6)
        box(ax, mx - 2.6, my + 0.3, 5.2, 3 + i * 0, YELLOW, INK, r=0.4, lw=1.3)
        box(ax, mx - 2.6, my + 3.6, 5.2, 3, YELLOW, INK, r=0.4, lw=1.3)
    mx, my = pt(38)
    ax.text(mx + 2, my + 12, "cash handouts\n& big projects\n现金发放与大型工程", ha="center", fontsize=9.5, color=INK,
            linespacing=1.1)
    qx, qy = pt(100)
    person(ax, qx, qy + 4.5, 1.3, TINT_ORANGE)
    ax.text(qx, qy + 18, "challenger\n挑战者", ha="center", fontsize=11, color=INK)
    # checklist
    box(ax, 8, 50, 44, 18, TINT_YELLOW, INK, r=1.5)
    ax.text(12, 63, "✓ free  自由", fontsize=13, color=GREEN, va="center")
    ax.text(12, 55, "✗ fair  公平", fontsize=13, color=PINK, va="center")
    ax.text(30, 8, "billions spent days before an election", ha="center", fontsize=10.5, color=INK)
    ax.text(30, 3.5, "选举前几天花掉数十亿", ha="center", fontsize=10.5, color=MUTED)
    ax.text(118, 8, "limited controls on state resources", ha="center", fontsize=10.5, color=INK)
    ax.text(118, 3.5, "对国家资源使用的约束有限", ha="center", fontsize=10.5, color=MUTED)
    save(fig, OUT / "05_free_not_fair.jpg")


# 6 ─ the buffer
def img_buffer():
    fig, ax = canvas()
    title(ax, "Why a buffer matters", "为什么缓冲很重要")
    for x0, has in ((6, True), (84, False)):
        box(ax, x0, 8, 70, 62, "white", INK, r=2)
        cx = x0 + 35
        ax.text(cx, 65, "with a buffer  有缓冲" if has else "without a buffer  无缓冲", ha="center",
                fontsize=13, color=INK, weight="bold")
        # wealth and power circles
        ax.add_patch(Circle((x0 + 15, 50), 7, fc=YELLOW, ec=INK, lw=1.8))
        ax.text(x0 + 15, 50, "wealth\n财富", ha="center", va="center", fontsize=9, color=INK)
        ax.add_patch(Circle((x0 + 55, 50), 7, fc="white", ec=PINK, lw=4))
        ax.text(x0 + 55, 50, "power\n权力", ha="center", va="center", fontsize=9, color=INK)
        if has:
            ax.add_patch(Rectangle((cx - 2.5, 41), 5, 18, fc=BLUE, ec=INK, lw=1.5))
            ax.text(cx, 37.5, "public party funding · open records\n政党公共资助 · 档案公开", ha="center",
                    va="top", fontsize=8.6, color=INK, linespacing=1.15)
        else:
            arrow(ax, (x0 + 22.5, 51.5), (x0 + 47.5, 51.5), color=PINK, lw=3)
            arrow(ax, (x0 + 47.5, 48), (x0 + 22.5, 48), color=PINK, lw=3)
            ax.text(cx, 37.5, "money flows straight into influence\n金钱直接转化为影响力", ha="center",
                    va="top", fontsize=8.6, color=INK, linespacing=1.15)
        # loser's feeling
        box(ax, x0 + 6, 13, 58, 14, TINT_YELLOW if has else "white", INK if has else ORANGE, r=1.5, lw=2 if has else 4)
        ax.text(cx, 23, "losing an election feels…", ha="center", fontsize=9.5, color=INK)
        ax.text(cx, 16.5, "disappointing  令人失望" if has else "like survival  关乎生存", ha="center",
                fontsize=13, color=BLUE if has else INK, weight="bold")
    ax.text(41, 3, "e.g. Sweden, Norway, Finland   例如瑞典、挪威、芬兰", ha="center", fontsize=9.5, color=MUTED)
    save(fig, OUT / "06_buffer.jpg")


# 7 ─ imposed vs shaped
def img_shape():
    fig, ax = canvas()
    title(ax, "Perform it, or shape it?", "表演它，还是塑造它？")
    # left: sealed box delivered
    box(ax, 14, 36, 34, 24, BROWN, INK, r=1)
    ax.add_patch(Rectangle((14, 47.4), 34, 1.2, fc=YELLOW))
    ax.add_patch(Rectangle((30.4, 36), 1.2, 24, fc=YELLOW))
    box(ax, 18, 51, 26, 6, "white", INK, r=0.6, lw=1.3)
    ax.text(31, 54, "DEMOCRACY 民主", ha="center", va="center", fontsize=9.5, color=INK)
    arrow(ax, (31, 17.5), (31, 15), color=INK, lw=2)
    ax.text(31, 30, "democracy as a\nfinished product\n作为“成品”的民主", ha="center", va="top", fontsize=10.5,
            color=INK, linespacing=1.15)
    arrow(ax, (31, 72), (31, 62), color=INK)
    ax.text(40, 69, "imposed 强加", fontsize=10, color=INK)
    ax.add_patch(Circle((31, 10), 4.5, fc=PINK, ec=INK, lw=1.8))
    ax.text(31, 10, "✗", ha="center", va="center", fontsize=14, color="white")
    ax.text(39, 10, "rejected  被拒绝", va="center", fontsize=11, color=INK)
    ax.plot([68, 68], [8, 72], color=INK, lw=1.5, ls=(0, (3, 3)))
    # right: cycle
    cx, cy, R = 114, 40, 20
    steps = [("question\n质疑", 90, TINT_YELLOW), ("experiment\n实验", 330, TINT_YELLOW),
             ("refine\n完善", 210, TINT_YELLOW)]
    for i, (lab, a, c) in enumerate(steps):
        x, y = cx + R * np.cos(np.deg2rad(a)), cy + R * np.sin(np.deg2rad(a))
        ax.add_patch(Circle((x, y), 8, fc=c, ec=INK, lw=1.8))
        ax.text(x, y, lab, ha="center", va="center", fontsize=10, color=INK, linespacing=1.1)
    for a0, a1 in ((70, -10), (310, 230), (190, 110)):
        p = (cx + R * np.cos(np.deg2rad(a0)), cy + R * np.sin(np.deg2rad(a0)))
        q = (cx + R * np.cos(np.deg2rad(a1)), cy + R * np.sin(np.deg2rad(a1)))
        arrow(ax, p, q, color=BLUE, lw=2.2, rad=-0.35)
    person(ax, cx - 4, cy - 4, 0.9, TINT_PINK)
    person(ax, cx + 4, cy - 4, 0.9, TINT_ORANGE)
    ax.text(cx, 7, "shaped by the people it serves\n由它所服务的人民来塑造", ha="center", fontsize=11, color=INK,
            linespacing=1.2)
    save(fig, OUT / "07_shape_it.jpg")


# 8 ─ hope: idea shared despite the pulled venue
def img_hope():
    fig, ax = canvas()
    title(ax, "What gives her hope", "是什么给了她希望")
    # pulled venue
    box(ax, 8, 34, 34, 30, "white", INK, r=1)
    ax.add_patch(Polygon([(8, 64), (42, 64), (25, 72)], fc=TINT_ORANGE, ec=INK, lw=2))
    ax.text(25, 59, "VENUE  场地", ha="center", va="center", fontsize=12, color=INK)
    ax.plot([11, 39], [36, 54], color=PINK, lw=4)
    ax.text(25, 27, "TEDx venue pulled\none week before\n活动前一周场地被撤", ha="center", va="top",
            fontsize=10, color=INK, linespacing=1.15)
    # screen
    box(ax, 62, 40, 40, 26, INK, INK, r=1.5)
    box(ax, 64.5, 42.5, 35, 21, TINT_YELLOW, TINT_YELLOW, r=1)
    person(ax, 82, 48, 1.1, TINT_PINK)
    ax.add_patch(Rectangle((79, 33), 6, 7, fc=INK))
    ax.text(82, 27, "her idea still shared\n想法仍得以分享", ha="center", va="top", fontsize=10, color=INK,
            linespacing=1.15)
    arrow(ax, (45, 50), (60, 52), color=BLUE)
    # audience
    for i in range(5):
        for j in range(2):
            person(ax, 116 + i * 8 + (j % 2) * 4, 54 - j * 14, 0.8, TINT_PINK if (i + j) % 2 else TINT_ORANGE)
    ax.text(136, 27, "people in the room\nand online\n现场与线上的观众", ha="center", va="top", fontsize=10,
            color=INK, linespacing=1.15)
    arrow(ax, (103, 52), (112, 52), color=BLUE)
    ax.text(80, 7, "“It's in good hands.”   “民主在可靠的人手中。”", ha="center", fontsize=13, color=BLUE)
    save(fig, OUT / "08_hope.jpg")


if __name__ == "__main__":
    # optional: python make_images.py <out_dir> 3 5  -> only draw figures 3 and 5
    _only = {int(a) for a in sys.argv[2:]}
    for _i, _f in enumerate([img_cover, img_guyana, img_seed, img_ads, img_field, img_buffer, img_shape, img_hope], 1):
        if not _only or _i in _only:
            _f()
