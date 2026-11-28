#!/usr/bin/env python3
"""
Generic quests for the rumour boards (hack), used by tools/hack/quests.py: GENERIC_PER_BOARD
ready-made small quests per board, built from templates around the board's own area (its
people, routes, wild Pokémon and trainers). A board slot's daily seed picks one of them
(engine/events/quests.asm). They're Quest objects like the boards' own notes, so the same
step engine runs them; two step kinds are only theirs:
  KO <SPECIES> <MAP> <count>      knock out that many of a wild Pokémon there
  EGG Map:label <SPECIES> [MOVE]  hand over an Egg of that Pokémon (that knows that move)
Kinds: deliver, show, battle, find, exterminate, silly situations, breeding.
"""
import os
import random
import re
import textwrap

import route_benches as rb

ROOT = rb.ROOT
PER_BOARD = 32
MIX = ['DELIVER'] * 5 + ['SHOW'] * 5 + ['BATTLE'] * 4 + ['FIND'] * 4 + ['KO'] * 5 + ['SILLY'] * 6 + ['BREED'] * 3

COMMON = ['POTION', 'SUPER_POTION', 'ANTIDOTE', 'PARLYZ_HEAL', 'AWAKENING', 'REPEL', 'POKE_BALL',
          'GREAT_BALL', 'ESCAPE_ROPE', 'FULL_HEAL', 'FRESH_WATER', 'SODA_POP', 'LEMONADE', 'BERRY']
UNCOMMON = ['ULTRA_BALL', 'HYPER_POTION', 'REVIVE', 'MAX_REPEL', 'ETHER', 'SUPER_REPEL', 'X_ATTACK',
            'X_DEFEND', 'X_SPEED', 'GOLD_BERRY', 'MOOMOO_MILK']
RARE_BALLS = ['LEVEL_BALL', 'LURE_BALL', 'MOON_BALL', 'FRIEND_BALL', 'HEAVY_BALL', 'LOVE_BALL', 'FAST_BALL']
GIFTS = ['POTION', 'ANTIDOTE', 'REPEL', 'POKE_BALL', 'FRESH_WATER', 'SODA_POP', 'LEMONADE', 'BERRY',
         'ESCAPE_ROPE', 'AWAKENING']
LOST = ['lunchbox', 'lucky hat', 'glasses', 'house key', 'notebook', 'POKé DOLL', 'scarf', 'whistle',
        'compass', 'bracelet', 'sketchbook', 'fishing lure']

NOUNS = {
    'FISHER': 'fisher', 'FISHING_GURU': 'fishing guru', 'TEACHER': 'teacher', 'GRAMPS': 'old man',
    'GRANNY': 'old woman', 'POKEFAN_M': 'man', 'POKEFAN_F': 'woman', 'COOLTRAINER_M': 'trainer',
    'COOLTRAINER_F': 'trainer', 'LASS': 'girl', 'YOUNGSTER': 'boy', 'BUG_CATCHER': 'bug catcher',
    'SUPER_NERD': 'collector', 'GENTLEMAN': 'gentleman', 'SAILOR': 'sailor', 'SCIENTIST': 'scientist',
    'BLACK_BELT': 'black belt', 'TWIN': 'girl', 'GAMEBOY_KID': 'kid', 'STANDING_YOUNGSTER': 'boy',
    'OFFICER': 'officer', 'ROCKER': 'guy', 'SWIMMER_GUY': 'swimmer', 'SWIMMER_GIRL': 'swimmer',
    'BEAUTY': 'lady', 'GYM_GUIDE': 'guide', 'PHARMACIST': 'man', 'SAGE': 'sage', 'BIKER': 'biker',
    'JANINE_IMPERSONATOR': 'girl', 'RECEPTIONIST': 'clerk', 'CLERK': 'clerk', 'CHANNELER': 'woman',
    'KIMONO_GIRL': 'dancer', 'MOM': 'woman', 'GRAMPS2': 'old man',
}
SKIP_LABELS = ('Aide', 'Eusine', 'Bill', 'Chris', 'Nurse', 'ObjectEvent', 'Link', 'Elm', 'Kurt',
               'Rival', 'Lance', 'Clair', 'Mom', 'Oak', 'Copycat', 'Fuji', 'NameRater', 'DayCare')

SILLY = [
    ('STARING SLOWPOKE', 'My SLOWPOKE stares at the sea all day.',
     'VISIT', 'My SLOWPOKE has stared at {place} for three days. Could you go look at what it sees?',
     'Just wind and grass. Nothing scary out here.', 'Nothing there? Then it is just thinking. Thanks!'),
    ('A BERRY A DAY', 'Someone leaves a BERRY at my door.',
     'VISIT', 'Every morning a BERRY sits on my doorstep. I bet a POKéMON from {place} leaves it. Go see?',
     'Little paw prints and BERRY juice. A shy POKéMON lives around here!', 'A shy POKéMON? How sweet! Here, for your trouble.'),
    ('KING NEEDS A CROWN', 'My MAGIKARP KING needs a crown.',
     'GIVE', 'I named my MAGIKARP KING. A king needs a crown! Bring me a {item}, it is shiny enough.',
     'Perfect! KING looks so royal now. Splash! Take this!', ''),
    ('A BACKFLIP?', 'Grandpa saw a POKéMON do a backflip.',
     'VISIT', 'Grandpa swears a POKéMON did a backflip on {place}. Go prove him wrong, please.',
     'Hm? A POKéMON just flipped over a rock… Grandpa was right!', 'It really flipped? Don\'t tell Grandpa I doubted him! Thanks.'),
    ('HEADACHE HELP', 'My PSYDUCK has a headache. Me too.',
     'GIVE', 'My PSYDUCK has a headache, and now so do I. Bring a {item}, it helps us both.',
     'Ahh, much better. PSYDUCK says thanks too. Probably.', ''),
    ('TOO QUIET', 'It is too quiet out there.',
     'VISIT', 'It is way too quiet on {place} lately. Could you check that nothing strange is going on?',
     'Birds singing, POKéMON playing. It is just a calm day.', 'Just a calm day? Phew. I worry too much. Thanks!'),
    ('SODA EMERGENCY', 'Urgent: I need a drink!',
     'GIVE', 'I trained all day and forgot to bring a drink! Please, a {item}, quick!',
     'Gulp gulp… Ahh! You saved me! Take this!', ''),
    ('SHOW-OFF CONTEST', 'Who has a cute {species}?',
     'SHOW', 'My friend says nobody here has a cute {species}. Show me one so I can win the argument!',
     'Ha! That {species} is adorable. I win! Here, a prize for you.', ''),
    ('LOST IN THOUGHT', 'I forgot why I came here.',
     'VISIT', 'I walked out to {place} and forgot why. Could you go there and see if it jogs my memory?',
     'You look around. A lost picnic blanket! That must be it.', 'My picnic blanket! That is why I went. Thanks!'),
    ('A SNEEZING TREE', 'A tree sneezed at me!',
     'VISIT', 'A tree on {place} sneezed at me. Trees do not sneeze! Go and look.',
     'A POKéMON was hiding in the leaves and sneezing. Bless you!', 'A POKéMON in the tree? That explains it! Thanks.'),
    ('MOVING BOULDER', 'A rock keeps moving by itself.',
     'VISIT', 'There is a rock on {place} that moves a little every night. Is it a POKéMON?',
     'The rock yawns and rolls over. Definitely a POKéMON napping.', 'A napping POKéMON? I will tiptoe past from now on.'),
    ('PICNIC FOR ONE', 'My picnic needs one more thing.',
     'GIVE', 'I packed a picnic but forgot the best part: a {item}. Could you bring one?',
     'Now it is a real picnic! Share this with your POKéMON.', ''),
    ('A POKéMON PEN PAL', 'I want to meet a {species}.',
     'SHOW', 'I have read all about {species} but never met one. Could you show me yours?',
     'Wow, a real {species}! It is even better than in books. Thank you!', ''),
    ('NIGHT NOISES', 'Strange noises at night!',
     'VISIT', 'Something goes boing, boing on {place} every night. Please go find out what!',
     'A POKéMON bouncing on its tail in the moonlight. Boing!', 'Just a bouncing POKéMON? I can sleep now. Thanks!'),
    ('LUCKY CHARM', 'I need a lucky charm.',
     'GIVE', 'I have a big battle soon and need a lucky charm. Any {item} will do!',
     'I feel luckier already! If I win, it is thanks to you.', ''),
    ('WHERE IS SPOT?', 'Have you seen my POKéMON SPOT?',
     'VISIT', 'My POKéMON SPOT ran off toward {place}. It comes back when it is ready, but can you check?',
     'SPOT is chasing butterflies. It looks happy and heads home.', 'SPOT came home tired and happy. Thank you for checking!'),
    ('POKéMON PORTRAIT', 'Painter wants a {species} model.',
     'SHOW', 'I paint POKéMON, and I need a {species} to sit for me. Will yours pose?',
     'Hold still… perfect! A masterpiece. Here is your model fee.', ''),
    ('THE BIG NAP', 'My SNORLAX friend will not wake up.',
     'GIVE', 'My friend has been napping for hours. A {item} might wake them. Got one?',
     'Ah! They are awake! Thanks, we were going to be late.', ''),
    ('THE ECHO', 'Who keeps copying my voice?',
     'VISIT', 'Every time I shout on {place}, something shouts back wrong. Who is it?',
     'You shout. Something giggles and runs off. A prankster POKéMON!', 'A prankster POKéMON! I knew it was not a ghost. Thanks!'),
    ('ROCK PAPER', 'Help me win rock-paper-scissors.',
     'SHOW', 'My friend always wins at rock-paper-scissors. Maybe a {species} can teach me. Show me yours?',
     'I see… it always picks rock. Now I will win! Here!', ''),
    ('TOO MANY BERRIES', 'Help! Too many BERRIES!',
     'VISIT', 'The trees on {place} dropped so many BERRIES I cannot carry them. Go look, take some home!',
     'BERRIES everywhere! Wild POKéMON are having a feast.', 'The POKéMON ate them all? That is a happy ending. Thanks!'),
    ('A GIFT FOR MOM', 'I need a gift for my mom.',
     'GIVE', 'It is my mom\'s birthday and I have no gift! A {item} would make her smile.',
     'She will love it! Thank you so much. Here, take this.', ''),
    ('BEST FRIENDS', 'Is a {species} a good friend?',
     'SHOW', 'I want a POKéMON friend. Is a {species} nice? Show me yours, please!',
     'It is so friendly! I want one now. Thanks for showing me!', ''),
    ('FOOTPRINT MYSTERY', 'Giant footprints?!',
     'VISIT', 'There are huge footprints on {place}! Could you see what made them?',
     'The footprints lead to a tiny POKéMON wearing big leaves on its feet.', 'Tiny feet in big leaves? Ha! Mystery solved. Thanks!'),
]


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def camel_to_place(label):
    label = re.sub(r'B?\d+F$', '', label)
    s = re.sub(r'Pokecenter1F$', ' CENTER', label)
    s = re.sub(r'(City|Town|Island)$', '', s)
    s = re.sub(r'([a-z])([A-Z0-9])', r'\1 \2', s)
    s = re.sub(r'([0-9])([A-Z])', r'\1 \2', s)
    s = re.sub(r'\b(B?\d+F)\b', '', s)
    return ' '.join(s.split()).upper()


def species_name(const):
    const = re.sub(r'_(ALOLA|GALAR|HISUI|PALDEA)(_\w+)?$', '', const)
    return {'MR_MIME': 'MR.MIME', 'FARFETCH_D': "FARFETCH'D", 'MIME_JR': 'MIME JR.', 'HO_OH': 'HO-OH',
            'PORYGON_Z': 'PORYGON-Z', 'MR_RIME': 'MR.RIME'}.get(const, const.replace('_', ' '))


def place_phrase(label):
    """where someone at map LABEL is: "on ROUTE 30", "in the CHERRYGROVE CENTER", "in a
    CHERRYGROVE house", "in the ROUTE 29 gate", "in CHERRYGROVE", "in UNION CAVE" """
    words = re.findall(r'[A-Z][a-z]*|\d+', label)
    if label.endswith('Pokecenter1F'):
        return 'in the %s CENTER' % camel_to_place(label[:-len('Pokecenter1F')])
    if re.search(r'Gate$', label):
        first = re.match(r'(Route\d+)', label)
        return 'in the %s gate' % (camel_to_place(first.group(1)) if first else camel_to_place(label[:-4]))
    if re.search(r'(House|Mart|Shop|Kiln|Cafe|Room|Hall|Apartment|Mansion\d*F?)\b|House', label):
        return 'in a %s house' % words[0].upper()
    if label.startswith('Route'):
        return 'on %s' % camel_to_place(label)
    return 'in %s' % camel_to_place(label)


def fit_hint(template, forms, *rest):
    """template % (form, ...) with the fullest person form that fits a note (3 lines of 15)"""
    for f in forms:
        text = articles(template % ((f,) + rest))
        if len(textwrap.wrap(text, 15)) <= 3:
            return text
    return articles(template % ((forms[-1],) + rest))


def articles(t, caps=False):
    """"a ARON" -> "an ARON" (in a title in capitals: "A ARON" -> "AN ARON")"""
    if caps:
        return re.sub(r'\bA ([AEIOU][A-Z])', r'AN \1', t)
    return re.sub(r'\b([Aa]) ([AEIOU][A-Z])', lambda m: ('An ' if m.group(1) == 'A' else 'an ') + m.group(2), t)


class World:
    def __init__(self):
        self.consts = re.findall(r'\tconst (\w+)', read('constants', 'pokemon_constants.asm'))
        item_consts = re.findall(r'\tconst (\w+)', read('constants', 'item_constants.asm'))
        names = re.findall(r'\tli "([^"]*)"', read('data', 'items', 'names.asm'))
        self.item_names = dict(zip(item_consts[1:], names))
        classes = re.findall(r'\ttrainerclass (\w+)', read('constants', 'trainer_constants.asm'))
        cnames = re.findall(r'\tli "([^"]*)"', read('data', 'trainers', 'class_names.asm'))
        self.class_names = dict(zip(classes[1:], cnames))
        self.wild = {}
        for f in ('johto_grass', 'kanto_grass'):
            for m in re.finditer(r'def_grass_wildmons (\w+)\n(.*?)end_grass_wildmons', read('data', 'wild', f + '.asm'), re.S):
                self.wild.setdefault(m.group(1), set()).update(re.findall(r'dbw \d+, (\w+)', m.group(2)))
        evolved = set(re.findall(r'\tevo_data [^\n]*?, (\w+)\s*$', read('data', 'pokemon', 'evos_attacks.asm'), re.M))
        for f in os.listdir(os.path.join(ROOT, 'data', 'pokemon')):
            if f.startswith('evos_attacks') and f.endswith('.asm'):
                evolved |= set(re.findall(r'\tevo_data [^\n]*?, (\w+)\s*$', read('data', 'pokemon', f), re.M))
        self.evolved = evolved
        self.no_eggs = set()
        for f in os.listdir(os.path.join(ROOT, 'data', 'pokemon', 'base_stats')):
            if 'EGG_NONE, EGG_NONE' in read('data', 'pokemon', 'base_stats', f):
                self.no_eggs.add(f[:-4].upper())
        self.egg_moves = {}
        for f in os.listdir(os.path.join(ROOT, 'data', 'pokemon')):
            if f.startswith('egg_moves') and f.endswith('.asm'):
                for m in re.finditer(r'^(\w+)EggMoves:\n((?:\tdw [^\n]*\n)+)', read('data', 'pokemon', f), re.M):
                    moves = [x for x in re.findall(r'\tdw (\w+)', m.group(2)) if x not in ('-1',)]
                    self.egg_moves[m.group(1).lower()] = moves

    def person(self, key):
        """(forms, long) for the person at Map:label: forms from fullest to shortest, for hints
        ("the man on ROUTE 30", "the man"), long for dialogue"""
        mlabel, slabel = key.split(':')
        s = read('maps', mlabel + '.asm')
        where = place_phrase(mlabel)
        m = re.search(r'^%s:\s*\n\ttrainer (\w+), (\w+),' % re.escape(slabel), s, re.M)
        if m:
            name = '%s %s' % (self.class_names.get(m.group(1), m.group(1)), m.group(2).rstrip('0123456789'))
            return [name], '%s %s' % (name, where)
        sp = re.search(r'object_event[^\n]*SPRITE_(\w+)[^\n]*, %s,' % re.escape(slabel), s)
        noun = NOUNS.get(sp.group(1), 'person') if sp else 'person'
        return ['the %s %s' % (noun, where), 'the %s' % noun], 'the %s %s' % (noun, where)

    def egg_move(self, species, rnd):
        moves = self.egg_moves.get(species.replace('_', '').lower())
        return rnd.choice(moves) if moves else None


def people_of(board, quests, world):
    """the board's givers: its quests' people, and its Pokémon Center's visitors"""
    out = []
    for q in quests:
        for st in q.steps:
            if st.kind in ('TALK', 'SHOW', 'GIVE') and st.args[0] not in out and not any(k in st.args[0] for k in SKIP_LABELS):
                out.append(st.args[0])
    center = rb.map_info()[2].get(board['map'])
    if center:
        s = read('maps', center + '.asm')
        for m in re.finditer(r'object_event[^\n]*SPRITE_(\w+)[^\n]*OBJECTTYPE_SCRIPT, \d+, (\w+),', s):
            key = '%s:%s' % (center, m.group(2))
            if m.group(1) in NOUNS and key not in out and not any(k in m.group(2) for k in SKIP_LABELS):
                out.append(key)
    return out


def area_of(quests, by_const):
    maps = []
    for q in quests:
        for st in q.steps:
            if not st.args or st.kind == 'NAP':
                continue
            if st.kind in ('VISIT', 'FIND', 'FISH'):
                c = st.args[0]
            elif st.kind == 'KO':
                continue
            elif ':' in st.args[0]:
                c = rb.map_info()[1].get(st.args[0].split(':')[0])
            else:
                continue
            if c and c not in maps:
                maps.append(c)
    return maps


def trainers_on(map_consts, by_const):
    out = []
    for c in map_consts:
        label = by_const.get(c)
        if not label or not os.path.exists(os.path.join(ROOT, 'maps', label + '.asm')):
            continue
        for m in re.finditer(r'^(Trainer\w+):\s*\n\ttrainer \w+, \w+, \w+, [^\n]*, (\.?\w+)\s*$', read('maps', label + '.asm'), re.M):
            out.append('%s:%s' % (label, m.group(1)))
    return out


def make(boards, quests_by_board, hidden, by_const, Quest, Step, fits):
    """GENERIC_PER_BOARD Quest objects per board; fits(quest) -> True if its text fits"""
    world = World()
    out = {}
    for bi, b in enumerate(boards):
        rnd = random.Random('generic ' + b['id'])
        own = quests_by_board[b['id']]
        people = people_of(b, own, world)
        nxt = boards[(bi + 1) % len(boards)]
        targets = people_of(nxt, quests_by_board[nxt['id']], world) or people
        area = area_of(own, by_const)
        routes = [c for c in area if c in world.wild] or [c for c in world.wild if c.startswith('ROUTE')][:3]
        species = sorted({s for c in routes for s in world.wild.get(c, ())} - hidden)
        breedable = [s for s in species if s not in world.evolved and s not in world.no_eggs and s in world.consts]
        trainers = trainers_on(area, by_const)
        made = []
        kinds = list(MIX)
        rnd.shuffle(kinds)
        for n, kind in enumerate(kinds):
            for attempt in range(40):
                q = Quest('G_%s_%d' % (b['id'], n), 'JOB', None, b['id'])
                ok = build(kind, q, Step, rnd, world, people, targets, routes, species, breedable, trainers, by_const)
                if ok:
                    fix_articles(q)
                if ok and fits(q):
                    break
                kind = rnd.choice(['SHOW', 'SILLY', 'DELIVER']) if attempt > 10 else kind
            else:
                raise SystemExit('generic quest %s %d: nothing fits' % (b['id'], n))
            made.append(q)
        out[b['id']] = made
    return out


def fix_articles(q):
    """"a ARON" -> "an ARON", "A ARON" -> "AN ARON" (names in capitals starting with a vowel)"""
    def fix(t, caps=False):
        if caps:   # a title in capitals: A ARON -> AN ARON
            return re.sub(r'\bA ([AEIOU][A-Z])', r'AN \1', t)
        return re.sub(r'\b([Aa]) ([AEIOU][A-Z])', lambda m: ('An ' if m.group(1) == 'A' else 'an ') + m.group(2), t)
    q.title, q.teaser = fix(q.title, True), fix(q.teaser)
    for st in q.steps:
        st.hint, st.say = fix(st.hint), fix(st.say)


def pay(rnd):
    money = rnd.choice([300, 400, 500, 600, 700, 800])
    r = rnd.random()
    if r < 0.6:
        return money, rnd.choice(COMMON), rnd.choice([1, 1, 2, 3])
    if r < 0.9:
        return money, rnd.choice(UNCOMMON), 1
    return money, rnd.choice(RARE_BALLS), 1


def step(Step, kind, args, hint, say):
    st = Step(kind, args, 0)
    st.hint, st.say = hint, say
    return st


def build(kind, q, Step, rnd, world, people, targets, routes, species, breedable, trainers, by_const):
    if not people:
        return False
    giver = rnd.choice(people)
    g_forms, g_long = world.person(giver)
    q.pay = pay(rnd)
    place = camel_to_place(by_const.get(rnd.choice(routes), 'Route1')) if routes else 'ROUTE 1'
    if kind == 'DELIVER':
        target = rnd.choice([t for t in targets if t != giver] or targets)
        t_forms, t_long = world.person(target)
        q.title, q.teaser = 'PLEASE DELIVER A PARCEL', 'Wanted: someone to carry a parcel.'
        q.steps = [step(Step, 'TALK', [giver], fit_hint('Get the parcel from %s.', g_forms),
                        'Oh, you took my note! Please take this parcel to %s.' % t_long),
                   step(Step, 'TALK', [target], fit_hint('Take it to %s.', t_forms),
                        'A parcel for me? How nice! Thank you for bringing it.')]
    elif kind == 'SHOW':
        if not species:
            return False
        sp = rnd.choice(species)
        name = species_name(sp)
        q.title, q.teaser = 'SHOW ME A %s' % name, 'Wanted: a look at a %s.' % name
        q.steps = [step(Step, 'SHOW', [giver, sp], fit_hint('Show %s a %s.', g_forms, name),
                        'A %s! I have wanted to see one up close. Thank you!' % name)]
    elif kind == 'BATTLE':
        if not trainers:
            return False
        tr = rnd.choice(trainers)
        t_forms, t_long = world.person(tr)
        q.title, q.teaser = 'BEAT THE BRAGGART', 'Someone keeps bragging. Beat them!'
        q.steps = [step(Step, 'TALK', [giver], fit_hint('Ask %s.', g_forms),
                        '%s keeps bragging about never losing. Please, beat them once!' % (t_long[0].upper() + t_long[1:])),
                   step(Step, 'BATTLE', [tr], fit_hint('Beat %s in a rematch.', t_forms),
                        'Fine, fine! You win. I will brag a little less.'),
                   step(Step, 'TALK', [giver], fit_hint('Tell %s.', g_forms),
                        'You beat them? Ha! Maybe now it will be quiet around here. Thanks!')]
    elif kind == 'FIND':
        if not routes:
            return False
        thing = rnd.choice(LOST)
        mapc = rnd.choice(routes)
        where = camel_to_place(by_const[mapc])
        q.title, q.teaser = 'LOST: MY %s' % thing.upper(), 'Lost: a %s on %s.' % (thing, where)
        q.steps = [step(Step, 'TALK', [giver], fit_hint('Ask %s.', g_forms),
                        'I lost my %s on %s. Could you look for it?' % (thing, where)),
                   step(Step, 'FIND', [mapc, thing], 'Search %s for the %s.' % (where, thing),
                        'Found it! A %s, just like the note said.' % thing),
                   step(Step, 'TALK', [giver], fit_hint('Return it to %s.', g_forms),
                        'My %s! Thank you so much!' % thing)]
    elif kind == 'KO':
        cands = [(c, s) for c in routes for s in sorted(world.wild.get(c, ())) if s in species]
        if not cands:
            return False
        mapc, sp = rnd.choice(cands)
        name, where, count = species_name(sp), camel_to_place(by_const[mapc]), rnd.choice([4, 5, 6, 8])
        q.title, q.teaser = '%d %s TROUBLE' % (count, name), 'Too many %s on %s!' % (name, where)
        q.steps = [step(Step, 'KO', [sp, mapc, str(count)], 'Knock out %d %s on %s.' % (count, name, where),
                        'That is enough %s for now.' % name),
                   step(Step, 'TALK', [giver], fit_hint('Report to %s.', g_forms),
                        'You calmed the %s down? Thank you! Things will be quiet again.' % name)]
    elif kind == 'SILLY':
        title, teaser, mech, ask, mid, end = rnd.choice(SILLY)
        sp = rnd.choice(species) if species else 'PIDGEY'
        item = rnd.choice(GIFTS)
        fill = {'place': place, 'species': species_name(sp), 'item': world.item_names.get(item, item)}
        q.title, q.teaser = title.format(**fill), teaser.format(**fill)
        if mech == 'VISIT':
            mapc = next(c for c, l in by_const.items() if camel_to_place(l) == place) if place else routes[0]
            q.steps = [step(Step, 'TALK', [giver], fit_hint('Ask %s.', g_forms), ask.format(**fill)),
                       step(Step, 'VISIT', [mapc], 'Go look on %s.' % place, mid.format(**fill)),
                       step(Step, 'TALK', [giver], fit_hint('Tell %s.', g_forms), end.format(**fill))]
        elif mech == 'GIVE':
            q.steps = [step(Step, 'TALK', [giver], fit_hint('Ask %s.', g_forms), ask.format(**fill)),
                       step(Step, 'GIVE', [giver, item, '1'], fit_hint('Bring %s a %s.', g_forms, fill['item']),
                            mid.format(**fill))]
        else:
            q.steps = [step(Step, 'TALK', [giver], fit_hint('Ask %s.', g_forms), ask.format(**fill)),
                       step(Step, 'SHOW', [giver, sp], fit_hint('Show %s a %s.', g_forms, fill['species']),
                            mid.format(**fill))]
    elif kind == 'BREED':
        if not breedable:
            return False
        sp = rnd.choice(breedable)
        name = species_name(sp)
        move = world.egg_move(sp, rnd) if rnd.random() < 0.5 else None
        q.title, q.teaser = 'WANTED: AN EGG', 'Wanted: a %s EGG.' % name
        want = '%s EGG' % name if not move else '%s EGG with %s' % (name, move.replace('_', ' '))
        q.steps = [step(Step, 'TALK', [giver], fit_hint('Ask %s.', g_forms),
                        'I would love to raise a %s from an EGG%s. The DAY-CARE can help you.'
                        % (name, '' if not move else ', one that knows %s' % move.replace('_', ' '))),
                   step(Step, 'EGG', [giver, sp] + ([move] if move else []), fit_hint('Bring %s a %s.', g_forms, want),
                        'This EGG is just right! I will raise it with love. Please take this.')]
    return True
