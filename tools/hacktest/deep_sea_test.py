#!/usr/bin/env python3
"""
Deep Sea Tooth / Deep Sea Scale test (engine/battle/effect_commands.asm, LightBallBoost and
DeepSeaScaleBoost), in the battle lab's wild battle, with a special move (Water Gun):
  - the player's Pokemon as Clamperl holding a Deep Sea Tooth deals about twice the damage
  - another species holding it deals the normal damage
  - the wild Pokemon as Clamperl holding a Deep Sea Scale takes about half the damage

Damage has a random 85-100% factor, so each case is the average of a few hits.

Usage: deep_sea_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import battle_lab as bl  # noqa: E402
import route_starter as rs  # noqa: E402
from evolution_test import alloc_species  # noqa: E402
from species_viewer import species_numbers  # noqa: E402

HITS = 4


def average_damage(lab, setup):
    total, hits = 0, 0
    for _ in range(HITS):
        p = lab.start()
        try:
            lab.teach(p, 'WATER_GUN')
            bl.put16(p, 'wPlayerSpAtk', 120)
            bl.put16(p, 'wBattleMonSpclAtk', 120)
            bl.put16(p, 'wEnemySpDef', 30)
            bl.put16(p, 'wEnemyMonSpclDef', 30)
            setup(p)
            for _ in range(3):
                dealt = rs.use_move(p, 2)
                if dealt:
                    total += dealt
                    hits += 1
                    break
        finally:
            p.close()
    return total / max(hits, 1)


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    lab = bl.Lab(rom, sym, out)
    items = bl.item_numbers()
    clamperl = species_numbers()['CLAMPERL']
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def player_clamperl(item):
        def setup(p):
            sid = alloc_species(p, clamperl)
            bl.put8(p, 'wBattleMonSpecies', sid)
            bl.put8(p, 'wPartyMon1Species', sid)   # the boost reads the party struct's species
            bl.put8(p, 'wPartySpecies', sid)
            bl.put8(p, 'wBattleMonItem', item)
        return setup

    def foe_clamperl(item):
        def setup(p):
            sid = alloc_species(p, clamperl)
            bl.put8(p, 'wTempEnemyMonSpecies', sid)
            bl.put8(p, 'wEnemyMonSpecies', sid)
            bl.put8(p, 'wEnemyMonItem', item)
        return setup

    base = average_damage(lab, player_clamperl(0))
    tooth = average_damage(lab, player_clamperl(items['DEEP_SEA_TOOTH']))
    other = average_damage(lab, lambda p: bl.put8(p, 'wBattleMonItem', items['DEEP_SEA_TOOTH']))
    check(tooth / base > 1.6, 'Clamperl with a Deep Sea Tooth: %.1f damage vs. %.1f without' % (tooth, base))
    check(0.75 < other / base < 1.3, 'another species holding it: %.1f damage (normal %.1f)' % (other, base))

    foe = average_damage(lab, foe_clamperl(0))
    scale = average_damage(lab, foe_clamperl(items['DEEP_SEA_SCALE']))
    check(scale / foe < 0.65, 'wild Clamperl with a Deep Sea Scale takes %.1f damage vs. %.1f without' % (scale, foe))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
