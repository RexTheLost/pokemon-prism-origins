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

ROOT = rb.ROOT
SLOTS = 12
STEP_TYPES = ['TALK', 'BATTLE', 'SHOW', 'GIVE', 'VISIT', 'FIND']
TIMES = {'MORN': 1, 'DAY': 2, 'NITE': 4}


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
        self.steps = []


def parse():
    boards, quests = [], []
    board = quest = step = None
    for n, raw in enumerate(read('tools', 'hack', 'data', 'quests.txt').split('\n'), 1):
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
        elif word == 'NEEDS':
            quest.needs = rest.strip()
        elif word == 'PAY':
            p = rest.split()
            quest.pay = (int(p[0]), p[1] if len(p) > 1 else None, int(p[2]) if len(p) > 2 else (1 if len(p) > 1 else 0))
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
            raise SystemExit('quests.txt line %d: %r?' % (n, line))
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
        lm = re.search(r'^%s:\s*$' % re.escape(after), s[start:] if after.startswith('.') else s, re.M)
        if not lm:
            raise SystemExit('%s: %s after-script %s?' % (map_label, label, after))
        pos = (start if after.startswith('.') else 0) + lm.end()
        em = re.match(r'(\s*\n\tendifjustbattled[^\n]*)', s[pos:])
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
            if st.kind in ('TALK', 'BATTLE', 'SHOW', 'GIVE'):
                key = st.args[0]
                talkers.setdefault(key, 'TALKER_%d' % (len(talkers) + 1))
            if st.kind == 'FIND':
                finds.append((q, st))
    for b in boards:
        assert len(b['quests']) <= SLOTS, b['id']
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        print('%d boards, %d quests, %d people, %d finds' % (len(boards), len(quests), len(talkers), len(finds)))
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
              '\tdw %d' % money, '\tdb %s, %d' % (item or 'NO_ITEM', count),
              '\tdba QuestTitle_%s' % q.id, '\tdba QuestTeaser_%s' % q.id,
              '\tdba QuestSteps_%s' % q.id, '\tdb %d' % len(q.steps)]
    text = []
    steps = ['', 'SECTION "Quest Steps", ROMX', '']
    find_n = 0
    for q in quests:
        steps.append('QuestSteps_%s:' % q.id)
        for i, st in enumerate(q.steps):
            a = [0, 0, 0, 0]
            if st.kind in ('TALK', 'BATTLE', 'SHOW', 'GIVE'):
                a[0] = talkers[st.args[0]]
                if st.kind == 'BATTLE':
                    mlabel, tlabel = st.args[0].split(':')
                    cls, tid, _ = trainer_info(mlabel, tlabel)
                    a[1], a[2] = cls, tid
                elif st.kind == 'SHOW':
                    a[1], a[2] = 'LOW(%s)' % st.args[1], 'HIGH(%s)' % st.args[1]
                elif st.kind == 'GIVE':
                    a[1], a[2] = st.args[1], st.args[2] if len(st.args) > 2 else 1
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
            steps += ['\tdb QSTEP_%s, %s, %d' % (st.kind, ', '.join(str(x) for x in a), st.flags),
                      '\tdba QuestHint_%s, QuestSay_%s' % (lab, lab)]
            text += string('QuestHint_%s' % lab, st.hint, 15, 3, '<LF>', '%s step %d hint' % (q.id, i + 1))
            text += dialogue('QuestSay_%s' % lab, st.say, '%s step %d' % (q.id, i + 1))
        text += string('QuestTitle_%s' % q.id, q.title, 15, 2, '<LF>', '%s title' % q.id)
        text += string('QuestTeaser_%s' % q.id, q.teaser, 18, 2, '<NEXT>', '%s teaser' % q.id)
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
    open(os.path.join(ROOT, 'data', 'events', 'quest_data.asm'), 'w', encoding='utf-8', newline='\n').write(
        '\n'.join(d + steps) + '\n')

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
