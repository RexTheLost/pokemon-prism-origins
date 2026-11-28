#!/usr/bin/env python3
"""
Trainer teams for Pokémon Prism Origins (hack). The user's choices (2026-11-27):
  - Generation 3 Pokémon are swapped into teams by theme: a trainer class's Gen 3 Pokémon share
    its types (the types of the Pokémon the class already uses; gym leaders and the Elite Four
    by their speciality). Team sizes and levels stay; the replacement is the right evolution
    stage for the level. Bosses keep their ace (last Pokémon); the rival keeps his starter.
    Red, the Kimono Girls, the Sages of Sprout Tower, the Twins, Cal and Eusine keep theirs.
  - Bosses (gym leaders, Elite Four, Champion, rival, Red, Blue, the Rocket executives) get
    hand-picked movesets: level-up moves at their level and the TMs the player could have by
    then (Scarlet/Violet TM shop sets up to the badges, Crystal's TMs from 3 badges on), and
    their original moves; strongest attacks of their types, coverage, and a useful status move.
  - Bosses' Pokémon hold items: the ace a booster for its strongest attack's type (else
    Leftovers), the next Leftovers (from 4 badges), the others berries.
  - Other trainers keep their moves (level-up, or the ones they had); a Gen 3 Pokémon swapped
    into a team with hand-picked moves gets its last four level-up moves.

Usage: trainer_teams.py [--dry]
Reads the ORIGINAL teams from data/trainers/parties.asm as committed before this tool first ran
(tools/hack/data/parties_original.asm, saved on the first run), so running it again gives the
same teams. Writes data/trainers/parties.asm and tools/hack/data/trainer_teams.txt (the changes).
"""
import hashlib
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
import sv_tms  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
PARTIES = os.path.join(ROOT, 'data', 'trainers', 'parties.asm')
ORIGINAL = os.path.join(ROOT, 'tools', 'hack', 'data', 'parties_original.asm')
REPORT = os.path.join(ROOT, 'tools', 'hack', 'data', 'trainer_teams.txt')

LEADER_TYPES = {
    'FALKNER': ['FLYING'], 'BUGSY': ['BUG'], 'WHITNEY': ['NORMAL', 'FAIRY'], 'MORTY': ['GHOST'],
    'CHUCK': ['FIGHTING'], 'JASMINE': ['STEEL'], 'PRYCE': ['ICE'], 'CLAIR': ['DRAGON'],
    'WILL': ['PSYCHIC_TYPE'], 'KOGA': ['POISON'], 'BRUNO': ['FIGHTING'], 'KAREN': ['DARK'],
    'CHAMPION': ['DRAGON'], 'BROCK': ['ROCK'], 'MISTY': ['WATER'], 'LT_SURGE': ['ELECTRIC'],
    'ERIKA': ['GRASS'], 'JANINE': ['POISON'], 'SABRINA': ['PSYCHIC_TYPE'], 'BLAINE': ['FIRE'],
}
BOSSES = set(LEADER_TYPES) | {'RIVAL1', 'RIVAL2', 'RED', 'BLUE', 'EXECUTIVEM', 'EXECUTIVEF'}
KEEP_SPECIES = {'RED', 'KIMONO_GIRL', 'SAGE', 'TWINS', 'PKMN_TRAINER', 'MYSTICALMAN', 'POKEMON_PROF'}
STARTER_LINES = {'CHIKORITA', 'BAYLEEF', 'MEGANIUM', 'CYNDAQUIL', 'QUILAVA', 'TYPHLOSION',
                 'TOTODILE', 'CROCONAW', 'FERALIGATR'}
LEGENDARY = {'REGIROCK', 'REGICE', 'REGISTEEL', 'LATIAS', 'LATIOS', 'KYOGRE', 'GROUDON', 'RAYQUAZA',
             'JIRACHI', 'DEOXYS'}
# badges the player has when meeting each boss
LEADER_BADGES = {'FALKNER': 0, 'BUGSY': 1, 'WHITNEY': 2, 'MORTY': 3, 'CHUCK': 4, 'JASMINE': 5, 'PRYCE': 6,
                 'CLAIR': 7, 'WILL': 8, 'KOGA': 8, 'BRUNO': 8, 'KAREN': 8, 'CHAMPION': 8, 'LT_SURGE': 8,
                 'SABRINA': 9, 'MISTY': 9, 'ERIKA': 10, 'JANINE': 11, 'BROCK': 12, 'BLAINE': 13, 'BLUE': 15,
                 'RED': 16}
BOOSTER_EFFECT = {'NORMAL': 'HELD_NORMAL_BOOST', 'FIGHTING': 'HELD_FIGHTING_BOOST', 'FLYING': 'HELD_FLYING_BOOST',
                  'POISON': 'HELD_POISON_BOOST', 'GROUND': 'HELD_GROUND_BOOST', 'ROCK': 'HELD_ROCK_BOOST',
                  'BUG': 'HELD_BUG_BOOST', 'GHOST': 'HELD_GHOST_BOOST', 'FIRE': 'HELD_FIRE_BOOST',
                  'WATER': 'HELD_WATER_BOOST', 'GRASS': 'HELD_GRASS_BOOST', 'ELECTRIC': 'HELD_ELECTRIC_BOOST',
                  'PSYCHIC_TYPE': 'HELD_PSYCHIC_BOOST', 'ICE': 'HELD_ICE_BOOST', 'DRAGON': 'HELD_DRAGON_BOOST',
                  'DARK': 'HELD_DARK_BOOST', 'STEEL': 'HELD_STEEL_BOOST', 'FAIRY': 'HELD_FAIRY_BOOST'}
SETUP = {'ATTACK_UP_2': 'phys', 'BULK_UP': 'phys', 'DRAGON_DANCE': 'phys', 'SWORDS_DANCE': 'phys',
         'SP_ATK_UP_2': 'spec', 'CALM_MIND': 'spec', 'QUIVER_DANCE': 'spec', 'TAIL_GLOW': 'spec'}
UTILITY = ['HEAL', 'MOONLIGHT', 'MORNING_SUN', 'SYNTHESIS', 'TOXIC', 'PARALYZE', 'BURN', 'SLEEP', 'YAWN',
           'STEALTH_ROCK', 'SPIKES', 'LEECH_SEED', 'REFLECT', 'LIGHT_SCREEN', 'CONFUSE', 'ATTRACT']
NOT_STATUS = {'REST', 'SLEEP_TALK', 'SNORE'}   # (Rest only as a last resort)
BAD_ATTACKS = {'SELFDESTRUCT': 0.3, 'MISTY_EXPLOSION': 0.3, 'HYPER_BEAM': 0.4, 'SKULL_BASH': 0.6,
               'SOLARBEAM': 0.6, 'RAZOR_WIND': 0.5, 'SKY_ATTACK': 0.6, 'METEOR_BEAM': 0.7, 'FLY': 0.8,
               'OHKO': 0.3, 'DREAM_EATER': 0.3, 'FOCUS_PUNCH': 0.5, 'BIDE': 0.2, 'COUNTER': 0.2,
               'MIRROR_COAT': 0.2, 'METAL_BURST': 0.2, 'FUTURE_SIGHT': 0.6, 'RAMPAGE': 0.8, 'ROLLOUT': 0.5,
               'FAKE_OUT': 0.5, 'UPPER_HAND': 0.3, 'POLTERGEIST': 0.6, 'FLING': 0.3, 'STATIC_DAMAGE': 0.4,
               'LEVEL_DAMAGE': 0.7, 'SUPER_FANG': 0.6, 'FINAL_GAMBIT': 0.2, 'ENDEAVOR': 0.3, 'SNORE': 0.2,
               'DOUBLE_HIT': 1.6, 'MULTI_HIT': 2.5, 'TRIPLE_KICK': 3.0, 'POISON_MULTI_HIT': 1.6,
               'SCALE_SHOT': 2.5, 'TWISTER': 1.0, 'PRESENT': 0.4, 'MAGNITUDE': 0.9, 'FRUSTRATION': 0.5,
               'RETURN': 0.8, 'HIDDEN_POWER': 0.7, 'BEAT_UP': 0.3}


def read(path):
    return open(path, encoding='utf-8', newline='').read().replace('\r\n', '\n')


def h(*parts):
    return int(hashlib.md5('/'.join(str(p) for p in parts).encode()).hexdigest()[:8], 16)


# ---------------------------------------------------------------- game data

def species_data():
    consts = re.findall(r'^\s*const (\w+)', read(os.path.join(ROOT, 'constants', 'pokemon_constants.asm'))
                        .split('NUM_POKEMON')[0], re.M)
    files = re.findall(r'INCLUDE "data/pokemon/base_stats/(\w+)\.asm"',
                       read(os.path.join(ROOT, 'data', 'pokemon', 'base_stats.asm'))
                       + read(os.path.join(ROOT, 'data', 'pokemon', 'base_stats_hoenn.asm')))
    out = {}
    for n, (c, f) in enumerate(zip(consts, files), 1):
        s = read(os.path.join(ROOT, 'data', 'pokemon', 'base_stats', f + '.asm'))
        stats = [int(x) for x in re.search(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\n', s).groups()]
        types = re.search(r'db (\w+), (\w+) ; type', s).groups()
        tm = re.search(r'\ttmhm ?([^\n;]*)', s).group(1).strip()
        out[c] = dict(num=n, stats=stats, types=sorted(set(types), key=types.index),
                      tmhm=set(x for x in tm.split(', ') if x), evos=[], learn=[], pre=None)
    for region in ('kanto', 'johto', 'hoenn'):
        s = read(os.path.join(ROOT, 'data', 'pokemon', 'evos_attacks_%s.asm' % region))
        for block in re.split(r'\n(?=\w+EvosAttacks:)', s):
            m = re.match(r'(\w+)EvosAttacks:', block)
            if not m:
                continue
            label = m.group(1)
            sp = next((c for c in out if c.replace('_', '').lower() == label.replace('_', '').lower()), None)
            if sp is None:
                continue
            for e in re.finditer(r'\tdbb+w EVOLVE_(\w+), (\w+)(?:, \w+)?, (\w+)', block):
                kind, param, to = e.groups()
                lvl = int(param) if kind == 'LEVEL' else {'ITEM': 25, 'HAPPINESS': 20, 'TRADE': 40,
                                                            'STAT': int(param) if param.isdigit() else 20,
                                                            'PERSONALITY': 7}.get(kind, 30)
                out[sp]['evos'].append((to, lvl))
            for e in re.finditer(r'\tdbw (\w+), (\w+)', block):
                lv, mv = e.groups()
                out[sp]['learn'].append((0 if lv == 'EVOLUTION_MOVE' else int(lv), mv))
    for c, d in out.items():
        for to, lvl in d['evos']:
            if to in out and out[to]['pre'] is None:
                out[to]['pre'] = (c, lvl)
    for c, d in out.items():
        stage, x, minlv = 1, c, 1
        while out[x]['pre']:
            p, lvl = out[x]['pre']
            minlv = max(minlv, lvl)
            stage += 1
            x = p
        d['stage'], d['min_level'] = stage, minlv
        d['last_stage'] = not d['evos']
        d['evolves_at'] = min((lvl for _, lvl in d['evos']), default=None)
    return out


def item_effects():
    s = read(os.path.join(ROOT, 'data', 'items', 'attributes.asm'))
    out = {}
    for m in re.finditer(r'; (\w+)\n\titem_attribute \d+, (HELD_\w+), (\d+)', s):
        out.setdefault(m.group(2), []).append(m.group(1))
    return out


# ---------------------------------------------------------------- parties

def parse_parties(text):
    """[(class, index, name, type, [mon], (start, end))]; mon = dict(level, species, item, moves)"""
    parties = []
    for m in re.finditer(r'\tnext_list_item ; (\w+) \((\d+)\)\n\tdb "([^"]*)", TRAINERTYPE_(\w+)\n(.*?)\tdb -1 ; end\n',
                         text, re.S):
        cls, idx, name, ttype, body = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)
        lines = [l.strip() for l in body.strip('\n').split('\n') if l.strip()]
        mons, i = [], 0
        while i < len(lines):
            level = int(lines[i].split()[1].split(';')[0])
            species = lines[i + 1].split()[1]
            i += 2
            item = moves = None
            if 'ITEM' in ttype:
                item = lines[i].split()[1]
                i += 1
            if 'MOVES' in ttype:
                moves = [x.strip() for x in lines[i][3:].split(';')[0].split(',')]
                i += 1
            mons.append(dict(level=level, species=species, item=item, moves=moves))
        parties.append(dict(cls=cls, idx=idx, name=name, type=ttype, mons=mons, span=(m.start(), m.end())))
    return parties


def party_text(p):
    out = ['\tnext_list_item ; %s (%d)' % (p['cls'], p['idx']), '\tdb "%s", TRAINERTYPE_%s' % (p['name'], p['type'])]
    for mon in p['mons']:
        out.append('\tdb %d' % mon['level'])
        out.append('\tdw %s' % mon['species'])
        if 'ITEM' in p['type']:
            out.append('\tdb %s' % (mon['item'] or 'NO_ITEM'))
        if 'MOVES' in p['type']:
            mv = (mon['moves'] or []) + ['NO_MOVE'] * 4
            out.append('\tdw %s' % ', '.join(mv[:4]))
    out.append('\tdb -1 ; end')
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- choices

def badges_for(p):
    if p['cls'] in LEADER_BADGES:
        return LEADER_BADGES[p['cls']]
    top = max(m['level'] for m in p['mons'])
    for lv, b in ((12, 0), (18, 1), (21, 2), (26, 3), (31, 4), (33, 5), (36, 6), (40, 7), (47, 8)):
        if top < lv:
            return b
    return min(16, 8 + (top - 46) // 2)


def stage_for_level(sp, level, S):
    """the form of sp's line a trainer would have at this level"""
    x = sp
    while True:
        evo = [(to, lvl) for to, lvl in S[x]['evos'] if to in S]
        if not evo:
            return x
        to, lvl = evo[h(sp, level) % len(evo)]
        if level >= lvl + 3:
            x = to
        else:
            return x


def gen3_choice(want_types, like, level, S, used, taken, seed):
    """a Gen 3 Pokémon of want_types for this level, close to the one it replaces"""
    cands = []
    for c, d in S.items():
        if not (252 <= d['num'] <= 386) or c in LEGENDARY or c in ('SHEDINJA',) or c in taken:
            continue
        if d['pre'] and S[d['pre'][0]]['num'] >= 252 and False:
            pass
        form = stage_for_level(c, level, S)
        if form != c or d['min_level'] > level:
            continue
        match = len(set(d['types']) & set(want_types))
        if not match:
            continue
        same = len(set(d['types']) & set(S[like]['types']))
        stage_diff = abs(d['stage'] - S[like]['stage']) + (0 if d['last_stage'] == S[like]['last_stage'] else 1)
        # shares a type with the one it replaces first, then fits the class's theme, then not
        # already used much (so one Pokémon doesn't take over a class), then a similar stage
        cands.append((-(same > 0), -match, used.get(c, 0) // 4, -same, stage_diff, h(seed, c), c))
    cands.sort()
    return cands[0][-1] if cands else None


def class_types(parties, S):
    out = {}
    for p in parties:
        for m in p['mons']:
            for t in S[m['species']]['types']:
                out.setdefault(p['cls'], {}).setdefault(t, 0)
                out[p['cls']][t] += 1
    res = {}
    for cls, counts in out.items():
        if cls in LEADER_TYPES:
            res[cls] = LEADER_TYPES[cls]
            continue
        total = sum(counts.values())
        top = sorted(counts, key=lambda t: -counts[t])
        res[cls] = [t for t in top if counts[t] * 5 >= total][:3] or top[:1]
    return res


def tm_moves_by_badges(S):
    sets = {}
    for l in read(os.path.join(ROOT, 'tools', 'hack', 'data', 'sv_tm_numbers.txt')).split('\n')[1:]:
        m = re.match(r'TM\d+ .+ \(SV TM\d+\) set (\d+) \d+', l)
        if m:
            sets.setdefault(int(m.group(1)), []).append(l)
    consts = re.findall(r'^\s*add_svtm\s+(\w+)', read(os.path.join(ROOT, 'constants', 'item_constants.asm')), re.M)
    set_of = {}
    for i, l in enumerate([l for l in read(os.path.join(ROOT, 'tools', 'hack', 'data', 'sv_tm_numbers.txt')).split('\n')[1:] if l]):
        set_of[consts[i]] = int(re.search(r' set (\d+) ', l).group(1))
    crystal = set(re.findall(r'^\s*add_tm\s+(\w+)', read(os.path.join(ROOT, 'constants', 'item_constants.asm')), re.M))
    return set_of, crystal


def pick_moves(sp, level, badges, original, S, MT, sv_set, crystal):
    d = S[sp]
    pool = set()
    # level-up moves of the line up to this level
    x = sp
    while x:
        pool |= {mv for lv, mv in S[x]['learn'] if lv <= level}
        x = S[x]['pre'][0] if S[x]['pre'] else None
    for mv in d['tmhm']:
        if mv in sv_set and sv_set[mv] <= badges:
            pool.add(mv)
        elif mv in crystal and MT[mv][1] <= 80 and badges >= 6 or mv in crystal and badges >= 8:
            pool.add(mv)   # (Crystal's TMs: weaker ones from 6 badges, the rest from 8)
    pool |= {mv for mv in (original or []) if mv in MT}
    pool = {mv for mv in pool if mv in MT}
    atk, spa = d['stats'][1], d['stats'][4]
    phys = atk >= spa

    def score(mv):
        eff, power, typ, acc, cat = MT[mv]
        if cat == 'STATUS':
            return 0
        if power == 1:
            power = 65
        s = power * min(acc, 100) / 100
        s *= BAD_ATTACKS.get(eff, 1.0)
        if typ in d['types']:
            s *= 1.5
        if (cat == 'PHYSICAL') != phys:
            s *= 0.6
        return s
    attacks = sorted((mv for mv in pool if MT[mv][4] != 'STATUS'), key=lambda mv: (-score(mv), mv))
    chosen, types = [], set()
    for t in d['types']:
        best = next((mv for mv in attacks if MT[mv][2] == t and mv not in chosen), None)
        if best:
            chosen.append(best)
            types.add(t)
    for mv in attacks:
        if len(chosen) >= 3:
            break
        if mv not in chosen and MT[mv][2] not in types:
            chosen.append(mv)
            types.add(MT[mv][2])
    status = sorted(mv for mv in pool if MT[mv][4] == 'STATUS')
    best_status = None
    for mv in status:
        eff = MT[mv][0]
        if SETUP.get(eff) == ('phys' if phys else 'spec'):
            best_status = mv
            break
    if not best_status:
        for want in UTILITY:
            best_status = next((mv for mv in sorted(status) if MT[mv][0] == want and mv not in NOT_STATUS), None)
            if best_status:
                break
    if best_status and len(chosen) < 4:
        chosen.append(best_status)
    for mv in attacks:
        if len(chosen) >= 4:
            break
        if mv not in chosen:
            chosen.append(mv)
    if not chosen:
        chosen = (original or [])[:4]
    return chosen[:4]


def last_levelup(sp, level, S):
    moves = []
    for lv, mv in S[sp]['learn']:
        if lv <= level and mv not in moves:
            moves.append(mv)
    return moves[-4:] if moves else ['TACKLE']


def main():
    dry = '--dry' in sys.argv
    if not os.path.exists(ORIGINAL):
        shutil.copy(PARTIES, ORIGINAL)
    text = read(ORIGINAL)
    S = species_data()
    MT = sv_tms.move_table()
    items = item_effects()
    sv_set, crystal = tm_moves_by_badges(S)
    parties = parse_parties(text)
    themes = class_types(parties, S)
    used, report = {}, []
    for p in parties:
        cls, mons = p['cls'], p['mons']
        boss = cls in BOSSES
        badges = badges_for(p)
        changed = []
        # ---- Gen 3 swaps
        if cls not in KEEP_SPECIES and mons:
            n = len(mons)
            if n == 1:
                k = 1 if h(cls, p['idx']) % 3 == 0 and not boss else 0
            else:
                k = 2 if n >= 5 else 1
            slots = [i for i in range(n) if not (boss and i == n - 1) and mons[i]['species'] not in STARTER_LINES
                     and S[mons[i]['species']]['num'] < 252]
            slots.sort(key=lambda i: (mons[i]['level'], h(cls, p['idx'], i)))
            taken = {m['species'] for m in mons}
            for i in slots[:k]:
                old = mons[i]['species']
                new = gen3_choice(themes.get(cls, S[old]['types']), old, mons[i]['level'], S, used, taken,
                                  (cls, p['idx'], i))
                if new:
                    used[new] = used.get(new, 0) + 1
                    taken.add(new)
                    mons[i]['species'] = new
                    changed.append((i, old, new))
                    if 'MOVES' in p['type'] and not boss:
                        mons[i]['moves'] = last_levelup(new, mons[i]['level'], S)
                    elif boss:
                        mons[i]['moves'] = None   # (not the replaced Pokémon's moves)
        # ---- boss movesets and items
        if boss:
            if p['type'] in ('NORMAL', 'ITEM'):
                pass
            p['type'] = 'ITEM_MOVES'
            order = sorted(range(len(mons)), key=lambda i: -mons[i]['level'] * 10 - i)
            for i, mon in enumerate(mons):
                mon['moves'] = pick_moves(mon['species'], mon['level'], badges, mon['moves'], S, MT, sv_set, crystal)
            for rank, i in enumerate(order):
                mon = mons[i]
                if rank == 0:
                    stab = [mv for mv in mon['moves'] if MT[mv][4] != 'STATUS' and MT[mv][2] in S[mon['species']]['types']]
                    strongest = max(stab or [mv for mv in mon['moves'] if MT[mv][4] != 'STATUS'],
                                    key=lambda mv: MT[mv][1], default=None)
                    boost = items.get(BOOSTER_EFFECT.get(MT[strongest][2] if strongest else '', ''), [])
                    mon['item'] = 'BERRY' if badges == 0 else (boost[0] if boost else 'LEFTOVERS')
                elif rank == 1 and badges >= 4:
                    mon['item'] = 'LEFTOVERS'
                else:
                    mon['item'] = 'GOLD_BERRY' if badges >= 5 else 'BERRY'
        report.append('%-12s %-10s (%2d badges) %s' % (cls, p['name'], badges, '; '.join(
            ('%s L%d%s%s' % (m['species'] + (' (was %s)' % next(o for j, o, n_ in changed if j == i)
                                               if any(j == i for j, _, _ in changed) else ''),
                              m['level'], (' @' + m['item']) if m['item'] and m['item'] != 'NO_ITEM' else '',
                              (' [' + ', '.join(x for x in m['moves'] if x != 'NO_MOVE') + ']')
                              if boss and m['moves'] else ''))
            for i, m in enumerate(mons))))
    # write
    out, last = [], 0
    for p in parties:
        a, b = p['span']
        out.append(text[last:a])
        out.append(party_text(p))
        last = b
    out.append(text[last:])
    new_text = ''.join(out)
    open(REPORT, 'w', encoding='utf-8', newline='\n').write(
        'Trainer teams (tools/hack/trainer_teams.py): "(was X)" = a Generation 3 swap\n' + '\n'.join(report) + '\n')
    if not dry:
        open(PARTIES, 'w', encoding='utf-8', newline='\n').write(new_text)
    n_swaps = sum(r.count('(was ') for r in report)
    print('%d teams; %d Gen 3 swaps; %d boss teams with movesets and items' % (len(parties), n_swaps,
                                                                              sum(p['cls'] in BOSSES for p in parties)))


def check():
    """Checks data/trainers/parties.asm: every Pokémon exists, every move is real and is one the
    Pokémon could know at that level (its line's level-up moves, its TMs/HMs, or the move the
    original trainer gave that same Pokémon), and every held item is real. Exit 1 on a problem."""
    S = species_data()
    MT = sv_tms.move_table()
    item_names = set(re.findall(r'^\s*const (\w+)', read(os.path.join(ROOT, 'constants', 'item_constants.asm')), re.M))
    orig = {(p['cls'], p['idx']): p for p in parse_parties(read(ORIGINAL))}
    bad, n = [], 0
    for p in parse_parties(read(PARTIES)):
        o = orig.get((p['cls'], p['idx']))
        for i, mon in enumerate(p['mons']):
            n += 1
            sp, where = mon['species'], '%s (%d) #%d %s' % (p['cls'], p['idx'], i + 1, mon['species'])
            if sp not in S:
                bad.append(where + ': no such Pokémon')
                continue
            if mon['item'] and mon['item'] not in item_names:
                bad.append(where + ': no such item ' + mon['item'])
            legal = set(S[sp]['tmhm'])
            x = sp
            while x:
                legal |= {mv for lv, mv in S[x]['learn'] if lv <= mon['level']}
                x = S[x]['pre'][0] if S[x]['pre'] else None
            if o and i < len(o['mons']) and o['mons'][i]['species'] == sp:
                legal |= set(o['mons'][i]['moves'] or [])
            for mv in mon['moves'] or []:
                if mv == 'NO_MOVE':
                    continue
                if mv not in MT:
                    bad.append('%s: no such move %s' % (where, mv))
                elif mv not in legal:
                    bad.append('%s L%d: can\'t know %s' % (where, mon['level'], mv))
            if mon['moves'] is not None and all(mv == 'NO_MOVE' for mv in mon['moves']):
                bad.append(where + ': no moves')
    print('\n'.join(bad) if bad else 'all %d trainer Pokémon, moves and items are fine' % n)
    return 1 if bad else 0


if __name__ == '__main__':
    if 'check' in sys.argv[1:]:
        sys.exit(check())
    main()
