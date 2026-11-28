#!/usr/bin/env python3
"""
Rewrites the moves of the Pokémon added after Deoxys (tools/hack/data/added_species.txt):
level-up moves (data/pokemon/evos_attacks_hoenn.asm, evolutions kept), TM/HM lists
(data/pokemon/base_stats/*.asm) and egg moves (data/pokemon/egg_moves_hoenn.asm), from
PokéAPI the same way new_pokemon.py does. Run it after adding moves to the game, so moves
that were missing when a Pokémon was added get into its learnsets (hack).

Usage: relearn_added.py POKEAPI_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import new_pokemon as npk  # noqa: E402

ROOT = npk.ROOT
REGIONAL_CHILD = (('perrserker', 10161), ('sirfetchd', 10166), ('mr-rime', 10168), ('cursola', 10173),
                  ('obstagoon', 10175), ('clodsire', 10253), ('sneasler', 10235), ('overqwil', 10234))


def load(p):
    raw = open(p, encoding='utf-8', newline='').read()
    return raw.replace('\r\n', '\n'), '\r\n' if '\r\n' in raw else '\n'


def main():
    d = sys.argv[1]
    data = npk.Data(d)
    added = [(int(a), int(b), c) for a, b, c in (ln.split() for ln in open(
        os.path.join(ROOT, 'tools', 'hack', 'data', 'added_species.txt'), encoding='utf-8') if ln[:1].isdigit())]
    for _, pid, _ in added:
        if pid > 10000:
            data.add_form(pid)
    ids = {pid for _, pid, _ in added}
    for ident, form in REGIONAL_CHILD:
        sid = next(k for k, r in data.species.items() if r['identifier'] == ident)
        if sid in ids:
            data.species[sid]['evolves_from_species_id'] = str(form)
    mv = npk.crystal_moves(data.moves)
    tms, svtms = npk.tm_moves(), npk.sv_tm_moves()
    missing = set()

    def move_const(m):
        if m not in mv:
            missing.add(data.moves[m]['identifier'])
            return None
        return mv[m]

    evp = os.path.join(ROOT, 'data', 'pokemon', 'evos_attacks_hoenn.asm')
    egp = os.path.join(ROOT, 'data', 'pokemon', 'egg_moves_hoenn.asm')
    evos, enl = load(evp)
    eggs, gnl = load(egp)
    last = max(ids)
    changed = 0
    for _, pid, const in added:
        label = npk.camel(const.lower())
        # level-up moves (after the evolutions)
        m = re.search(r'^%sEvosAttacks:\n(.*?\tdb 0 ; no more evolutions\n)(.*?\tdb 0 ; no more level-up moves\n)'
                      % label, evos, re.S | re.M)
        assert m, label
        new = ''.join(npk.learnset_lines(data, pid, move_const))
        if new != m.group(2):
            evos = evos[:m.start(2)] + new + evos[m.end(2):]
            changed += 1
        # TM/HM list
        bp = os.path.join(ROOT, 'data', 'pokemon', 'base_stats', const.lower() + '.asm')
        bs, bnl = load(bp)
        tmhm = npk.tmhm_for(data, pid, mv, tms, svtms)
        bs2 = re.sub(r'^\ttmhm [^\n]*', '\ttmhm ' + ', '.join(tmhm), bs, count=1, flags=re.M)
        if bs2 != bs:
            open(bp, 'w', encoding='utf-8', newline='').write(bs2.replace('\n', bnl))
        # egg moves
        egg = npk.egg_move_consts(data, pid, move_const, last)
        m = re.search(r'^%sEggMoves:\n(.*?\tdw -1 ; end\n)' % label, eggs, re.S | re.M)
        if m and egg:
            eggs = eggs[:m.start(1)] + ''.join('\tdw %s\n' % c for c in egg) + '\tdw -1 ; end\n' + eggs[m.end(1):]
    open(evp, 'w', encoding='utf-8', newline='').write(evos.replace('\n', enl))
    open(egp, 'w', encoding='utf-8', newline='').write(eggs.replace('\n', gnl))
    print('%d level-up lists changed' % changed)
    if missing:
        print('still missing:', ', '.join(sorted(missing)))


if __name__ == '__main__':
    main()
