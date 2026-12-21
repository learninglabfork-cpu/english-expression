"""Risograph illustrations for 'Ethereum's cofounder on the future of crypto and AI'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def person(ax, cx, cy, s=1.0, color=TINT_PINK):
    ax.add_patch(Circle((cx, cy + 3.2 * s), 2.4 * s, fc=color, ec=INK, lw=1.8))
    ax.add_patch(Wedge((cx, cy - 1.5 * s), 3.6 * s, 0, 180, fc=color, ec=INK, lw=1.8))


def bot(ax, cx, cy, s=1.0):
    ax.add_patch(FancyBboxPatch((cx - 2.2 * s, cy - 1.8 * s), 4.4 * s, 3.6 * s,
                                boxstyle=f"round,pad=0,rounding_size={0.8*s}", fc=YELLOW, ec=INK, lw=1.6))
    ax.add_patch(Circle((cx - 0.9 * s, cy + 0.3 * s), 0.45 * s, fc=INK))
    ax.add_patch(Circle((cx + 0.9 * s, cy + 0.3 * s), 0.45 * s, fc=INK))
    ax.plot([cx, cx], [cy + 1.8 * s, cy + 2.8 * s], color=INK, lw=1.6)
    ax.add_patch(Circle((cx, cy + 3.0 * s), 0.5 * s, fc=PINK, ec=INK, lw=1))


# 1: cover
def img_cover():
    fig, ax = canvas()
    title(ax, "Cooperation without domination", "没有支配的合作")
    # left: hub
    box(ax, 6, 8, 64, 62, "white", INK, lw=1.5)
    hub = (38, 43)
    pts = [(38 + 22 * np.cos(a), 43 + 17 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 9)[:-1]]
    for p in pts:
        ax.plot([hub[0], p[0]], [hub[1], p[1]], color=INK, lw=1.8)
    for p in pts:
        person(ax, p[0], p[1] - 1, 0.75)
    ax.add_patch(Circle(hub, 5.5, fc=PINK, ec=INK, lw=2))
    ax.text(38, 12, "one choke point controls all\n一个卡点控制一切", ha="center", fontsize=12, color=INK)
    # right: mesh
    box(ax, 90, 8, 64, 62, TINT_YELLOW, INK, lw=1.5)
    rng = np.random.default_rng(3)
    mpts = [(100, 58), (116, 62), (134, 60), (146, 50), (104, 42), (122, 46), (140, 36), (110, 28), (128, 26)]
    edges = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (4, 5), (5, 2), (5, 6), (3, 6), (4, 7), (5, 7), (7, 8), (8, 6), (5, 8)]
    for a, b in edges:
        ax.plot([mpts[a][0], mpts[b][0]], [mpts[a][1], mpts[b][1]], color=BLUE, lw=2)
    for i, p in enumerate(mpts):
        person(ax, p[0], p[1] - 1, 0.75, TINT_PINK if i % 2 else TINT_ORANGE)
    for i in (1, 6, 7):
        bot(ax, mpts[i][0] + 4.5, mpts[i][1] + 2.5, 0.55)
    ax.text(122, 14, "people + AI helpers, no one in charge\n人 + AI 助手，无人独揽大权", ha="center", fontsize=12, color=INK)
    arrow(ax, (72, 40), (88, 40), INK, lw=3)
    save(fig, OUT / "01_cooperation_without_domination.jpg")


# 2: scaling trust
def img_scaling():
    fig, ax = canvas()
    title(ax, "Coordinating at scale", "大规模协作")
    # small group
    box(ax, 6, 14, 40, 52, TINT_YELLOW, INK, lw=1.5)
    for (x, y) in [(18, 46), (32, 46), (18, 30), (32, 30)]:
        person(ax, x, y, 1.0)
    ax.text(26, 20, "small groups: trust\n小团体：靠信任", ha="center", fontsize=12, color=INK)
    arrow(ax, (48, 40), (58, 40))
    # abstractions
    labels = [("money", "货币", GREEN), ("government", "政府", BLUE), ("big companies", "大公司", ORANGE)]
    for i, (en, zh, c) in enumerate(labels):
        y = 54 - i * 16
        box(ax, 60, y, 42, 12, c, INK, lw=1.5)
        ax.text(81, y + 6, f"{en}  {zh}", ha="center", va="center", fontsize=13, color="white", weight="bold")
    ax.text(81, 15, "strangers can cooperate\n陌生人也能合作", ha="center", fontsize=12, color=INK)
    arrow(ax, (104, 40), (114, 40))
    # power
    box(ax, 116, 14, 40, 52, "white", INK, lw=1.5)
    ax.add_patch(Polygon([(136, 60), (124, 30), (148, 30)], fc=TINT_PINK, ec=INK, lw=1.5))
    person(ax, 136, 52, 0.9, PINK)
    for x in (126, 132, 140, 146):
        person(ax, x, 26, 0.7, TINT_ORANGE)
    ax.text(136, 15, "…but power concentrates\n……但权力也随之集中", ha="center", fontsize=12, color=INK)
    save(fig, OUT / "02_scaling_trust.jpg")


# 3: no single point of failure
def img_nodes():
    fig, ax = canvas()
    title(ax, "No single point of failure", "没有单点故障")
    rng = np.random.default_rng(7)
    pts = [(20 + 13 * (i % 10) + rng.uniform(-3, 3), 18 + 13 * (i // 10) + rng.uniform(-3, 3)) for i in range(30)]
    pts = [p for p in pts if p[0] < 140]
    for i, p in enumerate(pts):
        for j, q in enumerate(pts):
            if i < j and np.hypot(p[0] - q[0], p[1] - q[1]) < 17:
                ax.plot([p[0], q[0]], [p[1], q[1]], color=BLUE, lw=1.5)
    gone = 14
    for i, p in enumerate(pts):
        if i == gone:
            continue
        ax.add_patch(Circle(p, 2.2, fc=TINT_GREEN, ec=INK, lw=1.4))
    g = pts[gone]
    ax.add_patch(Circle(g, 4.0, fc="white", ec=PINK, lw=3))
    ax.plot([g[0] - 3, g[0] + 3], [g[1] - 3, g[1] + 3], color=PINK, lw=3.5)
    ax.plot([g[0] - 3, g[0] + 3], [g[1] + 3, g[1] - 3], color=PINK, lw=3.5)
    box(ax, 108, 54, 48, 15, TINT_YELLOW, INK, lw=1.5)
    ax.text(132, 61.5, "remove any node, even the\nEthereum Foundation\n去掉任一节点，哪怕是以太坊基金会", ha="center", va="center", fontsize=11.5, color=INK)
    arrow(ax, (110, 56), (g[0] + 5, g[1] + 3), PINK, rad=0.2)
    ax.text(80, 6, "→ the network keeps running   网络照常运转", ha="center", fontsize=14, color=INK)
    save(fig, OUT / "03_no_single_point.jpg")


# 4: rock + organism
def img_rock():
    fig, ax = canvas()
    title(ax, "The hard rock and the living organism", "坚硬的磐石与鲜活的有机体")
    # rock (base layer)
    ax.add_patch(Polygon([(8, 10), (152, 10), (146, 28), (120, 34), (60, 33), (18, 27)], fc=BROWN, ec=INK, lw=2))
    ax.text(80, 20, "PROTOCOL: stable rules, anyone can join (censorship resistance)\n协议：规则稳定，人人可参与（抗审查）",
            ha="center", va="center", fontsize=12, color="white", weight="bold")
    # organism: community of people with plants
    for i, x in enumerate(range(26, 140, 14)):
        person(ax, x, 42 + (i % 2) * 6, 1.1, [TINT_PINK, TINT_ORANGE, TINT_GREEN][i % 3])
    for x in (10, 151):
        ax.plot([x, x], [33, 52], color=GREEN, lw=3)
        ax.add_patch(Ellipse((x - 3, 47), 6, 3, fc=GREEN))
        ax.add_patch(Ellipse((x + 3, 52), 6, 3, fc=GREEN))
    box(ax, 30, 56, 100, 11, TINT_YELLOW, INK, lw=1.5)
    ax.text(80, 61.5, "COMMUNITY: welcomes people, excites them, takes responsibility\n社区：欢迎新人、激发热情、承担责任",
            ha="center", va="center", fontsize=11.5, color=INK)
    save(fig, OUT / "04_rock_and_organism.jpg")


# 5: AI shadow in a crypto box
def img_shadow():
    fig, ax = canvas()
    title(ax, "An AI shadow in a cryptographic box", "密码学黑箱中的“AI 影子”")
    # voter
    person(ax, 18, 38, 2.0, TINT_ORANGE)
    ax.text(18, 18, "you (voter)\n你（选民）", ha="center", fontsize=12, color=INK)
    # box
    box(ax, 50, 14, 62, 54, INK, INK, r=3)
    ax.text(81, 63, "cryptographic box  密码学黑箱", ha="center", fontsize=12, color="white")
    # secret docs
    for i in range(3):
        box(ax, 56 + i * 3, 36 - i * 3, 14, 18, "white", INK, r=1, lw=1.2)
    ax.text(69, 39, "SECRET\n机密", ha="center", va="center", fontsize=12, color=PINK, weight="bold")
    # shadow figure
    person(ax, 96, 36, 1.8, BLUE)
    bot(ax, 96, 52, 0.9)
    ax.text(96, 21, "your AI shadow\n你的 AI 影子", ha="center", fontsize=11, color="white")
    arrow(ax, (76, 42), (88, 40), YELLOW)
    # outputs
    arrow(ax, (113, 40), (126, 40), INK, lw=3)
    box(ax, 128, 30, 28, 20, TINT_YELLOW, INK, lw=1.5)
    ax.text(142, 40, "only the\noutput\n只出结果", ha="center", va="center", fontsize=12, color=INK)
    arrow(ax, (30, 46), (49, 46), INK, rad=-0.2)
    ax.text(38, 54, "your values\n你的价值观", ha="center", fontsize=10.5, color=BLUE)
    ax.text(80, 5, "secrets stay secret, no central choke point   机密不外泄，也无需中心化卡点",
            ha="center", fontsize=12, color=INK)
    save(fig, OUT / "05_ai_shadow.jpg")


# 6: two extremes
def img_extremes():
    fig, ax = canvas()
    title(ax, "Two extremes of automation", "自动化的两个极端")
    # good
    box(ax, 6, 10, 70, 60, TINT_YELLOW, INK, lw=1.5)
    ax.text(41, 63, "GOOD  好", ha="center", fontsize=16, color=GREEN, weight="bold")
    ax.barh([46, 32], [60, 1.2], left=10, height=8, color=[BLUE, GREEN])
    ax.text(40, 46, "5 hours searching  搜索 5 小时", ha="center", va="center", fontsize=11, color="white")
    ax.text(13, 32, "5 seconds with AI  用 AI 只需 5 秒（细条）", ha="left", va="center", fontsize=11, color=INK)
    ax.text(41, 16, "same quality information\n信息质量相同", ha="center", fontsize=12, color=INK)
    # bad
    box(ax, 84, 10, 70, 60, "white", INK, lw=1.5)
    ax.text(119, 63, "BAD  坏", ha="center", fontsize=16, color=PINK, weight="bold")
    person(ax, 96, 44, 2.0, TINT_PINK)
    arrow(ax, (104, 44), (112, 44))
    box(ax, 113, 38, 12, 14, "white", INK, r=1, lw=1.2)
    for k in range(5):
        ax.plot([115, 123], [49 - k * 2.2, 49 - k * 2.2], color=INK, lw=1)
    ax.text(119, 34, "10,000 tokens\n一万个词元", ha="center", va="top", fontsize=10, color=INK)
    arrow(ax, (126, 44), (132, 44))
    for r in range(3):
        for c in range(3):
            bot(ax, 137 + c * 6, 52 - r * 7, 0.65)
    ax.text(143, 30, "votes for\neveryone\n代所有人投票", ha="center", va="top", fontsize=10, color=INK)
    ax.text(119, 13, "no agency, fragile  没有能动性，且脆弱", ha="center", fontsize=11.5, color=PINK)
    ax.text(80, 3, "aim for AI + human   目标：AI + 人", ha="center", fontsize=13, color=INK)
    save(fig, OUT / "06_two_extremes.jpg")


# 7: chess timeline
def img_chess():
    fig, ax = canvas()
    title(ax, "Chess: when AI plus human was strongest", "国际象棋：“AI 加人”最强的年代")
    x0, x1, y = 12, 150, 34
    def X(yr):
        return x0 + (yr - 1965) / (2025 - 1965) * (x1 - x0)
    ax.add_patch(Rectangle((X(1997), y - 3), X(2017) - X(1997), 6, fc=YELLOW, ec=INK, lw=1.5))
    ax.plot([x0, x1], [y, y], color=INK, lw=3)
    for yr in range(1970, 2030, 10):
        ax.plot([X(yr), X(yr)], [y - 1.5, y + 1.5], color=INK, lw=2)
        ax.text(X(yr), y - 6, str(yr), ha="center", fontsize=11, color=INK)
    events = [(1975, "1970s: AI ≈ average player\n70 年代：AI ≈ 普通棋手", BLUE, 58),
              (1997, "late 1990s: AI > best human\n90 年代末：AI > 最强人类", ORANGE, 58),
              (2017, "2017: AI > AI + human\n2017 年：AI > “AI 加人”", PINK, 58)]
    for yr, txt, c, ty in events:
        ax.plot([X(yr), X(yr)], [y + 3, ty - 4], color=c, lw=2.5)
        ax.add_patch(Circle((X(yr), y), 2, fc=c, ec=INK, lw=1.5))
        ax.text(X(yr), ty, txt, ha="center", va="center", fontsize=11, color=INK)
    ax.text((X(1997) + X(2017)) / 2, 19, "≈ 20 years: AI + human beats AI alone\n约 20 年：“AI 加人”胜过单独的 AI",
            ha="center", va="center", fontsize=12.5, color=INK)
    # pieces
    for k, cx in enumerate((X(2007) - 6, X(2007) + 6)):
        if k == 0:
            person(ax, cx, 44, 1.0, TINT_PINK)
        else:
            bot(ax, cx, 43, 0.9)
    ax.text(X(2007), 43, "+", ha="center", va="center", fontsize=18, color=INK)
    ax.text(80, 5, "goal: repeat this for as many tasks as possible   目标：在尽可能多的任务上复制这一局面",
            ha="center", fontsize=12, color=BLUE)
    save(fig, OUT / "07_chess_timeline.jpg")


# Optional argv[2]: only draw figures whose function name contains it (saves memory).
ONLY = sys.argv[2] if len(sys.argv) > 2 else ""
for f in (img_cover, img_scaling, img_nodes, img_rock, img_shadow, img_extremes, img_chess):
    if ONLY in f.__name__:
        f()
