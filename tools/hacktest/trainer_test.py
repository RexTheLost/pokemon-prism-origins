#!/usr/bin/env python3
"""
Trainer battle test: Pryce (Mahogany Gym), whose hand-picked moves include Ice Fang (a move
numbered above 255). Talks to him and, when the battle menu shows, checks:
  - his first Pokémon is Seel; his Piloswine knows Ice Fang (moves are 16-bit in trainer data)
  - his Pokémon's traits come from his trainer class's DVs, as the original game derived
    gender etc. (Pryce: Attack 9, Defense 8, Speed 8, Special 8 -> male, Special Defense DV 8,
    not shiny: $08), also in battle (wEnemyMonTraits)

Usage: trainer_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import evolution_test as et  # noqa: E402
import teleport as tp  # noqa: E402
from species_viewer import species_numbers  # noqa: E402


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    moves = {name: k for k, name in enumerate(et.move_names())}
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    p = tp.teleport(rom, sym, out, 'MAHOGANY_GYM', 5, 4)
    try:
        p.step(('up',), 2)
        p.step((), 10)
        for _ in range(200):
            p.step(('a',), 4)
            p.step((), 20)
            if p.in_battle() and 'FIGHT' in p.screen_text():
                break
        p.shot('pryce_battle')
        check(p.in_battle(), 'the battle with Pryce started')
        first = p.species_index(p.ram('wEnemyMonSpecies'))
        check(first == nums['SEEL'], 'his first Pokémon is Seel (%d)' % first)
        size = p.L['wOTPartyMon2'] - p.L['wOTPartyMon1']
        pilo = [p.move_index(p.ram('wOTPartyMon3Moves', k)) for k in range(4)]
        want = [moves[m] for m in ('ICY_WIND', 'ICE_FANG', 'MIST', 'BLIZZARD')]
        check(pilo == want, 'Piloswine knows Icy Wind, Ice Fang (#%d), Mist, Blizzard: %s' % (moves['ICE_FANG'], pilo))
        traits = [p.ram('wOTPartyMon1Traits', k * size) for k in range(3)]
        check(traits == [0x08] * 3, 'his Pokémon\'s traits from the class DVs: %s (want 08 08 08)' % ' '.join('%02x' % t for t in traits))
        check(p.ram('wEnemyMonTraits') == 0x08, 'in battle too: $%02x' % p.ram('wEnemyMonTraits'))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
