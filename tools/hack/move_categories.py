#!/usr/bin/env python3
"""
Physical/special split: the modern category of every move, used to fill in the category
column of data/moves/moves.asm (--write) and by tools/hacktest/category_test.py to check it.

Source: the modern games (cross-checked with PokéAPI's moves.csv damage classes).
Rule: damaging moves are physical unless listed in SPECIAL; moves that deal no damage
are STATUS, except the damaging moves listed in ZERO_POWER_DAMAGING.
"""
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
MOVES_ASM = os.path.join(ROOT, 'data', 'moves', 'moves.asm')

SPECIAL = {
    # Generation 1-2 moves
    'RAZOR_WIND', 'GUST', 'SONICBOOM', 'ACID', 'EMBER', 'FLAMETHROWER', 'WATER_GUN',
    'HYDRO_PUMP', 'SURF', 'ICE_BEAM', 'BLIZZARD', 'PSYBEAM', 'BUBBLEBEAM', 'AURORA_BEAM',
    'HYPER_BEAM', 'ABSORB', 'MEGA_DRAIN', 'SOLARBEAM', 'PETAL_DANCE', 'DRAGON_RAGE',
    'FIRE_SPIN', 'THUNDERSHOCK', 'THUNDERBOLT', 'THUNDER', 'CONFUSION', 'PSYCHIC_TYPE_M',
    'NIGHT_SHADE', 'SMOG', 'SLUDGE', 'FIRE_BLAST', 'SWIFT', 'DREAM_EATER', 'BUBBLE',
    'PSYWAVE', 'TRI_ATTACK', 'SNORE', 'AEROBLAST', 'POWDER_SNOW', 'SLUDGE_BOMB', 'MUD_SLAP',
    'OCTAZOOKA', 'ZAP_CANNON', 'ICY_WIND', 'GIGA_DRAIN', 'DRAGONBREATH', 'HIDDEN_POWER',
    'TWISTER', 'MIRROR_COAT', 'ANCIENTPOWER', 'SHADOW_BALL', 'FUTURE_SIGHT', 'WHIRLPOOL',
    # hack: Fairy moves
    'FAIRY_WIND', 'DISARMING_VOICE', 'DRAINING_KISS', 'DAZZLING_GLEAM', 'MOONBLAST',
}
ZERO_POWER_DAMAGING = {'GUILLOTINE', 'BIDE'}   # power 0 in the data, but they deal damage

LINE = re.compile(r'^(\tmove (\w+),\s*(\d+), (\w+),\s*(\d+),\s*(\d+),\s*(\d+))(, \w+)?(\s*;(\w+))\s*$')


def read():
    """[(name, effect, power, type, line match)] in table order."""
    out = []
    for ln in open(MOVES_ASM, encoding='utf-8'):
        m = LINE.match(ln.rstrip('\n'))
        if m:
            out.append((m.group(10), m.group(2), int(m.group(3)), m.group(4), m))
    return out


def category(name, power):
    if power == 0 and name not in ZERO_POWER_DAMAGING:
        return 'STATUS'
    return 'SPECIAL' if name in SPECIAL else 'PHYSICAL'


def write():
    moves = read()
    names = {m[0] for m in moves}
    assert SPECIAL <= names and ZERO_POWER_DAMAGING <= names, (SPECIAL | ZERO_POWER_DAMAGING) - names
    text = open(MOVES_ASM, encoding='utf-8').read()
    out = []
    for ln in text.split('\n'):
        m = LINE.match(ln)
        if m:
            cat = category(m.group(10), int(m.group(3)))
            ln = '%s, %-8s%s' % (m.group(1), cat, m.group(9))
        out.append(ln)
    open(MOVES_ASM, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('categories written for %d moves' % len(moves))


if __name__ == '__main__':
    if sys.argv[1:] == ['--write']:
        write()
    else:
        for name, _e, power, _t, _m in read():
            print(name, category(name, power))
