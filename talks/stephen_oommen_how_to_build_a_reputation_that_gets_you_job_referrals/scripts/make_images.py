import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

"""Illustrations for Stephen Oommen, 'How to build a reputation that gets you job referrals'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)

C5 = [("Character", "品格", BLUE), ("Conviction", "信念", PINK), ("Clarity", "清晰", ORANGE),
      ("Competence", "能力", GREEN), ("Credibility", "信誉", BROWN)]


def person(ax, cx, cy, s=1.0, color=TINT_PINK, ec=INK):
    """Simple front-facing figure: head + rounded body. (cx, cy) = foot centre."""
    box(ax, cx - 5 * s, cy, 10 * s, 12 * s, color, ec, r=3 * s, lw=2)
    ax.add_patch(Circle((cx, cy + 16.5 * s), 4.2 * s, fc=color, ec=ec, lw=2))


def door(ax, x, y, w, h, fc=TINT_YELLOW, open_=False):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=INK, lw=2.5))
    if open_:
        ax.add_patch(Polygon([(x, y), (x + w * 0.45, y + 3), (x + w * 0.45, y + h - 3), (x, y + h)],
                             fc="white", ec=INK, lw=2))
    else:
        ax.add_patch(Circle((x + w * 0.8, y + h * 0.48), 0.9, fc=INK))


# 1 - cover: five qualities -> reputation -> referral -> opportunity
def img_cover():
    fig, ax = canvas()
    title(ax, "Build a reputation that gets you referred", "建立能让你被推荐的好名声")
    # stack of five C's
    for i, (en, zh, col) in enumerate(reversed(C5)):
        y = 12 + i * 11
        box(ax, 4, y, 36, 9.5, col, INK, r=1.5, lw=1.5)
        ax.text(22, y + 4.75, f"{en} · {zh}", ha="center", va="center", fontsize=11.5, color="white")
    ax.text(22, 6, "five C's · 五个 C", ha="center", va="center", fontsize=11, color=MUTED)
    arrow(ax, (42, 40), (52, 40), INK)
    # you + reputation walking ahead
    person(ax, 72, 16, 1.3, TINT_ORANGE)
    box(ax, 56, 46, 32, 15, TINT_YELLOW, INK, r=2)
    ax.text(72, 55.5, "Reputation", ha="center", va="center", fontsize=14, color=INK)
    ax.text(72, 49.8, "名声", ha="center", va="center", fontsize=12, color=MUTED)
    ax.text(72, 9, "walks in before you do\n先你一步走进房间", ha="center", va="center", fontsize=10.5,
            color=INK, linespacing=1.3)
    arrow(ax, (90, 40), (100, 40), INK)
    # friend vouching - trust transfer
    person(ax, 112, 16, 1.3, TINT_GREEN)
    ax.add_patch(Circle((112, 52), 6.5, fc=PINK, ec=INK, lw=2))
    ax.text(112, 52, "♥", ha="center", va="center", fontsize=20, color="white")
    ax.text(112, 9, "a friend vouches\n朋友为你担保", ha="center", va="center", fontsize=10.5,
            color=INK, linespacing=1.3)
    ax.text(112, 63, "transfer of trust · 信任转移", ha="center", va="center", fontsize=10.5, color=PINK)
    arrow(ax, (124, 40), (134, 40), INK)
    # open door = opportunity
    door(ax, 138, 18, 18, 36, BLUE, open_=True)
    ax.text(147, 9, "opportunity\n机会", ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    save(fig, OUT / "01_reputation_to_referral.jpg")


# 2 - the trust gap
def img_trust_gap():
    fig, ax = canvas()
    title(ax, "The trust gap: cold outreach vs. a warm referral", "信任鸿沟：陌生开发 vs. 热推荐")
    person(ax, 18, 14, 1.4, TINT_ORANGE)
    ax.text(18, 7, "you · 你", ha="center", va="center", fontsize=12, color=INK)
    person(ax, 142, 14, 1.4, TINT_GREEN)
    ax.text(142, 7, "decision maker · 决策者", ha="center", va="center", fontsize=12, color=INK)
    # wall
    ax.add_patch(Rectangle((76, 10), 8, 34, fc=INK))
    for yy in range(14, 44, 6):
        ax.plot([76, 84], [yy, yy], color="white", lw=1.2)
    ax.text(80, 5, "trust gap · 信任鸿沟", ha="center", va="center", fontsize=12, color=INK)
    # cold outreach bouncing
    labels = ["cold call · 陌生电话", "cold email · 陌生邮件", "more, more, more · 更多更多"]
    for i, lab in enumerate(labels):
        y = 17 + i * 9
        arrow(ax, (30, y), (74, y), BLUE, lw=2)
        ax.text(30, y + 2.2, lab, ha="left", va="center", fontsize=10, color=BLUE)
        ax.text(70, y - 2.6, "✗", ha="center", va="center", fontsize=12, color=PINK)
    # warm referral bridge over the wall
    arrow(ax, (26, 46), (134, 46), GREEN, lw=3.5, rad=-0.35)
    box(ax, 56, 50, 48, 10, TINT_YELLOW, GREEN, r=2, lw=2)
    ax.text(80, 55, "warm referral · 热推荐  ✓", ha="center", va="center", fontsize=12.5, color=INK)
    ax.text(118, 30, "“We don't know them,\nso how can we trust them?”\n“不认识的人，怎么信？”",
            ha="center", va="center", fontsize=10, color=MUTED, linespacing=1.35)
    save(fig, OUT / "02_trust_gap.jpg")


# 3 - same script, different results
def img_same_script():
    fig, ax = canvas()
    title(ax, "Same message, wildly different results", "同样的话，天差地别的结果")
    for x0, col, face, en, zh, aud in [
            (6, GREEN, "☺", "the audience laughs", "观众大笑", "ha ha!"),
            (84, PINK, "☹", "the audience cringes", "观众尴尬", "…ugh")]:
        box(ax, x0, 10, 70, 56, "white", col, lw=3)
        person(ax, x0 + 16, 18, 1.3, TINT_ORANGE)
        box(ax, x0 + 4, 50, 38, 12, TINT_YELLOW, INK, r=2, lw=1.5)
        ax.text(x0 + 23, 56, "same talk track\n同样的话术", ha="center", va="center", fontsize=12,
                color=INK, linespacing=1.15)
        for k in range(3):
            person(ax, x0 + 44 + k * 9, 18, 0.65, TINT_GREEN if col == GREEN else TINT_PINK)
            ax.text(x0 + 44 + k * 9, 33.5, face, ha="center", va="center", fontsize=14, color=col)
        ax.text(x0 + 53, 44, aud, ha="center", va="center", fontsize=13, color=col)
        ax.text(x0 + 35, 13.5, f"{en} · {zh}", ha="center", va="center", fontsize=11.5, color=INK)
    ax.text(80, 4, "Principles scale, tactics don't — “Who cares?” → “Who matters?”   原则可以规模化，技巧不行",
            ha="center", va="center", fontsize=11.5, color=INK)
    save(fig, OUT / "03_same_script.jpg")


# 4 - the five C's as a building
def img_five_cs():
    fig, ax = canvas(12, 7.6)
    ax.set_ylim(0, 101)
    title(ax, "The five C's that make you referable", "让你值得被推荐的五个 C", y=95)
    notes = [("your values, beliefs, core “why”", "价值观、信念与核心的“为什么”"),
             ("would you sell it to your parents?", "你愿意卖给自己的父母吗？"),
             ("make the complex simple", "把复杂讲简单"),
             ("know their world, your craft", "懂对方的世界，也懂自己的专业"),
             ("do what you say; show results", "言出必行，拿出成果")]
    for i, ((en, zh, col), (n_en, n_zh)) in enumerate(zip(C5, notes)):
        y = 6 + i * 14.5
        w = 70 - i * 7
        box(ax, 45 - w / 2, y, w, 12.5, col, INK, r=1.5, lw=1.5)
        ax.text(45, y + 6.25, f"{en}  {zh}", ha="center", va="center", fontsize=13.5, color="white")
        ax.plot([45 + w / 2 + 1, 92], [y + 6.25, y + 6.25], color=INK, lw=1.2, ls=":")
        ax.text(94, y + 8.3, n_en, ha="left", va="center", fontsize=11.5, color=INK)
        ax.text(94, y + 3.8, n_zh, ha="left", va="center", fontsize=11, color=MUTED)
    ax.add_patch(Polygon([(16, 78.5), (74, 78.5), (45, 87)], fc=TINT_YELLOW, ec=INK, lw=2))
    ax.text(45, 81.5, "Reputation · 名声", ha="center", va="center", fontsize=12, color=INK)
    ax.text(45, 2.6, "foundation · 地基", ha="center", va="center", fontsize=10.5, color=MUTED)
    save(fig, OUT / "04_five_cs.jpg")


# 5 - the courtroom back door
def img_back_door():
    fig, ax = canvas()
    title(ax, "“If you don't believe your own story, why should we?”", "“连你自己都不信，我们凭什么信？”")
    door(ax, 70, 30, 20, 34, TINT_YELLOW)
    ax.text(80, 26.5, "back door · 后门  (never opens · 始终没开)", ha="center", va="center",
            fontsize=10.5, color=INK)
    # jury looking at the door
    box(ax, 4, 8, 52, 54, "white", BLUE, lw=2.5)
    ax.text(30, 57, "jury · 陪审团", ha="center", va="center", fontsize=12, color=BLUE)
    for r in range(2):
        for c in range(3):
            px, py = 13 + c * 15, 12 + r * 20
            person(ax, px, py, 0.75, TINT_GREEN)
            ax.add_patch(Circle((px + 1.6, py + 13), 0.7, fc=INK))
            ax.add_patch(Circle((px + 3.0, py + 13), 0.7, fc=INK))
    arrow(ax, (57, 44), (69, 46), BLUE, lw=2)
    ax.text(62, 52, "eyes on\nthe door\n盯着门", ha="center", va="center", fontsize=9.5, color=BLUE,
            linespacing=1.2)
    # attorney + client not looking
    box(ax, 104, 8, 52, 54, "white", PINK, lw=2.5)
    ax.text(130, 57, "attorney & client · 律师与当事人", ha="center", va="center", fontsize=11, color=PINK)
    for px, col in [(120, TINT_ORANGE), (140, TINT_PINK)]:
        person(ax, px, 18, 1.0, col)
        ax.add_patch(Circle((px + 1.5, 35.5), 0.8, fc=INK))
        ax.add_patch(Circle((px + 3.3, 35.5), 0.8, fc=INK))
    ax.text(130, 13, "not looking · 没有看\n→ verdict: guilty · 有罪", ha="center", va="center", fontsize=11,
            color=INK, linespacing=1.3)
    ax.text(80, 5, "Conviction · 信念", ha="center", va="center", fontsize=14, color=PINK)
    save(fig, OUT / "05_back_door.jpg")


# 6 - telephone game
def img_telephone():
    fig, ax = canvas()
    title(ax, "The telephone game: a message drifts", "传话游戏：信息越传越走样")
    msgs = [("“We cut your costs in half.”", "“我们帮你把成本减半。”", INK),
            ("“We cut costs… by half?”", "“我们削减成本……一半？”", BLUE),
            ("“They cut half the staff?”", "“他们裁了一半员工？”", ORANGE),
            ("“Half a cat in a cost?!”", "“半只猫在花钱？！”", PINK)]
    xs = [21, 60, 99, 138]
    for i, (x, (en, zh, col)) in enumerate(zip(xs, msgs)):
        person(ax, x, 14, 1.2, [TINT_GREEN, TINT_ORANGE, TINT_PINK, TINT_YELLOW][i])
        box(ax, x - 18, 46, 36, 16, "white", col, r=2, lw=2)
        ax.text(x, 56.5, en, ha="center", va="center", fontsize=9.5, color=col)
        ax.text(x, 50.5, zh, ha="center", va="center", fontsize=9.5, color=MUTED)
        if i < 3:
            arrow(ax, (x + 8, 30), (x + 31, 30), INK, lw=2)
            ax.text(x + 20, 34, "whisper · 耳语", ha="center", va="center", fontsize=9, color=MUTED)
    ax.text(80, 6, "A confused mind does not buy — say it so a five-year-old gets it.\n"
                   "困惑的头脑不会买单——讲到连五岁孩子都能听懂。",
            ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.4)
    save(fig, OUT / "06_telephone_game.jpg")


# 7 - the referral question habit
def img_question():
    fig, ax = canvas()
    title(ax, "One habit to test your referability", "一个测试可推荐度的小习惯")
    steps = [("1  Ask", "提问", "“Who is the most influential\nperson that knows you well,\nwhom you highly respect?”",
              "“在很了解你、又让你非常敬重\n的人当中，最有影响力的是谁？”", BLUE),
             ("2  Why?", "追问", "“Why do you respect\nthat person so much?”",
              "“你为什么这么敬重\n这个人？”", ORANGE),
             ("3  Request", "请求", "“I'd love to learn from them\nand bring some value. Would\nyou mind introducing me?”",
              "“我也想向他学习、为他带去\n价值。能帮我引荐一下吗？”", GREEN)]
    for i, (en, zh, q_en, q_zh, col) in enumerate(steps):
        x = 5 + i * 52
        box(ax, x, 22, 46, 48, "white", col, lw=3)
        box(ax, x, 61, 46, 9, col, r=2.5)
        ax.text(x + 23, 65.5, f"{en} · {zh}", ha="center", va="center", fontsize=13, color="white")
        ax.text(x + 23, 48.5, q_en, ha="center", va="center", fontsize=10, color=INK, linespacing=1.35)
        ax.text(x + 23, 31, q_zh, ha="center", va="center", fontsize=9.5, color=MUTED, linespacing=1.35)
        if i < 2:
            arrow(ax, (x + 46.5, 46), (x + 51.5, 46), INK, lw=2)
    box(ax, 10, 4, 66, 13, "white", GREEN, r=2, lw=2)
    ax.text(43, 10.5, "Yes → your reputation can travel\n同意 → 你的名声足以替你出门",
            ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    box(ax, 84, 4, 66, 13, TINT_YELLOW, ORANGE, r=2, lw=2)
    ax.text(117, 10.5, "No → insight: which C is missing?\n拒绝 → 洞察：缺的是哪个 C？",
            ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.3)
    save(fig, OUT / "07_referral_question.jpg")


ALL = [img_cover, img_trust_gap, img_same_script, img_five_cs, img_back_door, img_telephone, img_question]

if __name__ == "__main__":
    # optional extra args: names of figures to draw, e.g. img_cover
    for fn in ALL:
        if len(sys.argv) <= 2 or fn.__name__ in sys.argv[2:]:
            fn()
