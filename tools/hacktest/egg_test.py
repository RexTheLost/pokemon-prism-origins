#!/usr/bin/env python3
"""
Day-Care egg test (eggs get a traits byte, hack): Ditto (shiny, Special Defense DV 9) and a
female Marill are in the Day-Care; the Day-Care man on Route 34 has an egg. Each egg received
makes him set up the next one (DayCare_InitBreeding), which is checked:
  - the egg is a Marill (Azurill when Marill holds a Sea Incense, hack)
  - DVs: Defense from Ditto, Special 3 bits from Ditto (as in the original game)
  - traits: Special Defense DV 3 bits from Ditto; genders of both kinds over the eggs
  - the egg received in the party is the egg that was set up (box struct incl. traits)

Usage: egg_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from battle_lab import item_numbers  # noqa: E402
import evolution_test as et  # noqa: E402
import teleport as tp  # noqa: E402
from species_viewer import species_numbers  # noqa: E402

DITTO_DVS, DITTO_TRAITS = (0xab, 0xcd), 0x89
MARILL_DVS, MARILL_TRAITS = (0x12, 0x34), 0x46
HAS_MON, HAS_EGG = 1 << 0, 1 << 6
EGGS = 10


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    items = item_numbers()
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def setup(p):
        mem = p.emu.memory(2)
        L = p.L
        n = L['wPartyMon1Traits'] - L['wPartyMon1'] + 1     # BOXMON_STRUCT_LENGTH
        for base, species, dvs, traits in (('wBreedMon1', 'DITTO', DITTO_DVS, DITTO_TRAITS),
                                           ('wBreedMon2', 'MARILL', MARILL_DVS, MARILL_TRAITS),
                                           ('wEggMon', 'MARILL', MARILL_DVS, MARILL_TRAITS)):
            for i in range(n):
                mem[L[base] + i] = mem[L['wPartyMon1'] + i]
            mem[L[base + 'Species']] = et.alloc_species(p, nums[species])
            mem[L[base + 'Item']] = 0
            mem[L[base + 'DVs']], mem[L[base + 'DVs'] + 1] = dvs
            mem[L[base + 'Traits']] = traits
            mem[L[base + 'Level']] = 5
        mem[L['wDayCareMan']] = HAS_MON | HAS_EGG
        mem[L['wDayCareLady']] = HAS_MON

    eggs = []
    for k in range(EGGS):
        # a fresh visit per egg (he goes back inside after handing one over); waiting a
        # different time before talking gives different random numbers
        incense = k == EGGS - 1
        p = tp.teleport(rom, sym, out, 'ROUTE_34', 15, 17,
                        lambda p: (setup(p), incense and p.emu.memory(2).__setitem__(p.L['wBreedMon2Item'], items['SEA_INCENSE'])))
        try:
            if not k:
                ids = (p.species_index(p.ram('wBreedMon1Species')), p.species_index(p.ram('wBreedMon2Species')))
                check(ids == (nums['DITTO'], nums['MARILL']), 'Day-Care holds Ditto and Marill: %s' % (ids,))
            p.step(('up',), 2)
            p.step((), 10 + 37 * k)
            before = [p.ram('wEggMon', i) for i in range(p.L['wPartyMon1Traits'] - p.L['wPartyMon1'] + 1)]
            for _ in range(30):                 # through the texts; A answers YES
                p.step(('a',), 4)
                p.step((), 30)
                if p.ram('wPartyCount') == 2:
                    break
            for _ in range(12):
                p.step(('b',), 4)
                p.step((), 30)
            got = [p.ram('wPartyMon2', i) for i in range(len(before))]
            if not k:
                p.shot('egg_received')
                check(p.ram('wPartyCount') == 2 and got == before and p.ram('wPartySpecies', 1) == 0xfd,
                      'the egg he had is received as it was (party %d)' % p.ram('wPartyCount'))
            eggs.append((p.species_index(p.ram('wEggMonSpecies')),
                         p.ram('wEggMonDVs'), p.ram('wEggMonDVs', 1), p.ram('wEggMonTraits'),
                         p.ram('wBreedMon2Item')))
        finally:
            p.close()

    for n, (sp, a, b, t, item) in enumerate(eggs):
        print('egg set up %d: species %d DVs %02x%02x traits %02x (Marill item %d)' % (n + 1, sp, a, b, t, item))
    plain, incense = eggs[:EGGS - 1], eggs[EGGS - 1]
    check(all(sp == nums['MARILL'] for sp, *_ in plain), 'eggs without the incense are Marill')
    check(incense[0] == nums['AZURILL'], 'with Marill holding the Sea Incense: species %d (Azurill %d)' % (incense[0], nums['AZURILL']))
    check(all(a & 15 == DITTO_DVS[0] & 15 and b & 7 == DITTO_DVS[1] & 7 for _, a, b, *_ in eggs),
          'Defense DV and 3 Special DV bits from Ditto in every egg')
    check(all(t & 7 == DITTO_TRAITS & 7 for *_, t, _ in eggs), 'Special Defense DV 3 bits from Ditto in every egg')
    fem = sum(t >> 6 & 1 for *_, t, _ in plain)
    check(0 < fem < len(plain), 'Marill eggs of both genders (%d female of %d)' % (fem, len(plain)))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
