"""Risograph illustrations for Bill McKibben, 'Can the sun power your entire life?'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *

import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def sun(ax, cx, cy, r=8, rays=12, ray=4):
    for k in range(rays):
        a = 2 * np.pi * k / rays
        ax.plot([cx + (r + 1.2) * np.cos(a), cx + (r + 1.2 + ray) * np.cos(a)],
                [cy + (r + 1.2) * np.sin(a), cy + (r + 1.2 + ray) * np.sin(a)], color=ORANGE, lw=3)
    ax.add_patch(Circle((cx, cy), r, fc=YELLOW, ec=ORANGE, lw=2.5))


def panel(ax, x, y, w, h, cols=4, rows=3, tilt=0):
    """Solar panel as a grid of blue cells; tilt shifts the top edge right."""
    for i in range(cols):
        for j in range(rows):
            x0 = x + i * w / cols + j * tilt / rows
            y0 = y + j * h / rows
            ax.add_patch(Polygon([(x0, y0), (x0 + w / cols, y0),
                                  (x0 + w / cols + tilt / rows, y0 + h / rows),
                                  (x0 + tilt / rows, y0 + h / rows)], fc=BLUE, ec="white", lw=1.5))


def label(ax, x, y, en, zh, size=12, color=INK, ha="center"):
    ax.text(x, y, en, ha=ha, va="center", fontsize=size, color=color)
    ax.text(x, y - 4.2, zh, ha=ha, va="center", fontsize=size - 1, color=MUTED)


# 1 - cover: one sun, one roof, everything plugged in
def img_cover():
    fig, ax = canvas()
    title(ax, "Can the sun power your entire life?", "太阳能为你的整个生活供能吗？")
    sun(ax, 22, 58, r=9)
    for dy in (-6, 0, 6):
        arrow(ax, (34, 56 + dy * 0.6), (55, 46 + dy), color=ORANGE, lw=2.5)
    # house
    ax.add_patch(Rectangle((58, 12), 40, 26, fc=TINT_YELLOW, ec=INK, lw=2))
    ax.add_patch(Polygon([(54, 38), (78, 58), (102, 38)], fc=BROWN, ec=INK, lw=2))
    # panels on the roof (along the left slope)
    for k in range(3):
        bx, by = 59 + k * 6, 42 + k * 5
        ax.add_patch(Polygon([(bx, by), (bx + 5, by + 4.2), (bx + 9, by + 0.8), (bx + 4, by - 3.4)],
                             fc=BLUE, ec="white", lw=1.2))
    ax.add_patch(Rectangle((74, 12), 8, 13, fc="white", ec=INK, lw=2))
    # cord to devices
    ax.plot([98, 106, 106], [22, 22, 8], color=INK, lw=2.5)
    ax.plot([106, 150], [8, 8], color=INK, lw=2.5)
    # car
    ax.add_patch(FancyBboxPatch((110, 13), 18, 7, boxstyle="round,pad=0,rounding_size=2", fc=GREEN, ec=INK, lw=2))
    ax.add_patch(Polygon([(113, 20), (116, 25), (124, 25), (127, 20)], fc=GREEN, ec=INK, lw=2))
    ax.add_patch(Circle((114, 13), 2.2, fc=INK)); ax.add_patch(Circle((124, 13), 2.2, fc=INK))
    ax.plot([119, 119], [8, 13], color=INK, lw=2)
    # bike
    ax.add_patch(Circle((135, 16), 3.2, fc="none", ec=PINK, lw=2.5))
    ax.add_patch(Circle((145, 16), 3.2, fc="none", ec=PINK, lw=2.5))
    ax.plot([135, 139, 145, 141, 135], [16, 22, 16, 16, 16], color=PINK, lw=2.5)
    ax.plot([140, 140], [8, 16], color=INK, lw=2)
    # tablet
    ax.add_patch(FancyBboxPatch((132, 30), 13, 17, boxstyle="round,pad=0,rounding_size=1.5", fc=INK, ec=INK, lw=2))
    ax.add_patch(Rectangle((133.5, 32), 10, 13, fc=TINT_YELLOW))
    ax.plot([138.5, 138.5, 150, 150], [30, 26, 26, 8], color=INK, lw=2)
    ax.text(118, 29, "car · bike · iPad\n汽车 · 自行车 · iPad", ha="center", fontsize=11, color=INK)
    label(ax, 22, 39, "free sunlight", "免费的阳光", size=13)
    ax.text(80, 3.5, "“Energy from heaven, not from hell.”  能源来自天堂，而非地狱", ha="center",
            fontsize=13, color=INK)
    save(fig, OUT / "01_sun_powered_life.jpg")


# 2 - one percent of sunlight is enough; 93 million miles away
def img_one_percent():
    fig, ax = canvas()
    title(ax, "1% of the sunlight is more than enough", "只要 1% 的阳光就绰绰有余")
    # 10x10 grid: 100 squares of sunlight falling on Earth, 1 used
    x0, y0, s = 14, 10, 5.2
    for i in range(10):
        for j in range(10):
            used = (i == 9 and j == 9)
            ax.add_patch(Rectangle((x0 + i * s, y0 + j * s), s - 0.8, s - 0.8,
                                   fc=ORANGE if used else TINT_YELLOW, ec=ORANGE if used else YELLOW, lw=1))
    arrow(ax, (75, 62), (x0 + 9.5 * s + 1.5, y0 + 9.5 * s), color=ORANGE, rad=0.25)
    ax.text(77, 65, "use just 1 square\n只用 1 格", ha="left", va="center", fontsize=12, color=INK)
    # right: what 1% powers
    box(ax, 82, 14, 66, 40, "white", GREEN, lw=3)
    ax.text(115, 47, "→ enough power for everything", ha="center", fontsize=13, color=INK)
    ax.text(115, 42.5, "humans ever dreamed of", ha="center", fontsize=13, color=INK)
    ax.text(115, 37, "足以满足人类梦想过的一切", ha="center", fontsize=12, color=MUTED)
    ax.plot([88, 142], [32, 32], color=GREEN, lw=1.5)
    sun(ax, 94, 23, r=3.5, rays=10, ray=2)
    ax.text(101, 25.5, "93 million miles away", ha="left", fontsize=12, color=INK)
    ax.text(101, 20.5, "远在 9300 万英里之外", ha="left", fontsize=11, color=MUTED)
    ax.text(48, 3.5, "each square = 1% of daily sunlight   每格 = 每日阳光的 1%", ha="center",
            fontsize=11, color=INK)
    save(fig, OUT / "02_one_percent.jpg")


# 3 - photons -> silicon (sand) -> electricity
def img_how_panel_works():
    fig, ax = canvas()
    title(ax, "How a solar panel catches the sun", "太阳能板如何捕捉阳光")
    sun(ax, 16, 52, r=7)
    label(ax, 16, 34, "sunlight", "阳光")
    # photons as dots travelling
    for k, (px, py) in enumerate([(30, 56), (36, 52), (42, 48), (33, 46), (39, 42)]):
        ax.add_patch(Circle((px, py), 1.5, fc=ORANGE, ec=INK, lw=1))
    label(ax, 38, 34, "photons", "光子")
    arrow(ax, (46, 47), (56, 44))
    # panel
    panel(ax, 58, 30, 34, 26, cols=4, rows=4, tilt=8)
    label(ax, 79, 24, "silicon cells", "硅电池片")
    arrow(ax, (101, 43), (113, 43))
    # bolt
    ax.add_patch(Polygon([(124, 60), (116, 42), (123, 42), (118, 28), (132, 48), (125, 48), (130, 60)],
                         fc=YELLOW, ec=INK, lw=2))
    label(ax, 124, 22, "electricity", "电")
    # sand note
    box(ax, 30, 3, 100, 12, TINT_YELLOW, ec=BROWN, lw=2)
    for k in range(40):
        rng = np.random.default_rng(k)
        ax.add_patch(Circle((34 + rng.random() * 12, 5.5 + rng.random() * 7), 0.5, fc=BROWN))
    ax.text(50, 11, "Sand from the beach is silicon.", ha="left", va="center", fontsize=12, color=INK)
    ax.text(50, 6.5, "海滩上的沙子就是硅。", ha="left", va="center", fontsize=11, color=INK)
    save(fig, OUT / "03_how_panel_works.jpg")


# 4 - store the noon sun for the night; real examples
def img_store_sunshine():
    fig, ax = canvas()
    title(ax, "Store noon sunshine for the night", "把正午的阳光存起来，夜里用")
    # day panel
    box(ax, 6, 30, 46, 40, TINT_YELLOW, ec=ORANGE, lw=3)
    sun(ax, 18, 58, r=5, ray=2.5)
    panel(ax, 26, 38, 20, 12, cols=4, rows=2, tilt=4)
    ax.text(29, 64, "midday 中午", ha="left", fontsize=12, color=INK)
    # battery
    ax.add_patch(Rectangle((64, 36), 22, 28, fc="white", ec=INK, lw=2.5))
    ax.add_patch(Rectangle((71, 64), 8, 3, fc=INK))
    for k in range(4):
        ax.add_patch(Rectangle((67, 39 + k * 6), 16, 4.5, fc=GREEN))
    ax.text(75, 32, "battery 电池", ha="center", fontsize=12, color=INK)
    arrow(ax, (53, 50), (62, 50), color=ORANGE)
    arrow(ax, (88, 50), (97, 50), color=BLUE)
    # night panel
    box(ax, 98, 30, 56, 40, BLUE, lw=3)
    ax.add_patch(Circle((112, 60), 5, fc=YELLOW))
    ax.add_patch(Circle((114.5, 61.5), 4.5, fc=BLUE))
    ax.add_patch(Rectangle((128, 36), 18, 16, fc=YELLOW, ec=INK, lw=2))
    ax.add_patch(Polygon([(125, 52), (137, 62), (149, 52)], fc=INK))
    ax.text(102, 40, "night\n夜晚", ha="left", fontsize=12, color="white")
    # facts
    facts = [("California", "加州", ">100% renewable\nfor long stretches of the day", "白天很长时段可再生电力\n超过 100%"),
             ("Australia", "澳大利亚", "3 free hours of power\nevery afternoon", "每天下午\n3 小时免费用电"),
             ("Pakistan", "巴基斯坦", "cheap Chinese panels,\nself-installed via YouTube", "便宜的中国太阳能板，\n看 YouTube 自己安装")]
    for i, (en, zh, d_en, d_zh) in enumerate(facts):
        x = 6 + i * 50
        ax.text(x, 24, f"{en} · {zh}", ha="left", va="center", fontsize=12, color=PINK if i != 1 else ORANGE)
        ax.text(x, 16.5, d_en, ha="left", va="center", fontsize=10, color=INK, linespacing=1.25)
        ax.text(x, 6.5, d_zh, ha="left", va="center", fontsize=10, color=MUTED, linespacing=1.25)
    save(fig, OUT / "04_store_sunshine.jpg")


# 5 - 700,000 years of setting things on fire
def img_fire_timeline():
    fig, ax = canvas()
    title(ax, "700,000 years of setting things on fire", "人类烧东西的 70 万年")
    ax.plot([8, 152], [40, 40], color=INK, lw=3)
    stages = [
        (20, "Wood", "木头", "~700,000 years ago\n约 70 万年前", BROWN),
        (75, "Coal · oil · gas", "煤 · 石油 · 天然气", "a few hundred years ago\nIndustrial Revolution\n几百年前 · 工业革命", INK),
        (135, "Sunlight", "阳光", "now · the new world\n如今 · 新世界", ORANGE),
    ]
    for x, en, zh, when, col in stages:
        ax.add_patch(Circle((x, 40), 2.2, fc=col))
        if en == "Sunlight":
            sun(ax, x, 56, r=6, ray=3)
        else:
            # flame
            ax.add_patch(Polygon([(x - 6, 47), (x - 4, 58), (x - 1, 54), (x, 66), (x + 2, 55), (x + 4, 59),
                                  (x + 6, 47)], fc=ORANGE, ec=INK, lw=1.5))
            ax.add_patch(Polygon([(x - 3, 47), (x, 57), (x + 3, 47)], fc=YELLOW))
            ax.add_patch(Rectangle((x - 8, 44), 16, 3, fc=col if col != INK else "#555555", ec=INK, lw=1.5))
        ax.text(x, 33, en, ha="center", fontsize=13, color=INK)
        ax.text(x, 28, zh, ha="center", fontsize=12, color=MUTED)
        ax.text(x, 18, when, ha="center", va="center", fontsize=10, color=INK, linespacing=1.3)
    ax.text(107, 48, "switch  转向", ha="center", fontsize=11, color=PINK)
    arrow(ax, (96, 44), (118, 44), color=PINK)
    ax.text(80, 4.5, "Old world: burn things.  New world: bask in sunlight.   旧世界：烧东西；新世界：沐浴阳光。",
            ha="center", fontsize=11, color=INK)
    save(fig, OUT / "05_fire_timeline.jpg")


# 6 - every tenth of a degree = 100 million people
def img_tenth_degree():
    fig, ax = canvas()
    title(ax, "Every tenth of a degree matters", "每一个十分之一度都很重要")
    # thermometer scale of tenths
    ax.add_patch(FancyBboxPatch((10, 14), 10, 52, boxstyle="round,pad=0,rounding_size=4", fc="white", ec=INK, lw=2))
    ax.add_patch(Circle((15, 14), 6, fc=PINK, ec=INK, lw=2))
    ax.add_patch(Rectangle((13, 14), 4, 40, fc=PINK))
    for k in range(9):
        ax.plot([20, 23], [20 + k * 5, 20 + k * 5], color=INK, lw=1.5)
    ax.text(25, 54, "+0.1 °C", ha="left", va="center", fontsize=12, color=INK)
    arrow(ax, (38, 54), (52, 50))
    # people move from safe to perilous zone
    box(ax, 55, 16, 40, 44, TINT_GREEN, ec=GREEN, lw=3)
    box(ax, 110, 16, 42, 44, TINT_ORANGE, ec=PINK, lw=3)
    ax.text(75, 63, "relatively safe  相对安全", ha="center", fontsize=11, color=INK)
    ax.text(131, 63, "relatively perilous  相对危险", ha="center", fontsize=11, color=INK)
    def person(x, y, c):
        ax.add_patch(Circle((x, y + 4), 1.4, fc=c))
        ax.add_patch(Rectangle((x - 1.2, y - 1), 2.4, 4, fc=c))
    for i in range(6):
        for j in range(4):
            person(60 + i * 6, 22 + j * 9, INK)
    for i in range(6):
        for j in range(2):
            person(116 + i * 6, 22 + j * 9, INK)
    arrow(ax, (96, 38), (109, 38), color=PINK, lw=3)
    box(ax, 114, 39, 34, 18, "white", ec=PINK, lw=2)
    ax.text(131, 51.5, "100 million people\nper +0.1 °C", ha="center", va="center", fontsize=11, color=INK)
    ax.text(131, 43, "每升温 0.1 °C · 1 亿人", ha="center", va="center", fontsize=11, color=INK)
    ax.text(80, 6, "Not stopping warming — too late — but shaving tenths of a degree off it.",
            ha="center", fontsize=11, color=INK)
    ax.text(80, 1.8, "不是阻止变暖（已太晚），而是让升温少零点几度。", ha="center", fontsize=11, color=MUTED)
    save(fig, OUT / "06_tenth_degree.jpg")


# 7 - oil travels through chokepoints; sunlight doesn't
def img_hormuz():
    fig, ax = canvas()
    title(ax, "Sunlight never passes the Strait of Hormuz", "阳光不经过霍尔木兹海峡")
    # top: oil route
    box(ax, 6, 44, 148, 26, "white", ec=INK, lw=2)
    ax.text(10, 66, "Oil & gas 石油与天然气", ha="left", va="center", fontsize=12, color=INK)
    # tanker -> narrow strait -> pump, with conflict marks
    ax.add_patch(Polygon([(14, 52), (32, 52), (36, 57), (10, 57)], fc=INK))
    ax.add_patch(Rectangle((24, 57), 5, 4, fc=INK))
    ax.plot([38, 64], [54, 54], color=INK, lw=2.5, ls=(0, (3, 2)))
    ax.add_patch(Polygon([(66, 46), (80, 52), (80, 46)], fc=BROWN))
    ax.add_patch(Polygon([(66, 62), (80, 56), (80, 62)], fc=BROWN))
    ax.plot([81, 112], [54, 54], color=INK, lw=2.5, ls=(0, (3, 2)))
    ax.text(73, 64.5, "Strait of Hormuz · 霍尔木兹海峡", ha="center", fontsize=10, color=INK)
    for cx in (92, 100):
        ax.plot([cx - 2.5, cx + 2.5], [57, 61], color=PINK, lw=3)
        ax.plot([cx - 2.5, cx + 2.5], [61, 57], color=PINK, lw=3)
    ax.text(96, 49, "wars · 战争", ha="center", fontsize=10, color=PINK)
    ax.add_patch(Rectangle((116, 47), 10, 13, fc=PINK, ec=INK, lw=2))
    ax.text(121, 62, "$", ha="center", fontsize=13, color=INK)
    ax.text(140, 54, "pay every\ntime\n每次都付钱", ha="center", va="center", fontsize=10, color=INK)
    # bottom: sunlight route
    box(ax, 6, 6, 148, 32, TINT_YELLOW, ec=ORANGE, lw=2)
    ax.text(10, 34, "Sunlight 阳光", ha="left", va="center", fontsize=12, color=INK)
    sun(ax, 22, 19, r=6, ray=3)
    arrow(ax, (34, 19), (108, 19), color=ORANGE, lw=3)
    ax.text(71, 24, "93 million miles, straight · 9300 万英里，一路直达", ha="center", fontsize=11, color=INK)
    ax.text(71, 12, "no pipelines, no tankers, no borders", ha="center", fontsize=10, color=INK)
    ax.text(71, 8.2, "无管道 · 无油轮 · 无国界", ha="center", fontsize=10, color=MUTED)
    panel(ax, 112, 12, 18, 12, cols=3, rows=2, tilt=4)
    ax.text(142, 18, "free\n免费", ha="center", va="center", fontsize=12, color=INK)
    save(fig, OUT / "07_hormuz.jpg")


# 8 - nobody owns the sun: pay once vs pay forever
def img_buy_once():
    fig, ax = canvas()
    title(ax, "Does anybody own the sun?", "有人拥有太阳吗？")
    years = np.arange(0, 11)
    gas = 1.0 * years
    solar = np.full_like(years, 3.0, dtype=float)
    sub = fig.add_axes([0.12, 0.17, 0.46, 0.58], facecolor=BG)
    sub.plot(years, gas, color=PINK, lw=4)
    sub.plot(years, solar, color=BLUE, lw=4)
    sub.set_xlim(0, 10); sub.set_ylim(0, 11)
    sub.set_xticks([0, 5, 10]); sub.set_yticks([])
    sub.set_xlabel("years 年", fontsize=11, color=INK)
    sub.set_ylabel("money spent 花费", fontsize=11, color=INK)
    for s in ("top", "right"):
        sub.spines[s].set_visible(False)
    sub.text(0.4, 7.4, "gas & oil: buy\nit again and again\n油气：一买再买", fontsize=10, color=INK)
    sub.text(5.6, 1.0, "solar: pay once for\nthe panel · 太阳能：\n买板子只付一次", fontsize=10, color=INK)
    sub.text(0.3, 10.2, "illustrative · 示意", fontsize=9, color=MUTED)
    # right: the plug card
    box(ax, 102, 14, 52, 50, "white", ec=GREEN, lw=3)
    sun(ax, 116, 52, r=4.5, ray=2.5)
    ax.text(124, 54, "delivered free", ha="left", va="center", fontsize=12, color=INK)
    ax.text(124, 49.5, "免费送达", ha="left", va="center", fontsize=11, color=MUTED)
    # plug
    ax.add_patch(FancyBboxPatch((118, 26), 16, 12, boxstyle="round,pad=0,rounding_size=2", fc=INK))
    ax.add_patch(Rectangle((122, 38), 2, 5, fc=INK)); ax.add_patch(Rectangle((128, 38), 2, 5, fc=INK))
    ax.plot([126, 126, 140], [26, 21, 21], color=INK, lw=2.5)
    ax.text(128, 9.5, "Anything with a plug\ncan run from the sun.", ha="center", va="center", fontsize=11, color=INK)
    ax.text(128, 3, "任何带插头的东西都能靠太阳运转。", ha="center", va="center", fontsize=10, color=MUTED)
    save(fig, OUT / "08_buy_once.jpg")


if __name__ == "__main__":
    img_cover()
    img_one_percent()
    img_how_panel_works()
    img_store_sunshine()
    img_fire_timeline()
    img_tenth_degree()
    img_hormuz()
    img_buy_once()
