#!/usr/bin/env python3
"""
Running test (engine/overworld/player_movement.asm, .RunCheck): on Route 29, holding Left for
the same number of frames,
  - walking covers N squares
  - with the Running Shoes (EVENT_GOT_RUNNING_SHOES) and B held, about twice as many
  - holding B without the shoes is just walking

Usage: running_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402

FRAMES = 48   # (Route 29 is open for 6 squares to the left of (50, 8))


def distance(rom, sym, out, shoes, hold_b):
    def setup(p):
        tp.set_event(p, 'EVENT_GOT_RUNNING_SHOES', shoes)
    p = tp.teleport(rom, sym, out, 'ROUTE_29', 50, 8, setup)
    try:
        x0 = p.ram('wXCoord')
        buttons = ('left', 'b') if hold_b else ('left',)
        p.step(buttons, FRAMES)
        p.step((), 30)
        p.shot('run_%s_%s' % ('shoes' if shoes else 'noshoes', 'b' if hold_b else 'walk'))
        return x0 - p.ram('wXCoord')
    finally:
        p.close()


def main():
    rom, sym, out = sys.argv[1:4]
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    walk = distance(rom, sym, out, True, False)
    run = distance(rom, sym, out, True, True)
    b_no_shoes = distance(rom, sym, out, False, True)
    check(walk > 0, 'walking left for %d frames: %d squares' % (FRAMES, walk))
    check(run >= walk * 2 - 1, 'with the Running Shoes and B: %d squares (walking %d)' % (run, walk))
    check(b_no_shoes == walk, 'B without the shoes is walking: %d squares' % b_no_shoes)
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
