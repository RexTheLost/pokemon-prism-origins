#!/usr/bin/env python3
"""
Places Generation 3 Pokémon in the wild (grass/cave, surfing and fishing tables).

Each entry replaces one slot of an existing table, so the original Pokémon of each area
stay in the common slots. Grass slots per time of day: 0-1 30%, 2 20%, 3 10%, 4 5%, 5 4%,
6 1%. Water slots: 0 60%, 1 30%, 2 10%.

Run once from the repository root (refuses to run twice).
"""
import re
import sys

# (map, times m/d/n, slot, species, level)
GRASS = [
    # early Johto
    ('ROUTE_29', 'md', 2, 'TAILLOW', 3),
    ('ROUTE_29', 'md', 3, 'ZIGZAGOON', 3),
    ('ROUTE_29', 'n', 3, 'POOCHYENA', 3),
    ('ROUTE_46', 'n', 3, 'POOCHYENA', 3),
    ('ROUTE_30', 'md', 2, 'WURMPLE', 4),
    ('ROUTE_31', 'md', 3, 'SEEDOT', 5),
    ('ROUTE_31', 'md', 4, 'WURMPLE', 4),
    ('ROUTE_32', 'md', 3, 'LOTAD', 6),
    ('ROUTE_32', 'md', 4, 'WINGULL', 7),
    ('ROUTE_32', 'n', 6, 'MUDKIP', 7),
    ('ROUTE_33', 'md', 3, 'SKITTY', 6),
    ('ROUTE_33', 'md', 4, 'NINCADA', 7),
    ('ILEX_FOREST', 'm', 3, 'SILCOON', 7),
    ('ILEX_FOREST', 'd', 3, 'CASCOON', 7),
    ('ILEX_FOREST', 'md', 4, 'SLAKOTH', 7),
    ('ILEX_FOREST', 'md', 6, 'TREECKO', 6),
    ('ILEX_FOREST', 'n', 2, 'SHROOMISH', 7),
    ('ROUTE_36', 'md', 4, 'SPINDA', 5),
    ('ROUTE_36', 'mdn', 6, 'TORCHIC', 5),
    ('SPROUT_TOWER_2F', 'n', 3, 'SHUPPET', 4),
    ('SPROUT_TOWER_2F', 'n', 5, 'DUSKULL', 5),
    ('SPROUT_TOWER_3F', 'n', 3, 'SHUPPET', 4),
    ('SPROUT_TOWER_3F', 'n', 5, 'DUSKULL', 5),
    ('UNION_CAVE_1F', 'mdn', 3, 'WHISMUR', 5),
    ('UNION_CAVE_1F', 'mdn', 4, 'MAKUHITA', 6),
    ('UNION_CAVE_B1F', 'mdn', 4, 'WHISMUR', 7),
    ('UNION_CAVE_B1F', 'mdn', 5, 'NOSEPASS', 8),
    ('UNION_CAVE_B2F', 'mdn', 3, 'LOUDRED', 21),
    ('DARK_CAVE_VIOLET_ENTRANCE', 'mdn', 2, 'ARON', 3),
    ('DARK_CAVE_VIOLET_ENTRANCE', 'd', 4, 'MAWILE', 3),
    ('DARK_CAVE_VIOLET_ENTRANCE', 'n', 4, 'SABLEYE', 4),
    ('DARK_CAVE_BLACKTHORN_ENTRANCE', 'dn', 5, 'SABLEYE', 23),
    ('DARK_CAVE_BLACKTHORN_ENTRANCE', 'n', 4, 'WYNAUT', 20),
    ('RUINS_OF_ALPH_OUTSIDE', 'mdn', 3, 'BALTOY', 20),
    ('RUINS_OF_ALPH_OUTSIDE', 'm', 5, 'LILEEP', 20),
    ('RUINS_OF_ALPH_OUTSIDE', 'd', 5, 'ANORITH', 20),
    ('ROUTE_34', 'md', 3, 'RALTS', 10),
    ('ROUTE_35', 'md', 3, 'SPOINK', 12),
    ('NATIONAL_PARK', 'd', 4, 'ROSELIA', 12),
    ('NATIONAL_PARK', 'n', 3, 'VOLBEAT', 13),
    ('NATIONAL_PARK', 'n', 4, 'ILLUMISE', 13),
    ('ROUTE_37', 'n', 3, 'ILLUMISE', 15),
    ('ROUTE_37', 'n', 4, 'VOLBEAT', 15),
    ('BURNED_TOWER_1F', 'mdn', 3, 'NUMEL', 14),
    ('BURNED_TOWER_B1F', 'mdn', 3, 'TORKOAL', 15),
    # middle Johto
    ('ROUTE_38', 'm', 4, 'PLUSLE', 14),
    ('ROUTE_38', 'd', 4, 'MINUN', 14),
    ('ROUTE_39', 'md', 3, 'ELECTRIKE', 16),
    ('TIN_TOWER_2F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_3F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_4F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_5F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_6F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_7F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_8F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_9F', 'md', 3, 'CHIMECHO', 22),
    ('TIN_TOWER_2F', 'n', 3, 'DUSKULL', 22),
    ('TIN_TOWER_3F', 'n', 4, 'SHUPPET', 23),
    ('TIN_TOWER_5F', 'n', 3, 'DUSKULL', 22),
    ('TIN_TOWER_7F', 'n', 4, 'SHUPPET', 23),
    ('MOUNT_MORTAR_1F_OUTSIDE', 'md', 3, 'ARON', 14),
    ('MOUNT_MORTAR_1F_INSIDE', 'mdn', 3, 'MEDITITE', 14),
    ('MOUNT_MORTAR_1F_INSIDE', 'mdn', 4, 'MAKUHITA', 14),
    ('MOUNT_MORTAR_2F_INSIDE', 'md', 3, 'LAIRON', 32),
    ('MOUNT_MORTAR_B1F', 'md', 3, 'MAWILE', 16),
    ('ROUTE_42', 'md', 3, 'SEVIPER', 15),
    ('ROUTE_42', 'md', 4, 'SWABLU', 15),
    ('ROUTE_43', 'md', 4, 'ZANGOOSE', 16),
    ('ROUTE_44', 'md', 3, 'CASTFORM', 23),
    ('ROUTE_44', 'md', 4, 'ROSELIA', 23),
    ('ROUTE_44', 'md', 5, 'TROPIUS', 25),
    ('ROUTE_44', 'n', 3, 'KECLEON', 24),
    ('ROUTE_45', 'n', 4, 'ABSOL', 26),
    ('ICE_PATH_1F', 'mdn', 3, 'SNORUNT', 23),
    ('ICE_PATH_B1F', 'mdn', 3, 'SNORUNT', 24),
    ('ICE_PATH_B1F', 'mdn', 2, 'SPHEAL', 23),
    ('ICE_PATH_B2F_MAHOGANY_SIDE', 'mdn', 3, 'SNORUNT', 25),
    ('ICE_PATH_B2F_MAHOGANY_SIDE', 'mdn', 2, 'SPHEAL', 24),
    ('ICE_PATH_B2F_BLACKTHORN_SIDE', 'mdn', 3, 'SNORUNT', 25),
    ('ICE_PATH_B2F_BLACKTHORN_SIDE', 'mdn', 2, 'SPHEAL', 24),
    ('ICE_PATH_B3F', 'mdn', 3, 'SNORUNT', 26),
    ('ICE_PATH_B3F', 'mdn', 2, 'SPHEAL', 25),
] + [
    (m, 'mdn', 3, 'SPHEAL', lv) for m, lv in (
        ('WHIRL_ISLAND_NW', 23), ('WHIRL_ISLAND_NE', 23), ('WHIRL_ISLAND_SW', 23),
        ('WHIRL_ISLAND_CAVE', 23), ('WHIRL_ISLAND_SE', 23), ('WHIRL_ISLAND_B1F', 24),
        ('WHIRL_ISLAND_B2F', 25), ('WHIRL_ISLAND_LUGIA_CHAMBER', 26))
] + [
    # Silver Cave
    ('SILVER_CAVE_ROOM_1', 'n', 3, 'AGGRON', 45),
    ('SILVER_CAVE_ROOM_2', 'n', 3, 'DUSCLOPS', 45),
    ('SILVER_CAVE_ROOM_3', 'md', 3, 'SHELGON', 48),
    ('SILVER_CAVE_ROOM_3', 'n', 3, 'BANETTE', 48),
    ('SILVER_CAVE_ITEM_ROOMS', 'mdn', 5, 'BELDUM', 40),
    ('SILVER_CAVE_OUTSIDE', 'md', 4, 'ALTARIA', 41),
    # Kanto
    ('ROUTE_1', 'md', 2, 'ZIGZAGOON', 3),
    ('ROUTE_3', 'md', 4, 'TRAPINCH', 10),
    ('ROUTE_4', 'md', 4, 'CACNEA', 10),
    ('MOUNT_MOON', 'md', 4, 'SOLROCK', 10),
    ('MOUNT_MOON', 'n', 4, 'LUNATONE', 10),
    ('ROUTE_5', 'md', 5, 'RALTS', 14),
    ('ROUTE_6', 'md', 3, 'ZIGZAGOON', 14),
    ('ROUTE_7', 'n', 3, 'MIGHTYENA', 18),
    ('ROUTE_10_NORTH', 'md', 3, 'ELECTRIKE', 15),
    ('ROUTE_11', 'm', 4, 'PLUSLE', 16),
    ('ROUTE_11', 'd', 4, 'MINUN', 16),
    ('ROCK_TUNNEL_1F', 'md', 3, 'ARON', 12),
    ('ROCK_TUNNEL_1F', 'n', 4, 'SABLEYE', 15),
    ('ROCK_TUNNEL_B1F', 'md', 3, 'MAWILE', 14),
    ('ROUTE_13', 'md', 3, 'LINOONE', 25),
    ('ROUTE_14', 'md', 3, 'SWELLOW', 28),
    ('ROUTE_15', 'n', 3, 'MIGHTYENA', 25),
    ('ROUTE_16', 'n', 2, 'GULPIN', 27),
    ('ROUTE_18', 'n', 2, 'GULPIN', 27),
    ('ROUTE_17', 'n', 3, 'SWALOT', 32),
    ('ROUTE_17', 'md', 3, 'SWELLOW', 32),
    ('ROUTE_21', 'md', 3, 'BRELOOM', 30),
    ('ROUTE_21', 'n', 3, 'NUZLEAF', 30),
    ('ROUTE_24', 'md', 2, 'WURMPLE', 10),
    ('ROUTE_24', 'n', 3, 'SHROOMISH', 12),
    ('ROUTE_25', 'm', 3, 'BEAUTIFLY', 12),
    ('ROUTE_25', 'n', 3, 'DUSTOX', 12),
    ('ROUTE_26', 'md', 4, 'TRAPINCH', 30),
    ('ROUTE_27', 'md', 4, 'HARIYAMA', 30),
    ('ROUTE_28', 'md', 3, 'MANECTRIC', 40),
    ('VICTORY_ROAD', 'md', 3, 'LAIRON', 34),
    ('VICTORY_ROAD', 'md', 5, 'BAGON', 32),
    ('VICTORY_ROAD', 'n', 4, 'CAMERUPT', 38),
]

# (map, slot, species, level)
WATER = [
    ('NEW_BARK_TOWN', 1, 'WINGULL', 15),
    ('CHERRYGROVE_CITY', 1, 'WINGULL', 15),
    ('ROUTE_30', 1, 'LOTAD', 15),
    ('ROUTE_31', 1, 'SURSKIT', 15),
    ('VIOLET_CITY', 1, 'LOTAD', 15),
    ('ECRUTEAK_CITY', 1, 'SURSKIT', 15),
    ('ROUTE_32', 2, 'CARVANHA', 20),
    ('ROUTE_34', 1, 'CARVANHA', 15),
    ('ROUTE_35', 1, 'SURSKIT', 15),
    ('ROUTE_40', 1, 'WINGULL', 15),
    ('OLIVINE_CITY', 1, 'WINGULL', 15),
    ('OLIVINE_PORT', 1, 'WAILMER', 15),
    ('ROUTE_41', 1, 'WAILMER', 20),
    ('CIANWOOD_CITY', 1, 'WINGULL', 15),
    ('CIANWOOD_CITY', 2, 'PELIPPER', 25),
    ('ROUTE_42', 1, 'BARBOACH', 15),
    ('ROUTE_44', 2, 'LOMBRE', 25),
    ('WHIRL_ISLAND_SW', 1, 'SPHEAL', 15),
    ('WHIRL_ISLAND_B2F', 1, 'SPHEAL', 20),
    ('ROUTE_9', 1, 'BARBOACH', 10),
    ('ROUTE_24', 1, 'BARBOACH', 5),
    ('ROUTE_22', 1, 'LOTAD', 5),
    ('VIRIDIAN_CITY', 1, 'LOTAD', 5),
    ('ROUTE_28', 1, 'LOMBRE', 35),
    ('ROUTE_19', 1, 'WAILMER', 30),
    ('ROUTE_20', 1, 'WAILMER', 30),
    ('PALLET_TOWN', 1, 'WAILMER', 30),
    ('ROUTE_21', 1, 'PELIPPER', 30),
    ('VERMILION_PORT', 1, 'PELIPPER', 30),
    ('CINNABAR_ISLAND', 2, 'SHARPEDO', 35),
    ('ROUTE_26', 1, 'CARVANHA', 25),
    ('ROUTE_27', 1, 'LUVDISC', 15),
]

# (fishing table label, line number within it, species, level)
FISH = [
    ('.Shore_Good', 2, 'CORPHISH', 20),
    ('.Shore_Super', 2, 'CRAWDAUNT', 40),
    ('.Ocean_Old', 1, 'LUVDISC', 10),
    ('.Ocean_Good', 0, 'WAILMER', 20),
    ('.Ocean_Super', 2, 'SHARPEDO', 40),
    ('.Lake_Old', 1, 'BARBOACH', 10),
    ('.Lake_Good', 2, 'BARBOACH', 20),
    ('.Lake_Super', 2, 'WHISCASH', 40),
    ('.Pond_Good', 2, 'CORPHISH', 20),
    ('.Pond_Super', 3, 'CRAWDAUNT', 40),
    ('.Gyarados_Good', 2, 'FEEBAS', 20),
    ('.Gyarados_Super', 2, 'FEEBAS', 40),
    ('.WhirlIslands_Good', 2, 'CLAMPERL', 20),
    ('.WhirlIslands_Super', 2, 'RELICANTH', 40),
]

MARK = '; hack: gen3_wild'


def edit_tables(path, kind, edits):
    s = open(path, encoding='utf-8', newline='').read()
    if MARK in s:
        sys.exit('%s already edited' % path)
    lines = s.split('\n')
    starts = {}
    for i, ln in enumerate(lines):
        m = re.match(r'\tdef_%s_wildmons (\w+)$' % kind, ln)
        if m:
            starts[m.group(1)] = i
    done = 0
    for e in edits:
        name = e[0]
        if name not in starts:
            continue
        slots = []
        i = starts[name] + 1
        while not lines[i].startswith('\tend_'):
            if lines[i].startswith('\tdbw '):
                slots.append(i)
            i += 1
        if kind == 'grass':
            _, times, slot, species, level = e
            targets = [slots['mdn'.index(t) * 7 + slot] for t in times]
        else:
            _, slot, species, level = e
            targets = [slots[slot]]
        for t in targets:
            lines[t] = '\tdbw %d, %s %s' % (level, species, MARK)
        done += 1
    open(path, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    return {e[0] for e in edits if e[0] in starts}


def edit_fish(path):
    s = open(path, encoding='utf-8', newline='').read()
    if MARK in s:
        sys.exit('%s already edited' % path)
    lines = s.split('\n')
    for label, n, species, level in FISH:
        i = lines.index(label + ':') + 1
        while lines[i].endswith(':'):
            i += 1
        m = re.match(r'(\tdbbw +\d+ percent(?: \+ 1)?,\s+)\d+, \w+$', lines[i + n])
        assert m, lines[i + n]
        lines[i + n] = '%s%d, %s %s' % (m.group(1), level, species, MARK)
    open(path, 'w', encoding='utf-8', newline='').write('\n'.join(lines))


def main():
    found = set()
    for region in ('johto', 'kanto'):
        found |= edit_tables('data/wild/%s_grass.asm' % region, 'grass', GRASS)
    missing = {e[0] for e in GRASS} - found
    assert not missing, missing
    found = set()
    for region in ('johto', 'kanto'):
        found |= edit_tables('data/wild/%s_water.asm' % region, 'water', WATER)
    missing = {e[0] for e in WATER} - found
    assert not missing, missing
    edit_fish('data/wild/fish.asm')
    species = {e[3] for e in GRASS} | {e[2] for e in WATER} | {e[2] for e in FISH}
    print('%d species placed' % len(species))


if __name__ == '__main__':
    main()
