#!/usr/bin/env python3
"""
Exports the whole game world (every map) in a format meant for rebuilding it in another
engine (e.g. pokeemerald / pokefirered), outside the repository:

  export_maps.py OUT_DIR

  OUT_DIR/world.json         every map: header, block grid, per-step collision, warps, signs,
                             trigger tiles, people/items (objects), connections, wild Pokémon;
                             every tileset: its blocks (4x4 tiles each) and their collision;
                             world positions of the outdoor maps (stitched by connections)
  OUT_DIR/maps/NAME.json     the same, one file per map
  OUT_DIR/maps/NAME.png      each map rendered (32x32 px per block, day / indoor colours)
  OUT_DIR/world_*.png        the stitched outdoor world: johto, kanto, other (small areas)
  OUT_DIR/tilesets/NAME.png  each tileset's blocks, numbered
  OUT_DIR/scripts/NAME.asm   each map's own scripts and texts (the original source)
  OUT_DIR/README.txt         the format, and how it maps onto the GBA games' maps

Crystal: a block is 32x32 px (4x4 tiles of 8x8) = 2x2 walking steps. The GBA games use 16x16
metatiles (2x2 tiles) = 1 step, so a map of W x H blocks is 2W x 2H metatiles there, and all
event coordinates here are already in steps.
"""
import json
import os
import re
import shutil
import sys
from collections import deque

from PIL import Image, ImageDraw

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def num(v):
    v = v.strip()
    if v.startswith('$'):
        return int(v[1:], 16)
    try:
        return int(v)
    except ValueError:
        return v


# --- tilesets ------------------------------------------------------------------------------

def tileset_files():
    """TILESET_X -> {png, meta, coll, palmap} (paths)"""
    consts = re.findall(r'^\s*const (TILESET_\w+)', read('constants', 'tileset_constants.asm'), re.M)
    table = re.findall(r'^\s*tileset (Tileset\w+)', read('data', 'tilesets.asm'), re.M)[1:]   # (Tileset0 = none)
    gfx = read('gfx', 'tilesets.asm')
    files = {}
    for lab, kind, path in re.findall(r'((?:Tileset\w+::\n)+)(?:INCBIN|INCLUDE) "([^"]+)"', gfx) and [] or []:
        pass
    labels = {}
    for block in re.finditer(r'((?:\w+::\n)+)(?:INCBIN|INCLUDE) "([^"]+)"', gfx):
        for lab in re.findall(r'(\w+)::', block.group(1)):
            labels[lab] = block.group(2)
    pal = read('gfx', 'tileset_palette_maps.asm')
    for block in re.finditer(r'((?:\w+:\n)+)INCLUDE "([^"]+)"', pal):
        for lab in re.findall(r'(\w+):', block.group(1)):
            labels[lab] = block.group(2)
    for const, name in zip(consts, table):
        png = labels.get(name + 'GFX', '').replace('.2bpp.lz', '.png').replace('.2bpp', '.png')
        files[const] = dict(png=png, meta=labels.get(name + 'Meta'), coll=labels.get(name + 'Coll'),
                            palmap=labels.get(name + 'PalMap'))
    return files


def palette_map(path):
    """tile id -> palette name"""
    out, base = {}, {0: 0, 1: 0x80}
    for ln in read(*path.split('/')).split('\n'):
        m = re.match(r'\s*tilepal (\d), (.*)', ln)
        if m:
            bank = int(m.group(1))
            for c in (x.strip() for x in m.group(2).split(',')):
                out[base[bank]] = c
                base[bank] += 1
    return out


def bg_palettes():
    """'day' / 'indoor' -> palette name -> 4 RGB colours"""
    s = read('gfx', 'tilesets', 'bg_tiles.pal')
    out = {}
    for sect in ('day', 'indoor', 'nite'):
        body = s.split('; ' + sect)[1].split('\n\n')[0]
        out[sect] = {}
        for vals, name in re.findall(r'RGB ([\d, ]+) ; (\w+)', body):
            v = [int(x) for x in vals.split(',')]
            out[sect][name.upper()] = [tuple(round(c * 255 / 31) for c in v[i:i + 3]) for i in range(0, 12, 3)]
    return out


def png_index(tile):
    return tile if tile < 0x60 else tile - 0x80 + 0x60


class Tileset:
    def __init__(self, const, files):
        self.const = const
        self.meta = open(os.path.join(ROOT, files['meta']), 'rb').read()
        self.coll = re.findall(r'tilecoll (\w+), (\w+), (\w+), (\w+)', read(*files['coll'].split('/')))
        self.pal = palette_map(files['palmap']) if files['palmap'] else {}
        im = Image.open(os.path.join(ROOT, files['png'])).convert('L')
        self.tiles = [im.crop((x * 8, y * 8, x * 8 + 8, y * 8 + 8))
                      for y in range(im.height // 8) for x in range(im.width // 8)]
        self.cache = {}

    def nblocks(self):
        return len(self.meta) // 16

    def block_tiles(self, b):
        return list(self.meta[b * 16:b * 16 + 16])

    def block_coll(self, b):
        return list(self.coll[b]) if b < len(self.coll) else ['?'] * 4

    def render_block(self, b, colours):
        key = (b, id(colours))
        if key in self.cache:
            return self.cache[key]
        out = Image.new('RGB', (32, 32))
        for k, t in enumerate(self.block_tiles(b)):
            i = png_index(t)
            tile = self.tiles[i] if i < len(self.tiles) else Image.new('L', (8, 8), 255)
            pal = colours.get(self.pal.get(t, 'GRAY'), colours['GRAY'])
            shade = {255: 0, 170: 1, 85: 2, 0: 3}
            rgb = Image.new('RGB', (8, 8))
            px, tp = rgb.load(), tile.load()
            for y in range(8):
                for x in range(8):
                    px[x, y] = pal[shade.get(tp[x, y], 3)]
            out.paste(rgb, ((k % 4) * 8, (k // 4) * 8))
        self.cache[key] = out
        return out


# --- maps ----------------------------------------------------------------------------------

def parse_maps():
    sizes = {c: (int(w), int(h)) for c, w, h in
             re.findall(r'map_const (\w+),\s*(\d+),\s*(\d+)', read('constants', 'map_constants.asm'))}
    groups, g, n = {}, 0, 0
    for ln in read('constants', 'map_constants.asm').split('\n'):
        if re.match(r'\s*newgroup', ln):
            g, n = g + 1, 0
        m = re.match(r'\s*map_const (\w+),', ln)
        if m:
            n += 1
            groups[m.group(1)] = (g, n)
    attrs = {}
    for m in re.finditer(r'map_attributes (\w+), (\w+), (\$?\w+)[^\n]*\n((?:\tconnection [^\n]+\n)*)', read('data', 'maps', 'attributes.asm')):
        conns = [dict(direction=d, map=mc, offset_blocks=int(o))
                 for d, _, mc, o in re.findall(r'connection (\w+), (\w+), (\w+), (-?\d+)', m.group(4))]
        attrs[m.group(1)] = dict(id=m.group(2), border_block=num(m.group(3)), connections=conns)
    maps = []
    for f in re.finditer(r'map (\w+), (TILESET_\w+), (\w+), (\w+), ([^,\n]+), (\w+), (\w+), (\w+)', read('data', 'maps', 'maps.asm')):
        label, ts, env, landmark, music, phone, palette, fish = f.groups()
        music = music.strip()
        a = attrs[label]
        w, h = sizes[a['id']]
        maps.append(dict(name=label, id=a['id'], group=groups[a['id']][0], number=groups[a['id']][1],
                         tileset=ts, environment=env, landmark=landmark, music=music,
                         phone_service=(phone == 'FALSE'), palette=palette, fish_group=fish,
                         width_blocks=w, height_blocks=h, width_steps=w * 2, height_steps=h * 2,
                         border_block=a['border_block'], connections=a['connections']))
    return maps


def blocks_of(label):
    s = read('data', 'maps', 'blocks.asm')
    m = re.search(r'%s_Blocks:\n(?:\w+_Blocks:\n)*\tINCBIN "([^"]+)"' % label, s)
    return open(os.path.join(ROOT, m.group(1)), 'rb').read()


def events_of(label):
    path = os.path.join(ROOT, 'maps', label + '.asm')
    s = open(path, encoding='utf-8').read()
    ev = dict(scene_scripts=[dict(script=a, scene=b) for a, b in re.findall(r'scene_script (\w+)(?:, (\w+))?', s)],
              callbacks=[dict(type=a, script=b) for a, b in re.findall(r'callback (\w+), (\w+)', s)])
    ev['warps'] = [dict(x=int(x), y=int(y), dest_map=m, dest_warp=int(i))
                   for x, y, m, i in re.findall(r'warp_event\s+(\d+),\s*(\d+), (\w+), (\d+)', s)]
    ev['coord_events'] = [dict(x=int(x), y=int(y), scene=sc, script=sp)
                          for x, y, sc, sp in re.findall(r'coord_event\s+(\d+),\s*(\d+), (\w+), (\w+)', s)]
    ev['bg_events'] = [dict(x=int(x), y=int(y), type=t, script=sp)
                       for x, y, t, sp in re.findall(r'bg_event\s+(\d+),\s*(\d+), (\w+), (\w+)', s)]
    objs = []
    for args in re.findall(r'object_event\s+([^\n;]+)', s):
        a = [x.strip() for x in args.split(',')]
        if len(a) < 13:
            continue
        objs.append(dict(x=num(a[0]), y=num(a[1]), sprite=a[2], movement=a[3], range_x=num(a[4]),
                         range_y=num(a[5]), hour_from=num(a[6]), hour_to_or_time=a[7], palette=a[8],
                         type=a[9], sight_range=num(a[10]), script=a[11], hidden_by_flag=a[12]))
    ev['objects'] = objs
    return ev, s


def wild_tables():
    out = {}
    for region in ('johto', 'kanto'):
        s = read('data', 'wild', region + '_grass.asm')
        for m in re.finditer(r'def_grass_wildmons (\w+)\n\tdb ([^;\n]+)[^\n]*\n(.*?)(?=def_grass_wildmons|end_grass_wildmons|\Z)', s, re.S):
            mons = [dict(level=int(l), species=sp) for l, sp in re.findall(r'dbw (\d+), (\w+)', m.group(3))[:21]]
            rates = [x.strip() for x in m.group(2).split(',')]
            out.setdefault(m.group(1), {})['grass'] = dict(
                rates_morn_day_nite=rates, slot_chances=[30, 30, 20, 10, 5, 4, 1],
                morn=mons[0:7], day=mons[7:14], nite=mons[14:21])
        s = read('data', 'wild', region + '_water.asm')
        for m in re.finditer(r'def_water_wildmons (\w+)\n\tdb ([^;\n]+)[^\n]*\n(.*?)(?=def_water_wildmons|end_water_wildmons|\Z)', s, re.S):
            mons = [dict(level=int(l), species=sp) for l, sp in re.findall(r'dbw (\d+), (\w+)', m.group(3))[:3]]
            out.setdefault(m.group(1), {})['water'] = dict(rate=m.group(2).strip(), slot_chances=[60, 30, 10], mons=mons)
    return out


# --- world layout ------------------------------------------------------------------------------

def world_positions(maps):
    """outdoor maps, grouped into connected regions, with block positions"""
    by_id = {m['id']: m for m in maps}
    regions, placed = [], {}
    for start in maps:
        if start['id'] in placed or not start['connections']:
            continue
        pos = {start['id']: (0, 0)}
        q = deque([start['id']])
        while q:
            cur = by_id[q.popleft()]
            cx, cy = pos[cur['id']]
            for c in cur['connections']:
                t = by_id.get(c['map'])
                if not t or t['id'] in pos:
                    continue
                d, o = c['direction'], c['offset_blocks']
                if d == 'north':
                    p = (cx + o, cy - t['height_blocks'])
                elif d == 'south':
                    p = (cx + o, cy + cur['height_blocks'])
                elif d == 'west':
                    p = (cx - t['width_blocks'], cy + o)
                else:
                    p = (cx + cur['width_blocks'], cy + o)
                pos[t['id']] = p
                q.append(t['id'])
        minx = min(p[0] for p in pos.values())
        miny = min(p[1] for p in pos.values())
        region = {k: (x - minx, y - miny) for k, (x, y) in pos.items()}
        for k in region:
            placed[k] = len(regions)
        regions.append(region)
    return regions


# --- main ------------------------------------------------------------------------------------------

README = """POKEMON PRISM - WORLD MAP EXPORT
================================

Everything about the game's maps, made by tools/hack/export_maps.py from the Pokemon Prism
source (a Pokemon Crystal hack), for rebuilding the world in another game/engine (e.g.
pokeemerald or pokefirered).

FILES
-----
world.json          all maps + all tilesets + world positions (one file with everything)
maps/NAME.json      one map each (same content as in world.json)
maps/NAME.png       each map drawn with its real graphics (day colours outdoors)
world_johto.png     the outdoor maps stitched together by their connections
world_kanto.png     (world_other_N.png: small separate areas)
tilesets/NAME.png   every block of every tileset, numbered (hex)
scripts/NAME.asm    each map's original scripts and texts (people's dialogue etc.)
reference/          game-wide data the maps refer to: trainer teams (parties), fishing,
                    Headbutt trees, swarms, Bug-Catching Contest, roaming, shops, town-map
                    landmarks, fly points

UNITS
-----
Crystal maps are made of BLOCKS: 32x32 pixels = 4x4 tiles of 8x8 = 2x2 walking steps.
Events (warps, signs, people, triggers) use STEPS (x, y from the top left, starting at 0).
In the GBA games a map is made of METATILES of 16x16 pixels = 1 step, so:
  GBA map width/height  = width_steps / height_steps here (2 x the blocks)
  GBA event x, y        = the same numbers as here
  collision             = maps[].collision: one name per step (FLOOR, WALL, WATER,
                          TALL_GRASS, LEDGE/HOP_*, CUT_TREE, DOOR, WARP_*, COUNTER, NAP...)

PER MAP (world.json "maps")
---------------------------
name, id               map label / constant (e.g. Route29 / ROUTE_29)
group, number          Crystal map group and number
tileset                TILESET_* (the tileset's blocks are in world.json "tilesets")
environment            TOWN, ROUTE, INDOOR, CAVE, DUNGEON, GATE, ENVIRONMENT_5 (~ GBA map_type)
landmark               area name on the town map (~ GBA region_map_section)
music                  MUSIC_* (~ GBA music)
phone_service, palette, fish_group
width_blocks/height_blocks, width_steps/height_steps
border_block           the block shown outside the map's edges (~ GBA border)
blocks                 rows of block numbers (width_blocks per row)
collision              rows of steps: the collision of every step
connections            [{direction, map, offset_blocks}]: the neighbouring map; offset in
                       blocks (x for north/south, y for east/west); GBA connections use an
                       offset in metatiles = 2 x offset_blocks
warps                  [{x, y, dest_map, dest_warp}]: dest_warp counts from 1 (GBA from 0)
coord_events           trigger tiles [{x, y, scene, script}] (~ GBA coord_events/triggers)
bg_events              signs and other things you read [{x, y, type, script}]
objects                people, item balls, trees, boulders... [{x, y, sprite, movement,
                       range_x, range_y, hour_from, hour_to_or_time, palette, type,
                       sight_range (trainers), script, hidden_by_flag}]
scene_scripts, callbacks   map-entry logic (see scripts/NAME.asm)
wild                   grass (morn/day/nite slots, chances 30/30/20/10/5/4/1 %) and water
                       (60/30/10 %) encounters, if any

TILESETS (world.json "tilesets")
--------------------------------
For each tileset: its png, and every block's 16 tile numbers (4 rows of 4) and the
collision of its 4 steps (top left, top right, bottom left, bottom right). To redraw a
block as GBA metatiles: its 4 quarters (2x2 tiles each) are 4 metatiles.

WORLD (world.json "world")
--------------------------
Regions of connected outdoor maps, each map's top-left position in blocks within its region.

NOTES
-----
- Colours in the pictures are approximate (day palette outdoors, indoor palette inside).
- Hack additions are included: Gen 3 legendary areas (Ruins of Alph chambers, Whirl Islands
  Kyogre chamber, Cinnabar Volcano), benches (NAP collision) on routes, the Pokemon Center
  posters.
"""


def main():
    out = sys.argv[1]
    for sub in ('maps', 'tilesets', 'scripts'):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    files = tileset_files()
    pals = bg_palettes()
    tilesets = {}
    maps = parse_maps()
    wild = wild_tables()
    world = world_positions(maps)
    # tilesets
    ts_json = {}
    for const, f in files.items():
        if not f['meta'] or not f['png']:
            continue
        t = Tileset(const, f)
        tilesets[const] = t
        ts_json[const] = dict(png=f['png'], blocks=[dict(tiles=t.block_tiles(b), collision=t.block_coll(b))
                                                     for b in range(t.nblocks())])
        sheet = Image.new('RGB', (16 * 36, ((t.nblocks() + 15) // 16) * 44), (40, 40, 40))
        d = ImageDraw.Draw(sheet)
        for b in range(t.nblocks()):
            x, y = (b % 16) * 36, (b // 16) * 44
            sheet.paste(t.render_block(b, pals['day']), (x + 2, y + 10))
            d.text((x + 2, y), '%02x' % b, fill=(255, 255, 255))
        sheet.save(os.path.join(out, 'tilesets', const[8:].lower() + '.png'))
    # maps
    for m in maps:
        t = tilesets[m['tileset']]
        blk = blocks_of(m['name'])
        w, h = m['width_blocks'], m['height_blocks']
        m['blocks'] = [list(blk[y * w:(y + 1) * w]) for y in range(h)]
        coll = [[None] * (w * 2) for _ in range(h * 2)]
        for by in range(h):
            for bx in range(w):
                c = t.block_coll(blk[by * w + bx])
                for k in range(4):
                    coll[by * 2 + k // 2][bx * 2 + k % 2] = c[k]
        m['collision'] = coll
        ev, src = events_of(m['name'])
        m.update(ev)
        if m['id'] in wild:
            m['wild'] = wild[m['id']]
        open(os.path.join(out, 'scripts', m['name'] + '.asm'), 'w', encoding='utf-8').write(src)
        colours = pals['day'] if m['environment'] in ('TOWN', 'ROUTE') else pals['indoor']
        img = Image.new('RGB', (w * 32, h * 32))
        for by in range(h):
            for bx in range(w):
                img.paste(t.render_block(blk[by * w + bx], colours), (bx * 32, by * 32))
        img.save(os.path.join(out, 'maps', m['name'] + '.png'))
        json.dump(m, open(os.path.join(out, 'maps', m['name'] + '.json'), 'w', encoding='utf-8'), indent=1)
    # world pictures
    by_id = {m['id']: m for m in maps}
    for k, region in enumerate(sorted(world, key=len, reverse=True)):
        if len(region) < 2:
            continue
        W = max(x + by_id[i]['width_blocks'] for i, (x, y) in region.items())
        H = max(y + by_id[i]['height_blocks'] for i, (x, y) in region.items())
        img = Image.new('RGB', (W * 32, H * 32), (0, 0, 0))
        for i, (x, y) in region.items():
            img.paste(Image.open(os.path.join(out, 'maps', by_id[i]['name'] + '.png')), (x * 32, y * 32))
        name = 'johto' if 'NEW_BARK_TOWN' in region else 'kanto' if 'PALLET_TOWN' in region else 'other_%d' % (k + 1)
        img.save(os.path.join(out, 'world_%s.png' % name))
    world_json = [{i: dict(x_blocks=x, y_blocks=y) for i, (x, y) in r.items()} for r in sorted(world, key=len, reverse=True)]
    json.dump(dict(source='Pokemon Prism (Pokemon Crystal hack)', maps=maps, tilesets=ts_json, world=world_json),
              open(os.path.join(out, 'world.json'), 'w', encoding='utf-8'))
    # game-wide data the maps refer to (trainer teams, fishing, headbutt trees, shops...)
    ref = os.path.join(out, 'reference')
    os.makedirs(ref, exist_ok=True)
    for f in ('data/trainers/parties.asm', 'data/trainers/class_names.asm', 'data/wild/fish.asm',
              'data/wild/treemons.asm', 'data/wild/treemon_maps.asm', 'data/wild/swarm_grass.asm',
              'data/wild/swarm_water.asm', 'data/wild/bug_contest_mons.asm', 'data/wild/roammon_maps.asm',
              'data/items/marts.asm', 'data/maps/landmarks.asm', 'data/maps/spawn_points.asm',
              'data/maps/flypoints.asm', 'constants/landmark_constants.asm', 'constants/music_constants.asm'):
        if os.path.exists(os.path.join(ROOT, f)):
            shutil.copy(os.path.join(ROOT, f), os.path.join(ref, f.replace('/', '__')))
    open(os.path.join(out, 'README.txt'), 'w', encoding='utf-8', newline='\r\n').write(README)
    print('%d maps, %d tilesets, %d world regions -> %s' % (len(maps), len(ts_json), len(world), out))


if __name__ == '__main__':
    main()
