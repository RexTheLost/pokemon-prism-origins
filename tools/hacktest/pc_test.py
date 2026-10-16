#!/usr/bin/env python3
"""
PC test: the box struct (with the traits byte, hack) survives Bill's PC and the save file.

In the Cherrygrove Pokémon Center: a second party Pokémon (a copy of the first, with its own
DVs and traits: shiny, female, Special Defense DV 7) is deposited in Bill's PC; the game is
saved, the console restarted and the file continued; the Pokémon is withdrawn again and its
whole box struct (species ... traits) compared with what was deposited.

Usage: pc_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot  # noqa: E402
import evolution_test as et  # noqa: E402
import teleport as tp  # noqa: E402

DVS, TRAITS = (0x3c, 0x5a), 0xc7


def two_mons(p):
    mem = p.emu.memory(2)
    L = p.L
    size = L['wPartyMon2'] - L['wPartyMon1']
    for i in range(size):
        mem[L['wPartyMon2'] + i] = mem[L['wPartyMon1'] + i]
    mem[L['wPartyCount']] = 2
    mem[L['wPartySpecies'] + 1] = mem[L['wPartySpecies']]
    mem[L['wPartySpecies'] + 2] = 0xff
    for base in ('wPartyMonOTs', 'wPartyMonNicknames'):
        for i in range(11):
            mem[L[base] + 11 + i] = mem[L[base] + i]
    mem[L['wPartyMon2DVs']], mem[L['wPartyMon2DVs'] + 1] = DVS
    mem[L['wPartyMon2Traits']] = TRAITS


def box_part(p, base):
    n = p.L['wPartyMon1Traits'] - p.L['wPartyMon1'] + 1     # BOXMON_STRUCT_LENGTH
    return [p.ram(base, i) for i in range(n)]


def open_bills_pc(p, choice):
    p.step(('up',), 2)
    p.step((), 10)
    for _ in range(60):
        p.step(('a',), 4)
        p.step((), 30)
        if choice in p.screen_text():
            break
    et.choose(p, choice)
    p.step((), 120)


def pick(p, wanted):
    """In the deposit/withdraw list, A on a Pokémon, then the action WANTED in its menu."""
    p.step(('a',), 4)
    for _ in range(40):
        p.step((), 20)
        if wanted in p.screen_text():
            break
    et.choose(p, wanted)
    p.step((), 60)


def leave(p):
    for _ in range(12):
        p.step(('b',), 4)
        p.step((), 30)


def save(p):
    p.step(('start',), 4)
    p.wait_text('SAVE', 300, button=None)
    p.step((), 10)
    et.choose(p, 'SAVE')
    p.wait_text('YES', 600, button=None)
    p.mash(600)


def continue_game(rom, sym, out, sram):
    p = Autopilot(rom, sym, out, sram=sram)
    p.step((), 600)
    p.step(('start',), 4)
    p.wait_text('CONTINUE', 2000, button='start')
    p.step((), 20)
    p.step(('a',), 4)
    p.mash(240)
    p.step((), 120)
    return p


def main():
    rom, sym, out = sys.argv[1:4]
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    p = tp.teleport(rom, sym, out, 'CHERRYGROVE_POKECENTER_1F', 9, 2, two_mons)
    before = box_part(p, 'wPartyMon2')
    open_bills_pc(p, 'DEPOSIT')
    p.step(('down',), 4)                    # the second Pokémon
    p.step((), 20)
    pick(p, 'DEPOSIT')
    p.step((), 120)
    leave(p)
    check(p.ram('wPartyCount') == 1, 'deposited: %d Pokémon left in the party' % p.ram('wPartyCount'))
    save(p)
    sram = p.save_ram()
    p.close()

    p = continue_game(rom, sym, out, sram)
    try:
        check(p.map() == p.maps['CHERRYGROVE_POKECENTER_1F'], 'the file continues in the Pokémon Center')
        open_bills_pc(p, 'WITHDRAW')
        pick(p, 'WITHDRAW')
        p.step((), 120)
        leave(p)
        p.shot('pc_withdrawn')
        after = box_part(p, 'wPartyMon2') if p.ram('wPartyCount') == 2 else None
        check(after is not None, 'withdrawn: %d Pokémon in the party' % p.ram('wPartyCount'))
        if after:
            diff = [i for i, (x, y) in enumerate(zip(before, after)) if x != y]
            check(not diff, 'its box struct came back the same (%d bytes; differences at %s)' % (len(before), diff))
            check(after[-1] == TRAITS and after[21:23] == list(DVS),
                  'traits $%02x and DVs %02x%02x kept' % (after[-1], after[21], after[22]))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
