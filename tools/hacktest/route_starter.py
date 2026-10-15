#!/usr/bin/env python3
"""
Test route: new game -> Elm's lab -> choose Cyndaquil -> Route 29 -> first wild battle.

Checks that the starter and the wild Pokémon have the right 16-bit species indexes, and
saves screenshots (OUT_DIR) of the starter's summary-relevant moments and the battle.

Usage: route_starter.py ROM SYM OUT_DIR [--core sameboy|mgba]
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot  # noqa: E402

CYNDAQUIL = 155
TACKLE, LEER = 33, 43
MOONBLAST = 257          # new Fairy move (past the original 251)


def open_fight_menu(p):
    """From the battle menu, open the move list (A on FIGHT, retried until it shows)."""
    p.wait_text('FIGHT')
    for _ in range(10):
        p.step((), 20)
        p.step(('a',), 4)
        for _ in range(12):
            p.step((), 5)
            if 'TACKLE' in p.screen_text():
                p.step((), 10)
                return
    raise RuntimeError('the move list did not open')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rom')
    ap.add_argument('sym')
    ap.add_argument('out')
    ap.add_argument('--core', default='sameboy')
    a = ap.parse_args()
    p = Autopilot(a.rom, a.sym, a.out, a.core)
    results = []

    def check(name, ok, extra=''):
        results.append(ok)
        print('%s  %s%s' % ('PASS' if ok else 'FAIL', name, extra))

    try:
        # Title screen, then the opening (name, clock, Oak) until the bedroom
        p.step((), 600)
        p.step(('start',), 4)
        p.wait_map('PLAYERS_HOUSE_2F', 9000)
        p.shot('bedroom')

        p.goto(7, 1, 'xy')
        p.walk('up')
        p.wait_map('PLAYERS_HOUSE_1F', 600, button=None)

        # Mom (Pokégear, day of the week)
        p.goto(9, 4, 'y')
        p.mash(1800)                # Mom's talk, day of the week, DST (A everywhere)
        p.shot('after_mom')
        p.goto(9, 6, 'y')
        p.goto(7, 6, 'x')
        p.goto(7, 7, 'y')
        p.step(('down',), 20)       # step off the doormat
        p.wait_map('NEW_BARK_TOWN', 600, button=None)
        p.shot('new_bark')

        # Elm's lab
        p.goto(6, 4, 'xy')
        p.walk('up')
        p.wait_map('ELMS_LAB', 600, button=None)
        # Elm's introduction; he ends up asking to choose a Pokémon
        p.mash(2400)
        p.shot('lab')
        p.goto(6, 4, 'yx')
        p.face('up')
        p.step(('a',), 2)
        p.mash(300)                 # "Do you want CYNDAQUIL?" -> YES (A)
        p.shot('chose')
        p.mash(600, button='b')     # "Give a nickname?" -> NO (B), more text
        p.wait_until(lambda: p.ram('wPartyCount') == 1, 1200, 'b', 'starter in party')
        species = p.species_index(p.ram('wPartySpecies'))
        check('starter is Cyndaquil (16-bit index %d)' % species, species == CYNDAQUIL)
        p.mash(1500, button='b')
        p.shot('after_starter')

        # Leave the lab (the aide gives a potion on the way out)
        p.goto(5, 11, 'yx', limit=6000)
        p.step(('down',), 20)       # step off the doormat
        p.wait_map('NEW_BARK_TOWN', 900, button='b')
        p.shot('outside')

        # West to Route 29 and walk in the grass until a battle starts
        p.goto(0, 8, 'yx', limit=6000)  # the road west leaves town at rows 8-9
        p.walk('left')
        p.wait_map('ROUTE_29', 600, button=None)
        p.shot('route29')
        # The first tall grass is south-west of the entrance (x 44-53, rows 12-13)
        p.goto(50, 10, 'xy')
        p.goto(50, 12, 'y')
        for _ in range(200):
            if p.in_battle():
                break
            p.walk('left' if p.pos()[0] > 46 else 'right')
            if not p.in_battle() and p.pos()[0] < 52:
                p.walk('right')
        check('a wild battle started', p.in_battle())
        p.step((), 240)
        p.shot('battle_start')
        p.wait_text('FIGHT')        # through "Wild X appeared!" / "Go! CYNDAQUIL!" to the menu
        p.shot('battle_menu')
        enemy = p.species_index(p.ram('wEnemyMonSpecies'))
        mine = p.species_index(p.ram('wBattleMonSpecies'))
        check('wild Pokémon has a valid 16-bit index (%d)' % enemy, 1 <= enemy <= 251)
        check('battle uses Cyndaquil (%d)' % mine, mine == CYNDAQUIL)
        moves = [p.move_index(p.ram('wBattleMonMoves', i)) for i in range(4)]
        check("Cyndaquil's moves are Tackle and Leer (%s)" % moves, moves[:2] == [TACKLE, LEER])

        # FIGHT -> Tackle; the wild Pokémon should lose HP
        hp = p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1)
        open_fight_menu(p)
        p.shot('fight_menu')
        p.step(('a',), 4)
        hit = False
        for _ in range(60):
            p.step((), 10)
            if (p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1)) < hp or not p.in_battle():
                hit = True
                break
        p.shot('after_tackle')
        check('Tackle hits the wild Pokémon (HP %d -> %d)'
              % (hp, p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1)), hit)

        # Teach Cyndaquil Moonblast (move 3) by allocating an 8-bit ID in the move index
        # table, as the game would, then use it: checks a move numbered past 255 works.
        if p.in_battle():
            mem = p.emu.memory(0 + 2)       # system RAM
            used = p.L['wMoveIndexTableUsedSlots']
            new_id = int(mem[used]) + 1
            entry = p.L['wMoveIndexTableEntries'] + (new_id - 1) * 2
            mem[entry], mem[entry + 1] = MOONBLAST & 0xff, MOONBLAST >> 8
            mem[used] = new_id
            for moves, pp in (('wBattleMonMoves', 'wBattleMonPP'), ('wPartyMon1Moves', 'wPartyMon1PP')):
                mem[p.L[moves] + 2] = new_id
                mem[p.L[pp] + 2] = 15
            hp = p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1)
            open_fight_menu(p)
            p.step(('down',), 4)
            p.step((), 10)
            p.step(('down',), 4)
            p.step((), 20)
            p.shot('moonblast_menu')
            check('the move menu shows MOONBLAST, type FAIRY',
                  'MOONBLAST' in p.screen_text() and 'FAIRY' in p.screen_text())
            p.step(('a',), 4)
            hit = False
            for _ in range(80):
                p.step((), 10)
                if (p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1)) < hp or not p.in_battle():
                    hit = True
                    break
            p.shot('after_moonblast')
            check('Moonblast (move #%d) is usable and hits' % p.move_index(p.ram('wBattleMonMoves', 2)),
                  hit and p.move_index(p.ram('wPartyMon1Moves', 2)) == MOONBLAST)
    except RuntimeError as e:
        print('FAIL  ' + str(e))
        results.append(False)
    finally:
        p.close()
    return 0 if results and all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
