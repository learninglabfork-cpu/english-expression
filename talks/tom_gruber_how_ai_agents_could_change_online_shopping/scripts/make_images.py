import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Illustrations for Tom Gruber, 'How AI agents could change online shopping'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""

plt.rcParams["text.parse_math"] = False  # "$" in prices is plain text

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)


def person(ax, cx, cy, s=1.0, color=TINT_ORANGE):
    """Simple front-facing person: head + shoulders. (cx, cy) = centre of head."""
    ax.add_patch(Wedge((cx, cy - 12 * s), 9 * s, 0, 180, fc=color, ec=INK, lw=2))
    ax.add_patch(Circle((cx, cy), 5.5 * s, fc=color, ec=INK, lw=2))
    for dx in (-2, 2):
        ax.add_patch(Circle((cx + dx * s, cy + 0.8 * s), 0.7 * s, fc=INK))
    ax.plot([cx - 1.6 * s, cx, cx + 1.6 * s], [cy - 2.2 * s, cy - 2.9 * s, cy - 2.2 * s], color=INK, lw=1.6)


def robot(ax, cx, cy, s=1.0, color=BLUE, face="white"):
    """A friendly agent: rounded head with antenna. (cx, cy) = centre of head."""
    ax.plot([cx, cx], [cy + 5 * s, cy + 8.5 * s], color=INK, lw=2)
    ax.add_patch(Circle((cx, cy + 9 * s), 1.4 * s, fc=YELLOW, ec=INK, lw=1.5))
    box(ax, cx - 7 * s, cy - 5 * s, 14 * s, 10 * s, color, INK, r=2.5 * s, lw=2)
    box(ax, cx - 5 * s, cy - 3 * s, 10 * s, 6 * s, face, INK, r=1.5 * s, lw=1.5)
    for dx in (-2.2, 2.2):
        ax.add_patch(Circle((cx + dx * s, cy + 0.5 * s), 0.9 * s, fc=INK))
    ax.plot([cx - 1.5 * s, cx + 1.5 * s], [cy - 1.6 * s, cy - 1.6 * s], color=INK, lw=1.5)


def shop(ax, cx, cy, s=1.0, color=GREEN):
    """Small storefront with an awning. (cx, cy) = bottom centre."""
    box(ax, cx - 7 * s, cy, 14 * s, 10 * s, "white", INK, r=0.5, lw=2)
    ax.add_patch(Polygon([(cx - 8.5 * s, cy + 10 * s), (cx + 8.5 * s, cy + 10 * s),
                          (cx + 7 * s, cy + 14 * s), (cx - 7 * s, cy + 14 * s)], fc=color, ec=INK, lw=2))
    ax.add_patch(Rectangle((cx - 2 * s, cy), 4 * s, 6 * s, fc=color, ec=INK, lw=1.5))


def ebike(ax, cx, cy, s=1.0, color=ORANGE):
    """Side-view e-bike. (cx, cy) = centre between the wheels."""
    r = 4.2 * s
    for dx in (-7, 7):
        ax.add_patch(Circle((cx + dx * s, cy), r, fc="none", ec=INK, lw=2))
        ax.add_patch(Circle((cx + dx * s, cy), 0.6 * s, fc=INK))
    pts = [(cx - 7 * s, cy), (cx - 1 * s, cy + 7 * s), (cx + 5 * s, cy + 7 * s), (cx + 7 * s, cy),
           (cx + 5 * s, cy + 7 * s), (cx, cy), (cx - 7 * s, cy)]
    ax.plot(*zip(*pts), color=color, lw=3)
    ax.plot([cx - 1 * s, cx - 2 * s], [cy + 7 * s, cy + 9.5 * s], color=INK, lw=2.5)
    ax.plot([cx - 3.5 * s, cx - 0.5 * s], [cy + 9.5 * s, cy + 9.5 * s], color=INK, lw=3)
    ax.plot([cx + 5 * s, cx + 4 * s, cx + 6.5 * s], [cy + 7 * s, cy + 10 * s, cy + 10 * s], color=INK, lw=2.5)
    box(ax, cx - 1 * s, cy + 2.5 * s, 4.5 * s, 2.4 * s, YELLOW, INK, r=0.5 * s, lw=1.5)  # battery


def card(ax, x, y, w, h, col, head_en, head_zh=None, hh=8):
    box(ax, x, y, w, h, "white", col, lw=3)
    box(ax, x, y + h - hh, w, hh, col, col, r=2.5)
    ax.text(x + w / 2, y + h - hh / 2, head_en, ha="center", va="center", fontsize=14, color="white", weight="bold")
    if head_zh:
        ax.text(x + w / 2, y + h - hh - 4.5, head_zh, ha="center", va="center", fontsize=13, color=INK)


# 1 ─ cover: agents that work only for you
def img_cover():
    fig, ax = canvas()
    title(ax, "AI agents that work only for you", "只为你工作的 AI 智能体")
    # buyer side
    person(ax, 18, 48, 1.3)
    robot(ax, 44, 46, 1.3, BLUE)
    ax.text(18, 23, "you\n你", ha="center", va="center", fontsize=13, color=INK, linespacing=1.3)
    ax.text(44, 23, "buyer agent\n买方智能体", ha="center", va="center", fontsize=13, color=BLUE, linespacing=1.3)
    arrow(ax, (28, 46), (33, 46), INK)
    # crossed-out ad platform in the middle
    box(ax, 63, 52, 34, 13, TINT_YELLOW, INK, lw=2)
    ax.text(80, 60.5, "ad platform", ha="center", va="center", fontsize=13, color=INK)
    ax.text(80, 55.5, "广告平台", ha="center", va="center", fontsize=12, color=INK)
    ax.plot([62, 98], [51, 66], color=RED, lw=5)
    ax.plot([62, 98], [66, 51], color=RED, lw=5)
    # direct line
    arrow(ax, (55, 40), (106, 40), INK, lw=3)
    arrow(ax, (106, 36), (55, 36), INK, lw=3)
    ax.text(80, 30.5, "direct · 直接对接", ha="center", va="center", fontsize=13, color=INK)
    # sellers
    for i, (y, col) in enumerate([(56, GREEN), (40, ORANGE), (24, PINK)]):
        robot(ax, 118, y, 0.85, col)
        shop(ax, 140, y - 5.5, 0.8, col)
        ax.plot([125, 133], [y, y], color=INK, lw=1.5, ls=(0, (2, 2)))
    ax.text(129, 10, "seller agents · 卖方智能体", ha="center", va="center", fontsize=12.5, color=INK)
    ax.text(80, 12, "no ads · no sponsored ranking\n没有广告 · 没有付费排名", ha="center", va="center",
            fontsize=12, color=MUTED, linespacing=1.4)
    ebike(ax, 44, 9, 0.75)
    save(fig, OUT / "01_agents_for_you.jpg")


# 2 ─ incentives: business model → objective; $1 trillion in ads
def img_incentives():
    fig, ax = canvas()
    title(ax, "The business model drives the AI's objective", "商业模式决定 AI 的目标")
    rows = [("sell you something", "向你卖东西", "get you to click “buy”", "让你点下“购买”", ORANGE),
            ("maximize engagement", "参与度最大化", "keep you scrolling", "让你一直刷下去", PINK)]
    for i, (a, az, b, bz, col) in enumerate(rows):
        y = 52 - i * 22
        box(ax, 4, y, 34, 15, "white", col, lw=3)
        ax.text(21, y + 10, a, ha="center", va="center", fontsize=12, color=INK)
        ax.text(21, y + 4.5, az, ha="center", va="center", fontsize=12, color=MUTED)
        arrow(ax, (39, y + 7.5), (47, y + 7.5), INK)
        box(ax, 48, y, 34, 15, col, col, lw=3)
        ax.text(65, y + 10, b, ha="center", va="center", fontsize=12, color="white", weight="bold")
        ax.text(65, y + 4.5, bz, ha="center", va="center", fontsize=12, color="white")
    ax.text(43, 72, "objective  →  AI behaviour\n目标  →  AI 的行为", ha="center", va="center",
            fontsize=12, color=INK, linespacing=1.3)
    ax.text(43, 20, "…even if it harms society or your mental health\n……哪怕伤害社会或你的心理健康",
            ha="center", va="center", fontsize=11.5, color=RED, linespacing=1.4)
    # bar chart: $1T, of which 2/3 online
    ax.text(124, 69, "Ad spending per year", ha="center", fontsize=13, color=INK, weight="bold")
    ax.text(124, 64.5, "每年的广告支出", ha="center", fontsize=12, color=MUTED)
    base = 14
    full_h = 44
    ax.add_patch(Rectangle((100, base), 18, full_h, fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Rectangle((130, base), 18, full_h * 2 / 3, fc=ORANGE, ec=INK, lw=2))
    ax.text(109, base + full_h + 2.5, "$1 trillion", ha="center", fontsize=12, color=INK, weight="bold")
    ax.text(139, base + full_h * 2 / 3 + 2.5, "≈ $670 B", ha="center", fontsize=12, color=INK, weight="bold")
    ax.text(109, base - 3.5, "all ads\n全部广告", ha="center", va="top", fontsize=11.5, color=INK, linespacing=1.2)
    ax.text(139, base - 3.5, "online (2/3)\n网络广告（2/3）", ha="center", va="top", fontsize=11.5, color=INK,
            linespacing=1.2)
    ax.plot([96, 152], [base, base], color=INK, lw=2)
    save(fig, OUT / "02_incentives.jpg")


# 3 ─ today's search: ranked by sponsorship
def img_sponsored():
    fig, ax = canvas()
    title(ax, "Today: “What's the best e-bike?”", "今天：“最好的电动自行车是哪款？”")
    box(ax, 8, 12, 82, 58, "white", INK, lw=2.5)
    box(ax, 12, 61, 74, 6, TINT_YELLOW, INK, r=3, lw=1.5)
    ax.text(16, 64, "best e-bike", va="center", fontsize=12, color=INK)
    ax.add_patch(Circle((81, 64), 1.6, fc="none", ec=INK, lw=1.5))
    ax.plot([82.1, 83.6], [62.9, 61.4], color=INK, lw=1.5)
    for i, (name, col) in enumerate([("Bike A", ORANGE), ("Bike B", GREEN), ("Bike C", BLUE)]):
        y = 48 - i * 14
        ebike(ax, 22, y, 0.6, col)
        ax.text(32, y + 3, f"#{i + 1}  {name}", va="center", fontsize=12.5, color=INK, weight="bold")
        ax.text(32, y - 2, "“best quality!” · 未经核实", va="center", fontsize=11, color=INK)
        box(ax, 66, y + 0.5, 20, 5.5, PINK, PINK, r=1)
        ax.text(76, y + 3.25, "SPONSORED", ha="center", va="center", fontsize=10, color="white", weight="bold")
        ax.text(76, y - 2, "付费推广", ha="center", va="center", fontsize=10.5, color=PINK)
    # missing best bike
    box(ax, 104, 24, 48, 44, "white", BLUE, lw=3)
    ax.text(128, 62, "best for YOUR needs", ha="center", va="center", fontsize=13, color=BLUE, weight="bold")
    ax.text(128, 57, "最适合你需求的那款", ha="center", va="center", fontsize=12, color=INK)
    ebike(ax, 128, 41, 1.0, BLUE)
    ax.text(128, 28, "not on the list · 不在列表里", ha="center", va="center", fontsize=12, color=RED,
            weight="bold")
    ax.text(97, 46, "?", ha="center", va="center", fontsize=30, color=RED, weight="bold")
    ax.text(80, 5, "small set of answers, ranked by who paid · 一小组答案，按谁付了钱来排序",
            ha="center", va="center", fontsize=12, color=MUTED)
    save(fig, OUT / "03_sponsored_search.jpg")


# 4 ─ the buyer agent as personal shopper
def img_buyer_agent():
    fig, ax = canvas()
    title(ax, "Your buyer agent: a personal shopper that never sleeps", "你的买方智能体：从不休息的私人导购")
    steps = [
        ("1  Ask", "提问", ["Commute or exercise?", "通勤还是锻炼？", "How much to pay?", "想花多少钱？"], BLUE),
        ("2  Research", "调研", ["works around the clock", "全天候工作", "does its own research", "自己去做调研"], ORANGE),
        ("3  Ask better", "问得更准", ["How far is the commute?", "通勤路程多远？", "Extra power for hills?", "爬坡要额外助力吗？"],
         GREEN),
    ]
    for i, (en, zh, lines, col) in enumerate(steps):
        x = 6 + i * 52
        card(ax, x, 14, 44, 52, col, en, zh)
        for k, ln in enumerate(lines):
            ax.text(x + 22, 50 - k * 5.5, ln, ha="center", va="center", fontsize=12,
                    color=INK if k % 2 == 0 else MUTED)
        if i < 2:
            arrow(ax, (x + 45, 40), (x + 51, 40), INK)
    robot(ax, 80, 21, 0.75, ORANGE)
    person(ax, 28, 24, 0.6)
    robot(ax, 132, 21, 0.75, GREEN)
    ax.text(80, 6, "It works for you and you only · 它为你工作，而且只为你工作", ha="center", va="center",
            fontsize=13, color=INK, weight="bold")
    save(fig, OUT / "04_buyer_agent.jpg")


# 5 ─ bulletin boards
def note(ax, x, y, w, h, col, head, lines, angle_dx=0):
    box(ax, x, y, w, h, TINT_YELLOW if col == "y" else "white", INK, r=0.8, lw=1.8)
    ax.add_patch(Circle((x + w / 2, y + h - 1), 1.1, fc=PINK if col == "y" else BLUE, ec=INK, lw=1))
    ax.text(x + w / 2, y + h - 5, head, ha="center", va="center", fontsize=12, color=INK, weight="bold")
    for k, ln in enumerate(lines):
        ax.text(x + w / 2, y + h - 10.5 - k * 4.8, ln, ha="center", va="center", fontsize=10.5, color=INK)


def img_board():
    fig, ax = canvas()
    title(ax, "Agents find each other on bulletin boards", "智能体在公告板上找到彼此")
    # main board
    box(ax, 30, 16, 100, 52, TINT_ORANGE, BROWN, r=1.5, lw=4)
    box(ax, 50, 60.5, 60, 6, "white", BROWN, r=1, lw=1.5)
    ax.text(80, 63.5, "Category: E-bikes · 类别：电动自行车", ha="center", va="center", fontsize=12.5,
            color=INK, weight="bold")
    note(ax, 35, 22, 28, 36, "y", "WANTED", ["求购", "commute bike", "通勤用", "budget $2,000"])
    note(ax, 67, 22, 28, 36, "y", "WANTED", ["求购", "exercise bike", "锻炼用", "long range"])
    note(ax, 99, 30, 27, 28, "w", "FOR SALE", ["出售", "City e-bike", "城市款"])
    robot(ax, 14, 40, 1.0, BLUE)
    ax.text(14, 25, "buyer agents\n(any device)\n买方智能体\n（任何设备）", ha="center", va="center", fontsize=10.5,
            color=INK, linespacing=1.2)
    robot(ax, 146, 46, 1.0, GREEN)
    ax.text(146, 31, "seller agents\n(in the cloud)\n卖方智能体\n（在云端）", ha="center", va="center",
            fontsize=10.5, color=INK, linespacing=1.2)
    arrow(ax, (22, 42), (34, 42), INK)
    arrow(ax, (138, 44), (127, 44), INK)
    # synced copies
    for i, x in enumerate((48, 80, 112)):
        box(ax, x - 9, 3, 18, 8, "white", BROWN, r=0.8, lw=2)
        ax.text(x, 7, f"board {i + 1}", ha="center", va="center", fontsize=10.5, color=INK)
    for x0, x1 in ((57, 71), (89, 103)):
        ax.plot([x0, x1], [7, 7], color=BLUE, lw=2, ls=(0, (2, 1.5)))
    ax.text(134, 7, "kept in sync\n相互同步", ha="left", va="center", fontsize=10.5, color=BLUE, linespacing=1.2)
    ax.text(6, 7, "no central site\n没有中心网站", ha="left", va="center", fontsize=10.5, color=RED,
            linespacing=1.2)
    save(fig, OUT / "05_bulletin_board.jpg")


# 6 ─ speed date + encrypted channel
def img_speed_date():
    fig, ax = canvas()
    title(ax, "A quick “speed date”, then a private conversation", "先“快速约会”，再进行私密对话")
    robot(ax, 16, 50, 1.2, BLUE)
    ax.text(16, 33, "buyer agent\n买方智能体", ha="center", va="center", fontsize=12, color=BLUE, linespacing=1.3)
    robot(ax, 144, 50, 1.2, GREEN)
    ax.text(144, 33, "seller agent\n卖方智能体", ha="center", va="center", fontsize=12, color=GREEN, linespacing=1.3)
    # speech bubbles
    box(ax, 30, 56, 48, 12, "white", BLUE, lw=2)
    ax.text(54, 64.5, "Can you ship to my location?", ha="center", va="center", fontsize=11, color=INK)
    ax.text(54, 59.5, "能送货到我这里吗？", ha="center", va="center", fontsize=11, color=MUTED)
    box(ax, 82, 44, 48, 12, "white", GREEN, lw=2)
    ax.text(106, 52.5, "Is this price range OK?", ha="center", va="center", fontsize=11, color=INK)
    ax.text(106, 47.5, "这个价位你能接受吗？", ha="center", va="center", fontsize=11, color=MUTED)
    ax.text(80, 38, "✓ match → go further · 匹配 → 继续谈", ha="center", va="center", fontsize=12, color=INK,
            weight="bold")
    # encrypted channel
    box(ax, 30, 25, 100, 7, INK, INK, r=3.5)
    ax.text(80, 28.5, "encrypted channel · 加密通道", ha="center", va="center", fontsize=12, color="white")
    # buyer proofs
    box(ax, 4, 2, 72, 20, TINT_YELLOW, BLUE, lw=2)
    ax.text(40, 18, "Buyer proves · 买方证明：", ha="center", va="center", fontsize=11.5, color=INK, weight="bold")
    ax.text(40, 12.5, "✓ a real human, not a bot · 真人，不是机器人", ha="center", va="center", fontsize=11, color=INK)
    ax.text(40, 7.5, "✓ can pay · 有支付能力    ✗ name hidden · 不透露身份", ha="center", va="center",
            fontsize=11, color=INK)
    box(ax, 84, 2, 72, 20, TINT_YELLOW, GREEN, lw=2)
    ax.text(120, 18, "Seller shows · 卖方出示：", ha="center", va="center", fontsize=11.5, color=INK, weight="bold")
    ax.text(120, 12.5, "✓ not anonymous · 不匿名", ha="center", va="center", fontsize=11, color=INK)
    ax.text(120, 7.5, "✓ good public reputation · 良好的公开声誉", ha="center", va="center", fontsize=11, color=INK)
    save(fig, OUT / "06_speed_date.jpg")


# 7 ─ win-win negotiation
def img_win_win():
    fig, ax = canvas()
    title(ax, "Each agent optimizes for its owner → win-win", "每个智能体为主人谋求最优 → 双赢")
    person(ax, 14, 52, 1.0)
    robot(ax, 36, 50, 1.1, BLUE)
    robot(ax, 124, 50, 1.1, GREEN)
    shop(ax, 147, 38, 1.0, GREEN)
    ax.text(25, 32, "buyer side\n买方", ha="center", va="center", fontsize=12, color=BLUE, linespacing=1.3)
    ax.text(135, 32, "seller side\n卖方", ha="center", va="center", fontsize=12, color=GREEN, linespacing=1.3)
    box(ax, 50, 52, 60, 14, "white", GREEN, lw=2)
    ax.text(80, 61.5, "“A discount if you can wait a few weeks.”", ha="center", va="center", fontsize=11.5, color=INK)
    ax.text(80, 56, "“如果你能等几周，就给你打折。”", ha="center", va="center", fontsize=11.5, color=MUTED)
    box(ax, 50, 36, 60, 10, "white", BLUE, lw=2)
    ax.text(80, 41, "“Deal — the user can wait.” · “成交，用户可以等。”", ha="center", va="center",
            fontsize=11, color=INK)
    # outcomes
    for x, col, en, zh in ((8, BLUE, "Buyer saves money", "买家省了钱"),
                           (84, GREEN, "Vendor saves inventory cost", "商家省了库存成本")):
        box(ax, x, 8, 68, 20, col, col, lw=2)
        ax.text(x + 34, 21.5, "WIN · 赢", ha="center", va="center", fontsize=13, color="white", weight="bold")
        ax.text(x + 34, 15.5, en, ha="center", va="center", fontsize=12, color="white")
        ax.text(x + 34, 11, zh, ha="center", va="center", fontsize=12, color="white")
    ax.text(80, 30.5, "your preferences stay on your side · 你的偏好只留在买方这边", ha="center", va="center",
            fontsize=11, color=INK)
    save(fig, OUT / "07_win_win.jpg")


# 8 ─ ranked by payment vs ranked by fit
def img_ranked():
    fig, ax = canvas()
    title(ax, "No more sponsored placement", "不再有付费推广位")
    panels = [(6, PINK, "Ranked by who paid", "按谁付了钱排序", [("Bike A", "$$$ paid · 付费", 3), ("Bike B", "$$ paid · 付费", 2),
                                                           ("Bike C", "$ paid · 付费", 1)]),
              (84, BLUE, "Ranked by fit to your needs", "按是否符合你的需求排序",
               [("Bike D", "fit 95% · 匹配度", 95), ("Bike B", "fit 80% · 匹配度", 80), ("Bike A", "fit 55% · 匹配度", 55)])]
    for x, col, en, zh, items in panels:
        card(ax, x, 10, 70, 60, col, en, zh)
        for k, (name, lab, v) in enumerate(items):
            y = 44 - k * 12
            ax.text(x + 4, y, f"{k + 1}. {name}", va="center", fontsize=12, color=INK, weight="bold")
            ebike(ax, x + 26, y - 1, 0.42, col)
            ax.text(x + 66, y, lab, ha="right", va="center", fontsize=11, color=INK)
    ax.text(80, 4, "Agents have no attention limits → ads aren't needed for discovery · 智能体没有注意力限制 → 发现商品不再需要广告",
            ha="center", va="center", fontsize=10.5, color=MUTED)
    save(fig, OUT / "08_ranked_by_fit.jpg")


FIGURES = [img_cover, img_incentives, img_sponsored, img_buyer_agent, img_board, img_speed_date, img_win_win,
           img_ranked]

if __name__ == "__main__":
    # Optional: name figures after the out dir to draw only those, e.g. "... out img_cover".
    # By default each figure is drawn in its own process, which keeps memory use low.
    wanted = sys.argv[2:]
    if wanted:
        for f in FIGURES:
            if f.__name__ in wanted:
                f()
    else:
        import subprocess
        for f in FIGURES:
            subprocess.run([sys.executable, __file__, str(OUT), f.__name__], check=True)
