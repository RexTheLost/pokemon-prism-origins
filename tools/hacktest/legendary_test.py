#!/usr/bin/env python3
"""
Generation 3 legendaries test.

1. Unlocking: a new game has them hidden; entering the Hall of Fame (after Lance) runs
   Gen3Legendaries, which shows the static ones (clears their object event flags) and starts
   Latias and Latios roaming.
2. Encounters: for each static legendary, stands next to it (after the Elite Four), talks to it
   and checks the battle (species, level); without the Elite Four beaten, it isn't there.

Usage: legendary_test.py ROM SYM OUT_DIR [NAME ...]   (names from STATICS; all by default)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from species_viewer import species_numbers  # noqa: E402
import teleport as tp  # noqa: E402

# name: (map, legendary's x, y, where the player stands, direction to face, level, event flag)
STATICS = {
    'DEOXYS':   ('MOUNT_MOON_SQUARE', 9, 8, (9, 9), 'up', 30, 'EVENT_MT_MOON_SQUARE_DEOXYS'),
    'RAYQUAZA': ('DRAGONS_DEN_B1F', 17, 25, (17, 26), 'up', 70, 'EVENT_DRAGONS_DEN_B1F_RAYQUAZA'),
    'REGIROCK': ('RUINS_OF_ALPH_REGIROCK_CHAMBER', 3, 3, (3, 4), 'up', 40, 'EVENT_RUINS_OF_ALPH_REGIROCK'),
    'REGISTEEL': ('RUINS_OF_ALPH_REGISTEEL_CHAMBER', 3, 3, (3, 4), 'up', 40, 'EVENT_RUINS_OF_ALPH_REGISTEEL'),
    'REGICE': ('RUINS_OF_ALPH_REGICE_CHAMBER', 3, 3, (3, 4), 'up', 40, 'EVENT_RUINS_OF_ALPH_REGICE'),
    'KYOGRE': ('WHIRL_ISLAND_KYOGRE_CHAMBER', 9, 5, (9, 6), 'up', 70, 'EVENT_WHIRL_ISLAND_KYOGRE'),
    'GROUDON': ('CINNABAR_VOLCANO', 5, 3, (5, 4), 'up', 70, 'EVENT_CINNABAR_VOLCANO_GROUDON'),
    'JIRACHI': ('LAKE_OF_RAGE', 28, 27, (28, 28), 'up', 30, 'EVENT_LAKE_OF_RAGE_JIRACHI'),
}
SURF = {'KYOGRE'}       # reached by surfing
NIGHT = {'JIRACHI'}     # only there at night
PLAYER_SURF = 4

# doors blocked by a trainer until the Elite Four is beaten: name: (map, door x, y, inside map)
GUARDED = {
    'REGIROCK': ('RUINS_OF_ALPH_OUTSIDE', 4, 41, 'RUINS_OF_ALPH_REGIROCK_CHAMBER'),
    'REGISTEEL': ('RUINS_OF_ALPH_OUTSIDE', 14, 41, 'RUINS_OF_ALPH_REGISTEEL_CHAMBER'),
    'REGICE': ('RUINS_OF_ALPH_OUTSIDE', 10, 47, 'RUINS_OF_ALPH_REGICE_CHAMBER'),
    'KYOGRE': ('WHIRL_ISLAND_B2F', 9, 25, 'WHIRL_ISLAND_KYOGRE_CHAMBER'),
    'GROUDON': ('CINNABAR_ISLAND', 8, 5, 'CINNABAR_VOLCANO'),
}


def enter_door(rom, sym, out, name, beaten):
    """Stand two steps below the door and walk up: do we get inside?"""
    mp, x, y, inside = GUARDED[name]

    def setup(p):
        tp.set_event(p, 'EVENT_BEAT_ELITE_FOUR', beaten)
    p = tp.teleport(rom, sym, out, mp, x, y + 2, setup)
    try:
        for _ in range(3):
            p.walk('up')
            p.mash(30, button='b')
        p.step((), 120)
        p.shot('%s_door_%s' % (name.lower(), 'after' if beaten else 'before'))
        return p.map() == p.maps[inside]
    finally:
        p.close()


def encounter(rom, sym, out, name, beaten, hour=21):
    mp, lx, ly, (px, py), face, level, flag = STATICS[name]

    def setup(p):
        tp.set_event(p, 'EVENT_BEAT_ELITE_FOUR', beaten)
        tp.set_event(p, flag, not beaten)    # as Gen3Legendaries leaves it
        if name in SURF:
            p.emu.memory(2)[p.L['wPlayerState']] = PLAYER_SURF
        tp.set_hour(p, hour)
    p = tp.teleport(rom, sym, out, mp, px, py, setup)
    try:
        p.shot('%s_%s' % (name.lower(), 'after' if beaten else 'before'))
        p.step((face,), 2)
        p.step((), 10)
        p.step(('a',), 4)
        for _ in range(60):
            p.step((), 20)
            if p.in_battle():
                break
            p.step(('a',), 4)
        if not p.in_battle():
            return None, None
        p.wait_text('FIGHT', 3000)
        p.shot('%s_battle' % name.lower())
        nums = species_numbers()
        idx = p.species_index(p.ram('wEnemyMonSpecies'))
        return next((k for k, v in nums.items() if v == idx), str(idx)), p.ram('wEnemyMonLevel')
    finally:
        p.close()


def unlock(rom, sym, out, caught=()):
    """Enter the Hall of Fame on a new-game state (with CAUGHT in the Pokédex); follow Lance
    until Gen3Legendaries runs."""
    nums = species_numbers()

    def setup(p):
        mem = p.emu.memory(2)
        for name in caught:
            n = nums[name] - 1
            mem[p.L['wPokedexCaught'] + n // 8] = int(mem[p.L['wPokedexCaught'] + n // 8]) | 1 << (n % 8)
        for _, _, _, _, _, _, flag in STATICS.values():
            tp.set_event(p, flag, True)          # as on a new game
        tp.set_event(p, 'EVENT_BEAT_ELITE_FOUR', False)
    p = tp.teleport(rom, sym, out, 'HALL_OF_FAME', 4, 13, setup)
    try:
        for _ in range(400):
            p.step(('a',), 4)
            p.step((), 12)
            if tp.event(p, 'EVENT_BEAT_ELITE_FOUR') and (p.ram('wRoamMon4Species') or 'LATIOS' in caught):
                break
        p.step((), 60)
        shown = {n: not tp.event(p, s[6]) for n, s in STATICS.items()}
        roam = {name: p.species_index(p.ram('wRoamMon%dSpecies' % slot))
                for slot, name in ((3, 'LATIAS'), (4, 'LATIOS'))}
        return shown, {k: v == nums[k] for k, v in roam.items()}
    finally:
        p.close()


def main():
    rom, sym, out = sys.argv[1:4]
    names = sys.argv[4:] or list(STATICS)
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    shown, roaming = unlock(rom, sym, out)
    check(all(shown.values()), 'entering the Hall of Fame shows the legendaries: %s' % shown)
    check(all(roaming.values()), 'and Latias/Latios start roaming: %s' % roaming)
    shown, roaming = unlock(rom, sym, out, caught=('RAYQUAZA', 'LATIOS'))
    check(not shown['RAYQUAZA'] and shown['DEOXYS'] and roaming['LATIAS'] and not roaming['LATIOS'],
          'with Rayquaza and Latios caught, only the others come (back): %s %s' % (shown, roaming))
    for name in names:
        if name in GUARDED:
            check(not enter_door(rom, sym, out, name, False), '%s: a trainer blocks the door before the Elite Four' % name)
            check(enter_door(rom, sym, out, name, True), '%s: the door can be entered after the Elite Four' % name)
        species, level = encounter(rom, sym, out, name, True)
        want = STATICS[name][5]
        check(species == name and level == want, '%s: battle after the Elite Four (%s, level %s)' % (name, species, level))
        species, _ = encounter(rom, sym, out, name, False)
        check(species is None, '%s: not there before the Elite Four (%s)' % (name, species))
        if name in NIGHT:
            species, _ = encounter(rom, sym, out, name, True, hour=12)
            check(species is None, '%s: not there in the daytime (%s)' % (name, species))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
