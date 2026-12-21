"""Turn a flat-colour render into a Risograph-style print.

Riso printing lays down one spot-colour ink per drum. This module imitates that:
  1. separate  – each pixel is assigned to the closest ink and an ink coverage 0..1
                 (assuming the ink is multiplied onto the paper);
  2. halftone  – partial coverage becomes a dot screen, each ink at its own angle;
  3. grain     – ink density is uneven, with small speckles where ink didn't take;
  4. misregister – every ink layer is shifted a few pixels, like drums slightly out of line;
  5. overprint – the layers are multiplied onto textured paper, so overlaps mix.
"""
import zlib

import numpy as np
from PIL import Image, ImageFilter

# Real Riso ink colours (approximate sRGB values).
INKS = {
    "black": "#2a2828",
    "blue": "#0078bf",
    "fluo_pink": "#ff48b0",
    "yellow": "#ffe800",
    "orange": "#ff6c2f",
    "green": "#00a95c",
    "brown": "#925f52",
}
PAPER = "#f3ede0"

# halftone screen angle per ink (degrees), like a real separation
ANGLES = {"black": 45, "blue": 15, "fluo_pink": 75, "yellow": 0, "orange": 60, "green": 30, "brown": 52}


def _rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def _screen(h, w, angle, period):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.deg2rad(angle)
    u = (x * np.cos(t) + y * np.sin(t)) * 2 * np.pi / period
    v = (-x * np.sin(t) + y * np.cos(t)) * 2 * np.pi / period
    return (np.cos(u) + np.cos(v)) / 4 + 0.5  # 0..1 dot screen


def _noise(h, w, rng, scale):
    """Smooth value noise in 0..1."""
    small = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    img = Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    return np.asarray(img, dtype=np.float32) / 255


def risograph(src, dst=None, inks=INKS, paper=PAPER, period=12.0, shift=7, seed=None, downscale=2):
    """Print `src` (ideally rendered without anti-aliasing at 2x size) to `dst`."""
    im = np.asarray(Image.open(src).convert("RGB"), dtype=np.float32)
    h, w, _ = im.shape
    rng = np.random.default_rng(seed if seed is not None else zlib.crc32(str(src).encode()))
    P = _rgb(paper)

    # 1 separation: c = P * (1 - a + a*I/255)  ->  P - c = a * P*(1 - I/255)
    names = list(inks)
    D = np.stack([P * (1 - _rgb(inks[n]) / 255) for n in names])          # (k,3)
    diff = (P - im).reshape(-1, 3)                                           # (n,3)
    a = np.clip(diff @ D.T / (D * D).sum(1), 0, 1)                           # (n,k)
    resid = ((diff[:, None, :] - a[..., None] * D[None]) ** 2).sum(-1)       # (n,k)
    best = resid.argmin(1)
    cov = a[np.arange(a.shape[0]), best].reshape(h, w)
    best = best.reshape(h, w)

    # paper with a little fibre texture
    fibre = 1 - 0.035 * _noise(h, w, rng, 3) - 0.02 * _noise(h, w, rng, 40)
    out = np.ones((h, w, 3), np.float32) * fibre[..., None]

    for k, name in enumerate(names):
        layer = np.where(best == k, cov, 0).astype(np.float32)
        if layer.max() < 0.02:
            continue
        # 2 halftone the tints, keep near-solid areas solid
        scr = _screen(h, w, ANGLES.get(name, 45), period)
        solid = layer > 0.88
        dots = (layer > scr * 0.98).astype(np.float32)
        layer = np.where(solid, 1.0, np.where(layer > 0.06, dots, 0))
        # soften dot edges a touch (ink spread)
        layer = np.asarray(Image.fromarray((layer * 255).astype(np.uint8))
                           .filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255
        # 3 grain: uneven density + speckles where ink didn't take
        density = 0.82 + 0.18 * _noise(h, w, rng, 10)
        speck = rng.random((h, w)) < 0.02
        layer *= density * np.where(speck, 0.45, 1.0)
        # 4 misregistration (black stays as the key)
        if name != "black":
            dy, dx = rng.integers(-shift, shift + 1, size=2)
            layer = np.roll(layer, (int(dy), int(dx)), axis=(0, 1))
            # no wrap-around: the strip that rolled in from the far edge is bare paper
            if dy > 0: layer[:dy] = 0
            elif dy < 0: layer[dy:] = 0
            if dx > 0: layer[:, :dx] = 0
            elif dx < 0: layer[:, dx:] = 0
        # 5 overprint (multiply)
        ink = _rgb(inks[name]) / 255
        out *= 1 - layer[..., None] * (1 - ink)

    out = np.clip(out * P / 255 * 255, 0, 255).astype(np.uint8)
    img = Image.fromarray(out)
    if downscale > 1:
        img = img.resize((w // downscale, h // downscale), Image.LANCZOS)
    dst = str(dst or src)
    img.save(dst, quality=90, optimize=True) if dst.endswith(".jpg") else img.save(dst, optimize=True)


if __name__ == "__main__":
    import sys
    for f in sys.argv[1:]:
        risograph(f)
        print("riso:", f)
