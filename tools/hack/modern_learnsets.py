#!/usr/bin/env python3
"""
Modern learnsets for the original 251 Pokémon (hack), from PokéAPI's data: the newest games
that have each Pokémon (Scarlet/Violet first, else Sword/Shield or Brilliant Diamond/Shining
Pearl). Uses the same rules as new_pokemon.py, which does this for the newer species:

  - level-up moves, and the moves learned on evolution (level EVOLUTION_MOVE)
  - egg moves, for the species eggs hatch into
  - TM/HM/move tutor compatibility: the moves it can learn in Generation 3 or later; for the
    Scarlet/Violet TMs (TM51 on) its newest TM list (npk.tmhm_for)

Evolutions are left as they are. Moves the game doesn't have are listed and left out (add
them to new_moves.py first). Pokémon that already match are left unchanged.

Usage: modern_learnsets.py POKEAPI_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import new_pokemon as npk  # noqa: E402

ROOT = npk.ROOT
REGIONS = [('kanto', 1, 151, '1'), ('johto', 152, 251, '2')]


def num_species():
    s = open(os.path.join(ROOT, 'constants', 'pokemon_constants.asm'), encoding='utf-8').read()
    s = s[:s.index('NUM_POKEMON')]
    return len(re.findall(r'^\s*const \w+', s, re.M))


def rewrite_evos(path, first, n, data, move_const, changed):
    lines = open(path, encoding='utf-8', newline='').read().split('\n')
    ptr = lines.index(next(l for l in lines if l.startswith('EvosAttacksPointers%s' % n)))
    end = lines.index('.IndirectEnd::', ptr)
    labels = [l.split()[1] for l in lines[ptr + 1:end]]
    assert len(labels) == len({*labels}), 'shared EvosAttacks blocks'
    species = {lab: first + k for k, lab in enumerate(labels)}
    out, i = lines[:end + 1], end + 1
    while i < len(lines):
        l = lines[i]
        out.append(l)
        i += 1
        lab = l[:-1] if l.endswith(':') else None
        if lab not in species:
            continue
        while lines[i] != '\tdb 0 ; no more evolutions':
            out.append(lines[i])
            i += 1
        out.append(lines[i])
        j = lines.index('\tdb 0 ; no more level-up moves', i)
        new = ''.join(npk.learnset_lines(data, species[lab], move_const)).rstrip('\n').split('\n')
        if lines[i + 1:j + 1] != new:
            changed.add(species[lab])
        out += new
        i = j + 1
    open(path, 'w', encoding='utf-8', newline='').write('\n'.join(out))
    return labels


def rewrite_eggs(path, first, n, labels, data, move_const, last):
    s = open(path, encoding='utf-8', newline='').read()
    head = s[:s.index('EggMovePointers%s' % n)]
    ptr_label = re.search(r'^(EggMovePointers%s:+)' % n, s, re.M).group(1)
    ptrs, lists = [], []
    for k, lab in enumerate(labels):
        sid = first + k
        eggs = npk.egg_move_consts(data, sid, move_const, last)
        name = lab.replace('EvosAttacks', 'EggMoves')
        if eggs:
            ptrs.append('\tdw %s\n' % name)
            lists.append('%s:\n' % name + ''.join('\tdw %s\n' % c for c in eggs) + '\tdw -1 ; end\n\n')
        else:
            ptrs.append('\tdw NoEggMoves%s\n' % n)
    text = (head + ptr_label + '\n' + ''.join(ptrs) + '.IndirectEnd::\n\n' + ''.join(lists)
            + 'NoEggMoves%s:\n\tdw -1 ; end\n' % n)
    old = s
    open(path, 'w', encoding='utf-8', newline='').write(text)
    return old != text


def rewrite_tmhm(data, mv, tms, changed):
    files = re.findall(r'INCLUDE "(data/pokemon/base_stats/\w+\.asm)"',
                       open(os.path.join(ROOT, 'data', 'pokemon', 'base_stats.asm'), encoding='utf-8').read())
    for sid in range(1, 252):
        p = os.path.join(ROOT, files[sid - 1])
        s = open(p, encoding='utf-8', newline='').read()
        tmhm = npk.tmhm_for(data, sid, mv, tms, npk.sv_tm_moves())
        new = re.sub(r'\ttmhm [^\n]*', lambda _: '\ttmhm ' + ', '.join(tmhm), s, count=1)
        if new != s:
            changed.add(sid)
            open(p, 'w', encoding='utf-8', newline='').write(new)


def main():
    data = npk.Data(sys.argv[1])
    mv = npk.crystal_moves(data.moves)
    tms = npk.tm_moves()
    last = num_species()
    missing = set()

    def move_const(m):
        if m not in mv:
            missing.add(data.moves[m]['identifier'])
            return None
        return mv[m]

    learn_changed, tm_changed = set(), set()
    for region, first, _, n in REGIONS:
        labels = rewrite_evos(os.path.join(ROOT, 'data', 'pokemon', 'evos_attacks_%s.asm' % region),
                              first, n, data, move_const, learn_changed)
        rewrite_eggs(os.path.join(ROOT, 'data', 'pokemon', 'egg_moves_%s.asm' % region),
                     first, n, labels, data, move_const, last)
    rewrite_tmhm(data, mv, tms, tm_changed)
    print('level-up moves changed for %d of 251 Pokémon, TM/HM lists for %d'
          % (len(learn_changed), len(tm_changed)))
    if missing:
        print('moves not in the game yet (left out): %s' % ', '.join(sorted(missing)))


if __name__ == '__main__':
    main()
