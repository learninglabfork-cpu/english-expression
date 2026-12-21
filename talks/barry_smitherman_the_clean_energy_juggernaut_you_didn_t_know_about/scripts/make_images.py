import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
"""Illustrations for Barry Smitherman, 'The clean energy juggernaut you didn't know about'.

Usage: python talks/<slug>/scripts/make_images.py site/talks/<slug>/images
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "site/images")
OUT.mkdir(parents=True, exist_ok=True)

# Rough, hand-drawn Texas outline in drawing units (x right, y up), unit-sized ~ 0..1
TX = [(0.00, 0.55), (0.30, 0.55), (0.30, 1.00), (0.48, 1.00), (0.48, 0.80), (0.60, 0.78),
      (0.75, 0.76), (0.90, 0.74), (0.97, 0.72), (0.98, 0.45), (1.00, 0.38), (0.92, 0.30),
      (0.80, 0.22), (0.70, 0.15), (0.66, 0.05), (0.62, 0.00), (0.52, 0.08), (0.46, 0.22),
      (0.38, 0.28), (0.30, 0.35), (0.22, 0.32), (0.15, 0.40), (0.06, 0.48)]


def texas(ax, x, y, w, h, fc=TINT_YELLOW, ec=INK, lw=3):
    pts = [(x + px * w, y + py * h) for px, py in TX]
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw))


def turbine(ax, x, y, s=1.0, color=INK, angle=90):
    ax.plot([x, x], [y, y + 12 * s], color=color, lw=3)
    for k in range(3):
        a = np.radians(angle + k * 120)
        ax.plot([x, x + 6 * s * np.cos(a)], [y + 12 * s, y + 12 * s + 6 * s * np.sin(a)], color=color, lw=3)
    ax.add_patch(Circle((x, y + 12 * s), 0.9 * s, fc=color))


def sun(ax, x, y, r=4, color=YELLOW):
    ax.add_patch(Circle((x, y), r, fc=color, ec=ORANGE, lw=2))
    for k in range(8):
        a = np.radians(k * 45)
        ax.plot([x + (r + 1) * np.cos(a), x + (r + 3) * np.cos(a)],
                [y + (r + 1) * np.sin(a), y + (r + 3) * np.sin(a)], color=ORANGE, lw=2.5)


def battery(ax, x, y, w=8, h=12, level=0.7, color=GREEN):
    box(ax, x, y, w, h, "white", INK, r=1, lw=2.5)
    ax.add_patch(Rectangle((x + w * 0.3, y + h), w * 0.4, 1.5, fc=INK))
    ax.add_patch(Rectangle((x + 1, y + 1), w - 2, (h - 2) * level, fc=color))


def pylon(ax, x, y, s=1.0, color=INK):
    ax.plot([x - 3 * s, x, x + 3 * s], [y, y + 12 * s, y], color=color, lw=2.5)
    ax.plot([x - 3.5 * s, x + 3.5 * s], [y + 9 * s, y + 9 * s], color=color, lw=2.5)
    ax.plot([x - 2.5 * s, x + 2.5 * s], [y + 5 * s, y + 5 * s], color=color, lw=2.5)


def flame(ax, x, y, s=1.0):
    ax.add_patch(Polygon([(x - 3 * s, y), (x + 3 * s, y), (x + 2.5 * s, y + 4 * s), (x, y + 9 * s),
                          (x - 1 * s, y + 5 * s), (x - 2.5 * s, y + 5.5 * s)], fc=ORANGE, ec=INK, lw=2))


# 1 ─ cover: the Texas juggernaut
def img_cover():
    fig, ax = canvas()
    title(ax, "Texas: the clean energy juggernaut", "德州：你不知道的清洁能源巨无霸")
    texas(ax, 22, 6, 72, 64)
    # wind in the panhandle and west, solar in the west, battery, gas, nuclear
    for x, y in [(44, 56), (52, 54), (60, 52)]:
        turbine(ax, x, y, 0.8, BLUE)
    sun(ax, 32, 46, 4)
    for i in range(3):
        box(ax, 26 + i * 6, 36, 5, 3, BLUE, INK, r=0.4, lw=1.5)
    battery(ax, 70, 42, 7, 10, 0.75)
    flame(ax, 80, 26, 1.0)
    # transmission line from west to east
    xs = [40, 54, 68, 82]
    for x in xs:
        pylon(ax, x, 14, 0.7)
    ax.plot([40, 82], [22.4, 22.4], color=PINK, lw=2.5)
    # right panel: three factors + slogan
    ax.text(103, 64, "Three ingredients · 三个关键", fontsize=14, color=INK, weight="bold")
    items = [("1  Vast land & resources", "辽阔土地与资源", YELLOW),
             ("2  Competitive power market", "竞争性电力市场", GREEN),
             ("3  Long-haul transmission", "长距离输电线路", PINK)]
    for i, (en, zh, col) in enumerate(items):
        y = 52 - i * 13
        box(ax, 101, y - 4, 55, 11, "white", col, lw=3)
        ax.text(104, y + 3, en, fontsize=12, color=INK, va="center")
        ax.text(104, y - 1.2, zh, fontsize=11, color=MUTED, va="center")
    box(ax, 101, 4, 55, 9, INK, r=2)
    ax.text(128.5, 8.5, "Energy abundance · 能源富足", ha="center", va="center", fontsize=13, color="white", weight="bold")
    save(fig, OUT / "01_texas_juggernaut.jpg")


# 2 ─ 2023 near-miss vs this summer
def img_two_summers():
    fig, ax0 = canvas()
    title(ax0, "Two heat waves, two outcomes", "两次热浪，两种结局")
    ax0.text(42, 68, "Peak demand · 峰值需求 (GW)", ha="center", fontsize=13, color=INK)
    ax0.text(120, 68, "Wholesale price at peak · 高峰批发电价 ($/MWh)", ha="center", fontsize=13, color=INK)
    a = fig.add_axes([0.13, 0.16, 0.33, 0.52], facecolor=BG)
    a.barh([1, 0], [86, 91], height=0.5, color=[PINK, GREEN])
    a.set_xlim(0, 115)
    a.set_yticks([1, 0]); a.set_yticklabels(["2023", "this summer\n今年夏天"], fontsize=12, color=INK)
    for yy, v in [(1, 86), (0, 91)]:
        a.text(v + 2, yy, f"{v} GW", va="center", fontsize=13, color=INK, weight="bold")
    b = fig.add_axes([0.58, 0.16, 0.38, 0.52], facecolor=BG)
    b.barh([1, 0], [5000, 45], height=0.5, color=[PINK, GREEN])
    b.set_xlim(0, 6400)
    b.set_yticks([1, 0]); b.set_yticklabels(["2023", "this\nsummer"], fontsize=12, color=INK)
    b.text(4600, 1.42, "≈ $5,000  (100× average · 平均价100倍)", ha="right", va="center", fontsize=11, color=INK, weight="bold")
    b.text(300, 0, "$30–45  (normal · 正常)", va="center", fontsize=12, color=INK, weight="bold")
    for axx in (a, b):
        axx.set_xticks([])
        for s in axx.spines.values():
            s.set_visible(False)
        axx.tick_params(left=False)
    ax0.text(42, 4.5, "2023: EEA2 alert, one step from blackouts\n2023年：二级紧急警报，离停电只差一步",
             ha="center", fontsize=11, color=PINK, linespacing=1.4)
    ax0.text(122, 4.5, "Now: no conservation calls, flawless\n如今：无需节电，运行完美",
             ha="center", fontsize=11, color=GREEN, linespacing=1.4)
    save(fig, OUT / "02_two_summers.jpg")


# 3 ─ the peak day, July 22: who supplied what, when
def img_peak_day():
    fig, ax0 = canvas()
    title(ax0, "Peak day, July 22: a relay race of power", "高峰日 7 月 22 日：一场电力接力赛")
    a = fig.add_axes([0.09, 0.2, 0.86, 0.55], facecolor=BG)
    t = np.linspace(0, 24, 400)
    solar = np.clip(30 * np.sin(np.pi * (t - 7) / 13), 0, None) * ((t > 7) & (t < 20))
    batt = 12 * np.exp(-((t - 20.5) / 1.4) ** 6)
    wind = 6 + 9 * (np.cos(np.pi * t / 12) ** 2) * ((t < 6) | (t > 18)) + 3
    a.plot(t, solar, color=ORANGE, lw=4)
    a.plot(t, batt, color=GREEN, lw=4)
    a.plot(t, wind, color=BLUE, lw=4)
    gas = 40 + 12 * np.sin(np.pi * (t - 9) / 12) * ((t > 9) & (t < 21))
    a.plot(t, gas, color=BROWN, lw=3, ls=(0, (4, 3)))
    a.set_xlim(0, 24); a.set_ylim(0, 60)
    a.set_xticks([0, 6, 12, 18, 24]); a.set_xticklabels(["midnight\n午夜", "6am", "noon\n正午", "6pm", "midnight\n午夜"], fontsize=11, color=INK)
    a.set_yticks([0, 10, 20, 30]); a.tick_params(colors=INK, labelsize=11)
    for s in ("top", "right"):
        a.spines[s].set_visible(False)
    a.text(12.5, 31.5, "Solar ≈ 30 GW, noon–6pm\n太阳能约 30 吉瓦", ha="center", fontsize=11, color=ORANGE, weight="bold")
    a.text(21.3, 22, "Batteries up to 12 GW\n电池最多 12 吉瓦", ha="center", fontsize=10.5, color=GREEN, weight="bold")
    a.text(1.0, 20, "Wind at night\n夜间风电", ha="left", fontsize=11, color=BLUE, weight="bold")
    a.text(0.5, 54, "Gas flexes up and down · 天然气灵活升降", fontsize=11, color=BROWN, weight="bold")
    ax0.text(80, 3.5, "Schematic shapes based on the talk, not measured data · 示意图，依据演讲描述，非实测数据",
             ha="center", fontsize=10, color=MUTED)
    save(fig, OUT / "03_peak_day_relay.jpg")


# 4 ─ Texas clean power numbers
def img_clean_mix():
    fig, ax0 = canvas()
    title(ax0, "Not just oil and gas", "不只是石油和天然气")
    a = fig.add_axes([0.25, 0.3, 0.42, 0.42], facecolor=BG)
    vals = [83, 5.5, 0.3]
    a.barh([2, 1, 0], vals, height=0.55, color=[GREEN, PINK, ORANGE])
    a.set_xlim(0, 100)
    a.set_yticks([2, 1, 0]); a.set_yticklabels(["Wind + solar\n风电+太阳能", "Nuclear\n核电", "Geothermal\n地热"], fontsize=12, color=INK)
    a.text(85, 2, "83 GW", va="center", fontsize=13, color=INK, weight="bold")
    a.text(7.5, 1, "5.5 GW", va="center", fontsize=13, color=INK, weight="bold")
    a.text(2.5, 0, "just a little · 一点点", va="center", fontsize=12, color=INK)
    a.set_xticks([])
    for s in a.spines.values():
        s.set_visible(False)
    a.tick_params(left=False)
    ax0.text(64, 22, "Installed capacity on the Texas grid · 德州电网装机容量", ha="center", fontsize=11, color=MUTED)
    facts = [(">½", "often zero-carbon\n常常过半零碳", GREEN),
             (">⅔", "wind/solar, on a\ncouple of occasions\n有几次超三分之二", BLUE),
             ("#1", "state for wind+solar,\nahead of most nations\n全美第一", ORANGE)]
    for i, (big, txt, col) in enumerate(facts):
        y = 58 - i * 19
        box(ax0, 114, y - 8, 42, 17, "white", col, lw=3)
        ax0.text(121, y + 0.5, big, ha="center", va="center", fontsize=19, color=col, weight="bold")
        ax0.text(129, y + 0.5, txt, va="center", fontsize=9.5, color=INK, linespacing=1.3)
    ax0.text(64, 8, "…and still the No. 1 oil & gas state · 同时仍是美国第一油气大州",
             ha="center", fontsize=12, color=BROWN, weight="bold")
    save(fig, OUT / "04_clean_mix.jpg")


# 5 ─ competitive market: cheapest first, everyone gets the highest price
def img_market():
    fig, ax = canvas()
    title(ax, "Every 5 minutes: cheapest power goes first", "每 5 分钟：最便宜的电先上网")
    bids = [("Wind", "风电", 4, GREEN, 26), ("Solar", "太阳能", 5, YELLOW, 24),
            ("Nuclear", "核电", 12, PINK, 14), ("Gas", "天然气", 26, ORANGE, 26), ("Peaker", "调峰机组", 44, BROWN, 14)]
    x0, base = 12, 12
    x = x0
    for en, zh, price, col, w in bids:
        ax.add_patch(Rectangle((x, base), w, price, fc=col, ec=INK, lw=2))
        ax.text(x + w / 2, base - 3, en, ha="center", fontsize=11, color=INK)
        ax.text(x + w / 2, base - 7, zh, ha="center", fontsize=10, color=MUTED)
        x += w
    demand_x = x0 + 26 + 24 + 14 + 26 - 6
    ax.plot([demand_x, demand_x], [base, 66], color=INK, lw=3, ls=(0, (5, 3)))
    ax.text(demand_x + 1.5, 64, "demand now\n此刻需求", fontsize=11, color=INK, va="top")
    clear = base + 26
    ax.plot([x0, demand_x], [clear, clear], color=PINK, lw=3)
    ax.text(x0 + 1, clear + 2, "price everyone is paid · 统一结算价（最高报价）", fontsize=11, color=PINK, weight="bold")
    ax.add_patch(FancyArrowPatch((x0 + 13, base + 5), (x0 + 13, clear - 0.5), arrowstyle="<->", mutation_scale=16, color=INK, lw=2))
    ax.text(x0 + 14.5, base + 13, "wind's\nmargin\n风电利润", fontsize=10, color=INK, linespacing=1.2)
    ax.text(117, base + 30, "not needed\n未被调用", fontsize=10, color=BROWN)
    ax.text(5, 63, "price\n价格", fontsize=11, color=INK, ha="center")
    arrow(ax, (5, 30), (5, 60), INK, 2)
    # right note
    box(ax, 132, 14, 25, 46, TINT_YELLOW, INK, lw=2)
    ax.text(144.5, 37, "Customers\nchoose their\nprovider —\nmany pick\nlow carbon\n\n用户自选\n供电商，\n许多人选\n低碳电力", ha="center", va="center",
            fontsize=10, color=INK, linespacing=1.3)
    save(fig, OUT / "05_competitive_market.jpg")


# 6 ─ CREZ: the idle wind farm and the lines that fixed it
def img_crez():
    fig, ax = canvas()
    title(ax, "CREZ: wiring West Texas wind to the cities", "CREZ 计划：把西德州的风送进城市")
    # left: idle farm
    box(ax, 4, 30, 42, 40, "white", BLUE, lw=3)
    for x in (13, 25, 37):
        turbine(ax, x, 40, 1.1, INK, angle=90)
    ax.text(25, 35, "Blades not turning\n叶片不转", ha="center", fontsize=11, color=INK)
    ax.text(25, 23.5, "“There are no transmission lines out here.”\n“这里根本没有输电线路。”",
            ha="center", fontsize=10, color=MUTED, linespacing=1.4)
    # middle: lines
    for x in (56, 70, 84, 98):
        pylon(ax, x, 40, 1.0)
    ax.plot([56, 98], [49, 49], color=PINK, lw=3)
    ax.plot([56, 98], [45, 45], color=PINK, lw=3)
    arrow(ax, (54, 34), (106, 34), PINK, 3)
    ax.text(77, 28, "345 kV · 3,600 miles\n345 千伏 · 3600 英里", ha="center", fontsize=11, color=INK, linespacing=1.4)
    # right: city
    for i, (w, h) in enumerate([(7, 18), (8, 26), (6, 14), (7, 22)]):
        ax.add_patch(Rectangle((112 + i * 9, 30), w, h, fc=TINT_YELLOW, ec=INK, lw=2))
    ax.text(129, 23.5, "I-35 corridor & beyond\nI-35 走廊及更远", ha="center", fontsize=11, color=INK, linespacing=1.4)
    stats = [("$7 billion", "70 亿美元"), ("8 years", "八年建成"), ("20 GW of wind", "输送 20 吉瓦风电"), ("since 2005", "2005 年启动")]
    for i, (en, zh) in enumerate(stats):
        x = 8 + i * 38
        box(ax, x, 3, 34, 13, GREEN if i % 2 == 0 else BLUE, r=2)
        ax.text(x + 17, 11.5, en, ha="center", va="center", fontsize=12, color="white", weight="bold")
        ax.text(x + 17, 6.5, zh, ha="center", va="center", fontsize=11, color="white")
    save(fig, OUT / "06_crez_lines.jpg")


# 7 ─ every region has something
def img_your_state():
    fig, ax = canvas()
    title(ax, "Not “Do you have it?” but “Will you use it?”", "问题不是“有没有”，而是“用不用”")
    cards = [("Wind", "风能", "West & the plains\n西部与大平原", BLUE),
             ("Solar", "太阳能", "West & the coasts\n西部与沿海", ORANGE),
             ("Geothermal", "地热", "Everywhere on Earth\n地球上无处不在", PINK),
             ("Nuclear", "核能", "Strong in the East\n东部基础雄厚", GREEN),
             ("Natural gas", "天然气", "Almost everywhere\n几乎遍布各地", BROWN)]
    for i, (en, zh, where, col) in enumerate(cards):
        x = 4 + i * 31
        box(ax, x, 38, 28, 32, "white", col, lw=3)
        box(ax, x, 61, 28, 9, col, r=2.5)
        ax.text(x + 14, 65.5, en, ha="center", va="center", fontsize=13, color="white", weight="bold")
        ax.text(x + 14, 55.5, zh, ha="center", va="center", fontsize=13, color=INK, weight="bold")
        ax.text(x + 14, 45, where, ha="center", va="center", fontsize=10.5, color=INK, linespacing=1.4)
    ax.text(80, 30, "What's missing elsewhere · 其他地方缺少的", ha="center", fontsize=13, color=INK, weight="bold")
    asks = [("Competitive electric markets", "竞争性电力市场"),
            ("Long-haul lines: middle → coasts", "长距离输电：中部 → 沿海")]
    for i, (en, zh) in enumerate(asks):
        x = 10 + i * 72
        box(ax, x, 6, 68, 17, TINT_YELLOW, INK, lw=2)
        ax.text(x + 34, 17, en, ha="center", va="center", fontsize=12.5, color=INK, weight="bold")
        ax.text(x + 34, 10.5, zh, ha="center", va="center", fontsize=12, color=MUTED)
    save(fig, OUT / "07_will_you_use_it.jpg")


# 8 ─ the teacher's letter
def img_letter():
    fig, ax = canvas()
    title(ax, "“For the love of the future of my children”", "“为了我孩子们的未来”")
    # letter
    ax.add_patch(Polygon([(14, 8), (74, 8), (78, 66), (18, 66)], fc="white", ec=INK, lw=3))
    for i in range(7):
        y = 56 - i * 6
        ax.plot([22 + i * 0.4, 70 + i * 0.4], [y, y], color=BLUE, lw=1.5)
    ax.text(47, 30, "…I'm writing you anyway.\n无论如何我都要写信给您。", ha="center", va="center",
            fontsize=13, color=INK, linespacing=1.6, style="italic",
            bbox=dict(boxstyle="square,pad=0.4", fc="white", ec="white"))
    ax.text(64, 13, "— a teacher,\nfar West Texas\n西德州的一位老师", ha="center", fontsize=10, color=MUTED, linespacing=1.3)
    # kids and turbines future
    for i, x in enumerate((96, 108, 120)):
        ax.add_patch(Circle((x, 30), 3.2, fc=TINT_PINK if i % 2 == 0 else TINT_ORANGE, ec=INK, lw=2))
        ax.add_patch(Rectangle((x - 2.5, 16), 5, 10, fc=[BLUE, GREEN, ORANGE][i], ec=INK, lw=2))
    for x in (134, 146):
        turbine(ax, x, 16, 1.3, BLUE, angle=60)
    ax.text(121, 52, "Abundant · Affordable · Clean\n富足 · 可负担 · 尊重环境", ha="center", fontsize=13,
            color=INK, weight="bold", linespacing=1.5)
    ax.text(121, 6, "We did it — so can you. 我们做到了，你们也可以。", ha="center", fontsize=12, color=GREEN, weight="bold")
    save(fig, OUT / "08_teachers_letter.jpg")


for f in (img_cover, img_two_summers, img_peak_day, img_clean_mix, img_market, img_crez, img_your_state, img_letter):
    f()
