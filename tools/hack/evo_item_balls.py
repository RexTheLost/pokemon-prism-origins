#!/usr/bin/env python3
"""
One item ball for each of the later generations' evolution items (hack), placed the way the
TM balls are (tools/hack/sv_tm_balls.py: a square the player walks to from the route's
entrances, not on raised brown ground, not in grass, away from warps and other objects; the
TM balls count as objects here), or on a spot the user chose (FIXED). Writes the object
events (tagged "; evo_item_balls"), their scripts and the event flags
(constants/event_flags.asm, between "evolution item balls" markers) and the report
tools/hack/data/evo_item_balls.txt. Balls placed before keep their spot unless it's no
longer fine. Run again after changing a route.

Usage: evo_item_balls.py [--dry]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import route_benches as rb  # noqa: E402
import sv_tm_balls as tb  # noqa: E402

ROOT = tb.ROOT
TAG = '; evo_item_balls'
BALLS = [('DUSK_STONE', 'Route37'), ('DAWN_STONE', 'Route36'), ('SHINY_STONE', 'Route35'), ('ICE_STONE', 'Route44'),
         ('BLACK_AUGURITE', 'Route46'), ('PEAT_BLOCK', 'Route39'), ('GALARICA_CUFF', 'Route43'),
         ('GALARICA_WREATH', 'Route42'), ('RAZOR_CLAW', 'Route31'), ('RAZOR_FANG', 'Route27'),
         ('PROTECTOR', 'Route9'), ('ELECTIRIZER', 'Route10South'), ('MAGMARIZER', 'Route3'),
         ('DUBIOUS_DISC', 'CeladonGameCorner'), ('REAPER_CLOTH', 'Route12'), ('OVAL_STONE', 'Route38')]
# spots chosen by the user instead of the rules (map: (x, y))
FIXED = {'CeladonGameCorner': (18, 1),   # Dubious Disc: on the Game Corner floor, top right
         # the spots the user approved (2026-11-27)
         'Route37': (9, 6), 'Route36': (26, 7), 'Route35': (5, 15), 'Route44': (10, 13), 'Route46': (12, 9),
         'Route39': (13, 24), 'Route43': (6, 45), 'Route42': (4, 13), 'Route31': (12, 8), 'Route27': (29, 9),
         'Route9': (6, 6), 'Route10South': (2, 2), 'Route3': (3, 9), 'Route12': (4, 17), 'Route38': (24, 12)}
OLD_MAPS = ['Route8']   # (balls moved away from these maps)
FLAG_BEGIN, FLAG_END = '; hack: evolution item balls (tools/hack/evo_item_balls.py)\n', '; hack: end of evolution item balls\n'
SCRIPT_RE = r'\n; hack: evolution item ball \(tools/hack/evo_item_balls\.py\)\n\w+:\n\titemball \w+\n'


def camel(c):
    return ''.join(w.capitalize() for w in c.split('_'))


def load(path):
    raw = tb.read(path)
    return raw.replace('\r\n', '\n'), '\r\n' if '\r\n' in raw else '\n'


def strip_balls(text):
    s = '\n'.join(l for l in text.split('\n') if TAG not in l)
    return re.sub(SCRIPT_RE, '\n', s)


def main():
    dry = '--dry' in sys.argv
    _, consts, _ = rb.map_info()
    flags, report = [], []
    for item, label in BALLS:
        path = os.path.join('maps', label + '.asm')
        text, nl = load(path)
        before = [(int(m.group(1)), int(m.group(2))) for m in
                  re.finditer(r'object_event\s+(\d+),\s*(\d+),[^\n]*' + re.escape(TAG), text)]
        s = strip_balls(text)
        others = {(int(m.group(1)), int(m.group(2))) for m in re.finditer(r'^\tobject_event\s+(\d+),\s*(\d+),', s, re.M)}
        near = {(x + dx, y + dy) for x, y in others for dx in range(-2, 3) for dy in range(-2, 3)}
        if label in FIXED:
            spots = [FIXED[label]]
        else:
            # (choose_spots doesn't count the TM balls as obstacles: their squares and the ones
            # around them are passed as rejected spots)
            orig = tb.rejected
            tb.rejected = lambda: dict(orig(), **{label: orig().get(label, set()) | near})
            try:
                spots = tb.choose_spots(label, 1, [b for b in before if b not in near])
            finally:
                tb.rejected = orig
        assert spots, label
        x, y = spots[0]
        const = consts[label]
        ev = 'EVENT_%s_%s' % (const, item)
        lab = '%s%sBall' % (label, camel(item))
        flags.append(ev)
        lines = s.split('\n')
        last = max(i for i, l in enumerate(lines) if l.startswith('\tobject_event') or l.strip() == 'def_object_events')
        lines.insert(last + 1, '\tobject_event %2d, %2d, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, '
                               'OBJECTTYPE_ITEMBALL, 0, %s, %s %s' % (x, y, lab, ev, TAG))
        s = '\n'.join(lines)
        k = s.index('%s_MapEvents:' % label)
        s = s[:k] + '; hack: evolution item ball (tools/hack/evo_item_balls.py)\n%s:\n\titemball %s\n\n' % (lab, item) + s[k:]
        moved = '' if not before or (x, y) in before else '  (moved)'
        report.append('%-17s %-16s at (%d, %d)%s' % (label, item, x, y, moved))
        if not dry:
            tb.write(path, s.replace('\n', nl))
    for label in OLD_MAPS:   # remove balls this tool put on maps no longer in BALLS
        path = os.path.join('maps', label + '.asm')
        text, nl = load(path)
        s = strip_balls(text)
        if not dry and s != text:
            tb.write(path, s.replace('\n', nl))
    if not dry:
        p = os.path.join('constants', 'event_flags.asm')
        s = tb.read(p)
        if FLAG_BEGIN in s:
            a = s.index(FLAG_BEGIN)
            b = s.index(FLAG_END) + len(FLAG_END)
            old = s[a:b].count('\tconst ')
            s = s[:a] + s[b:]
        else:
            old = 0
        block = FLAG_BEGIN + ''.join('\tconst %s\n' % f for f in flags) + FLAG_END
        m = list(re.finditer(r'; Unused: next (\d+) events\n', s))[-1]   # (the hack's own free flags)
        n = int(m.group(1)) - len(flags) + old
        assert n >= 0, 'no free event flags'
        s = s[:m.start()] + block + '; Unused: next %d events\n' % n + s[m.end():]
        tb.write(p, s)
    out = os.path.join(ROOT, 'tools', 'hack', 'data', 'evo_item_balls.txt')
    open(out, 'w', encoding='utf-8', newline='\n').write('Evolution item balls (tools/hack/evo_item_balls.py)\n'
                                                          + '\n'.join(report) + '\n')
    print('\n'.join(report))


if __name__ == '__main__':
    main()
