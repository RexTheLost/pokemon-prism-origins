#!/usr/bin/env python3
"""
Outdoor maps (TOWN/ROUTE) load only their map group's sprite list (data/maps/outdoor_sprites.asm),
not their objects' sprites; an object whose sprite isn't in that list shows the wrong graphics.
Lists, for each outdoor map, the object sprites missing from its group's list.
"""
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


groups, g = {}, 0                       # map const -> group number
for ln in read('constants', 'map_constants.asm').splitlines():
    if re.match(r'\s*newgroup', ln):
        g += 1
    m = re.match(r'\s*map_const (\w+),', ln)
    if m:
        groups[m.group(1)] = g
s = read('data', 'maps', 'outdoor_sprites.asm')
order = re.findall(r'dw (\w+)GroupSprites', s)
lists = {name: re.findall(r'db (SPRITE_\w+)', body) for name, body in
         re.findall(r'(\w+)GroupSprites:\n((?:\s*db \w+[^\n]*\n)+)', s)}
consts = dict(re.findall(r'map_attributes (\w+), (\w+),', read('data', 'maps', 'attributes.asm')))
bad = 0
for label, env in re.findall(r'map (\w+), TILESET_\w+, (\w+),', read('data', 'maps', 'maps.asm')):
    if env not in ('TOWN', 'ROUTE'):
        continue
    group = order[groups[consts[label]] - 1]
    used = set(re.findall(r'object_event\s+\d+,\s*\d+, (SPRITE_\w+)', read('maps', label + '.asm')))
    missing = sorted(used - set(lists[group]))
    if missing:
        bad += 1
        print('%-24s (%s group): %s' % (label, group, ', '.join(missing)))
print('%d outdoor maps with object sprites missing from their group list' % bad)

# for making room: each group's list entries that no outdoor map of the group uses
used_by = {}
for label, env in re.findall(r'map (\w+), TILESET_\w+, (\w+),', read('data', 'maps', 'maps.asm')):
    if env in ('TOWN', 'ROUTE'):
        group = order[groups[consts[label]] - 1]
        used_by.setdefault(group, set()).update(re.findall(r'(SPRITE_\w+)', read('maps', label + '.asm')))
import sys
for group in sys.argv[1:]:
    print('%s group, unused: %s' % (group, ', '.join(x for x in lists[group][12:] if x not in used_by.get(group, ()))))
