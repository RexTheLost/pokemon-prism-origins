#!/usr/bin/env python3
"""
Route benches (hack): the National Park bench, for napping (COLL_NAP), on the routes.

  gfx      adds the bench to the Johto and Kanto tilesets: the park bench's seat (8 tiles) and,
           for each kind of ground in TILESETS, its legs over that ground (4 tiles, in the
           ground's palette) and a block from $80 on, with its collision (seat: COLL_NAP).
  place    puts one bench on each route that has room, next to a cave entrance when there is
           one, else near the middle; only on plain ground, never on or next to events or
           objects, and only where walking stays the same (every place that could be reached
           still can).

Usage: route_benches.py gfx | place [--dry]
"""
import collections
import os
import re
import sys

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
BENCH_TILES = [0x07, 0x08, 0x09, 0x0a, 0x17, 0x18, 0x19, 0x1a, 0x27, 0x28, 0x29, 0x2a]   # park
BENCH_BLOCK = 0x80            # the first bench block; one per ground below
# tileset: (first new tile id, [ground blocks the bench can stand on])
TILESETS = {
    'johto': (0xc0, [0x01, 0x02, 0x71]),               # gray ground, green ground, brown path
    'kanto': (0x80, [0x31, 0x01, 0x0a, 0x2c, 0x55]),   # gray, gray, green, brown, brown
}


def path(*p):
    return os.path.join(ROOT, *p)


def tiles_of(im):
    return [im.crop((x * 8, y * 8, x * 8 + 8, y * 8 + 8)) for y in range(im.height // 8) for x in range(im.width // 8)]


def png_index(tile_id):
    return tile_id if tile_id < 0x60 else tile_id - 0x80 + 0x60


def palettes(name):
    """tile id -> palette name (gfx/tilesets/NAME_palette_map.asm)"""
    out = {}
    for ln in open(path('gfx', 'tilesets', name + '_palette_map.asm'), encoding='utf-8'):
        m = re.match(r'\s*tilepal (\d), (.*)', ln)
        if m:
            bank = int(m.group(1))
            base = (0x80 if bank else 0) + sum(1 for k in out if (k >= 0x80) == bool(bank))
            for k, c in enumerate(x.strip() for x in m.group(2).split(',')):
                out[base + k] = c
    return out


def gfx():
    """The bench: 8 seat tiles (GRAY) shared, then for each ground 4 leg tiles (the ground
    showing under the seat, in the ground's palette) and a block (seat, legs, ground)."""
    park = tiles_of(Image.open(path('gfx', 'tilesets', 'park.png')).convert('L'))
    for name, (first, grounds) in TILESETS.items():
        png = path('gfx', 'tilesets', name + '.png')
        im = Image.open(png).convert('L')
        if im.height < 96:                    # Kanto: no second VRAM bank yet
            big = Image.new('L', (128, 96), 255)
            big.paste(im, (0, 0))
            im = big
        tiles = tiles_of(im)
        pal = palettes(name)
        meta_path = path('data', 'tilesets', name + '_metatiles.bin')
        meta = open(meta_path, 'rb').read()
        assert len(meta) == BENCH_BLOCK * 16, (name, len(meta))
        new_tiles = {}                        # tile id -> (image, palette)
        for k in range(8):
            new_tiles[first + k] = (park[BENCH_TILES[k]], 'GRAY')
        blocks, colls = b'', ''
        for g, ground in enumerate(grounds):
            gt = meta[ground * 16:ground * 16 + 16]
            legs = []
            for k in range(4):
                tid = first + 8 + g * 4 + k
                under = gt[8 + k]             # the ground tile in that place
                gp = tiles[png_index(under)].load()
                tile = park[BENCH_TILES[8 + k]].copy()
                px = tile.load()
                for y in range(3, 8):         # below the seat
                    for x in range(8):
                        if px[x, y] == 255:
                            px[x, y] = gp[x, y]
                new_tiles[tid] = (tile, pal[under])
                legs.append(tid)
            blocks += bytes(range(first, first + 8)) + bytes(legs) + gt[12:16]
            colls += '\ttilecoll NAP, NAP, FLOOR, FLOOR ; %02x (hack: bench on block %02x, tools/hack/route_benches.py)\n' % (
                BENCH_BLOCK + g, ground)
        lines = open(path('gfx', 'tilesets', name + '_palette_map.asm'), encoding='utf-8', newline='').read().split('\n')
        bank1 = [i for i, l in enumerate(lines) if l.strip().startswith('tilepal 1,')]
        for tid, (tile, p) in new_tiles.items():
            idx = png_index(tid)
            assert set(tiles[idx].getdata()) <= {255}, (name, hex(tid), 'tile slot not free')
            im.paste(tile, ((idx % 16) * 8, (idx // 16) * 8))
            i = bank1[(tid - 0x80) // 8]
            head, cols = lines[i].split('tilepal 1,')
            cols = [c.strip() for c in cols.split(',')]
            cols[(tid - 0x80) % 8] = p
            lines[i] = head + 'tilepal 1, ' + ', '.join(cols)
        im.save(png)
        open(path('gfx', 'tilesets', name + '_palette_map.asm'), 'w', encoding='utf-8', newline='').write('\n'.join(lines))
        open(meta_path, 'wb').write(meta + blocks)
        coll_path = path('data', 'tilesets', name + '_collision.asm')
        s = open(coll_path, encoding='utf-8', newline='').read().rstrip('\n') + '\n' + colls
        open(coll_path, 'w', encoding='utf-8', newline='').write(s)
        print('%s: bench tiles $%02x-$%02x, blocks $%02x-$%02x' % (
            name, first, max(new_tiles), BENCH_BLOCK, BENCH_BLOCK + len(grounds) - 1))


def read(*p):
    return open(path(*p), encoding='utf-8').read()


def collision(tileset):
    return [m.groups() for m in re.finditer(r'tilecoll (\w+), (\w+), (\w+), (\w+)',
                                            read('data', 'tilesets', tileset + '_collision.asm'))]


def walkable(c):
    return not ('WALL' in c or 'WATER' in c or c in ('NAP', 'COUNTER', 'BUOY', 'WATERFALL', 'WHIRLPOOL',
                                                     'CUT_TREE', 'HEADBUTT_TREE', 'PIT'))


def components(squares):
    """number of 4-connected components of a set of (x, y)"""
    seen, n = set(), 0
    for s in squares:
        if s in seen:
            continue
        n += 1
        stack = [s]
        seen.add(s)
        while stack:
            x, y = stack.pop()
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q in squares and q not in seen:
                    seen.add(q)
                    stack.append(q)
    return n


def map_info():
    """label -> (const, tileset, environment); const -> label"""
    maps = {m.group(1): (m.group(2), m.group(3)) for m in
            re.finditer(r'map (\w+), TILESET_(\w+), (\w+),', read('data', 'maps', 'maps.asm'))}
    consts = dict(re.findall(r'map_attributes (\w+), (\w+),', read('data', 'maps', 'attributes.asm')))
    return maps, consts, {v: k for k, v in consts.items()}


def place(dry):
    maps, consts, by_const = map_info()
    blocks_asm = read('data', 'maps', 'blocks.asm')
    sizes = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in
             re.finditer(r'map_const (\w+),\s*(\d+),\s*(\d+)', read('constants', 'map_constants.asm'))}
    report = []
    for label, (tileset, _) in sorted(maps.items()):
        ts = tileset.lower()
        if not label.startswith('Route') or ts not in TILESETS:
            continue
        grounds = TILESETS[ts][1]
        coll = collision(ts)
        w, h = sizes[consts[label]]
        blk_path = path(re.search(r'%s_Blocks:\n(?:\w+_Blocks:\n)*\tINCBIN "([^"]+)"' % label, blocks_asm).group(1))
        blk = bytearray(open(blk_path, 'rb').read())
        if any(BENCH_BLOCK <= b < BENCH_BLOCK + len(grounds) for b in blk):
            report.append('%-22s already has a bench' % label)
            continue
        s = read('maps', label + '.asm')
        busy = set()
        caves = []
        for m in re.finditer(r'warp_event\s+(\d+),\s*(\d+), (\w+)', s):
            x, y = int(m.group(1)), int(m.group(2))
            busy.add((x, y))
            dest = by_const.get(m.group(3))
            if dest and maps.get(dest, ('', ''))[1] in ('CAVE', 'DUNGEON'):
                caves.append((x, y))
        for m in re.finditer(r'(?:coord|bg)_event\s+(\d+),\s*(\d+)', s):
            busy.add((int(m.group(1)), int(m.group(2))))
        for m in re.finditer(r'object_event\s+(\d+),\s*(\d+), \w+, \w+, (\d+), (\d+)', s):
            x, y, rx, ry = map(int, m.groups())
            for dx in range(-rx, rx + 1):
                for dy in range(-ry, ry + 1):
                    busy.add((x + dx, y + dy))

        def squares(b):
            out = set()
            for by in range(h):
                for bx in range(w):
                    c = coll[b[by * w + bx]]
                    for k in range(4):
                        if walkable(c[k]):
                            out.add((bx * 2 + k % 2, by * 2 + k // 2))
            return out
        before = squares(blk)
        n_before = components(before)
        if caves:
            targets = caves
        else:
            sx = sum(x for x, _ in before) / len(before)
            sy = sum(y for _, y in before) / len(before)
            targets = [(sx, sy)]
        options = []
        for by in range(1, h - 1):
            for bx in range(1, w - 1):
                if blk[by * w + bx] not in grounds:
                    continue
                area = {(bx * 2 + dx, by * 2 + dy) for dx in range(-2, 4) for dy in range(-2, 4)}
                if area & busy:
                    continue
                trial = bytearray(blk)
                trial[by * w + bx] = BENCH_BLOCK + grounds.index(blk[by * w + bx])
                after = squares(trial)
                if components(after) != n_before:
                    continue
                if not {(bx * 2, by * 2 + 2), (bx * 2 + 1, by * 2 + 2)} & after:
                    continue            # (room to stand below it, facing up)
                cx, cy = bx * 2 + 1, by * 2 + 1
                dist = min(((cx - x) ** 2 + (cy - y) ** 2) ** 0.5 for x, y in targets)
                backed = not ({(bx * 2, by * 2 - 1), (bx * 2 + 1, by * 2 - 1)} & before)
                options.append((dist - (4 if backed else 0), bx, by))
        if not options:
            report.append('%-22s no room for a bench' % label)
            continue
        _, bx, by = min(options)
        blk[by * w + bx] = BENCH_BLOCK + grounds.index(blk[by * w + bx])
        if not dry:
            open(blk_path, 'wb').write(bytes(blk))
        report.append('%-22s bench at (%d, %d)%s' % (label, bx * 2, by * 2, ' by a cave entrance' if caves else ''))
    print('\n'.join(report))


if __name__ == '__main__':
    if sys.argv[1] == 'gfx':
        gfx()
    else:
        place('--dry' in sys.argv)
