#!/usr/bin/env python3
"""
Scarlet/Violet TMs lying on the routes (hack; the user's choice: 2 per route). Each route gets two
TM balls (tmball) with TMs that the route's wild Pokémon can learn, a little ahead of the badges
the player has when reaching it (shop set <= badges + 3), each TM on at most one route
and none of the Game Corner prizes.

A ball goes on a walkable square away from warps, signs, triggers and people, that the player can
reach and stand next to, and only where blocking that square cuts nothing off (the same check
route_benches.py uses): mostly nooks and corners. Not on map edges (connections), grass or water.

Usage: sv_tm_balls.py [--dry]
Rewrites its own lines in maps/Route*.asm (object events and scripts marked "sv_tm_balls") and the
event flags between its markers in constants/event_flags.asm; tools/hack/data/sv_tm_balls.txt lists
them. Run it again after changing a route (the same TMs go back if nothing changed).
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


def choose_spots(label, n):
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
    # the part of the map the player walks in: the biggest piece
    pieces, seen = [], set()
    for s in sq:
        if s in seen:
            continue
        comp, stack = {s}, [s]
        seen.add(s)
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
    near_busy = {(x + dx, y + dy) for x, y in m.busy for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    near_warp = {(x + dx, y + dy) for x, y, _ in m.warps for dx in range(-2, 3) for dy in range(-2, 3)}
    opts = []
    for (x, y) in main:
        if x < 2 or y < 2 or x >= W - 2 or y >= H - 2:
            continue
        if (x, y) in grass or (x, y) in near_busy or (x, y) in near_warp:
            continue
        nb = [q for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q in main]
        if not nb or rb.components(sq - {(x, y)}) != n0:
            continue
        # prefer nooks (one way in), then squares by a wall
        opts.append((len(nb), x, y))
    opts.sort()
    chosen = []
    for _, x, y in opts:
        if all(abs(x - a) + abs(y - b) >= 10 for a, b in chosen):
            chosen.append((x, y))
            sq = sq - {(x, y)}
            if len(chosen) == n:
                break
    return chosen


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
        s = strip_old(read(path))
        nobj = len(re.findall(r'^\tobject_event', s, re.M))
        room = min(PER_ROUTE, MAX_OBJECTS - nobj)
        const = consts[label]
        spots = choose_spots(label, room) if room > 0 else []
        species = wild.get(const, set())
        badges = BADGES.get(num, 16)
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
            report.append('%-8s TM%-3d %-16s set %2d (%d of %d wild Pokémon learn it) at (%d, %d)'
                          % (label, t, mv, st, sum(mv in LEARNS.get(sp, ()) for sp in species),
                             len(species), x, y))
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
