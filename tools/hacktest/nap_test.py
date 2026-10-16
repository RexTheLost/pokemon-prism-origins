#!/usr/bin/env python3
"""
Nap test: next to a Pokémon Center seat (Cherrygrove) and the bed at home, the first Pokémon at
1 HP and poisoned;
press A on the seat, take a nap, set the clock 3 hours later. Checks:
  - HP goes up to 75% of max HP (max HP - max HP / 4); the Pokémon is still poisoned
  - the clock moved 3 hours on
  - saying NO does nothing

Usage: nap_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402

PSN = 1 << 3


def hp(p, name):
    return p.ram(name) << 8 | p.ram(name, 1)


def nap(rom, sym, out, take=True, where=('CHERRYGROVE_POKECENTER_1F', 7, 6, 'up')):
    def setup(p):
        mem = p.emu.memory(2)
        mem[p.L['wPartyMon1HP']], mem[p.L['wPartyMon1HP'] + 1] = 0, 1
        mem[p.L['wPartyMon1Status']] = PSN
    mp, x, y, face = where
    p = tp.teleport(rom, sym, out, mp, x, y, setup)
    try:
        hour = tp.get_hram(p, tp.H_HOURS)
        p.step((face,), 2)
        p.step((), 10)
        p.step(('a',), 4)
        p.wait_text('YES', 300, button=None)       # "Take a nap?" YES/NO
        p.shot('nap_ask')
        p.step((), 20)
        if not take:
            p.step(('down',), 4)           # NO
            p.step((), 10)
        p.step(('a',), 4)
        if take:
            for _ in range(80):                      # the wake-up text, until the clock screen
                p.step((), 30)
                if 'DAY' in p.screen_text():         # (the day of the week)
                    break
                p.step(('a',), 4)
            p.step((), 30)
            p.shot('nap_clock')
            p.step(('right',), 4)                    # the hour
            p.step((), 10)
            for _ in range(3):
                p.step(('up',), 4)
                p.step((), 10)
            p.step(('a',), 4)
            p.step((), 60)
            p.step(('a',), 4)                        # YES (is this OK?)
            p.step((), 60)
            p.mash(300, button='b')          # (A would start another nap)
        else:
            p.mash(120, button='b')
        p.step((), 200)
        p.shot('nap_after' if take else 'nap_declined')
        return (hp(p, 'wPartyMon1HP'), hp(p, 'wPartyMon1MaxHP'), p.ram('wPartyMon1Status'),
                hour, tp.get_hram(p, tp.H_HOURS))
    finally:
        p.close()


def main():
    rom, sym, out = sys.argv[1:4]
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    cur, top, status, before, after = nap(rom, sym, out)
    want = top - top // 4
    check(cur == want, 'nap: HP 1 -> %d of %d (want %d, 75%%)' % (cur, top, want))
    check(status == PSN, 'still poisoned after the nap (status %02x)' % status)
    check((after - before) % 24 == 3, 'clock set 3 hours on (%d:xx -> %d:xx)' % (before, after))
    cur, top, status, before, after = nap(rom, sym, out, where=('PLAYERS_HOUSE_2F', 1, 5, 'left'))
    check(cur == want and (after - before) % 24 == 3, 'nap in the bed at home: HP %d, %d:xx -> %d:xx' % (cur, before, after))
    cur, top, status, before, after = nap(rom, sym, out, where=('ROUTE_29', 24, 11, 'up'))
    check(cur == want and (after - before) % 24 == 3, 'nap on the bench on Route 29: HP %d, %d:xx -> %d:xx' % (cur, before, after))
    cur, top, status, before, after = nap(rom, sym, out, where=('UNION_CAVE_1F', 16, 9, 'up'))
    check(cur == want and (after - before) % 24 == 3, 'nap on the bench in Union Cave: HP %d, %d:xx -> %d:xx' % (cur, before, after))
    cur, top, status, before, after = nap(rom, sym, out, where=('ROUTE_37', 14, 5, 'up'))
    check(cur == want and (after - before) % 24 == 3, 'nap on the bench on Route 37 (fruit trees): HP %d, %d:xx -> %d:xx' % (cur, before, after))
    cur, top, status, before, after = nap(rom, sym, out, where=('ROUTE_21', 4, 15, 'up'))
    check(cur == want and (after - before) % 24 == 3, 'nap on the bench on Route 21 (the dock): HP %d, %d:xx -> %d:xx' % (cur, before, after))
    cur, top, status, before, after = nap(rom, sym, out, take=False)
    check(cur == 1 and (after - before) % 24 == 0, 'saying NO: nothing happens (HP %d, %d:xx -> %d:xx)' % (cur, before, after))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
