#!/usr/bin/env python3
"""
Prints a map as text, from its blocks and its tileset's collision data, with its events:
  . floor   Z nap furniture (hack)   # wall   ~ water   " tall grass   = ladder/stairs/door/cave (warp tiles)
  v > < ^  ledges   ? other collision
  W warp   C coord event   B bg event   O object (numbered in the legend)

Usage: map_ascii.py MapLabel   (e.g. MountMoonSquare, as in data/maps/maps.asm)
"""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))


def read(*path):
    return open(os.path.join(ROOT, *path), encoding='utf-8').read()


def camel(const):
    return ''.join(w.capitalize() for w in const.split('_'))


def collision(tileset_const):
    label = 'Tileset%sColl::' % camel(tileset_const)
    s = read('gfx', 'tilesets.asm')
    i = s.index(label)
    path = re.search(r'INCLUDE "([^"]+)"', s[i:]).group(1)
    return [m.groups() for m in re.finditer(r'tilecoll (\w+), (\w+), (\w+), (\w+)', read(path))]


def char(c):
    if c == 'FLOOR':
        return '.'
    if c == 'NAP':
        return 'Z'
    if 'WALL' in c or c in ('COUNTER', 'BOOKSHELF', 'PC', 'RADIO', 'TOWN_MAP', 'MART_SHELF', 'TV',
                            'WINDOW', 'INCENSE', 'BUOY', 'WATERFALL'):
        return '#'
    if 'WATER' in c or c in ('WHIRLPOOL',):
        return '~'
    if 'GRASS' in c:
        return '"'
    if c in ('LADDER', 'STAIRCASE', 'DOOR', 'CAVE', 'PIT', 'WARP_CARPET_DOWN', 'WARP_CARPET_UP',
             'WARP_CARPET_LEFT', 'WARP_CARPET_RIGHT', 'WARP_PANEL'):
        return '='
    if c.startswith('HOP_'):
        return {'DOWN': 'v', 'UP': '^', 'LEFT': '<', 'RIGHT': '>'}.get(c.split('_')[1], 'v')
    return '?'


def render(label):
    m = re.search(r'map %s, (TILESET_\w+)' % label, read('data', 'maps', 'maps.asm'))
    tileset = m.group(1)[len('TILESET_'):]
    const = re.search(r'map_attributes %s, (\w+)' % label, read('data', 'maps', 'attributes.asm')).group(1)
    w, h = map(int, re.search(r'map_const %s,\s*(\d+),\s*(\d+)' % const, read('constants', 'map_constants.asm')).groups())
    s = read('data', 'maps', 'blocks.asm')
    blk = re.search(r'%s_Blocks:\n(?:\w+_Blocks:\n)*\tINCBIN "([^"]+)"' % label, s).group(1)
    blocks = open(os.path.join(ROOT, blk), 'rb').read()
    coll = collision(tileset)
    grid = [[' '] * (w * 2) for _ in range(h * 2)]
    for by in range(h):
        for bx in range(w):
            b = blocks[by * w + bx]
            cs = coll[b] if b < len(coll) else ('?',) * 4
            for k, c in enumerate(cs):
                grid[by * 2 + k // 2][bx * 2 + k % 2] = char(c)
    s = read('maps', label + '.asm')
    legend = []
    for kind, mark, rx in (('warp', 'W', r'warp_event\s+(\d+),\s*(\d+), (\w+)'),
                           ('coord', 'C', r'coord_event\s+(\d+),\s*(\d+), (\w+)'),
                           ('bg', 'B', r'bg_event\s+(\d+),\s*(\d+), \w+, (\w+)'),
                           ('object', 'O', r'object_event\s+(\d+),\s*(\d+), (\w+)')):
        for n, mm in enumerate(re.finditer(rx, s)):
            x, y = int(mm.group(1)), int(mm.group(2))
            if 0 <= y < h * 2 and 0 <= x < w * 2:
                grid[y][x] = mark
            legend.append('%s%d (%d,%d) %s' % (mark, n, x, y, mm.group(3)))
    print('%s: %dx%d blocks, %s' % (label, w, h, tileset))
    print('    ' + ''.join(str(x // 10) if x % 10 == 0 else ' ' for x in range(w * 2)))
    print('    ' + ''.join(str(x % 10) for x in range(w * 2)))
    for y, row in enumerate(grid):
        print('%3d %s' % (y, ''.join(row)))
    print('\n'.join(legend))


if __name__ == '__main__':
    render(sys.argv[1])
