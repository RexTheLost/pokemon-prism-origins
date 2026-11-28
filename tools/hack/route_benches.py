#!/usr/bin/env python3
"""
Benches (hack): the National Park bench, for napping (COLL_NAP), on the routes and in caves.

  gfx NAME...   adds the bench to tilesets (see TILESETS): the park bench's seat (8 tiles) and,
                for each kind of ground, its legs over that ground (4 tiles, in the ground's
                palette) and a block (from the tileset's first free block on), with its
                collision (seat: COLL_NAP). Done for johto and kanto (routes) and cave; run
                again after adding a ground to TILESETS, it adds only the new grounds.
  place [--dry] puts one bench on each route that has room (see choose_spot).
  put MAP NEAR  puts a bench on map MAP (label, e.g. UnionCave1F) as near as it can to its
                warp to map NEAR (constant, e.g. ROUTE_32).
  at MAP X Y    puts a bench on map MAP with its top left corner at (X, Y) (even numbers),
                if that's ground and walking stays the same.
  remove MAP    takes the bench off map MAP (back to the ground it stood on).

A spot is only chosen on plain ground, away from events and objects, and only where walking
stays the same (every place that could be reached still can).
"""
import os
import re
import sys

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
BENCH_TILES = [0x07, 0x08, 0x09, 0x0a, 0x17, 0x18, 0x19, 0x1a, 0x27, 0x28, 0x29, 0x2a]   # park
# tileset: (first new tile id, [ground blocks a bench can stand on], first bench block)
TILESETS = {
    'johto': (0xc0, [0x01, 0x02, 0x71], 0x80),               # gray ground, green ground, brown path
    'kanto': (0x80, [0x31, 0x01, 0x0a, 0x2c, 0x55, 0x05, 0x7b], 0x80),   # gray, gray, green, brown, brown, dock, pale (Power Plant)
    'cave': (0x80, [0x02, 0x09], 0x40),                      # cave floors
}


def path(*p):
    return os.path.join(ROOT, *p)


def read(*p):
    return open(path(*p), encoding='utf-8').read()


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


def gfx(names):
    """The bench: 8 seat tiles (GRAY) shared, then for each ground 4 leg tiles (the ground
    showing under the seat, in the ground's palette) and a block (seat, legs, ground)."""
    park = tiles_of(Image.open(path('gfx', 'tilesets', 'park.png')).convert('L'))
    for name in names:
        first, grounds, first_block = TILESETS[name]
        png = path('gfx', 'tilesets', name + '.png')
        im = Image.open(png).convert('L')
        if im.height < 96:                    # no second VRAM bank of tiles yet
            big = Image.new('L', (128, 96), 255)
            big.paste(im, (0, 0))
            im = big
        tiles = tiles_of(im)
        pal = palettes(name)
        meta_path = path('data', 'tilesets', name + '_metatiles.bin')
        meta = open(meta_path, 'rb').read()
        have = len(meta) // 16 - first_block  # grounds that already have a bench block
        assert len(meta) % 16 == 0 and 0 <= have < len(grounds), (name, len(meta))
        new_tiles = {}                        # tile id -> (image, palette)
        if not have:
            for k in range(8):
                new_tiles[first + k] = (park[BENCH_TILES[k]], 'GRAY')
        blocks, colls = b'', ''
        for g, ground in enumerate(grounds):
            if g < have:
                continue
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
                first_block + g, ground)
        pal_path = path('gfx', 'tilesets', name + '_palette_map.asm')
        lines = open(pal_path, encoding='utf-8', newline='').read().split('\n')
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
        open(pal_path, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
        open(meta_path, 'wb').write(meta + blocks)
        coll_path = path('data', 'tilesets', name + '_collision.asm')
        s = open(coll_path, encoding='utf-8', newline='').read().rstrip('\n') + '\n' + colls
        open(coll_path, 'w', encoding='utf-8', newline='').write(s)
        print('%s: bench tiles $%02x-$%02x, blocks $%02x-$%02x' % (
            name, min(new_tiles), max(new_tiles), first_block + have, first_block + len(grounds) - 1))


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
    """label -> (tileset, environment); label -> const; const -> label"""
    maps = {m.group(1): (m.group(2), m.group(3)) for m in
            re.finditer(r'map (\w+), TILESET_(\w+), (\w+),', read('data', 'maps', 'maps.asm'))}
    consts = dict(re.findall(r'map_attributes (\w+), (\w+),', read('data', 'maps', 'attributes.asm')))
    return maps, consts, {v: k for k, v in consts.items()}


class MapData:
    def __init__(self, label):
        self.maps, self.consts, self.by_const = map_info()
        self.label = label
        self.ts = self.maps[label][0].lower()
        sizes = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in
                 re.finditer(r'map_const (\w+),\s*(\d+),\s*(\d+)', read('constants', 'map_constants.asm'))}
        self.w, self.h = sizes[self.consts[label]]
        blocks_asm = read('data', 'maps', 'blocks.asm')
        self.blk_path = path(re.search(r'%s_Blocks:\n(?:\w+_Blocks:\n)*\tINCBIN "([^"]+)"' % label, blocks_asm).group(1))
        self.blk = bytearray(open(self.blk_path, 'rb').read())
        self.coll = collision(self.ts)
        s = read('maps', label + '.asm')
        self.warps = [(int(m.group(1)), int(m.group(2)), m.group(3))
                      for m in re.finditer(r'warp_event\s+(\d+),\s*(\d+), (\w+)', s)]
        self.busy = {(x, y) for x, y, _ in self.warps}
        for m in re.finditer(r'(?:coord|bg)_event\s+(\d+),\s*(\d+)', s):
            self.busy.add((int(m.group(1)), int(m.group(2))))
        for m in re.finditer(r'object_event\s+(\d+),\s*(\d+), \w+, \w+, (\d+), (\d+)', s):
            x, y, rx, ry = map(int, m.groups())
            for dx in range(-rx, rx + 1):
                for dy in range(-ry, ry + 1):
                    self.busy.add((x + dx, y + dy))

    def squares(self, b):
        out = set()
        for by in range(self.h):
            for bx in range(self.w):
                c = self.coll[b[by * self.w + bx]]
                for k in range(4):
                    if walkable(c[k]):
                        out.add((bx * 2 + k % 2, by * 2 + k // 2))
        return out

    def bench_blocks(self):
        _, grounds, first_block = TILESETS[self.ts]
        return range(first_block, first_block + len(grounds))

    def choose_spot(self, targets, good=None):
        """(bx, by) of the best ground block for a bench, near the targets; or None. good(bx, by),
        if given, must also hold (fix: the player can reach it)."""
        _, grounds, first_block = TILESETS[self.ts]
        w, h, blk = self.w, self.h, self.blk
        before = self.squares(blk)
        n_before = components(before)
        if not targets:
            targets = [(sum(x for x, _ in before) / len(before), sum(y for _, y in before) / len(before))]
        options = []
        for by in range(1, h - 1):
            for bx in range(1, w - 1):
                if blk[by * w + bx] not in grounds:
                    continue
                area = {(bx * 2 + dx, by * 2 + dy) for dx in range(-2, 4) for dy in range(-2, 4)}
                if area & self.busy:
                    continue
                trial = bytearray(blk)
                trial[by * w + bx] = first_block + grounds.index(blk[by * w + bx])
                after = self.squares(trial)
                if components(after) != n_before:
                    continue
                if not {(bx * 2, by * 2 + 2), (bx * 2 + 1, by * 2 + 2)} & after:
                    continue            # (room to stand below it, facing up)
                if good and not good(bx, by):
                    continue
                cx, cy = bx * 2 + 1, by * 2 + 1
                dist = min(((cx - x) ** 2 + (cy - y) ** 2) ** 0.5 for x, y in targets)
                backed = not ({(bx * 2, by * 2 - 1), (bx * 2 + 1, by * 2 - 1)} & before)
                options.append((dist - (4 if backed else 0), bx, by))
        return min(options)[1:] if options else None

    def put(self, bx, by):
        _, grounds, first_block = TILESETS[self.ts]
        self.blk[by * self.w + bx] = first_block + grounds.index(self.blk[by * self.w + bx])

    def save(self):
        open(self.blk_path, 'wb').write(bytes(self.blk))


def place(dry):
    maps, _, _ = map_info()
    report = []
    for label, (tileset, _) in sorted(maps.items()):
        if not label.startswith('Route') or tileset.lower() not in ('johto', 'kanto'):
            continue
        m = MapData(label)
        if any(b in m.bench_blocks() for b in m.blk):
            report.append('%-22s already has a bench' % label)
            continue
        caves = [(x, y) for x, y, dest in m.warps
                 if m.maps.get(m.by_const.get(dest), ('', ''))[1] in ('CAVE', 'DUNGEON')]
        spot = m.choose_spot(caves)
        if not spot:
            report.append('%-22s no room for a bench' % label)
            continue
        m.put(*spot)
        if not dry:
            m.save()
        report.append('%-22s bench at (%d, %d)%s' % (label, spot[0] * 2, spot[1] * 2, ' by a cave entrance' if caves else ''))
    print('\n'.join(report))


# placed by hand at the user's request (Route 21: the dock, reached by Surf; Route 10 North:
# right of the Power Plant's door, the sign moved to its left)
KEEP_BENCHES = {'Route21', 'Route10North'}  # (Route 10 North: by the Power Plant door)


def reach_info(m):
    """(squares the player walks to from the map's entrances, raised brown squares) - see sv_tm_balls.py"""
    import sv_tm_balls as tb
    return tb.walk_reachable(m), tb.plateau_squares(m)


def bench_ok(m, bx, by, reach, plateau):
    """A bench at block (bx, by) works if the player can walk to its lower half (the legs row is
    floor: the player stands there facing the seat) and it isn't on raised ground (a plateau or
    cliff top)."""
    front = {(bx * 2, by * 2 + 1), (bx * 2 + 1, by * 2 + 1)}
    seat = {(bx * 2 + dx, by * 2 + dy) for dx in (0, 1) for dy in (0, 1)}
    return bool(front & reach) and not (front | seat) & plateau


def fix(dry):
    """Move the benches the player can't reach (on plateaus, cliff tops, behind walls) to ground
    by a path it can: near the map's warps (cave entrances first), else near its middle."""
    maps, _, _ = map_info()
    report = []
    for label, (tileset, env) in sorted(maps.items()):
        if tileset.lower() not in TILESETS:
            continue
        m = MapData(label)
        benches = [(i % m.w, i // m.w) for i, b in enumerate(m.blk) if b in m.bench_blocks()]
        if not benches:
            continue
        if label in KEEP_BENCHES:
            continue
        reach, plateau = reach_info(m)
        if m.ts == 'cave':
            plateau = set()   # (cave floors are brown too)
        for bx, by in benches:
            if bench_ok(m, bx, by, reach, plateau):
                continue
            _, grounds, first_block = TILESETS[m.ts]
            m.blk[by * m.w + bx] = grounds[m.blk[by * m.w + bx] - first_block]
            caves = [(x, y) for x, y, dest in m.warps
                     if m.maps.get(m.by_const.get(dest), ('', ''))[1] in ('CAVE', 'DUNGEON')]
            targets = caves or [(x, y) for x, y, _ in m.warps] or None
            spot = m.choose_spot(targets, lambda cbx, cby: bench_ok(m, cbx, cby, reach, plateau))
            if spot:
                m.put(*spot)
                report.append('%-20s bench (%d, %d) -> (%d, %d)' % (label, bx * 2, by * 2, spot[0] * 2, spot[1] * 2))
            else:
                m.put(bx, by)   # nowhere better: it stays
                report.append('%-20s bench (%d, %d) stays: no other reachable spot off the plateaus' % (label, bx * 2, by * 2))
        if not dry:
            m.save()
    print('\n'.join(report) or 'all benches can be reached')


def put(label, near):
    m = MapData(label)
    targets = [(x, y) for x, y, dest in m.warps if dest == near]
    assert targets, 'no warp to %s on %s' % (near, label)
    spot = m.choose_spot(targets)
    assert spot, 'no room for a bench on %s' % label
    m.put(*spot)
    m.save()
    print('%s: bench at (%d, %d), near the way to %s' % (label, spot[0] * 2, spot[1] * 2, near))


def at(label, x, y):
    m = MapData(label)
    _, grounds, _ = TILESETS[m.ts]
    assert x % 2 == 0 and y % 2 == 0, 'X and Y must be even'
    bx, by = x // 2, y // 2
    assert m.blk[by * m.w + bx] in grounds, 'block $%02x there is not ground a bench can stand on' % m.blk[by * m.w + bx]
    before = components(m.squares(m.blk))
    m.put(bx, by)
    assert components(m.squares(m.blk)) == before, 'a bench there would cut off part of the map'
    m.save()
    print('%s: bench at (%d, %d)' % (label, x, y))


def remove(label):
    m = MapData(label)
    _, grounds, first_block = TILESETS[m.ts]
    n = 0
    for i, b in enumerate(m.blk):
        if b in m.bench_blocks():
            m.blk[i] = grounds[b - first_block]
            n += 1
    m.save()
    print('%s: %d bench(es) removed' % (label, n))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'gfx':
        gfx(sys.argv[2:])
    elif cmd == 'place':
        place('--dry' in sys.argv)
    elif cmd == 'put':
        put(sys.argv[2], sys.argv[3])
    elif cmd == 'at':
        at(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == 'remove':
        remove(sys.argv[2])
    elif cmd == 'fix':
        fix('--dry' in sys.argv)
