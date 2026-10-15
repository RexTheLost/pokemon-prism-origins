#!/usr/bin/env python3
"""
Battle lab: tests individual moves in a real battle.

The first run plays to the first wild battle (route_starter.play_to_first_battle) and
caches an emulator snapshot of it (tools/hacktest/cache/, per ROM). Each test loads the
snapshot, gives the wild Pokémon plenty of HP and only Splash (so it can't interfere),
teaches Cyndaquil the move, uses it and checks the result in RAM.

Usage: battle_lab.py ROM SYM OUT_DIR [TEST ...]   (all tests by default)
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot, ROOT  # noqa: E402
import route_starter as rs  # noqa: E402

CACHE = os.path.join(os.path.dirname(__file__), 'cache')
STATS = ['atk', 'def', 'spe', 'spa', 'spd', 'acc', 'eva']
BASE = 7    # stat level of an unchanged stat


def move_numbers():
    """MOVE_NAME -> 16-bit move number, from constants/move_constants.asm."""
    out, v = {}, None
    for ln in open(os.path.join(ROOT, 'constants', 'move_constants.asm'), encoding='utf-8'):
        ln = ln.split(';')[0].strip()
        if ln.startswith('const_def'):
            parts = ln.split()
            v = int(parts[1].rstrip(','), 0) if len(parts) > 1 else 0
            if v < 0 or out:        # only the first block (the moves)
                if out:
                    break
        elif ln.startswith('const ') and v is not None:
            out[ln.split()[1]] = v
            v += 1
    return out


class Lab:
    def __init__(self, rom, sym, out):
        self.rom, self.sym, self.out = rom, sym, out
        self.moves = move_numbers()
        os.makedirs(CACHE, exist_ok=True)
        key = hashlib.sha1(open(rom, 'rb').read()).hexdigest()[:16]
        self.state_file = os.path.join(CACHE, 'first_battle_%s.state' % key)
        if not os.path.exists(self.state_file):
            print('(playing to the first battle to make the snapshot...)')
            p = Autopilot(rom, sym, out)
            rs.play_to_first_battle(p, lambda *a: None)
            open(self.state_file, 'wb').write(p.emu.save_state())
            p.close()

    def start(self):
        """A fresh battle from the snapshot, ready for a test."""
        p = Autopilot(self.rom, self.sym, self.out)
        p.step((), 2)
        p.emu.load_state(open(self.state_file, 'rb').read())
        mem = p.emu.memory(2)
        for name, value in (('wEnemyMonHP', 999), ('wEnemyMonMaxHP', 999)):
            mem[p.L[name]], mem[p.L[name] + 1] = value >> 8, value & 0xff
        splash = self.alloc(p, self.moves['SPLASH'])
        for i in range(4):
            mem[p.L['wEnemyMonMoves'] + i] = splash if i == 0 else 0
            mem[p.L['wEnemyMonPP'] + i] = 40 if i == 0 else 0
        return p

    @staticmethod
    def alloc(p, move):
        mem = p.emu.memory(2)
        used = p.L['wMoveIndexTableUsedSlots']
        for slot in range(1, int(mem[used]) + 1):          # already in the table?
            e = p.L['wMoveIndexTableEntries'] + (slot - 1) * 2
            if (int(mem[e]) | int(mem[e + 1]) << 8) == move:
                return slot
        new_id = int(mem[used]) + 1
        e = p.L['wMoveIndexTableEntries'] + (new_id - 1) * 2
        mem[e], mem[e + 1] = move & 0xff, move >> 8
        mem[used] = new_id
        return new_id

    def teach(self, p, name, slot=2, pp=30):
        move_id = self.alloc(p, self.moves[name])
        mem = p.emu.memory(2)
        for moves, pps in (('wBattleMonMoves', 'wBattleMonPP'), ('wPartyMon1Moves', 'wPartyMon1PP')):
            mem[p.L[moves] + slot] = move_id
            mem[p.L[pps] + slot] = pp

    @staticmethod
    def levels(p, side):
        base = p.L['wPlayerStatLevels' if side == 'user' else 'wEnemyStatLevels']
        mem = p.emu.memory(2)
        return {s: int(mem[base + i]) - BASE for i, s in enumerate(STATS)}


# Stat-change tests: move -> ({side: {stat: change}}, attempts allowed for misses/chances)
STAT_TESTS = {
    'BULK_UP':        ({'user': {'atk': 1, 'def': 1}}, 1),
    'CALM_MIND':      ({'user': {'spa': 1, 'spd': 1}}, 1),
    'DRAGON_DANCE':   ({'user': {'atk': 1, 'spe': 1}}, 1),
    'COSMIC_POWER':   ({'user': {'def': 1, 'spd': 1}}, 1),
    'STOCKPILE':      ({'user': {'def': 1, 'spd': 1}}, 1),
    'QUIVER_DANCE':   ({'user': {'spa': 1, 'spd': 1, 'spe': 1}}, 1),
    'COIL':           ({'user': {'atk': 1, 'def': 1, 'acc': 1}}, 1),
    'HONE_CLAWS':     ({'user': {'atk': 1, 'acc': 1}}, 1),
    'WORK_UP':        ({'user': {'atk': 1, 'spa': 1}}, 1),
    'SHELL_SMASH':    ({'user': {'def': -1, 'spd': -1, 'atk': 2, 'spa': 2, 'spe': 2}}, 1),
    'TAIL_GLOW':      ({'user': {'spa': 3}}, 1),
    'COTTON_GUARD':   ({'user': {'def': 3}}, 1),
    'TICKLE':         ({'foe': {'atk': -1, 'def': -1}}, 3),
    'NOBLE_ROAR':     ({'foe': {'atk': -1, 'spa': -1}}, 3),
    'SUPERPOWER':     ({'user': {'atk': -1, 'def': -1}}, 3),
    'CLOSE_COMBAT':   ({'user': {'def': -1, 'spd': -1}}, 3),
    'PSYCHO_BOOST':   ({'user': {'spa': -2}}, 3),
    'LEAF_STORM':     ({'user': {'spa': -2}}, 3),
    'HAMMER_ARM':     ({'user': {'spe': -1}}, 3),
    'FLAME_CHARGE':   ({'user': {'spe': 1}}, 3),
    'POWER_UP_PUNCH': ({'user': {'atk': 1}}, 3),
    'ACID_SPRAY':     ({'foe': {'spd': -2}}, 3),
    'METEOR_MASH':    ({'user': {'atk': 1}}, 25),   # 20% chance
    'CHARGE_BEAM':    ({'user': {'spa': 1}}, 10),   # 70% chance
}


def run_stat_test(lab, name):
    want, attempts = STAT_TESTS[name]
    p = lab.start()
    try:
        lab.teach(p, name)
        dealt = 0
        for _ in range(attempts):
            dealt += rs.use_move(p, 2)
            got = {side: lab.levels(p, side) for side in want}
            if all(got[side][s] == c for side in want for s, c in want[side].items()):
                # and nothing else changed
                others = [(side, s) for side in want for s in STATS if s not in want[side] and got[side][s]]
                p.shot(name.lower())
                return not others, 'changes %s%s' % (
                    {side: {s: c for s, c in got[side].items() if c} for side in got},
                    (', damage %d' % dealt) if dealt else '')
        p.shot(name.lower())
        return False, 'got %s' % {side: {s: c for s, c in lab.levels(p, side).items() if c} for side in want}
    finally:
        p.close()


PSN, BRN, PAR = 1 << 3, 1 << 4, 1 << 6


def put16(p, name, value, offset=0):
    mem = p.emu.memory(2)
    mem[p.L[name] + offset], mem[p.L[name] + offset + 1] = value >> 8, value & 0xff


def put8(p, name, value, offset=0):
    p.emu.memory(2)[p.L[name] + offset] = value


def weights():
    out = {}
    for ln in open(os.path.join(ROOT, 'data', 'pokemon', 'weights.asm'), encoding='utf-8'):
        m = re.match(r'\tdw\s+(\d+) ; (\d+)', ln)
        if m:
            out[int(m.group(2))] = int(m.group(1))
    return out


def heavy_slam_power(p):
    w = weights()
    user = w[p.species_index(p.ram('wBattleMonSpecies'))]
    foe = w[p.species_index(p.ram('wEnemyMonSpecies'))]
    r = min(user // max(foe, 1), 5)
    return [40, 40, 60, 80, 100, 120][r]


# Variable power and other hit effects: name -> [(description, setup(p), check(p, lab) -> (ok, info))]
def power_is(n):
    def check(p, lab):
        got = p.ram('wPlayerMoveStructPower')
        want = n(p) if callable(n) else n
        return got == want, 'power %d (want %d)' % (got, want)
    return check


def speeds(user, foe):
    def setup(p):
        put16(p, 'wBattleMonSpeed', user)
        put16(p, 'wEnemyMonSpeed', foe)
        put16(p, 'wPlayerStats', user, 4)     # (the copies stats are recalculated from)
        put16(p, 'wEnemyStats', foe, 4)
    return setup


def nothing(p):
    pass


HIT_TESTS = {
    'FACADE': [('no status', nothing, power_is(70)),
               ('user poisoned', lambda p: put8(p, 'wBattleMonStatus', PSN), power_is(140))],
    'HEX': [('foe healthy', nothing, power_is(65)),
            ('foe paralyzed', lambda p: put8(p, 'wEnemyMonStatus', PAR), power_is(130))],
    'VENOSHOCK': [('foe paralyzed', lambda p: put8(p, 'wEnemyMonStatus', PAR), power_is(65)),
                  ('foe poisoned', lambda p: put8(p, 'wEnemyMonStatus', PSN), power_is(130))],
    'BRINE': [('foe full HP', nothing, power_is(65)),
              ('foe at 40%', lambda p: put16(p, 'wEnemyMonHP', 400), power_is(130))],
    'PAYBACK': [('user faster', speeds(500, 5), power_is(50)),
                ('foe faster', speeds(5, 500), power_is(100))],
    'ERUPTION': [('full HP', nothing, power_is(150)),
                 ('9 HP', lambda p: put16(p, 'wBattleMonHP', 9),
                  power_is(lambda p: max(1, 150 * 9 // (p.ram('wBattleMonMaxHP') << 8 | p.ram('wBattleMonMaxHP', 1)))))],
    'STORED_POWER': [('no boosts', nothing, power_is(20)),
                     ('ATK+2, SPA+1', lambda p: (put8(p, 'wPlayerStatLevels', 9, 0), put8(p, 'wPlayerStatLevels', 8, 3)), power_is(80))],
    'ELECTRO_BALL': [('5x faster', speeds(100, 20), power_is(150)),
                     ('as fast', speeds(60, 60), power_is(60)),
                     ('slower', speeds(20, 100), power_is(40))],
    'HEAVY_SLAM': [('real weights', nothing, power_is(heavy_slam_power))],
    'KNOCK_OFF': [('no item', nothing, power_is(65)),
                  ('foe holds an item', lambda p: put8(p, 'wEnemyMonItem', 1),
                   lambda p, lab: ((lambda ok, info: (ok and p.ram('wEnemyMonItem') == 0,
                                                       info + ', item now %d' % p.ram('wEnemyMonItem')))(*power_is(97)(p, lab))))],
    'BRICK_BREAK': [('foe has REFLECT and LIGHT SCREEN', lambda p: put8(p, 'wEnemyScreens', (1 << 4) | (1 << 3)),
                     lambda p, lab: (p.ram('wEnemyScreens') & 0x18 == 0, 'screens %02x' % p.ram('wEnemyScreens')))],
    'CLEAR_SMOG': [('foe ATK+2', lambda p: put8(p, 'wEnemyStatLevels', 9, 0),
                    lambda p, lab: (lab.levels(p, 'foe')['atk'] == 0, 'foe levels %s' % lab.levels(p, 'foe')))],
}


def run_hit_test(lab, name):
    results = []
    for desc, setup, check in HIT_TESTS[name]:
        p = lab.start()
        try:
            lab.teach(p, name)
            setup(p)
            ok, info = False, 'missed'
            for _ in range(3):
                dealt = rs.use_move(p, 2)
                ok, info = check(p, lab)
                if ok:
                    break
            p.shot('%s_%s' % (name.lower(), desc.split()[0]))
            results.append((ok, '%s: %s' % (desc, info)))
        finally:
            p.close()
    return all(ok for ok, _ in results), '; '.join(i for _, i in results)


def main():
    rom, sym, out = sys.argv[1:4]
    only = set(sys.argv[4:])
    lab = Lab(rom, sym, out)
    fails = 0
    tests = [(n, run_stat_test) for n in STAT_TESTS] + [(n, run_hit_test) for n in HIT_TESTS]
    for name, run in tests:
        if only and name not in only:
            continue
        try:
            ok, info = run(lab, name)
        except RuntimeError as e:
            ok, info = False, str(e)
        fails += not ok
        print('%s  %-15s %s' % ('PASS' if ok else 'FAIL', name, info), flush=True)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
