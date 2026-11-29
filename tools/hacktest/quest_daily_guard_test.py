#!/usr/bin/env python3
"""
J28 (DAILY) and the Ruins chamber guards (engine/events/quests.asm, maps/RuinsOfAlphOutside.asm):
  - J28 done: the next refill of the boards (here the first board read, which refills them)
    puts it back: its state is cleared and the Indigo board shows it again
  - R19 at its guard step (2 steps done): the Registeel chamber's guard doesn't do it; the
    Regirock chamber's guard does

Usage: quest_daily_guard_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
from quest_kinds_test import quest_ids  # noqa: E402

TAKEN, DONE = 1 << 4, 1 << 5


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []
    Q = quest_ids()

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def state(p, q):
        return p.ram('wQuestState', Q[q] - 1)

    # J28 done; badges so its slot (Indigo's 5th) is open; the boards not filled yet
    def j28(p):
        mem = p.emu.memory(2)
        mem[p.L['wQuestState'] + Q['J28'] - 1] = DONE | TAKEN | 1
        mem[p.L['wQuestFlags']] = 0
        mem[p.L['wJohtoBadges']] = 0xff
    p = tp.teleport(rom, sym, out, 'INDIGO_PLATEAU_POKECENTER_1F', 8, 7, j28)
    try:
        p.step(('up',), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.step((), 120)
        p.shot('indigo_board')
        check(state(p, 'J28') == 0, 'a refill puts the done daily J28 back (state %02x)' % state(p, 'J28'))
    finally:
        p.close()

    # R19 at its guard step: the guards stand at (4, 42) Regirock, (14, 42) Registeel, facing down
    def r19(p):
        mem = p.emu.memory(2)
        mem[p.L['wQuestState'] + Q['R19'] - 1] = TAKEN | 2
        mem[p.L['wCarriedCount']] = 1
        mem[p.L['wCarriedNotes']] = Q['R19']
    for x, name, should in ((14, 'Registeel', False), (4, 'Regirock', True)):
        p = tp.teleport(rom, sym, out, 'RUINS_OF_ALPH_OUTSIDE', x, 43, r19)
        try:
            p.step(('up',), 4)
            p.step((), 10)
            p.step(('a',), 4)
            p.step((), 60)
            text = ' '.join(p.screen_text().split())
            p.mash(600, 'b')
            done = state(p, 'R19') & 15 == 3
            check(done == should, 'R19: the %s guard %s it (state %02x): %r'
                  % (name, 'does' if should else "doesn't do", state(p, 'R19'), text))
        finally:
            p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
