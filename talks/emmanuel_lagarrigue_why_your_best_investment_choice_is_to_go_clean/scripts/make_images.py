import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
"""Illustrations for 'Why your best investment choice is to go clean' (Emmanuel Lagarrigue).

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def t(ax, x, y, s, size=13, color=INK, **kw):
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x, y, s, fontsize=size, color=color, **kw)


def bus(ax, x, y, s=1.0, body=GREEN, label=None):
    box(ax, x, y, 36 * s, 14 * s, body, INK, r=2 * s)
    for i in range(4):
        box(ax, x + (3 + i * 7.5) * s, y + 7 * s, 6 * s, 5 * s, "white", INK, r=0.8, lw=1.5)
    for wx in (8, 28):
        ax.add_patch(Circle((x + wx * s, y), 3.2 * s, fc=INK, ec=INK))
        ax.add_patch(Circle((x + wx * s, y), 1.3 * s, fc="white", ec=INK, lw=1))
    if label:
        t(ax, x + 18 * s, y + 3.2 * s, label, 11 * s, "white" if body in (GREEN, INK, BLUE, BROWN) else INK)


# 1 ── cover: green-premium mindset vs value-creation mindset
def img_cover():
    fig, ax = canvas()
    title(ax, "Going clean can pay", "走向清洁，也能赚钱")
    # left card: green premium
    box(ax, 6, 6, 68, 64, "white", PINK, lw=3)
    box(ax, 6, 60, 68, 10, PINK)
    t(ax, 40, 65, "Green-premium mindset", 14, "white", weight="bold")
    t(ax, 40, 55, "绿色溢价思维", 13, INK, weight="bold")
    # paper straw
    ax.add_patch(Rectangle((20, 18), 5, 30, fc=TINT_YELLOW, ec=INK, lw=2))
    for yy in range(20, 48, 5):
        ax.plot([20, 25], [yy, yy + 2.5], color=BROWN, lw=2)
    ax.plot([25, 29], [48, 50], color=INK, lw=2)
    ax.plot([29, 29], [44, 50], color=INK, lw=0)
    t(ax, 22.5, 12.5, "paper straw\n纸吸管", 11, INK)
    # cost up
    arrow(ax, (42, 20), (42, 46), PINK, lw=4)
    t(ax, 57, 41, "pay more\n多花钱", 12, INK)
    t(ax, 57, 27, "lose comfort\n牺牲舒适", 12, MUTED)
    t(ax, 57, 14, "trade away\nconvenience\n放弃便利", 11, INK)
    # right card: value creation
    box(ax, 86, 6, 68, 64, "white", GREEN, lw=3)
    box(ax, 86, 60, 68, 10, GREEN)
    t(ax, 120, 65, "Value-creation mindset", 14, "white", weight="bold")
    t(ax, 120, 55, "价值创造思维", 13, INK, weight="bold")
    words = [("better", "更好"), ("cheaper", "更便宜"), ("faster", "更快"), ("greener", "更环保")]
    for i, (en, zh) in enumerate(words):
        yy = 45 - i * 9.5
        ax.text(95, yy, "✓", fontsize=15, color=GREEN, va="center", weight="bold")
        ax.text(101, yy, f"{en}", fontsize=13, color=INK, va="center")
        ax.text(122, yy, zh, fontsize=12, color=MUTED, va="center")
    t(ax, 120, 10, "from the get-go · 从一开始", 11, INK)
    t(ax, 80, 38, "vs", 18, INK, weight="bold")
    save(fig, OUT / "01_premium_vs_value.jpg")


# 2 ── electric vs diesel bus: costs
def img_bus_costs():
    fig, ax = canvas()
    title(ax, "Electric vs diesel bus", "电动公交车 vs 柴油公交车")
    # purchase price panel
    t(ax, 40, 66, "Purchase price · 购置价", 14, INK, weight="bold")
    base = 8
    ax.add_patch(Rectangle((14, base), 16, 30, fc=BROWN, ec=INK, lw=2))
    ax.add_patch(Rectangle((44, base), 16, 30 * 1.5, fc=GREEN, ec=INK, lw=2))
    ax.add_patch(Rectangle((44, base + 45), 16, 30 * 0.3, fc="white", ec=GREEN, lw=2, ls="--"))
    t(ax, 22, base + 34, "1×", 13, INK, weight="bold")
    t(ax, 72, base + 49, "+50–80%", 13, INK, weight="bold")
    t(ax, 22, 4, "diesel 柴油", 11, INK)
    t(ax, 52, 4, "electric 电动", 11, INK)
    # operating cost panel
    t(ax, 122, 66, "Cost to operate · 运营成本", 14, INK, weight="bold")
    ax.add_patch(Rectangle((96, base), 16, 45, fc=BROWN, ec=INK, lw=2))
    ax.add_patch(Rectangle((126, base), 16, 15, fc=GREEN, ec=INK, lw=2))
    t(ax, 104, base + 49, "1×", 13, INK, weight="bold")
    t(ax, 134, base + 23, "⅓ (3× cheaper)\n便宜三倍", 12, INK)
    t(ax, 104, 4, "diesel 柴油", 11, INK)
    t(ax, 134, 4, "electric 电动", 11, INK)
    ax.plot([84, 84], [6, 64], color=INK, lw=1.5)
    # payback badge
    box(ax, 4, 45, 32, 14, TINT_YELLOW, INK, lw=2)
    t(ax, 20, 54.5, "payback 6–7 yrs", 11, INK, weight="bold")
    t(ax, 20, 48.5, "6–7 年收回差价", 11, INK)
    t(ax, 150, 34, "no smoke\nno lost heat\n~no upkeep", 9.5, INK)
    t(ax, 150, 20, "无尾气\n无热损失\n几乎免维护", 9.5, MUTED)
    save(fig, OUT / "02_bus_costs.jpg")


# 3 ── the bus-electrification recipe
def img_recipe():
    fig, ax = canvas()
    title(ax, "The recipe for electric bus fleets", "公交车队电气化的配方")
    steps = [
        ("1", "Finance the\nbattery", "为电池融资", "removes the green\npremium for the operator", "为运营商去掉绿色溢价", ORANGE),
        ("2", "Build & run\ndepot chargers", "建设并运营\n车场充电设施", "buses charged\nevery morning", "每天早上都已充满电", BLUE),
        ("3", "Sign a 12-year\ncontract", "签订 12 年合同", "operator repays\nbattery + charging", "运营商分期偿还\n电池与充电费用", PINK),
    ]
    for i, (n, en, zh, d_en, d_zh, col) in enumerate(steps):
        x = 6 + i * 50
        box(ax, x, 22, 42, 50, "white", col, lw=3)
        ax.add_patch(Circle((x + 7, 65), 4.5, fc=col, ec=INK, lw=2))
        t(ax, x + 7, 65, n, 15, "white", weight="bold")
        t(ax, x + 25, 63, en, 13, INK, weight="bold", linespacing=1.2)
        t(ax, x + 21, 50, zh, 12, MUTED, linespacing=1.2)
        t(ax, x + 21, 38, d_en, 10.5, INK, linespacing=1.25)
        t(ax, x + 21, 28, d_zh, 10.5, MUTED, linespacing=1.25)
        if i < 2:
            arrow(ax, (x + 42.5, 47), (x + 49.5, 47), INK, lw=2.5)
    box(ax, 6, 3, 148, 14, TINT_YELLOW, INK, lw=2)
    t(ax, 80, 12.5, "Operator pays the same or less than fuel · investors earn a return", 12, INK, weight="bold")
    t(ax, 80, 6.5, "运营商支付的费用与以前的燃油开支持平甚至更少 · 投资者也获得回报", 11, INK)
    save(fig, OUT / "03_bus_recipe.jpg")


# 4 ── value is created locally
def img_value_local():
    fig, ax = canvas()
    title(ax, "The value is created locally", "价值是在本地创造的")
    rows = [("Solar farm\n太阳能电站", "panels 电池板", 25, "rest of cost: built locally 其余在本地"),
            ("Electric vehicle\n电动汽车", "battery ≤ 电池最多", 35, "rest of cost: assembled locally 其余在本地")]
    x0, W = 38, 112
    for i, (name, part, pct, rest) in enumerate(rows):
        y = 48 - i * 30
        t(ax, 19, y + 6, name, 13, INK, weight="bold", linespacing=1.3)
        w1 = W * pct / 100
        ax.add_patch(Rectangle((x0, y), w1, 12, fc=PINK, ec=INK, lw=2))
        ax.add_patch(Rectangle((x0 + w1, y), W - w1, 12, fc=GREEN, ec=INK, lw=2))
        t(ax, x0 + w1 / 2, y + 6, f"{pct}%", 15, "white", weight="bold")
        t(ax, x0 + w1 + (W - w1) / 2, y + 6, f"{100 - pct}%", 15, "white", weight="bold")
        t(ax, x0 + w1 / 2, y - 4, part, 11, INK)
        t(ax, x0 + w1 + (W - w1) / 2, y - 4, rest, 11, INK)
    t(ax, 80, 6, "share of total cost · 占总成本的比例", 11, MUTED)
    save(fig, OUT / "04_value_local.jpg")


# 5 ── software vs climate growth
def img_software_climate():
    fig, ax = canvas()
    title(ax, "Software vs climate: capital needed to grow", "软件 vs 气候：增长所需的资本")
    # left: software
    box(ax, 6, 6, 70, 64, "white", BLUE, lw=3)
    box(ax, 6, 60, 70, 10, BLUE)
    t(ax, 41, 65, "Software · 软件", 14, "white", weight="bold")
    # garage
    ax.add_patch(Polygon([(16, 38), (31, 50), (46, 38)], fc=TINT_YELLOW, ec=INK, lw=2))
    ax.add_patch(Rectangle((18, 22), 26, 16, fc=TINT_YELLOW, ec=INK, lw=2))
    for k in range(3):
        ax.add_patch(Circle((24 + k * 7, 30), 2.2, fc=BLUE, ec=INK, lw=1.5))
    t(ax, 31, 17, "a few more coders\n多几个程序员", 10.5, INK)
    t(ax, 61, 47, "network\neffects\n网络效应", 11, INK)
    arrow(ax, (50, 30), (72, 30), INK)
    t(ax, 61, 24, "IPO", 13, BLUE, weight="bold")
    t(ax, 41, 10, "little capital · 资本需求小", 11, MUTED)
    # right: climate
    box(ax, 84, 6, 70, 64, "white", GREEN, lw=3)
    box(ax, 84, 60, 70, 10, GREEN)
    t(ax, 119, 65, "Climate tech · 气候科技", 14, "white", weight="bold")
    # factory + wind turbine + panels
    ax.add_patch(Rectangle((92, 22), 22, 16, fc=TINT_GREEN, ec=INK, lw=2))
    ax.add_patch(Polygon([(92, 38), (99, 44), (99, 38), (106, 44), (106, 38), (114, 44), (114, 38)], fc=TINT_GREEN, ec=INK, lw=2))
    ax.add_patch(Rectangle((108, 38), 3, 12, fc=INK))
    ax.plot([126, 126], [22, 46], color=INK, lw=2.5)
    for ang in (90, 210, 330):
        a = np.radians(ang)
        ax.plot([126, 126 + 9 * np.cos(a)], [46, 46 + 9 * np.sin(a)], color=INK, lw=3)
    for k in range(3):
        ax.add_patch(Polygon([(134 + k * 6, 22), (139 + k * 6, 22), (141 + k * 6, 30), (136 + k * 6, 30)], fc=BLUE, ec=INK, lw=1.5))
    t(ax, 119, 16, "physical infrastructure, many years\n多年建设实体基础设施", 10.5, INK)
    t(ax, 119, 10, "lots of capital · 资本需求大", 11, MUTED)
    save(fig, OUT / "05_software_vs_climate.jpg")


# 6 ── the missing middle
def img_missing_middle():
    fig, ax = canvas()
    title(ax, "Filling the missing middle", "填补“缺失的中间阶段”")
    stages = [("Validate tech", "验证技术", "venture capital · 风险投资", BLUE),
              ("Build & scale", "建设与扩张", "?", PINK),
              ("Mature", "成熟", "public markets · 公开市场", BROWN)]
    for i, (en, zh, who, col) in enumerate(stages):
        x = 8 + i * 50
        box(ax, x, 40, 44, 26, "white" if i != 1 else TINT_YELLOW, col, lw=3)
        t(ax, x + 22, 59, en, 14, INK, weight="bold")
        t(ax, x + 22, 52, zh, 12, MUTED)
        t(ax, x + 22, 45, who if i != 1 else "the missing middle · 缺失的中间阶段", 10.5, INK)
        if i < 2:
            arrow(ax, (x + 44.5, 53), (x + 49.5, 53), INK)
    t(ax, 80, 31, "IPO arena: impatient investors\nIPO 竞技场：投资者没耐心", 9.5, PINK)
    # infrastructure capital bracket
    box(ax, 50, 4, 60, 16, GREEN, INK, lw=2)
    t(ax, 80, 15, "Patient infrastructure capital", 13, "white", weight="bold")
    t(ax, 80, 8.5, "有耐心的基础设施资本", 12, "white")
    arrow(ax, (80, 20.5), (80, 25), INK)
    t(ax, 24, 14, "business-model innovation\n> technology innovation", 10, INK)
    t(ax, 136, 14, "商业模式创新\n比技术创新更重要", 10, MUTED)
    save(fig, OUT / "06_missing_middle.jpg")


# 7 ── German heat pumps: two paths
def img_heat():
    fig, ax = canvas()
    title(ax, "Two paths to heat pumps in Germany", "德国热泵的两条路")
    # left path
    box(ax, 6, 6, 70, 64, "white", PINK, lw=3)
    box(ax, 6, 60, 70, 10, PINK)
    t(ax, 41, 65, "Break the system", 14, "white", weight="bold")
    t(ax, 41, 55, "打破体系的创业路径", 12, INK, weight="bold")
    items = [("rethink manufacturing", "重新设计制造"), ("retrain installers", "重新培训安装商"),
             ("finance homeowners", "为房主提供融资")]
    for i, (en, zh) in enumerate(items):
        yy = 46 - i * 9
        ax.text(12, yy, "•", fontsize=14, color=PINK, va="center")
        ax.text(16, yy, en, fontsize=11, color=INK, va="center")
        ax.text(52, yy, zh, fontsize=10.5, color=MUTED, va="center")
    box(ax, 12, 10, 58, 12, TINT_YELLOW, INK, lw=1.5)
    t(ax, 41, 18.5, "most stopped growing in 2024", 11, INK, weight="bold")
    t(ax, 41, 13, "多数在 2024 年停止增长", 10.5, INK)
    # right path
    box(ax, 84, 6, 70, 64, "white", GREEN, lw=3)
    box(ax, 84, 60, 70, 10, GREEN)
    t(ax, 119, 65, "Heat as a service", 14, "white", weight="bold")
    t(ax, 119, 55, "供暖即服务", 12, INK, weight="bold")
    # apartment block
    ax.add_patch(Rectangle((90, 14), 22, 36, fc=TINT_ORANGE, ec=INK, lw=2))
    for r in range(4):
        for c in range(2):
            ax.add_patch(Rectangle((93 + c * 10, 40 - r * 8), 6, 5, fc="white", ec=INK, lw=1.2))
    t(ax, 101, 10, "10-yr contract\n10 年合同", 9.5, INK)
    # boiler -> heat pump
    box(ax, 117, 34, 14, 12, BROWN, INK, lw=2)
    t(ax, 124, 40, "gas\n燃气", 9.5, "white")
    arrow(ax, (132, 40), (138, 40), INK)
    box(ax, 139, 34, 13, 12, GREEN, INK, lw=2)
    ax.add_patch(Circle((145.5, 40), 4, fc="white", ec=INK, lw=1.5))
    t(ax, 145.5, 40, "HP", 9, INK, weight="bold")
    t(ax, 134, 28, "at end of boiler life\n锅炉寿命到期时更换", 9.5, INK)
    t(ax, 134, 18, "same comfort,\nlower cost\n舒适不变，成本更低", 9.5, MUTED)
    save(fig, OUT / "07_heat_as_service.jpg")


# 8 ── not a fate: sectors
def img_sectors():
    fig, ax = canvas()
    title(ax, "Green premium is not a fate", "绿色溢价并非宿命")
    sectors = [("Geothermal", "地热发电", ORANGE), ("Long-duration\nstorage", "长时储能", BLUE),
               ("Steel", "钢铁", BROWN), ("Cement", "水泥", INK), ("Aviation", "航空", PINK),
               ("Data-center\npower & cooling", "数据中心电力与冷却", GREEN)]
    for i, (en, zh, col) in enumerate(sectors):
        cx = 30 + (i % 3) * 50
        cy = 54 - (i // 3) * 28
        box(ax, cx - 22, cy - 11, 44, 22, "white", col, lw=3)
        t(ax, cx, cy + 3.5, en, 12.5, INK, weight="bold", linespacing=1.1)
        t(ax, cx, cy - 6.5, zh, 11, MUTED)
    t(ax, 80, 7, "value creation + climate solutions  ·  价值创造 + 气候解决方案", 13, INK, weight="bold")
    save(fig, OUT / "08_not_a_fate.jpg")


if __name__ == "__main__":
    img_cover()
    img_bus_costs()
    img_recipe()
    img_value_local()
    img_software_climate()
    img_missing_middle()
    img_heat()
    img_sectors()
