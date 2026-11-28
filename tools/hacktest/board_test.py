#!/usr/bin/env python3
"""
Rumour board test (engine/events/rumour_board.asm, quests.asm):
  - the board in the Cherrygrove Pokémon Center opens full-screen with its notes (4 open
    with no badges)
  - A reads the first note (R1), A again pulls it down: R1 is carried (QUEST_TAKEN_F)
  - B closes the board; the room is drawn as before
  - R1's first step: talking to the Route 30 girl advances it (1 step done)
  - its VISIT step: on Route 30 on Galarian Zigzagoon's radio day, a step there finishes it:
    R1 done and Galarian Zigzagoon seen in the Pokédex

Usage: board_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
from species_viewer import species_numbers  # noqa: E402

QUEST_R1 = 1
TAKEN, DONE = 1 << 4, 1 << 5
ZIGZAGOON_RUMOR = 7


def state(p, quest):
    return p.ram('wQuestState', quest - 1)


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    p = tp.teleport(rom, sym, out, 'CHERRYGROVE_POKECENTER_1F', 6, 1)
    try:
        p.shot('before')
        p.step(('up',), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.step((), 120)
        p.shot('board')
        text = p.screen_text()
        check('CHERRYGROVE' in text, 'the board opens with its plate: %r' % ' '.join(text.split()))
        p.step(('a',), 4)
        p.step((), 60)
        p.shot('note')
        text = p.screen_text()
        check('ZIGZAGOON' in text and 'TAKE' in text, 'A reads R1: %r' % ' '.join(text.split()))
        p.step(('a',), 4)
        p.step((), 60)
        p.shot('took')
        check(state(p, QUEST_R1) & TAKEN, 'A again pulls R1 down (state %02x)' % state(p, QUEST_R1))
        p.step(('a',), 4)
        p.step((), 60)
        p.shot('board_after')
        p.step(('b',), 4)
        p.step((), 120)
        p.shot('closed')
        p.step(('down',), 16)
        p.step((), 20)
        p.shot('walked')
        check(p.pos() == (6, 2), 'B closes the board and the player walks (%s)' % (p.pos(),))
        carried = state(p, QUEST_R1)
    finally:
        p.close()

    # R1 step 1: the Route 30 girl (she stands at (2, 13), facing down)
    def carry(p):
        mem = p.emu.memory(2)
        mem[p.L['wQuestState']] = carried
        mem[p.L['wCarriedCount']] = 1
        mem[p.L['wCarriedNotes']] = QUEST_R1
    p = tp.teleport(rom, sym, out, 'ROUTE_30', 2, 14, carry)
    try:
        p.step(('up',), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.step((), 60)
        p.shot('girl')
        text = p.screen_text()
        p.mash(900, 'b')
        p.step((), 60)
        check(state(p, QUEST_R1) & 15 == 1, 'talking to the Route 30 girl does R1 step 1 (state %02x): %r'
              % (state(p, QUEST_R1), ' '.join(text.split())))
        # the VISIT step: her rumour day
        mem = p.emu.memory(2)
        mem[p.L['wRumor']] = ZIGZAGOON_RUMOR
        for d in ('down', 'down', 'right'):
            p.walk(d)
            p.step((), 20)
            if p.screen_text().strip():
                break
        p.step((), 60)
        p.shot('visit')
        text = p.screen_text()
        p.mash(900, 'b')
        p.step((), 60)
        idx = species_numbers()['ZIGZAGOON_GALAR']
        seen = p.ram('wPokedexSeen', (idx - 1) // 8) >> ((idx - 1) % 8) & 1
        check(state(p, QUEST_R1) & DONE and seen, 'a step on Route 30 on its radio day finishes R1 '
              '(state %02x, seen %d): %r' % (state(p, QUEST_R1), seen, ' '.join(text.split())))
        check(p.ram('wCarriedCount') == 0, 'the finished note dropped off (%d carried)' % p.ram('wCarriedCount'))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
