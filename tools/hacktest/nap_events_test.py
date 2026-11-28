#!/usr/bin/env python3
"""
Outdoor nap test (engine/events/nap_events.asm), at the Route 29 bench. ROM copies are
patched so a nap event always happens (NapOutdoorEvent.chance) and is the one wanted (its
.Table's first entry):
  - a guard: answering yes and picking the first Pokemon makes it the guard (wNapGuard 1),
    and it gains friendship for the hours it watched
  - a thief, no guard: a wild battle starts with the nap thief flag set (it tries to run)
  - a thief, a strong guard (level 50 vs. Route 29's level 2-4): no battle, nothing taken
  - a hurt Pokemon with a Berry in the bag: the Berry is used up (it joins or leaves a gift)
  - a Burglar: a trainer battle with BURGLAR, his weakest nap team (no badges)
  - the Sleeping Bag item: used from the Pack on Route 29, the outdoor nap starts (the guard
    question) and one bag is used up

Usage: nap_events_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
import evolution_test as et  # noqa: E402
from svtm_test import symbols  # noqa: E402
from battle_lab import item_numbers  # noqa: E402

THIEF, HURT, BURGLAR_EVENT = 1, 2, 7
BURGLAR_CLASS = 0x2f


def patched(rom, sym, out, event):
    data = bytearray(open(rom, 'rb').read())
    s = symbols(sym)
    bank, addr = s['NapOutdoorEvent.chance']
    data[bank * 0x4000 + addr - 0x4000 + 1] = 0xff
    bank, addr = s['NapOutdoorEvent.Table']
    base = bank * 0x4000 + addr - 0x4000
    data[base], data[base + 1] = 100, event
    path = os.path.join(out, 'nap_event_%d.gbc' % event)
    open(path, 'wb').write(bytes(data))
    return path


def start_nap(p, guard):
    """At the bench: take the nap; answer the guard question (A: first Pokemon)."""
    p.step(('up',), 8)
    p.step((), 10)
    p.step(('a',), 4)
    p.wait_text('YES', 300, button=None)      # Take a nap?
    p.step((), 20)
    p.step(('a',), 4)
    p.step((), 30)
    p.wait_until(lambda: 'POK' in p.screen_text() and 'YES' in p.screen_text(), 600, None, 'keep watch?')
    p.step((), 60)
    if guard:
        p.step(('a',), 4)
        p.step((), 90)                         # the party menu
        p.step(('a',), 4)                      # the first Pokemon
        p.step((), 60)
    else:
        p.step(('down',), 8)
        p.step((), 20)
        p.step(('a',), 4)


def through_clock(p):
    for _ in range(80):
        p.step((), 30)
        if 'DAY' in p.screen_text():
            break
        p.step(('a',), 4)
    p.step((), 30)
    p.step(('right',), 4)
    p.step((), 10)
    for _ in range(3):
        p.step(('up',), 4)
        p.step((), 10)
    p.step(('a',), 4)
    p.step((), 60)
    p.step(('a',), 4)
    p.step((), 60)


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    results = []
    items = item_numbers()

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    def bag_count(p, item):
        n = p.ram('wNumItems')
        for k in range(n):
            if p.ram('wItems', k * 2) == item:
                return p.ram('wItems', k * 2 + 1)
        return 0

    def give(p, item, count):
        mem = p.emu.memory(2)
        n = p.ram('wNumItems')
        mem[p.L['wItems'] + n * 2] = item
        mem[p.L['wItems'] + n * 2 + 1] = count
        mem[p.L['wItems'] + n * 2 + 2] = 0xff
        mem[p.L['wNumItems']] = n + 1

    # a guard (and a thief it chases off, at level 50)
    def strong(p):
        mem = p.emu.memory(2)
        mem[p.L['wPartyMon1Level']] = 50
    path = patched(rom, sym, out, THIEF)
    p = tp.teleport(path, sym, out, 'ROUTE_29', 24, 11, strong)
    try:
        friend = p.ram('wPartyMon1Happiness')
        money = (p.ram('wMoney') << 16) | (p.ram('wMoney', 1) << 8) | p.ram('wMoney', 2)
        start_nap(p, True)
        through_clock(p)
        check(p.ram('wNapGuard') == 1, 'yes + the first Pokemon: it keeps watch (wNapGuard %d)' % p.ram('wNapGuard'))
        p.mash(200, 'b')
        p.shot('guard_chased')
        check(not p.in_battle(), 'a thief vs. a level 50 guard: no battle')
        money2 = (p.ram('wMoney') << 16) | (p.ram('wMoney', 1) << 8) | p.ram('wMoney', 2)
        check(money2 == money, 'nothing taken (money %d -> %d)' % (money, money2))
        check(p.ram('wPartyMon1Happiness') > friend, 'the guard gained friendship: %d -> %d'
              % (friend, p.ram('wPartyMon1Happiness')))
    finally:
        p.close()

    # a thief, no guard: a battle with the run-away flag
    p = tp.teleport(path, sym, out, 'ROUTE_29', 24, 11)
    try:
        start_nap(p, False)
        check(p.ram('wNapGuard') == 0, 'answering no: no guard (wNapGuard %d)' % p.ram('wNapGuard'))
        through_clock(p)
        for _ in range(60):
            p.step(('a',), 4)
            p.step((), 20)
            if p.in_battle():
                break
        p.step((), 60)
        p.shot('thief_battle')
        check(p.in_battle() and p.ram('wNapThief') == 1, 'no guard: a wild battle with the thief (flag %d)'
              % p.ram('wNapThief'))
    finally:
        p.close()

    # a hurt Pokemon, with a Berry
    path = patched(rom, sym, out, HURT)

    def berry(p):
        give(p, items['BERRY'], 1)
    p = tp.teleport(path, sym, out, 'ROUTE_29', 24, 11, berry)
    try:
        party = p.ram('wPartyCount')
        start_nap(p, False)
        through_clock(p)
        p.mash(400, 'a')
        p.mash(200, 'b')
        p.shot('hurt_fed')
        check(bag_count(p, items['BERRY']) == 0, 'the Berry was fed to the hurt Pokemon (party %d -> %d)'
              % (party, p.ram('wPartyCount')))
    finally:
        p.close()

    # a Burglar
    path = patched(rom, sym, out, BURGLAR_EVENT)
    p = tp.teleport(path, sym, out, 'ROUTE_29', 24, 11)
    try:
        start_nap(p, False)
        through_clock(p)
        for _ in range(60):
            p.step(('a',), 4)
            p.step((), 20)
            if p.in_battle():
                break
        p.step((), 60)
        p.shot('burglar_battle')
        cls, tid = p.ram('wOtherTrainerClass'), p.ram('wOtherTrainerID')
        check(p.in_battle() and cls == BURGLAR_CLASS and tid == 4, 'a Burglar battle (class %02x, team %d)' % (cls, tid))
    finally:
        p.close()

    # the Sleeping Bag, used from the Pack
    def bags(p):
        give(p, items['SLEEPING_BAG'], 2)
    p = tp.teleport(rom, sym, out, 'ROUTE_29', 30, 10, bags)
    try:
        p.step(('start',), 4)
        p.wait_text('PACK', 300, button=None)
        p.step((), 10)
        et.choose(p, 'PACK')
        p.wait_text('SLEEPING BAG', 300, button=None)
        p.step((), 20)
        for _ in range(20):
            if et.cursor_row(p) is not None and 'SLEEPING BAG' in p.screen_text().split('\n')[et.cursor_row(p)]:
                break
            p.step(('down',), 4)
            p.step((), 10)
        p.step(('a',), 4)
        p.wait_text('USE', 200, button=None)
        p.step((), 10)
        et.choose(p, 'USE')
        p.step((), 240)
        p.shot('sleeping_bag')
        text = p.screen_text()
        check('SLEEPING BAG' in text, 'the Sleeping Bag rolled out on Route 29: %r' % ' '.join(text.split()))
        check(bag_count(p, items['SLEEPING_BAG']) == 1, 'one bag used up (%d left)' % bag_count(p, items['SLEEPING_BAG']))
    finally:
        p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
