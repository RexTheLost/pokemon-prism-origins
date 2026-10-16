#!/usr/bin/env python3
"""
Sets the traits byte (MON_TRAITS: shiny, female, Special Defense DV) of the ready-made party
structs in data/events/odd_eggs.asm and data/battle_tower/parties.asm from their DVs, as the
original game derived shininess, gender and the Special DV from them (hack). Their former
"db 0, 0 ; Status" (status, unused byte) becomes "db TRAITS, 0 ; Traits, Status".

Usage: traits_data.py
"""
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
GENDER = {'GENDER_F0': 0, 'GENDER_F12_5': 31, 'GENDER_F25': 63, 'GENDER_F50': 127,
          'GENDER_F75': 191, 'GENDER_F100': 254, 'GENDER_UNKNOWN': 255}


def gender_ratios():
    names = re.findall(r'INCLUDE "data/pokemon/base_stats/(\w+)\.asm"',
                       open(os.path.join(ROOT, 'data', 'pokemon', 'base_stats.asm'), encoding='utf-8').read())
    consts = []
    for ln in open(os.path.join(ROOT, 'constants', 'pokemon_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const (\w+)', ln)
        if m:
            consts.append(m.group(1))
        if 'NUM_POKEMON' in ln:
            break
    out = {}
    for const, name in zip(consts, names):
        s = open(os.path.join(ROOT, 'data', 'pokemon', 'base_stats', name + '.asm'), encoding='utf-8').read()
        out[const] = GENDER[re.search(r'db (GENDER_\w+) ; gender ratio', s).group(1)]
    return out


def traits(atk, dfn, spd, spc, ratio):
    t = spc
    value = atk << 4 | spd
    if ratio not in (0, 255) and (ratio == 254 or ratio >= value):
        t |= 1 << 6
    if dfn == 10 and spd == 10 and spc == 10 and atk & 2:
        t |= 1 << 7
    return t


def main():
    ratios = gender_ratios()
    for f in ('data/events/odd_eggs.asm', 'data/battle_tower/parties.asm'):
        p = os.path.join(ROOT, f)
        lines = open(p, encoding='utf-8', newline='').read().split('\n')
        species = dvs = None
        n = 0
        # the Odd Egg structs have species 0 (filled on load): their species are in OddEggSpecies
        text = '\n'.join(lines)
        odd = re.findall(r'\tdw (\w+)', text[text.index('OddEggSpecies:'):text.index('OddEggs:')]) \
            if 'OddEggSpecies:' in text else []
        for i, ln in enumerate(lines):
            m = re.match(r'\tdw (\w+)$', ln)
            if m and m.group(1) in ratios and not odd:
                species = m.group(1)
            if odd and re.match(r'\tdb 0 ; Species, will be filled on load', ln):
                species = odd[n]
            m = re.match(r'\tdn (\d+), (\d+), (\d+), (\d+) ; DVs', ln)
            if m:
                dvs = tuple(map(int, m.groups()))
            if re.match(r'\tdb 0, 0 ; Status$', ln):
                t = traits(*dvs, ratios[species])
                lines[i] = '\tdb $%02x, 0 ; Traits (hack: from the DVs), Status' % t
                n += 1
        open(p, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
        print('%s: %d Pokémon' % (f, n))


if __name__ == '__main__':
    main()
