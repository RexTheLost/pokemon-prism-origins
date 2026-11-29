#!/usr/bin/env python3
"""
Rumour board quests (hack): reads tools/hack/data/quests.txt (the approved notes) and writes
  constants/quest_constants.asm   quest, board, talker and find ids, step types
  data/events/quest_data.asm      the board, quest and step tables and their text
and patches the maps:
  - each person a step talks to gets two lines at the top of their script (for a trainer,
    after endifjustbattled in the script they run once beaten):
        setval TALKER_<n> ; quest
        callstd QuestTalkScript ; quest
  - each FIND step gets a bg_event on a reachable square of its map, running
        QuestFind<n>: setval FIND_<n> / jumpstd QuestFindScript
Re-running replaces what an earlier run added (lines marked "; quest").

  quests.py            generate and patch
  quests.py check      only parse and report
"""
import hashlib
import os
import re
import sys
import textwrap

sys.path.insert(0, os.path.dirname(__file__))
import route_benches as rb  # noqa: E402
import generic_quests  # noqa: E402

ROOT = rb.ROOT
SLOTS = 12
STEP_TYPES = ['TALK', 'BATTLE', 'SHOW', 'GIVE', 'EGG', 'VISIT', 'FIND', 'KO', 'NAP', 'GRASS', 'FISH']
RODS = {'OLD': 0, 'GOOD': 1, 'SUPER': 2}
REGIONS = {'JOHTO': 1, 'KANTO': 2}
MAX_STEPS = 7   # (people first, VISIT on: the engine's order)
PEOPLE_STEPS = ('TALK', 'BATTLE', 'SHOW', 'GIVE', 'EGG')
TIMES = {'MORN': 1, 'DAY': 2, 'NITE': 4}
QUEST_FILES = ['quests.txt', 'quests_johto.txt', 'quests_kanto.txt']   # read in this order


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


class Step:
    def __init__(self, kind, args, flags):
        self.kind, self.args, self.flags = kind, args, flags
        self.hint = self.say = ''


class Quest:
    def __init__(self, qid, kind, species, board):
        self.id, self.kind, self.species, self.board = qid, kind, species, board
        self.title = self.teaser = ''
        self.needs = None
        self.pay = (0, None, 0)
        self.coins = False
        self.daily = False
        self.steps = []


def parse():
    files = QUEST_FILES
    if len(sys.argv) > 2 and sys.argv[1] == 'check':     # check one file (and quests.txt)
        files = ['quests.txt', sys.argv[2]]
    boards, quests = [], []
    board = quest = step = None
    lines = []
    for name in files:
        if os.path.exists(os.path.join(ROOT, 'tools', 'hack', 'data', name)):
            lines += [(name, i, ln) for i, ln in enumerate(read('tools', 'hack', 'data', name).split('\n'), 1)]
    for fname, n, raw in lines:
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        word, _, rest = line.partition(' ')
        if word == 'BOARD':
            bid, mapc, name = re.match(r'(\w+) (\w+) "([^"]*)"', rest).groups()
            board = {'id': bid, 'map': mapc, 'name': name, 'quests': []}
            boards.append(board)
        elif word == 'QUEST':
            parts = rest.split()
            quest = Quest(parts[0], parts[1], parts[2] if len(parts) > 2 else None, board['id'])
            board['quests'].append(quest)
            quests.append(quest)
            step = None
        elif word in ('TITLE', 'TEASER', 'HINT', 'SAY'):
            text = re.match(r'"(.*)"$', rest).group(1)
            if word in ('HINT', 'SAY'):
                setattr(step, word.lower(), text)
            else:
                setattr(quest, word.lower(), text)
        elif word == 'DAILY':                    # back on its board each day once done
            quest.daily = True
        elif word == 'NEEDS':
            quest.needs = rest.strip()
        elif word == 'PAY':
            p = rest.split()
            quest.coins = p[0] == 'COINS'
            if quest.coins:
                p = p[1:]
            item = p[1] if len(p) > 1 else None
            if item == 'RANDOM_TM':
                item = 'TM_EXT'
            quest.pay = (int(p[0]), item, int(p[2]) if len(p) > 2 else (1 if len(p) > 1 else 0))
        elif word == 'SHOWITEM':                 # show an item (a GIVE that takes nothing)
            args = rest.split()[:2] + ['0']
            step = Step('GIVE', args, 0)
            quest.steps.append(step)
        elif word in STEP_TYPES:
            flags = 1 if re.search(r'\be4\b', rest) else 0
            rest = re.sub(r'\s*\be4\b', '', rest)
            if word == 'FIND':
                mapc, thing = re.match(r'(\w+) "([^"]*)"', rest).groups()
                args = [mapc, thing]
            else:
                args = rest.split()
            step = Step(word, args, flags)
            quest.steps.append(step)
        else:
            raise SystemExit('%s line %d: %r?' % (fname, n, line))
    return boards, quests


# ---- text -------------------------------------------------------------------------------

def check_chars(s, where):
    bad = set(re.sub(r"[A-Za-z0-9 .,!?'\-:/é…¥&()]", '', s))
    if bad:
        raise SystemExit('%s: characters %r not in the font' % (where, ''.join(sorted(bad))))


def wrap(s, width):
    return textwrap.wrap(s, width, break_long_words=False, break_on_hyphens=False)


def dialogue(label, s, where):
    """a text label: paragraphs (|) wrapped to 18, ending in prompt"""
    check_chars(s.replace('|', ''), where)
    out = ['%s:' % label]
    for pi, para in enumerate(s.split('|')):
        lines = wrap(para.strip(), 18)
        for li, ln in enumerate(lines):
            if li == 0:
                out.append('\t%s "%s"' % ('text' if pi == 0 else 'para', ln))
            elif li == 1:
                out.append('\tline "%s"' % ln)
            else:
                out.append('\tcont "%s"' % ln)
    out.append('\tprompt')
    return out


def string(label, s, width, max_lines, sep, where):
    check_chars(s, where)
    lines = wrap(s, width)
    if len(lines) > max_lines:
        raise SystemExit('%s: %r is %d lines at %d letters (at most %d)' % (where, s, len(lines), width, max_lines))
    return ['%s:' % label, '\tdb "%s@"' % sep.join(lines)]


# ---- maps -------------------------------------------------------------------------------

def map_consts():
    """MAP_CONST -> MapLabel, and back"""
    _, consts, by_const = rb.map_info()
    return by_const, consts


def trainer_info(label_map, label):
    """(class, id, after-script label) of trainer header LABEL in its map"""
    s = read('maps', label_map + '.asm')
    m = re.search(r'^%s:\s*\n\ttrainer (\w+), (\w+), \w+, [^\n]*?, (\.?\w+)\s*$' % re.escape(label), s, re.M)
    if not m:
        raise SystemExit('%s: trainer %s not found' % (label_map, label))
    return m.group(1), m.group(2), m.group(3)


def strip_quest_lines(s):
    s = re.sub(r'\n[^\n]*; quest\b[^\n]*', '', s)
    s = re.sub(r'\nQuestFind\d+:\n(?:\t[^\n]*\n)*', '\n', s)
    return s


def hook(s, map_label, label, talker):
    """add the talker lines to script LABEL (a trainer header: to its after-battle script)"""
    lines = '\tsetval %s ; quest\n\tcallstd QuestTalkScript ; quest\n' % talker
    m = re.search(r'^%s:\s*\n\ttrainer [^\n]*, (\.?\w+)\s*$' % re.escape(label), s, re.M)
    if m:                                   # a trainer: its after-battle script
        after = m.group(1)
        start = m.end()
        lm = re.search(r'^%s:?[ \t]*(;[^\n]*)?$' % re.escape(after), s[start:] if after.startswith('.') else s, re.M)
        if not lm:
            raise SystemExit('%s: %s after-script %s?' % (map_label, label, after))
        pos = (start if after.startswith('.') else 0) + lm.end()
        em = re.match(r'((?:\s*\n\t(?!endifjustbattled)[^\n]*){0,3}\s*\n\tendifjustbattled[^\n]*)', s[pos:])
        if em:
            pos += em.end()
        return s[:pos] + '\n' + lines.rstrip('\n') + s[pos:]
    lm = re.search(r'^%s:[^\n]*$' % re.escape(label), s, re.M)
    if not lm:
        raise SystemExit('%s: script %s not found' % (map_label, label))
    return s[:lm.end()] + '\n' + lines.rstrip('\n') + s[lm.end():]


def find_spot(map_label, seed, taken):
    """a reachable square of the map for a FIND step (the player stands next to it)"""
    import sv_tm_balls as tb
    m = rb.MapData(map_label)
    reach = tb.walk_reachable(m)
    near_warp = {(x + dx, y + dy) for x, y, _ in m.warps for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    options = sorted(sq for sq in reach if sq not in m.busy and sq not in near_warp and sq not in taken
                     and any((sq[0] + dx, sq[1] + dy) in reach for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))))
    if not options:
        raise SystemExit('%s: no square for a FIND step' % map_label)
    h = int(hashlib.md5(seed.encode()).hexdigest(), 16)
    return options[h % len(options)]


def validate(boards, quests, talkers, finds, by_const):
    """everything the build or the map patches would trip on, all reported at once"""
    errors = []
    consts = set(re.findall(r'\tconst (\w+)', read('constants', 'pokemon_constants.asm')))
    items = set(re.findall(r'\tconst (\w+)', read('constants', 'item_constants.asm')))
    rumors = re.findall(r'\tdw (\w+)\n\tmap_id', read('engine', 'events', 'rumors.asm'))
    ids = [q.id for q in quests]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        errors.append('quest id %s used twice' % dup)
    for b in boards:
        if b['map'] not in by_const:
            errors.append('board %s: map %s?' % (b['id'], b['map']))
        if len(b['quests']) > SLOTS:
            errors.append('board %s: %d quests (at most %d)' % (b['id'], len(b['quests']), SLOTS))
        try:
            string('x', b['name'], 11, 1, '', 'board %s name' % b['id'])
        except SystemExit as e:
            errors.append(str(e))
    for q in quests:
        where = q.id
        if q.kind == 'RUMOUR' and q.species not in consts:
            errors.append('%s: species %s?' % (where, q.species))
        if q.kind not in ('RUMOUR', 'JOB'):
            errors.append('%s: RUMOUR or JOB, not %s' % (where, q.kind))
        if q.needs and q.needs not in ids:
            errors.append('%s: needs %s?' % (where, q.needs))
        if q.pay[1] and q.pay[1] not in items:
            errors.append('%s: pay item %s?' % (where, q.pay[1]))
        for what, text, w, m in (('title', q.title, 15, 2), ('teaser', q.teaser, 18, 2)):
            try:
                string('x', text, w, m, '', '%s %s' % (where, what))
            except SystemExit as e:
                errors.append(str(e))
        if not q.steps:
            errors.append('%s: no steps' % where)
        if len(q.steps) > MAX_STEPS:
            errors.append('%s: %d steps (at most %d)' % (where, len(q.steps), MAX_STEPS))
        for i, st in enumerate(q.steps):
            sw = '%s step %d (%s)' % (where, i + 1, st.kind)
            if not st.hint or not st.say:
                errors.append('%s: HINT and SAY needed' % sw)
                continue
            try:
                string('x', st.hint, 15, 3, '', sw + ' hint')
            except SystemExit as e:
                errors.append(str(e))
            try:
                dialogue('x', st.say, sw)
            except SystemExit as e:
                errors.append(str(e))
            if st.kind in PEOPLE_STEPS:
                if ':' not in st.args[0]:
                    errors.append('%s: Map:label expected, not %s' % (sw, st.args[0]))
                    continue
                mlabel, slabel = st.args[0].split(':')
                if not os.path.exists(os.path.join(ROOT, 'maps', mlabel + '.asm')):
                    errors.append('%s: map file %s?' % (sw, mlabel))
                    continue
                ms = read('maps', mlabel + '.asm')
                if not re.search(r'^%s:' % re.escape(slabel), ms, re.M):
                    errors.append('%s: no label %s in %s' % (sw, slabel, mlabel))
                    continue
                if st.kind == 'BATTLE' and len(st.args) < 3:
                    try:
                        trainer_info(mlabel, slabel)
                    except SystemExit as e:
                        errors.append('%s: %s (BATTLE needs a trainer header label, or CLASS ID after the person)' % (sw, e))
                if st.kind == 'SHOW' and (len(st.args) < 2 or any(x not in consts for x in st.args[1:])
                                          or len(st.args) > 11):
                    errors.append('%s: species %s? (1-10)' % (sw, st.args[1:]))
                if st.kind == 'GIVE' and (len(st.args) < 2 or st.args[1] not in items):
                    errors.append('%s: item %s?' % (sw, st.args[1:2]))
            elif st.kind == 'NAP':
                if st.args and st.args[0] not in REGIONS:
                    errors.append('%s: region %s? (JOHTO, KANTO or nothing)' % (sw, st.args[0]))
            elif st.kind == 'FISH':
                if st.args[0] not in by_const:
                    errors.append('%s: map %s?' % (sw, st.args[0]))
                rod = dict(o.partition('=')[::2] for o in st.args[1:]).get('rod', 'OLD')
                if rod not in RODS:
                    errors.append('%s: rod %s? (OLD, GOOD, SUPER)' % (sw, rod))
            elif st.kind in ('VISIT', 'FIND'):
                if st.args[0] not in by_const:
                    errors.append('%s: map %s?' % (sw, st.args[0]))
                for opt in (st.args[1:] if st.kind == 'VISIT' else []):
                    k, _, v = opt.partition('=')
                    if k == 'time' and not all(t in TIMES for t in v.split(',')):
                        errors.append('%s: time %s?' % (sw, v))
                    elif k == 'rumor' and v not in rumors:
                        errors.append('%s: %s has no radio rumour (%s)' % (sw, v, ', '.join(rumors)))
                    elif k not in ('time', 'rumor'):
                        errors.append('%s: option %s?' % (sw, opt))
    if errors:
        raise SystemExit('\n'.join(errors))


def make_generic(boards, quests, by_const):
    """the generic quests of every board, and the people and FIND steps they add"""
    hidden = {q.species for q in quests if q.kind == 'RUMOUR'}
    hidden |= {c for c in re.findall(r'\tconst (\w+)', read('constants', 'pokemon_constants.asm'))
               if re.search(r'_(ALOLA|GALAR|HISUI|PALDEA)', c)}
    hidden |= {'NIDORAN_F', 'NIDORAN_M', 'UNOWN', 'EGG'}
    by_board = {b['id']: b['quests'] for b in boards}

    def fits(q):
        try:
            string('x', q.title, 15, 2, '', 'g')
            string('x', q.teaser, 18, 2, '', 'g')
            for st in q.steps:
                string('x', st.hint, 15, 3, '', 'g')
                dialogue('x', st.say, 'g')
        except SystemExit:
            return False
        return True
    generic = generic_quests.make(boards, by_board, hidden, by_const, Quest, Step, fits)
    gtalkers, gfinds = [], []
    for b in boards:
        for q in generic[b['id']]:
            for st in q.steps:
                if st.kind in PEOPLE_STEPS and st.args[0] not in gtalkers:
                    gtalkers.append(st.args[0])
                if st.kind == 'FIND':
                    gfinds.append((q, st))
    return generic, gtalkers, gfinds


# ---- main -------------------------------------------------------------------------------

def main():
    boards, quests = parse()
    qids = {q.id: i + 1 for i, q in enumerate(quests)}
    by_const, consts = map_consts()
    talkers, finds = {}, []
    for q in quests:
        assert q.title and q.teaser, q.id
        if q.needs:
            assert q.needs in qids, (q.id, q.needs)
        for st in q.steps:
            assert st.hint and st.say, (q.id, st.kind)
            if st.kind in PEOPLE_STEPS:
                key = st.args[0]
                talkers.setdefault(key, 'TALKER_%d' % (len(talkers) + 1))
            if st.kind == 'FIND':
                finds.append((q, st))
    for b in boards:
        assert len(b['quests']) <= SLOTS, b['id']
    validate(boards, quests, talkers, finds, by_const)
    generic, gtalkers, gfinds = make_generic(boards, quests, by_const)
    for key in gtalkers:
        talkers.setdefault(key, 'TALKER_%d' % (len(talkers) + 1))
    finds += gfinds
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        print('%d boards, %d quests, %d people, %d finds, %d generic quests'
              % (len(boards), len(quests), len(talkers), len(finds), sum(len(v) for v in generic.values())))
        return

    # constants
    c = ['; generated by tools/hack/quests.py from tools/hack/data/quests.txt', '',
         '\tconst_def 1']
    c += ['\tconst QUEST_%s' % q.id for q in quests]
    c += ['DEF NUM_QUESTS EQU const_value - 1', '', '\tconst_def']
    c += ['\tconst BOARD_%s' % b['id'] for b in boards]
    c += ['DEF NUM_BOARDS EQU const_value', 'DEF BOARD_SLOTS EQU %d' % SLOTS, '', '\tconst_def']
    c += ['\tconst QSTEP_%s' % k for k in STEP_TYPES]
    c += ['', '\tconst_def 1']
    c += ['\tconst %s ; %s' % (t, k) for k, t in talkers.items()]
    c += ['DEF NUM_TALKERS EQU const_value - 1', '', '\tconst_def 1']
    c += ['\tconst FIND_%d ; %s %s' % (i + 1, q.id, st.args[0]) for i, (q, st) in enumerate(finds)]
    c += ['DEF NUM_FINDS EQU const_value - 1', '',
          'DEF QUEST_STEPS_DONE EQU %1111 ; quest state: steps done',
          'DEF QUEST_TAKEN_F EQU 4 ; pulled down from the board',
          'DEF QUEST_DONE_F EQU 5 ; all steps done (rumour: dex filled; job: paid)',
          'DEF QSTEP_E4_F EQU 0 ; step flag: only after the Elite Four', '']
    open(os.path.join(ROOT, 'constants', 'quest_constants.asm'), 'w', encoding='utf-8', newline='\n').write('\n'.join(c))

    # data
    rumors = re.findall(r'\tdw (\w+)\n\tmap_id', read('engine', 'events', 'rumors.asm'))
    d = ['; generated by tools/hack/quests.py from tools/hack/data/quests.txt', '',
         'SECTION "Quest Data", ROMX', '',
         'QuestBoards::', '; map, plate name, the quests pinned on its slots (0: free for generic quests)']
    for b in boards:
        ids = ['QUEST_%s' % q.id for q in b['quests']] + ['0'] * (SLOTS - len(b['quests']))
        d += ['\tmap_id %s' % b['map'], '\tdba QuestBoardName_%s' % b['id'], '\tdb %s' % ', '.join(ids)]
    d += ['', 'QuestTable::',
          '; species (0: a job), board, needs, money, item, count, title, teaser, steps, number of steps']
    for q in quests:
        money, item, count = q.pay
        d += ['\tdw %s' % (q.species if q.kind == 'RUMOUR' else 0),
              '\tdb BOARD_%s, %s' % (q.board, 'QUEST_%s' % q.needs if q.needs else 0),
              '\tdw %d' % money, '\tdb %s, %d' % (item or 'NO_ITEM', count | (0x80 if q.coins else 0) | (0x40 if q.daily else 0)),
              '\tdba QuestTitle_%s' % q.id, '\tdba QuestTeaser_%s' % q.id,
              '\tdba QuestSteps_%s' % q.id, '\tdb %d' % len(q.steps)]
    d += ['', 'SECTION "Generic Quests", ROMX', '', 'GenericTable::',
          '; GENERIC_PER_BOARD a board, as QuestTable']
    for b in boards:
        for q in generic[b['id']]:
            money, item, count = q.pay
            d += ['\tdw 0', '\tdb BOARD_%s, 0' % b['id'], '\tdw %d' % money, '\tdb %s, %d' % (item, count),
                  '\tdba QuestTitle_%s' % q.id, '\tdba QuestTeaser_%s' % q.id,
                  '\tdba QuestSteps_%s' % q.id, '\tdb %d' % len(q.steps)]
    text = []
    show_lists = []
    steps = ['', 'SECTION "Quest Steps", ROMX', '']
    find_n = 0
    all_quests = quests + [q for b in boards for q in generic[b['id']]]
    for qn, q in enumerate(all_quests):
        if qn >= len(quests) and (qn - len(quests)) % 200 == 0:
            steps += ['', 'SECTION "Generic Quest Steps %d", ROMX' % ((qn - len(quests)) // 200 + 1), '']
        steps.append('QuestSteps_%s:' % q.id)
        for i, st in enumerate(q.steps):
            a = [0, 0, 0, 0]
            flags = st.flags
            if st.kind in PEOPLE_STEPS:
                a[0] = talkers[st.args[0]]
                if st.kind == 'BATTLE':
                    if len(st.args) >= 3:          # someone who isn't a route trainer: a team given
                        cls, tid = st.args[1], st.args[2]
                    else:
                        mlabel, tlabel = st.args[0].split(':')
                        cls, tid, _ = trainer_info(mlabel, tlabel)
                    a[1], a[2] = cls, tid
                elif st.kind == 'SHOW' and len(st.args) > 2:   # any of these
                    show_lists.append(st.args[1:])
                    a[1], a[2] = len(show_lists) - 1, '$ff'
                elif st.kind == 'SHOW':
                    a[1], a[2] = 'LOW(%s)' % st.args[1], 'HIGH(%s)' % st.args[1]
                elif st.kind == 'GIVE':
                    a[1], a[2] = st.args[1], st.args[2] if len(st.args) > 2 else 1
                elif st.kind == 'EGG':
                    a[1], a[2] = 'LOW(%s)' % st.args[1], 'HIGH(%s)' % st.args[1]
                    if len(st.args) > 2:   # the move: low byte, high byte in the flags
                        a[3] = 'LOW(%s)' % st.args[2]
                        flags = '%d | (HIGH(%s) << 1)' % (st.flags, st.args[2])
            elif st.kind == 'NAP':
                a[0] = REGIONS.get(st.args[0], 0) if st.args else 0
            elif st.kind == 'FISH':
                a[0], a[1] = 'GROUP_%s' % st.args[0], 'MAP_%s' % st.args[0]
                a[2] = RODS[dict(o.partition('=')[::2] for o in st.args[1:]).get('rod', 'OLD')]
            elif st.kind == 'KO':
                a = ['LOW(%s)' % st.args[0], 'HIGH(%s)' % st.args[0], 'GROUP_%s' % st.args[1], 'MAP_%s' % st.args[1]]
                flags = '%d | (%s << 1)' % (st.flags, st.args[2])
            elif st.kind == 'VISIT':
                a[0], a[1] = 'GROUP_%s' % st.args[0], 'MAP_%s' % st.args[0]
                for opt in st.args[1:]:
                    k, _, v = opt.partition('=')
                    if k == 'time':
                        a[2] = sum(TIMES[t] for t in v.split(','))
                    elif k == 'rumor':
                        a[3] = rumors.index(v) + 1
            elif st.kind == 'FIND':
                find_n += 1
                a[0] = 'FIND_%d' % find_n
            lab = '%s_%d' % (q.id, i + 1)
            steps += ['\tdb QSTEP_%s, %s, %s' % (st.kind, ', '.join(str(x) for x in a), flags),
                      '\tdba QuestHint_%s, QuestSay_%s' % (lab, lab)]
            text += string('QuestHint_%s' % lab, st.hint, 15, 3, '<LF>', '%s step %d hint' % (q.id, i + 1))
            text += dialogue('QuestSay_%s' % lab, st.say, '%s step %d' % (q.id, i + 1))
        text += string('QuestTitle_%s' % q.id, q.title, 15, 2, '<LF>', '%s title' % q.id)
        text += string('QuestTeaser_%s' % q.id, q.teaser, 18, 2, '<LF>', '%s teaser' % q.id)
        text.append('')
    for b in boards:
        text += string('QuestBoardName_%s' % b['id'], b['name'], 11, 1, '', '%s name' % b['id'])
    # the text, in sections of about 12 KB
    chunks, cur, size = [], [], 0
    for ln in text:
        cur.append(ln)
        size += len(ln)
        if ln == '' and size > 12000:
            chunks.append(cur)
            cur, size = [], 0
    chunks.append(cur)
    for i, ch in enumerate(chunks):
        d += ['', 'SECTION "Quest Text %d", ROMX' % (i + 1), ''] + ch
    lists = ['', 'SECTION "Quest Show Lists", ROMX', '', 'ShowLists::',
             '; SHOW_LIST_SIZE each: how many, then the Pokémon (any of them will do)']
    for sl in show_lists:
        lists += ['\tdb %d' % len(sl)] + ['\tdw %s' % x for x in sl] + ['\tdw 0'] * (10 - len(sl))
    open(os.path.join(ROOT, 'data', 'events', 'quest_data.asm'), 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(d + steps + lists) + '\n')

    # maps: talkers and finds
    patched = {}

    def load_map(label):
        if label not in patched:
            raw = open(os.path.join(ROOT, 'maps', label + '.asm'), encoding='utf-8', newline='').read()
            nl = '\r\n' if '\r\n' in raw else '\n'
            patched[label] = [strip_quest_lines(raw.replace('\r\n', '\n')), nl]
        return patched[label]

    for label in sorted(set(rb.map_info()[0])):
        p = os.path.join(ROOT, 'maps', label + '.asm')
        if os.path.exists(p) and '; quest' in open(p, encoding='utf-8').read():
            load_map(label)
    for key, talker in talkers.items():
        mlabel, slabel = key.split(':')
        mp = load_map(mlabel)
        mp[0] = hook(mp[0], mlabel, slabel, talker)
    taken = {}
    report = []
    for i, (q, st) in enumerate(finds):
        mlabel = by_const[st.args[0]]
        mp = load_map(mlabel)
        x, y = find_spot(mlabel, '%s %s' % (q.id, st.args[1]), taken.setdefault(mlabel, set()))
        taken[mlabel].add((x, y))
        s = mp[0]
        s = s.replace('\tdef_bg_events\n', '\tdef_bg_events\n\tbg_event %2d, %2d, BGEVENT_READ, QuestFind%d ; quest\n'
                      % (x, y, i + 1), 1)
        j = s.index(mlabel + '_MapEvents:')
        s = s[:j] + 'QuestFind%d:\n\tsetval FIND_%d\n\tjumpstd QuestFindScript\n\n' % (i + 1, i + 1) + s[j:]
        mp[0] = s
        report.append('FIND_%d %s %s: %s (%d, %d)' % (i + 1, q.id, st.args[1], mlabel, x, y))
    for label, (s, nl) in patched.items():
        open(os.path.join(ROOT, 'maps', label + '.asm'), 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
    open(os.path.join(ROOT, 'tools', 'hack', 'data', 'quest_finds.txt'), 'w', encoding='utf-8').write('\n'.join(report) + '\n')
    print('%d boards, %d quests, %d people, %d finds; %d maps patched' % (len(boards), len(quests), len(talkers), len(finds), len(patched)))


if __name__ == '__main__':
    main()
