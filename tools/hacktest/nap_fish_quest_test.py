#!/usr/bin/env python3
"""
Rumour board NAP and FISH steps (engine/events/quests.asm QuestNapCheck, QuestFishCheck):
  - R27 (its TALK step done): an outdoor nap on the Route 29 bench (Johto) finishes it
  - R49 (2 steps done): fishing in Whirl Islands SW with the Good Rod (registered to SELECT,
    facing the water) finishes it

Usage: nap_fish_quest_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
import nap_events_test as nt  # noqa: E402
from quest_kinds_test import quest_ids  # noqa: E402
from battle_lab import item_numbers  # noqa: E402

TAKEN, DONE = 1 << 4, 1 << 5


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []
    Q, IT = quest_ids(), item_numbers()

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def carrying(q, done, extra=None):
        def setup(p):
            mem = p.emu.memory(2)
            mem[p.L['wQuestState'] + Q[q] - 1] = TAKEN | done
            mem[p.L['wCarriedCount']] = 1
            mem[p.L['wCarriedNotes']] = Q[q]
            mem[p.L['wRepelEffect']] = 200
            if extra:
                extra(p, mem)
        return setup

    def state(p, q):
        return p.ram('wQuestState', Q[q] - 1)

    # R27: a nap on the Route 29 bench
    p = tp.teleport(rom, sym, out, 'ROUTE_29', 24, 11, carrying('R27', 1))
    try:
        nt.start_nap(p, False)
        nt.through_clock(p)
        p.mash(600, 'b')
        p.shot('nap_done')
        check(state(p, 'R27') & DONE, 'R27: an outdoor nap in Johto finishes it (state %02x)' % state(p, 'R27'))
    finally:
        p.close()

    # R49: the Good Rod in Whirl Islands SW, at (7, 4) facing the water at (8, 4)
    def rod(p, mem):
        n = p.ram('wNumKeyItems')
        mem[p.L['wKeyItems'] + n] = IT['GOOD_ROD']
        mem[p.L['wKeyItems'] + n + 1] = 0xff
        mem[p.L['wNumKeyItems']] = n + 1
        mem[p.L['wWhichRegisteredItem']] = 0x80 | (n + 1)
        mem[p.L['wRegisteredItem']] = IT['GOOD_ROD']
    p = tp.teleport(rom, sym, out, 'WHIRL_ISLAND_SW', 7, 4, carrying('R49', 2, rod))
    try:
        p.step(('right',), 4)
        p.step((), 10)
        p.step(('select',), 4)
        p.step((), 240)
        p.shot('fishing')
        text = ' '.join(p.screen_text().split())
        for _ in range(40):
            p.step(('b',), 4)
            p.step((), 16)
            if p.in_battle():
                p.mash(200, 'b')
                break
        check(state(p, 'R49') & DONE, 'R49: fishing there with the Good Rod finishes it (state %02x): %r'
              % (state(p, 'R49'), text))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
