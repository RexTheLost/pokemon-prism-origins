#!/usr/bin/env python3
"""
Generic quest test (engine/events/quests.asm, rumour_board.asm): with 8 badges every slot of
the Cherrygrove board is open; the first time a board is read the empty slots get generic
quests (wQuestFlags bit 0, wBoardGeneric). Slot 9 (row 3, column 2) is free on Cherrygrove
(9 notes of its own), so it shows a generic quest; A reads it, A takes it: a generic note is
carried (wGenericNotes, wCarriedNotes) and the slot is empty until the next refill.

Usage: generic_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402

NOTE_GENERIC = 0xc0


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def badges(p):
        mem = p.emu.memory(2)
        mem[p.L['wJohtoBadges']] = 0xff

    p = tp.teleport(rom, sym, out, 'CHERRYGROVE_POKECENTER_1F', 6, 1, badges)
    try:
        p.step(('up',), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.step((), 120)
        p.shot('board_open')
        flags = p.ram('wQuestFlags')
        seeds = [p.ram('wBoardGeneric', i) for i in range(12)]
        check(flags & 1 and all(seeds[i] for i in range(9, 12)) and not any(seeds[:9]),
              'the first look fills the free slots with generic quests (flags %d, seeds %s)' % (flags, seeds))
        for b in ('down', 'down', 'right'):
            p.step((b,), 4)
            p.step((), 30)
        p.shot('generic_selected')
        teaser = ' '.join(p.screen_text().split())
        p.step(('a',), 4)
        p.step((), 60)
        p.shot('generic_note')
        text = ' '.join(p.screen_text().split())
        check('TAKE' in text, 'slot 9 reads as a generic note: %r (teaser %r)' % (text, teaser))
        p.step(('a',), 4)
        p.step((), 60)
        p.shot('generic_took')
        rec = [p.ram('wGenericNotes', i) for i in range(4)]
        carried = p.ram('wCarriedCount'), p.ram('wCarriedNotes')
        check(rec[0] == 1 and carried == (1, NOTE_GENERIC) and p.ram('wBoardGeneric', 9) == 0,
              'taking it makes a generic note (record %s, carried %s, slot now %d)'
              % (rec, carried, p.ram('wBoardGeneric', 9)))
        p.step(('a',), 4)
        p.step((), 30)
        p.step(('b',), 4)
        p.step((), 120)
        p.step(('down',), 16)
        p.step((), 20)
        check(p.pos() == (6, 2), 'the board closes and the player walks (%s)' % (p.pos(),))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
