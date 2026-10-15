#!/usr/bin/env python3
"""
Roaming Pokémon test: puts Raikou (slot 1), Latias (slot 3) and Latios (slot 4, new) on
Route 29, walks in the grass meeting wild Pokémon (running away each time; the roamers are put
back on Route 29 after each battle) and checks:
  - each of them is met, as a roaming encounter (BATTLETYPE_ROAMING), at its level
  - none of them knows Roar
  - after a battle, Latias/Latios move on to a map of their Johto+Kanto table

Uses the Route 29 snapshot of evolution_test.py.

Usage: roamer_test.py ROM SYM OUT_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot, ROOT  # noqa: E402
from species_viewer import run_away, species_numbers  # noqa: E402
import evolution_test as et  # noqa: E402

ROAR = 46


def lati_maps():
    s = open(os.path.join(ROOT, 'data', 'wild', 'roammon_maps.asm'), encoding='utf-8').read()
    s = s[s.index('RoamMapsLati:'):]
    return set(re.findall(r'roam_map (\w+)', s))


def map_names():
    """(group, number) -> map constant"""
    out, group, num = {}, 0, 0
    for ln in open(os.path.join(ROOT, 'constants', 'map_constants.asm'), encoding='utf-8'):
        if re.match(r'\s*newgroup', ln):
            group += 1
            num = 0
        m = re.match(r'\s*map_const (\w+),', ln)
        if m:
            num += 1
            out[(group, num)] = m.group(1)
    return out


def battle_type_const():
    s = open(os.path.join(ROOT, 'constants', 'battle_constants.asm'), encoding='utf-8').read()
    return re.findall(r'const (BATTLETYPE_\w+)', s).index('BATTLETYPE_ROAMING')


def main():
    rom, sym, out = sys.argv[1:4]
    nums = species_numbers()
    names = map_names()
    roaming_type = battle_type_const()
    state = et.overworld_snapshot(rom, sym, out)
    p = Autopilot(rom, sym, out)
    p.step((), 2)
    p.emu.load_state(state)
    mem = p.emu.memory(2)
    roamers = {1: ('RAIKOU', 40), 3: ('LATIAS', 40), 4: ('LATIOS', 40)}
    ids = {slot: et.alloc_species(p, nums[sp]) for slot, (sp, _) in roamers.items()}

    def place():
        # the player's Pokémon: fast (running away always works) and sturdy (level 40 foes)
        for name, v in (('wPartyMon1MaxHP', 999), ('wPartyMon1HP', 999), ('wPartyMon1Speed', 999)):
            mem[p.L[name]], mem[p.L[name] + 1] = v >> 8, v & 0xff
        for slot, (sp, lv) in roamers.items():
            base = p.L['wRoamMon%d' % slot]
            mem[base], mem[base + 1] = ids[slot], lv
            mem[base + 2], mem[base + 3] = p.ram('wMapGroup'), p.ram('wMapNumber')

    met, results = {}, []
    moved = []
    place()
    for n in range(60):
        for _ in range(300):
            if p.in_battle():
                break
            p.walk('left' if p.pos()[0] > 46 else 'right')
            if not p.in_battle() and p.pos()[0] < 52:
                p.walk('right')
        p.wait_text('FIGHT')
        idx = p.species_index(p.ram('wEnemyMonSpecies'))
        name = next((k for k, v in nums.items() if v == idx), str(idx))
        if name in ('RAIKOU', 'LATIAS', 'LATIOS') and name not in met:
            moves = [p.move_index(p.ram('wEnemyMonMoves', k)) for k in range(4) if p.ram('wEnemyMonMoves', k)]
            met[name] = (p.ram('wBattleType'), p.ram('wEnemyMonLevel'), moves)
            p.shot('%02d_%s' % (n, name.lower()))
        run_away(p)
        if name in ('LATIAS', 'LATIOS'):
            slot = 3 if name == 'LATIAS' else 4
            moved.append((name, names.get((p.ram('wRoamMon%dMapGroup' % slot), p.ram('wRoamMon%dMapNumber' % slot)))))
        place()
        if len(met) == 3:
            break
    p.close()

    ok_all = True
    for name in ('RAIKOU', 'LATIAS', 'LATIOS'):
        if name not in met:
            print('FAIL  %s was not met' % name)
            ok_all = False
            continue
        btype, level, moves = met[name]
        ok = btype == roaming_type and level == 40 and ROAR not in moves and moves
        ok_all &= bool(ok)
        print('%s  %s met as a roaming Pokémon, level %d, moves %s, no Roar' % (
            'PASS' if ok else 'FAIL', name, level, moves))
    valid = lati_maps()
    ok = moved and all(m in valid for _, m in moved)
    ok_all &= bool(ok)
    print('%s  after battle Latias/Latios moved to %s' % ('PASS' if ok else 'FAIL', moved))
    return 0 if ok_all else 1


if __name__ == '__main__':
    sys.exit(main())
