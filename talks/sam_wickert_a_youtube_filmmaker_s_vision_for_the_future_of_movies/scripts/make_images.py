import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
from riso_kit import *
"""Illustrations for Sam Wickert's TED talk 'A YouTube filmmaker's vision for the future of movies'.

Usage: python talks/<slug>/scripts/make_images.py <out_dir>
"""
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "images")
OUT.mkdir(parents=True, exist_ok=True)


def slot_machine(ax, x, y, s=1.0):
    """A slot machine whose reels say ? ? ?, with a pull lever on the right."""
    box(ax, x, y, 30 * s, 34 * s, PINK, INK, r=3)
    box(ax, x + 3 * s, y + 14 * s, 24 * s, 12 * s, "white", INK, r=1.5)
    for i in range(3):
        ax.text(x + (7 + i * 8) * s, y + 20 * s, "?", ha="center", va="center",
                fontsize=20 * s, color=INK, weight="bold")
    ax.plot([x + 30 * s, x + 35 * s, x + 35 * s], [y + 14 * s, y + 14 * s, y + 32 * s], color=INK, lw=3)
    ax.add_patch(Circle((x + 35 * s, y + 33 * s), 2.2 * s, fc=ORANGE, ec=INK, lw=2))
    box(ax, x + 5 * s, y + 4 * s, 20 * s, 6 * s, TINT_YELLOW, INK, r=1)


def camera(ax, x, y, s=1.0, col=BLUE):
    """Film camera: body, two reels on top, lens on the right."""
    box(ax, x, y, 22 * s, 13 * s, col, INK, r=1.5)
    ax.add_patch(Circle((x + 6 * s, y + 18 * s), 5 * s, fc="white", ec=INK, lw=2))
    ax.add_patch(Circle((x + 16 * s, y + 18 * s), 5 * s, fc="white", ec=INK, lw=2))
    ax.add_patch(Circle((x + 6 * s, y + 18 * s), 1.2 * s, fc=INK))
    ax.add_patch(Circle((x + 16 * s, y + 18 * s), 1.2 * s, fc=INK))
    ax.add_patch(Polygon([(x + 22 * s, y + 4 * s), (x + 29 * s, y + 1 * s), (x + 29 * s, y + 12 * s),
                          (x + 22 * s, y + 9 * s)], fc=INK))


def stick(ax, cx, cy, s=1.0, col=INK, pose=0, dots=False):
    """Simple figure; pose 1 = arm waving. dots=True adds mocap markers."""
    ax.add_patch(Circle((cx, cy + 9 * s), 3 * s, fc=TINT_PINK, ec=col, lw=2))
    ax.plot([cx, cx], [cy + 6 * s, cy - 3 * s], color=col, lw=3)
    ax.plot([cx, cx - 4 * s], [cy - 3 * s, cy - 11 * s], color=col, lw=3)
    ax.plot([cx, cx + 4 * s], [cy - 3 * s, cy - 11 * s], color=col, lw=3)
    ax.plot([cx, cx - 5 * s], [cy + 4 * s, cy - 2 * s], color=col, lw=3)
    if pose:
        ax.plot([cx, cx + 5 * s, cx + 7 * s], [cy + 4 * s, cy + 6 * s, cy + 12 * s], color=col, lw=3)
        pts = [(cx + 7 * s, cy + 12 * s)]
    else:
        ax.plot([cx, cx + 5 * s], [cy + 4 * s, cy - 2 * s], color=col, lw=3)
        pts = [(cx + 5 * s, cy - 2 * s)]
    if dots:
        pts += [(cx, cy + 6 * s), (cx, cy - 3 * s), (cx - 4 * s, cy - 11 * s), (cx + 4 * s, cy - 11 * s),
                (cx - 5 * s, cy - 2 * s)]
        for p in pts:
            ax.add_patch(Circle(p, 1.1 * s, fc=GREEN, ec=INK, lw=1))


# 1 ─ cover: control + AI = best of both worlds
def img_cover():
    fig, ax = canvas()
    title(ax, "Don't pull the lever. Direct the AI.", "别去拉老虎机，去导演 AI")
    # left: slot machine (crossed out)
    slot_machine(ax, 6, 22, 1.0)
    ax.text(21, 16, "text prompt\n文字提示词", ha="center", va="top", fontsize=12, color=INK, linespacing=1.3)
    ax.plot([4, 44], [20, 60], color=ORANGE, lw=5)
    ax.text(25, 66, "slot machine · 碰运气", ha="center", fontsize=12, color=PINK, weight="bold")
    # middle: 3D control + AI
    box(ax, 54, 14, 52, 56, TINT_YELLOW, INK, r=3)
    camera(ax, 58, 46, 0.7, BLUE)
    stick(ax, 92, 55, 0.8, INK, pose=1, dots=True)
    ax.text(80, 38, "3D control", ha="center", fontsize=14, color=INK, weight="bold")
    ax.text(80, 33, "camera · lights · body capture", ha="center", fontsize=10.5, color=INK)
    ax.text(80, 28.5, "镜头 · 灯光 · 身体捕捉", ha="center", fontsize=10.5, color=BLUE)
    ax.text(80, 21.5, "+  AI efficiency  AI 的效率", ha="center", fontsize=12.5, color=GREEN, weight="bold")
    arrow(ax, (107, 42), (118, 42), INK, lw=3)
    # right: film frame
    box(ax, 120, 22, 36, 40, INK, INK, r=1.5)
    for i in range(5):
        ax.add_patch(Rectangle((122 + i * 7, 58), 3.5, 2.5, fc="white", lw=0))
        ax.add_patch(Rectangle((122 + i * 7, 23.5), 3.5, 2.5, fc="white", lw=0))
    box(ax, 123, 29, 30, 27, YELLOW, YELLOW, r=0.5)
    ax.add_patch(Polygon([(123, 29), (133, 45), (140, 37), (148, 49), (153, 42), (153, 29)], fc=GREEN, lw=0))
    ax.add_patch(Circle((146, 51), 3, fc=ORANGE, lw=0))
    stick(ax, 133, 38, 0.6, INK, pose=1)
    ax.text(138, 16, "your movie\n你的电影", ha="center", va="top", fontsize=12, color=INK, linespacing=1.3)
    ax.text(80, 5, "the best of both worlds · 两全其美", ha="center", fontsize=14, color=BLUE, weight="bold")
    save(fig, OUT / "01_best_of_both_worlds.jpg")


# 2 ─ prompting is a slot machine; Chalk Warfare is curated
def img_slot_vs_curated():
    fig, ax = canvas()
    title(ax, "Typing a prompt is pulling a slot machine", "输入提示词就像拉老虎机")
    # left panel
    box(ax, 6, 8, 70, 62, "white", PINK, lw=3)
    slot_machine(ax, 12, 26, 0.9)
    ax.text(58, 54, "prompt + refs\n提示词 + 参考图", ha="center", va="center", fontsize=11.5, color=INK, linespacing=1.4)
    ax.text(58, 38, "result: “mid”\n结果：很平庸", ha="center", va="center", fontsize=12, color=PINK,
            weight="bold", linespacing=1.4)
    ax.text(41, 15, "no curation, no control\n没有打磨，没有掌控", ha="center", va="center", fontsize=12,
            color=INK, linespacing=1.4)
    # right panel
    box(ax, 84, 8, 70, 62, "white", BLUE, lw=3)
    camera(ax, 90, 34, 0.9, BLUE)
    # chalk drawn objects: a chalk star and squiggle
    star = [(130 + 8 * np.cos(a) * (1 if k % 2 == 0 else 0.45), 46 + 8 * np.sin(a) * (1 if k % 2 == 0 else 0.45))
            for k, a in enumerate(np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, 11)[:-1])]
    ax.add_patch(Polygon(star, fc=YELLOW, ec=INK, lw=2))
    ax.text(130, 32, "Chalk Warfare\n《粉笔大战》", ha="center", va="center", fontsize=12, color=INK,
            weight="bold", linespacing=1.4)
    ax.text(119, 21, "350 million viewers · 3.5 亿观众", ha="center", fontsize=11.5, color=BLUE, weight="bold")
    ax.text(119, 13, "curated art style · 精心打磨的风格", ha="center", fontsize=11.5, color=INK)
    save(fig, OUT / "02_slot_machine_vs_curated.jpg")


# 3 ─ script → thousands of decisions → video
def img_decisions():
    fig, ax = canvas()
    title(ax, "Filmmaking was always “text-to-video”", "拍电影一直都是“文生视频”")
    # script
    box(ax, 6, 26, 26, 34, "white", INK, r=1)
    for i in range(6):
        ax.plot([10, 28 - (i % 3) * 3], [54 - i * 4.5, 54 - i * 4.5], color=INK, lw=2)
    ax.text(19, 19, "script\n剧本", ha="center", va="top", fontsize=13, color=INK, linespacing=1.3)
    arrow(ax, (34, 43), (44, 43))
    # filmmaker in the middle with decisions
    box(ax, 46, 10, 68, 60, TINT_YELLOW, INK, r=3)
    ax.text(80, 64, "the filmmaker in the middle · 中间的电影人", ha="center", fontsize=12, color=INK, weight="bold")
    stick(ax, 80, 36, 1.1, INK)
    tags = [("directing", "导演", 58, 52), ("camera", "摄影", 102, 52), ("lighting", "灯光", 58, 33),
            ("VFX", "视觉特效", 102, 33), ("acting", "表演", 61, 17), ("editing", "剪辑", 99, 17)]
    for en, zh, x, y in tags:
        box(ax, x - 9, y - 4, 18, 8, "white", BLUE, r=1.5, lw=1.5)
        ax.text(x, y + 1.3, en, ha="center", va="center", fontsize=9.5, color=INK)
        ax.text(x, y - 2, zh, ha="center", va="center", fontsize=8.5, color=BLUE)
    ax.text(80, 4, "× thousands of decisions · 成千上万个决定", ha="center", va="center", fontsize=13,
            color=PINK, weight="bold")
    arrow(ax, (116, 43), (126, 43))
    # video frame
    box(ax, 128, 30, 28, 26, BLUE, INK, r=1.5)
    ax.add_patch(Polygon([(138, 36), (138, 50), (149, 43)], fc="white", lw=0))
    ax.text(142, 23, "video\n视频", ha="center", va="top", fontsize=13, color=INK, linespacing=1.3)
    save(fig, OUT / "03_thousands_of_decisions.jpg")


# 4 ─ 400 VFX shots in two weeks = the whole of The Matrix
def img_400_shots():
    fig, ax = canvas()
    title(ax, "400 VFX shots in two weeks", "两周完成 400 个特效镜头")
    # 20 x 20 grid of shots
    for i in range(400):
        r, c = divmod(i, 20)
        ax.add_patch(Rectangle((8 + c * 2.6, 10 + r * 2.6), 2.0, 2.0, fc=ORANGE, lw=0))
    ax.text(34, 5, "each square = 1 shot · 每格 = 1 个镜头", ha="center", fontsize=10.5, color=INK)
    ax.text(75, 47, "=", ha="center", va="center", fontsize=40, color=INK, weight="bold")
    box(ax, 90, 34, 64, 28, TINT_YELLOW, INK, r=2)
    ax.text(122, 54, "≈ all the VFX shots in", ha="center", fontsize=12.5, color=INK)
    ax.text(122, 46, "The Matrix", ha="center", fontsize=19, color=GREEN, weight="bold")
    ax.text(122, 38.5, "整部《黑客帝国》的特效镜头数", ha="center", fontsize=11.5, color=BLUE)
    box(ax, 90, 10, 64, 18, "white", PINK, r=2, lw=2.5)
    ax.text(122, 22, "for MrBeast · 为野兽先生制作", ha="center", fontsize=12, color=INK, weight="bold")
    ax.text(122, 14.5, "every two weeks · 每两周一次", ha="center", fontsize=12, color=PINK, weight="bold")
    save(fig, OUT / "04_400_shots.jpg")


# 5 ─ The Last of Us previs over Zoom
def img_pipeline():
    fig, ax = canvas()
    title(ax, "A film studio on a Zoom call", "在 Zoom 通话里搭起的影棚")
    ax.text(80, 70, "previs for HBO's “The Last of Us”, 2021 · 2021 年为 HBO《最后生还者》做预演",
            ha="center", fontsize=11, color=INK)
    steps = [("motion capture", "动作捕捉", GREEN), ("body capture", "身体捕捉", GREEN),
             ("camera capture", "摄影机捕捉", GREEN)]
    for i, (en, zh, col) in enumerate(steps):
        y = 50 - i * 16
        box(ax, 6, y, 34, 12, "white", col, r=2, lw=2.5)
        ax.text(23, y + 8, en, ha="center", va="center", fontsize=11.5, color=INK)
        ax.text(23, y + 3.5, zh, ha="center", va="center", fontsize=11, color=BLUE)
        arrow(ax, (41, y + 6), (55, 40), INK, lw=2)
    # game engine
    box(ax, 57, 28, 34, 24, YELLOW, INK, r=2)
    ax.text(74, 44, "game engine", ha="center", va="center", fontsize=13, color=INK, weight="bold")
    ax.text(74, 36, "游戏引擎（实时）", ha="center", va="center", fontsize=12, color=INK, weight="bold")
    arrow(ax, (93, 40), (105, 40), INK, lw=3)
    # zoom laptop with execs
    box(ax, 107, 30, 44, 28, INK, INK, r=1.5)
    box(ax, 109, 32, 40, 24, "white", "white", r=0.5)
    for k in range(4):
        cx, cy = 118 + (k % 2) * 20, 50 - (k // 2) * 11
        box(ax, cx - 8, cy - 4.5, 16, 9, TINT_YELLOW, BLUE, r=0.5, lw=1.2)
        ax.add_patch(Circle((cx, cy + 0.5), 2.2, fc=TINT_PINK, ec=INK, lw=1.2))
    ax.add_patch(Polygon([(103, 30), (155, 30), (158, 26), (100, 26)], fc=INK))
    ax.text(129, 20, "executives on Zoom · 通过 Zoom 看的高管", ha="center", fontsize=11, color=INK)
    ax.text(129, 12, "biggest fear: Wi-Fi going out!\n最担心的：网络断掉！", ha="center", va="center",
            fontsize=11, color=PINK, weight="bold", linespacing=1.4)
    ax.text(40, 6, "decades of film tech, pulled together · 几十年的电影技术整合在一起", ha="center",
            fontsize=10.5, color=BLUE)
    save(fig, OUT / "05_last_of_us_pipeline.jpg")


# 6 ─ the divide between 3D reference and final pixels, bridged by AI
def img_divide():
    fig, ax = canvas()
    title(ax, "Closing the divide", "缩小中间的鸿沟")
    labels = [("text script", "文字剧本", 6), ("3D reference", "3D 参考", 50), ("final pixels", "最终画面", 118)]
    # script
    box(ax, 8, 36, 24, 26, "white", INK, r=1)
    for i in range(5):
        ax.plot([11, 29 - (i % 2) * 4], [57 - i * 4.2, 57 - i * 4.2], color=INK, lw=2)
    arrow(ax, (34, 49), (44, 49))
    # 3D reference: wireframe box + grey figure
    box(ax, 46, 36, 34, 26, "white", BLUE, r=1, lw=2.5)
    for gx in range(50, 80, 6):
        ax.plot([gx, gx + 3], [38, 46], color=BLUE, lw=1.2)
    ax.plot([48, 78], [42, 42], color=BLUE, lw=1.2)
    stick(ax, 63, 50, 0.6, BLUE, pose=1, dots=True)
    # the gap
    ax.add_patch(Rectangle((84, 30), 26, 36, fc=TINT_PINK, lw=0))
    box(ax, 87, 41, 20, 14, "white", INK, r=1.5, lw=1.5)
    ax.text(97, 51, "the divide", ha="center", va="center", fontsize=11, color=INK, weight="bold")
    ax.text(97, 45, "鸿沟", ha="center", va="center", fontsize=12, color=INK, weight="bold")
    # final pixels
    box(ax, 114, 36, 40, 26, YELLOW, INK, r=1)
    ax.add_patch(Polygon([(114, 36), (124, 50), (132, 42), (142, 54), (154, 44), (154, 36)], fc=GREEN, lw=0))
    stick(ax, 128, 47, 0.6, INK, pose=1)
    for x, (en, zh, _) in zip((20, 63, 134), labels):
        ax.text(x, 31, en, ha="center", fontsize=11.5, color=INK, weight="bold")
        ax.text(x, 26.5, zh, ha="center", fontsize=11, color=BLUE)
    # before / after routes
    ax.text(97, 22, "before: an army of crew · 以前：一大批工作人员", ha="center", fontsize=11, color=INK)
    arrow(ax, (63, 18), (134, 18), GREEN, lw=3.5)
    box(ax, 62, 3, 70, 11, "white", GREEN, r=2, lw=3)
    ax.text(97, 8.5, "now: the 3D reference guides AI · 现在：用 3D 参考引导 AI", ha="center", va="center",
            fontsize=11.5, color=INK, weight="bold")
    save(fig, OUT / "06_closing_the_divide.jpg")


# 7 ─ one photo + body capture → a new video
def img_one_photo():
    fig, ax = canvas()
    title(ax, "One photo + body capture = a new take", "一张照片 + 身体捕捉 = 一条新镜头")
    # photo
    box(ax, 8, 28, 30, 36, "white", INK, r=1, lw=2.5)
    box(ax, 11, 36, 24, 25, TINT_YELLOW, TINT_YELLOW, r=0.5)
    ax.add_patch(Circle((23, 52), 5, fc=TINT_PINK, ec=INK, lw=2))
    ax.add_patch(Wedge((23, 36), 9, 0, 180, fc=BLUE, ec=INK, lw=2))
    ax.text(23, 22, "a single photo\n一张照片", ha="center", va="top", fontsize=12, color=INK, linespacing=1.3)
    ax.text(45, 44, "+", ha="center", va="center", fontsize=30, color=INK, weight="bold")
    # body capture
    box(ax, 52, 28, 30, 36, INK, INK, r=1)
    stick(ax, 67, 44, 1.0, YELLOW, pose=1, dots=True)
    ax.text(67, 22, "body capture\n身体捕捉", ha="center", va="top", fontsize=12, color=INK, linespacing=1.3)
    arrow(ax, (84, 46), (96, 46), INK, lw=3)
    ax.add_patch(Circle((90, 55), 4, fc=GREEN, ec=INK, lw=2))
    ax.text(90, 55, "AI", ha="center", va="center", fontsize=10, color="white", weight="bold")
    # result: person in same pose
    box(ax, 98, 28, 56, 36, BLUE, INK, r=1)
    box(ax, 101, 31, 50, 30, TINT_YELLOW, TINT_YELLOW, r=0.5)
    ax.add_patch(Circle((126, 52), 4, fc=TINT_PINK, ec=INK, lw=2))
    ax.plot([126, 126], [48, 39], color=BLUE, lw=6)
    ax.plot([126, 131, 133], [46, 48, 55], color=BLUE, lw=5)
    ax.plot([126, 121], [46, 40], color=BLUE, lw=5)
    ax.plot([126, 122], [39, 32], color=INK, lw=5)
    ax.plot([126, 130], [39, 32], color=INK, lw=5)
    ax.text(140, 50, "“Check\nthis out!”", ha="center", va="center", fontsize=10, color=INK, linespacing=1.2)
    ax.text(126, 22, "the same person, new moves\n同一个人，做出新动作", ha="center", va="top", fontsize=12,
            color=INK, linespacing=1.3)
    ax.text(80, 6, "Sam was never in the clip you saw · 你看到的那段视频里萨姆其实从未出镜", ha="center",
            fontsize=11.5, color=PINK, weight="bold")
    save(fig, OUT / "07_one_photo_new_take.jpg")


# 8 ─ the 80 / 20 of computer graphics
def img_80_20():
    fig, ax = canvas()
    title(ax, "The last 20 percent takes forever", "最后那 20% 要花上好久")
    # progress bar
    ax.add_patch(Rectangle((10, 46), 112, 14, fc=GREEN, ec=INK, lw=2))
    ax.add_patch(Rectangle((122, 46), 28, 14, fc=TINT_YELLOW, ec=INK, lw=2))
    ax.text(66, 53, "first 80% · 前 80%", ha="center", va="center", fontsize=14, color="white", weight="bold")
    ax.text(136, 53, "last 20%", ha="center", va="center", fontsize=12, color=INK, weight="bold")
    ax.text(66, 39, "easy with 3D tools · 用 3D 工具很容易", ha="center", fontsize=12, color=INK)
    ax.text(136, 39, "takes so long\n耗时极长", ha="center", va="center", fontsize=11.5, color=PINK,
            weight="bold", linespacing=1.3)
    # AI arrow pointing at last 20
    box(ax, 104, 10, 50, 16, YELLOW, INK, r=2)
    ax.text(129, 21, "use AI here", ha="center", va="center", fontsize=14, color=INK, weight="bold")
    ax.text(129, 14.5, "AI 用在这里", ha="center", va="center", fontsize=13, color=INK, weight="bold")
    arrow(ax, (136, 27), (136, 33), INK, lw=3)
    box(ax, 10, 10, 84, 16, "white", BLUE, r=2, lw=2.5)
    ax.text(52, 21, "not “full slot machine”", ha="center", va="center", fontsize=13, color=INK)
    ax.text(52, 14.5, "不是完全靠拉老虎机", ha="center", va="center", fontsize=12, color=BLUE)
    save(fig, OUT / "08_last_20_percent.jpg")


if __name__ == "__main__":
    for f in (img_cover, img_slot_vs_curated, img_decisions, img_400_shots, img_pipeline, img_divide,
              img_one_photo, img_80_20):
        f()
