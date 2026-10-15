#!/usr/bin/env python3
"""
Wild check: plays to Route 29 and meets wild Pokémon in its grass (running away each
time), listing what appears. Passes if any of the expected species shows up.

Usage: wild_check.py ROM SYM OUT_DIR ENCOUNTERS EXPECTED [EXPECTED ...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot  # noqa: E402
import route_starter as rs  # noqa: E402
from species_viewer import run_away, species_numbers  # noqa: E402


def main():
    rom, sym, out, count, expected = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5:]
    nums = species_numbers()
    seen = []
    p = Autopilot(rom, sym, out)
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
            seen.append('%s L%d' % (name, p.ram('wEnemyMonLevel')))
            if name in expected:
                p.shot('%02d_%s' % (n, name.lower()))
            run_away(p)
    finally:
        p.close()
    print('met: %s' % ', '.join(seen))
    hit = sorted({s.split()[0] for s in seen} & set(expected))
    print('%s  expected species met: %s' % ('PASS' if hit else 'FAIL', hit))
    return 0 if hit else 1


if __name__ == '__main__':
    sys.exit(main())
