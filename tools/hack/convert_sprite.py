#!/usr/bin/env python3
"""
Converts a Generation 3 sprite (64x64, many colors, transparent background) into Crystal's
format: a 4-color picture (white, light, dark, black) of 5x5, 6x6 or 7x7 tiles (fronts) or
6x6 tiles (backs), plus the two middle colors as the Pokémon's palette.

Library use: convert_front(front_png, shiny_png) and convert_back(back_png, palette).
Both take an optional MAPPING {source RGB: shade 0-3} instead of shading by brightness, for
Pokémon whose two colours aren't a light and a dark one (Sylveon: pink and blue on white).
"""
from PIL import Image

WHITE, BLACK = (255, 255, 255), (0, 0, 0)


def load(path):
    im = Image.open(path).convert('RGBA')
    return im


def bbox(im):
    alpha = im.getchannel('A').point(lambda a: 255 if a > 127 else 0)
    return alpha.getbbox()


def luminance(rgb):
    r, g, b = rgb[:3]
    return 0.299 * r + 0.587 * g + 0.114 * b


def fit(im, box_px):
    """Crop to the opaque area and shrink (only if needed) to fit a box_px square, keeping
    proportions. Gen 3 sprites are drawn larger than Crystal's, so they're scaled by 7/8
    first, then shrunk more if still too big."""
    bb = bbox(im)
    im = im.crop(bb)
    w, h = im.size
    scale = min(7 / 8, box_px / w, box_px / h)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    return im.resize((nw, nh), Image.LANCZOS)


def choose_front_size(im):
    """5, 6 or 7 tiles: the smallest box that holds the sprite at 7/8 scale."""
    bb = bbox(im)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    need = max(w, h) * 7 / 8
    for tiles in (5, 6, 7):
        if need <= tiles * 8:
            return tiles
    return 7


def quantize(im, shades=None):
    """Map opaque pixels to 3 shades (1 light, 2 dark, 3 black) by luminance; transparent
    pixels to 0 (white). Returns (indices, mean colors of shades 1 and 2, thresholds)."""
    px = list(im.getdata())
    opaque = [p for p in px if p[3] > 127]
    lums = sorted(luminance(p) for p in opaque)
    if shades is None:
        if not lums:
            shades = (85, 170)
        else:
            # darkest ~15% become black (outlines), the rest split at their median
            t1 = lums[int(len(lums) * 0.15)]
            rest = [l for l in lums if l > t1]
            t2 = rest[len(rest) // 2] if rest else t1 + 1
            shades = (t1, t2)
    t1, t2 = shades
    idx, sums = [], {1: [0, 0, 0, 0], 2: [0, 0, 0, 0]}
    for p in px:
        if p[3] <= 127:
            idx.append(0)
            continue
        l = luminance(p)
        k = 3 if l <= t1 else (2 if l <= t2 else 1)
        idx.append(k)
        if k in sums:
            s = sums[k]
            s[0] += p[0]
            s[1] += p[1]
            s[2] += p[2]
            s[3] += 1
    colors = []
    for k in (1, 2):
        s = sums[k]
        colors.append(tuple(c // s[3] for c in s[:3]) if s[3] else ((200, 200, 200) if k == 1 else (100, 100, 100)))
    return idx, colors, shades


def map_colors(im, mapping):
    """Like quantize, but each opaque pixel gets the shade of the nearest colour in MAPPING
    (source RGB -> 0 white, 1, 2, 3 black). Returns (indices, mean colours of shades 1 and 2)."""
    keys = list(mapping)
    idx, sums = [], {1: [0, 0, 0, 0], 2: [0, 0, 0, 0]}
    for p in im.getdata():
        if p[3] <= 127:
            idx.append(0)
            continue
        c = min(keys, key=lambda k: sum((a - b) ** 2 for a, b in zip(k, p[:3])))
        k = mapping[c]
        idx.append(k)
        if k in sums:
            for i in range(3):
                sums[k][i] += c[i]
            sums[k][3] += 1
    colors = [tuple(v // sums[k][3] for v in sums[k][:3]) if sums[k][3] else (128, 128, 128) for k in (1, 2)]
    return idx, colors


def to_gbc(rgb):
    return tuple(min(31, round(c * 31 / 255)) for c in rgb)


def from_gbc(c):
    return tuple(round(v * 255 / 31) for v in c)


def paletted(size, idx, colors):
    """A 'P' mode image with palette white, light, dark, black (GBC-rounded colors)."""
    im = Image.new('P', size)
    pal = [WHITE, from_gbc(to_gbc(colors[0])), from_gbc(to_gbc(colors[1])), BLACK]
    flat = []
    for c in pal:
        flat += list(c)
    im.putpalette(flat + [0] * (768 - len(flat)))
    im.putdata(idx)
    return im


def place(sprite, tiles, bottom_align=True):
    """Put the fitted sprite in a tiles x tiles box, centered horizontally, at the bottom."""
    box = Image.new('RGBA', (tiles * 8, tiles * 8), (0, 0, 0, 0))
    w, h = sprite.size
    x = (tiles * 8 - w) // 2
    y = tiles * 8 - h if bottom_align else (tiles * 8 - h) // 2
    box.paste(sprite, (x, y), sprite)
    return box


def convert_front(front_png, shiny_png, mapping=None):
    """Returns (front image with 2 frames stacked, tiles, normal colors, shiny colors)."""
    src, shiny_src = load(front_png), load(shiny_png)
    tiles = choose_front_size(src)
    box = place(fit(src, tiles * 8), tiles)
    shiny_box = place(fit(shiny_src, tiles * 8), tiles)
    if mapping:
        idx, colors = map_colors(box, mapping)
    else:
        idx, colors, shades = quantize(box)
    # shiny: the same pixels' colors in the shiny sprite, averaged per shade
    sums = {1: [0, 0, 0, 0], 2: [0, 0, 0, 0]}
    for k, p in zip(idx, shiny_box.getdata()):
        if k in sums and p[3] > 127:
            s = sums[k]
            for i in range(3):
                s[i] += p[i]
            s[3] += 1
    shiny = [tuple(c // sums[k][3] for c in sums[k][:3]) if sums[k][3] else colors[k - 1] for k in (1, 2)]
    frame0 = paletted(box.size, idx, colors)
    # frame 1: a "breath": the top half of the picture moves down one pixel
    w, h = box.size
    rows = [idx[y * w:(y + 1) * w] for y in range(h)]
    top = next((y for y, r in enumerate(rows) if any(r)), 0)
    mid = (top + h) // 2
    moved = rows[:]
    for y in range(mid, top, -1):
        moved[y] = rows[y - 1]
    moved[top] = [0] * w
    frame1 = paletted(box.size, [k for r in moved for k in r], colors)
    out = Image.new('P', (w, h * 2))
    out.putpalette(frame0.getpalette())
    out.paste(frame0, (0, 0))
    out.paste(frame1, (0, h))
    return out, tiles, [to_gbc(c) for c in colors], [to_gbc(c) for c in shiny]


def convert_back(back_png, colors, mapping=None):
    """6x6 back picture using the front's palette (colors: two RGB tuples, GBC 0-31)."""
    src = load(back_png)
    box = place(fit(src, 48), 6)
    # map each pixel to the nearest of the 4 palette shades by luminance, so the back
    # matches the front's colors
    if mapping:
        idx, _ = map_colors(box, mapping)
    else:
        idx, _, _ = quantize(box)
    pal_rgb = [from_gbc(c) for c in colors]
    return paletted(box.size, idx, pal_rgb)
