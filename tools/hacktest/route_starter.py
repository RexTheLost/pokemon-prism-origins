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
PLAY_ROUGH, MOONBLAST = 256, 257   # new Fairy moves (past the original 251)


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


def teach(p, slot, move, pp):
    """Put a move in Cyndaquil's move slot (party and battle), allocating an 8-bit ID for it
    in the move index table the way the game does."""
    mem = p.emu.memory(2)
    used = p.L['wMoveIndexTableUsedSlots']
    new_id = int(mem[used]) + 1
    entry = p.L['wMoveIndexTableEntries'] + (new_id - 1) * 2
    mem[entry], mem[entry + 1] = move & 0xff, move >> 8
    mem[used] = new_id
    for moves, pps in (('wBattleMonMoves', 'wBattleMonPP'), ('wPartyMon1Moves', 'wPartyMon1PP')):
        mem[p.L[moves] + slot] = new_id
        mem[p.L[pps] + slot] = pp


def select_move(p, slot):
    """In the move list, move the cursor to move SLOT (0-3)."""
    for _ in range(8):
        rows = p.screen_text().split('\n')
        top = next(i for i, r in enumerate(rows) if 'TACKLE' in r)
        mem = p.emu.memory(2)
        cur = None
        for i in range(4):
            row = p.L['wTilemap'] + (top + i) * 20
            if any(int(mem[row + x]) == 0xed for x in range(20)):     # the cursor arrow
                cur = i
        if cur == slot:
            p.step((), 10)
            return
        p.step(('down' if cur is None or cur < slot else 'up',), 4)
        p.step((), 10)
    raise RuntimeError('could not select move %d' % slot)


def use_move(p, slot):
    """Use move SLOT; return the damage it dealt (0 if it missed)."""
    open_fight_menu(p)
    select_move(p, slot)
    hp = p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1)
    for _ in range(4):
        p.step(('a',), 4)
        p.step((), 10)
        text = p.screen_text()
        if not ('TACKLE' in text and 'LEER' in text):   # the move list has closed
            break
    for i in range(80):
        p.step((), 10)
        if 'FIGHT' in p.screen_text() or not p.in_battle():
            break
        if i % 3 == 2:
            p.step(('b',), 4)       # advance messages that wait for a button
    return hp - (p.ram('wEnemyMonHP') << 8 | p.ram('wEnemyMonHP', 1))


def play_to_first_battle(p, check):
    """New game -> Elm's lab -> Cyndaquil -> Route 29 grass, until the battle menu shows."""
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
        play_to_first_battle(p, check)
        enemy = p.species_index(p.ram('wEnemyMonSpecies'))
        mine = p.species_index(p.ram('wBattleMonSpecies'))
        check('wild Pokémon has a valid 16-bit index (%d)' % enemy, 1 <= enemy <= 386)   # (Pokémon #1-386 are in the game)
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

        # Teach Cyndaquil Play Rough and Moonblast (moves 3 and 4) by allocating 8-bit IDs in
        # the move index table, as the game would: checks moves numbered past 255 work.
        if p.in_battle():
            teach(p, 2, PLAY_ROUGH, 10)
            teach(p, 3, MOONBLAST, 15)
            # Physical/special split: both moves are Fairy-type, but Play Rough is physical and
            # Moonblast special. Give the wild Pokémon a huge Defense, a tiny Special Defense
            # and lots of HP: Play Rough must do little damage and Moonblast a lot. (With
            # Crystal's old rule, the type decides, and both would hit Special Defense.)
            mem = p.emu.memory(2)
            for name, value in (('wEnemyMonHP', 999), ('wEnemyMonMaxHP', 999),
                                ('wEnemyMonDefense', 999), ('wEnemyMonSpclDef', 1),
                                # (the unmodified copies stats are recalculated from)
                                ('wEnemyDefense', 999), ('wEnemySpDef', 1)):
                mem[p.L[name]], mem[p.L[name] + 1] = value >> 8, value & 0xff

            shown = {}
            for slot, name in enumerate(('TACKLE', 'LEER', 'PLAY ROUGH', 'MOONBLAST')):
                open_fight_menu(p)
                select_move(p, slot)
                shown[name] = p.screen_text()
                p.shot('menu_' + name.split()[0].lower())
                p.step(('b',), 4)
                p.step((), 20)
            for name, cat, typ in (('TACKLE', 'PHYSICAL', 'NORMAL'), ('LEER', 'STATUS', 'NORMAL'),
                                   ('PLAY ROUGH', 'PHYSICAL', 'FAIRY'), ('MOONBLAST', 'SPECIAL', 'FAIRY')):
                check('move info box: %s is %s, %s' % (name, cat, typ),
                      cat in shown[name] and typ in shown[name])

            damage = {}
            for slot, name in ((2, 'PLAY ROUGH'), (3, 'MOONBLAST')):
                for attempt in range(3):        # Play Rough can miss
                    damage[name] = use_move(p, slot)
                    if damage[name]:
                        break
            p.shot('after_moves')
            check('Play Rough (move #%d) is physical: %d damage against Defense 999'
                  % (PLAY_ROUGH, damage['PLAY ROUGH']), 0 < damage['PLAY ROUGH'] <= 5)
            check('Moonblast (move #%d) is special: %d damage against Special Defense 1'
                  % (MOONBLAST, damage['MOONBLAST']), damage['MOONBLAST'] >= 50)
            # end the battle: leave it 1 HP and Tackle it
            mem[p.L['wEnemyMonHP']], mem[p.L['wEnemyMonHP'] + 1] = 0, 1
            for _ in range(300):
                if not p.in_battle():
                    break
                if 'FIGHT' in p.screen_text():
                    use_move(p, 0)
                else:
                    p.step(('b',), 4)       # through the experience messages
                    p.step((), 12)

        # Finish the battle, save, restart the console and continue the file: the party and
        # the 16-bit index tables must come back from the save file.
        p.wait_until(lambda: not p.in_battle(), 3000, 'b', 'end of battle')
        p.mash(300, button='b')
        p.step(('start',), 4)
        p.wait_text('SAVE', 300, button=None)
        for _ in range(3):              # the cursor wraps: EXIT, OPTION, SAVE
            p.step((), 10)
            p.step(('up',), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.wait_text('YES', 600, button=None)    # "Would you like to save the game?"
        p.mash(600)                     # YES, then the saving messages
        p.shot('saved')
        sram = p.save_ram()
        saved_at = p.pos()
        p.close()

        p = Autopilot(a.rom, a.sym, a.out, a.core, sram=sram)
        p.step((), 600)
        p.step(('start',), 4)
        p.wait_text('CONTINUE', 2000, button='start')
        p.step((), 20)
        p.step(('a',), 4)               # CONTINUE
        p.mash(240)                     # confirm the player info box
        p.step((), 120)
        p.shot('continued')
        before = p.pos()
        # really playing again: take a step (any way: a wandering NPC may stand next to the player)
        moved = any(p.walk(d) or p.in_battle() for d in ('left', 'down', 'right', 'up'))
        check('the game continues where it was saved (%s, then %s)' % (before, p.pos()),
              p.map() == p.maps['ROUTE_29'] and before == saved_at and moved)
        species = p.species_index(p.ram('wPartySpecies'))
        moves = [p.move_index(p.ram('wPartyMon1Moves', i)) for i in range(4)]
        check('after reloading the save: Cyndaquil (%d) with Tackle, Leer, Play Rough, Moonblast %s'
              % (species, moves), species == CYNDAQUIL and moves == [TACKLE, LEER, PLAY_ROUGH, MOONBLAST])
    except RuntimeError as e:
        print('FAIL  ' + str(e))
        results.append(False)
    finally:
        p.close()
    return 0 if results and all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
