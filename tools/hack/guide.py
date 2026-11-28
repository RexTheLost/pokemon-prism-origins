#!/usr/bin/env python3
"""
Writes NEW_POKEMON_AND_ITEMS.txt: where to find the Pokémon added by the hack (Gen 3, #252-386)
and the new items, by location and time of day - read from the game's own data (wild tables,
fishing groups, legendary scripts, evolutions, marts), so it stays right when they change.

  guide.py            (from the repository root)
"""
import os
import re
import textwrap
from collections import defaultdict

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'NEW_POKEMON_AND_ITEMS.txt')
FIRST_NEW, LAST_NEW = 'TREECKO', 'WOOPER_PALDEA'
# babies hatched from the eggs of their evolved forms (data/pokemon/first_stages.asm)
BABIES = [('BUDEW', 'Roselia/Roserade'), ('CHINGLING', 'Chimecho'), ('BONSLY', 'Sudowoodo'),
          ('MIME_JR', 'Mr. Mime'), ('HAPPINY', 'Chansey/Blissey'), ('MUNCHLAX', 'Snorlax'), ('MANTYKE', 'Mantine')]
RUMOR = ' on its radio rumor day (Prof. Oak\'s Pokémon Talk tells which one swarms today)'
# where the regional variants come from (maps/*, engine/events/rumors.asm, engine/events/nap.asm)
VARIANT_SOURCES = [
    ('RATTATA_ALOLA', 'Swarms Route 32 at night' + RUMOR),
    ('SANDSHREW_ALOLA', 'Swarms Ice Path B1F' + RUMOR),
    ('VULPIX_ALOLA', 'Goldenrod Game Corner prize (1000 coins)'),
    ('DIGLETT_ALOLA', "Swarms Diglett's Cave" + RUMOR),
    ('MEOWTH_ALOLA', 'Goldenrod Dept. Store 6F: trade a Meowth'),
    ('GEODUDE_ALOLA', 'Swarms Route 46' + RUMOR),
    ('GRIMER_ALOLA', 'An Egg sometimes found after a nap in Kanto'),
    ('RAICHU_ALOLA', 'Vermilion City beach: a swimmer gives it after you beat Lt. Surge'),
    ('EXEGGUTOR_ALOLA', 'Cianwood City: an old man gives it (the house of the LUGIA story)'),
    ('MAROWAK_ALOLA', 'Lavender Town: a gift in the house next to the Name Rater'),
    ('MEOWTH_GALAR', 'Vermilion Port: a sailor trades it for a Meowth'),
    ('PONYTA_GALAR', 'Swarms Route 38' + RUMOR),
    ('SLOWPOKE_GALAR', 'An Egg sometimes found after a nap in Johto'),
    ('FARFETCHD_GALAR', "Azalea Town: trade a Farfetch'd"),
    ('WEEZING_GALAR', 'Celadon Mansion 1F: a scientist gives it after the Elite Four'),
    ('MR_MIME_GALAR', "Saffron City, Mr. Psychic's house: trade a Mr. Mime"),
    ('CORSOLA_GALAR', 'Swarms Route 34 (surfing)' + RUMOR),
    ('ZIGZAGOON_GALAR', 'Swarms Route 30' + RUMOR),
    ('ARTICUNO_GALAR', 'After the Elite Four: Ice Path B3F (once; back after each Elite Four win until caught)'),
    ('ZAPDOS_GALAR', 'After the Elite Four: Route 10 North (once; back after each Elite Four win until caught)'),
    ('MOLTRES_GALAR', 'After the Elite Four: outside Mt. Silver (once; back after each Elite Four win until caught)'),
    ('GROWLITHE_HISUI', 'Celadon Game Corner prize (3333 coins)'),
    ('VOLTORB_HISUI', 'Swarms Route 10 North' + RUMOR),
    ('TYPHLOSION_HISUI', 'Burned Tower 1F (Ecruteak): a sage gives it after the Elite Four'),
    ('QWILFISH_HISUI', 'Fishing on Route 32' + RUMOR),
    ('SNEASEL_HISUI', 'An Egg sometimes found after a nap in Kanto'),
    ('TAUROS_PALDEA_COMBAT', 'Swarms Route 39' + RUMOR),
    ('TAUROS_PALDEA_BLAZE', 'Moomoo Farm (Route 39): a gift after Miltank gets well'),
    ('TAUROS_PALDEA_AQUA', 'Route 39: trade a Tauros'),
    ('WOOPER_PALDEA', 'Swarms Union Cave 1F' + RUMOR),
]
VARIANT_NAMES = {}
for _c, _r in (('_ALOLA', 'Alolan '), ('_GALAR', 'Galarian '), ('_HISUI', 'Hisuian '), ('_PALDEA_', 'Paldean '),
               ('_PALDEA', 'Paldean ')):
    for _sp, _ in VARIANT_SOURCES:
        if _c in _sp and _sp not in VARIANT_NAMES:
            _base, _, _breed = _sp.partition(_c)
            VARIANT_NAMES[_sp] = _r + _base.replace('_', ' ').title().replace('Farfetchd', "Farfetch'd").replace(
                'Mr Mime', 'Mr. Mime') + (' (%s Breed)' % _breed.title() if _breed else '')
GRASS_SLOTS = [30, 30, 20, 10, 5, 4, 1]
WATER_SLOTS = [60, 30, 10]
TIMES = ['Morning', 'Day', 'Night']


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def species_list():
    names = re.findall(r'^\s*const (\w+)', read('constants', 'pokemon_constants.asm'), re.M)
    return names[names.index(FIRST_NEW):names.index(LAST_NEW) + 1]


def pretty(const):
    special = {'NIDORAN_F': 'Nidoran♀', 'NIDORAN_M': 'Nidoran♂', 'MR__MIME': 'Mr. Mime', 'HO_OH': 'Ho-Oh',
               'FARFETCH_D': "Farfetch'd", 'PORYGON2': 'Porygon2'}
    return special.get(const, const.replace('_', ' ').title())


def place(const):
    s = const.replace('_', ' ').title()
    s = re.sub(r'\b(\d+)F\b', r'\1F', s)
    s = re.sub(r'\bB(\d+)F\b', r'B\1F', s)
    for a, b in ((' Of ', ' of '), ('Mt ', 'Mt. '), ('Pokecenter', 'Pokémon Center'), ('Ss ', 'S.S. '),
                 ('Dragons Den', "Dragon's Den"), ('Whirl Island ', 'Whirl Islands '), ('Mount Moon', 'Mt. Moon')):
        s = s.replace(a, b)
    s = re.sub(r'\b(Nw|Ne|Sw|Se)\b', lambda m: m.group(1).upper(), s)
    return re.sub(r'\b(\d+)f\b', r'\1F', s)


def map_labels():
    """map constant -> (label, fish group, tileset)"""
    consts = dict(re.findall(r'map_attributes (\w+), (\w+),', read('data', 'maps', 'attributes.asm')))
    out = {}
    for label, ts, fish in re.findall(r'map (\w+), TILESET_(\w+), \w+, \w+, \w+, \w+, \w+, FISHGROUP_(\w+)',
                                      read('data', 'maps', 'maps.asm')):
        out[consts[label]] = (label, fish, ts)
    return out


def has_water(label, ts):
    """does the map have water tiles (so it can be fished / surfed)?"""
    try:
        coll = re.findall(r'tilecoll (\w+), (\w+), (\w+), (\w+)', read('data', 'tilesets', ts.lower() + '_collision.asm'))
        blocks = read('data', 'maps', 'blocks.asm')
        m = re.search(r'%s_Blocks:\n(?:\w+_Blocks:\n)*\tINCBIN "([^"]+)"' % label, blocks)
        blk = open(os.path.join(ROOT, m.group(1)), 'rb').read()
    except (OSError, AttributeError):
        return False
    return any('WATER' in c for b in set(blk) if b < len(coll) for c in coll[b])


# --- wild Pokémon ------------------------------------------------------------------------

def wild(new):
    """map constant -> [(method, times, species, chance %, (min, max level))]"""
    found = defaultdict(list)
    for region in ('johto', 'kanto'):
        s = read('data', 'wild', region + '_grass.asm')
        for m in re.finditer(r'def_grass_wildmons (\w+)\n(.*?)(?=def_grass_wildmons|\Z)', s, re.S):
            mons = re.findall(r'dbw (\d+), (\w+)', m.group(2))[:21]
            table = defaultdict(lambda: [0, 99, 0, set()])
            for k, (lv, sp) in enumerate(mons):
                if sp in new:
                    e = table[(sp, k // 7)]
                    e[0] += GRASS_SLOTS[k % 7]
                    e[1], e[2] = min(e[1], int(lv)), max(e[2], int(lv))
            by_species = defaultdict(dict)
            for (sp, t), e in table.items():
                by_species[sp][t] = e
            for sp, ts in by_species.items():
                # group times with the same chance
                groups = defaultdict(list)
                for t, e in sorted(ts.items()):
                    groups[e[0]].append(t)
                for chance, tl in groups.items():
                    lo = min(ts[t][1] for t in tl)
                    hi = max(ts[t][2] for t in tl)
                    found[m.group(1)].append(('Walking in grass / cave', tl, sp, chance, (lo, hi)))
        s = read('data', 'wild', region + '_water.asm')
        for m in re.finditer(r'def_water_wildmons (\w+)\n(.*?)(?=def_water_wildmons|\Z)', s, re.S):
            mons = re.findall(r'dbw (\d+), (\w+)', m.group(2))[:3]
            agg = defaultdict(lambda: [0, 99, 0])
            for k, (lv, sp) in enumerate(mons):
                if sp in new:
                    e = agg[sp]
                    e[0] += WATER_SLOTS[k]
                    e[1], e[2] = min(e[1], int(lv)), max(e[2], int(lv))
            for sp, e in agg.items():
                found[m.group(1)].append(('Surfing', [0, 1, 2], sp, e[0], (e[1], e[2])))
    return found


def fishing(new):
    """fish group -> [(rod, species, chance %, level)]"""
    s = read('data', 'wild', 'fish.asm')
    order = re.findall(r'fishgroup [^,]+, \.(\w+)_Old,', s)
    consts = re.findall(r'^\s*const FISHGROUP_(\w+)', read('constants', 'map_data_constants.asm'), re.M)
    consts = [c for c in consts if c != 'NONE']
    out = defaultdict(list)
    for name, const in zip(order, consts):
        for rod in ('Old', 'Good', 'Super'):
            m = re.search(r'\.%s_%s:\n((?:\s*dbbw [^\n]*\n)+)' % (name, rod), s)
            if not m:
                continue
            prev = 0
            for pct, plus, lv, sp in re.findall(r'dbbw\s+(\d+) percent( \+ 1)?,\s*(\d+), (\w+)', m.group(1)):
                cum = int(pct)
                if sp in new:
                    out[const].append(('%s Rod' % rod, sp, cum - prev, int(lv)))
                prev = cum
    return out


def legendaries():
    out = []
    for f in sorted(os.listdir(os.path.join(ROOT, 'maps'))):
        if not f.endswith('.asm'):
            continue
        s = read('maps', f)
        for sp, lv in re.findall(r'loadwildmon (\w+), (\d+)', s):
            out.append((f[:-4], sp, int(lv), s))
    return out


def evolutions(new):
    """species -> [(method text, into)] for the new Pokémon's evolutions"""
    s = ''.join(read('data', 'pokemon', 'evos_attacks_%s.asm' % r) for r in ('kanto', 'johto', 'hoenn'))
    out = defaultdict(list)
    for name, body in re.findall(r'^(\w+)EvosAttacks:\n(.*?)\tdb 0 ; no more evolutions', s, re.S | re.M):
        for line in body.strip().split('\n'):
            line = line.split(';')[0].strip()
            if not line or not line.startswith('db'):
                continue
            parts = [x.strip() for x in line.split(None, 1)[1].split(',')]
            kind, args, into = parts[0], parts[1:-1], parts[-1]
            if kind == 'EVOLVE_LEVEL':
                text = 'level %s' % args[0]
            elif kind == 'EVOLVE_ITEM':
                text = 'use a %s' % pretty(args[0])
            elif kind == 'EVOLVE_TRADE':
                text = 'level 40 or trade' + (' (holding %s, used up)' % pretty(args[0]) if args[0] != '-1' else '')
            elif kind == 'EVOLVE_HAPPINESS':
                text = 'high friendship' + {'TR_ANYTIME': '', 'TR_MORNDAY': ' (day)', 'TR_NITE': ' (night)',
                                           'TR_FAIRY_MOVE': ', knowing a Fairy-type move'}.get(args[0], '')
            elif kind == 'EVOLVE_PERSONALITY':
                text = 'level %s (depends on the Pokémon)' % args[0]
            elif kind == 'EVOLVE_STAT':
                text = 'level %s (depends on Attack/Defense)' % args[0]
            elif kind == 'EVOLVE_ITEM_GENDER':
                text = 'use a %s (%s only)' % (pretty(args[0]), 'male' if args[1] == '0' else 'female')
            elif kind == 'EVOLVE_MOVE':
                text = 'level up knowing %s' % pretty(args[0])
            elif kind == 'EVOLVE_HOLD':
                text = 'level up holding a %s%s' % (pretty(args[0]), {'TR_MORNDAY': ' by day', 'TR_NITE': ' at night'}.get(args[1], ''))
            elif kind == 'EVOLVE_PARTY':
                text = 'level up with %s in the party' % pretty(args[0])
            elif kind == 'EVOLVE_LEVEL_TIME':
                text = 'level %s%s' % (args[0], {'TR_MORNDAY': ' by day', 'TR_NITE': ' at night'}.get(args[1], ''))
            elif kind == 'EVOLVE_CRITS':
                text = '%s critical hits in one battle' % args[0]
            elif kind == 'EVOLVE_MOVE_USES':
                text = 'level up after using %s 20 times' % pretty(args[0])
            else:
                text = '%s %s' % (kind.replace('EVOLVE_', '').lower(), ' '.join(args))
            out[into].append((text, name))
    return out


# --- items ----------------------------------------------------------------------------------

ITEM_USES = {
    'SLEEPING_BAG': 'Nap on the spot on a route or in a cave (used up); let a Pokémon keep watch! Mom also gives 3 with the Wooden Sword.',
    'DEEP_SEA_TOOTH': 'Clamperl evolves into Huntail holding it (level 40 or trade).',
    'DEEP_SEA_SCALE': 'Clamperl evolves into Gorebyss holding it (level 40 or trade).',
    'PRISM_SCALE': 'Feebas evolves into Milotic holding it (level 40 or trade).',
    'SEA_INCENSE': 'Breed Marill/Azumarill holding it to get an Azurill egg.',
    'LAX_INCENSE': 'Breed Wobbuffet holding it to get a Wynaut egg.',
    'FAIRY_FEATHER': 'Held: powers up Fairy-type moves by 10% (like Charcoal for Fire).',
    'WOODEN_SWORD': 'Key item: cuts the tall grass in front of you (no badge or Pokémon needed). Register it to SELECT.',
}
MART_PLACES = {
    'MartGoldenrod2F2': 'Goldenrod Dept. Store 2F (right-hand clerk)',
    'MartOlivine': 'Olivine Poké Mart',
    'MartMahogany2': 'Mahogany Poké Mart (after Team Rocket is driven out)',
}


def items():
    consts = re.findall(r'^\s*const (\w+)\s*; \w+ \(hack\)', read('constants', 'item_constants.asm'), re.M)
    prices = {}
    attrs = read('data', 'items', 'attributes.asm')
    for name, price in re.findall(r'; (\w+)[^\n]*\n\titem_attribute (\$?\w+),', attrs):
        prices[name] = int(price[1:], 16) if price.startswith('$') else int(price)
    sold = defaultdict(list)
    for mart, body in re.findall(r'^(Mart\w+):\n(.*?)\tdb -1', read('data', 'items', 'marts.asm'), re.S | re.M):
        for it in re.findall(r'db (\w+)', body):
            if it in consts:
                sold[it].append(MART_PLACES.get(mart, mart))
    return consts, prices, sold


# --- output ---------------------------------------------------------------------------------

def times_text(tl):
    return 'any time' if len(tl) == 3 else ' & '.join(TIMES[t] for t in tl)


def to_text(lines):
    """the Markdown-style lines as plain text: underlined capital headings, tables as aligned
    columns, no ** or ` marks"""
    out, table = [], []

    def flush():
        if not table:
            return
        rows = [r for k, r in enumerate(table) if k != 1]          # (no |---| line)
        widths = [max(len(r[c]) for r in rows) for c in range(len(rows[0]))]
        for k, r in enumerate(rows):
            out.append('  '.join(cell.ljust(w) for cell, w in zip(r, widths)).rstrip())
            if k == 0:
                out.append('  '.join('-' * w for w in widths))
        table.clear()

    for ln in lines:
        ln = ln.replace('**', '').replace('`', '')
        if ln.startswith('|'):
            table.append([c.strip() for c in ln.strip('|').split('|')])
            continue
        flush()
        if ln.startswith('### '):
            out += [ln[4:], '~' * len(ln[4:])]
        elif ln.startswith('## '):
            out += [ln[3:].upper(), '-' * len(ln[3:])]
        elif ln.startswith('# '):
            out += [ln[2:].upper(), '=' * len(ln[2:])]
        else:
            indent = ' ' * (len(ln) - len(ln.lstrip()) + (4 if ln.startswith('    ') else 0))
            out += textwrap.wrap(ln, 90, subsequent_indent=indent) or ['']
    flush()
    return out


def sv_tm_section():
    """Scarlet/Violet TMs (tools/hack/sv_tms.py, sv_tm_balls.py, the Game Corner maps), as plain text."""
    def rd(*p):
        return open(os.path.join(ROOT, *p), encoding='utf-8').read()
    nums = rd('tools', 'hack', 'data', 'sv_tm_numbers.txt').splitlines()[1:]
    found = {}
    for l in rd('tools', 'hack', 'data', 'sv_tm_balls.txt').splitlines()[1:]:
        m = re.match(r'Route(\d+)\s+TM(\d+)', l)
        if m:
            found[int(m.group(2))] = 'Route %s' % m.group(1)
    consts = re.findall(r'^\s*add_(?:tm|svtm|hm)\s+(\w+)', rd('constants', 'item_constants.asm'), re.M)
    tmnum = {c: i + 1 for i, c in enumerate(consts)}
    for f, where in (('GoldenrodGameCorner', 'Goldenrod Game Corner'), ('CeladonGameCornerPrizeRoom', 'Celadon Game Corner')):
        for m in re.finditer(r'checkcoins (\d+)\n.*?\n\tloadmem wCurTMNum, (\w+)_TMNUM', rd('maps', f + '.asm'), re.S):
            found[tmnum[m.group(2)]] = '%s (%s coins)' % (where, m.group(1))
    out = ['', '', 'SCARLET/VIOLET TMs', '------------------',
           "Crystal's TM01-TM50 and HM01-HM07 are unchanged. The Scarlet/Violet TMs Crystal didn't have are",
           "TM51-TM242, in Scarlet/Violet's order (Tera Blast and the three Pledges are left out). They are",
           "used up when taught and stack up to 99, like Crystal's TMs. Who can learn them follows Scarlet/",
           "Violet's TM lists (Sword/Shield's, then Ultra Sun/Moon's, for Pokémon not in Scarlet/Violet).", '',
           'Where to get them:',
           '- TM shops: Goldenrod Dept. Store 5F and Celadon Dept. Store 3F (the TM clerk: "NEWEST TMs").',
           '  Every badge adds a set of 12; "Set" below is the number of badges needed.',
           '- Lying on the routes: two TM balls on almost every route (listed below).',
           '- Game Corner prizes: 6 at Goldenrod, 6 at Celadon (TM vendor: "NEW TMs 1" and "NEW TMs 2").',
           '- A beaten wild Pokémon sometimes (1 in 20) leaves a TM it can learn.',
           '- Napping: each hour of a nap has a 1 in 50 chance to turn up a TM.', '',
           'TM     SV TM  Move                Set  Price   Also found',
           '-----  -----  ------------------  ---  ------  ---------------------------']
    for l in nums:
        m = re.match(r'TM(\d+) (.+) \(SV TM(\d+)\) set (\d+) (\d+)', l)
        t = int(m.group(1))
        out.append(('TM%-3d  %-5s  %-18s  %3s  ¥%-5s  %s' % (t, m.group(3), m.group(2), m.group(4), m.group(5),
                                                         found.get(t, ''))).rstrip())
    return out + ['']


def main():
    new = species_list()
    maps = map_labels()
    found = wild(new)
    fish = fishing(new)
    evos = evolutions(new)
    lines = ['# Pokémon Prism: where to find the new Pokémon and items', '',
             'Generated from the game data by `tools/hack/guide.py`.', '',
             '**Times of day** (the game clock): Morning 4:00-9:59, Day 10:00-17:59, Night 18:00-3:59. '
             'You can change the time by taking a nap on a bench, bed or sofa.', '',
             'Chances are per encounter (for grass: at that time of day).', '']
    obtainable = set()
    # wild, by location (in the order of the wild tables: Johto, then Kanto)
    lines += ['## Wild Pokémon by location', '']
    fish_by_map = defaultdict(list)
    for const, (label, fg, ts) in maps.items():
        if fish.get(fg) and has_water(label, ts) and not label.endswith('Beta'):  # (unused maps)
            fish_by_map[const] = fish[fg]
    seen = []
    for const in list(found) + [c for c in fish_by_map if c not in found]:
        if const not in seen:
            seen.append(const)
    for const in seen:
        rows = []
        for method, tl, sp, chance, (lo, hi) in found.get(const, []):
            lv = 'Lv %d' % lo if lo == hi else 'Lv %d-%d' % (lo, hi)
            rows.append((method, times_text(tl), pretty(sp), '%d%%' % chance, lv))
            obtainable.add(sp)
        for rod, sp, chance, lv in fish_by_map.get(const, []):
            rows.append(('Fishing (%s)' % rod, 'any time', pretty(sp), '%d%%' % chance, 'Lv %d' % lv))
            obtainable.add(sp)
        if not rows:
            continue
        lines += ['### %s' % place(const), '', '| How | When | Pokémon | Chance | Level |', '|---|---|---|---|---|']
        lines += ['| %s |' % ' | '.join(r) for r in sorted(rows, key=lambda r: (r[0], r[1], r[2]))]
        lines.append('')
    # legendaries
    lines += ['## Legendary Pokémon', '',
              'All of them appear only **after you beat the Elite Four** (the doors to the new areas are '
              'guarded until then). If you faint one or run away, it comes back after your next Elite Four win.', '',
              '| Pokémon | Where | When | Level |', '|---|---|---|---|']
    const_of = {lab: c for c, (lab, _, _) in maps.items()}
    for label, sp, lv, script in legendaries():
        if sp not in new:
            continue
        when = 'Night only' if 'LAKE_OF_RAGE_JIRACHI' in script or label == 'LakeOfRage' else 'any time'
        lines.append('| %s | %s | %s | %d |' % (pretty(sp), place(const_of[label]), when, lv))
        obtainable.add(sp)
    for sp in ('LATIAS', 'LATIOS'):
        lines.append('| %s | Roams Johto and Kanto | any time | 40 |' % pretty(sp))
        obtainable.add(sp)
    lines += ['', 'Latias and Latios turn up in the grass at random and run away; track them with the '
              "Pokédex's area map.", '']
    # breeding
    lines += ['## Breeding', '',
              '| Pokémon | How |', '|---|---|',
              '| Azurill | Leave Marill or Azumarill holding a **Sea Incense** at the Day-Care (Route 34) |',
              '| Wynaut | Leave Wobbuffet holding a **Lax Incense** at the Day-Care (Route 34) |']
    for baby, parents in BABIES:
        lines.append('| %s | Eggs of %s always hatch into it (Day-Care, Route 34) |' % (pretty(baby), parents))
    lines.append('')
    obtainable |= {'AZURILL', 'WYNAUT'} | {b for b, _ in BABIES}
    # regional variants (they keep the original's name)
    lines += ['## Regional variants', '',
              'They have the same names as the originals, but their own types, moves and looks.', '',
              '| Pokémon | Where |', '|---|---|']
    for sp, how in VARIANT_SOURCES:
        lines.append('| %s | %s |' % (VARIANT_NAMES.get(sp, pretty(sp)), how))
    lines.append('')
    obtainable |= {sp for sp, _ in VARIANT_SOURCES}
    # evolution only
    lines += ['## Only by evolving', '', '| Pokémon | Evolves from | How |', '|---|---|---|']
    for sp in new:
        if sp in obtainable:
            continue
        for text, frm in evos.get(sp, []):
            lines.append('| %s | %s | %s |' % (pretty(sp), pretty(re.sub(r'(?<!^)(?=[A-Z])', '_', frm).upper()), text))
    missing = [sp for sp in new if sp not in obtainable and not evos.get(sp) and sp != 'SHEDINJA']
    if missing:
        print('WARNING: not in the guide: %s' % ', '.join(missing))
    lines += ['', 'Shedinja: when Nincada evolves into Ninjask (level 20), a Shedinja also appears if you have '
              'a free party slot and a Poké Ball.', '']
    # items
    consts, prices, sold = items()
    lines += ['## New items', '', 'Shops are open at all times of day.', '']
    for it in consts:
        where = '; '.join(sold.get(it, [])) or ("From Mom in New Bark Town, once she starts saving your money" if it == 'WOODEN_SWORD' else '-')
        price = ' (¥%d)' % prices[it] if it in sold and prices.get(it) else ''
        lines += ['%s%s' % (pretty(it), price), '    Where: %s' % where, '    Use: %s' % ITEM_USES.get(it, ''), '']
    import ascii_art
    art = '\n'.join(l.rstrip() for l in ascii_art.ART['vulpix'].strip('\n').split('\n')) + '\n\n'
    open(OUT, 'w', encoding='utf-8', newline='\r\n').write(art + '\n'.join(to_text(lines) + sv_tm_section()))
    print('%s: %d wild locations, %d new Pokémon obtainable directly' % (OUT, sum(1 for l in lines if l.startswith('### ')), len(obtainable)))


if __name__ == '__main__':
    main()
