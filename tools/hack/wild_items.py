#!/usr/bin/env python3
"""
Wild held items (hack): fills the empty item slots in data/pokemon/base_stats/*.asm with items
that suit the Pokémon (the items a species already had stay). Wild Pokémon hold an item 1 time
in 10 (engine/battle/core.asm .WildItem): the first slot 8%, the second 2%.
  first slot  (common): a Berry that suits its type (a burn Berry for Fire types, a
              paralysis Berry for Electric types...)
  second slot (rare):   its type's power-up item (Charcoal, Mystic Water...)
The type is the Pokémon's first type.

  wild_items.py          write the base stats, print what changed
"""
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
DIR = os.path.join(ROOT, 'data', 'pokemon', 'base_stats')

BERRY = {
    'NORMAL': 'BERRY', 'FIRE': 'ICE_BERRY', 'WATER': 'BERRY', 'GRASS': 'MIRACLEBERRY',
    'ELECTRIC': 'PRZCUREBERRY', 'ICE': 'BURNT_BERRY', 'FIGHTING': 'BERRY', 'POISON': 'PSNCUREBERRY',
    'GROUND': 'BERRY', 'FLYING': 'BERRY', 'PSYCHIC_TYPE': 'MINT_BERRY', 'BUG': 'BERRY',
    'ROCK': 'BERRY', 'GHOST': 'MINT_BERRY', 'DRAGON': 'GOLD_BERRY', 'DARK': 'BITTER_BERRY',
    'STEEL': 'BERRY', 'FAIRY': 'MINT_BERRY',
}
BOOST = {
    'NORMAL': 'PINK_BOW', 'FIRE': 'CHARCOAL', 'WATER': 'MYSTIC_WATER', 'GRASS': 'MIRACLE_SEED',
    'ELECTRIC': 'MAGNET', 'ICE': 'NEVERMELTICE', 'FIGHTING': 'BLACKBELT_I', 'POISON': 'POISON_BARB',
    'GROUND': 'SOFT_SAND', 'FLYING': 'SHARP_BEAK', 'PSYCHIC_TYPE': 'TWISTEDSPOON', 'BUG': 'SILVERPOWDER',
    'ROCK': 'HARD_STONE', 'GHOST': 'SPELL_TAG', 'DRAGON': 'DRAGON_FANG', 'DARK': 'BLACKGLASSES',
    'STEEL': 'METAL_COAT', 'FAIRY': 'FAIRY_FEATHER',
}


def main():
    changed = 0
    for f in sorted(os.listdir(DIR)):
        p = os.path.join(DIR, f)
        raw = open(p, encoding='utf-8', newline='').read()
        t = re.search(r'\tdb (\w+), (\w+) ; type', raw)
        m = re.search(r'\tdb (\w+), (\w+) ; items', raw)
        if not t or not m:
            continue
        kind = t.group(1)
        if kind not in BERRY:
            print('%s: type %s?' % (f, kind))
            continue
        a, b = m.group(1), m.group(2)
        a2 = BERRY[kind] if a == 'NO_ITEM' else a
        b2 = BOOST[kind] if b == 'NO_ITEM' else b
        if (a2, b2) != (a, b):
            raw = raw[:m.start()] + '\tdb %s, %s ; items' % (a2, b2) + raw[m.end():]
            open(p, 'w', encoding='utf-8', newline='').write(raw)
            changed += 1
    print('%d species given items' % changed)


if __name__ == '__main__':
    main()
