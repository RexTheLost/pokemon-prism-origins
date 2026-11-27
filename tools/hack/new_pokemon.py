#!/usr/bin/env python3
"""
Adds Pokémon from later generations (hack): reads PokéAPI's data and sprites and writes
everything the game needs for each species.

Usage: new_pokemon.py POKEAPI_DIR FIRST LAST     (e.g. D:\\AI\\ref\\pokeapi 252 386)

POKEAPI_DIR has csv/ (PokéAPI's data/v2/csv) and sprites/{front,back,shiny}/<id>.png.

Writes, per species:
  data/pokemon/base_stats/<name>.asm, data/pokemon/dex_entries/<name>.asm,
  gfx/pokemon/<name>/{front.png,back.png,shiny.pal,anim.asm,anim_idle.asm},
  gfx/footprints/<name>.1bpp
and the generated blocks (between "; hack: generated species" markers) of the species
tables (constants, names, pics, palettes, icons, cries, dex, evolutions, learnsets, egg
moves, animations...).

Learnsets are the newest available (Scarlet/Violet, else Sword/Shield or Brilliant
Diamond/Shining Pearl). Evolution methods the engine doesn't have yet are listed in
UNSUPPORTED_EVOS and skipped (see HACK.md).
"""
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import convert_sprite as cs  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
PREF = [25, 27, 26, 20, 22, 21, 23, 18, 17, 16, 15, 14, 11, 10, 9, 8, 6]   # version groups, newest first
GEN3_PLUS = {5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 25, 26, 27}

STAT_ORDER = [1, 2, 3, 6, 4, 5]          # PokéAPI stat ids in Crystal's order: hp atk def spe sat sdf
TYPES = {'normal': 'NORMAL', 'fighting': 'FIGHTING', 'flying': 'FLYING', 'poison': 'POISON',
         'ground': 'GROUND', 'rock': 'ROCK', 'bug': 'BUG', 'ghost': 'GHOST', 'steel': 'STEEL',
         'fire': 'FIRE', 'water': 'WATER', 'grass': 'GRASS', 'electric': 'ELECTRIC',
         'psychic': 'PSYCHIC_TYPE', 'ice': 'ICE', 'dragon': 'DRAGON', 'dark': 'DARK', 'fairy': 'FAIRY'}
GENDER = {-1: 'GENDER_UNKNOWN', 0: 'GENDER_F0', 1: 'GENDER_F12_5', 2: 'GENDER_F25', 4: 'GENDER_F50',
          6: 'GENDER_F75', 8: 'GENDER_F100'}
# PokéAPI growth rates -> Crystal's (erratic and fluctuating don't exist in Crystal; the
# closest totals at level 100 are used: 600,000 -> fast 800,000; 1,640,000 -> slow 1,250,000)
GROWTH = {'slow': 'GROWTH_SLOW', 'medium': 'GROWTH_MEDIUM_FAST', 'fast': 'GROWTH_FAST',
          'medium-slow': 'GROWTH_MEDIUM_SLOW', 'slow-then-very-fast': 'GROWTH_FAST',
          'fast-then-very-slow': 'GROWTH_SLOW'}
EGG = {'monster': 'EGG_MONSTER', 'water1': 'EGG_WATER_1', 'bug': 'EGG_BUG', 'flying': 'EGG_FLYING',
       'ground': 'EGG_GROUND', 'fairy': 'EGG_FAIRY', 'plant': 'EGG_PLANT', 'humanshape': 'EGG_HUMANSHAPE',
       'water3': 'EGG_WATER_3', 'mineral': 'EGG_MINERAL', 'indeterminate': 'EGG_INDETERMINATE',
       'water2': 'EGG_WATER_2', 'ditto': 'EGG_DITTO', 'dragon': 'EGG_DRAGON', 'no-eggs': 'EGG_NONE'}
# Menu icon by body shape (PokéAPI pokemon_shapes); ICON_OVERRIDES below for specific species
SHAPE_ICON = {'ball': 'ICON_VOLTORB', 'squiggle': 'ICON_SERPENT', 'fish': 'ICON_FISH', 'arms': 'ICON_HUMANSHAPE',
              'blob': 'ICON_BLOB', 'upright': 'ICON_MONSTER', 'legs': 'ICON_HUMANSHAPE',
              'quadruped': 'ICON_FOX', 'wings': 'ICON_BIRD', 'tentacles': 'ICON_JELLYFISH',
              'heads': 'ICON_DIGLETT', 'humanoid': 'ICON_HUMANSHAPE', 'bug-wings': 'ICON_BUG',
              'armor': 'ICON_MONSTER'}
ICON_OVERRIDES = {
    'treecko': 'ICON_MONSTER', 'torchic': 'ICON_BIRD', 'mudkip': 'ICON_SQUIRTLE', 'wurmple': 'ICON_CATERPILLAR',
    'silcoon': 'ICON_CATERPILLAR', 'cascoon': 'ICON_CATERPILLAR', 'beautifly': 'ICON_MOTH', 'dustox': 'ICON_MOTH',
    'lotad': 'ICON_ODDISH', 'seedot': 'ICON_ODDISH', 'shroomish': 'ICON_ODDISH', 'nincada': 'ICON_BUG',
    'shedinja': 'ICON_BUG', 'ninjask': 'ICON_BUG', 'gulpin': 'ICON_BLOB', 'swalot': 'ICON_BLOB',
    'wailmer': 'ICON_LAPRAS', 'wailord': 'ICON_LAPRAS', 'numel': 'ICON_EQUINE', 'camerupt': 'ICON_EQUINE',
    'spoink': 'ICON_SUDOWOODO', 'spinda': 'ICON_SUDOWOODO', 'trapinch': 'ICON_BUG', 'vibrava': 'ICON_BUG',
    'flygon': 'ICON_BIGMON', 'cacnea': 'ICON_ODDISH', 'cacturne': 'ICON_HUMANSHAPE', 'swablu': 'ICON_BIRD',
    'altaria': 'ICON_BIRD', 'seviper': 'ICON_SERPENT', 'barboach': 'ICON_FISH', 'whiscash': 'ICON_FISH',
    'corphish': 'ICON_SHELL', 'crawdaunt': 'ICON_SHELL', 'baltoy': 'ICON_UNOWN', 'claydol': 'ICON_UNOWN',
    'lileep': 'ICON_ODDISH', 'cradily': 'ICON_ODDISH', 'anorith': 'ICON_BUG', 'armaldo': 'ICON_BUG',
    'feebas': 'ICON_FISH', 'milotic': 'ICON_GYARADOS', 'castform': 'ICON_GHOST', 'shuppet': 'ICON_GHOST',
    'banette': 'ICON_GHOST', 'duskull': 'ICON_GHOST', 'dusclops': 'ICON_GHOST', 'tropius': 'ICON_BIGMON',
    'chimecho': 'ICON_GHOST', 'absol': 'ICON_FOX', 'snorunt': 'ICON_HUMANSHAPE', 'glalie': 'ICON_VOLTORB',
    'spheal': 'ICON_LAPRAS', 'sealeo': 'ICON_LAPRAS', 'walrein': 'ICON_LAPRAS', 'clamperl': 'ICON_SHELL',
    'huntail': 'ICON_SERPENT', 'gorebyss': 'ICON_SERPENT', 'relicanth': 'ICON_FISH', 'luvdisc': 'ICON_FISH',
    'bagon': 'ICON_MONSTER', 'shelgon': 'ICON_SHELL', 'salamence': 'ICON_BIGMON', 'beldum': 'ICON_VOLTORB',
    'metang': 'ICON_BIGMON', 'metagross': 'ICON_BIGMON', 'regirock': 'ICON_GEODUDE', 'regice': 'ICON_GEODUDE',
    'registeel': 'ICON_GEODUDE', 'latias': 'ICON_BIRD', 'latios': 'ICON_BIRD', 'kyogre': 'ICON_GYARADOS',
    'groudon': 'ICON_BIGMON', 'rayquaza': 'ICON_GYARADOS', 'jirachi': 'ICON_CLEFAIRY', 'deoxys': 'ICON_HUMANSHAPE',
    'azurill': 'ICON_JIGGLYPUFF', 'wynaut': 'ICON_BLOB', 'skitty': 'ICON_FOX', 'delcatty': 'ICON_FOX',
    'poochyena': 'ICON_FOX', 'mightyena': 'ICON_FOX', 'zigzagoon': 'ICON_FOX', 'linoone': 'ICON_FOX',
    'taillow': 'ICON_BIRD', 'swellow': 'ICON_BIRD', 'wingull': 'ICON_BIRD', 'pelipper': 'ICON_BIRD',
    'surskit': 'ICON_BUG', 'masquerain': 'ICON_MOTH', 'volbeat': 'ICON_BUG', 'illumise': 'ICON_BUG',
    'aron': 'ICON_GEODUDE', 'lairon': 'ICON_GEODUDE', 'aggron': 'ICON_BIGMON', 'nosepass': 'ICON_GEODUDE',
    'torkoal': 'ICON_SHELL', 'sableye': 'ICON_GHOST', 'mawile': 'ICON_HUMANSHAPE', 'carvanha': 'ICON_FISH',
    'sharpedo': 'ICON_FISH', 'zangoose': 'ICON_FOX', 'lunatone': 'ICON_STARYU', 'solrock': 'ICON_STARYU',
    'kecleon': 'ICON_MONSTER', 'electrike': 'ICON_FOX', 'manectric': 'ICON_FOX', 'plusle': 'ICON_PIKACHU',
    'minun': 'ICON_PIKACHU', 'roselia': 'ICON_ODDISH', 'slakoth': 'ICON_MONSTER', 'vigoroth': 'ICON_MONSTER',
    'slaking': 'ICON_SNORLAX', 'whismur': 'ICON_CLEFAIRY', 'loudred': 'ICON_MONSTER', 'exploud': 'ICON_MONSTER',
    'makuhita': 'ICON_FIGHTER', 'hariyama': 'ICON_FIGHTER', 'meditite': 'ICON_FIGHTER', 'medicham': 'ICON_FIGHTER',
}
UNSUPPORTED_EVOS = {'shed', 'beauty', 'personality'}


def rows(d, name):
    with open(os.path.join(d, 'csv', name + '.csv'), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def const_name(identifier):
    return identifier.upper().replace('-', '_')


def camel(identifier):
    return ''.join(w.capitalize() for w in identifier.split('-'))


def crystal_moves(moves_csv):
    """PokéAPI move id -> Crystal move constant. Moves 1-251 have the same numbers in both;
    later moves are matched by name (the hack numbers them differently)."""
    import new_moves
    consts, v, seen = [], None, False
    for ln in open(os.path.join(ROOT, 'constants', 'move_constants.asm'), encoding='utf-8'):
        ln = ln.split(';')[0].strip()
        if ln.startswith('const_def'):
            if seen:
                break
            v, seen = 0, True
        elif ln.startswith('const ') and v is not None:
            consts.append(ln.split()[1])
            v += 1
    out = {i: consts[i] for i in range(1, 252)}
    names = set(consts)
    for mid, r in moves_csv.items():
        if mid > 251:
            c = new_moves.constant(r['identifier'])
            if c in names:
                out[mid] = c
    return out


def tm_moves():
    """Move constants that are TMs or HMs (constants/item_constants.asm), in TM number order.
    (Tutor moves are TMs too and use their TM's flag.)"""
    s = open(os.path.join(ROOT, 'constants', 'item_constants.asm'), encoding='utf-8').read()
    return re.findall(r'^\s*add_(?:tm|svtm|hm)\s+(\w+)', s, re.M)


def sv_tm_moves():
    """The TMs from Scarlet/Violet's list (add_svtm, tools/hack/sv_tms.py)."""
    s = open(os.path.join(ROOT, 'constants', 'item_constants.asm'), encoding='utf-8').read()
    return set(re.findall(r'^\s*add_svtm\s+(\w+)', s, re.M))


# Who learns a Scarlet/Violet TM: the newest of these games' TM lists that has the Pokémon
SV_TM_PREF = (25, 20, 18)   # Scarlet/Violet, Sword/Shield, Ultra Sun/Ultra Moon


def tmhm_for(data, pid, mv, tms, svtms):
    """The TM/HM flags of a Pokémon: Crystal's TMs and the HMs if it can learn the move in
    Generation 3 or later; the Scarlet/Violet TMs (svtms) if its newest TM list has the move."""
    learnable = data.can_learn_ever(pid)
    vg = next((g for g in SV_TM_PREF
               if any(x['pokemon_move_method_id'] == '4' for x in data.learn[pid][g])), None)
    machine = set()
    if vg is not None:
        machine = ({int(x['move_id']) for x in data.learn[pid][vg] if x['pokemon_move_method_id'] == '4'}
                   - data.never_learns(pid))
    return [c for c in tms if any(mv.get(m) == c for m in (machine if c in svtms else learnable))]


class Data:
    def __init__(self, d):
        self.d = d
        self.species = {int(r['id']): r for r in rows(d, 'pokemon_species')}
        self.pokemon = {int(r['id']): r for r in rows(d, 'pokemon') if int(r['id']) < 10000}
        self.names, self.genus = {}, {}
        for r in rows(d, 'pokemon_species_names'):
            if r['local_language_id'] == '9':
                self.names[int(r['pokemon_species_id'])] = r['name']
                self.genus[int(r['pokemon_species_id'])] = r['genus']
        self.stats = collections.defaultdict(dict)
        for r in rows(d, 'pokemon_stats'):
            self.stats[int(r['pokemon_id'])][int(r['stat_id'])] = int(r['base_stat'])
        tnames = {r['id']: r['identifier'] for r in rows(d, 'types')}
        self.types = collections.defaultdict(list)
        for r in sorted(rows(d, 'pokemon_types'), key=lambda r: int(r['slot'])):
            self.types[int(r['pokemon_id'])].append(TYPES[tnames[r['type_id']]])
        self.growth = {r['id']: r['identifier'] for r in rows(d, 'growth_rates')}
        egn = {r['id']: r['identifier'] for r in rows(d, 'egg_groups')}
        self.eggs = collections.defaultdict(list)
        for r in rows(d, 'pokemon_egg_groups'):
            self.eggs[int(r['species_id'])].append(EGG[egn[r['egg_group_id']]])
        self.shapes = {r['id']: r['identifier'] for r in rows(d, 'pokemon_shapes')}
        self.colors = {r['id']: r['identifier'] for r in rows(d, 'pokemon_colors')}
        self.habitats = {r['id']: r['identifier'] for r in rows(d, 'pokemon_habitats')}
        self.items = {int(r['id']): r['identifier'] for r in rows(d, 'items')}
        self.held = collections.defaultdict(list)
        for r in rows(d, 'pokemon_items'):
            self.held[int(r['pokemon_id'])].append(r)
        self.evos = collections.defaultdict(list)   # from species -> [row]
        for r in rows(d, 'pokemon_evolution'):
            to = int(r['evolved_species_id'])
            frm = self.species[to]['evolves_from_species_id']
            if frm and r['is_default'] == '1' and int(r['version_group_id'] or 0) not in (28, 29):
                self.evos[int(frm)].append(r)
        self.moves = {int(r['id']): r for r in rows(d, 'moves')}
        self.learn = collections.defaultdict(lambda: collections.defaultdict(list))
        for r in rows(d, 'pokemon_moves'):
            pid = int(r['pokemon_id'])
            if pid < 10000:
                self.learn[pid][int(r['version_group_id'])].append(r)

    def learnset(self, pid):
        """(version group, [(level, move)], [evolution moves], [egg moves]) from the newest games
        that have the Pokémon (Scarlet/Violet first). Level 0 = learned when it evolves."""
        vg = next(g for g in PREF if any(x['pokemon_move_method_id'] == '1' for x in self.learn[pid][g]))
        ups = [x for x in self.learn[pid][vg] if x['pokemon_move_method_id'] == '1']
        lv = sorted({(int(x['level']), int(x['move_id'])) for x in ups if int(x['level']) > 0})
        evo = sorted({int(x['move_id']) for x in ups if int(x['level']) == 0})
        if not self.species[pid]['evolves_from_species_id']:
            lv = sorted(set(lv) | {(1, m) for m in evo})   # (nothing to evolve from)
            evo = []
        egg = sorted({int(x['move_id']) for x in self.learn[pid][vg] if x['pokemon_move_method_id'] == '2'})
        no = self.never_learns(pid)
        return (vg, [(l, m) for l, m in lv if m not in no], [m for m in evo if m not in no],
                [m for m in egg if m not in no])

    def can_learn_ever(self, pid):
        return {int(x['move_id']) for g, xs in self.learn[pid].items() if g in GEN3_PLUS for x in xs}             - self.never_learns(pid)

    def never_learns(self, pid):
        """PokéAPI move ids taken out of this Pokémon's learnsets (NEVER_LEARNS)."""
        names = NEVER_LEARNS.get(self.species[pid]['identifier'], ())
        return {mid for mid, r in self.moves.items() if r['identifier'] in names}


# Babies that only hatch when a parent holds an incense: without it, the egg is the next stage,
# which then needs its own egg moves.
INCENSE_BABIES = {'azurill', 'wynaut', 'munchlax', 'happiny', 'mime-jr', 'bonsly', 'chingling',
                  'budew', 'mantyke'}


def hatches_from_egg(data, sid, last):
    """Can eggs hatch into this species (in a game with species 1..last)?"""
    pre = data.species[sid]['evolves_from_species_id']
    return (not pre or int(pre) > last or data.species[sid]['identifier'] in INCENSE_BABIES
            or data.species[int(pre)]['identifier'] in INCENSE_BABIES)


def learnset_lines(data, sid, move_const):
    """The level-up part of an EvosAttacks entry: modern level-up moves, then the moves learned
    on evolution (level EVOLUTION_MOVE), then the end marker."""
    _, lv, evo, _ = data.learnset(sid)
    lines = []
    for level, m in lv:
        c = move_const(m)
        if c:
            lines.append('\tdbw %d, %s\n' % (level, c))
    for m in evo:
        c = move_const(m)
        if c:
            lines.append('\tdbw EVOLUTION_MOVE, %s\n' % c)
    return lines + ['\tdb 0 ; no more level-up moves\n']


def egg_move_consts(data, sid, move_const, last):
    if not hatches_from_egg(data, sid, last):
        return []
    eggs = data.learnset(sid)[3]
    pre = data.species[sid]['evolves_from_species_id']
    if not eggs and pre and data.species[int(pre)]['identifier'] in INCENSE_BABIES:
        eggs = data.learnset(int(pre))[3]     # (listed under the baby: Marill's are Azurill's)
    return [c for c in (move_const(m) for m in eggs) if c]


# Moves taken out of learnsets on purpose (level-up, TM/HM, egg): roaming Pokémon would end
# the battle with Roar.
NEVER_LEARNS = {'raikou': {'roar'}, 'entei': {'roar'}, 'latias': {'roar'}, 'latios': {'roar'}}


def item_const(identifier):
    return {'water-stone': 'WATER_STONE', 'leaf-stone': 'LEAF_STONE', 'fire-stone': 'FIRE_STONE',
            'thunder-stone': 'THUNDERSTONE', 'moon-stone': 'MOON_STONE', 'sun-stone': 'SUN_STONE',
            'kings-rock': 'KINGS_ROCK', 'metal-coat': 'METAL_COAT', 'dragon-scale': 'DRAGON_SCALE',
            'up-grade': 'UP_GRADE', 'deep-sea-tooth': 'DEEP_SEA_TOOTH', 'deep-sea-scale': 'DEEP_SEA_SCALE',
            'prism-scale': 'PRISM_SCALE'}.get(identifier, identifier.upper().replace('-', '_'))


HELD_RENAMES = {
    'thunder-stone': 'THUNDERSTONE', 'silver-powder': 'SILVERPOWDER', 'bright-powder': 'BRIGHTPOWDER',
    'twisted-spoon': 'TWISTEDSPOON', 'never-melt-ice': 'NEVERMELTICE', 'black-glasses': 'BLACKGLASSES',
    'tiny-mushroom': 'TINYMUSHROOM', 'oran-berry': 'BERRY', 'sitrus-berry': 'GOLD_BERRY',
    'cheri-berry': 'PRZCUREBERRY', 'chesto-berry': 'MINT_BERRY', 'pecha-berry': 'PSNCUREBERRY',
    'rawst-berry': 'BURNT_BERRY', 'aspear-berry': 'ICE_BERRY', 'leppa-berry': 'MYSTERYBERRY',
    'persim-berry': 'BITTER_BERRY', 'lum-berry': 'MIRACLEBERRY', 'kings-rock': 'KINGS_ROCK',
}
HELD_VERSIONS = (9, 7, 8, 10, 11)   # Emerald, Ruby, Sapphire, FireRed, LeafGreen
# hack additions, so the Clamperl evolution items can also be found on wild Pokémon
HELD_EXTRA = {'carvanha': 'DEEP_SEA_TOOTH', 'sharpedo': 'DEEP_SEA_TOOTH', 'relicanth': 'DEEP_SEA_SCALE'}


def held_items(data, pid):
    """(common, rare) wild held items: Gen 3 rarity 50 -> common slot, 5 -> rare, 100 -> both."""
    extra = HELD_EXTRA.get(data.species[pid]['identifier'])
    if extra:
        return 'NO_ITEM', extra
    for v in HELD_VERSIONS:
        found = [(int(r['rarity']), data.items[int(r['item_id'])]) for r in data.held[pid] if int(r['version_id']) == v]
        if found:
            break
    common = rare = 'NO_ITEM'
    for rarity, ident in found:
        const = HELD_RENAMES.get(ident, ident.upper().replace('-', '_'))
        if not item_exists(const):
            continue
        if rarity >= 100:
            common = rare = const
        elif rarity >= 50:
            common = const
        else:
            rare = const
    return common, rare


def item_exists(const):
    return re.search(r'^\s*const %s\b' % const, open(os.path.join(ROOT, 'constants', 'item_constants.asm'),
                                                      encoding='utf-8').read(), re.M) is not None


def evolutions(data, sid, first, last, skipped):
    out = []
    if data.species[sid]['identifier'] == 'wurmple':
        # about half evolve into each (EVOLVE_PERSONALITY: parity of the Attack DV)
        return ['\tdbbbw EVOLVE_PERSONALITY, 7, 0, SILCOON\n', '\tdbbbw EVOLVE_PERSONALITY, 7, 1, CASCOON\n']
    for r in data.evos[sid]:
        to = int(r['evolved_species_id'])
        if to > last:
            continue
        target = const_name(data.species[to]['identifier'])
        trig = r['evolution_trigger_id']
        if trig == '1' and r['minimum_level'] and not r['minimum_happiness']:
            out.append('\tdbbw EVOLVE_LEVEL, %s, %s\n' % (r['minimum_level'], target))
        elif trig == '1' and r['minimum_happiness']:
            tod = {'day': 'TR_MORNDAY', 'night': 'TR_NITE'}.get(r['time_of_day'], 'TR_ANYTIME')
            out.append('\tdbbw EVOLVE_HAPPINESS, %s, %s\n' % (tod, target))
        elif trig == '3':
            item = item_const(data.items[int(r['trigger_item_id'])])
            if item and item_exists(item):
                out.append('\tdbbw EVOLVE_ITEM, %s, %s\n' % (item, target))
            else:
                skipped.append((sid, to, 'item %s' % data.items[int(r['trigger_item_id'])]))
        elif trig == '2':
            # trades (also with a given partner, like Karrablast/Shelmet) become EVOLVE_TRADE: the
            # game also does them on level-up from TRADE_EVOLVE_LEVEL (40), holding the item if any
            held = item_const(data.items[int(r['held_item_id'])]) if r['held_item_id'] else None
            if r['held_item_id'] and not (held and item_exists(held)):
                skipped.append((sid, to, 'trade holding %s' % data.items[int(r['held_item_id'])]))
            else:
                out.append('\tdbbw EVOLVE_TRADE, %s, %s\n' % (held or -1, target))
        else:
            skipped.append((sid, to, 'trigger %s' % trig))
    return out


def feet_inches(dm):
    inches = round(dm * 3.937)
    return (inches // 12) * 100 + inches % 12


def pounds10(hg):
    return round(hg * 2.20462)


def wrap(text, width=18):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= width:
            cur = (cur + ' ' + w) if cur else w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def dex_text(data, sid):
    """Six short lines (3 per page, 18 tiles each) from the species' data. (The modern games'
    Pokédex text isn't copied.)"""
    sp = data.species[sid]
    habitat = data.habitats.get(sp['habitat_id'], '') if sp['habitat_id'] else ''
    where = {'cave': 'in caves', 'forest': 'in forests', 'grassland': 'in fields',
             'mountain': 'on mountains', 'rare': 'in rare spots', 'rough-terrain': 'in rough land',
             'sea': 'in the sea', 'urban': 'near towns', 'waters-edge': 'near water'}.get(habitat, 'all over')
    color = data.colors[sp['color_id']].upper()
    types = '/'.join(t.replace('PSYCHIC_TYPE', 'PSYCHIC') for t in data.types[sid])
    p1 = ['Its type is', types + '.', 'Seen ' + where]
    frm = sp['evolves_from_species_id']
    nxt = [int(r['evolved_species_id']) for r in data.evos[sid]]
    if frm:
        p2 = ['It evolves from', data.names[int(frm)].upper() + '.']
    elif nxt:
        p2 = ['It evolves into', data.names[nxt[0]].upper() + '.']
    elif sp['is_legendary'] == '1' or sp['is_mythical'] == '1':
        p2 = ['A #MON of', 'legend.']
    else:
        p2 = ['It is not known', 'to evolve.']
    p2.append('Its color: %s.' % color)
    for line in p1 + p2:
        assert len(line.replace('#', 'POKe')) <= 18, line
    return p1, p2


def replace_block(path, block, anchor_after=None, anchor_before=None):
    s = open(path, encoding='utf-8', newline='').read()
    begin, end = '; hack: generated species (tools/hack/new_pokemon.py)\n', '; hack: end of generated species\n'
    text = begin + block + end
    if begin in s:
        a = s.index(begin)
        b = s.index(end, a) + len(end)
        s = s[:a] + text + s[b:]
    elif anchor_after:
        assert s.count(anchor_after) == 1, (path, anchor_after)
        s = s.replace(anchor_after, anchor_after + text)
    else:
        assert s.count(anchor_before) == 1, (path, anchor_before)
        s = s.replace(anchor_before, text + anchor_before)
    open(path, 'w', encoding='utf-8', newline='').write(s)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\n').write(text)


CRIES = None


def cry_for(sid):
    global CRIES
    if CRIES is None:
        s = open(os.path.join(ROOT, 'constants', 'cry_constants.asm'), encoding='utf-8').read()
        CRIES = re.findall(r'const (CRY_\w+)', s)
    base = CRIES[(sid * 37) % len(CRIES)]
    pitch = 64 + (sid * 113) % 900
    length = 128 + (sid * 71) % 224
    return base, pitch, length


def write_weights(data, last):
    """data/pokemon/weights.asm: every species' weight (0.1 kg), for Heavy Slam."""
    rows = ''.join('\tdw %4d ; %d\n' % (int(data.pokemon[i]['weight']), i) for i in range(1, last + 1))
    write(os.path.join(ROOT, 'data', 'pokemon', 'weights.asm'),
          '; hack: Pokémon weights in 0.1 kg (from PokéAPI), for Heavy Slam.\n'
          '; Entries correspond to 16-bit species indexes (generated: tools/hack/new_pokemon.py).\n\n'
          'PokemonWeights:\n\ttable_width 2\n' + rows + '\tassert_table_length NUM_POKEMON\n')


def main():
    d, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    data = Data(d)
    mv = crystal_moves(data.moves)
    tms = tm_moves()
    ids = list(range(first, last + 1))
    ident = {i: data.species[i]['identifier'] for i in ids}
    C = {i: const_name(ident[i]) for i in ids}
    skipped, missing_moves = [], set()

    def move_const(m):
        if m not in mv:
            missing_moves.add(data.moves[m]['identifier'])
            return None
        return mv[m]

    blocks = collections.defaultdict(str)
    for i in ids:
        sp, pk, name = data.species[i], data.pokemon[i], ident[i]
        disp = data.names[i].upper().replace('É', 'E')
        assert len(disp) <= 10, disp
        # ---- graphics ----
        g = os.path.join(ROOT, 'gfx', 'pokemon', name)
        os.makedirs(g, exist_ok=True)
        front, tiles, col, shiny = cs.convert_front(os.path.join(d, 'sprites', 'front', '%d.png' % i),
                                                    os.path.join(d, 'sprites', 'shiny', '%d.png' % i))
        front.save(os.path.join(g, 'front.png'))
        cs.convert_back(os.path.join(d, 'sprites', 'back', '%d.png' % i), col).save(os.path.join(g, 'back.png'))
        write(os.path.join(g, 'shiny.pal'), '\tRGB %02d, %02d, %02d\n\tRGB %02d, %02d, %02d\n' % (shiny[0] + shiny[1]))
        write(os.path.join(g, 'anim.asm'), '\tframe 0, 08\n\tframe 1, 08\n\tframe 0, 08\n\tframe 1, 08\n\tendanim\n')
        write(os.path.join(g, 'anim_idle.asm'), '\tsetrepeat 2\n\tframe 0, 07\n\tframe 1, 07\n\tdorepeat 1\n\tendanim\n')
        # footprint: blank for now (the build turns the PNG into .1bpp)
        from PIL import Image
        Image.new('L', (16, 16), 255).save(os.path.join(ROOT, 'gfx', 'footprints', name + '.png'))
        # ---- base stats ----
        st = [data.stats[i][s] for s in STAT_ORDER]
        t = data.types[i] + data.types[i][:1] if len(data.types[i]) == 1 else data.types[i]
        eggs = data.eggs[i] + data.eggs[i][:1] if len(data.eggs[i]) == 1 else data.eggs[i]
        tmhm = tmhm_for(data, i, mv, tms, sv_tm_moves())
        write(os.path.join(ROOT, 'data', 'pokemon', 'base_stats', name + '.asm'), (
            '\tdb 0 ; species ID placeholder\n\n'
            '\tdb %3d, %3d, %3d, %3d, %3d, %3d\n'
            '\t;   hp  atk  def  spd  sat  sdf\n\n'
            '\tdb %s, %s ; type\n'
            '\tdb %d ; catch rate\n'
            '\tdb %d ; base exp\n'
            '\tdb %s, %s ; items\n'
            '\tdb %s ; gender ratio\n'
            '\tdb 100 ; unknown 1\n'
            '\tdb %d ; step cycles to hatch\n'
            '\tdb 5 ; unknown 2\n'
            '\tINCBIN "gfx/pokemon/%s/front.dimensions"\n'
            '\tdw NULL, NULL ; unused (beta front/back pics)\n'
            '\tdb %s ; growth rate\n'
            '\tdn %s, %s ; egg groups\n\n'
            '\t; tm/hm learnset\n'
            '\ttmhm %s\n'
            '\t; end\n') % tuple(st + t + [int(sp['capture_rate']), min(255, int(pk['base_experience'] or 50))]
                                      + list(held_items(data, i)) + [
                                      GENDER[int(sp['gender_rate'])], int(sp['hatch_counter']), name,
                                      GROWTH[data.growth[sp['growth_rate_id']]], eggs[0], eggs[1],
                                      ', '.join(tmhm)]))
        # ---- dex entry ----
        genus = data.genus[i].upper().replace(' POKÉMON', '').replace('POKÉMON', '').strip()[:11]
        l1, l2 = dex_text(data, i)
        write(os.path.join(ROOT, 'data', 'pokemon', 'dex_entries', name + '.asm'), (
            '\tdb "%s@" ; species name\n'
            '\tdw %d, %d ; height, weight\n\n'
            '\tdb   "%s"\n\tnext "%s"\n\tnext "%s"\n\n'
            '\tpage "%s"\n\tnext "%s"\n\tnext "%s@"\n') % (
                genus, feet_inches(int(pk['height'])), pounds10(int(pk['weight'])), *l1, *l2))
        # ---- evolutions & learnsets ----
        evo = evolutions(data, i, first, last, skipped)
        lines = (['%sEvosAttacks:\n' % camel(name)] + evo + ['\tdb 0 ; no more evolutions\n']
                 + learnset_lines(data, i, move_const) + ['\n'])
        blocks['evos'] += ''.join(lines)
        blocks['evo_ptrs'] += '\tdw %sEvosAttacks\n' % camel(name)
        egg = egg_move_consts(data, i, move_const, last)
        if egg:
            blocks['eggs'] += '%sEggMoves:\n' % camel(name) + ''.join(
                '\tdw %s\n' % c for c in egg) + '\tdw -1 ; end\n\n'
            blocks['egg_ptrs'] += '\tdw %sEggMoves\n' % camel(name)
        else:
            blocks['egg_ptrs'] += '\tdw NoEggMoves3\n'
        # ---- tables ----
        blocks['consts'] += '\tconst %-10s ; %x\n' % (C[i], i)
        blocks['names'] += '\tdname "%s"\n' % disp
        blocks['base_stats'] += 'INCLUDE "data/pokemon/base_stats/%s.asm"\n' % name
        blocks['palettes'] += 'INCBIN "gfx/pokemon/%s/normal.gbcpal", middle_colors\nINCLUDE "gfx/pokemon/%s/shiny.pal"\n' % (name, name)
        blocks['pic_ptrs'] += '\tdba %sFrontpic\n\tdba %sBackpic\n' % (camel(name), camel(name))
        blocks['pics'] += '%sFrontpic: INCBIN "gfx/pokemon/%s/front.animated.2bpp.lz"\n%sBackpic: INCBIN "gfx/pokemon/%s/back.2bpp.lz"\n' % (camel(name), name, camel(name), name)
        blocks['icons'] += '\tdb %-16s ; %s\n' % (ICON_OVERRIDES.get(name) or SHAPE_ICON[data.shapes[sp['shape_id']]], C[i])
        base, pitch, length = cry_for(i)
        blocks['cries'] += '\tmon_cry %-16s %4d, %4d ; %s\n' % (base + ',', pitch, length, C[i])
        blocks['dex_ptrs'] += '\tdba %sPokedexEntry\n' % camel(name)
        blocks['dex'] += '%sPokedexEntry:: INCLUDE "data/pokemon/dex_entries/%s.asm"\n' % (camel(name), name)
        blocks['foot'] += 'INCBIN "gfx/footprints/%s.1bpp"\n' % name
        blocks['anim_ptrs'] += '\tdw %sAnimation\n' % camel(name)
        blocks['anims'] += '%sAnimation: INCLUDE "gfx/pokemon/%s/anim.asm"\n' % (camel(name), name)
        blocks['idle_ptrs'] += '\tdw %sAnimationIdle\n' % camel(name)
        blocks['idles'] += '%sAnimationIdle: INCLUDE "gfx/pokemon/%s/anim_idle.asm"\n' % (camel(name), name)
        blocks['bitmask_ptrs'] += '\tdw %sBitmasks\n' % camel(name)
        blocks['bitmasks'] += '%sBitmasks: INCLUDE "gfx/pokemon/%s/bitmask.asm"\n' % (camel(name), name)
        blocks['frame_ptrs'] += '\tdba %sFrames\n' % camel(name)
        blocks['frames'] += '%sFrames: INCLUDE "gfx/pokemon/%s/frames.asm"\n' % (camel(name), name)
        root = i
        while data.species[root]['evolves_from_species_id'] and int(data.species[root]['evolves_from_species_id']) <= last:
            root = int(data.species[root]['evolves_from_species_id'])
        blocks['first'] += '\tdw %s\n' % const_name(data.species[root]['identifier'])
        blocks['dex_order'] += '\tdw %s\n' % C[i]
        blocks['gen1'] += '\tdb 0 ; %s (no Gen 1 equivalent)\n' % C[i]

    P = lambda *a: os.path.join(ROOT, *a)  # noqa: E731
    replace_block(P('constants', 'pokemon_constants.asm'), blocks['consts'], anchor_after='\tconst CELEBI     ; fb\n')
    replace_block(P('data', 'pokemon', 'names.asm'), blocks['names'], anchor_after='\tdname "CELEBI"\n')
    replace_block(P('data', 'pokemon', 'palettes.asm'), blocks['palettes'],
                  anchor_after='INCLUDE "gfx/pokemon/celebi/shiny.pal"\n')
    replace_block(P('data', 'pokemon', 'pic_pointers.asm'), blocks['pic_ptrs'], anchor_after='\tdba CelebiBackpic\n')
    replace_block(P('data', 'pokemon', 'menu_icons.asm'), blocks['icons'], anchor_after='\tdb ICON_HUMANSHAPE  ; CELEBI\n')
    replace_block(P('data', 'pokemon', 'cries.asm'), blocks['cries'],
                  anchor_after='\tmon_cry CRY_ENTEI,       330,  273 ; CELEBI\n')
    replace_block(P('data', 'pokemon', 'dex_entry_pointers.asm'), blocks['dex_ptrs'], anchor_after='\tdba CelebiPokedexEntry\n')
    replace_block(P('gfx', 'footprints.asm'), blocks['foot'], anchor_after='INCBIN "gfx/footprints/celebi.1bpp"\n')
    replace_block(P('gfx', 'pokemon', 'anim_pointers.asm'), blocks['anim_ptrs'], anchor_after='\tdw CelebiAnimation\n')
    replace_block(P('gfx', 'pokemon', 'idle_pointers.asm'), blocks['idle_ptrs'], anchor_after='\tdw CelebiAnimationIdle\n')
    replace_block(P('gfx', 'pokemon', 'bitmask_pointers.asm'), blocks['bitmask_ptrs'], anchor_after='\tdw CelebiBitmasks\n')
    replace_block(P('gfx', 'pokemon', 'frame_pointers.asm'), blocks['frame_ptrs'], anchor_after='\tdba CelebiFrames\n')
    replace_block(P('gfx', 'pokemon', 'anims.asm'), blocks['anims'], anchor_after='CelebiAnimation:     INCLUDE "gfx/pokemon/celebi/anim.asm"\n')
    replace_block(P('gfx', 'pokemon', 'idles.asm'), blocks['idles'], anchor_after='CelebiAnimationIdle:     INCLUDE "gfx/pokemon/celebi/anim_idle.asm"\n')
    replace_block(P('gfx', 'pokemon', 'bitmasks.asm'), blocks['bitmasks'], anchor_after='CelebiBitmasks:     INCLUDE "gfx/pokemon/celebi/bitmask.asm"\n')
    replace_block(P('data', 'pokemon', 'first_stages.asm'), blocks['first'], anchor_after='\tdw CELEBI\n')
    replace_block(P('data', 'pokemon', 'dex_order_new.asm'), blocks['dex_order'], anchor_after='\tdw CELEBI\n')
    replace_block(P('data', 'pokemon', 'gen1_order.asm'), blocks['gen1'],
                  anchor_before='\tassert_table_length NUM_POKEMON + 1\n')

    # new files with their own sections
    write(P('data', 'pokemon', 'base_stats_hoenn.asm'),
          'SECTION "Base Data 2", ROMX ; hack\n\nBaseData2:\n' + blocks['base_stats'] + '.IndirectEnd::\n')
    write(P('gfx', 'pokemon', 'hoenn_frames.asm'),
          'SECTION "Pic Animations Hoenn", ROMX ; hack\n\n' + blocks['frames'])
    write(P('gfx', 'pics_hoenn.asm'), 'SECTION "Pics Hoenn 1", ROMX ; hack\n\n' + split_pics(blocks['pics']))
    write(P('data', 'pokemon', 'dex_entries_hoenn.asm'),
          'SECTION "Pokedex Entries Hoenn", ROMX ; hack\n\n' + blocks['dex'])
    write(P('data', 'pokemon', 'evos_attacks_hoenn.asm'),
          'SECTION "Evolutions and Attacks 3", ROMX ; hack\n\nEvosAttacksPointers3::\n'
          + blocks['evo_ptrs'] + '.IndirectEnd::\n\n' + blocks['evos'])
    write(P('data', 'pokemon', 'egg_moves_hoenn.asm'),
          'SECTION "Egg Moves 3", ROMX ; hack\n\nEggMovePointers3::\n' + blocks['egg_ptrs'] + '.IndirectEnd::\n\n'
          + blocks['eggs'] + 'NoEggMoves3:\n\tdw -1 ; end\n')

    regen_alpha_order()
    write_weights(data, last)
    print('%d species written.' % len(ids))
    if skipped:
        print('Evolutions not added yet (need new engine support or items):')
        for a, b, why in skipped:
            print('  %s -> %s: %s' % (data.names[a], data.names[b], why))
    if missing_moves:
        print('Moves missing from the game (left out of learnsets):', ', '.join(sorted(missing_moves)))


def split_pics(pics):
    """Spread the pics over several sections (each bank holds 16 KB)."""
    out, size, n = [], 0, 1
    for line in pics.splitlines(True):
        m = re.search(r'INCBIN "([^"]+)"', line)
        path = os.path.join(ROOT, m.group(1)) if m else None
        est = 1200 if 'front' in line else 400
        if path and os.path.exists(path):
            est = os.path.getsize(path)
        if size + est > 15500:
            n += 1
            out.append('\n\nSECTION "Pics Hoenn %d", ROMX ; hack\n\n' % n)
            size = 0
        out.append(line)
        size += est
    return ''.join(out)


def regen_alpha_order():
    """data/pokemon/dex_order_alpha.asm: all species sorted by name."""
    names = re.findall(r'dname "([^"]+)"', open(os.path.join(ROOT, 'data', 'pokemon', 'names.asm'), encoding='utf-8')
                       .read().split('PokemonNames::')[1])
    consts = []
    for ln in open(os.path.join(ROOT, 'constants', 'pokemon_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const (\w+)\s*;', ln)
        if m and m.group(1) not in ('NO_MONS',) and len(consts) < len(names):
            consts.append(m.group(1))
    p = os.path.join(ROOT, 'data', 'pokemon', 'dex_order_alpha.asm')
    s = open(p, encoding='utf-8', newline='').read()
    head = s[:s.index('\tdw ')]
    tail = s[s.rindex('\tdw '):]
    tail = tail[tail.index('\n') + 1:]
    order = sorted(zip(names, consts), key=lambda nc: nc[0])
    s = head + ''.join('\tdw %s\n' % c for _, c in order) + tail
    open(p, 'w', encoding='utf-8', newline='').write(s)


if __name__ == '__main__':
    main()
