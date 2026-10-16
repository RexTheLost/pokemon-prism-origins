#!/usr/bin/env python3
"""
Full-screen pictures (hack): converts an image to a Game Boy Color screen: 160x144 pixels,
20x18 tiles of 8x8, each tile using one of 8 palettes of 4 colours (15-bit colour).

  fullscreen_pic.py IMAGE NAME [--crop X,Y,W,H] [--preview PNG]

writes gfx/pics_hack/NAME.png (the picture, 4 greys per tile: its colours as indices),
gfx/pics_hack/NAME.tilemap / NAME.attrmap (20x18: tile number per cell, palette + VRAM bank),
gfx/pics_hack/NAME.pal (8 palettes) and, with --preview, the picture as the GBC shows it.
Identical tiles are stored once (with their palette). Up to 40 8x8 sprites (their own 8
palettes) go over the tiles the background colours fit worst: NAME_obj.png, NAME.oam,
NAME_obj.pal.

The palettes are found for the picture: tiles are grouped into 8 sets by colour, each set gets
the 4 colours that fit its tiles best (k-means), and tiles move to the set that suits them,
a few rounds.
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
W, H, NPAL, NCOL = 160, 144, 8, 4
WEIGHT = np.array([0.30, 0.59, 0.11]) * 3       # luma-ish weights for colour distance


def kmeans(points, k, init=None, rounds=12, weights=None):
    """points: (n, 3); returns (k, 3) centres"""
    if len(points) == 0:
        return np.zeros((k, 3))
    uniq = np.unique(points, axis=0)
    if len(uniq) <= k:
        return np.vstack([uniq, np.repeat(uniq[:1], k - len(uniq), axis=0)])
    if init is None:
        # spread: start from the extremes of brightness
        order = np.argsort(points @ WEIGHT)
        init = points[order[np.linspace(0, len(points) - 1, k).astype(int)]]
    c = init.astype(float).copy()
    for _ in range(rounds):
        d = (((points[:, None, :] - c[None, :, :]) ** 2) * WEIGHT).sum(-1)
        lab = d.argmin(1)
        for i in range(k):
            m = lab == i
            if m.any():
                c[i] = points[m].mean(0) if weights is None else np.average(points[m], axis=0, weights=weights[m])
    return c


def fit_once(tiles, rng, detail):
    means = tiles.mean(1)
    group = means[rng.choice(len(means), NPAL, replace=False)]
    group = kmeans(means, NPAL, init=group)
    lab = (((means[:, None] - group[None]) ** 2) * WEIGHT).sum(-1).argmin(1)
    pals = np.zeros((NPAL, NCOL, 3))
    for _ in range(8):
        for g in range(NPAL):
            m = lab == g
            pts = tiles[m].reshape(-1, 3)
            if len(pts):
                pals[g] = kmeans(pts, NCOL, init=pals[g] if pals[g].any() else None,
                                 weights=detail[m].reshape(-1))
        pals = np.round(pals).clip(0, 31)
        d = (((tiles[:, :, None, None, :] - pals[None, None]) ** 2) * WEIGHT).sum(-1)   # (t, 64, 8, 4)
        err = (d.min(-1) * detail[:, :, None]).sum(1)                                     # (t, 8)
        lab = err.argmin(1)
    return lab, pals, float(err[np.arange(len(lab)), lab].sum())


def fit(img, tries=12):
    """img: (H, W, 3) floats 0..31 -> (indices, tile palette (18, 20), palettes (8, 4, 3)).
    Small details (pixels unlike their tile's average: eyes, the cap's cross) count more."""
    tiles = img.reshape(H // 8, 8, W // 8, 8, 3).transpose(0, 2, 1, 3, 4).reshape(-1, 64, 3)
    dev = np.sqrt((((tiles - tiles.mean(1, keepdims=True)) ** 2) * WEIGHT).sum(-1))
    sat = tiles.max(-1) - tiles.min(-1)
    detail = 1 + 2 * (dev / (dev.max() or 1)) + 1.5 * (sat / 31)
    rng = np.random.default_rng(1)
    best = min((fit_once(tiles, rng, detail) for _ in range(tries)), key=lambda r: r[2])
    lab, pals, _ = best
    d = (((tiles[:, :, None, :] - pals[lab][:, None]) ** 2) * WEIGHT).sum(-1)            # (t, 64, 4)
    idx = d.argmin(-1)
    for g in range(NPAL):                       # colours light -> dark (index 0 = lightest)
        order = np.argsort(-(pals[g] @ WEIGHT))
        pals[g] = pals[g][order]
        inv = np.argsort(order)
        m = lab == g
        idx[m] = inv[idx[m]]
    return idx.reshape(H // 8, W // 8, 8, 8), lab.reshape(H // 8, W // 8), pals.astype(int)


MAX_SPRITES, PER_ROW, OBJ_COLS = 40, 10, 3


def overlay(img, idx, lab, pals):
    """8x8 sprites over the tiles the background colours fit worst (eyes, small bright marks):
    8 OBJ palettes of 3 colours (+ transparent), at most PER_ROW per tile row and MAX_SPRITES.
    Returns [(tx, ty, pixels 8x8 with 0 = transparent, 1-3 = colours, obj palette)], obj pals."""
    bg = np.zeros((H, W, 3))
    for ty in range(H // 8):
        for tx in range(W // 8):
            bg[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = pals[lab[ty, tx]][idx[ty, tx]]
    err = (((img - bg) ** 2) * WEIGHT).sum(-1)
    # vivid colours lost in the background (blue eyes on pink skin...) matter most
    sat = img.max(-1) - img.min(-1)
    hue_err = np.abs(img / (img.sum(-1, keepdims=True) + 1) - bg / (bg.sum(-1, keepdims=True) + 1)).sum(-1)
    err = err * (1 + sat / 31) * (1 + 6 * hue_err)
    terr = err.reshape(H // 8, 8, W // 8, 8).sum((1, 3))
    order = np.dstack(np.unravel_index(np.argsort(-terr, axis=None), terr.shape))[0]
    cand = [tuple(t) for t in order[:MAX_SPRITES * 2]]
    # palettes from the badly fitted pixels of the candidate tiles
    bad = []
    for ty, tx in cand:
        e = err[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
        pts = img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8][e > np.percentile(e, 60)]
        bad.append(pts.mean(0) if len(pts) else img[ty * 8, tx * 8])
    bad = np.array(bad)
    group = kmeans(bad, NPAL)
    glab = (((bad[:, None] - group[None]) ** 2) * WEIGHT).sum(-1).argmin(1)
    opals = np.zeros((NPAL, OBJ_COLS, 3))
    for g in range(NPAL):
        pts = []
        for k, (ty, tx) in enumerate(cand):
            if glab[k] == g:
                e = err[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
                pts.append(img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8][e > np.percentile(e, 75)])
        if pts:
            opals[g] = kmeans(np.vstack(pts), OBJ_COLS)
    opals = np.round(opals).clip(0, 31)
    # each candidate: best palette, its pixels, its gain
    options = []
    for ty, tx in cand:
        tile = img[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
        base = err[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
        best = None
        for g in range(NPAL):
            d = (((tile[:, :, None] - opals[g][None, None]) ** 2) * WEIGHT).sum(-1)    # (8, 8, 3)
            ts = sat[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            d = d * (1 + ts / 31)[:, :, None]
            k = d.argmin(-1)
            dm = d.min(-1)
            use = dm < base
            gain = float((base - dm)[use].sum())
            if best is None or gain > best[0]:
                best = (gain, g, np.where(use, k + 1, 0))
        options.append((best[0], tx, ty, best[2], best[1]))
    options.sort(key=lambda o: -o[0])
    chosen, per_row = [], {}
    for gain, tx, ty, pix, g in options:
        if len(chosen) >= MAX_SPRITES or gain <= 0:
            break
        if per_row.get(ty, 0) >= PER_ROW:
            continue
        per_row[ty] = per_row.get(ty, 0) + 1
        chosen.append((tx, ty, pix, g))
    return chosen, opals.astype(int)


def render(idx, lab, pals, sprites=(), opals=None):
    out = np.zeros((H, W, 3), dtype=np.uint8)
    for ty in range(H // 8):
        for tx in range(W // 8):
            col = pals[lab[ty, tx]][idx[ty, tx]]
            out[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = (col * 255 / 31).round()
    for tx, ty, pix, g in sprites:
        block = out[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
        m = pix > 0
        block[m] = (opals[g][pix[m] - 1] * 255 / 31).round()
    return Image.fromarray(out)


def load(path, crop):
    im = Image.open(path).convert('RGB')
    if crop:
        x, y, w, h = crop
        im = im.crop((x, y, x + w, y + h))
    im = im.resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(float) * 31 / 255


def main():
    src, name = sys.argv[1], sys.argv[2]
    crop = None
    if '--crop' in sys.argv:
        crop = tuple(int(v) for v in sys.argv[sys.argv.index('--crop') + 1].split(','))
    preview = sys.argv[sys.argv.index('--preview') + 1] if '--preview' in sys.argv else None
    img = load(src, crop)
    idx, lab, pals = fit(img)
    sprites, opals = overlay(img, idx, lab, pals)
    shown = render(idx, lab, pals, sprites, opals)
    if preview:
        shown.resize((W * 3, H * 3), Image.NEAREST).save(preview)
    # unique tiles (same pixels and palette -> one tile)
    tiles, tilemap, attrs = {}, [], []
    for ty in range(H // 8):
        for tx in range(W // 8):
            key = (int(lab[ty, tx]), idx[ty, tx].tobytes())
            if key not in tiles:
                tiles[key] = len(tiles)
            n = tiles[key]
            tilemap.append(n % 256)
            attrs.append(int(lab[ty, tx]) | (0x08 if n >= 256 else 0))   # palette, VRAM bank 1 for 256+
    out = os.path.join(ROOT, 'gfx', 'pics_hack')
    os.makedirs(out, exist_ok=True)
    sheet = Image.new('L', (128, 8 * ((len(tiles) + 15) // 16)), 255)
    grey = np.array([255, 170, 85, 0], dtype=np.uint8)
    for (pal, raw), n in tiles.items():
        t = np.frombuffer(raw, dtype=idx.dtype).reshape(8, 8)
        sheet.paste(Image.fromarray(grey[t]), ((n % 16) * 8, (n // 16) * 8))
    sheet.save(os.path.join(out, name + '.png'))
    open(os.path.join(out, name + '.tilemap'), 'wb').write(bytes(tilemap))
    open(os.path.join(out, name + '.attrmap'), 'wb').write(bytes(attrs))
    with open(os.path.join(out, name + '.pal'), 'w', encoding='utf-8') as f:
        for g in range(NPAL):
            for c in pals[g]:
                f.write('\tRGB %02d, %02d, %02d\n' % tuple(c))
            f.write('\n')
    # sprites: NAME_obj.png (tiles; white = transparent), NAME.oam (y, x, tile, palette per
    # sprite, OAM-style: screen y + 16, x + 8), NAME_obj.pal
    osheet = Image.new('L', (128, 8 * max(1, (len(sprites) + 15) // 16)), 255)
    oam = []
    for n, (tx, ty, pix, g) in enumerate(sprites):
        osheet.paste(Image.fromarray(grey[pix]), ((n % 16) * 8, (n // 16) * 8))
        oam += [ty * 8 + 16, tx * 8 + 8, n, g]
    osheet.save(os.path.join(out, name + '_obj.png'))
    open(os.path.join(out, name + '.oam'), 'wb').write(bytes(oam))
    with open(os.path.join(out, name + '_obj.pal'), 'w', encoding='utf-8') as f:
        for g in range(NPAL):
            f.write('\tRGB 00, 00, 00\n')
            for c in opals[g]:
                f.write('\tRGB %02d, %02d, %02d\n' % tuple(c))
            f.write('\n')
    print('%s: %d tiles, %d sprites' % (name, len(tiles), len(sprites)))


if __name__ == '__main__':
    main()
