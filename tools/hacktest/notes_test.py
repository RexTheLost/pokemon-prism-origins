#!/usr/bin/env python3
"""
Pokégear NOTES test (PokegearNotes, engine/events/rumour_board.asm): carrying two notes (R1
and R4), SELECT on the Pokégear's clock card shows the first one as a flip-book page (1/2);
right flips to the second (2/2); B goes back to the Pokégear.

Usage: notes_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
import evolution_test as et  # noqa: E402

TAKEN = 1 << 4


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def carry(p):
        mem = p.emu.memory(2)
        for q in (1, 4):
            mem[p.L['wQuestState'] + q - 1] = TAKEN
        mem[p.L['wCarriedCount']] = 2
        mem[p.L['wCarriedNotes']] = 1
        mem[p.L['wCarriedNotes'] + 1] = 4

    p = tp.teleport(rom, sym, out, 'ROUTE_29', 50, 8, carry)
    try:
        p.step(('start',), 4)
        p.wait_text('GEAR', 300, button=None)
        p.step((), 10)
        et.choose(p, 'GEAR')
        p.step((), 120)
        p.shot('pokegear')
        check('SELECT' in p.screen_text(), 'the clock card shows SELECT: NOTES: %r' % ' '.join(p.screen_text().split()))
        p.step(('select',), 4)
        p.step((), 90)
        p.shot('notes_1')
        text = ' '.join(p.screen_text().split())
        check('NOTES' in text and 'ZIGZAGOON' in text and '1' in text, 'SELECT shows note 1/2: %r' % text)
        p.step(('right',), 4)
        p.step((), 90)
        p.shot('notes_2')
        text = ' '.join(p.screen_text().split())
        check('ROCKS' in text or 'MAGNETIC' in text, 'right flips to note 2/2: %r' % text)
        p.step(('b',), 4)
        p.step((), 120)
        p.shot('back')
        check('SELECT' in p.screen_text(), 'B goes back to the Pokégear: %r' % ' '.join(p.screen_text().split()))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
