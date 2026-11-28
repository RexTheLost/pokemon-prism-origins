#!/usr/bin/env python3
"""
Trainer battle test: Pryce (Mahogany Gym), whose hand-picked moves include Ice Fang (a move
numbered above 255). Talks to him and, when the battle menu shows, checks against his team in
data/trainers/parties.asm (written by tools/hack/trainer_teams.py):
  - each Pokémon's species (his first is the Gen 3 swap Spheal), held item and four moves
    (moves are 16-bit in trainer data)
Then Momo, the sixth Kimono Girl (Dance Theater stage): her Pokémon is Sylveon (#387, added
from a later generation) with Disarming Voice, Quick Attack, Bite, Charm.
  - his Pokémon's traits come from his trainer class's DVs, as the original game derived
    gender etc. (Pryce: Attack 9, Defense 8, Speed 8, Special 8 -> male, Special Defense DV 8,
    not shiny: $08), also in battle (wEnemyMonTraits)

Usage: trainer_test.py ROM SYM OUT_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import evolution_test as et  # noqa: E402
import teleport as tp  # noqa: E402
from species_viewer import species_numbers  # noqa: E402


def pryce_team():
    """[(species, item, [moves])] of Pryce's team from parties.asm"""
    text = open(os.path.join(et.ROOT, 'data', 'trainers', 'parties.asm'), encoding='utf-8').read()
    block = text[text.index('PryceGroup:'):]
    block = block[:block.index('db -1')]
    return [(sp, it, [m.strip() for m in mv.split(',')]) for sp, it, mv in
            re.findall(r'dw (\w+)\s+db (\w+)\s+dw ([\w, ]+)', block)]


def item_numbers():
    out = {}
    for ln in open(os.path.join(et.ROOT, 'constants', 'item_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const (\w+)\s*; ([0-9a-f]{2})\b', ln)
        if m:
            out.setdefault(m.group(1), int(m.group(2), 16))
    return out


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    moves = {name: k for k, name in enumerate(et.move_names())}
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    p = tp.teleport(rom, sym, out, 'MAHOGANY_GYM', 5, 4)
    try:
        p.step(('up',), 8)   # (face him: Pryce blocks the step; 2 frames sometimes didn't turn)
        p.step((), 10)
        for _ in range(200):
            p.step(('a',), 4)
            p.step((), 20)
            if p.in_battle() and 'FIGHT' in p.screen_text():
                break
        p.shot('pryce_battle')
        check(p.in_battle(), 'the battle with Pryce started')
        team = pryce_team()
        items = item_numbers()
        first = p.species_index(p.ram('wEnemyMonSpecies'))
        check(first == nums[team[0][0]], 'his first Pokémon is %s (%d)' % (team[0][0], first))
        size = p.L['wOTPartyMon2'] - p.L['wOTPartyMon1']
        check(p.ram('wOTPartyCount') == len(team), 'he has %d Pokémon' % p.ram('wOTPartyCount'))
        for k, (sp, it, mv) in enumerate(team):
            got_sp = p.species_index(p.ram('wOTPartyMon1Species', k * size))
            got_it = p.ram('wOTPartyMon1Item', k * size)
            got_mv = [p.move_index(p.ram('wOTPartyMon1Moves', k * size + j)) for j in range(4)]
            want = [moves[m] for m in mv]
            check(got_sp == nums[sp] and got_it == items[it] and got_mv == want,
                  '%s holds %s, knows %s: species %d item $%02x moves %s' % (sp, it, ', '.join(mv), got_sp, got_it, got_mv))
        ice = any('ICE_FANG' in mv for _, _, mv in team)
        print('(a move above 255 in his team: %s)' % ice)
        traits = [p.ram('wOTPartyMon1Traits', k * size) for k in range(3)]
        check(traits == [0x08] * 3, 'his Pokémon\'s traits from the class DVs: %s (want 08 08 08)' % ' '.join('%02x' % t for t in traits))
        check(p.ram('wEnemyMonTraits') == 0x08, 'in battle too: $%02x' % p.ram('wEnemyMonTraits'))
    finally:
        p.close()

    # Momo stands on the Dance Theater stage at (4, 1); talk to her from below
    p = tp.teleport(rom, sym, out, 'DANCE_THEATER', 4, 2)
    try:
        p.step(('up',), 8)
        p.step((), 10)
        for _ in range(200):
            p.step(('a',), 4)
            p.step((), 20)
            if p.in_battle() and 'FIGHT' in p.screen_text():
                break
        p.shot('momo_battle')
        check(p.in_battle(), 'the battle with Momo started')
        sp = p.species_index(p.ram('wEnemyMonSpecies'))
        check(sp == nums['SYLVEON'] and p.ram('wOTPartyCount') == 1, 'her Pokémon is Sylveon: %d (want %d), %d Pokémon'
              % (sp, nums['SYLVEON'], p.ram('wOTPartyCount')))
        got = [p.move_index(p.ram('wOTPartyMon1Moves', j)) for j in range(4)]
        want = [moves[m] for m in ('DISARMING_VOICE', 'QUICK_ATTACK', 'BITE', 'CHARM')]
        check(got == want and p.ram('wOTPartyMon1Level') == 17, 'level 17, Disarming Voice, Quick Attack, Bite, Charm: '
              'level %d, moves %s' % (p.ram('wOTPartyMon1Level'), got))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
