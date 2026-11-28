#!/usr/bin/env python3
"""
Scarlet/Violet TM test (hack, tools/hack/sv_tms.py):
  rom      the TM flags in the ROM's base data match the tmhm lines of data/pokemon/base_stats
  shop     Goldenrod Dept. Store 5F and Celadon Dept. Store 3F: NEWEST TMs, with 3 badges the
           list has 36 TMs; one TM bought: it's counted (wSVTMCounts) and paid for
  pocket   TM51, TM100, TM242 and HM01 in the TM pocket (three-digit numbers)
  teach    TM51 Take Down taught to the party's first Pokémon: learned, the TM used up
  drop     (a ROM copy where a TM is always dropped) beating the snapshot's wild Pokémon leaves a TM it can learn
  nap      (a ROM copy where every hour finds one) a 3-hour nap finds TMs
  corner   Goldenrod Game Corner: NEW TMs 1, the first prize (Flamethrower) for 4000 coins
  save     TMs from TM51 on survive saving and continuing; a save without them (an older save)
           continues with none

Usage: svtm_test.py ROM SYM OUT_DIR [TEST ...]   (all tests by default)
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402
from autopilot import ROOT  # noqa: E402

MONEY = 90000
results = []


def check(ok, info):
    results.append(ok)
    print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def tm_numbers():
    """move constant -> TM number, in the game's order (TMs, then HMs)"""
    s = read('constants', 'item_constants.asm')
    names = re.findall(r'^\s*add_(?:tm|svtm|hm)\s+(\w+)', s, re.M)
    return {n: i + 1 for i, n in enumerate(names)}


TMS = tm_numbers()
FIRST_SV, FIRST_HM = 51, max(TMS.values()) - 6


def money(p):
    return p.ram('wMoney') << 16 | p.ram('wMoney', 1) << 8 | p.ram('wMoney', 2)


def sv_count(p, tmnum):
    return p.ram('wSVTMCounts', tmnum - FIRST_SV)


def set_count(p, tmnum, n):
    mem = p.emu.memory(2)
    if FIRST_SV <= tmnum < FIRST_HM:
        mem[p.L['wSVTMCounts'] + tmnum - FIRST_SV] = n
    elif tmnum >= FIRST_HM:
        mem[p.L['wTMsHMs'] + 50 + tmnum - FIRST_HM] = n
    else:
        mem[p.L['wTMsHMs'] + tmnum - 1] = n


def symbols(sym):
    out = {}
    for ln in open(sym, encoding='utf-8'):
        m = re.match(r'([0-9a-f]+):([0-9a-f]+) (\S+)', ln)
        if m:
            out[m.group(3)] = (int(m.group(1), 16), int(m.group(2), 16))
    return out


def test_rom(rom, sym, out):
    data = open(rom, 'rb').read()
    S = symbols(sym)
    files = re.findall(r'INCLUDE "(data/pokemon/base_stats/\w+\.asm)"',
                       read('data', 'pokemon', 'base_stats.asm') + read('data', 'pokemon', 'base_stats_hoenn.asm'))
    size, tmhm_off, nbytes = 56, 24, 32
    bad = []
    for sid, f in enumerate(files, 1):
        label = 'BaseData1' if sid <= 251 else 'BaseData2'
        bank, addr = S[label]
        i = sid - 1 if sid <= 251 else sid - 252
        off = bank * 0x4000 + addr - 0x4000 + i * size + tmhm_off
        flags = data[off:off + nbytes]
        names = re.search(r'\ttmhm ?([^\n;]*)', read(f)).group(1).strip().split(', ')
        want = {TMS[n] for n in names if n}
        got = {b * 8 + k + 1 for b in range(nbytes) for k in range(8) if flags[b] >> k & 1}
        if want != got:
            bad.append(os.path.basename(f))
    check(not bad, 'TM flags in the ROM match the base stats files for all %d Pokémon%s'
          % (len(files), (' (wrong: %s)' % ', '.join(bad[:8])) if bad else ''))


def badges_setup(n):
    def setup(p):
        mem = p.emu.memory(2)
        for i in range(3):
            mem[p.L['wMoney'] + i] = MONEY >> (8 * (2 - i)) & 0xff
        bits = (1 << n) - 1
        mem[p.L['wBadges']] = bits & 0xff
        mem[p.L['wBadges'] + 1] = bits >> 8
    return setup


def shop(rom, sym, out, name, map_name, x, y):
    p = tp.teleport(rom, sym, out, map_name, x, y, badges_setup(3))
    try:
        p.step(('up',), 2)
        p.step((), 10)
        p.step(('a',), 4)
        p.wait_text('NEWEST', 600, button=None)
        p.step((), 20)
        p.shot('%s_which' % name)
        p.step(('down',), 4)
        p.step((), 10)
        p.step(('a',), 4)                       # NEWEST TMs
        p.wait_text('TM', 600, button=None)
        for _ in range(8):                      # the greeting (two pages), then the list
            p.step((), 50)
            if 'CHARM' in p.screen_text():
                break
            p.step(('a',), 4)
        p.step((), 30)
        p.shot('%s_list' % name)
        text = p.screen_text()
        check('CHARM' in text or 'TAKE DOWN' in text or 'FAKE TEARS' in text,
              '%s: the newest TMs are listed' % name)
        first = TMS['FAKE_TEARS'] if name == 'celadon' else None
        had = {t: sv_count(p, t) for t in range(FIRST_SV, FIRST_HM)}
        for _ in range(3):                      # the first TM, quantity 1, YES
            p.step(('a',), 4)
            p.step((), 60)
        p.shot('%s_bought' % name)
        for _ in range(4):
            p.step(('a',), 4)
            p.step((), 40)
        for _ in range(6):
            p.step(('b',), 4)
            p.step((), 30)
        got = {t: sv_count(p, t) - had[t] for t in had if sv_count(p, t) != had[t]}
        spent = MONEY - money(p)
        check(len(got) == 1 and list(got.values())[0] == 1, '%s: bought one new TM %s' % (name, got))
        check(spent > 0, '%s: paid %d' % (name, spent))
    finally:
        p.close()


def test_shop(rom, sym, out):
    shop(rom, sym, out, 'goldenrod', 'GOLDENROD_DEPT_STORE_5F', 8, 6)
    shop(rom, sym, out, 'celadon', 'CELADON_DEPT_STORE_3F', 7, 2)


def cursor_row(p):
    mem = p.emu.memory(2)
    base = p.L['wTilemap']
    for y in range(18):
        for x in range(20):
            if int(mem[base + y * 20 + x]) == 0xed:   # the menu cursor
                return y
    return -1


def open_tm_pocket(p):
    p.step(('start',), 4)
    p.step((), 30)
    p.wait_text('PACK', 300, button=None)
    # START menu: go to PACK
    for _ in range(10):
        rows = p.screen_text().split('\n')
        pack = next(i for i, r in enumerate(rows) if 'PACK' in r)
        if cursor_row(p) == pack:
            break
        p.step(('down',), 4)
        p.step((), 10)
    p.step(('a',), 4)
    p.step((), 60)
    for _ in range(4):                          # pockets: ITEMS, BALLS, KEY ITEMS, TM/HM
        if p.ram('wCurPocket') == 3:            # TM_HM_POCKET
            break
        p.step(('left',), 4)
        p.step((), 30)


def test_pocket(rom, sym, out):
    def setup(p):
        for t in (51, 100, 242, FIRST_HM):
            set_count(p, t, 3 if t < FIRST_HM else 1)
    p = tp.teleport(rom, sym, out, 'ROUTE_29', 50, 8, setup)
    try:
        open_tm_pocket(p)
        p.shot('pocket')
        text = p.screen_text()
        check(' 51' in text or '51▶' in text or '51' in text, 'pocket shows TM51')
        check('100' in text and '242' in text, 'pocket shows TM100 and TM242 (three digits)')
        check('H1' in text and 'CUT' in text, 'pocket shows HM01 CUT')
        check('TAKE DOWN' in text, 'TM51 is Take Down')
    finally:
        p.close()


def test_teach(rom, sym, out):
    def setup(p):
        set_count(p, 51, 2)
    p = tp.teleport(rom, sym, out, 'ROUTE_29', 50, 8, setup)
    try:
        open_tm_pocket(p)
        p.step(('a',), 4)                       # TM51
        p.step((), 30)
        p.step(('a',), 4)                       # USE
        p.step((), 60)
        for _ in range(12):                     # booted up a TM... YES, to the party menu
            if 'CANCEL' in p.screen_text() and p.ram('wPartyMenuActionText') != 0:
                break
            p.step(('a',), 4)
            p.step((), 40)
        p.shot('teach_booted')
        p.step(('a',), 4)                       # the first Pokémon
        p.step((), 80)
        p.shot('teach_party')
        for _ in range(20):
            if 'learned' in p.screen_text() or 'LEARNED' in p.screen_text():
                break
            t = p.screen_text()
            if 'forget' in t or 'Forget' in t:
                p.step(('b',), 4)  # don't want to forget: shouldn't happen with < 4 moves
            p.step(('a',), 4)
            p.step((), 30)
        p.shot('teach_learned')
        moves = [p.ram('wPartyMon1Moves', i) for i in range(4)]
        check(sv_count(p, 51) == 1, 'TM51 used up: %d left (had 2)' % sv_count(p, 51))
        idx = [p.move_index(m) for m in moves]
        check(36 in idx, 'party Pokémon knows Take Down (move #36): %s' % idx)
    finally:
        p.close()


def patched_rom(rom, sym, out, label, value):
    """A copy of the ROM with the byte after LABEL (a cp's operand) set to value."""
    data = bytearray(open(rom, 'rb').read())
    bank, addr = symbols(sym)[label]
    data[bank * 0x4000 + addr - 0x4000 + 1] = value
    path = os.path.join(out, 'patched_%s.gbc' % label)
    open(path, 'wb').write(bytes(data))
    return path


def sv_total(p):
    return sum(sv_count(p, t) for t in range(FIRST_SV, FIRST_HM))


def learnable_by(species_const):
    s = read('data', 'pokemon', 'base_stats', species_const.lower() + '.asm')
    names = re.search(r'\ttmhm ?([^\n;]*)', s).group(1).strip().split(', ')
    return {TMS[n] for n in names if n}


def test_drop(rom, sym, out):
    import battle_lab as bl
    import route_starter as rs
    prom = patched_rom(rom, sym, out, 'WildTMDrop.chance', 0xff)
    lab = bl.Lab(prom, sym, out)
    p = lab.start()
    try:
        put = p.emu.memory(2)
        # (the snapshot's wild Pokémon depends on the time it was made: Pidgey, Sentret...)
        from species_viewer import species_numbers
        names = {n: c for c, n in species_numbers().items()}
        species = names[p.species_index(p.ram('wEnemyMonSpecies'))]
        put[p.L['wEnemyMonHP']], put[p.L['wEnemyMonHP'] + 1] = 0, 1
        before = {t: sv_count(p, t) for t in range(FIRST_SV, FIRST_HM)}
        rs.use_move(p, 0)                       # Tackle
        for _ in range(60):
            if not p.in_battle():
                break
            p.step(('b',), 4)
            p.step((), 30)
        p.step((), 200)
        p.shot('drop_after')
        got = [t for t in before if sv_count(p, t) > before[t]]
        check(len(got) == 1, 'a TM was left behind: %s' % ['TM%d' % t for t in got])
        check(bool(got) and got[0] in learnable_by(species), 'the wild %s can learn it' % species)
    finally:
        p.close()


def test_nap(rom, sym, out):
    prom = patched_rom(rom, sym, out, 'NapFindTM.chance', 0xff)
    p = tp.teleport(prom, sym, out, 'CHERRYGROVE_POKECENTER_1F', 7, 6)
    try:
        p.step(('up',), 2)
        p.step((), 10)
        p.step(('a',), 4)
        p.wait_text('YES', 300, button=None)
        p.step((), 20)
        p.step(('a',), 4)                           # YES
        for _ in range(80):                         # until the clock screen
            p.step((), 30)
            if 'DAY' in p.screen_text():
                break
            p.step(('a',), 4)
        p.step((), 30)
        p.step(('right',), 4)                       # 3 hours on
        p.step((), 10)
        for _ in range(3):
            p.step(('up',), 4)
            p.step((), 10)
        p.step(('a',), 4)
        p.step((), 60)
        p.step(('a',), 4)                           # YES
        p.step((), 60)
        for _ in range(40):                         # the TMs found
            p.step(('b',), 4)
            p.step((), 40)
        p.shot('nap_tms')
        n = sv_total(p)
        check(n >= 2, 'a 3-hour nap found %d TMs (every hour finds one in this ROM copy)' % n)
    finally:
        p.close()


def test_corner(rom, sym, out):
    def setup(p):
        mem = p.emu.memory(2)
        mem[p.L['wCoins']], mem[p.L['wCoins'] + 1] = 9999 >> 8, 9999 & 0xff
        n = p.ram('wNumKeyItems')
        mem[p.L['wKeyItems'] + n] = 0x36            # COIN_CASE
        mem[p.L['wKeyItems'] + n + 1] = 0xff
        mem[p.L['wNumKeyItems']] = n + 1
    p = tp.teleport(rom, sym, out, 'GOLDENROD_GAME_CORNER', 16, 3, setup)
    try:
        flame = TMS['FLAMETHROWER']
        had = sv_count(p, flame)
        p.step(('up',), 2)
        p.step((), 10)
        for _ in range(12):                         # the vendor's greeting, until the menu
            p.step(('a',), 4)
            p.step((), 40)
            if 'CLASSIC' in p.screen_text():
                break
        p.shot('corner_pages')
        p.step(('down',), 4)
        p.step((), 20)
        p.step(('a',), 4)                           # NEW TMs 1
        p.step((), 60)
        p.shot('corner_new')
        check('TM%d' % flame in p.screen_text(), 'NEW TMs 1 lists TM%d' % flame)
        p.step(('a',), 4)                           # the first one
        p.step((), 60)
        for _ in range(3):                          # YES, here you go
            p.step(('a',), 4)
            p.step((), 60)
        p.mash(200, button='b')
        coins = p.ram('wCoins') << 8 | p.ram('wCoins', 1)
        check(sv_count(p, flame) == had + 1, 'got TM%d FLAMETHROWER (%d)' % (flame, sv_count(p, flame)))
        check(coins == 9999 - 4000, 'paid 4000 coins (%d left)' % coins)
    finally:
        p.close()


def test_save(rom, sym, out):
    import pc_test as pt

    def setup(p):
        set_count(p, 51, 5)
        set_count(p, 200, 7)
    p = tp.teleport(rom, sym, out, 'CHERRYGROVE_POKECENTER_1F', 9, 2, setup)
    pt.save(p)
    sram = bytearray(p.save_ram())
    p.close()
    p = pt.continue_game(rom, sym, out, bytes(sram))
    try:
        check(sv_count(p, 51) == 5 and sv_count(p, 200) == 7,
              'after continuing: TM51 x%d, TM200 x%d (saved 5 and 7)' % (sv_count(p, 51), sv_count(p, 200)))
    finally:
        p.close()
    # an older save: no marker
    S = symbols(sym)
    for label in ('sSVTMCountsMagic', 'sBackupSVTMCountsMagic'):
        bank, addr = S[label]
        sram[bank * 0x2000 + addr - 0xa000] = 0
    p = pt.continue_game(rom, sym, out, bytes(sram))
    try:
        check(sv_total(p) == 0, 'a save from before (no marker) continues with no new TMs (%d)' % sv_total(p))
    finally:
        p.close()


TESTS = {'rom': test_rom, 'shop': test_shop, 'pocket': test_pocket, 'teach': test_teach, 'drop': test_drop,
         'nap': test_nap, 'corner': test_corner, 'save': test_save}


def main():
    rom, sym, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    for name in sys.argv[4:] or TESTS:
        TESTS[name](rom, sym, out)
    print('%d/%d passed' % (sum(results), len(results)))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
