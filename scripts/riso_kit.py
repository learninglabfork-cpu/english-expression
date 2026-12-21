"""Drawing helpers for Risograph-style bilingual illustrations.

Import this from a per-talk make_images.py (put this folder on sys.path):

    from riso_kit import *
    fig, ax = canvas()                       # 160 x 90 drawing units, 16:9
    title(ax, "English title", "中文标题")
    box(ax, 10, 20, 40, 40, "white", BLUE)   # "white" = unprinted paper
    ax.text(30, 40, "label\\n标签", ha="center", color=INK)
    save(fig, OUT / "01_idea.jpg")           # renders, then prints Riso-style

Colours: draw only with the ink constants below, or light tints of them (tints
become halftone dots). Avoid alpha: transparency turns into dots and breaks text.
"""
import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import (Circle, Ellipse, FancyArrowPatch, FancyBboxPatch,  # noqa: F401
                                Polygon, Rectangle, Wedge)

from riso import INKS, PAPER, risograph

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

# A CJK font so English + Chinese render in one image. Install one if missing:
#   apt-get install -y fonts-wqy-zenhei   (or fonts-noto-cjk)
_CJK = ("wqy-zenhei", "notosanscjk", "notoserifcjk", "sourcehansans", "simhei", "pingfang")
for _f in font_manager.findSystemFonts():
    if any(k in Path(_f).name.lower().replace("-", "").replace("_", "") for k in
           (c.replace("-", "") for c in _CJK)):
        font_manager.fontManager.addfont(_f)
_names = [f.name for f in font_manager.fontManager.ttflist]
_pick = [n for n in ("WenQuanYi Zen Hei", "Noto Sans CJK SC", "Noto Sans CJK JP", "Source Han Sans SC",
                     "SimHei", "PingFang SC") if n in _names]
if not _pick:
    print("riso_kit: no CJK font found; Chinese text will show as boxes")
plt.rcParams["font.family"] = _pick + ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["text.parse_math"] = False  # "$10M" is money, not a math formula
# Flat, aliased render: every pixel is one ink, so riso.py separates cleanly.
for _k in ("patch.antialiased", "lines.antialiased", "text.antialiased"):
    plt.rcParams[_k] = False

INK = INKS["black"]
BLUE = INKS["blue"]
MUTED = BLUE                 # secondary text (Chinese subtitles, captions) in blue ink
PINK = RED = INKS["fluo_pink"]
YELLOW = INKS["yellow"]
ORANGE = INKS["orange"]
GREEN = INKS["green"]
BROWN = INKS["brown"]
BG = PAPER
# Light tints that print as readable dot screens.
TINT_YELLOW = "#f6ef9a"      # good behind black text
TINT_PINK = "#f9b9d9"
TINT_ORANGE = "#fbb998"
TINT_GREEN = "#86cfa3"


def canvas(w=12, h=6.75):
    fig = plt.figure(figsize=(w, h), facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 160)
    ax.set_ylim(0, 160 * h / w)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def title(ax, en, zh, y=83):
    ax.text(80, y, en, ha="center", va="center", fontsize=21, color=INK)
    ax.text(80, y - 6, zh, ha="center", va="center", fontsize=15, color=MUTED)


def box(ax, x, y, w, h, fc, ec=None, r=2.5, lw=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec or fc, lw=lw))


def arrow(ax, p, q, color=INK, lw=2.5, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=22, color=color,
                                 lw=lw, connectionstyle=f"arc3,rad={rad}"))


def save(fig, dst):
    """Render at 2x without anti-aliasing, print Riso-style, write a half-size .jpg."""
    dst = Path(dst).with_suffix(".jpg")
    dst.parent.mkdir(parents=True, exist_ok=True)
    flat = dst.with_suffix(".flat.png")
    fig.savefig(flat, dpi=260, facecolor=BG)
    plt.close(fig)
    risograph(flat, dst)
    flat.unlink()
    print("wrote", dst)
    return dst
