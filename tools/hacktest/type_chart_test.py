#!/usr/bin/env python3
"""
Check the type chart in the built ROM against the modern (Generation 6+) type chart.

Reads TypeMatchups from the ROM and runs the same lookup the battle engine does
(BattleCommand_Stab / CheckTypeMatchup: every table entry for the move's type whose
defender is one of the target's two types multiplies the damage, x/10, in order) for
every attacking type against every defender: 18 single types and 153 type pairs, with
and without Foresight. Also checks the type names, the Pokédex type search table,
the Fairy retypes and the Fairy moves.

Usage: type_chart_test.py ROM SYM
"""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))

# The modern type chart, typed independently of data/types/type_matchups.asm.
# Rows: attacker. Columns: defender, in this order. 2 = super effective, h = half, 0 = none.
ORDER = ['NORMAL', 'FIRE', 'WATER', 'ELECTRIC', 'GRASS', 'ICE', 'FIGHTING', 'POISON', 'GROUND',
         'FLYING', 'PSYCHIC_TYPE', 'BUG', 'ROCK', 'GHOST', 'DRAGON', 'DARK', 'STEEL', 'FAIRY']
CHART = """
NORMAL       1 1 1 1 1 1 1 1 1 1 1 1 h 0 1 1 h 1
FIRE         1 h h 1 2 2 1 1 1 1 1 2 h 1 h 1 2 1
WATER        1 2 h 1 h 1 1 1 2 1 1 1 2 1 h 1 1 1
ELECTRIC     1 1 2 h h 1 1 1 0 2 1 1 1 1 h 1 1 1
GRASS        1 h 2 1 h 1 1 h 2 h 1 h 2 1 h 1 h 1
ICE          1 h h 1 2 h 1 1 2 2 1 1 1 1 2 1 h 1
FIGHTING     2 1 1 1 1 2 1 h 1 h h h 2 0 1 2 2 h
POISON       1 1 1 1 2 1 1 h h 1 1 1 h h 1 1 0 2
GROUND       1 2 1 2 h 1 1 2 1 0 1 h 2 1 1 1 2 1
FLYING       1 1 1 h 2 1 2 1 1 1 1 2 h 1 1 1 h 1
PSYCHIC_TYPE 1 1 1 1 1 1 2 2 1 1 h 1 1 1 1 0 h 1
BUG          1 h 1 1 2 1 h h 1 h 2 1 1 h 1 2 h h
ROCK         1 2 1 1 1 2 h 1 h 2 1 2 1 1 1 1 h 1
GHOST        0 1 1 1 1 1 1 1 1 1 2 1 1 2 1 h 1 1
DRAGON       1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 1 h 0
DARK         1 1 1 1 1 1 h 1 1 1 2 1 1 2 1 h 1 h
STEEL        1 h h h 1 2 1 1 1 1 1 1 2 1 1 1 h 2
FAIRY        1 h 1 1 1 1 2 h 1 1 1 1 1 1 2 2 h 1
"""
VAL = {'1': 1.0, '2': 2.0, 'h': 0.5, '0': 0.0}
# The engine computes x/10 with integer division: x0.25 comes out as 2/10.
ENGINE_UNITS = {0.0: 0, 0.25: 2, 0.5: 5, 1.0: 10, 2.0: 20, 4.0: 40}

RETYPED = {   # base_stats file: types (modern games)
    'clefairy': ('FAIRY', 'FAIRY'), 'clefable': ('FAIRY', 'FAIRY'), 'cleffa': ('FAIRY', 'FAIRY'),
    'jigglypuff': ('NORMAL', 'FAIRY'), 'wigglytuff': ('NORMAL', 'FAIRY'),
    'igglybuff': ('NORMAL', 'FAIRY'), 'mr__mime': ('PSYCHIC_TYPE', 'FAIRY'),
    'togepi': ('FAIRY', 'FAIRY'), 'togetic': ('FAIRY', 'FLYING'), 'snubbull': ('FAIRY', 'FAIRY'),
    'granbull': ('FAIRY', 'FAIRY'), 'marill': ('WATER', 'FAIRY'), 'azumarill': ('WATER', 'FAIRY'),
}
FAIRY_MOVES = ('SWEET_KISS', 'CHARM', 'MOONLIGHT')


def type_values():
    vals, v = {}, 0
    for ln in open(os.path.join(ROOT, 'constants', 'type_constants.asm'), encoding='utf-8'):
        ln = ln.split(';')[0].strip()
        if ln == 'const_def':
            v = 0
        elif ln.startswith('const_next'):
            v = int(ln.split()[1])
        elif ln.startswith('const '):
            vals[ln.split()[1]] = v
            v += 1
    return vals


def symbol(sym, name):
    for ln in open(sym, encoding='utf-8', errors='replace'):
        m = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) (\S+)\s*$', ln)
        if m and m.group(3) == name:
            return int(m.group(1), 16) * 0x4000 + int(m.group(2), 16) - (0x4000 if int(m.group(1), 16) else 0)
    raise SystemExit('symbol not found: ' + name)


def main():
    rom = open(sys.argv[1], 'rb').read()
    sym = sys.argv[2]
    T = type_values()
    fails = []

    def check(ok, msg):
        if not ok:
            fails.append(msg)

    # ---- the table as the engine sees it ----
    p = symbol(sym, 'TypeMatchups')
    before, after, cur = [], [], None
    cur = before
    while True:
        b = rom[p]
        if b == 0xff:
            break
        if b == 0xfe:
            cur = after
            p += 1
            continue
        cur.append((rom[p], rom[p + 1], rom[p + 2]))
        p += 3

    def engine(atk, d1, d2, foresight):
        x = 10
        for a, d, eff in before + ([] if foresight else after):
            if a == atk and (d == d1 or d == d2):
                x = x * eff // 10
        return x

    ref = {}
    for ln in CHART.strip().splitlines():
        parts = ln.split()
        for dfn, v in zip(ORDER, parts[1:]):
            ref[parts[0], dfn] = VAL[v]
    assert len(ref) == 18 * 18

    pairs = [(t, t) for t in ORDER] + [(ORDER[i], ORDER[j]) for i in range(18) for j in range(i + 1, 18)]
    count = 0
    for atk in ORDER:
        for d1, d2 in pairs:
            mult = ref[atk, d1] * (ref[atk, d2] if d2 != d1 else 1.0)
            want = ENGINE_UNITS[mult]
            got = engine(T[atk], T[d1], T[d2], False)
            check(got == want, '%s vs %s/%s: got x%s, want x%s' % (atk, d1, d2, got / 10, want / 10))
            # Foresight: Normal and Fighting moves hit Ghosts as if they had no immunity
            if 'GHOST' in (d1, d2) and atk in ('NORMAL', 'FIGHTING'):
                other = d2 if d1 == 'GHOST' else d1
                fmult = ref[atk, other] if other != 'GHOST' else 1.0
                got = engine(T[atk], T[d1], T[d2], True)
                check(got == ENGINE_UNITS[fmult], 'Foresight: %s vs %s/%s: got x%s' % (atk, d1, d2, got / 10))
            count += 1
    print('%s  type chart: %d attacker/defender combinations (18 single + 153 dual types each)'
          % ('PASS' if not fails else 'FAIL', count))

    # ---- names, Pokédex search, Pokémon and moves ----
    n0 = len(fails)
    p = symbol(sym, 'TypeNames') + 2 * T['FAIRY']
    bank = symbol(sym, 'TypeNames') // 0x4000
    ptr = rom[p] | rom[p + 1] << 8
    name = rom[bank * 0x4000 + ptr - 0x4000:][:6]
    check(name == bytes([0x85, 0x80, 0x88, 0x91, 0x98, 0x50]), 'type name for FAIRY is %r' % name)
    p = symbol(sym, 'PokedexTypeSearchConversionTable')
    table = rom[p:p + 18]
    check(sorted(table) == sorted(T[t] for t in ORDER), 'Pokédex type search table %r' % list(table))
    for mon, types in RETYPED.items():
        src = open(os.path.join(ROOT, 'data', 'pokemon', 'base_stats', mon + '.asm'), encoding='utf-8').read()
        m = re.search(r'db (\w+), (\w+) ; type', src)
        check(m and (m.group(1), m.group(2)) == types, '%s types %s' % (mon, m and m.groups()))
    moves = open(os.path.join(ROOT, 'data', 'moves', 'moves.asm'), encoding='utf-8').read()
    for mv in FAIRY_MOVES:
        m = re.search(r'move \w+,\s*\d+, (\w+),.*;%s\s*$' % mv, moves, re.M)
        check(m and m.group(1) == 'FAIRY', '%s type %s' % (mv, m and m.group(1)))
    print('%s  Fairy name, Pokédex search, %d retyped Pokémon, %d Fairy moves'
          % ('PASS' if len(fails) == n0 else 'FAIL', len(RETYPED), len(FAIRY_MOVES)))

    for f in fails[:40]:
        print('   ', f)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
