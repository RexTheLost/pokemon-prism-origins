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
        # no held items (Cyndaquil's Berry would heal it mid-test)
        mem[p.L['wBattleMonItem']] = 0
        mem[p.L['wPartyMon1Item']] = 0
        mem[p.L['wEnemyMonItem']] = 0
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
    'GYRO_BALL': [('user 4x slower', speeds(20, 80), power_is(101)),
                  ('user much slower', speeds(5, 500), power_is(150))],
    'ACROBATICS': [('no item', nothing, power_is(110)),
                   ('holds an item', lambda p: put8(p, 'wBattleMonItem', 1), power_is(55))],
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


WATER_T, ICE_T = 21, 25
WEATHER_RAIN, WEATHER_HAIL = 1, 4


def hp16(p, name):
    return p.ram(name) << 8 | p.ram(name, 1)


def stat_levels_changed(p, lab, side):
    return {s: c for s, c in lab.levels(p, side).items() if c}


def enemy_moves(lab, p, names, pp=30):
    mem = p.emu.memory(2)
    for i in range(4):
        mid = lab.alloc(p, lab.moves[names[i]]) if i < len(names) else 0
        mem[p.L['wEnemyMonMoves'] + i] = mid
        mem[p.L['wEnemyMonPP'] + i] = pp if mid else 0


# name -> (setup(lab, p) -> context, [move slots to use], check(lab, p, ctx) -> (ok, info))
def t_fail(lab, p, ctx):
    return hp16(p, 'wEnemyMonHP') == 999 and p.in_battle(), 'foe HP %d' % hp16(p, 'wEnemyMonHP')


def t_burn(lab, p, ctx):
    return p.ram('wEnemyMonStatus') & BRN != 0, 'foe status %02x' % p.ram('wEnemyMonStatus')


def recoil_setup(lab, p):
    enemy_moves(lab, p, ['SPLASH'])
    put8(p, 'wPlayerStatLevels', 7 + 6, STATS.index('acc'))   # accuracy +6: no misses (Head Smash 80%)
    put16(p, 'wBattleMonHP', 19)
    return {}


def t_recoil(div):
    def check(lab, p, ctx):
        dealt = 999 - hp16(p, 'wEnemyMonHP')
        lost = 19 - hp16(p, 'wBattleMonHP')
        want = max(1, dealt // div)
        return dealt > 0 and abs(lost - want) <= 1, 'dealt %d, recoil %d (want about %d)' % (dealt, lost, want)
    return check


def t_hail(lab, p, ctx):
    w = p.ram('wBattleWeather')
    lost = ctx['hp'] - hp16(p, 'wBattleMonHP')
    # hack: Scarlet/Violet snow replaced hail: no damage (svmove_test.py checks the rest)
    return w == WEATHER_HAIL and lost == 0, 'weather %d (snow), user lost %d HP' % (w, lost)


def weather_rain(lab, p):
    put8(p, 'wBattleWeather', WEATHER_RAIN)
    put8(p, 'wWeatherCount', 5)
    return {}


def t_weather_ball(lab, p, ctx):
    power, typ = p.ram('wPlayerMoveStructPower'), p.ram('wPlayerMoveStructType')
    return power == 100 and typ == WATER_T, 'in rain: power %d, type %d' % (power, typ)


def t_yawn(lab, p, ctx):
    asleep = p.ram('wEnemyMonStatus') & 7
    return asleep != 0 and ctx.get('after_first') == 0, 'asleep after turn 1: %s, after turn 2: %s' % (
        bool(ctx.get('after_first')), bool(asleep))


def low_hp(lab, p):
    put16(p, 'wBattleMonHP', 5)
    return {}


def t_aqua(ingrain):
    def check(lab, p, ctx):
        hp = hp16(p, 'wBattleMonHP')
        ok = hp > 5
        info = 'HP 5 -> %d' % hp
        if ingrain:
            cant = p.ram('wPlayerSubStatus5') & 0x80
            ok = ok and cant != 0
            info += ', can\'t switch: %s' % bool(cant)
        return ok, info
    return check


def strength_sap_setup(lab, p):
    enemy_moves(lab, p, ['SPLASH'])
    put16(p, 'wBattleMonHP', 5)
    put16(p, 'wEnemyMonAttack', 8)
    put16(p, 'wEnemyStats', 8)
    return {}


def t_strength_sap(lab, p, ctx):
    hp, top = hp16(p, 'wBattleMonHP'), hp16(p, 'wBattleMonMaxHP')
    atk = lab.levels(p, 'foe')['atk']
    return hp == min(top, 5 + 8) and atk == -1, 'HP 5 -> %d (foe Attack 8), foe ATK %+d' % (hp, atk)


def hail_setup(lab, p):
    enemy_moves(lab, p, ['SPLASH'])
    put8(p, 'wBattleWeather', WEATHER_HAIL)
    put8(p, 'wWeatherCount', 5)
    return {}


def t_aurora_veil(lab, p, ctx):
    screens = p.ram('wPlayerScreens') & 0x18
    return screens == 0x18, 'in hail: REFLECT and LIGHT SCREEN %s' % ('up' if screens == 0x18 else '%02x' % screens)


def boosts(player, foe):
    def setup(lab, p):
        for stat, lv in player.items():
            put8(p, 'wPlayerStatLevels', 7 + lv, STATS.index(stat))
        for stat, lv in foe.items():
            put8(p, 'wEnemyStatLevels', 7 + lv, STATS.index(stat))
        return {}
    return setup


def t_swap(want_player, want_foe):
    def check(lab, p, ctx):
        pl, fo = stat_levels_changed(p, lab, 'user'), stat_levels_changed(p, lab, 'foe')
        return pl == want_player and fo == want_foe, 'user %s, foe %s' % (pl, fo)
    return check


def power_trick_setup(lab, p):
    return {'atk': hp16(p, 'wBattleMonAttack'), 'def': hp16(p, 'wBattleMonDefense')}


def t_power_trick(lab, p, ctx):
    a, d = hp16(p, 'wBattleMonAttack'), hp16(p, 'wBattleMonDefense')
    return (a, d) == (ctx['def'], ctx['atk']), 'ATK/DEF %d/%d -> %d/%d' % (ctx['atk'], ctx['def'], a, d)


def t_soak(lab, p, ctx):
    t = (p.ram('wEnemyMonType1'), p.ram('wEnemyMonType1', 1))
    return t == (WATER_T, WATER_T), 'foe types %s' % (t,)


def t_reflect_type(lab, p, ctx):
    u, f = (p.ram('wBattleMonType1'), p.ram('wBattleMonType1', 1)), (p.ram('wEnemyMonType1'), p.ram('wEnemyMonType1', 1))
    return u == f, 'user types %s, foe %s' % (u, f)


def t_acupressure(lab, p, ctx):
    ch = stat_levels_changed(p, lab, 'user')
    return list(ch.values()) == [2], 'user %s' % ch


def poisoned_user(lab, p):
    put8(p, 'wBattleMonStatus', PSN)
    return {}


def t_psycho_shift(lab, p, ctx):
    u, f = p.ram('wBattleMonStatus'), p.ram('wEnemyMonStatus')
    return u == 0 and f == PSN, 'user status %02x, foe %02x' % (u, f)


def t_memento(lab, p, ctx):
    fo = stat_levels_changed(p, lab, 'foe')
    hp = hp16(p, 'wBattleMonHP')
    return fo == {'atk': -2, 'spa': -2} and hp == 0, 'foe %s, user HP %d' % (fo, hp)


def endeavor_setup(lab, p):
    put16(p, 'wEnemyMonHP', 500)
    put16(p, 'wBattleMonHP', 10)
    return {}


def t_endeavor(lab, p, ctx):
    return hp16(p, 'wEnemyMonHP') == 10, 'foe HP 500 -> %d (user HP 10)' % hp16(p, 'wEnemyMonHP')


def gambit_setup(lab, p):
    put16(p, 'wBattleMonHP', 15)
    return {}


def t_final_gambit(lab, p, ctx):
    f, u = hp16(p, 'wEnemyMonHP'), hp16(p, 'wBattleMonHP')
    return f == 999 - 15 and u == 0, 'foe HP 999 -> %d, user HP %d' % (f, u)


def metal_burst_setup(lab, p):
    enemy_moves(lab, p, ['TACKLE'])
    speeds(5, 500)(p)
    return {'hp': hp16(p, 'wBattleMonHP')}


def t_metal_burst(lab, p, ctx):
    taken = ctx['hp_before'] - hp16(p, 'wBattleMonHP')
    dealt = ctx['foe_before'] - hp16(p, 'wEnemyMonHP')
    return taken > 0 and dealt == taken * 3 // 2, 'took %d, returned %d' % (taken, dealt)


def items_setup(lab, p):
    put8(p, 'wBattleMonItem', 1)
    put8(p, 'wEnemyMonItem', 2)
    return {}


def t_trick(lab, p, ctx):
    u, f = p.ram('wBattleMonItem'), p.ram('wEnemyMonItem')
    return (u, f) == (2, 1), 'items user %d, foe %d' % (u, f)


def t_flatter(lab, p, ctx):
    conf = p.ram('wEnemySubStatus3') & 0x80
    fo = stat_levels_changed(p, lab, 'foe')
    return conf != 0 and fo == {'spa': 1}, 'foe confused: %s, foe %s' % (bool(conf), fo)


def hp_ctx(lab, p):
    return {'hp': hp16(p, 'wBattleMonHP')}


EFFECT_TESTS = {
    'HELPING_HAND':  (lambda lab, p: {}, [2], t_fail),
    'WILL_O_WISP':   (lambda lab, p: {}, [2, 2, 2], t_burn),
    'BRAVE_BIRD':    (recoil_setup, [2], t_recoil(3)),
    'HEAD_SMASH':    (recoil_setup, [2, 2], t_recoil(2)),
    'HAIL':          (hp_ctx, [2], t_hail),
    'WEATHER_BALL':  (weather_rain, [2], t_weather_ball),
    'YAWN':          (lambda lab, p: {}, [2, 1], t_yawn),
    'AQUA_RING':     (low_hp, [2], t_aqua(False)),
    'INGRAIN':       (low_hp, [2], t_aqua(True)),
    # (SKILL_SWAP now scrambles types: svmove_test.py)
    'POWER_SWAP':    (boosts({'atk': 2, 'spa': 1, 'def': 1}, {}), [2], t_swap({'def': 1}, {'atk': 2, 'spa': 1})),
    'GUARD_SWAP':    (boosts({'def': 1, 'atk': 1}, {'spd': -1}), [2], t_swap({'atk': 1, 'spd': -1}, {'def': 1})),
    'POWER_TRICK':   (power_trick_setup, [2], t_power_trick),
    'SOAK':          (lambda lab, p: {}, [2], t_soak),
    'REFLECT_TYPE':  (lambda lab, p: {}, [2], t_reflect_type),
    'ACUPRESSURE':   (lambda lab, p: {}, [2], t_acupressure),
    'PSYCHO_SHIFT':  (poisoned_user, [2], t_psycho_shift),
    'MEMENTO':       (lambda lab, p: {}, [2], t_memento),
    'ENDEAVOR':      (endeavor_setup, [2], t_endeavor),
    'FINAL_GAMBIT':  (gambit_setup, [2], t_final_gambit),
    'METAL_BURST':   (metal_burst_setup, [2, 2, 2], t_metal_burst),
    'TRICK':         (items_setup, [2], t_trick),
    'FLATTER':       (lambda lab, p: {}, [2, 2, 2], t_flatter),
}



def order_setup(enemy_move, user_speed, foe_speed):
    def setup(lab, p):
        enemy_moves(lab, p, [enemy_move])
        speeds(user_speed, foe_speed)(p)
        return {}
    return setup


def t_goes_first(who):
    def check(lab, p, ctx):
        first = 'foe' if p.ram('wEnemyGoesFirst') else 'user'
        return first == who, '%s moved first' % first
    return check


def defenses(defense, spdef):
    def setup(lab, p):
        for name, v in (('wEnemyMonDefense', defense), ('wEnemyDefense', defense),
                        ('wEnemyMonSpclDef', spdef), ('wEnemySpDef', spdef)):
            put16(p, name, v)
        return {}
    return setup


def t_damage(low, high):
    def check(lab, p, ctx):
        dealt = ctx['foe_before'] - hp16(p, 'wEnemyMonHP')
        return low <= dealt <= high, 'dealt %d' % dealt
    return check


def foul_play_setup(lab, p):
    for name, v in (('wEnemyMonAttack', 999), ('wEnemyAttack', 999), ('wBattleMonAttack', 1), ('wPlayerStats', 1)):
        put16(p, name, v)
    return {}


def water_foe(lab, p):
    speeds(5, 500)(p)       # the foe moves first, so the effectiveness checked is Freeze-Dry's
    put8(p, 'wEnemyMonType1', WATER_T)
    put8(p, 'wEnemyMonType1', WATER_T, 1)
    return {}


def t_freeze_dry(lab, p, ctx):
    mod = p.ram('wTypeModifier') & 0x7f
    return mod == 20, 'effectiveness against WATER x%s' % (mod / 10)


EFFECT_TESTS.update({
    'FOCUS_PUNCH':      (order_setup('TACKLE', 500, 5), [2], t_goes_first('foe')),
    'DRAGON_TAIL':      (order_setup('SPLASH', 500, 5), [2], t_goes_first('foe')),
    'FEINT':            (order_setup('QUICK_ATTACK', 5, 500), [2], t_goes_first('user')),
    'FAKE_OUT':         (order_setup('EXTREMESPEED', 5, 500), [2], t_goes_first('user')),
    'AQUA_JET':         (order_setup('TACKLE', 5, 500), [2], t_goes_first('user')),
    'PSYSHOCK':         (defenses(999, 1), [2, 2], t_damage(1, 3)),
    'FOUL_PLAY':        (foul_play_setup, [2, 2], t_damage(60, 999)),
    'FREEZE_DRY':       (water_foe, [2], t_freeze_dry),
    'STRENGTH_SAP':     (strength_sap_setup, [2], t_strength_sap),
    'AURORA_VEIL':      (hail_setup, [2], t_aurora_veil),
})


def run_effect_test(lab, name):
    setup, slots, check = EFFECT_TESTS[name]
    p = lab.start()
    try:
        lab.teach(p, name)
        ctx = setup(lab, p)
        ok, info = False, 'not run'
        for i, slot in enumerate(slots):
            ctx['hp_before'], ctx['foe_before'] = hp16(p, 'wBattleMonHP'), hp16(p, 'wEnemyMonHP')
            rs.use_move(p, slot)
            if name == 'YAWN' and i == 0:
                ctx['after_first'] = p.ram('wEnemyMonStatus') & 7
                continue
            ok, info = check(lab, p, ctx)
            if ok:
                break
        p.shot(name.lower())
        return ok, info
    finally:
        p.close()


def moonblast_damage(lab, item, wait):
    p = lab.start()
    try:
        lab.teach(p, 'MOONBLAST')
        defenses(50, 1)(lab, p)
        put16(p, 'wEnemyMonHP', 999)
        put16(p, 'wEnemyMonMaxHP', 999)
        put8(p, 'wBattleMonItem', item)
        level, spatk = p.ram('wBattleMonLevel'), hp16(p, 'wBattleMonSpclAtk')
        p.step((), wait)     # different random numbers each time
        rs.use_move(p, 2)
        return 999 - hp16(p, 'wEnemyMonHP'), level, spatk
    finally:
        p.close()


def run_fairy_feather_test(lab, name):
    """Moonblast (power 95, neutral, no STAB, foe Special Defense 1) with and without a Fairy
    Feather, six times each. Crystal's formula: (level*2/5+2) * power * SpAtk / SpDef / 50,
    the held item's boost (+10%), +2, then the random roll (217-255 / 255). Every hit must be
    in its range, and some boosted hits above anything possible without the item."""
    feather = item_numbers()['FAIRY_FEATHER']
    runs = [(item, moonblast_damage(lab, item, 1 + w * 7)) for item in (0, feather) for w in range(6)]
    level, spatk = runs[0][1][1:]
    base = (level * 2 // 5 + 2) * 95 * spatk // 1 // 50
    top = {0: base + 2, feather: base * 110 // 100 + 2}
    # critical hits (about double damage) are left out
    hits = {i: [d for item, (d, _, _) in runs if item == i and 0 < d <= top[i] * 3 // 2] for i in top}
    ok = (all(top[i] * 217 // 255 <= d <= top[i] for i in top for d in hits[i])
          and max(hits[feather]) > top[0])
    return ok, 'Moonblast damage %s without (range %d-%d), %s holding FAIRY_FEATHER (range %d-%d)' % (
        hits[0], top[0] * 217 // 255, top[0], hits[feather], top[feather] * 217 // 255, top[feather])


def item_numbers():
    nums, v = {}, None
    for ln in open(os.path.join(ROOT, 'constants', 'item_constants.asm'), encoding='utf-8'):
        m = re.match(r'\s*const_def\s*(\d*)', ln)
        if m and v is None:
            v = int(m.group(1) or 0)
            continue
        m = re.match(r'\s*const (\w+)', ln)
        if m and v is not None:
            nums[m.group(1)] = v
            v += 1
    return nums


def main():
    rom, sym, out = sys.argv[1:4]
    only = set(sys.argv[4:])
    lab = Lab(rom, sym, out)
    fails = 0
    tests = ([(n, run_stat_test) for n in STAT_TESTS] + [(n, run_hit_test) for n in HIT_TESTS]
             + [(n, run_effect_test) for n in EFFECT_TESTS] + [('FAIRY_FEATHER', run_fairy_feather_test)])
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
