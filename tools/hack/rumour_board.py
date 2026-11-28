#!/usr/bin/env python3
"""
The rumour board on the wall of every Pokémon Center (hack).

  rumour_board.py tiles   draws the 32x16 corkboard into the Pokémon Center tileset (tiles
                          $84-$8b, BROWN palette) and makes block $0d: a copy of the wall
                          block $13 with the board in its top half (the wall)
  rumour_board.py maps    puts block $0d left of the poster (block x=3, y=0) in the shared
                          Pokémon Center layout and adds the board's two bg_events (facing
                          up) to every Center that uses it, running std script RumourBoardScript

The full-screen board itself is engine/events/rumour_board.asm.
"""
import os
import re
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
import route_benches as rb  # noqa: E402

ROOT = rb.ROOT
WALL_BLOCK = 0x13
BLOCK = 0x0d
FIRST_TILE = 0x84
# BROWN palette, colours 0-3: W lightest (paper), L light brown (cork), B brown (cork
# speckle, frame light), K darkest (frame, pins)
BOARD = [
    '................................',
    '.KKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.',
    '.KBBBBBBBBBBBBBBBBBBBBBBBBBBBBK.',
    '.KBLLKLLLLBLLLLLLLKLLLLBLLLLLBK.',
    '.KBLWWWWWLLLLBLLWWWWWWLLLKLLLBK.',
    '.KBLWWWWWLLLLLLLWWWWWWLLWWWWLBK.',
    '.KBLWBBBWLBLLLLLWBBBBWLLWWWWLBK.',
    '.KBLWWWWWLLLLLLLWWWWWWLBWBBWLBK.',
    '.KBLWBBWWLLLKLLLWBBBWWLLWWWWLBK.',
    '.KBLWWWWWLLLLLLLWWWWWWLLWBWWLBK.',
    '.KBLLLLLLLBLLLLLLLLLLLLLWWWWLBK.',
    '.KBLLBLLLLLLLLBLLLLLKLLLLLLLLBK.',
    '.KBBBBBBBBBBBBBBBBBBBBBBBBBBBBK.',
    '.KKKKKKKKKKKKKKKKKKKKKKKKKKKKKK.',
    '................................',
    '................................',
]
GREY = {'W': 255, 'L': 170, 'B': 85, 'K': 0}


def tiles():
    png = os.path.join(ROOT, 'gfx', 'tilesets', 'pokecenter.png')
    im = Image.open(png).convert('L')
    px = im.load()
    wall = im.copy().load()
    meta = os.path.join(ROOT, 'data', 'tilesets', 'pokecenter_metatiles.bin')
    m = bytearray(open(meta, 'rb').read())
    wall_tiles = m[WALL_BLOCK * 16:WALL_BLOCK * 16 + 16]
    for k in range(8):                            # top row TL..TR, then the second row
        tx, ty = k % 4, k // 4
        idx = rb.png_index(FIRST_TILE + k)
        ox, oy = (idx % 16) * 8, (idx // 16) * 8
        under = rb.png_index(wall_tiles[ty * 4 + tx])   # the wall behind the '.' pixels
        ux, uy = (under % 16) * 8, (under // 16) * 8
        for y in range(8):
            for x in range(8):
                c = BOARD[ty * 8 + y][tx * 8 + x]
                px[ox + x, oy + y] = GREY[c] if c != '.' else wall[ux + x, uy + y]
    im.save(png)
    # palettes: tiles $84-$87 (line 1, columns 4-7) and $88-$8b (line 2, columns 0-3)
    pal = os.path.join(ROOT, 'gfx', 'tilesets', 'pokecenter_palette_map.asm')
    lines = open(pal, encoding='utf-8', newline='').read().split('\n')
    ones = [n for n, ln in enumerate(lines) if ln.strip().startswith('tilepal 1,')]
    for line_no, cols_idx in ((ones[0], range(4, 8)), (ones[1], range(0, 4))):
        head, cols = lines[line_no].split('tilepal 1,')
        cols = [c.strip() for c in cols.split(',')]
        for c in cols_idx:
            cols[c] = 'BROWN'
        lines[line_no] = head + 'tilepal 1, ' + ', '.join(cols)
    open(pal, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    block = bytearray(wall_tiles)
    for k in range(8):
        block[k] = FIRST_TILE + k
    m[BLOCK * 16:BLOCK * 16 + 16] = block
    open(meta, 'wb').write(bytes(m))
    print('board tiles $%02x-$%02x, block $%02x' % (FIRST_TILE, FIRST_TILE + 7, BLOCK))


def maps():
    blk_path = os.path.join(ROOT, 'maps', 'Pokecenter1F.blk')
    blk = bytearray(open(blk_path, 'rb').read())
    w = 5
    assert blk[3] in (WALL_BLOCK, BLOCK), hex(blk[3])
    blk[3] = BLOCK
    open(blk_path, 'wb').write(bytes(blk))
    infos, _, _ = rb.map_info()
    n = 0
    for label, (ts, _) in sorted(infos.items()):
        if ts != 'POKECENTER' or not label.endswith('Pokecenter1F'):
            continue
        m = rb.MapData(label)
        if len(m.blk) < 4 or m.blk[3] != BLOCK or m.w != w:
            continue
        p = os.path.join(ROOT, 'maps', label + '.asm')
        s = open(p, encoding='utf-8', newline='').read()
        if 'RumourBoardScript' in s:
            continue
        script = label + 'BoardScript'
        events = ''.join('\tbg_event %2d, %2d, BGEVENT_UP, %s ; hack: rumour board\n'
                         % (x, 0, script) for x in (6, 7))
        s = s.replace('\tdef_bg_events\n', '\tdef_bg_events\n' + events, 1)
        i = s.index(label + '_MapEvents:')
        s = s[:i] + ('%s: ; hack: the rumour board\n\tjumpstd RumourBoardScript\n\n' % script) + s[i:]
        open(p, 'w', encoding='utf-8', newline='').write(s)
        n += 1
    print('%d maps' % n)


if __name__ == '__main__':
    {'tiles': tiles, 'maps': maps}[sys.argv[1]]()
