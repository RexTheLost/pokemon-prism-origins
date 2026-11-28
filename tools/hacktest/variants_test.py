#!/usr/bin/env python3
"""
Regional variant test: the Cianwood City house gift (talk to the old man at (5, 2), answer
yes) adds an Alolan Exeggutor (EXEGGUTOR_ALOLA, its own species with the name EXEGGUTOR) at
level 30 to the party, and talking again doesn't give a second one.

Usage: variants_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
from species_viewer import species_numbers  # noqa: E402


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def party(p):
        return [p.species_index(p.ram('wPartySpecies', i)) for i in range(p.ram('wPartyCount'))]

    p = tp.teleport(rom, sym, out, 'CIANWOOD_LUGIA_SPEECH_HOUSE', 5, 3)
    try:
        before = party(p)
        p.step(('up',), 8)
        p.step((), 10)
        for _ in range(60):
            p.step(('a',), 4)
            p.step((), 16)
        p.shot('exeggutor_gift')
        after = party(p)
        size = p.L['wPartyMon2'] - p.L['wPartyMon1']
        k = len(after) - 1
        check(len(after) == len(before) + 1 and after[-1] == nums['EXEGGUTOR_ALOLA'],
              'party got an Alolan Exeggutor: %s -> %s (want %d)' % (before, after, nums['EXEGGUTOR_ALOLA']))
        check(p.ram('wPartyMon1Level', k * size) == 30, 'at level %d (want 30)' % p.ram('wPartyMon1Level', k * size))
        for _ in range(40):
            p.step(('a',), 4)
            p.step((), 16)
        check(len(party(p)) == len(after), 'talking again gives no second one: %s' % party(p))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
