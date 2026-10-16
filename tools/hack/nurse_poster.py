#!/usr/bin/env python3
"""
The Nurse Joy poster (hack) next to the PC in Pokémon Centers.

  nurse_poster.py tiles   draws the 16x16 wall poster into the Pokémon Center tileset (tiles
                          $80-$83, RED palette: cream, pink, red, black) and puts it in
                          block $08's top left quarter (the wall left of the PC; block $08 is
                          only used at the PC)
  nurse_poster.py maps    adds the poster's bg_event (facing up) to every map that has
                          block $08, with a script that runs the NursePoster std script

The full-screen picture itself: tools/hack/fullscreen_pic.py IMAGE joy_poster ...
"""
import os
import re
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import route_benches as rb  # noqa: E402

ROOT = rb.ROOT
BLOCK = 0x08
FIRST_TILE = 0x80
# K black, C cream, P pink, R red
POSTER = [
    'KKKKKKKKKKKKKKKK',
    'KRRRRRCCCCRRRRRK',
    'KRRRRCCRRCCRRRRK',
    'KRRRRPPPPPPRRRRK',
    'KRRRPPPPPPPPRRRK',
    'KRRPPCCCCCCPPRRK',
    'KRPPPCKCCKCPPPRK',
    'KRPPPCCCCCCPPPRK',
    'KRPPRCCCRCCRPPRK',
    'KRPPRRCCCCRRPPRK',
    'KRRRPPPCCPPPRRRK',
    'KRRPPPCCCCPPPRRK',
    'KRPPPCCCCCCPPPRK',
    'KRPPCCCCCCCCPPRK',
    'KRPPCCCCCCCCPPRK',
    'KKKKKKKKKKKKKKKK',
]
GREY = {'C': 255, 'P': 170, 'R': 85, 'K': 0}     # RED palette: colours 0-3


def tiles():
    png = os.path.join(ROOT, 'gfx', 'tilesets', 'pokecenter.png')
    im = Image.open(png).convert('L')
    px = im.load()
    for k in range(4):                          # TL, TR, BL, BR
        idx = rb.png_index(FIRST_TILE + k)
        ox, oy = (idx % 16) * 8, (idx // 16) * 8
        for y in range(8):
            for x in range(8):
                px[ox + x, oy + y] = GREY[POSTER[(k // 2) * 8 + y][(k % 2) * 8 + x]]
    im.save(png)
    pal = os.path.join(ROOT, 'gfx', 'tilesets', 'pokecenter_palette_map.asm')
    lines = open(pal, encoding='utf-8', newline='').read().split('\n')
    i = next(n for n, ln in enumerate(lines) if ln.strip().startswith('tilepal 1,'))
    head, cols = lines[i].split('tilepal 1,')
    cols = [c.strip() for c in cols.split(',')]
    cols[0:4] = ['RED'] * 4
    lines[i] = head + 'tilepal 1, ' + ', '.join(cols)
    open(pal, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    meta = os.path.join(ROOT, 'data', 'tilesets', 'pokecenter_metatiles.bin')
    m = bytearray(open(meta, 'rb').read())
    for k, pos in enumerate((0, 1, 4, 5)):
        m[BLOCK * 16 + pos] = FIRST_TILE + k
    open(meta, 'wb').write(bytes(m))
    print('poster tiles $%02x-$%02x in block $%02x' % (FIRST_TILE, FIRST_TILE + 3, BLOCK))


def maps():
    infos, _, _ = rb.map_info()
    n = 0
    for label, (ts, _) in sorted(infos.items()):
        if ts != 'POKECENTER':
            continue
        m = rb.MapData(label)
        spots = [((i % m.w) * 2, (i // m.w) * 2) for i, b in enumerate(m.blk) if b == BLOCK]
        if not spots:
            continue
        p = os.path.join(ROOT, 'maps', label + '.asm')
        s = open(p, encoding='utf-8', newline='').read()
        if 'PosterScript' in s:
            continue
        script = label + 'PosterScript'
        events = ''.join('\tbg_event %2d, %2d, BGEVENT_UP, %s ; hack\n' % (x, y, script) for x, y in spots)
        s = s.replace('\tdef_bg_events\n', '\tdef_bg_events\n' + events, 1)
        s = s.replace('\tdef_object_events', '\tdef_object_events', 1)
        # the script, before the map's events
        i = s.index(label + '_MapEvents:')
        s = s[:i] + '%s: ; hack: the Nurse Joy poster\n\tjumpstd NursePosterScript\n\n' % script + s[i:]
        open(p, 'w', encoding='utf-8', newline='').write(s)
        n += 1
        print('%s: poster at %s' % (label, spots))
    print('%d maps' % n)


if __name__ == '__main__':
    {'tiles': tiles, 'maps': maps}[sys.argv[1]]()
