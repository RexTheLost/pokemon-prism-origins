#!/usr/bin/env python3
"""
Scarlet/Violet TM moves in real battles (hack; engine/battle/hack_commands_3.asm), on battle_lab.py's
snapshot (Cyndaquil against Route 29's first wild Pokémon). Each test sets up RAM, uses the move and
checks the result in RAM. Tests that switch give the player a second Cyndaquil.

Usage: svmove_test.py ROM SYM OUT_DIR [TEST ...]   (all tests by default)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import battle_lab as bl  # noqa: E402
import route_starter as rs  # noqa: E402
from battle_lab import put8, put16, hp16, enemy_moves  # noqa: E402

PSN, BRN, PAR = 1 << 3, 1 << 4, 1 << 6
FLYING, NORMAL, ICE = 2, 0, 25
BERRY = None


def flags(p, name):
    return p.ram(name)


def setup_second_mon(p):
    mem = p.emu.memory(2)
    L = p.L
    n = L['wPartyMon2'] - L['wPartyMon1']
    for i in range(n):
        mem[L['wPartyMon2'] + i] = mem[L['wPartyMon1'] + i]
    mem[L['wPartyCount']] = 2
    mem[L['wPartySpecies'] + 1] = mem[L['wPartySpecies']]
    mem[L['wPartySpecies'] + 2] = 0xff
    for i in range(11):
        mem[L['wPartyMonNicknames'] + 11 + i] = mem[L['wPartyMonNicknames'] + i]
        mem[L['wPartyMonOTs'] + 11 + i] = mem[L['wPartyMonOTs'] + i]


def use_and_switch(p, slot):
    """Use move SLOT; when the party menu comes up, pick the second Pokémon."""
    rs.open_fight_menu(p)
    rs.select_move(p, slot)
    for _ in range(4):
        p.step(('a',), 4)
        p.step((), 10)
        text = p.screen_text()
        if not ('TACKLE' in text and 'LEER' in text):
            break
    picked = False
    for i in range(160):
        p.step((), 10)
        text = p.screen_text()
        if 'CANCEL' in text and text.count('CYNDAQUIL') >= 2 and not picked:
            p.step((), 60)
            p.step(('down',), 4)
            p.step((), 60)
            for _ in range(6):
                p.step(('a',), 4)
                p.step((), 60)
                if p.ram('wCurBattleMon') == 1:
                    break
            picked = True
            continue
        if 'FIGHT' in text or not p.in_battle():
            break
        if i % 3 == 2:
            p.step(('b',), 4)


def settle(p):
    """Wait until the battle menu is back (or the battle is over) and stays there."""
    seen = 0
    for i in range(60):
        p.step((), 20)
        if not p.in_battle():
            return
        if 'FIGHT' in p.screen_text():
            seen += 1
            if seen >= 2:
                return
        else:
            seen = 0
            p.step(('b',), 4)


def power(p):
    return p.ram('wPlayerMoveStructPower')


def levels(lab, p, side):
    return {s: c for s, c in lab.levels(p, side).items() if c}


def move_id(lab, p, name):
    return lab.alloc(p, lab.moves[name])


results = []


def check(name, ok, info):
    results.append(ok)
    print('%s  %-17s %s' % ('PASS' if ok else 'FAIL', name, info), flush=True)


def run(lab, name, move, setup=None, verify=None, tries=3, slot=2, use=None):
    p = lab.start()
    try:
        lab.teach(p, move, slot)
        ctx = setup(lab, p) if setup else {}
        ctx = ctx or {}
        ok, info = False, 'not run'
        for _ in range(tries):
            ctx['hp'], ctx['foe'] = hp16(p, 'wBattleMonHP'), hp16(p, 'wEnemyMonHP')
            (use or rs.use_move)(p, slot)
            settle(p)
            ok, info = verify(lab, p, ctx)
            if ok:
                break
        p.shot(name.lower())
    except RuntimeError as e:
        ok, info = False, str(e)
    finally:
        p.close()
    check(name, ok, info)


def stat_test(name, move, want_user=None, want_foe=None, tries=3):
    def verify(lab, p, ctx):
        u, f = levels(lab, p, 'user'), levels(lab, p, 'foe')
        return u == (want_user or {}) and f == (want_foe or {}), 'user %s foe %s' % (u, f)
    run(lab_, name, move, verify=verify, tries=tries)


def power_test(name, move, setup, want):
    def verify(lab, p, ctx):
        w = want(p) if callable(want) else want
        return power(p) == w, 'power %d (want %d)' % (power(p), w)
    run(lab_, name, move, setup=setup, verify=verify)


def accurate(lab, p):
    put8(p, 'wPlayerStatLevels', 7 + 6, bl.STATS.index('acc'))


# ------------------------------------------------------------------------------- tests

def t_stats():
    stat_test('TRAILBLAZE', 'TRAILBLAZE', {'spe': 1})
    stat_test('POUNCE', 'POUNCE', want_foe={'spe': -1})
    stat_test('CHILLING_WATER', 'CHILLING_WATER', want_foe={'atk': -1})
    stat_test('SKITTER_SMACK', 'SKITTER_SMACK', want_foe={'spa': -1}, tries=4)
    stat_test('BREAKING_SWIPE', 'BREAKING_SWIPE', want_foe={'atk': -1})
    stat_test('SCALE_SHOT', 'SCALE_SHOT', {'def': -1, 'spe': 1}, tries=4)
    stat_test('CHARGE', 'CHARGE', {'spd': 1})


def foe_weight(p):
    w = bl.weights()[p.species_index(p.ram('wEnemyMonSpecies'))]
    for t, pw in ((100, 20), (250, 40), (500, 60), (1000, 80), (2000, 100)):
        if w < t:
            return pw
    return 120


def t_power():
    power_test('GRASS_KNOT', 'GRASS_KNOT', None, foe_weight)
    power_test('LOW_KICK', 'LOW_KICK', None, foe_weight)
    power_test('HARD_PRESS full', 'HARD_PRESS', None, 100)
    power_test('HARD_PRESS 40%', 'HARD_PRESS', lambda lab, p: put16(p, 'wEnemyMonHP', 400), 40)
    power_test('TEMPER_FLARE', 'TEMPER_FLARE', None, 75)
    power_test('TEMPER_FLARE fail', 'TEMPER_FLARE', lambda lab, p: put8(p, 'wPlayerLastMoveFlags', 2), 150)
    power_test('STOMPING_TANTRUM', 'STOMPING_TANTRUM', lambda lab, p: put8(p, 'wPlayerLastMoveFlags', 2), 150)
    power_test('LASH_OUT', 'LASH_OUT', None, 75)

    def leer_first(lab, p):
        bl.speeds(5, 500)(p)
        enemy_moves(lab, p, ['LEER'])
    power_test('LASH_OUT fell', 'LASH_OUT', leer_first, 150)

    def trick_room(lab, p):
        bl.speeds(500, 5)(p)
        enemy_moves(lab, p, ['LEER'])
        put8(p, 'wTrickRoomCount', 5)
    power_test('TRICK_ROOM order', 'LASH_OUT', trick_room, 150)

    def tailwind(lab, p):
        bl.speeds(5, 8)(p)
        enemy_moves(lab, p, ['LEER'])
        put8(p, 'wPlayerTailwindCount', 4)
    power_test('TAILWIND order', 'LASH_OUT', tailwind, 75)

    def poison_barb(lab, p):
        put8(p, 'wBattleMonItem', bl.item_numbers()['POISON_BARB'])
    power_test('FLING power', 'FLING', poison_barb, 70)


def t_field():
    def v_count(var, want):
        return lambda lab, p, ctx: (p.ram(var) == want, '%s %d (want %d)' % (var, p.ram(var), want))
    run(lab_, 'TRICK_ROOM', 'TRICK_ROOM', verify=v_count('wTrickRoomCount', 4))
    run(lab_, 'GRAVITY', 'GRAVITY', verify=v_count('wGravityCount', 4))
    run(lab_, 'TAILWIND', 'TAILWIND', verify=v_count('wPlayerTailwindCount', 3))
    run(lab_, 'PSYCHIC_TERRAIN', 'PSYCHIC_TERRAIN',
        verify=lambda lab, p, c: (p.ram('wTerrain') == 1 and p.ram('wTerrainCount') == 4,
                                  'terrain %d count %d' % (p.ram('wTerrain'), p.ram('wTerrainCount'))))
    run(lab_, 'MISTY_TERRAIN', 'MISTY_TERRAIN', verify=v_count('wTerrain', 3))
    run(lab_, 'ELECTRIC_TERRAIN', 'ELECTRIC_TERRAIN', verify=v_count('wTerrain', 4))

    def low_hp(lab, p):
        put16(p, 'wBattleMonHP', 5)
    run(lab_, 'GRASSY_TERRAIN', 'GRASSY_TERRAIN', setup=low_hp,
        verify=lambda lab, p, c: (p.ram('wTerrain') == 2 and hp16(p, 'wBattleMonHP') > 5,
                                  'terrain %d HP 5 -> %d' % (p.ram('wTerrain'), hp16(p, 'wBattleMonHP'))))

    def psychic_on(lab, p):
        put8(p, 'wTerrain', 1)
        put8(p, 'wTerrainCount', 5)
        put8(p, 'wEnemyMonType1', NORMAL)   # (Pidgey flies: not protected)
        put8(p, 'wEnemyMonType2', NORMAL)
    run(lab_, 'PSYCHIC_TERRAIN blocks', 'QUICK_ATTACK', setup=psychic_on,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') == 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')), tries=1)

    def terrain_end(lab, p):
        put8(p, 'wTerrain', 2)
        put8(p, 'wTerrainCount', 1)
    run(lab_, 'terrain ends', 'TRAILBLAZE', setup=terrain_end,
        verify=lambda lab, p, c: (p.ram('wTerrain') == 0, 'terrain %d' % p.ram('wTerrain')), tries=1)

    def ice(lab, p):
        put8(p, 'wTerrain', 2)
        put8(p, 'wTerrainCount', 5)
    run(lab_, 'ICE_SPINNER', 'ICE_SPINNER', setup=ice,
        verify=lambda lab, p, c: (p.ram('wTerrain') == 0, 'terrain %d' % p.ram('wTerrain')))

    def snow_spore(lab, p):
        put8(p, 'wTerrain', 4)
        put8(p, 'wTerrainCount', 5)
        enemy_moves(lab, p, ['SPORE'])
    run(lab_, 'ELECTRIC no sleep', 'TRAILBLAZE', setup=snow_spore,
        verify=lambda lab, p, c: (p.ram('wBattleMonStatus') & 7 == 0, 'status %02x' % p.ram('wBattleMonStatus')),
        tries=1)

    def misty_toxic(lab, p):
        put8(p, 'wTerrain', 3)
        put8(p, 'wTerrainCount', 5)
        enemy_moves(lab, p, ['TOXIC'])
    run(lab_, 'MISTY no status', 'TRAILBLAZE', setup=misty_toxic,
        verify=lambda lab, p, c: (p.ram('wBattleMonStatus') == 0, 'status %02x' % p.ram('wBattleMonStatus')),
        tries=1)

    def flying(lab, p):
        put8(p, 'wEnemyMonType1', FLYING)
        put8(p, 'wEnemyMonType2', FLYING)
    run(lab_, 'EARTHQUAKE flying', 'EARTHQUAKE', setup=flying,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') == 999, 'foe HP %d (no damage)' % hp16(p, 'wEnemyMonHP')),
        tries=1)

    def flying_gravity(lab, p):
        flying(lab, p)
        put8(p, 'wGravityCount', 5)
    run(lab_, 'GRAVITY grounds', 'EARTHQUAKE', setup=flying_gravity,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')))
    run(lab_, 'SMACK_DOWN', 'SMACK_DOWN', setup=flying,
        verify=lambda lab, p, c: (p.ram('wEnemyHackStatus') & 2 != 0, 'foe status bits %02x' % p.ram('wEnemyHackStatus')))

    def hail(lab, p):
        put16(p, 'wBattleMonHP', 20)
    run(lab_, 'SNOWSCAPE', 'SNOWSCAPE', setup=hail,
        verify=lambda lab, p, c: (p.ram('wBattleWeather') == 4 and hp16(p, 'wBattleMonHP') == 20,
                                  'weather %d, HP %d (no damage)' % (p.ram('wBattleWeather'), hp16(p, 'wBattleMonHP'))))


def t_block():
    def taunted(lab, p):
        enemy_moves(lab, p, ['LEER'])
        put8(p, 'wEnemyTauntCount', 3)
    run(lab_, 'TAUNT blocks', 'TRAILBLAZE', setup=taunted,
        verify=lambda lab, p, c: ('def' not in levels(lab, p, 'user'), 'user %s' % levels(lab, p, 'user')), tries=1)
    run(lab_, 'TAUNT', 'TAUNT',
        verify=lambda lab, p, c: (p.ram('wEnemyTauntCount') in (2, 3), 'foe taunt %d' % p.ram('wEnemyTauntCount')))

    def chop(lab, p):
        enemy_moves(lab, p, ['GROWL'])
        accurate(lab, p)
    run(lab_, 'THROAT_CHOP', 'THROAT_CHOP', setup=chop,
        verify=lambda lab, p, c: (p.ram('wEnemyThroatChopCount') == 1 and 'atk' not in levels(lab, p, 'user'),
                                  'count %d, user %s' % (p.ram('wEnemyThroatChopCount'), levels(lab, p, 'user'))))

    def noise(lab, p):
        enemy_moves(lab, p, ['RECOVER'])
        put16(p, 'wEnemyMonHP', 500)
        bl.speeds(500, 5)(p)
    run(lab_, 'PSYCHIC_NOISE', 'PSYCHIC_NOISE', setup=noise,
        verify=lambda lab, p, c: (p.ram('wEnemyHealBlockCount') == 1 and hp16(p, 'wEnemyMonHP') < c['foe'],
                                  'block %d, foe HP %d -> %d' % (p.ram('wEnemyHealBlockCount'), c['foe'],
                                                                 hp16(p, 'wEnemyMonHP'))))

    def imprison(lab, p):
        enemy_moves(lab, p, ['TACKLE'])
    run(lab_, 'IMPRISON', 'IMPRISON', setup=imprison,
        verify=lambda lab, p, c: (p.ram('wPlayerHackStatus') & 4 != 0 and hp16(p, 'wBattleMonHP') == c['hp'],
                                  'bits %02x, HP %d -> %d' % (p.ram('wPlayerHackStatus'), c['hp'],
                                                              hp16(p, 'wBattleMonHP'))), tries=1)

    def tackle_first(lab, p):
        enemy_moves(lab, p, ['TACKLE'])
        bl.speeds(5, 500)(p)
    run(lab_, 'FOCUS_PUNCH hit', 'FOCUS_PUNCH', setup=tackle_first,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') == 999, 'foe HP %d (lost focus)' % hp16(p, 'wEnemyMonHP')),
        tries=1)
    run(lab_, 'FOCUS_PUNCH', 'FOCUS_PUNCH', setup=accurate,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')))
    run(lab_, 'UPPER_HAND fails', 'UPPER_HAND',
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') == 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')), tries=1)

    def quick(lab, p):
        enemy_moves(lab, p, ['QUICK_ATTACK'])
    run(lab_, 'UPPER_HAND', 'UPPER_HAND', setup=quick,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999 and hp16(p, 'wBattleMonHP') == c['hp'],
                                  'foe HP %d, user HP %d -> %d (flinched)' % (hp16(p, 'wEnemyMonHP'), c['hp'],
                                                                             hp16(p, 'wBattleMonHP'))))


def t_items():
    items = bl.item_numbers()
    run(lab_, 'POLTERGEIST none', 'POLTERGEIST',
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') == 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')), tries=1)

    def foe_item(lab, p):
        put8(p, 'wEnemyMonItem', items['BERRY'])
        put8(p, 'wEnemyMonType1', FLYING)   # (GHOST can't hit NORMAL types)
        put8(p, 'wEnemyMonType2', FLYING)
    run(lab_, 'POLTERGEIST', 'POLTERGEIST', setup=foe_item,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')))

    def bite(lab, p):
        foe_item(lab, p)
        put16(p, 'wBattleMonHP', 5)
    run(lab_, 'BUG_BITE', 'BUG_BITE', setup=bite,
        verify=lambda lab, p, c: (hp16(p, 'wBattleMonHP') == 15 and p.ram('wEnemyItemsUsedUp') == 1
                                  and p.ram('wEnemyMonItem') == items['BERRY'],
                                  'HP 5 -> %d, foe items used up %02x, foe item %d'
                                  % (hp16(p, 'wBattleMonHP'), p.ram('wEnemyItemsUsedUp'), p.ram('wEnemyMonItem'))))

    def barb(lab, p):
        put8(p, 'wBattleMonItem', items['POISON_BARB'])
        accurate(lab, p)
    run(lab_, 'FLING', 'FLING', setup=barb,
        verify=lambda lab, p, c: (p.ram('wPlayerItemsUsedUp') == 1 and p.ram('wBattleMonItem') == items['POISON_BARB']
                                  and hp16(p, 'wEnemyMonHP') < 999,
                                  'used up %02x, item %d, foe HP %d, foe status %02x'
                                  % (p.ram('wPlayerItemsUsedUp'), p.ram('wBattleMonItem'), hp16(p, 'wEnemyMonHP'),
                                     p.ram('wEnemyMonStatus'))))

    def flung(lab, p):
        barb(lab, p)
        put8(p, 'wPlayerItemsUsedUp', 1)
    run(lab_, 'FLING again', 'FLING', setup=flung,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') == 999, 'foe HP %d (fails)' % hp16(p, 'wEnemyMonHP')), tries=1)


def t_hits():
    def half(lab, p):
        accurate(lab, p)
    run(lab_, 'STEEL_BEAM', 'STEEL_BEAM', setup=half,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999 and hp16(p, 'wBattleMonHP') < c['hp'],
                                  'user HP %d -> %d' % (c['hp'], hp16(p, 'wBattleMonHP'))))

    def low(lab, p):
        put16(p, 'wBattleMonHP', 5)
    run(lab_, 'POLLEN_PUFF', 'POLLEN_PUFF', setup=low,
        verify=lambda lab, p, c: (hp16(p, 'wBattleMonHP') > 5, 'user HP 5 -> %d' % hp16(p, 'wBattleMonHP')))

    def strong(lab, p):
        put16(p, 'wBattleMonDefense', 600)
        put16(p, 'wPlayerStats', 600, 2)
        put16(p, 'wBattleMonAttack', 5)
        put16(p, 'wPlayerStats', 5, 0)
    run(lab_, 'BODY_PRESS', 'BODY_PRESS', setup=strong,
        verify=lambda lab, p, c: (999 - hp16(p, 'wEnemyMonHP') > 40 and hp16(p, 'wBattleMonAttack') == 5,
                                  'dealt %d with DEF 600 / ATK 5 (ATK back to %d)'
                                  % (999 - hp16(p, 'wEnemyMonHP'), hp16(p, 'wBattleMonAttack'))))

    def rose(lab, p):
        enemy_moves(lab, p, ['SWORDS_DANCE'])
        bl.speeds(5, 500)(p)
    run(lab_, 'BURNING_JEALOUSY', 'BURNING_JEALOUSY', setup=rose,
        verify=lambda lab, p, c: (p.ram('wEnemyMonStatus') & BRN != 0, 'foe status %02x' % p.ram('wEnemyMonStatus')))
    run(lab_, 'BURNING_JEALOUSY no', 'BURNING_JEALOUSY',
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999 and p.ram('wEnemyMonStatus') == 0,
                                  'foe status %02x' % p.ram('wEnemyMonStatus')))
    run(lab_, 'ALLURING_VOICE', 'ALLURING_VOICE', setup=rose,
        verify=lambda lab, p, c: (p.ram('wEnemySubStatus3') & (1 << 7) != 0,
                                  'foe substatus3 %02x' % p.ram('wEnemySubStatus3')))
    run(lab_, 'METEOR_BEAM', 'METEOR_BEAM',
        verify=lambda lab, p, c: (levels(lab, p, 'user').get('spa') == 1, 'user %s' % levels(lab, p, 'user')), tries=1)
    run(lab_, 'UPROAR', 'UPROAR', tries=1,   # (3 turns locked in, 1 PP)
        verify=lambda lab, p, c: (p.ram('wPlayerUproarCount') == 0 and p.ram('wPlayerSubStatus3') & 2 == 0
                                  and p.ram('wBattleMonPP', 2) & 0x3f == 29 and hp16(p, 'wEnemyMonHP') < 980,
                                  'count %d, PP %d, foe HP %d' % (p.ram('wPlayerUproarCount'),
                                                                p.ram('wBattleMonPP', 2) & 0x3f, hp16(p, 'wEnemyMonHP'))))
    run(lab_, 'DRAGON_TAIL', 'DRAGON_TAIL', setup=accurate,
        verify=lambda lab, p, c: (not p.in_battle(), 'battle over: %s' % (not p.in_battle())))
    run(lab_, 'SKILL_SWAP', 'SKILL_SWAP',
        verify=lambda lab, p, c: (p.ram('wBattleMonType1') != 1 or p.ram('wEnemyMonType1') != 0,
                                  'types %d/%d, %d/%d' % (p.ram('wBattleMonType1'), p.ram('wBattleMonType2'),
                                                          p.ram('wEnemyMonType1'), p.ram('wEnemyMonType2'))))
    run(lab_, 'MISTY_EXPLOSION', 'MISTY_EXPLOSION',
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')), tries=1)
    run(lab_, 'TRIPLE_AXEL', 'TRIPLE_AXEL', setup=accurate,
        verify=lambda lab, p, c: (hp16(p, 'wEnemyMonHP') < 999, 'foe HP %d' % hp16(p, 'wEnemyMonHP')))


def t_switch():
    def two(lab, p):
        setup_second_mon(p)
        accurate(lab, p)
    for move in ('U_TURN', 'VOLT_SWITCH', 'FLIP_TURN'):
        run(lab_, move, move, setup=two, use=use_and_switch, tries=1,
            verify=lambda lab, p, c: (p.ram('wCurBattleMon') == 1 and hp16(p, 'wEnemyMonHP') < 999,
                                      'now out: party mon %d, foe HP %d' % (p.ram('wCurBattleMon') + 1,
                                                                          hp16(p, 'wEnemyMonHP'))))

    def coach(lab, p):
        setup_second_mon(p)
    run(lab_, 'COACHING', 'COACHING', setup=coach, use=use_and_switch, tries=1,
        verify=lambda lab, p, c: (p.ram('wCurBattleMon') == 1 and levels(lab, p, 'user') == {'atk': 1, 'def': 1},
                                  'now out: %d, its stats %s' % (p.ram('wCurBattleMon') + 1, levels(lab, p, 'user'))))
    run(lab_, 'COACHING alone', 'COACHING', tries=1,
        verify=lambda lab, p, c: (levels(lab, p, 'user') == {'atk': 1, 'def': 1}, 'user %s' % levels(lab, p, 'user')))
    run(lab_, 'HELPING_HAND', 'HELPING_HAND', setup=coach, use=use_and_switch, tries=1,
        verify=lambda lab, p, c: (p.ram('wCurBattleMon') == 1 and p.ram('wPlayerHackStatus') & 8 != 0,
                                  'now out: %d, bits %02x' % (p.ram('wCurBattleMon') + 1, p.ram('wPlayerHackStatus'))))

    def rocks(lab, p):
        setup_second_mon(p)
        accurate(lab, p)
        put8(p, 'wPlayerHazards', (1 << 2) | 1)
    run(lab_, 'hazards switch-in', 'U_TURN', setup=rocks, use=use_and_switch, tries=1,
        verify=lambda lab, p, c: (p.ram('wCurBattleMon') == 1 and hp16(p, 'wBattleMonHP') < c['hp']
                                  and p.ram('wBattleMonStatus') & PSN != 0,
                                  'now out: %d, HP %d (full %d), status %02x' % (
                                      p.ram('wCurBattleMon') + 1, hp16(p, 'wBattleMonHP'), c['hp'],
                                      p.ram('wBattleMonStatus'))))
    run(lab_, 'STEALTH_ROCK', 'STEALTH_ROCK', tries=1,
        verify=lambda lab, p, c: (p.ram('wEnemyHazards') & 4 != 0, 'foe side %02x' % p.ram('wEnemyHazards')))
    run(lab_, 'TOXIC_SPIKES', 'TOXIC_SPIKES', tries=1,
        verify=lambda lab, p, c: (p.ram('wEnemyHazards') & 3 == 1, 'foe side %02x' % p.ram('wEnemyHazards')))


def ai_turns(lab, enemy, setup=None, turns=6):
    """Pryce's trainer AI (Mahogany Gym) picks between ENEMY's moves for some turns; returns
    the moves used. Both Pokémon get plenty of HP; the player uses Leer."""
    import teleport as tp
    p = tp.teleport(lab.rom, lab.sym, lab.out, 'MAHOGANY_GYM', 5, 4)
    used = []
    try:
        p.step(('up',), 8)   # (face Pryce: 2 frames sometimes didn't turn)
        p.step((), 10)
        for _ in range(200):
            p.step(('a',), 4)
            p.step((), 20)
            if p.in_battle() and 'FIGHT' in p.screen_text():
                break
        enemy_moves(lab, p, enemy)
        ids = {lab.alloc(p, lab.moves[m]): m for m in enemy}
        for _ in range(turns):
            for side in ('wEnemyMon', 'wBattleMon'):
                put16(p, side + 'HP', 999)
                put16(p, side + 'MaxHP', 999)
            if setup:
                setup(lab, p)
            rs.use_move(p, 1)       # Leer
            settle(p)
            used.append(ids.get(p.ram('wCurEnemyMove'), '?'))
    finally:
        p.close()
    return used


def t_ai():
    used = ai_turns(lab_, ['PSYCHIC_TERRAIN', 'TACKLE'])
    check('AI terrain no use', 'PSYCHIC_TERRAIN' not in used, 'no Psychic moves: used %s' % used)
    used = ai_turns(lab_, ['PSYCHIC_TERRAIN', 'CONFUSION'])
    check('AI terrain helps', 'PSYCHIC_TERRAIN' in used, 'knows Confusion: used %s' % used)
    def not_ice(lab, p):
        put8(p, 'wEnemyMonType1', 0)    # NORMAL (Pryce's lead is an Ice type, Spheal; snow helps those)
        put8(p, 'wEnemyMonType2', 0)
    used = ai_turns(lab_, ['SNOWSCAPE', 'TACKLE'], not_ice)
    check('AI no snow', 'SNOWSCAPE' not in used, 'no Ice: used %s' % used)

    def psychic(lab, p):
        put8(p, 'wTerrain', 1)
        put8(p, 'wTerrainCount', 5)
    used = ai_turns(lab_, ['QUICK_ATTACK', 'TACKLE'], psychic, turns=4)
    check('AI no priority', 'QUICK_ATTACK' not in used, 'Psychic Terrain: used %s' % used)


lab_ = None
GROUPS = {'ai': t_ai, 'stats': t_stats, 'power': t_power, 'field': t_field, 'block': t_block, 'items': t_items,
          'hits': t_hits, 'switch': t_switch}


def main():
    global lab_
    rom, sym, out = sys.argv[1:4]
    lab_ = bl.Lab(rom, sym, out)
    for g in sys.argv[4:] or GROUPS:
        GROUPS[g]()
    print('%d/%d passed' % (sum(results), len(results)))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
