#!/usr/bin/env python3
"""
Species viewer: shows new Pokémon in real battles.

Temporarily puts up to 21 species in Route 29's grass (data/wild/johto_grass.asm), builds
the ROM, plays to the grass with the autopilot and meets wild Pokémon (running away each
time), saving a screenshot of each battle. Restores the wild data and rebuilds afterwards.

Usage: species_viewer.py OUT_DIR ENCOUNTERS SPECIES [SPECIES ...]   (species constants)
"""
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot, ROOT  # noqa: E402
import route_starter as rs  # noqa: E402

WILD = os.path.join(ROOT, 'data', 'wild', 'johto_grass.asm')


def build():
    env = 'source /d/AI/tools/env_crystal.sh && cd "%s" && make -j6 crystal CC=gcc' % ROOT.replace('\\', '/')
    r = subprocess.run(['bash', '-lc', env], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('build failed')


def species_numbers():
    nums, v = {}, None
    for ln in open(os.path.join(ROOT, 'constants', 'pokemon_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const_def\s*(\d*)', ln)
        if m and v is None:
            v = int(m.group(1) or 0)
            continue
        m = re.match(r'\s*const (\w+)', ln)
        if m and v is not None:
            nums[m.group(1)] = v
            v += 1
        if 'NUM_POKEMON' in ln:
            break
    return nums


def run_away(p):
    p.wait_text('FIGHT')
    p.step((), 20)
    p.step(('down',), 4)
    p.step((), 8)
    p.step(('right',), 4)
    p.step((), 8)
    p.step(('a',), 4)
    p.wait_until(lambda: not p.in_battle(), 1500, 'b', 'end of battle')
    p.step((), 60)


def main():
    out, count, species = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
    nums = species_numbers()
    slots = (species * 21)[:21]
    original = open(WILD, encoding='utf-8', newline='').read()
    a = original.index('\tdef_grass_wildmons ROUTE_29\n')
    b = original.index('\tend_grass_wildmons\n', a)
    block = '\tdef_grass_wildmons ROUTE_29\n\tdb 30 percent, 30 percent, 30 percent ; (species_viewer test)\n'
    for t, name in enumerate(('morn', 'day', 'nite')):
        block += '\t; %s\n' % name + ''.join('\tdbw 4, %s\n' % s for s in slots[t * 7:t * 7 + 7])
    seen = []
    try:
        open(WILD, 'w', encoding='utf-8', newline='').write(original[:a] + block + original[b:])
        build()
        rom = os.path.join(ROOT, 'pokemon_prism.gbc')
        shutil.copy(rom, os.path.join(out, 'viewer.gbc')) if os.path.isdir(out) else None
        p = Autopilot(rom, os.path.join(ROOT, 'pokemon_prism.sym'), out)
        try:
            rs.play_to_first_battle(p, lambda *x: None)
            for n in range(count):
                if n:
                    for _ in range(200):
                        if p.in_battle():
                            break
                        p.walk('left' if p.pos()[0] > 46 else 'right')
                        if not p.in_battle() and p.pos()[0] < 52:
                            p.walk('right')
                    p.wait_text('FIGHT')
                idx = p.species_index(p.ram('wEnemyMonSpecies'))
                name = next((k for k, v in nums.items() if v == idx), str(idx))
                seen.append(name)
                p.shot('%02d_%s' % (n, name.lower()))
                run_away(p)
        finally:
            p.close()
    finally:
        open(WILD, 'w', encoding='utf-8', newline='').write(original)
        build()
    wrong = [s for s in seen if s not in species]
    print('met: %s' % ', '.join(seen))
    print('%s  all wild Pokémon were from the test list' % ('PASS' if not wrong else 'FAIL %s' % wrong))
    return 1 if wrong else 0


if __name__ == '__main__':
    sys.exit(main())
