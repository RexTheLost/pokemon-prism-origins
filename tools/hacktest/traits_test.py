#!/usr/bin/env python3
"""
Traits test (the MON_TRAITS byte: shiny, female, Special Defense DV - not tied to the DVs).

1. Stats screen of the first party Pokémon: the shiny star and the gender symbol follow the
   traits byte (shiny bit set / not; female bit set / not), whatever the DVs.
2. Special Defense uses its own DV: the same Pokémon (Tauros, level 50 -> 51 with a Rare Candy)
   with Special Defense DV 15 and 0 in its traits: Special Defense differs by about 15,
   Special Attack (the Special DV) doesn't.
3. Wild Pokémon (Route 29): their traits aren't derived from their DVs any more: genders of
   both kinds, Special Defense DVs that differ from the Special DV, genders that differ from
   what the DVs gave in the original game.

Usage: traits_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot  # noqa: E402
from species_viewer import run_away, species_numbers  # noqa: E402
import evolution_test as et  # noqa: E402
import route_starter as rs  # noqa: E402

SHINY_TILE, MALE_TILE, FEMALE_TILE = 0x3f, 0xef, 0xf5


def tile(p, x, y):
    return p.ram('wTilemap', y * 20 + x)


def stats_screen(rom, sym, out, traits, name):
    state = et.overworld_snapshot(rom, sym, out)
    p = Autopilot(rom, sym, out)
    p.step((), 2)
    p.emu.load_state(state)
    p.emu.memory(2)[p.L['wPartyMon1Traits']] = traits
    try:
        p.step(('start',), 4)
        p.wait_text('PACK', 300, button=None)
        p.step((), 10)
        et.choose(p, 'MON')                 # POKeMON
        p.step((), 60)
        p.step(('a',), 4)                   # the first Pokémon
        p.wait_text('STATS', 300, button=None)
        p.step((), 10)
        et.choose(p, 'STATS')
        p.step((), 120)
        p.shot('stats_' + name)
        return tile(p, 19, 0) == SHINY_TILE, tile(p, 18, 0)
    finally:
        p.close()


def spdef(rom, sym, out, dv):
    nums = species_numbers()
    state = et.overworld_snapshot(rom, sym, out)
    p = Autopilot(rom, sym, out)
    p.step((), 2)
    p.emu.load_state(state)
    et.setup(p, nums['TAUROS'], 50, 117360, 0x8888, 0)
    p.emu.memory(2)[p.L['wPartyMon1Traits']] = dv
    try:
        et.use_rare_candy(p)
        def stat(name):
            return p.ram(name) << 8 | p.ram(name, 1)
        return p.ram('wPartyMon1Level'), stat('wPartyMon1SpclAtk'), stat('wPartyMon1SpclDef')
    finally:
        p.close()


def old_female(dvs, ratio):
    value = (dvs >> 12) << 4 | (dvs >> 4 & 15)
    return ratio not in (0, 255) and (ratio == 254 or ratio >= value)


def wild(rom, sym, out, count):
    nums = species_numbers()
    ratios = {'PIDGEY': 127, 'SENTRET': 127, 'RATTATA': 127, 'HOPPIP': 127, 'TAILLOW': 127,
              'ZIGZAGOON': 127, 'HOOTHOOT': 127, 'POOCHYENA': 127}
    p = Autopilot(rom, sym, out)
    seen = []
    try:
        rs.play_to_first_battle(p, lambda *x: None)
        for n in range(count):
            if n:
                for _ in range(300):
                    if p.in_battle():
                        break
                    p.walk('left' if p.pos()[0] > 46 else 'right')
                    if not p.in_battle() and p.pos()[0] < 52:
                        p.walk('right')
                p.wait_text('FIGHT')
            idx = p.species_index(p.ram('wEnemyMonSpecies'))
            name = next((k for k, v in nums.items() if v == idx), str(idx))
            dvs = p.ram('wEnemyMonDVs') << 8 | p.ram('wEnemyMonDVs', 1)
            seen.append((name, dvs, p.ram('wEnemyMonTraits')))
            run_away(p)
    finally:
        p.close()
    females = [t >> 6 & 1 for name, _, t in seen if name in ratios]
    spdef_differs = sum(1 for _, dvs, t in seen if (t & 15) != (dvs & 15))
    gender_differs = sum(1 for name, dvs, t in seen if name in ratios and bool(t >> 6 & 1) != old_female(dvs, ratios[name]))
    return seen, females, spdef_differs, gender_differs


def main():
    rom, sym, out = sys.argv[1:4]
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    shiny, g = stats_screen(rom, sym, out, 0x80, 'shiny_male')
    check(shiny and g == MALE_TILE, 'traits shiny + male: shiny star %s, gender tile $%02x' % (shiny, g))
    shiny, g = stats_screen(rom, sym, out, 0x40, 'female')
    check(not shiny and g == FEMALE_TILE, 'traits female, not shiny: shiny star %s, gender tile $%02x' % (shiny, g))

    lv, satk15, sdef15 = spdef(rom, sym, out, 15)
    _, satk0, sdef0 = spdef(rom, sym, out, 0)
    check(lv == 51 and satk15 == satk0 and 14 <= sdef15 - sdef0 <= 16,
          'Special Defense DV 15 vs 0 (level %d): SpAtk %d / %d, SpDef %d / %d' % (lv, satk15, satk0, sdef15, sdef0))

    seen, females, spdef_differs, gender_differs = wild(rom, sym, out, 20)
    print('wild: %s' % ', '.join('%s %04x %02x' % s for s in seen))
    check(0 < sum(females) < len(females), 'wild Pokémon of both genders (%d female of %d)' % (sum(females), len(females)))
    check(spdef_differs >= len(seen) // 2, 'Special Defense DV not the Special DV in %d of %d' % (spdef_differs, len(seen)))
    check(gender_differs >= 1, 'gender not what the DVs gave in %d of %d' % (gender_differs, len(females)))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
