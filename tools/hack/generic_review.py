#!/usr/bin/env python3
"""
Writes review/generic_quests.txt: every board's generic quests (tools/hack/generic_quests.py,
as quests.py makes them) with their kind, title, teaser, steps (the note's hint and what's
said) and pay, numbered per board (G<board slot list index>) for marking changes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import quests as qs  # noqa: E402


def kind_of(q):
    kinds = [s.kind for s in q.steps]
    if 'KO' in kinds:
        return 'CLEAR OUT'
    if 'EGG' in kinds:
        return 'BREEDING'
    if 'BATTLE' in kinds:
        return 'REMATCH'
    if 'FIND' in kinds:
        return 'LOST ITEM'
    if q.title == 'PLEASE DELIVER A PARCEL':
        return 'DELIVERY'
    if kinds == ['SHOW']:
        return 'SHOW'
    return 'SILLY'


def main():
    boards, quests = qs.parse()
    by_const, _ = qs.map_consts()
    generic, _, _ = qs.make_generic(boards, quests, by_const)
    out = ['GENERIC QUESTS: FOR REVIEW', '==========================', '',
           'Each board has 32. A board slot emptied by taking a note gets one of these the next day.',
           'Pay grows by 100 per badge on top of the amount shown. Mark changes by board and number',
           '(e.g. GOLDENROD 12).', '']
    for b in boards:
        out += ['', b['name'], '-' * len(b['name'])]
        for i, q in enumerate(generic[b['id']]):
            money, item, count = q.pay
            pay = []
            if money:
                pay.append('¥%d' % money)
            if item:
                pay.append('%s%s' % (item.replace('_', ' '), ' x%d' % count if count > 1 else ''))
            out.append('')
            out.append('%2d  %-10s %s  |  %s' % (i + 1, kind_of(q), q.title, q.teaser))
            for n, st in enumerate(q.steps):
                out.append('      %d. %s' % (n + 1, st.hint))
                out.append('         "%s"' % st.say.replace('|', ' / '))
            out.append('      Pays: %s' % ', '.join(pay))
    path = os.path.join(qs.ROOT, 'review', 'generic_quests.txt')
    open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print(path)


if __name__ == '__main__':
    main()
