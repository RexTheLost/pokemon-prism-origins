#!/usr/bin/env python3
"""
Puts new items into Crystal's unused item slots (ITEM_88, ITEM_89...; hack).

  add_items.py          adds the items in NEW_ITEMS that aren't in the game yet

For each item it fills the slot's constant (constants/item_constants.asm), name
(data/items/names.asm), description (data/items/descriptions.asm), attributes
(data/items/attributes.asm) and effect (engine/items/item_effects.asm). Stones and items used
like them get EvoStoneEffect (use one on a Pokémon whose evolution lists it with EVOLVE_ITEM);
the others are held items. The TimeCapsule catch-rate table maps a reused slot to a Berry.
"""
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))

# (constant, name (12 letters max), price, held effect, held param, used like a stone?, 2 description lines)
NEW_ITEMS = [
    ('RAZOR_CLAW', 'RAZOR CLAW', 2100, 'HELD_CRITICAL_UP', 0, False, ('Ups critical hits.', 'Evolves SNEASEL.')),
    ('RAZOR_FANG', 'RAZOR FANG', 2100, 'HELD_FLINCH', 30, False, ('May make foes', 'flinch. GLIGAR.')),
    ('DUSK_STONE', 'DUSK STONE', 3000, 'HELD_NONE', 0, True, ('Evolves certain', 'kinds of #MON.')),
    ('DAWN_STONE', 'DAWN STONE', 3000, 'HELD_NONE', 0, True, ('Evolves certain', 'kinds of #MON.')),
    ('SHINY_STONE', 'SHINY STONE', 3000, 'HELD_NONE', 0, True, ('Evolves certain', 'kinds of #MON.')),
    ('ICE_STONE', 'ICE STONE', 3000, 'HELD_NONE', 0, True, ('Evolves certain', 'kinds of #MON.')),
    ('PROTECTOR', 'PROTECTOR', 2000, 'HELD_NONE', 0, False, ('A heavy armor.', 'Used by RHYDON.')),
    ('ELECTIRIZER', 'ELECTIRIZER', 2000, 'HELD_NONE', 0, False, ('A charged box.', 'Used: ELECTABUZZ.')),
    ('MAGMARIZER', 'MAGMARIZER', 2000, 'HELD_NONE', 0, False, ('A hot box.', 'Used by MAGMAR.')),
    ('DUBIOUS_DISC', 'DUBIOUS DISC', 2000, 'HELD_NONE', 0, False, ('A strange disc.', 'Used: PORYGON2.')),
    ('REAPER_CLOTH', 'REAPER CLOTH', 2000, 'HELD_NONE', 0, False, ('A ghostly cloth.', 'Used: DUSCLOPS.')),
    ('OVAL_STONE', 'OVAL STONE', 2000, 'HELD_NONE', 0, False, ('An egg-like rock.', 'Used: HAPPINY.')),
    ('BLACK_AUGURITE', 'BLK AUGURITE', 3000, 'HELD_NONE', 0, True, ('A black glassy', 'stone. SCYTHER.')),
    ('PEAT_BLOCK', 'PEAT BLOCK', 3000, 'HELD_NONE', 0, True, ('Old, firm peat.', 'Used: URSARING.')),
    ('GALARICA_CUFF', 'GALAR CUFF', 3000, 'HELD_NONE', 0, True, ('A twig bracelet.', 'Used: SLOWPOKE.')),
    ('GALARICA_WREATH', 'GALAR WREATH', 3000, 'HELD_NONE', 0, True, ('A twig crown.', 'Used: SLOWPOKE.')),
]


def path(*p):
    return os.path.join(ROOT, *p)


def load(p):
    raw = open(p, encoding='utf-8', newline='').read()
    return raw.replace('\r\n', '\n'), ('\r\n' if '\r\n' in raw else '\n')


def save(p, s, nl):
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))


def camel(const):
    return ''.join(w.capitalize() for w in const.split('_'))


def main():
    cp = path('constants', 'item_constants.asm')
    consts, cnl = load(cp)
    todo = [it for it in NEW_ITEMS if not re.search(r'^\tconst %s\b' % it[0], consts, re.M)]
    if not todo:
        print('all items already added')
        return
    free = re.findall(r'^\tconst (ITEM_[0-9A-F]{2})\s*; ([0-9a-f]{2})', consts, re.M)
    assert len(free) >= len(todo), 'only %d free slots for %d items' % (len(free), len(todo))
    # only items up to ITEM_B3 have effect entries (item_effects.asm): stones get those slots first
    has_effect = [f for f in free if int(f[1], 16) <= 0xb3]
    rest = [f for f in free if int(f[1], 16) > 0xb3]
    stones = [it for it in todo if it[5]]
    held = [it for it in todo if not it[5]]
    assert len(stones) <= len(has_effect), 'not enough slots with an effect entry'
    free = has_effect[:len(stones)] + (has_effect[len(stones):] + rest)[:len(held)]
    todo = stones + held
    names, nnl = load(path('data', 'items', 'names.asm'))
    descs, dnl = load(path('data', 'items', 'descriptions.asm'))
    attrs, anl = load(path('data', 'items', 'attributes.asm'))
    effs, enl = load(path('engine', 'items', 'item_effects.asm'))
    rates, rnl = load(path('data', 'items', 'catch_rate_items.asm'))
    # the k-th item's name line / description pointer line (item 1 = MASTER_BALL)
    name_lines = [m.start() for m in re.finditer(r'^\tli "[^"]*"', names, re.M)]
    desc_lines = [m.start() for m in re.finditer(r'^\tdw \w+', descs[descs.index('ItemDescriptions'):], re.M)]
    desc_base = descs.index('ItemDescriptions')
    edits_n, edits_d = [], []
    new_desc_text = ''
    for (slot, hexnum), (const, name, price, held, param, stone, (d1, d2)) in zip(free, todo):
        n = int(hexnum, 16)
        consts = re.sub(r'^\tconst %s(\s*); %s' % (slot, hexnum), '\tconst %s ; %s (hack)' % (const, hexnum),
                        consts, count=1, flags=re.M)
        edits_n.append((name_lines[n - 1], name))
        edits_d.append((desc_base + desc_lines[n - 1], camel(const) + 'Desc'))
        new_desc_text += '\n%sDesc: ; hack\n\tdb   "%s"\n\tnext "%s@"\n' % (camel(const), d1, d2)
        menu = 'ITEMMENU_PARTY' if stone else 'ITEMMENU_NOUSE'
        attrs, k = re.subn(r'^; %s\n\titem_attribute [^\n]*' % slot,
                           '; %s (hack)\n\titem_attribute %d, %s, %d, CANT_SELECT, ITEM, %s, ITEMMENU_NOUSE'
                           % (const, price, held, param, menu), attrs, count=1, flags=re.M)
        assert k == 1, slot
        if n <= 0xb3:
            effs, k = re.subn(r'^\tdw NoEffect(\s*); %s\b' % slot,
                              '\tdw %-19s ; %s (hack)' % ('EvoStoneEffect' if stone else 'NoEffect', const),
                              effs, count=1, flags=re.M)
            assert k == 1, slot
        else:   # (no effect entry: only a comment in the list after the table)
            effs = re.sub(r'^;\t%s$' % slot, ';\t%s (hack)' % const, effs, count=1, flags=re.M)
        rates = re.sub(r'\bdb %s, ' % slot, 'db %s, ' % const, rates)
        print('%-16s -> slot $%s' % (const, hexnum))
    for pos, name in sorted(edits_n, reverse=True):
        end = names.index('\n', pos)
        names = names[:pos] + '\tli "%s"' % name + names[end:]
    for pos, label in sorted(edits_d, reverse=True):
        end = names_end = descs.index('\n', pos)
        descs = descs[:pos] + '\tdw %s ; hack' % label + descs[names_end:]
    descs = descs.rstrip('\n') + '\n' + new_desc_text
    save(cp, consts, cnl)
    save(path('data', 'items', 'names.asm'), names, nnl)
    save(path('data', 'items', 'descriptions.asm'), descs, dnl)
    save(path('data', 'items', 'attributes.asm'), attrs, anl)
    save(path('engine', 'items', 'item_effects.asm'), effs, enl)
    save(path('data', 'items', 'catch_rate_items.asm'), rates, rnl)


if __name__ == '__main__':
    main()
