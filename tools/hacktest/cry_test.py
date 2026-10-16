#!/usr/bin/env python3
"""
Cry test: the stats screen plays the Pokémon's cry. For some Pokémon (Gen 3 ones with their
own cries made by tools/hack/new_cries.py, and older ones), checks that the cry that starts is
the one data/pokemon/cries.asm gives the species, that it ends (its first channel stops)
within 2 seconds, and that the game goes on (B leaves the stats screen).

Usage: cry_test.py ROM SYM OUT_DIR [SPECIES ...]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot  # noqa: E402
import evolution_test as et  # noqa: E402
from species_viewer import species_numbers  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
DEFAULT = ['TREECKO', 'TORCHIC', 'MUDKIP', 'ZIGZAGOON', 'SHEDINJA', 'RAYQUAZA', 'DEOXYS',
           'CHIKORITA', 'PIKACHU']


def cry_ids():
    """species constant -> cry number"""
    consts = re.findall(r'^\s*const (CRY_\w+)', open(os.path.join(ROOT, 'constants', 'cry_constants.asm'),
                                                     encoding='utf-8').read(), re.M)
    num = {c: i for i, c in enumerate(consts)}
    out = {}
    for cry, name in re.findall(r'mon_cry (CRY_\w+),[^;\n]*; (\w+)',
                                open(os.path.join(ROOT, 'data', 'pokemon', 'cries.asm'), encoding='utf-8').read()):
        out[name] = num[cry]
    return out


def play(rom, sym, out, species):
    nums = species_numbers()
    state = et.overworld_snapshot(rom, sym, out)
    p = Autopilot(rom, sym, out)
    p.step((), 2)
    p.emu.load_state(state)
    et.setup(p, nums[species], 50, 117360, 0x8888, 0)
    try:
        p.step(('start',), 4)
        p.wait_text('PACK', 300, button=None)
        p.step((), 10)
        et.choose(p, 'MON')
        p.step((), 60)
        p.step(('a',), 4)
        p.wait_text('STATS', 300, button=None)
        p.step((), 10)
        et.choose(p, 'STATS')
        heard, on_frames = None, 0
        for _ in range(240):                    # 4 seconds
            p.step((), 1)
            if p.ram('wChannel5Flags1') & 1:
                on_frames += 1
                if heard is None:
                    heard = p.ram('wMusicID') | p.ram('wMusicID', 1) << 8
        still_on = p.ram('wChannel5Flags1') & 1
        p.shot('cry_%s' % species.lower())
        for _ in range(6):
            p.step(('b',), 4)
            p.step((), 20)
        back = 'PACK' in p.screen_text() or p.ram('wPartyCount') == 1
        return heard, on_frames, still_on, back
    finally:
        p.close()


def main():
    rom, sym, out = sys.argv[1:4]
    wanted = sys.argv[4:] or DEFAULT
    ids = cry_ids()
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    for species in wanted:
        heard, frames, still_on, back = play(rom, sym, out, species)
        check(heard == ids[species] and 0 < frames <= 120 and not still_on and back,
              '%s: cry %s played (want %d) for %d frames, ended %s, game goes on %s'
              % (species, heard, ids[species], frames, not still_on, back))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
