#!/usr/bin/env python3
"""
Modern movesets for the trainers with hand-picked moves (TRAINERTYPE_MOVES and
TRAINERTYPE_ITEM_MOVES in data/trainers/parties.asm), keeping each trainer's choices where
they still work:

  - a move stays (in its slot) if the Pokémon, or what it evolved from, can learn it in the
    newest games that have it (the same games as its learnset, see new_pokemon.py): by
    level-up at or below its level, TM, move tutor or egg move
  - other moves (removed from the modern games, like Return, or not learnable any more) and
    empty slots get a level-up move of its line at its level that it doesn't know yet: an
    attack for an attack (the strongest), a status move for a status move (the newest), when
    possible; moves useless in single battles (Helping Hand, Guard Swap...) aren't picked

Smeargle (Sketch) and Ditto (Transform) keep their moves. Running it again changes nothing.

Usage: modern_trainer_moves.py POKEAPI_DIR
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import new_pokemon as npk  # noqa: E402

ROOT = npk.ROOT
PARTIES = os.path.join(ROOT, 'data', 'trainers', 'parties.asm')
KEEP_ALL = {'SMEARGLE', 'DITTO'}
# moves kept on these Pokémon even though the modern games don't give them (the user's choice)
KEEP_MOVES = {('PIDGEY', 'MUD_SLAP'), ('PIDGEOTTO', 'MUD_SLAP'), ('PIDGEOT', 'MUD_SLAP')}
# effects never picked as replacements: they fail or do little in a trainer's single battle
SKIP_EFFECTS = {'FAIL', 'SPLASH', 'GUARD_SWAP', 'POWER_SWAP', 'HEART_SWAP', 'REFLECT_TYPE',
                'POWER_TRICK', 'TRICK', 'SKETCH', 'TELEPORT', 'MIMIC', 'CONVERSION', 'CONVERSION2',
                'TRANSFORM', 'SOAK', 'PSYCHO_SHIFT', 'ACUPRESSURE', 'BIDE'}


def move_table():
    """constant -> (effect, power) from data/moves/moves.asm"""
    rows = [re.match(r'\tmove EFFECT_(\w+),\s*(\d+),', ln)
            for ln in open(os.path.join(ROOT, 'data', 'moves', 'moves.asm'), encoding='utf-8')]
    rows = [(m.group(1), int(m.group(2))) for m in rows if m]
    consts = []      # in move order (the comments in moves.asm aren't always the constant)
    for ln in open(os.path.join(ROOT, 'constants', 'move_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const (\w+)', ln)
        if m and m.group(1) != 'NO_MOVE':
            consts.append(m.group(1))
        if ln.startswith('DEF NUM_ATTACKS'):
            break
    assert len(rows) == len(consts), (len(rows), len(consts))
    return dict(zip(consts, rows))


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


class Movesets:
    def __init__(self, data):
        self.data = data
        self.const = npk.crystal_moves(data.moves)              # PokéAPI id -> constant
        self.ident = {c: m for m, c in self.const.items()}     # constant -> PokéAPI id
        self.table = move_table()

    def line(self, sid):
        """The Pokémon and what it evolved from."""
        while sid:
            yield sid
            pre = self.data.species[sid]['evolves_from_species_id']
            sid = int(pre) if pre else None

    def strength(self, m):
        eff, power = self.table[self.const[m]]
        if power == 1:
            power = 60                      # power set in battle
        return power * {'MULTI_HIT': 3, 'DOUBLE_HIT': 2, 'TRIPLE_KICK': 3}.get(eff, 1)

    def usable(self, m):
        return m in self.const and self.table[self.const[m]][0] not in SKIP_EFFECTS

    def legal(self, sid, level):
        """Moves the Pokémon (or what it evolved from) can know at this level in its modern
        games."""
        out = set()
        for s in self.line(sid):
            vg = self.data.learnset(s)[0]
            for x in self.data.learn[s][vg]:
                method, lv = x['pokemon_move_method_id'], int(x['level'] or 0)
                if method != '1' or lv <= level:
                    out.add(int(x['move_id']))
        return out

    def level_up(self, sid, level):
        """Level-up moves of the Pokémon's line at this level, newest first (its own first;
        moves learned on evolution count as the newest of their stage)."""
        for s in self.line(sid):
            _, lv, evo, _ = self.data.learnset(s)
            for m in (evo if s != sid or self.data.species[s]['evolves_from_species_id'] else []) + \
                    [m for l, m in sorted(lv, reverse=True) if l <= level]:
                yield m

    def is_status(self, m):
        return self.data.moves[m]['damage_class_id'] == '1'

    def modernize(self, sid, level, moves, species=None):
        legal = self.legal(sid, level)
        kept = [self.ident.get(c) if c != 'NO_MOVE' and (self.ident.get(c) in legal or (species, c) in KEEP_MOVES)
                else None for c in moves]
        chosen = [m for m in kept if m]
        out = []
        for slot, c in enumerate(moves):
            if kept[slot]:
                out.append(self.const[kept[slot]])
                continue
            old = self.ident.get(c)
            want_status = self.is_status(old) if old else None
            pick = None
            options = [m for m in dict.fromkeys(self.level_up(sid, level)) if m not in chosen and self.usable(m)]
            attacks = sorted((m for m in options if not self.is_status(m)), key=self.strength, reverse=True)
            status = [m for m in options if self.is_status(m)]
            for group in ((status + attacks) if want_status else (attacks + status)):
                pick = group
                break
            if pick:
                chosen.append(pick)
                out.append(self.const[pick])
            else:
                out.append('NO_MOVE')
        # moves first, empty slots last
        return [c for c in out if c != 'NO_MOVE'] + ['NO_MOVE'] * out.count('NO_MOVE')


def main():
    data = npk.Data(sys.argv[1])
    ms = Movesets(data)
    nums = species_numbers()
    lines = open(PARTIES, encoding='utf-8', newline='').read().split('\n')
    has_moves = has_item = False
    level = species = None
    changed = total = 0
    report = []
    trainer = None
    for i, ln in enumerate(lines):
        m = re.match(r'\tdb "([^"]*)@", (TRAINERTYPE_\w+)', ln)
        if m:
            trainer = m.group(1)
            has_moves = 'MOVES' in m.group(2)
            has_item = 'ITEM' in m.group(2)
            level = species = None
            continue
        if not has_moves:
            continue
        m = re.match(r'\tdb (\d+)$', ln)
        if m and species is None:
            level = int(m.group(1))
            continue
        m = re.match(r'\tdw (\w+)$', ln)
        if m and level is not None and species is None:
            species = m.group(1)
            continue
        m = re.match(r'\tdw (\w+), (\w+), (\w+), (\w+)$', ln)
        if m and species is not None:
            old = list(m.groups())
            total += 1
            new = old if species in KEEP_ALL else ms.modernize(nums[species], level, old, species)
            if new != old:
                changed += 1
                lines[i] = '\tdw ' + ', '.join(new)
                report.append('%-9s L%-3d %-10s %s -> %s' % (trainer, level, species,
                              '/'.join(c for c in old if c != 'NO_MOVE'), '/'.join(c for c in new if c != 'NO_MOVE')))
            level = species = None
    open(PARTIES, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('\n'.join(report))
    print('%d of %d hand-picked movesets changed' % (changed, total))


if __name__ == '__main__':
    main()
