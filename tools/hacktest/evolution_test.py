#!/usr/bin/env python3
"""
Evolution tests: gives the party one Pokémon a level below its evolution and Rare Candies,
then uses a Rare Candy from the bag through the menus, and checks the result.

  - Wurmple (level 6, even Attack DV) -> Silcoon; (odd Attack DV) -> Cascoon
  - Nincada (level 19) with Poké Balls in the bag -> Ninjask, and Shedinja joins the party
    (one Poké Ball used up)

Uses a cached snapshot of the overworld on Route 29 (after the first battle, run away).

Usage: evolution_test.py ROM SYM OUT_DIR
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot, ROOT  # noqa: E402
import route_starter as rs  # noqa: E402
from species_viewer import run_away, species_numbers  # noqa: E402

CACHE = os.path.join(os.path.dirname(__file__), 'cache')
RARE_CANDY, POKE_BALL = 0x20, 0x05
CURSOR = 0xed


def overworld_snapshot(rom, sym, out):
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(open(rom, 'rb').read()).hexdigest()[:16]
    path = os.path.join(CACHE, 'route29_%s.state' % key)
    if not os.path.exists(path):
        print('(playing to Route 29 to make the snapshot...)')
        p = Autopilot(rom, sym, out)
        rs.play_to_first_battle(p, lambda *a: None)
        run_away(p)
        p.mash(120, 'b')
        open(path, 'wb').write(p.emu.save_state())
        p.close()
    return open(path, 'rb').read()


def alloc_species(p, index):
    mem = p.emu.memory(2)
    used = p.L['wPokemonIndexTableUsedSlots']
    for slot in range(1, int(mem[used]) + 1):
        e = p.L['wPokemonIndexTableEntries'] + (slot - 1) * 2
        if (int(mem[e]) | int(mem[e + 1]) << 8) == index:
            return slot
    new_id = int(mem[used]) + 1
    e = p.L['wPokemonIndexTableEntries'] + (new_id - 1) * 2
    mem[e], mem[e + 1] = index & 0xff, index >> 8
    mem[used] = new_id
    return new_id


def setup(p, species_index, level, exp, dvs, balls):
    mem = p.emu.memory(2)
    sid = alloc_species(p, species_index)
    w = lambda name, v, o=0: mem.__setitem__(p.L[name] + o, v)  # noqa: E731
    w('wPartyCount', 1)
    w('wPartySpecies', sid)
    w('wPartySpecies', 0xff, 1)
    w('wPartyMon1Species', sid)
    w('wPartyMon1Level', level)
    for i in range(3):
        w('wPartyMon1Exp', (exp >> (8 * (2 - i))) & 0xff, i)
    w('wPartyMon1DVs', dvs >> 8)
    w('wPartyMon1DVs', dvs & 0xff, 1)
    w('wNumItems', 1)
    for i, v in enumerate((RARE_CANDY, 1, 0xff)):
        w('wItems', v, i)
    w('wNumBalls', 1 if balls else 0)
    for i, v in enumerate((POKE_BALL, balls, 0xff) if balls else (0xff,)):
        w('wBalls', v, i)


def cursor_row(p):
    mem = p.emu.memory(2)
    for y in range(18):
        for x in range(20):
            if int(mem[p.L['wTilemap'] + y * 20 + x]) == CURSOR:
                return y
    return None


def choose(p, text):
    """Move the menu cursor to the row containing text, then press A."""
    for _ in range(12):
        rows = p.screen_text().split('\n')
        target = next((y for y, r in enumerate(rows) if text in r), None)
        cur = cursor_row(p)
        if target is not None and cur == target:
            p.step(('a',), 4)
            p.step((), 20)
            return
        p.step(('down' if cur is None or target is None or cur < target else 'up',), 4)
        p.step((), 10)
    raise RuntimeError('could not choose %r' % text)


def use_rare_candy(p):
    p.step(('start',), 4)
    p.wait_text('PACK', 300, button=None)
    p.step((), 10)
    choose(p, 'PACK')
    p.wait_text('RARE CANDY', 300, button=None)
    p.step((), 20)
    p.step(('a',), 4)               # the item
    p.wait_text('USE', 200, button=None)
    p.step((), 10)
    choose(p, 'USE')
    p.step((), 60)
    p.step(('a',), 4)               # the first Pokémon
    # level up, evolution (A only: B would stop the evolution), back to the map
    for _ in range(300):
        p.step(('a',), 4)
        p.step((), 16)


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    state = overworld_snapshot(rom, sym, out)
    results = []

    def check(name, ok, info):
        results.append(ok)
        print('%s  %s (%s)' % ('PASS' if ok else 'FAIL', name, info), flush=True)

    def run(case, species, level, exp, dvs, balls):
        p = Autopilot(rom, sym, out)
        p.step((), 2)
        p.emu.load_state(state)
        setup(p, nums[species], level, exp, dvs, balls)
        use_rare_candy(p)
        p.shot(case)
        count = p.ram('wPartyCount')
        party = [p.species_index(p.ram('wPartySpecies', i)) for i in range(count)]
        names = [next((k for k, v in nums.items() if v == x), str(x)) for x in party]
        ball_count = p.ram('wBalls', 1) if p.ram('wNumBalls') else 0
        candies = p.ram('wItems', 1) if p.ram('wNumItems') else 0
        p.close()
        return names, (ball_count, candies)

    names, _ = run('wurmple_even', 'WURMPLE', 6, 216, 0x20aa, 0)
    check('Wurmple with an even Attack DV evolves into Silcoon', names == ['SILCOON'], 'party %s' % names)
    names, _ = run('wurmple_odd', 'WURMPLE', 6, 216, 0x30aa, 0)
    check('Wurmple with an odd Attack DV evolves into Cascoon', names == ['CASCOON'], 'party %s' % names)
    names, (balls, candies) = run('nincada', 'NINCADA', 19, 5487, 0x8888, 3)
    check('Nincada evolves into Ninjask and Shedinja joins, using a Poké Ball',
          names == ['NINJASK', 'SHEDINJA'] and balls == 2 and candies == 0,
          'party %s, balls left %d, rare candies left %d' % (names, balls, candies))
    names, balls = run('nincada_no_ball', 'NINCADA', 19, 5487, 0x8888, 0)
    check('Without a Poké Ball, only Ninjask', names == ['NINJASK'], 'party %s' % names)
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
