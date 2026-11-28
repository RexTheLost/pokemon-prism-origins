#!/usr/bin/env python3
"""
Scarlet/Violet TMs lying on the routes (hack; the user's choice: 2 per route). Each route gets two
TM balls (tmball) with TMs that the route's wild Pokémon can learn, a little ahead of the badges
the player has when reaching it (shop set <= badges + 3), each TM on at most one route
and none of the Game Corner prizes.

A ball goes on a square the player walks to from the route's entrances (ledges one way; if a route
has no room on foot, on land reached by surfing), never on raised brown ground (plateaus, cliff
tops) or a spot in tools/hack/data/sv_tm_balls_rejected.txt, away from warps, signs, triggers and people, that the player can
reach and stand next to, and only where blocking that square cuts nothing off (the same check
route_benches.py uses): mostly nooks and corners. Not on map edges (connections), grass or water.

Usage: sv_tm_balls.py [--dry]
Rewrites its own lines in maps/Route*.asm (object events and scripts marked "sv_tm_balls") and the
event flags between its markers in constants/event_flags.asm; tools/hack/data/sv_tm_balls.txt lists
them. Run it again after changing a route: balls keep their TMs, and their spots unless a spot is no
longer fine (rejected, on a plateau, out of reach).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import route_benches as rb  # noqa: E402

ROOT = rb.ROOT
PER_ROUTE = 2
MAX_OBJECTS = 15
EV_B = '; hack: Scarlet/Violet TM balls (tools/hack/sv_tm_balls.py)\n'
EV_E = '; hack: end of Scarlet/Violet TM balls\n'
TAG = '; sv_tm_balls'
# badges the player usually has on reaching each route
BADGES = {
    29: 0, 30: 0, 31: 1, 32: 1, 33: 2, 34: 2, 35: 3, 36: 3, 37: 3, 38: 4, 39: 4, 40: 4, 41: 5,
    42: 6, 43: 7, 44: 7, 45: 7, 46: 1, 26: 8, 27: 8, 28: 14,
    1: 15, 2: 13, 3: 14, 4: 14, 5: 9, 6: 9, 7: 10, 8: 10, 9: 10, 10: 10, 11: 9, 12: 11, 13: 11,
    14: 11, 15: 11, 16: 12, 17: 12, 18: 12, 19: 13, 20: 13, 21: 13, 22: 15, 23: 15, 24: 9, 25: 9,
}
LEARNS = {}


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8', newline='').read()


def write(p, s):
    open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='').write(s)


def camel(c):
    return ''.join(w.capitalize() for w in c.split('_'))


def learnsets():
    files = re.findall(r'INCLUDE "data/pokemon/base_stats/(\w+)\.asm"',
                       read('data', 'pokemon', 'base_stats.asm') + read('data', 'pokemon', 'base_stats_hoenn.asm'))
    consts = re.findall(r'^\s*const (\w+)', read('constants', 'pokemon_constants.asm').split('NUM_POKEMON')[0], re.M)
    out = {}
    for c, f in zip(consts, files):
        m = re.search(r'\ttmhm ?([^\n;]*)', read('data', 'pokemon', 'base_stats', f + '.asm'))
        out[c] = set(x for x in m.group(1).strip().split(', ') if x)
    return out


def wild_species():
    out = {}
    for f in ('johto_grass', 'johto_water', 'kanto_grass', 'kanto_water'):
        s = read('data', 'wild', f + '.asm')
        for block in re.split(r'\n\tdef_(?:grass|water)_wildmons ', s)[1:]:
            name = block.split()[0]
            out.setdefault(name, set()).update(re.findall(r'dbw \d+, (\w+)', block.split('end_')[0]))
    return out


def sv_tms():
    """[(TM number, move, shop set)] from tools/hack/data/sv_tm_numbers.txt and the constants"""
    moves = re.findall(r'^\s*add_svtm\s+(\w+)', read('constants', 'item_constants.asm'), re.M)
    sets = [int(m.group(1)) for m in re.finditer(r' set (\d+) ', read('tools', 'hack', 'data', 'sv_tm_numbers.txt'))]
    assert len(sets) == len(moves)
    return [(51 + i, m, sets[i]) for i, m in enumerate(moves)]


def strip_old(s):
    lines = [l for l in s.split('\n') if TAG not in l]
    s = '\n'.join(lines)
    return re.sub(r'\n; hack: TM balls \(tools/hack/sv_tm_balls\.py\)\n(?:\w+:\n\ttmball \w+\n\n?)*', '\n', s)


HOPS = {'HOP_DOWN': ((0, 1),), 'HOP_UP': ((0, -1),), 'HOP_LEFT': ((-1, 0),), 'HOP_RIGHT': ((1, 0),),
        'HOP_DOWN_LEFT': ((0, 1), (-1, 0)), 'HOP_DOWN_RIGHT': ((0, 1), (1, 0))}
PLATEAU = None   # (block render cache)


def rejected():
    """Spots the user turned down: {label: {(x, y)}} (tools/hack/data/sv_tm_balls_rejected.txt)"""
    out = {}
    path = os.path.join(ROOT, 'tools', 'hack', 'data', 'sv_tm_balls_rejected.txt')
    if os.path.exists(path):
        for l in open(path, encoding='utf-8'):
            m = re.match(r'(Route\d+) (\d+) (\d+)', l)
            if m:
                out.setdefault(m.group(1), set()).add((int(m.group(2)), int(m.group(3))))
    return out


def plateau_squares(m):
    """Squares of raised brown ground (cliff tops, plateaus), from the rendered blocks."""
    import export_maps as em
    global PLATEAU
    if PLATEAU is None:
        PLATEAU = (em.tileset_files(), em.bg_palettes()['day'], {})
    files, colours, cache = PLATEAU
    const = 'TILESET_' + m.ts.upper()
    out = set()
    t = None
    for by in range(m.h):
        for bx in range(m.w):
            blk = m.blk[by * m.w + bx]
            key = (const, blk)
            if key not in cache:
                if t is None:
                    t = em.Tileset(const, files[const])
                im = t.render_block(blk, colours).convert('RGB')
                quads = []
                for k in range(4):
                    q = im.crop(((k % 2) * 16, (k // 2) * 16, (k % 2) * 16 + 16, (k // 2) * 16 + 16))
                    px = list(q.getdata())
                    r, g, b = (sum(p[i] for p in px) / len(px) for i in range(3))
                    quads.append(r > 170 and 125 < g < 185 and b < 105)
                cache[key] = quads
            for k in range(4):
                if cache[key][k]:
                    out.add((bx * 2 + k % 2, by * 2 + k // 2))
    return out


def walk_reachable(m):
    """Squares the player can walk to from the map's warps and edges. Ledges (HOP_*) are floor;
    standing on one and moving its way jumps over the next square (one way only). Cut trees count
    as passable (the player gets Cut)."""
    names = {}
    for by in range(m.h):
        for bx in range(m.w):
            c = m.coll[m.blk[by * m.w + bx]]
            for k in range(4):
                names[(bx * 2 + k % 2, by * 2 + k // 2)] = c[k]
    W, H = m.w * 2, m.h * 2

    def floor(q):
        return q in names and (rb.walkable(names[q]) or names[q] == 'CUT_TREE')
    start = [(x, y) for x, y, _ in m.warps]
    start += [q for q in names if floor(q) and (q[0] in (0, W - 1) or q[1] in (0, H - 1))]
    seen = set()
    stack = []
    for q in start:
        for d in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            r = (q[0] + d[0], q[1] + d[1])
            if floor(r) and r not in seen:
                seen.add(r)
                stack.append(r)
    while stack:
        x, y = stack.pop()
        hop = HOPS.get(names[(x, y)], ())
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + d[0], y + d[1])
            if d in hop:
                q2 = (x + 2 * d[0], y + 2 * d[1])
                if floor(q2) and q2 not in seen:
                    seen.add(q2)
                    stack.append(q2)
            if floor(q) and q not in seen:
                seen.add(q)
                stack.append(q)
    return seen


def pinned():
    """Spots the user picked by hand: {(label, move): (x, y)} (tools/hack/data/sv_tm_balls_pinned.txt)"""
    out = {}
    path = os.path.join(ROOT, 'tools', 'hack', 'data', 'sv_tm_balls_pinned.txt')
    if os.path.exists(path):
        for l in open(path, encoding='utf-8'):
            m = re.match(r'(Route\d+) (\w+) (\d+) (\d+)', l)
            if m:
                out[(m.group(1), m.group(2))] = (int(m.group(3)), int(m.group(4)))
    return out


def choose_spots(label, n, keep=(), force=()):
    """n spots for TM balls on route LABEL: the spots in KEEP that are still fine first."""
    m = rb.MapData(label)
    sq = m.squares(m.blk)
    grass = set()
    for by in range(m.h):
        for bx in range(m.w):
            c = m.coll[m.blk[by * m.w + bx]]
            for k in range(4):
                if 'GRASS' in c[k] or 'LEDGE' in c[k] or c[k] in ('NAP',):
                    grass.add((bx * 2 + k % 2, by * 2 + k // 2))
    W, H = m.w * 2, m.h * 2
    pieces, seen = [], set()
    for s0 in sq:
        if s0 in seen:
            continue
        comp, stack = {s0}, [s0]
        seen.add(s0)
        while stack:
            x, y = stack.pop()
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q in sq and q not in seen:
                    seen.add(q)
                    comp.add(q)
                    stack.append(q)
        pieces.append(comp)
    main = max(pieces, key=len)
    n0 = rb.components(sq)
    # (the balls this tool placed before aren't in the way)
    for mm in re.finditer(r'object_event\s+(\d+),\s*(\d+),[^\n]*sv_tm_balls', read('maps', label + '.asm')):
        m.busy.discard((int(mm.group(1)), int(mm.group(2))))
    near_busy = {(x + dx, y + dy) for x, y in m.busy for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    near_warp = {(x + dx, y + dy) for x, y, _ in m.warps for dx in range(-2, 3) for dy in range(-2, 3)}
    bad = plateau_squares(m) | rejected().get(label, set())
    reach = walk_reachable(m)

    def ok(x, y, region, chosen):
        if x < 2 or y < 2 or x >= W - 2 or y >= H - 2:
            return False
        if (x, y) in grass or (x, y) in near_busy or (x, y) in near_warp or (x, y) in bad or (x, y) in chosen:
            return False
        nb = [q for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q in region]
        if not nb or not any(q in reach for q in nb) and region is not land_region[0]:
            return False
        return rb.components(sq - {(x, y)}) == n0

    land_region = [None]

    def pick(region, chosen):
        opts = []
        for (x, y) in region:
            if ok(x, y, region, chosen):
                nb = [q for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q in region]
                # prefer nooks (one way in), then squares by a wall
                opts.append((len(nb), x, y))
        opts.sort()
        for _, x, y in opts:
            if len(chosen) == n:
                break
            if all(abs(x - a) + abs(y - b) >= 10 for a, b in chosen):
                chosen.append((x, y))
        return chosen

    # balls already placed stay where they are, if the spot is still fine
    walk = main & reach
    chosen = list(force) + [(x, y) for x, y in keep if (x, y) not in force and ok(x, y, walk, list(force))]
    chosen = chosen[:n]
    chosen = pick(walk, chosen)
    if len(chosen) < n:
        # not enough room on foot: land the player reaches by surfing (Route 21's islands)
        water = set()
        for by in range(m.h):
            for bx in range(m.w):
                c = m.coll[m.blk[by * m.w + bx]]
                for k in range(4):
                    if 'WATER' in c[k]:
                        water.add((bx * 2 + k % 2, by * 2 + k // 2))
        near_water = {(x + dx, y + dy) for x, y in water for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))}
        land = set()
        for piece in pieces:
            if piece is not main and len(piece) >= 6 and piece & near_water:
                land |= piece
        land_region[0] = land
        chosen = [c for c in chosen] + [(x, y) for x, y in keep if (x, y) not in chosen and ok(x, y, land, chosen)]
        chosen = pick(land, chosen[:n])
    return chosen[:n]


def main():
    dry = '--dry' in sys.argv
    global LEARNS
    LEARNS = learnsets()
    wild = wild_species()
    maps, consts, _ = rb.map_info()
    routes = sorted((int(re.match(r'Route(\d+)$', l).group(1)), l) for l in maps if re.match(r'Route\d+$', l))
    routes.sort(key=lambda r: (BADGES.get(r[0], 16), r[0]))
    tms = sv_tms()
    # the Game Corner prizes aren't on the routes too
    prizes = set(re.findall(r'loadmem wCurTMNum, (\w+)_TMNUM', read('maps', 'GoldenrodGameCorner.asm')
                            + read('maps', 'CeladonGameCornerPrizeRoom.asm')))
    used, flags, report = set(prizes), [], []
    for num, label in routes:
        path = os.path.join('maps', label + '.asm')
        text = read(path)
        # balls placed before keep their TM; their spots stay unless no longer fine
        before = [(int(m_.group(1)), int(m_.group(2)), m_.group(3)) for m_ in
                  re.finditer(r'object_event\s+(\d+),\s*(\d+),[^\n]*EVENT_\w+?_TM_(\w+) ' + re.escape(TAG), text)]
        s = strip_old(text)
        nobj = len(re.findall(r'^\tobject_event', s, re.M))
        room = min(PER_ROUTE, MAX_OBJECTS - nobj)
        const = consts[label]
        pins = {mv: xy for (lb, mv), xy in pinned().items() if lb == label}
        before = [(pins.get(mv, (x, y))[0], pins.get(mv, (x, y))[1], mv) for x, y, mv in before]
        spots = choose_spots(label, room, [(x, y) for x, y, _ in before],
                             [xy for mv, xy in pins.items()]) if room > 0 else []
        species = wild.get(const, set())
        badges = BADGES.get(num, 16)
        by_move = {mv: (t, mv, st) for t, mv, st in tms}
        if before:
            kept = {(x, y): mv for x, y, mv in before}
            leftover = [mv for x, y, mv in before if (x, y) not in spots]
            extra = [c for c in sorted(tms, key=lambda c: (-sum(c[1] in LEARNS.get(sp, ()) for sp in species), -c[2]))
                     if c[1] not in used and c[1] not in kept.values() and c[2] <= badges + 3]
            picks = []
            for sp in spots:
                if sp in kept:
                    picks.append(by_move[kept[sp]])
                elif leftover:
                    picks.append(by_move[leftover.pop(0)])
                else:
                    picks.append(extra.pop(0))
        else:
            cands = [(t, mv, st) for t, mv, st in tms if mv not in used and st <= badges + 3]
            cands.sort(key=lambda c: (-sum(c[1] in LEARNS.get(sp, ()) for sp in species), -c[2], c[0]))
            picks = cands[:len(spots)]
        objs, scripts = [], []
        for (x, y), (t, mv, st) in zip(spots, picks):
            used.add(mv)
            ev = 'EVENT_%s_TM_%s' % (const, mv)
            flags.append(ev)
            lab = '%sTM%s' % (label, camel(mv))
            objs.append('\tobject_event %2d, %2d, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, '
                        'OBJECTTYPE_ITEMBALL, 0, %s, %s %s' % (x, y, lab, ev, TAG))
            scripts.append('%s:\n\ttmball %s\n' % (lab, mv))
            moved = '' if not before or (x, y) in {(a_, b_) for a_, b_, _ in before} else '  (moved)'
            report.append('%-8s TM%-3d %-16s set %2d (%d of %d wild Pokémon learn it) at (%d, %d)%s'
                          % (label, t, mv, st, sum(mv in LEARNS.get(sp, ()) for sp in species),
                             len(species), x, y, moved))
        if len(spots) < PER_ROUTE:
            report.append('%-8s only %d ball(s): %s' % (label, len(spots), 'objects full' if room < PER_ROUTE else 'no room'))
        if objs:
            # object events: after the last one
            last = list(re.finditer(r'^\tobject_event[^\n]*\n', s, re.M))
            if last:
                i = last[-1].end()
            else:
                i = s.index('\tdef_object_events\n') + len('\tdef_object_events\n')
            s = s[:i] + '\n'.join(objs) + '\n' + s[i:]
            # scripts: before the map events
            j = s.index('%s_MapEvents:' % label)
            s = s[:j] + '; hack: TM balls (tools/hack/sv_tm_balls.py)\n' + '\n'.join(scripts) + '\n' + s[j:]
        if not dry:
            write(path, s)
    ef = read('constants', 'event_flags.asm')
    if EV_B in ef:
        a = ef.index(EV_B)
        ef = ef[:a] + ef[ef.index(EV_E) + len(EV_E):]
    anchor = '\tconst_next 600\n'
    assert ef.count(anchor) == 1
    ef = ef.replace(anchor, EV_B + ''.join('\tconst %s\n' % f for f in flags) + EV_E + anchor, 1)
    if not dry:
        write(os.path.join('constants', 'event_flags.asm'), ef)
        write(os.path.join('tools', 'hack', 'data', 'sv_tm_balls.txt'),
              'TM balls on the routes (tools/hack/sv_tm_balls.py)\n' + '\n'.join(report) + '\n')
    print('\n'.join(report))
    print('%d TM balls on %d routes' % (len(flags), len(routes)))


if __name__ == '__main__':
    main()
