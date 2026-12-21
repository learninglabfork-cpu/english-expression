import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
"""Illustrations for Li Hongyi, 'Why government is slow — and how to fix it'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")


def person(ax, cx, cy, s=1.0, color=TINT_PINK, ec=INK):
    """Tiny figure: head + rounded body."""
    ax.add_patch(Circle((cx, cy + 3.2 * s), 1.6 * s, fc=color, ec=ec, lw=1.5))
    ax.add_patch(FancyBboxPatch((cx - 2 * s, cy - 1.5 * s), 4 * s, 3.4 * s,
                                boxstyle=f"round,pad=0,rounding_size={1.2*s}", fc=color, ec=ec, lw=1.5))


def team(ax, cx, cy, color, s=1.0):
    for dx, dy in [(-2.6, 0), (2.6, 0), (0, -2.0)]:
        person(ax, cx + dx * s, cy + dy * s, 0.75 * s, color)


# 1 ─ cover: top-down pyramid vs bottom-up network
def img_cover():
    fig, ax = canvas()
    title(ax, "Why government is slow — and how to fix it", "政府为什么这么慢——又该如何改变")
    # left: pyramid
    box(ax, 4, 6, 72, 64, "white", PINK, lw=3)
    ax.text(40, 64, "Command & control · 指挥与控制", ha="center", va="center", fontsize=13, color=PINK)
    person(ax, 40, 52, 1.4, YELLOW)
    ax.text(49, 54, "decides\n决策", ha="left", va="center", fontsize=10.5, color=INK, linespacing=1.2)
    for y, n in [(40, 3), (31, 5), (22, 7)]:
        for k in range(n):
            person(ax, 40 + (k - (n - 1) / 2) * 8, y, 0.9, TINT_PINK)
    for x in (32, 48):
        arrow(ax, (40 + (x - 40) * 0.2, 48.5), (x, 46), INK, lw=1.8)
    ax.text(40, 11, "a few decide, everyone executes\n少数人决策，所有人执行",
            ha="center", va="center", fontsize=12, color=INK, linespacing=1.4)
    # right: many small teams
    box(ax, 84, 6, 72, 64, "white", GREEN, lw=3)
    ax.text(120, 64, "Bottom up · 自下而上", ha="center", va="center", fontsize=13, color=GREEN)
    spots = [(96, 50), (120, 52), (144, 50), (102, 36), (126, 37), (146, 34)]
    for i, (x, y) in enumerate(spots):
        team(ax, x, y, [TINT_GREEN, TINT_YELLOW, TINT_ORANGE][i % 3], 1.0)
        ax.add_patch(Circle((x + 5.5, y + 4.5), 1.8, fc=YELLOW, ec=INK, lw=1.2))
    ax.text(120, 11, "small teams find & solve problems\n小团队自己发现并解决问题",
            ha="center", va="center", fontsize=12, color=INK, linespacing=1.4)
    arrow(ax, (77, 38), (83, 38), INK, lw=3)
    save(fig, OUT / "01_top_down_bottom_up.jpg")


# 2 ─ yearly cycle
def img_cycle():
    fig, ax = canvas()
    title(ax, "One year of the experimental team", "实验团队的一年")
    months = "JFMAMJJASOND"
    x0, w = 10, 11.6
    for i, m in enumerate(months):
        fc = YELLOW if i == 0 else "white"
        box(ax, x0 + i * w, 46, w - 1.2, 12, fc, INK if i == 0 else GREEN, lw=2, r=1.2)
        ax.text(x0 + i * w + (w - 1.2) / 2, 52, m, ha="center", va="center", fontsize=14, color=INK)
    ax.text(x0 + 5.2, 64, "January · 一月", ha="center", fontsize=12, color=INK)
    ax.text(x0 + w + 5.5 * w, 64, "February – December · 二月至十二月", ha="center", fontsize=12, color=INK)
    cards = [
        (10, "Field trips\n实地考察", "schools, hospitals,\nsocial workers\n学校、医院、社工", ORANGE),
        (48, "Prototype\n做原型", "noncritical work\nput aside\n非关键工作先放一边", PINK),
        (86, "Pick the best\n挑出最好的", "most promising\nprojects\n最有前景的项目", BLUE),
        (124, "Launch\n上线", "build it for real\nover the year\n用一年时间做成", GREEN),
    ]
    for x, head, sub, col in cards:
        box(ax, x, 6, 30, 34, "white", col, lw=3)
        ax.text(x + 15, 31, head, ha="center", va="center", fontsize=12.5, color=col, linespacing=1.3)
        ax.text(x + 15, 24.5, "January · 一月" if x < 80 else ("end of Jan · 一月底" if x < 120 else "Feb–Dec · 二至十二月"),
                ha="center", va="center", fontsize=9.5, color=BLUE)
        ax.text(x + 15, 14, sub, ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.35)
    for x in (40.5, 78.5, 116.5):
        arrow(ax, (x, 23), (x + 7, 23), INK, lw=2.5)
    save(fig, OUT / "02_yearly_cycle.jpg")


# 3 ─ intellectual traffic jam
def img_jam():
    fig, ax = canvas()
    title(ax, "An intellectual traffic jam", "一场“智力交通堵塞”")
    # funnel roads converging to a center
    cx, cy = 128, 40
    ax.add_patch(Circle((cx, cy), 14, fc="white", ec=INK, lw=2.5))
    person(ax, cx - 4, cy - 1, 1.3, TINT_PINK)
    person(ax, cx + 4, cy - 1, 1.3, TINT_PINK)
    ax.text(cx, cy + 9, "decision-makers\n决策者", ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.2)
    ax.text(cx, cy - 19, "overloaded · 不堪重负", ha="center", va="center", fontsize=10.5, color=PINK)
    lanes = [64, 50, 36, 22]
    cols = [BLUE, ORANGE, GREEN, PINK]
    for y, c in zip(lanes, cols):
        ax.plot([8, 110], [y, cy + (y - 41) * 0.25], color=INK, lw=1.5)
        for k in range(6):
            x = 12 + k * 15
            yy = y + (cy + (y - 41) * 0.25 - y) * (x - 8) / 102
            ax.add_patch(Circle((x, yy + 2.6), 2.4, fc=YELLOW, ec=INK, lw=1.3))
            ax.add_patch(Rectangle((x - 0.9, yy - 0.2), 1.8, 1.6, fc="white", ec=INK, lw=1))
    ax.text(55, 70.5, "ideas wait for attention · 想法排队等待关注", ha="center", fontsize=12.5, color=INK)
    ax.text(80, 5, "Billion-dollar projects get pushed through — and you’re asked for your birthday again.\n"
                   "数十亿美元的工程被推了过去——你却还得再报一遍生日。",
            ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.4)
    save(fig, OUT / "03_traffic_jam.jpg")


# 4 ─ intellectual surface area
def img_surface():
    fig, ax = canvas()
    title(ax, "More intellectual surface area", "扩大“智力表面积”")
    box(ax, 4, 12, 72, 58, "white", PINK, lw=3)
    box(ax, 84, 12, 72, 58, "white", GREEN, lw=3)
    ax.text(40, 64, "One center · 一个中心", ha="center", fontsize=13, color=PINK)
    ax.text(120, 64, "Many small teams · 众多小团队", ha="center", fontsize=13, color=GREEN)
    ax.add_patch(Circle((40, 38), 16, fc="white", ec=PINK, lw=3.5))
    ax.text(40, 38, "attention\n注意力", ha="center", va="center", fontsize=12, color=INK)
    for k, (x, y) in enumerate([(12, 58), (68, 58), (12, 18), (68, 18), (40, 18)]):
        ax.text(x, y, "?", ha="center", va="center", fontsize=18, color=PINK)
    ax.text(40, 58.5, "problems wait outside · 问题在外面等着", ha="center", va="center", fontsize=9.5, color=PINK)
    import itertools
    pts = [(96, 52), (110, 54), (124, 52), (140, 54), (98, 38), (114, 38), (130, 40), (145, 38),
           (104, 24), (122, 24), (140, 24)]
    for x, y in pts:
        ax.add_patch(Circle((x, y), 5.2, fc="white", ec=GREEN, lw=2.5))
        ax.text(x, y, "✓", ha="center", va="center", fontsize=15, color=INK)
    ax.text(40, 4.5, "small perimeter: few problems touched\n周长小：接触到的问题少", ha="center",
            va="bottom", fontsize=11, color=INK, linespacing=1.3)
    ax.text(120, 4.5, "large perimeter: problems seen & solved\n周长大：更多问题被看见、被解决", ha="center",
            va="bottom", fontsize=11, color=INK, linespacing=1.3)
    save(fig, OUT / "04_surface_area.jpg")


# 5 ─ three projects
def img_projects():
    fig, ax = canvas()
    title(ax, "Small problems, real fixes", "小问题，真解决")
    cards = [
        ("Fire stations", "消防站", "paper logbook → phone app\n纸质记录本 → 手机应用",
         "thousands of man-hours\nsaved every month\n每月节省数千工时", ORANGE),
        ("Social workers", "社会工作者", "1 h meeting + 1 h typing\n面谈1小时 + 打字1小时",
         "tool drafts usable\ncase reports\n工具自动生成个案报告", BLUE),
        ("Emergency room", "急诊室", "smart queue management\n智能排队管理",
         "wait times\n−20%\n等候时间缩短 20%", GREEN),
    ]
    for i, (en, zh, mid, res, col) in enumerate(cards):
        x = 6 + i * 51
        box(ax, x, 6, 46, 64, "white", col, lw=3)
        box(ax, x, 60, 46, 10, col, r=2.5)
        ax.text(x + 23, 65, f"{en} · {zh}", ha="center", va="center", fontsize=13, color="white")
        ax.text(x + 23, 47, mid, ha="center", va="center", fontsize=11, color=INK, linespacing=1.4)
        box(ax, x + 4, 10, 38, 24, TINT_YELLOW, INK, lw=1.5)
        ax.text(x + 23, 22, res, ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.35)
    save(fig, OUT / "05_three_projects.jpg")


# 6 ─ years vs six months
def img_six_months():
    fig, ax = canvas()
    title(ax, "40+ projects, each in six months", "40 多个项目，每个六个月上线")
    box(ax, 6, 8, 70, 62, "white", PINK, lw=3)
    box(ax, 84, 8, 70, 62, "white", GREEN, lw=3)
    ax.text(41, 63, "Similar government projects · 同类政府项目", ha="center", fontsize=12, color=PINK)
    ax.text(119, 63, "The experimental teams · 实验团队", ha="center", fontsize=12, color=GREEN)
    # left: big crowd, long calendar
    for r in range(3):
        for c in range(8):
            person(ax, 14 + c * 7.6, 46 - r * 8, 0.7, TINT_PINK)
    ax.text(41, 18, "years · 数年\ntens of millions of dollars · 数千万美元",
            ha="center", va="center", fontsize=12, color=INK, linespacing=1.5)
    # right: 5 people, 6 months
    for c in range(5):
        person(ax, 103 + c * 8, 44, 1.1, TINT_GREEN)
    for m in range(6):
        box(ax, 98 + m * 7, 28, 6, 6, YELLOW, INK, lw=1.2, r=0.8)
    ax.text(119, 18, "5 people · 5 个人\n6 months · 6 个月", ha="center", va="center",
            fontsize=12, color=INK, linespacing=1.5)
    save(fig, OUT / "06_six_months.jpg")


# 7 ─ public ideas
def img_public():
    fig, ax = canvas()
    title(ax, "Hundreds of ideas from citizens", "公众提出了数百个点子")
    # beach cleanup
    box(ax, 6, 10, 46, 58, "white", BLUE, lw=3)
    import numpy as np
    t = np.linspace(10, 48, 200)
    ax.plot(t, 46 + 2 * np.sin(t / 2), color=BLUE, lw=3)
    ax.add_patch(Rectangle((10, 34), 38, 9, fc=TINT_YELLOW, ec="none"))
    ax.add_patch(Circle((40, 58), 4, fc=YELLOW, ec=INK, lw=1.5))
    ax.text(29, 24, "ML predicts the best time\nfor beach cleanups\n机器学习预测\n清理海滩的最佳时间",
            ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    # seniors
    box(ax, 57, 10, 46, 58, "white", ORANGE, lw=3)
    for x in (68, 92):
        person(ax, x, 49, 1.5, TINT_ORANGE)
    ax.plot([72, 88], [52, 52], color=ORANGE, lw=2.5, ls=(0, (2, 2)))
    ax.add_patch(Circle((80, 58), 3, fc=PINK, ec=INK, lw=1.2))
    ax.text(80, 24, "tools to keep seniors\nconnected to community\n帮助老年人\n与社区保持联系",
            ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    # wildlife audio
    box(ax, 108, 10, 46, 58, "white", GREEN, lw=3)
    xs = np.arange(114, 150, 1.6)
    hs = 3 + 6 * np.abs(np.sin(xs / 3)) * (xs % 5 > 1)
    for x, h in zip(xs, hs):
        ax.plot([x, x], [50 - h / 2, 50 + h / 2], color=GREEN, lw=2.2)
    ax.text(131, 60, "♪ AI screens audio", ha="center", fontsize=10, color=INK)
    ax.text(131, 24, "AI tracks wildlife\nfrom audio recordings\n用 AI 筛查录音\n追踪野生动物种群",
            ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    ax.text(80, 3.5, "for a tiny fraction of one government project’s cost · 只花一个政府项目成本的一小部分",
            ha="center", va="center", fontsize=11, color=INK)
    save(fig, OUT / "07_public_ideas.jpg")


if __name__ == "__main__":
    img_cover(); img_cycle(); img_jam(); img_surface(); img_projects(); img_six_months(); img_public()
