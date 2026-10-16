#!/usr/bin/env python3
"""
Wooden Sword test (hack: from Mom when she starts saving money; cuts tall grass, not trees).

1. Mom, after the Mystery Egg errand: saying NO to saving money gives no sword; saying YES
   gives the Wooden Sword (Key Items) once.
2. Route 29: used from the Pack while facing tall grass, the grass block is cut (Johto block
   $03 -> $02); facing a Cut tree, nothing happens (the tree stays); registered to SELECT, it
   cuts grass too.

Usage: sword_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from battle_lab import item_numbers  # noqa: E402
import evolution_test as et  # noqa: E402
import teleport as tp  # noqa: E402

BORDER = 3          # blocks around the map in wOverworldMapBlocks
ROUTE29_WIDTH = 30


def key_items(p):
    return [p.ram('wKeyItems', i) for i in range(p.ram('wNumKeyItems'))]


def block(p, x, y, width=ROUTE29_WIDTH):
    """the block under step (x, y) of the current map"""
    return p.ram('wOverworldMapBlocks', (y // 2 + BORDER) * (width + 2 * BORDER) + x // 2 + BORDER)


def mom(rom, sym, out, answer_yes):
    def setup(p):
        tp.set_event(p, 'EVENT_GAVE_MYSTERY_EGG_TO_ELM', True)
        tp.set_event(p, 'EVENT_PLAYERS_HOUSE_MOM_1', False)
        p.emu.memory(2)[p.L['wPlayersHouse1FSceneID']] = 1
        p.emu.memory(2)[p.L['wMomSavingMoney']] = 0
    p = tp.teleport(rom, sym, out, 'PLAYERS_HOUSE_1F', 6, 4, setup)
    try:
        p.step(('right',), 2)
        p.step((), 10)
        p.step(('a',), 4)
        p.wait_text('YES', 1500)           # "... save money?" YES/NO (A goes through the texts)
        p.step((), 10)
        if not answer_yes:
            p.step(('down',), 4)
            p.step((), 10)
        p.step(('a',), 4)
        for _ in range(60):
            p.step((), 20)
            if tp.event(p, 'EVENT_GOT_WOODEN_SWORD'):
                break
            p.step(('a',), 4)
        p.shot('mom_sword_%s' % ('yes' if answer_yes else 'no'))
        p.mash(300, button='b')
        return key_items(p), tp.event(p, 'EVENT_GOT_WOODEN_SWORD'), p.ram('wMomSavingMoney')
    finally:
        p.close()


def give_sword(p, sword):
    mem = p.emu.memory(2)
    n = p.ram('wNumKeyItems')
    mem[p.L['wKeyItems'] + n] = sword
    mem[p.L['wKeyItems'] + n + 1] = 0xff
    mem[p.L['wNumKeyItems']] = n + 1


def use_from_pack(p, register=False):
    p.step(('start',), 4)
    p.wait_text('PACK', 300, button=None)
    p.step((), 10)
    et.choose(p, 'PACK')
    p.step((), 60)
    for _ in range(4):                      # to the Key Items pocket
        if 'WOODEN' in p.screen_text():
            break
        p.step(('right',), 4)
        p.step((), 30)
    p.step(('a',), 4)                       # the sword (the first key item)
    p.step((), 30)
    et.choose(p, 'SEL' if register else 'USE')
    p.step((), 30)
    if register:
        for _ in range(4):
            p.step(('b',), 4)
            p.step((), 30)
    for _ in range(12):
        p.step((), 30)
        p.step(('b',), 4)
    p.step((), 60)


def main():
    rom, sym, out = sys.argv[1:4]
    sword = item_numbers()['WOODEN_SWORD']
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    keys, got, saving = mom(rom, sym, out, False)
    check(sword not in keys and not got, 'Mom: NO to saving money -> no sword (key items %s, saving %02x)' % (keys, saving))
    keys, got, saving = mom(rom, sym, out, True)
    check(keys.count(sword) == 1 and got and saving & 1, 'Mom: YES -> the Wooden Sword (key items %s, saving %02x)' % (keys, saving))

    # on Route 29: tall grass at (47, 10) left of (48, 10); a Cut tree at (21, 11) left of (22, 11)
    for name, (x, y), (fx, fy), want_cut in (('grass', (48, 10), (47, 10), True), ('tree', (22, 11), (21, 11), False)):
        p = tp.teleport(rom, sym, out, 'ROUTE_29', x, y, lambda p: give_sword(p, sword))
        try:
            p.step(('left',), 2)
            p.step((), 10)
            before = block(p, fx, fy)
            use_from_pack(p)
            after = block(p, fx, fy)
            p.shot('sword_%s' % name)
            if want_cut:
                check(before == 0x03 and after == 0x02, 'sword on tall grass: block $%02x -> $%02x (want $03 -> $02)' % (before, after))
            else:
                check(after == before, 'sword on a Cut tree: block $%02x -> $%02x (unchanged)' % (before, after))
        finally:
            p.close()

    # registered to SELECT, then SELECT facing the grass at (47, 11) from (48, 11)
    p = tp.teleport(rom, sym, out, 'ROUTE_29', 48, 11, lambda p: give_sword(p, sword))
    try:
        p.step(('left',), 2)
        p.step((), 10)
        use_from_pack(p, register=True)
        before = block(p, 47, 11)
        p.step(('select',), 4)
        for _ in range(10):
            p.step((), 30)
            p.step(('b',), 4)
        p.step((), 60)
        after = block(p, 47, 11)
        check(before == 0x03 and after == 0x02, 'registered to SELECT: block $%02x -> $%02x' % (before, after))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
