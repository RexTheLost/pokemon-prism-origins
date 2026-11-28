#!/usr/bin/env python3
"""
Quest step kinds test (engine/events/quests.asm), with notes carried by setting RAM:
  - J42 (SHOWITEM): the Fuchsia boy only sees the RAZOR CLAW; it pays a QUICK CLAW, the
    RAZOR CLAW stays
  - J30 (SHOW any of a list): a Galarian Moltres counts for "any Moltres"
  - J39 (PAY COINS): showing a Hisuian Arcanine pays 500 coins
  - R71's last step (GRASS, after the Elite Four): a step in tall grass anywhere finishes it

Usage: quest_kinds_test.py ROM SYM OUT_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
from autopilot import ROOT  # noqa: E402
from evolution_test import alloc_species  # noqa: E402
from species_viewer import species_numbers  # noqa: E402
from battle_lab import item_numbers  # noqa: E402

TAKEN, DONE = 1 << 4, 1 << 5


def quest_ids():
    out, n = {}, 0
    for ln in open(os.path.join(ROOT, 'constants', 'quest_constants.asm'), encoding='utf-8'):
        m = re.match(r'\tconst QUEST_(\w+)', ln)
        if m:
            n += 1
            out[m.group(1)] = n
    return out


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []
    Q, SP, IT = quest_ids(), species_numbers(), item_numbers()

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def carrying(q, done=0, mon=None, item=None):
        def setup(p):
            mem = p.emu.memory(2)
            mem[p.L['wQuestState'] + Q[q] - 1] = TAKEN | done
            mem[p.L['wCarriedCount']] = 1
            mem[p.L['wCarriedNotes']] = Q[q]
            mem[p.L['wRepelEffect']] = 200
            if mon:
                sid = alloc_species(p, SP[mon])
                mem[p.L['wPartySpecies']] = sid
                mem[p.L['wPartyMon1Species']] = sid
            if item:
                n = p.ram('wNumItems')
                mem[p.L['wItems'] + n * 2] = IT[item]
                mem[p.L['wItems'] + n * 2 + 1] = 1
                mem[p.L['wItems'] + n * 2 + 2] = 0xff
                mem[p.L['wNumItems']] = n + 1
            tp.set_event(p, 'EVENT_BEAT_ELITE_FOUR', True)
        return setup

    def bag(p, item):
        for k in range(p.ram('wNumItems')):
            if p.ram('wItems', k * 2) == IT[item]:
                return p.ram('wItems', k * 2 + 1)
        return 0

    def talk(p, face):
        p.step((face,), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.step((), 60)
        text = ' '.join(p.screen_text().split())
        p.mash(900, 'b')
        return text

    def state(p, q):
        return p.ram('wQuestState', Q[q] - 1)

    # J42: the Fuchsia boy (23, 18) sees a RAZOR CLAW
    p = tp.teleport(rom, sym, out, 'FUCHSIA_CITY', 23, 20, carrying('J42', item='RAZOR_CLAW'))
    try:
        text = ''
        for _ in range(8):      # he wanders: find him, stand below him, face up
            yx = yy = None
            for k in range(1, 13):
                base = p.L['wObjectStructs'] + k * 0x28
                mem = p.emu.memory(2)
                x, y = int(mem[base + 0x10]) - 4, int(mem[base + 0x11]) - 4
                if abs(x - 23) <= 1 and abs(y - 18) <= 1 and int(mem[base]):
                    yx, yy = x, y
                    break
            if yx is None:
                break
            p.goto(yx, yy + 1, 'yx', 600)
            if p.pos() != (yx, yy + 1):
                continue
            text = talk(p, 'up')
            if state(p, 'J42') & DONE:
                break
        check(state(p, 'J42') & DONE and bag(p, 'QUICK_CLAW') and bag(p, 'RAZOR_CLAW'),
              'J42: shown, paid a QUICK CLAW, the RAZOR CLAW kept (state %02x): %r' % (state(p, 'J42'), text))
    finally:
        p.close()

    # J30: the Silver Cave Center granny (1, 5) and a Galarian Moltres
    p = tp.teleport(rom, sym, out, 'SILVER_CAVE_POKECENTER_1F', 2, 5, carrying('J30', mon='MOLTRES_GALAR'))
    try:
        text = talk(p, 'left')
        check(state(p, 'J30') & DONE, 'J30: a Galarian Moltres is "any Moltres" (state %02x): %r' % (state(p, 'J30'), text))
    finally:
        p.close()

    # J39: the Celadon Game Corner receptionist (3, 2), a Hisuian Arcanine, 500 coins
    p = tp.teleport(rom, sym, out, 'CELADON_GAME_CORNER', 3, 3, carrying('J39', mon='ARCANINE_HISUI'))
    try:
        coins = p.ram('wCoins') << 8 | p.ram('wCoins', 1)
        text = talk(p, 'up')
        coins2 = p.ram('wCoins') << 8 | p.ram('wCoins', 1)
        check(state(p, 'J39') & DONE and coins2 == coins + 500, 'J39: pays 500 coins (%d -> %d, state %02x): %r'
              % (coins, coins2, state(p, 'J39'), text))
    finally:
        p.close()

    # R71: its last step (4 done) in Route 30's grass
    p = tp.teleport(rom, sym, out, 'ROUTE_30', 2, 14, carrying('R71', done=4))
    try:
        for d in ('down', 'down', 'right', 'up'):
            p.walk(d)
            p.step((), 20)
            if state(p, 'R71') & DONE or p.screen_text().strip():
                break
        p.step((), 60)
        p.shot('grass')
        text = ' '.join(p.screen_text().split())
        p.mash(600, 'b')
        idx = SP['LATIOS']
        seen = p.ram('wPokedexSeen', (idx - 1) // 8) >> ((idx - 1) % 8) & 1
        check(state(p, 'R71') & DONE and seen, 'R71: a step in tall grass finishes it (state %02x, seen %d): %r'
              % (state(p, 'R71'), seen, text))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
