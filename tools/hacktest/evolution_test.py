#!/usr/bin/env python3
"""
Evolution tests: gives the party one Pokémon a level below its evolution and Rare Candies,
then uses a Rare Candy from the bag through the menus, and checks the result.

  - Wurmple (level 6, even Attack DV) -> Silcoon; (odd Attack DV) -> Cascoon
  - Nincada (level 19) with Poké Balls in the bag -> Ninjask, and Shedinja joins the party
    (one Poké Ball used up)
  - trade evolutions happen at level 40 (holding the trade's item, which is used up):
    Kadabra, Onix with/without Metal Coat, Clamperl with Deep Sea Scale, Slowpoke with a
    King's Rock (Slowking at 40, and no Slowbro at 37 while holding it)
  - Eevee with high friendship knowing a Fairy-type move (Disarming Voice) -> Sylveon (the
    Sylveon check comes before Espeon/Umbreon); without one -> Espeon or Umbreon (time of
    day); low friendship -> no evolution
  - later generations' methods: Aipom knowing Double Hit -> Ambipom (EVOLVE_MOVE); Mantyke
    with a Remoraid in the party -> Mantine (EVOLVE_PARTY); Sneasel holding a Razor Claw at
    night -> Weavile, the item used up (EVOLVE_HOLD; by day it stays); Stantler after 20
    uses of Psyshield Bash -> Wyrdeer, not after 19 (EVOLVE_MOVE_USES, wMoveUseCounts)

Uses a cached snapshot of the overworld on Route 29 (after the first battle, run away).

Usage: evolution_test.py ROM SYM OUT_DIR
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot, ROOT  # noqa: E402
import route_starter as rs  # noqa: E402
from species_viewer import run_away, species_numbers  # noqa: E402
from battle_lab import item_numbers  # noqa: E402

CACHE = os.path.join(os.path.dirname(__file__), 'cache')
RARE_CANDY, POKE_BALL = 0x20, 0x05
CURSOR = 0xed


def overworld_snapshot(rom, sym, out):
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.sha1(open(rom, 'rb').read()).hexdigest()[:16]
    path = os.path.join(CACHE, 'route29_%s.state' % key)
    if not os.path.exists(path):
        print('(playing to Route 29 to make the snapshot...)')
        p = Autopilot(rom, sym, out)
        rs.play_to_first_battle(p, lambda *a: None)
        run_away(p)
        p.mash(120, 'b')
        open(path, 'wb').write(p.emu.save_state())
        p.close()
    return open(path, 'rb').read()


def alloc_species(p, index):
    mem = p.emu.memory(2)
    used = p.L['wPokemonIndexTableUsedSlots']
    for slot in range(1, int(mem[used]) + 1):
        e = p.L['wPokemonIndexTableEntries'] + (slot - 1) * 2
        if (int(mem[e]) | int(mem[e + 1]) << 8) == index:
            return slot
    new_id = int(mem[used]) + 1
    e = p.L['wPokemonIndexTableEntries'] + (new_id - 1) * 2
    mem[e], mem[e + 1] = index & 0xff, index >> 8
    mem[used] = new_id
    return new_id


def setup(p, species_index, level, exp, dvs, balls, item=0):
    mem = p.emu.memory(2)
    sid = alloc_species(p, species_index)
    w = lambda name, v, o=0: mem.__setitem__(p.L[name] + o, v)  # noqa: E731
    w('wPartyCount', 1)
    w('wPartySpecies', sid)
    w('wPartySpecies', 0xff, 1)
    w('wPartyMon1Species', sid)
    w('wPartyMon1Level', level)
    w('wPartyMon1Item', item)
    for i in range(3):
        w('wPartyMon1Exp', (exp >> (8 * (2 - i))) & 0xff, i)
    w('wPartyMon1DVs', dvs >> 8)
    w('wPartyMon1DVs', dvs & 0xff, 1)
    w('wNumItems', 1)
    for i, v in enumerate((RARE_CANDY, 1, 0xff)):
        w('wItems', v, i)
    w('wNumBalls', 1 if balls else 0)
    for i, v in enumerate((POKE_BALL, balls, 0xff) if balls else (0xff,)):
        w('wBalls', v, i)


def cursor_row(p):
    mem = p.emu.memory(2)
    for y in range(18):
        for x in range(20):
            if int(mem[p.L['wTilemap'] + y * 20 + x]) == CURSOR:
                return y
    return None


def choose(p, text):
    """Move the menu cursor to the row containing text, then press A."""
    for _ in range(12):
        rows = p.screen_text().split('\n')
        target = next((y for y, r in enumerate(rows) if text in r), None)
        cur = cursor_row(p)
        if target is not None and cur == target:
            p.step(('a',), 4)
            p.step((), 20)
            return
        p.step(('down' if cur is None or target is None or cur < target else 'up',), 4)
        p.step((), 10)
    raise RuntimeError('could not choose %r' % text)


def use_rare_candy(p):
    p.step(('start',), 4)
    p.wait_text('PACK', 300, button=None)
    p.step((), 10)
    choose(p, 'PACK')
    p.wait_text('RARE CANDY', 300, button=None)
    p.step((), 20)
    p.step(('a',), 4)               # the item
    p.wait_text('USE', 200, button=None)
    p.step((), 10)
    choose(p, 'USE')
    p.step((), 60)
    p.step(('a',), 4)               # the first Pokémon
    # level up, evolution (A only: B would stop the evolution), back to the map
    for _ in range(300):
        p.step(('a',), 4)
        p.step((), 16)


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    state = overworld_snapshot(rom, sym, out)
    results = []
    moves = []   # the first Pokémon's moves after the last run (16-bit move numbers)

    def check(name, ok, info):
        results.append(ok)
        print('%s  %s (%s)' % ('PASS' if ok else 'FAIL', name, info), flush=True)

    def run(case, species, level, exp, dvs, balls, item=0, prep=None):
        p = Autopilot(rom, sym, out)
        p.step((), 2)
        p.emu.load_state(state)
        setup(p, nums[species], level, exp, dvs, balls, item)
        if prep:
            prep(p)
        use_rare_candy(p)
        p.shot(case)
        count = p.ram('wPartyCount')
        party = [p.species_index(p.ram('wPartySpecies', i)) for i in range(count)]
        names = [next((k for k, v in nums.items() if v == x), str(x)) for x in party]
        ball_count = p.ram('wBalls', 1) if p.ram('wNumBalls') else 0
        candies = p.ram('wItems', 1) if p.ram('wNumItems') else 0
        held = p.ram('wPartyMon1Item')
        moves[:] = [p.move_index(p.ram('wPartyMon1Moves', k)) for k in range(4) if p.ram('wPartyMon1Moves', k)]
        p.close()
        return names, (ball_count, candies, held)

    names, _ = run('wurmple_even', 'WURMPLE', 6, 216, 0x20aa, 0)
    check('Wurmple with an even Attack DV evolves into Silcoon', names == ['SILCOON'], 'party %s' % names)
    names, _ = run('wurmple_odd', 'WURMPLE', 6, 216, 0x30aa, 0)
    check('Wurmple with an odd Attack DV evolves into Cascoon', names == ['CASCOON'], 'party %s' % names)
    names, (balls, candies, _) = run('nincada', 'NINCADA', 19, 5487, 0x8888, 3)
    check('Nincada evolves into Ninjask and Shedinja joins, using a Poké Ball',
          names == ['NINJASK', 'SHEDINJA'] and balls == 2 and candies == 0,
          'party %s, balls left %d, rare candies left %d' % (names, balls, candies))
    names, balls = run('nincada_no_ball', 'NINCADA', 19, 5487, 0x8888, 0)
    check('Without a Poké Ball, only Ninjask', names == ['NINJASK'], 'party %s' % names)

    items = item_numbers()
    exp = 100000   # (Rare Candy sets the Experience for the new level)
    for case, species, level, item, want, want_item in (
            ('kadabra_40', 'KADABRA', 39, None, 'ALAKAZAM', 0),
            ('kadabra_39', 'KADABRA', 38, None, 'KADABRA', 0),
            ('onix_coat', 'ONIX', 39, 'METAL_COAT', 'STEELIX', 0),
            ('onix_no_coat', 'ONIX', 39, None, 'ONIX', 0),
            ('onix_coat_39', 'ONIX', 38, 'METAL_COAT', 'ONIX', 'METAL_COAT'),
            ('clamperl_scale', 'CLAMPERL', 39, 'DEEP_SEA_SCALE', 'GOREBYSS', 0),
            ('slowpoke_rock_40', 'SLOWPOKE', 39, 'KINGS_ROCK', 'SLOWKING', 0),
            ('slowpoke_rock_37', 'SLOWPOKE', 36, 'KINGS_ROCK', 'SLOWPOKE', 'KINGS_ROCK'),
            ('slowpoke_37', 'SLOWPOKE', 36, None, 'SLOWBRO', 0)):
        names, (_, _, held) = run(case, species, level, exp, 0x8888, 0, items[item] if item else 0)
        want_held = items[want_item] if want_item else 0
        check('%s reaching level %d%s -> %s' % (species, level + 1, ' holding %s' % item if item else '', want),
              names == [want] and held == want_held, 'party %s, held item %d (want %d)' % (names, held, want_held))
    # moves learned on evolution (level EVOLUTION_MOVE): Silcoon -> Beautifly learns Gust
    move_nums = {name: k for k, name in enumerate(move_names())}
    names, _ = run('silcoon', 'SILCOON', 9, exp, 0x8888, 0)
    check('Silcoon evolving into Beautifly learns Gust', names == ['BEAUTIFLY'] and move_nums['GUST'] in moves,
          'party %s, moves %s' % (names, moves))

    # Eevee -> Sylveon (level 21 -> 22: Eevee learns nothing at 22)
    from battle_lab import Lab

    def eevee(happiness, known):
        def prep(p):
            mem = p.emu.memory(2)
            mem[p.L['wPartyMon1Happiness']] = happiness
            for k in range(4):
                mem[p.L['wPartyMon1Moves'] + k] = Lab.alloc(p, move_nums[known[k]]) if k < len(known) else 0
                mem[p.L['wPartyMon1PP'] + k] = 10 if k < len(known) else 0
        return prep
    names, _ = run('eevee_fairy', 'EEVEE', 21, exp, 0x8888, 0, prep=eevee(255, ['TACKLE', 'DISARMING_VOICE']))
    check('Eevee (friendship 255) knowing Disarming Voice -> Sylveon', names == ['SYLVEON'], 'party %s' % names)
    names, _ = run('eevee_no_fairy', 'EEVEE', 21, exp, 0x8888, 0, prep=eevee(255, ['TACKLE', 'QUICK_ATTACK']))
    check('Eevee (friendship 255) without a Fairy move -> Espeon/Umbreon', names in (['ESPEON'], ['UMBREON']),
          'party %s' % names)
    names, _ = run('eevee_low', 'EEVEE', 21, exp, 0x8888, 0, prep=eevee(70, ['TACKLE', 'DISARMING_VOICE']))
    check('Eevee (friendship 70) knowing Disarming Voice stays Eevee', names == ['EEVEE'], 'party %s' % names)

    # later generations' methods
    def knows(moves_):
        def prep(p):
            mem = p.emu.memory(2)
            for k in range(4):
                mem[p.L['wPartyMon1Moves'] + k] = Lab.alloc(p, move_nums[moves_[k]]) if k < len(moves_) else 0
                mem[p.L['wPartyMon1PP'] + k] = 10 if k < len(moves_) else 0
        return prep
    names, _ = run('aipom', 'AIPOM', 24, exp, 0x8888, 0, prep=knows(['TACKLE', 'DOUBLE_HIT']))
    check('Aipom knowing Double Hit -> Ambipom', names == ['AMBIPOM'], 'party %s' % names)
    names, _ = run('aipom_no', 'AIPOM', 24, exp, 0x8888, 0, prep=knows(['TACKLE']))
    check('Aipom without Double Hit stays Aipom', names == ['AIPOM'], 'party %s' % names)

    def with_remoraid(p):
        mem = p.emu.memory(2)
        size = p.L['wPartyMon2'] - p.L['wPartyMon1']
        sid = alloc_species(p, nums['REMORAID'])
        mem[p.L['wPartyCount']] = 2
        mem[p.L['wPartySpecies'] + 1] = sid
        mem[p.L['wPartySpecies'] + 2] = 0xff
        for k in range(size):
            mem[p.L['wPartyMon2'] + k] = int(mem[p.L['wPartyMon1'] + k])
        mem[p.L['wPartyMon2Species']] = sid
    names, _ = run('mantyke', 'MANTYKE', 21, exp, 0x8888, 0, prep=with_remoraid)
    check('Mantyke with a Remoraid in the party -> Mantine', names == ['MANTINE', 'REMORAID'], 'party %s' % names)
    names, _ = run('mantyke_alone', 'MANTYKE', 21, exp, 0x8888, 0)
    check('Mantyke alone stays Mantyke', names == ['MANTYKE'], 'party %s' % names)

    import teleport as tp

    def at_hour(hour):
        return lambda p: tp.set_hour(p, hour)
    names, (_, _, held) = run('sneasel_night', 'SNEASEL', 31, exp, 0x8888, 0, items['RAZOR_CLAW'], prep=at_hour(22))
    check('Sneasel holding a Razor Claw at night -> Weavile (item used up)', names == ['WEAVILE'] and held == 0,
          'party %s, held %d' % (names, held))
    names, (_, _, held) = run('sneasel_day', 'SNEASEL', 31, exp, 0x8888, 0, items['RAZOR_CLAW'], prep=at_hour(12))
    check('by day it stays Sneasel, keeping the claw', names == ['SNEASEL'] and held == items['RAZOR_CLAW'],
          'party %s, held %d' % (names, held))

    def uses(n):
        def prep(p):
            p.emu.memory(2)[p.L['wMoveUseCounts']] = n
        return prep
    names, _ = run('stantler_20', 'STANTLER', 31, exp, 0x8888, 0, prep=uses(20))
    check('Stantler after 20 uses of Psyshield Bash -> Wyrdeer', names == ['WYRDEER'], 'party %s' % names)
    names, _ = run('stantler_19', 'STANTLER', 31, exp, 0x8888, 0, prep=uses(19))
    check('after 19 it stays Stantler', names == ['STANTLER'], 'party %s' % names)
    return 0 if all(results) else 1


def move_names():
    out, seen = [], False
    for ln in open(os.path.join(ROOT, 'constants', 'move_constants.asm'), encoding='utf-8'):
        ln = ln.split(';')[0].strip()
        if ln.startswith('const_def'):
            if seen:
                break
            seen = True
        elif ln.startswith('const ') and seen:
            out.append(ln.split()[1])
    return out


if __name__ == '__main__':
    sys.exit(main())
