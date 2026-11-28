#!/usr/bin/env python3
"""
Wild held items (engine/battle/core.asm .WildItem, tools/hack/wild_items.py): many wild
battles in Route 30's grass (running from each), counting how many foes hold an item (about 1 in 10:
8% the first base stats slot, 2% the second) and checking each item is one of the species'.

Usage: wild_items_test.py ROM SYM OUT_DIR [BATTLES]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
from autopilot import ROOT  # noqa: E402
from battle_lab import item_numbers  # noqa: E402


def base_items():
    out = {}
    d = os.path.join(ROOT, 'data', 'pokemon', 'base_stats')
    for f in os.listdir(d):
        m = re.search(r'\tdb (\w+), (\w+) ; items', open(os.path.join(d, f), encoding='utf-8').read())
        if m:
            out[f[:-4].upper()] = (m.group(1), m.group(2))
    return out


def main():
    rom, sym, out = sys.argv[1:4]
    battles = int(sys.argv[4]) if len(sys.argv) > 4 else 150
    os.makedirs(out, exist_ok=True)
    items = {v: k for k, v in item_numbers().items()}
    from species_viewer import species_numbers
    names = {v: k for k, v in species_numbers().items()}
    base = base_items()
    seen, held, wrong = 0, [], []
    p = tp.teleport(rom, sym, out, 'ROUTE_30', 2, 14)
    p.MAX_FRAMES = 10 ** 8
    try:
        while seen < battles:
            for d in ('down', 'up'):
                p.walk(d)
                p.step((), 4)
                if p.in_battle():
                    break
            if not p.in_battle():
                continue
            for _ in range(80):
                p.step((), 10)
                if 'FIGHT' in p.screen_text():
                    break
            seen += 1
            item = p.ram('wEnemyMonItem')
            if item:
                species = names.get(p.species_index(p.ram('wEnemyMonSpecies')), '?')
                name = items.get(item, item)
                held.append((species, name))
                if name not in base.get(species, ()):
                    wrong.append((species, name))
            # run: PACK/RUN row, RUN
            for b in ('down', 'right', 'a'):
                p.step((b,), 4)
                p.step((), 8)
            for _ in range(60):
                p.step(('b',), 4)
                p.step((), 10)
                if not p.in_battle():
                    break
            mem = p.emu.memory(2)
            mem[p.L['wPartyMon1HP']], mem[p.L['wPartyMon1HP'] + 1] = 0, 30
    finally:
        p.close()
    rate = len(held) / seen
    print('%d battles, %d held an item (%.1f%%): %s' % (seen, len(held), rate * 100, held))
    ok_rate = 0.04 <= rate <= 0.17
    print('%s  about 1 in 10 hold an item (%.1f%%)' % ('PASS' if ok_rate else 'FAIL', rate * 100))
    print('%s  every item is one of the species\' (%s)' % ('PASS' if not wrong else 'FAIL', wrong or 'all match'))
    return 0 if ok_rate and not wrong else 1


if __name__ == '__main__':
    sys.exit(main())
