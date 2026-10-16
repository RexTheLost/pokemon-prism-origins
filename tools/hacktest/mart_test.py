#!/usr/bin/env python3
"""
Mart test: the new items can be bought. In the Goldenrod Dept. Store 2F, the right-hand clerk's
list ends with Sea Incense, Lax Incense and Fairy Feather (hack); one Fairy Feather is bought:
it's in the Pack and its price came off the money.

Usage: mart_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from battle_lab import item_numbers  # noqa: E402
import teleport as tp  # noqa: E402

MONEY = 50000


def bag(p):
    return {p.ram('wItems', 2 * i): p.ram('wItems', 2 * i + 1) for i in range(p.ram('wNumItems'))}


def money(p):
    return p.ram('wMoney') << 16 | p.ram('wMoney', 1) << 8 | p.ram('wMoney', 2)


def main():
    rom, sym, out = sys.argv[1:4]
    items = item_numbers()
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def setup(p):
        mem = p.emu.memory(2)
        for i in range(3):
            mem[p.L['wMoney'] + i] = MONEY >> (8 * (2 - i)) & 0xff

    p = tp.teleport(rom, sym, out, 'GOLDENROD_DEPT_STORE_2F', 12, 6, setup)
    try:
        had = bag(p).get(items['FAIRY_FEATHER'], 0)
        p.step(('right',), 2)
        p.step((), 10)
        p.step(('a',), 4)                   # talk to the clerk
        p.wait_text('BUY', 600, button=None)
        p.step((), 20)
        p.step(('a',), 4)                   # BUY
        p.step((), 60)
        for _ in range(10):                 # the 11th item: Fairy Feather
            p.step(('down',), 4)
            p.step((), 24)
        p.shot('mart_list')
        check('FEATHER' in p.screen_text(), 'Fairy Feather is on the list')
        for _ in range(3):                  # the item, quantity 1, YES
            p.step(('a',), 4)
            p.step((), 60)
        for _ in range(4):
            p.step(('a',), 4)
            p.step((), 40)
        for _ in range(6):
            p.step(('b',), 4)
            p.step((), 30)
        got = bag(p).get(items['FAIRY_FEATHER'], 0)
        spent = MONEY - money(p)
        check(got == had + 1, 'bought one: %d in the Pack (had %d)' % (got, had))
        check(spent > 0, 'paid %d' % spent)
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
