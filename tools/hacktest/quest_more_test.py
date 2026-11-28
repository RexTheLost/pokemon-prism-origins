#!/usr/bin/env python3
"""
More rumour board step kinds (engine/events/quests.asm), notes carried by setting RAM:
  - BATTLE: R3 (R2 done, its TALK step done): Camper Ted's rematch is won, R3 is done and
    Obstagoon seen
  The generic quests are picked from the Cherrygrove board's list as the generator makes it:
  - EGG: the first Egg request whose giver stands still (its TALK step done): a wrong Egg is
    taken but doesn't count; the right one (knowing its move, if asked) finishes it
  - KO: the first Route 30 clear-out, one short: knocking out that wild Pokémon does the step
  - FIND: the first Route 30 lost item (its TALK step done): its spot does the step

Usage: quest_more_test.py ROM SYM OUT_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
import route_starter as rs  # noqa: E402
from autopilot import ROOT  # noqa: E402
from evolution_test import alloc_species  # noqa: E402
from species_viewer import species_numbers  # noqa: E402
from quest_kinds_test import quest_ids  # noqa: E402
import battle_lab as bl  # noqa: E402

TACKLE = bl.move_numbers()['TACKLE']

TAKEN, DONE = 1 << 4, 1 << 5
NOTE_GENERIC = 0xc0
EGG = 0xfd
CHERRYGROVE = 0          # BOARD_CHERRYGROVE


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []
    Q, SP = quest_ids(), species_numbers()

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def generic(idx, done, count=0, extra=None):
        def setup(p):
            mem = p.emu.memory(2)
            base = p.L['wGenericNotes']
            mem[base], mem[base + 1], mem[base + 2], mem[base + 3] = CHERRYGROVE + 1, idx, done, count
            mem[p.L['wCarriedCount']] = 1
            mem[p.L['wCarriedNotes']] = NOTE_GENERIC
            mem[p.L['wQuestFlags']] = 1
            if extra:
                extra(p, mem)
        return setup

    def rec(p):
        return [p.ram('wGenericNotes', i) for i in range(4)]

    def win_battle(p, frames=40000):
        """FIGHT and the first move each turn, the foe at 1 HP, until the battle ends"""
        end = p.frame + frames
        while p.in_battle() and p.frame < end:
            mem = p.emu.memory(2)
            if p.ram('wEnemyMonHP') or p.ram('wEnemyMonHP', 1) > 1:   # (never back from 0)
                mem[p.L['wEnemyMonHP']], mem[p.L['wEnemyMonHP'] + 1] = 0, 1
            mem[p.L['wBattleMonHP']], mem[p.L['wBattleMonHP'] + 1] = 1, 0
            mem[p.L['wBattleMonMaxHP']], mem[p.L['wBattleMonMaxHP'] + 1] = 1, 0
            mem[p.L['wBattleMonSpeed']], mem[p.L['wBattleMonSpeed'] + 1] = 3, 0
            for k in range(4):   # (whichever move the cursor is on, it hits)
                mem[p.L['wBattleMonMoves'] + k] = bl.Lab.alloc(p, TACKLE)
                mem[p.L['wBattleMonPP'] + k] = 30
            text = p.screen_text().lower()
                        # A only to fight (FIGHT, the move list) and to stop learning a move; B for the rest
            # (texts, "switch POKéMON?", "delete a move?")
            p.step(('a',) if 'stop' in text or 'fight' in text or 'tackle' in text else ('b',), 4)
            p.step((), 16)

    # ---- BATTLE: R3, Camper Ted (4, 14) faces up; talk from (4, 13)
    def r3(p):
        mem = p.emu.memory(2)
        mem[p.L['wQuestState'] + Q['R2'] - 1] = DONE
        mem[p.L['wQuestState'] + Q['R3'] - 1] = TAKEN | 1
        mem[p.L['wCarriedCount']] = 1
        mem[p.L['wCarriedNotes']] = Q['R3']
        tp.set_event(p, 'EVENT_BEAT_CAMPER_TED', True)
    p = tp.teleport(rom, sym, out, 'ROUTE_46', 4, 13, r3)
    try:
        p.step(('down',), 4)
        p.step((), 10)
        p.step(('a',), 4)
        for _ in range(60):
            p.step((), 10)
            p.step(('b',), 4)
            if p.in_battle():
                break
        started = p.in_battle()
        win_battle(p)
        for _ in range(300):    # new moves: no ("delete a move?" B, "stop learning?" A)
            text = p.screen_text()
            p.step(('a',) if 'Stop' in text or 'STOP' in text else ('b',), 4)
            p.step((), 12)
            if p.ram('wQuestState', Q['R3'] - 1) & DONE and not p.screen_text().strip():
                break
        p.shot('r3_after')
        idx = SP['OBSTAGOON']
        seen = p.ram('wPokedexSeen', (idx - 1) // 8) >> ((idx - 1) % 8) & 1
        state = p.ram('wQuestState', Q['R3'] - 1)
        check(started and state & DONE and seen, 'R3: the rematch starts (%s) and winning finishes it (state %02x, seen %d)'
              % (started, state, seen))
    finally:
        p.close()

    # the Cherrygrove board's generic quests, as the generator made them
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'hack'))
    import quests as qmod
    import route_benches as rb
    import sv_tm_balls as tb
    boards, qlist = qmod.parse()
    by_const, _ = qmod.map_consts()
    G = qmod.make_generic(boards, qlist, by_const)[0]['CHERRYGROVE']
    MOVES = bl.move_numbers()

    def first(kinds, test=lambda q: True):
        return next(i for i, q in enumerate(G) if [st.kind for st in q.steps] == kinds and test(q))

    def stand_by(key):
        """(map const, x, y, facing, trainer event or None) to talk to the person at Map:label"""
        mlabel, slabel = key.split(':')
        ms = open(os.path.join(ROOT, 'maps', mlabel + '.asm'), encoding='utf-8').read()
        m = re.search(r'object_event\s+(\d+),\s*(\d+), \w+, (\w+),[^\n]*, %s,' % re.escape(slabel), ms)
        x, y = int(m.group(1)), int(m.group(2))
        ev = re.search(r'^%s:\s*\n\ttrainer \w+, \w+, (\w+),' % re.escape(slabel), ms, re.M)
        reach = tb.walk_reachable(rb.MapData(mlabel))
        sx, sy, face = next((x + dx, y + dy, f) for dx, dy, f in ((0, 1, 'up'), (0, -1, 'down'), (1, 0, 'left'), (-1, 0, 'right'))
                            if (x + dx, y + dy) in reach)
        const = rb.map_info()[1][mlabel]
        return const, sx, sy, face, ev.group(1) if ev else None

    def still(q):
        mlabel, slabel = q.steps[0].args[0].split(':')
        ms = open(os.path.join(ROOT, 'maps', mlabel + '.asm'), encoding='utf-8').read()
        m = re.search(r'object_event[^\n]*, (\w+),[^\n]*, %s,' % re.escape(slabel), ms)
        return m and 'STANDING' in m.group(0)

    # ---- EGG: the first Egg request whose giver stands still (its TALK step done)
    ei = first(['TALK', 'EGG'], still)
    est = G[ei].steps[1]
    want, move = est.args[1], (est.args[2] if len(est.args) > 2 else None)
    wrong = 'RATTATA' if want != 'RATTATA' else 'PIDGEY'
    mapc, sx, sy, face, event = stand_by(est.args[0])

    def egg(species):
        def put(p, mem):
            if event:
                tp.set_event(p, event, True)
            sid = alloc_species(p, SP[species])
            mem[p.L['wPartyCount']] = 2
            mem[p.L['wPartySpecies'] + 1] = EGG
            mem[p.L['wPartySpecies'] + 2] = 0xff
            mon2 = p.L['wPartyMon2Species']
            mem[mon2] = sid
            if move:
                moves = mon2 + (p.L['wPartyMon1Moves'] - p.L['wPartyMon1Species'])
                mem[moves] = bl.Lab.alloc(p, MOVES[move])
        return put
    for species, should in ((wrong, False), (want, True)):
        p = tp.teleport(rom, sym, out, mapc, sx, sy, generic(ei, 1, 0, egg(species)))
        try:
            p.step((face,), 4)
            p.step((), 10)
            p.step(('a',), 4)
            p.step((), 60)
            text = ' '.join(p.screen_text().split())
            p.mash(900, 'b')
            r = rec(p)
            took = p.ram('wPartyCount') == 1
            done = r[0] == 0
            check(took and done == should, 'EGG (generic %d, %s%s) with a %s Egg: taken (%s), quest done (%s; record %s): %r'
                  % (ei + 1, want, ' knowing %s' % move if move else '', species, took, done, r, text))
        finally:
            p.close()

    # ---- KO: the first Route 30 clear-out (one knock-out short)
    ki = first(['KO', 'TALK'], lambda q: q.steps[0].args[1] == 'ROUTE_30')
    kspecies, kcount = G[ki].steps[0].args[0], int(G[ki].steps[0].args[2])
    p = tp.teleport(rom, sym, out, 'ROUTE_30', 2, 14, generic(ki, 0, kcount - 1))
    try:
        target = None
        for _ in range(400):
            for d in ('down', 'up'):
                p.walk(d)
                p.step((), 8)
                if p.in_battle():
                    break
            if p.in_battle():
                break
        if p.in_battle():
            for _ in range(60):
                p.step((), 10)
                if 'FIGHT' in p.screen_text():
                    break
            mem = p.emu.memory(2)
            target = alloc_species(p, SP[kspecies])
            mem[p.L['wTempEnemyMonSpecies']] = target
            win_battle(p)
            p.mash(600, 'b')
        r = rec(p)
        check(target is not None and r[2] == 1, 'KO (generic %d): knocking out the %dth %s does the step (record %s)'
              % (ki + 1, kcount, kspecies, r))
    finally:
        p.close()

    # ---- FIND: the first Route 30 lost item (its TALK step done)
    fi = first(['TALK', 'FIND', 'TALK'], lambda q: q.steps[1].args[0] == 'ROUTE_30')
    thing = G[fi].steps[1].args[1]
    finds = open(os.path.join(ROOT, 'tools', 'hack', 'data', 'quest_finds.txt'), encoding='utf-8').read()
    m = re.search(r'G_CHERRYGROVE_%d %s: Route30 \((\d+), (\d+)\)' % (fi, re.escape(thing)), finds)
    fx, fy = int(m.group(1)), int(m.group(2))
    reach = tb.walk_reachable(rb.MapData('Route30'))
    stand = next((fx + dx, fy + dy, f) for dx, dy, f in ((0, 1, 'up'), (0, -1, 'down'), (1, 0, 'left'), (-1, 0, 'right'))
                 if (fx + dx, fy + dy) in reach)
    p = tp.teleport(rom, sym, out, 'ROUTE_30', stand[0], stand[1], generic(fi, 1))
    try:
        p.step((stand[2],), 4)
        p.step((), 10)
        p.step(('a',), 4)
        p.step((), 60)
        text = ' '.join(p.screen_text().split())
        p.mash(400, 'b')
        r = rec(p)
        check(r[2] == 2, 'FIND (generic %d): the %s spot at (%d, %d) does the step (record %s): %r'
              % (fi + 1, thing, fx, fy, r, text))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
