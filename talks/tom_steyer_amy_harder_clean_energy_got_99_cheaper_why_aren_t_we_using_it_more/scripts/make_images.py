"""Illustrations for 'Clean energy got 99% cheaper. Why aren't we using it more?'

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")


def sun(ax, cx, cy, r=4):
    ax.add_patch(Circle((cx, cy), r, fc=YELLOW, ec=INK, lw=2))
    for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
        ax.plot([cx + 1.35 * r * np.cos(a), cx + 1.8 * r * np.cos(a)],
                [cy + 1.35 * r * np.sin(a), cy + 1.8 * r * np.sin(a)], color=ORANGE, lw=2.5)


def turbine(ax, cx, cy, h=14):
    ax.plot([cx, cx], [cy, cy + h], color=INK, lw=3)
    for a in (90, 210, 330):
        t = np.radians(a)
        ax.plot([cx, cx + 6 * np.cos(t)], [cy + h, cy + h + 6 * np.sin(t)], color=BLUE, lw=4)
    ax.add_patch(Circle((cx, cy + h), 1, fc=INK))


def battery(ax, x, y, w=10, h=6):
    box(ax, x, y, w, h, "white", INK, r=1)
    ax.add_patch(Rectangle((x + w, y + h / 3), 1.2, h / 3, fc=INK))
    ax.add_patch(Rectangle((x + 1, y + 1), w * 0.7, h - 2, fc=GREEN))


def gas_plant(ax, x, y, s=1.0):
    ax.add_patch(Rectangle((x, y), 14 * s, 8 * s, fc=BROWN, ec=INK, lw=2))
    ax.add_patch(Rectangle((x + 9 * s, y + 8 * s), 3 * s, 8 * s, fc=BROWN, ec=INK, lw=2))
    for i, r in enumerate((2.0, 2.6, 3.2)):
        ax.add_patch(Circle((x + 10.5 * s + i * 2.5 * s, y + (19 + i * 3.5) * s), r * s, fc="#b8b8b8", ec=INK, lw=1.5))


# 1 ─ cover: 99% cheaper, yet gas is still being built
def img_cover():
    fig, ax = canvas()
    title(ax, "Clean energy got 99% cheaper", "清洁能源便宜了 99%")
    # cost chart drawn in canvas units
    x0, y0, W, H = 12, 14, 84, 52
    ax.plot([x0, x0, x0 + W], [y0 + H, y0, y0], color=INK, lw=2)
    xs = np.linspace(0, 1, 60)
    clean = y0 + 3 + (H - 6) * (0.01 + 0.99 * np.exp(-4.6 * xs))
    fossil = np.full_like(xs, y0 + H * 0.32)
    ax.plot(x0 + W * xs, clean, color=GREEN, lw=5)
    ax.plot(x0 + W * xs, fossil, color=BROWN, lw=5)
    cx = x0 + W * xs[np.argmin(np.abs(clean - fossil))]
    ax.add_patch(Circle((cx, y0 + H * 0.32), 2.4, fc=YELLOW, ec=INK, lw=2))
    ax.text(cx + 3, y0 + H * 0.32 + 5, "cost curves cross\n成本曲线交叉", fontsize=11, color=INK)
    ax.text(x0 + 2, y0 + H - 3, "solar · wind · batteries\n太阳能·风能·电池", fontsize=11, color=GREEN, va="top")
    ax.text(x0 + W - 1, y0 + H * 0.32 + 2, "fossil fuels 化石燃料", fontsize=11, color=BROWN, ha="right")
    ax.text(x0 + W - 1, y0 + 6, "−99%", fontsize=24, color=PINK, ha="right", weight="bold")
    ax.text(x0, y0 - 4, "2000", fontsize=11, color=MUTED, ha="center")
    ax.text(x0 + W, y0 - 4, "today 今天", fontsize=11, color=MUTED, ha="center")
    ax.text(x0 - 3, y0 + H / 2, "cost 成本", fontsize=11, color=MUTED, rotation=90, ha="center", va="center")
    # right: the question
    box(ax, 104, 10, 50, 58, TINT_YELLOW, INK, lw=2)
    sun(ax, 114, 56, 3.5); turbine(ax, 128, 46, 12); battery(ax, 138, 52)
    ax.text(129, 40, "cheaper & on our side\n更便宜，站在我们这边", ha="center", fontsize=11, color=INK)
    gas_plant(ax, 122, 16, 0.75)
    ax.text(129, 13.5, "", fontsize=1)
    ax.text(146, 28, "?", fontsize=40, color=PINK, ha="center", va="center", weight="bold")
    ax.text(112, 20, "so why\nmore gas?\n为何还建\n天然气？", fontsize=10.5, color=INK, ha="center", va="center")
    save(fig, OUT / "01_cheaper_clean_energy.jpg")


# 2 ─ what voters actually know
def img_voters():
    fig, ax = canvas()
    title(ax, "What voters feel — and what they don't", "选民能感受到的，和感受不到的")
    # abstract cloud
    for dx, dy, r in [(0, 0, 9), (8, 2, 7), (-8, 2, 7), (4, 7, 6), (-4, 7, 6)]:
        ax.add_patch(Circle((24 + dx, 44 + dy), r, fc="#d8d8d8", ec="#d8d8d8"))
    ax.text(24, 46, "CO₂\n“climate”", ha="center", va="center", fontsize=14, color=INK)
    ax.text(24, 26, "abstract, far off\n抽象、遥远", ha="center", fontsize=12, color=MUTED)
    ax.text(24, 18, "✗ doesn't move votes\n不影响投票", ha="center", fontsize=11, color=PINK)
    arrow(ax, (40, 44), (52, 44), color=INK)
    items = [("⚡", "electricity bill", "电费", YELLOW),
             ("⛽", "gasoline", "油钱", ORANGE),
             ("🏠", "fire & flood insurance", "防火防洪保险", TINT_PINK),
             ("🔥", "house burned down", "房子被烧毁", PINK),
             ("🛒", "food prices", "食品价格", GREEN)]
    icons = ["$", "$", "$", "!", "$"]
    for i, (_, en, zh, col) in enumerate(items):
        x = 56 + (i % 3) * 34
        y = 42 if i < 3 else 14
        if i >= 3:
            x += 17
        box(ax, x, y, 30, 24, "white", INK, lw=2)
        ax.add_patch(Circle((x + 15, y + 17), 4.2, fc=col, ec=INK, lw=2))
        ax.text(x + 15, y + 17, icons[i], ha="center", va="center", fontsize=15, color=INK, weight="bold")
        ax.text(x + 15, y + 8.5, en, ha="center", va="center", fontsize=11, color=INK)
        ax.text(x + 15, y + 3.5, zh, ha="center", va="center", fontsize=11, color=MUTED)
    ax.text(150, 8, "", fontsize=1)
    save(fig, OUT / "02_what_voters_know.jpg")


# 3 ─ 40-year lock-in
def img_lockin():
    fig, ax = canvas()
    title(ax, "Fossil infrastructure is in for 40 years", "化石燃料基础设施一用就是 40 年")
    y = 40
    ax.add_patch(Rectangle((14, y - 4), 132, 8, fc=BROWN, ec=INK, lw=2))
    for x in range(14, 147, 22):
        ax.add_patch(Rectangle((x - 1, y - 5), 2, 10, fc=INK))
    for yr, x in [(2026, 14), (2036, 47), (2046, 80), (2056, 113), (2066, 146)]:
        ax.plot([x, x], [y - 7, y - 10], color=INK, lw=2)
        ax.text(x, y - 14, str(yr), ha="center", fontsize=12, color=INK)
    ax.text(14, y + 9, "build & permit\n建设并获批", ha="left", fontsize=11, color=INK)
    ax.text(146, y + 9, "still running\n仍在运行", ha="right", fontsize=11, color=INK)
    box(ax, 50, 56, 60, 12, TINT_YELLOW, INK, lw=2)
    ax.text(80, 62, "“We definitely don't have 40 years.”\n“我们绝对没有 40 年。”", ha="center", va="center", fontsize=12, color=INK)
    box(ax, 30, 6, 100, 13, "white", PINK, lw=2.5)
    ax.text(80, 12.5, "change the rules later → “now you're screwing us”\n以后再改规则 → 他们会说“你们在坑我们”", ha="center", va="center", fontsize=11.5, color=INK)
    save(fig, OUT / "03_forty_year_lockin.jpg")


# 4 ─ world vs US
def img_world_us():
    fig, ax = canvas()
    title(ax, "The world builds renewables; the US is the outlier", "世界在建可再生能源，美国却是例外")
    # pie of new generation
    cx, cy, r = 42, 38, 24
    ax.add_patch(Wedge((cx, cy), r, 90, 90 + 0.925 * 360, fc=GREEN, ec=INK, lw=2))
    ax.add_patch(Wedge((cx, cy), r, 90 + 0.925 * 360, 450, fc=BROWN, ec=INK, lw=2))
    ax.add_patch(Circle((cx, cy), 12, fc=BG, ec=INK, lw=2))
    ax.text(cx, cy + 2, "90–95%", ha="center", va="center", fontsize=16, color=INK, weight="bold")
    ax.text(cx, cy - 4, "renewable\n可再生", ha="center", va="center", fontsize=9.5, color=INK)
    ax.text(cx, 7, "new world power, last 3 years\n过去三年全球新增发电量", ha="center", fontsize=11, color=MUTED)
    ax.text(cx + 17, cy + 23, "fossil\n化石", fontsize=10, color=BROWN, ha="left")
    # right: US
    box(ax, 82, 12, 70, 54, "white", INK, lw=2)
    ax.text(117, 60, "United States 美国", ha="center", fontsize=14, color=INK, weight="bold")
    gas_plant(ax, 88, 30, 0.9)
    ax.text(95, 22, "gas for AI\ndata centers\n为 AI 数据中心\n建天然气", ha="center", va="top", fontsize=10, color=INK)
    # slow EV: snail-ish car
    ax.add_patch(FancyBboxPatch((116, 36), 22, 7, boxstyle="round,pad=0,rounding_size=2", fc=BLUE, ec=INK, lw=2))
    ax.add_patch(FancyBboxPatch((120, 43), 12, 5, boxstyle="round,pad=0,rounding_size=1.5", fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Circle((121, 36), 2.5, fc=INK)); ax.add_patch(Circle((133, 36), 2.5, fc=INK))
    ax.text(127, 39.5, "EV", ha="center", va="center", fontsize=10, color="white", weight="bold")
    ax.text(127, 29, "extremely slow\nto adopt EVs\n电动车普及\n极其缓慢", ha="center", va="top", fontsize=10, color=INK)
    save(fig, OUT / "04_world_vs_us.jpg")


# 5 ─ Europe vs US: price and security
def img_gas():
    fig = plt.figure(figsize=(12, 6.75), facecolor=BG)
    ax0 = fig.add_axes([0, 0, 1, 1]); ax0.set_xlim(0, 160); ax0.set_ylim(0, 90); ax0.axis("off")
    title(ax0, "Why Europe sees gas differently", "欧洲为何对天然气另眼相看")
    ax = fig.add_axes([0.13, 0.2, 0.42, 0.52], facecolor=BG)
    ax.barh([1, 0], [1, 6], height=0.5, color=[BLUE, ORANGE])
    ax.barh([0], [7], height=0.5, color="white", edgecolor=ORANGE, lw=2, zorder=0)
    ax.set_yticks([1, 0], ["US 美国", "Europe 欧洲"], fontsize=13, color=INK)
    ax.set_xlim(0, 8.6)
    ax.set_xticks(range(0, 8), ["0", "1×", "2×", "3×", "4×", "5×", "6×", "7×"], fontsize=11, color=MUTED)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.text(1.1, 1, "1×", va="center", fontsize=13, color=INK)
    ax.text(7.15, 0, "5–7×", va="center", fontsize=13, color=INK, weight="bold")
    ax.set_xlabel("natural-gas price, relative to the US · 天然气价格（以美国为 1）", fontsize=11, color=MUTED)
    # right reasons
    for i, (en, zh, col) in enumerate([
            ("① Price: 5–7× more", "价格：贵 5–7 倍", ORANGE),
            ("② Security: big pipelines\n    can be attacked", "安全：大型管道可能遭袭", PINK),
            ("③ Leakage: gas ≈ as dirty\n    as coal, or worse", "泄漏：天然气≈煤一样脏，甚至更糟", BROWN)]):
        y = 58 - i * 20
        box(ax0, 98, y - 7, 58, 17, "white", col, lw=2.5)
        ax0.text(101, y + 4.5, en, fontsize=11.5, color=INK, va="top")
        ax0.text(101, y - 4.5, zh, fontsize=10.5, color=MUTED, va="bottom")
    save(fig, OUT / "05_gas_europe_us.jpg")


# 6 ─ price on emissions changes the arithmetic
def img_emissions():
    fig, ax = canvas()
    title(ax, "Put a price on emissions and the math flips", "给排放定价，算术立刻翻转")
    for x, head, zh, rows, col in [
            (8, "No cost for emissions", "排放不计成本", ["gas plant ✓ cheapest", "天然气电厂 ✓ 最便宜", "emissions = €0", "排放 = 0 欧元"], BROWN),
            (58, "Cost for emissions", "计入排放成本", ["€80 per ton", "每吨 80 欧元", "efficiency wins", "效率胜出"], GREEN)]:
        box(ax, x, 10, 44, 58, "white", col, lw=3)
        box(ax, x, 58, 44, 10, col)
        ax.text(x + 22, 63, head, ha="center", va="center", fontsize=13, color="white", weight="bold")
        ax.text(x + 22, 52, zh, ha="center", va="center", fontsize=13, color=INK)
        for j, t in enumerate(rows):
            ax.text(x + 22, 42 - j * 7, t, ha="center", va="center", fontsize=12,
                    color=INK if j % 2 == 0 else MUTED)
    arrow(ax, (53, 39), (57, 39))
    # plane
    px, py = 130, 43
    ax.add_patch(Ellipse((px, py), 34, 7, fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Polygon([(px - 2, py), (px + 6, py), (px - 6, py - 11)], fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Polygon([(px - 2, py), (px + 6, py), (px - 6, py + 10)], fc=BLUE, ec=INK, lw=2))
    ax.add_patch(Polygon([(px - 17, py), (px - 12, py), (px - 17, py + 8)], fc=BLUE, ec=INK, lw=2))
    ax.text(130, 66, "Ryanair 瑞安航空", ha="center", fontsize=14, color=INK, weight="bold")
    ax.text(130, 59, "Europe's low-cost airline", ha="center", fontsize=11, color=MUTED)
    box(ax, 108, 10, 44, 18, TINT_YELLOW, INK, lw=2)
    ax.text(130, 23, "most fuel-efficient →", ha="center", fontsize=11.5, color=INK)
    ax.text(130, 18, "net income ×2 ?", ha="center", fontsize=13, color=INK, weight="bold")
    ax.text(130, 13, "燃油效率最高 → 净利润翻倍？", ha="center", fontsize=10.5, color=INK)
    save(fig, OUT / "06_price_on_emissions.jpg")


# 7 ─ the grid's rare peak
def img_grid():
    fig = plt.figure(figsize=(12, 6.75), facecolor=BG)
    ax0 = fig.add_axes([0, 0, 1, 1]); ax0.set_xlim(0, 160); ax0.set_ylim(0, 90); ax0.axis("off")
    title(ax0, "The grid is built for a peak it rarely hits", "电网按极少出现的峰值来建")
    ax = fig.add_axes([0.08, 0.17, 0.6, 0.55], facecolor=BG)
    d = np.arange(365)
    rng = np.random.default_rng(3)
    load = 55 + 10 * np.sin((d - 110) / 365 * 2 * np.pi * 2) ** 2 + rng.normal(0, 3, 365)
    load = np.clip(load, 40, 80)
    load[200] = 100; load[201] = 92; load[30] = 97
    ax.fill_between(d, 0, load, color=TINT_YELLOW, step="mid")
    ax.plot(d, load, color=BLUE, lw=1.5)
    ax.axhline(100, color=PINK, lw=2.5)
    ax.axhline(80, color=GREEN, lw=2.5, ls="--")
    ax.text(5, 103, "capacity 100% 容量上限", fontsize=11, color=PINK)
    ax.text(250, 83, "shift peaks → stay below\n挪开峰值 → 保持在此之下", fontsize=10, color=GREEN)
    ax.annotate("1–2 days a year\n一年一两天", xy=(200, 100), xytext=(110, 112), fontsize=10.5, color=INK,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8), annotation_clip=False)
    ax.set_xlim(0, 364); ax.set_ylim(0, 125)
    ax.set_xticks([0, 91, 182, 273, 364], ["Jan 1月", "Apr 4月", "Jul 7月", "Oct 10月", "Dec 12月"], fontsize=10, color=MUTED)
    ax.set_yticks([0, 50, 100], ["0", "50%", "100%"], fontsize=10, color=MUTED)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_ylabel("daily peak load 每日峰值负荷", fontsize=10.5, color=MUTED)
    box(ax0, 116, 12, 40, 58, "white", BLUE, lw=2.5)
    ax0.text(136, 63, "Five nines", ha="center", fontsize=14, color=INK, weight="bold")
    ax0.text(136, 57, "99.999% 可用", ha="center", fontsize=12, color=MUTED)
    for j, (en, zh) in enumerate([("grid information tech", "电网信息技术"), ("move or reshape demand", "调整或转移用电"),
                                  ("use idle capacity", "利用闲置容量"), ("no new gas plant", "无需新气电厂")]):
        y = 47 - j * 9
        ax0.text(119, y, "→ " + en, fontsize=10.5, color=INK)
        ax0.text(123, y - 4, zh, fontsize=10, color=MUTED)
    save(fig, OUT / "07_grid_peak.jpg")


# 8 ─ would you rather
def img_wyr():
    fig, ax = canvas()
    title(ax, "Would you rather…?", "你更愿意……？")
    qs = [("offshore wind\nor fusion?", "海上风电还是核聚变？", "Both — hold\nboth bets", "两者都押", GREEN),
          ("convince politicians\nor investors?", "说服政治家还是投资人？", "Investors", "投资人", BLUE),
          ("no A/C or\nno flying?", "不用空调还是不坐飞机？", "Keep flying, but\ncut my footprint", "想坐飞机，但要减碳", ORANGE),
          ("change the past\nor see the future?", "改变过去还是看见未来？", "See the future\n— and make it", "看见未来并实现它", PINK)]
    for i, (q, qz, a, az, col) in enumerate(qs):
        x = 5 + i * 38.5
        box(ax, x, 10, 35, 60, "white", col, lw=3)
        ax.text(x + 17.5, 62, f"Q{i+1}", ha="center", fontsize=14, color=col, weight="bold")
        ax.text(x + 17.5, 52, q, ha="center", va="center", fontsize=11, color=INK, linespacing=1.3)
        ax.text(x + 17.5, 43, qz, ha="center", va="center", fontsize=9.5, color=MUTED)
        box(ax, x + 3, 13, 29, 22, TINT_YELLOW, r=2)
        ax.text(x + 17.5, 28, a, ha="center", va="center", fontsize=11, color=INK, weight="bold", linespacing=1.2)
        ax.text(x + 17.5, 18, az, ha="center", va="center", fontsize=9.5, color=INK)
    save(fig, OUT / "08_would_you_rather.jpg")


ONLY = sys.argv[2:]  # optional: function names to draw, e.g. img_grid
for f in (img_cover, img_voters, img_lockin, img_world_us, img_gas, img_emissions, img_grid, img_wyr):
    if not ONLY or f.__name__ in ONLY:
        f()
