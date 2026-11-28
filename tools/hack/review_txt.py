#!/usr/bin/env python3
"""
Writes the review sheets as plain text (hack): review/TRAINER_TEAMS.txt (bosses' teams,
moves and items, and every team with a Generation 3 swap), review/NEW_POKEMON.txt (the
Pokemon added after Deoxys and how to get each) and review/EVO_ITEM_BALLS.txt (where the
new evolution items are). Each starts with an ASCII art banner (ascii_art.py).

Usage: review_txt.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ascii_art  # noqa: E402
import guide  # noqa: E402
import trainer_teams as tt  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'review')
BOSS_ORDER = ['FALKNER', 'BUGSY', 'WHITNEY', 'MORTY', 'CHUCK', 'JASMINE', 'PRYCE', 'CLAIR', 'WILL', 'KOGA',
              'BRUNO', 'KAREN', 'CHAMPION', 'BROCK', 'MISTY', 'LT_SURGE', 'ERIKA', 'JANINE', 'SABRINA', 'BLAINE',
              'BLUE', 'RED', 'RIVAL1', 'RIVAL2', 'EXECUTIVEM', 'EXECUTIVEF']


def nice(c):
    return (c.replace('_', ' ').title().replace('Psychic M', 'Psychic').replace('U Turn', 'U-turn')
            .replace('Mr  Mime', 'Mr. Mime').replace('Farfetch D', "Farfetch'd"))


def write(name, text):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\r\n').write(text)


def trainer_teams():
    orig = {(p['cls'], p['idx']): p for p in tt.parse_parties(tt.read(tt.ORIGINAL))}
    new = tt.parse_parties(tt.read(tt.PARTIES))
    out = [ascii_art.banner('eevee', 'POKEMON PRISM ORIGINS: TRAINER TEAMS',
                            'Generation 3 swaps, and the bosses\' hand-picked moves and items'),
           'Made by tools/hack/trainer_teams.py. "(was X)" = a Generation 3 Pokemon swapped in for X;',
           '"@" = held item. Bosses list their moves (and the old moves when the Pokemon stayed).', '']

    def team(p, boss):
        o = orig[(p['cls'], p['idx'])]
        b = tt.badges_for(o)
        lines = ['%s (%s %d, %d badge%s)' % (p['name'].rstrip('@').replace('?', 'RIVAL').title(), nice(p['cls']),
                                            p['idx'], b, '' if b == 1 else 's')]
        for i, m in enumerate(p['mons']):
            om = o['mons'][i] if i < len(o['mons']) else None
            was = ' (was %s)' % nice(om['species']) if om and om['species'] != m['species'] else ''
            item = ' @%s' % nice(m['item']) if m['item'] and m['item'] != 'NO_ITEM' else ''
            lines.append('  L%-3d %s%s%s' % (m['level'], nice(m['species']), was, item))
            if boss and m['moves']:
                lines.append('       ' + ', '.join(nice(x) for x in m['moves'] if x != 'NO_MOVE'))
                if om and om['moves'] and not was:
                    lines.append('       (was ' + ', '.join(nice(x) for x in om['moves'] if x != 'NO_MOVE') + ')')
        return '\n'.join(lines) + '\n'
    bosses = sorted([p for p in new if p['cls'] in tt.BOSSES],
                    key=lambda p: (BOSS_ORDER.index(p['cls']) if p['cls'] in BOSS_ORDER else 99, p['idx']))
    out += ['BOSSES', '------', ''] + [team(p, True) for p in bosses]
    others = [p for p in new if p['cls'] not in tt.BOSSES and any(
        om['species'] != m['species'] for m, om in zip(p['mons'], orig[(p['cls'], p['idx'])]['mons']))]
    out += ['OTHER TRAINERS WITH A SWAP', '--------------------------', ''] + [team(p, False) for p in others]
    write('TRAINER_TEAMS.txt', '\n'.join(out))


def new_pokemon():
    rows = [ln.split() for ln in open(os.path.join(ROOT, 'tools', 'hack', 'data', 'added_species.txt'),
                                      encoding='utf-8') if ln[:1].isdigit()]
    evos = guide.evolutions(None)
    sources = dict(guide.VARIANT_SOURCES)
    babies = dict(guide.BABIES)
    out = [ascii_art.banner('sylveon', 'POKEMON PRISM ORIGINS: THE NEW POKEMON (#387-474)',
                            'Later family members of Gen 1-3 Pokemon, and the regional variants'),
           'Regional variants keep the original\'s name in the game (their own types, moves and looks).', '']
    for num, pid, const in rows:
        name = guide.VARIANT_NAMES.get(const, nice(const))
        if const in sources:
            how = sources[const]
        elif const in babies:
            how = 'Eggs of %s hatch into it' % babies[const]
        elif evos.get(const):
            how = '; '.join('%s: %s' % (nice(re.sub(r'(?<!^)(?=[A-Z])', '_', frm).upper()), text)
                            for text, frm in evos[const])
        else:
            how = '-'
        how = how.replace(guide.RUMOR, ' on its radio rumor day')
        out.append('#%s  %-30s %s' % (num, name.replace('Mime Jr', 'Mime Jr.'), how))
    write('NEW_POKEMON.txt', '\n'.join(out) + '\n')


def evo_item_balls():
    lines = open(os.path.join(ROOT, 'tools', 'hack', 'data', 'evo_item_balls.txt'), encoding='utf-8').read().splitlines()[1:]
    out = [ascii_art.banner('pokeball', 'POKEMON PRISM ORIGINS: EVOLUTION ITEM BALLS',
                            'One ball for each new evolution item (tools/hack/evo_item_balls.py)'),
           'Coordinates are steps (squares) from the top left of the route. The items are also sold:',
           'Goldenrod Dept. Store 2F (Oval Stone) and 4F (stones), Mahogany Mart (Razor Claw/Fang),',
           'Celadon Dept. Store 2F (trade items, Razor Claw/Fang, Reaper Cloth) and 4F (stones and',
           'the Legends/Galar items).', '']
    for n, l in enumerate(lines, 1):
        m = re.match(r'(\w+)\s+(\w+)\s+at \((\d+), (\d+)\)', l)
        out.append('%2d. %-16s %-14s step (%s, %s)' % (n, nice(m.group(2)), m.group(1).replace('Route', 'Route ').replace('South', ' South').replace('North', ' North').replace('CeladonGameCorner', 'Celadon Game Corner'),
                                                       m.group(3), m.group(4)))
    write('EVO_ITEM_BALLS.txt', '\n'.join(out) + '\n')


if __name__ == '__main__':
    trainer_teams()
    new_pokemon()
    evo_item_balls()
    print('wrote', ', '.join(sorted(os.listdir(OUT))))
