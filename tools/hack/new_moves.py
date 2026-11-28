#!/usr/bin/env python3
"""
The moves added for the Generation 3+ Pokémon's modern learnsets (hack), and a generator
that writes them into the game's move tables from PokéAPI's data (power, accuracy, PP,
type, category) plus the hand-made choices below (effect, name, animation, description).

Usage: new_moves.py POKEAPI_CSV_DIR
Writes the generated blocks (between "; hack: generated moves" markers) in:
  constants/move_constants.asm, data/moves/{names,moves,descriptions,animations}.asm,
  data/moves/critical_hit_moves.asm

Effects: an EFFECT_* name. Effects marked with * in NEW_EFFECTS are hack additions; until
one is implemented, FALLBACK gives the existing effect used meanwhile.
"""
import csv
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))

# identifier: (effect, animation, description line 1, line 2)  [name override optional]
# Animations are existing BattleAnim_* names.
MOVES = {
    'fake-out':        ('FAKE_OUT', 'Doubleslap', 'Hits first; makes', 'the foe flinch.'),
    'uproar':          ('UPROAR', 'Screech', 'An uproar that', 'damages the foe.'),
    'stockpile':       ('STOCKPILE', 'DefenseCurl', 'Stores power: ups', 'DEF and SPCL.DEF.'),
    'spit-up':         ('NORMAL_HIT', 'HyperBeam', 'Releases stored', 'power at the foe.'),
    'swallow':         ('HEAL', 'Recover', 'Swallows stored', 'power to heal.'),
    'heat-wave':       ('BURN_HIT', 'FireSpin', 'A hot wind that', 'may burn the foe.'),
    'hail':            ('HAIL', 'Blizzard', 'A hailstorm that', 'hurts all but ICE.'),
    'torment':         ('DISABLE', 'Leer', 'Stops the foe from', 'repeating moves.'),
    'flatter':         ('FLATTER', 'Charm', 'Confuses the foe,', 'but ups SPCL.ATK.'),
    'will-o-wisp':     ('BURN', 'Ember', 'A ghostly flame', 'that burns.'),
    'memento':         ('MEMENTO', 'Selfdestruct', 'The user faints to', 'sharply cut stats.'),
    'facade':          ('FACADE', 'BodySlam', 'Doubles in power', 'if user has status'),
    'focus-punch':     ('NORMAL_HIT', 'MegaPunch', 'A powerful punch', 'that comes last.'),
    'charge':          ('CHARGE', 'ThunderWave', 'Charges power and', 'raises SPCL.DEF.', 'CHARGE'),
    'taunt':           ('TAUNT', 'Leer', 'Taunts the foe to', 'stop its moves.'),
    'helping-hand':    ('HELPING_HAND', 'Growth', 'Helps an ally.', 'Fails alone.'),
    'trick':           ('TRICK', 'Kinesis', 'Swaps held items', 'with the foe.'),
    'role-play':       ('PSYCH_UP', 'PsychUp', 'Mimics the foe\'s', 'stat changes.'),
    'wish':            ('HEAL', 'Moonlight', 'A wish that', 'restores HP.'),
    'ingrain':         ('INGRAIN', 'Absorb', 'Roots to restore', 'HP every turn.'),
    'superpower':      ('SUPERPOWER', 'MegaPunch', 'Strong, but lowers', 'ATTACK & DEFENSE.'),
    'magic-coat':      ('FAIL', 'Reflect', 'Reflects moves.', 'Fails here.'),
    'recycle':         ('FAIL', 'Recover', 'Recycles an item.', 'Fails here.'),
    'brick-break':     ('BRICK_BREAK', 'KarateChop', 'Breaks barriers', 'like REFLECT.'),
    'yawn':            ('YAWN', 'Sing', 'Makes the foe fall', 'asleep next turn.'),
    'knock-off':       ('KNOCK_OFF', 'Slam', 'Knocks away the', 'foe\'s held item.'),
    'endeavor':        ('ENDEAVOR', 'TakeDown', 'Cuts the foe\'s HP', 'to equal user\'s.'),
    'eruption':        ('ERUPTION', 'FireBlast', 'Stronger the more', 'HP the user has.'),
    'skill-swap':      ('SKILL_SWAP', 'PsychUp', 'Swaps stat changes', 'with the foe.'),
    'imprison':        ('IMPRISON', 'Leer', 'Seals moves.', 'Fails here.'),
    'grudge':          ('FAIL', 'Spite', 'A grudge on the', 'foe. Fails here.'),
    'dive':            ('FLY', 'Surf', 'Dives on the 1st,', 'hits on the 2nd.'),
    'arm-thrust':      ('MULTI_HIT', 'CometPunch', 'Thrusts 2 to 5', 'times in a row.'),
    'tail-glow':       ('TAIL_GLOW', 'Flash', 'Drastically raises', 'SPCL.ATK.'),
    'luster-purge':    ('SP_DEF_DOWN_HIT', 'Psybeam', 'A light that may', 'cut SPCL.DEF.'),
    'mist-ball':       ('SP_ATK_DOWN_HIT', 'Psybeam', 'A mist that may', 'cut SPCL.ATK.'),
    'feather-dance':   ('ATTACK_DOWN_2', 'Gust', 'Sharply lowers', 'the foe\'s ATTACK.', 'FEATHERDANCE'),
    'teeter-dance':    ('CONFUSE', 'Supersonic', 'A wobbly dance', 'that confuses.', 'TEETERDANCE'),
    'blaze-kick':      ('BURN_HIT', 'FirePunch', 'A kick that may', 'burn. High crits.'),
    'slack-off':       ('HEAL', 'Recover', 'Slacks off to', 'restore HP.'),
    'hyper-voice':     ('NORMAL_HIT', 'Screech', 'A loud, damaging', 'shout.'),
    'poison-fang':     ('POISON_HIT', 'Bite', 'A bite that may', 'poison the foe.'),
    'crush-claw':      ('DEFENSE_DOWN_HIT', 'Slash', 'A claw that may', 'cut DEFENSE.'),
    'meteor-mash':     ('METEOR_MASH', 'MegaPunch', 'A punch that may', 'raise ATTACK.'),
    'astonish':        ('FLINCH_HIT', 'Lick', 'Startles; may make', 'the foe flinch.'),
    'weather-ball':    ('WEATHER_BALL', 'Swift', 'Its type changes', 'with the weather.', 'WEATHER BALL'),
    'aromatherapy':    ('HEAL_BELL', 'SweetScent', 'A scent that heals', 'party status.', 'AROMATHERAPY'),
    'fake-tears':      ('SP_DEF_DOWN_2', 'Charm', 'Fake crying that', 'cuts SPCL.DEF.'),
    'air-cutter':      ('NORMAL_HIT', 'RazorWind', 'Wind blades with', 'high crit ratio.'),
    'rock-tomb':       ('SPEED_DOWN_HIT', 'RockSlide', 'Rocks that hit and', 'cut SPEED.'),
    'metal-sound':     ('SP_DEF_DOWN_2', 'Screech', 'A screech: sharply', 'cuts SPCL.DEF.'),
    'tickle':          ('TICKLE', 'Charm', 'Tickles to cut', 'ATTACK & DEFENSE.'),
    'cosmic-power':    ('COSMIC_POWER', 'Moonlight', 'Raises DEFENSE and', 'SPCL.DEF.', 'COSMIC POWER'),
    'water-spout':     ('ERUPTION', 'HydroPump', 'Stronger the more', 'HP the user has.'),
    'shadow-punch':    ('ALWAYS_HIT', 'MegaPunch', 'A shadowy punch', 'that never misses.'),
    'extrasensory':    ('FLINCH_HIT', 'Psybeam', 'An odd power that', 'may cause flinch.', 'EXTRASENSORY'),
    'sand-tomb':       ('TRAP_TARGET', 'SandAttack', 'Traps the foe in', 'sand 2-5 turns.'),
    'sheer-cold':      ('OHKO', 'Blizzard', 'A one-hit KO if', 'it hits.'),
    'muddy-water':     ('ACCURACY_DOWN_HIT', 'Surf', 'Muddy water that', 'may cut accuracy.', 'MUDDY WATER'),
    'bullet-seed':     ('MULTI_HIT', 'RazorLeaf', 'Shoots seeds 2-5', 'times in a row.'),
    'aerial-ace':      ('ALWAYS_HIT', 'WingAttack', 'A fast attack that', 'never misses.'),
    'iron-defense':    ('DEFENSE_UP_2', 'Harden', 'Hardens the body:', 'sharply ups DEF.', 'IRON DEFENSE'),
    'block':           ('MEAN_LOOK', 'Leer', 'Blocks the way so', 'the foe can\'t run.'),
    'howl':            ('ATTACK_UP', 'Roar', 'A howl that raises', 'ATTACK.'),
    'dragon-claw':     ('NORMAL_HIT', 'Slash', 'Slashes with sharp', 'claws.'),
    'bulk-up':         ('BULK_UP', 'Harden', 'Raises ATTACK and', 'DEFENSE.'),
    'bounce':          ('FLY', 'Fly', 'Bounces up, then', 'lands on the foe.'),
    'mud-shot':        ('SPEED_DOWN_HIT', 'MudSlap', 'Hurls mud that', 'cuts SPEED.'),
    'poison-tail':     ('POISON_HIT', 'Slam', 'May poison. High', 'crit ratio.'),
    'covet':           ('THIEF', 'Charm', 'Steals the foe\'s', 'held item.'),
    'magical-leaf':    ('ALWAYS_HIT', 'RazorLeaf', 'Leaves that never', 'miss.', 'MAGICAL LEAF'),
    'calm-mind':       ('CALM_MIND', 'Amnesia', 'Raises SPCL.ATK', 'and SPCL.DEF.'),
    'leaf-blade':      ('NORMAL_HIT', 'Slash', 'A leaf blade with', 'high crit ratio.'),
    'dragon-dance':    ('DRAGON_DANCE', 'Agility', 'Raises ATTACK and', 'SPEED.', 'DRAGON DANCE'),
    'rock-blast':      ('MULTI_HIT', 'RockThrow', 'Hurls rocks 2-5', 'times in a row.'),
    'shock-wave':      ('ALWAYS_HIT', 'Thundershock', 'A jolt that never', 'misses.'),
    'water-pulse':     ('CONFUSE_HIT', 'Bubblebeam', 'A pulse that may', 'confuse the foe.'),
    'doom-desire':     ('FUTURE_SIGHT', 'FutureSight', 'Strikes the foe', '2 turns later.'),
    'psycho-boost':    ('PSYCHO_BOOST', 'PsychicM', 'Strong, but cuts', 'the user\'s SP.ATK.', 'PSYCHO BOOST'),
    'roost':           ('HEAL', 'Fly', 'Lands to rest and', 'restore HP.'),
    'gravity':         ('GRAVITY', 'PsychicM', 'Strong gravity.', 'Fails here.'),
    'hammer-arm':      ('HAMMER_ARM', 'MegaPunch', 'A heavy fist that', "cuts user's SPEED."),
    'healing-wish':    ('FAIL', 'Moonlight', 'A wish to heal an', 'ally. Fails here.', 'HEALING WISH'),
    'brine':           ('BRINE', 'WaterGun', 'Doubles in power', 'on a weak foe.'),
    'feint':           ('PRIORITY_HIT', 'QuickAttack', 'A quick feint', 'attack.'),
    'pluck':           ('NORMAL_HIT', 'Peck', 'Pecks at the foe.', ''),
    'tailwind':        ('TAILWIND', 'Gust', 'A tailwind that', 'sharply ups SPEED.'),
    'acupressure':     ('ACUPRESSURE', 'Swift', 'Sharply raises a', 'random stat.', 'ACUPRESSURE'),
    'metal-burst':     ('METAL_BURST', 'MirrorCoat', 'Returns damage', 'with more power.', 'METAL BURST'),
    'close-combat':    ('CLOSE_COMBAT', 'CrossChop', 'Strong, but cuts', 'user\'s DEF/SP.DEF.', 'CLOSE COMBAT'),
    'payback':         ('PAYBACK', 'Bite', 'Stronger if the', 'user moves last.'),
    'assurance':       ('NORMAL_HIT', 'Slam', 'An attack that', 'ensures damage.'),
    'fling':           ('FLING', 'RockThrow', 'Flings an object', 'at the foe.'),
    'psycho-shift':    ('PSYCHO_SHIFT', 'PsychicM', 'Passes the user\'s', 'status to the foe.', 'PSYCHO SHIFT'),
    'power-trick':     ('POWER_TRICK', 'Agility', 'Swaps ATTACK and', 'DEFENSE.', 'POWER TRICK'),
    'gastro-acid':     ('FAIL', 'Acid', 'Stops abilities.', 'Fails here.', 'GASTRO ACID'),
    'copycat':         ('MIRROR_MOVE', 'MirrorMove', 'Copies the foe\'s', 'last move.'),
    'power-swap':      ('POWER_SWAP', 'PsychUp', 'Swaps ATK & SP.ATK', 'changes with foe.'),
    'guard-swap':      ('GUARD_SWAP', 'PsychUp', 'Swaps DEF & SP.DEF', 'changes with foe.'),
    'last-resort':     ('NORMAL_HIT', 'HyperBeam', 'A strong last-', 'resort attack.', 'LAST RESORT'),
    'worry-seed':      ('FAIL', 'LeechSeed', 'Plants a seed that', 'worries. Fails.'),
    'sucker-punch':    ('PRIORITY_HIT', 'CometPunch', 'Strikes first with', 'a sneaky punch.', 'SUCKER PUNCH'),
    'toxic-spikes':    ('TOXIC_SPIKES', 'Spikes', 'Scatters spikes', 'around the foe.', 'TOXIC SPIKES'),
    'aqua-ring':       ('AQUA_RING', 'Bubble', 'A veil of water', 'heals each turn.'),
    'magnet-rise':     ('FAIL', 'Thundershock', 'Levitates with', 'magnetism. Fails.', 'MAGNET RISE'),
    'flare-blitz':     ('RECOIL_33', 'FlameWheel', 'A fiery charge.', 'Hurts the user.'),
    'force-palm':      ('PARALYZE_HIT', 'KarateChop', 'A shock wave that', 'may paralyze.'),
    'rock-polish':     ('SPEED_UP_2', 'Agility', 'Polishes the body:', 'sharply ups SPEED.', 'ROCK POLISH'),
    'poison-jab':      ('POISON_HIT', 'PoisonSting', 'A stab that may', 'poison the foe.'),
    'night-slash':     ('NORMAL_HIT', 'Slash', 'A slash with high', 'crit ratio.', 'NIGHT SLASH'),
    'aqua-tail':       ('NORMAL_HIT', 'Waterfall', 'Swings its tail', 'like a wave.'),
    'seed-bomb':       ('NORMAL_HIT', 'EggBomb', 'Slams down a hard', 'seed shell.'),
    'air-slash':       ('FLINCH_HIT', 'RazorWind', 'An air blade that', 'may cause flinch.'),
    'x-scissor':       ('NORMAL_HIT', 'FurySwipes', 'Slashes in a', 'cross shape.'),
    'bug-buzz':        ('SP_DEF_DOWN_HIT', 'Screech', 'A buzz that may', 'cut SPCL.DEF.'),
    'dragon-pulse':    ('NORMAL_HIT', 'Dragonbreath', 'A shock wave from', 'its mouth.', 'DRAGON PULSE'),
    'dragon-rush':     ('FLINCH_HIT', 'TakeDown', 'A tackle that may', 'cause flinching.'),
    'power-gem':       ('NORMAL_HIT', 'Swift', 'Gem light that', 'damages the foe.'),
    'energy-ball':     ('SP_DEF_DOWN_HIT', 'Solarbeam', 'Nature power that', 'may cut SPCL.DEF.', 'ENERGY BALL'),
    'brave-bird':      ('RECOIL_33', 'SkyAttack', 'A low dive. Hurts', 'the user too.'),
    'earth-power':     ('SP_DEF_DOWN_HIT', 'Earthquake', 'The ground erupts;', 'may cut SPCL.DEF.', 'EARTH POWER'),
    'switcheroo':      ('TRICK', 'Agility', 'Swaps held items', 'very fast.'),
    'nasty-plot':      ('SP_ATK_UP_2', 'PsychUp', 'Plots to sharply', 'raise SPCL.ATK.'),
    'bullet-punch':    ('PRIORITY_HIT', 'MachPunch', 'A fast punch that', 'strikes first.', 'BULLET PUNCH'),
    'ice-shard':       ('PRIORITY_HIT', 'PowderSnow', 'Ice chunks that', 'strike first.'),
    'shadow-claw':     ('NORMAL_HIT', 'FurySwipes', 'A shadow claw with', 'high crit ratio.', 'SHADOW CLAW'),
    'thunder-fang':    ('PARALYZE_HIT', 'Bite', 'A bite that may', 'paralyze.', 'THUNDER FANG'),
    'ice-fang':        ('FREEZE_HIT', 'Bite', 'A bite that may', 'freeze the foe.'),
    'fire-fang':       ('BURN_HIT', 'Bite', 'A bite that may', 'burn the foe.'),
    'shadow-sneak':    ('PRIORITY_HIT', 'Lick', 'A shadow that', 'strikes first.', 'SHADOW SNEAK'),
    'psycho-cut':      ('NORMAL_HIT', 'Slash', 'Mind blades with', 'high crit ratio.'),
    'zen-headbutt':    ('FLINCH_HIT', 'Headbutt', 'A focused butt;', 'may cause flinch.', 'ZEN HEADBUTT'),
    'flash-cannon':    ('SP_DEF_DOWN_HIT', 'ZapCannon', 'Light that may', 'cut SPCL.DEF.', 'FLASH CANNON'),
    'defog':           ('EVASION_DOWN', 'Whirlwind', 'Blows fog away to', 'cut evasion.'),
    'discharge':       ('PARALYZE_HIT', 'Thunderbolt', 'A flare of power', 'that may paralyze.'),
    'lava-plume':      ('BURN_HIT', 'FireBlast', 'Scarlet flames', 'that may burn.'),
    'leaf-storm':      ('LEAF_STORM', 'PetalDance', 'Strong, but cuts', 'SPCL.ATK sharply.'),
    'gunk-shot':       ('POISON_HIT', 'Sludge', 'Filthy junk that', 'may poison.'),
    'iron-head':       ('FLINCH_HIT', 'Headbutt', 'A hard headbutt;', 'may cause flinch.'),
    'stone-edge':      ('NORMAL_HIT', 'RockSlide', 'Sharp stones with', 'high crit ratio.', 'STONE EDGE'),
    'bug-bite':        ('BUG_BITE', 'Bite', 'A biting attack.', ''),
    'charge-beam':     ('CHARGE_BEAM', 'ZapCannon', 'An electric beam;', 'may raise SP.ATK.', 'CHARGE BEAM'),
    'aqua-jet':        ('PRIORITY_HIT', 'Waterfall', 'A water jet that', 'strikes first.'),
    'head-smash':      ('RECOIL_50', 'Headbutt', 'A huge headbutt.', 'Badly hurts user.'),
    'double-hit':      ('DOUBLE_HIT', 'Doubleslap', 'Hits the foe twice', 'in a row.'),
    'hone-claws':      ('HONE_CLAWS', 'Sharpen', 'Ups ATTACK and', 'accuracy.'),
    'wide-guard':      ('FAIL', 'Protect', 'Guards allies.', 'Fails here.'),
    'guard-split':     ('GUARD_SWAP', 'PsychUp', 'Shares DEF & SPDEF', 'changes with foe.', 'GUARD SPLIT'),
    'power-split':     ('POWER_SWAP', 'PsychUp', 'Shares ATK & SPATK', 'changes with foe.', 'POWER SPLIT'),
    'wonder-room':     ('FAIL', 'PsychicM', 'A bizarre room.', 'Fails here.', 'WONDER ROOM'),
    'psyshock':        ('PSYSHOCK', 'PsychicM', 'Odd waves that hit', 'the foe\'s DEFENSE.'),
    'venoshock':       ('VENOSHOCK', 'Sludge', 'Twice as strong on', 'a poisoned foe.'),
    'autotomize':      ('SPEED_UP_2', 'Agility', 'Sheds parts to', 'sharply up SPEED.', 'AUTOTOMIZE'),
    'magic-room':      ('FAIL', 'PsychicM', 'A bizarre room.', 'Fails here.'),
    'smack-down':      ('SMACK_DOWN', 'RockThrow', 'Throws a stone at', 'the foe.', 'SMACK DOWN'),
    'quiver-dance':    ('QUIVER_DANCE', 'Agility', 'Ups SPCL.ATK, SP.', 'DEF and SPEED.', 'QUIVER DANCE'),
    'heavy-slam':      ('HEAVY_SLAM', 'BodySlam', 'Stronger the more', 'the user weighs.'),
    'electro-ball':    ('ELECTRO_BALL', 'ZapCannon', 'Stronger if user', 'is faster.', 'ELECTRO BALL'),
    'soak':            ('SOAK', 'WaterGun', 'Drenches the foe:', 'it becomes WATER.'),
    'flame-charge':    ('FLAME_CHARGE', 'FlameWheel', 'Flames that hit', 'and raise SPEED.', 'FLAME CHARGE'),
    'coil':            ('COIL', 'Wrap', 'Ups ATTACK, DEF.', 'and accuracy.'),
    'acid-spray':      ('ACID_SPRAY', 'Acid', 'Acid that sharply', 'cuts SPCL.DEF.'),
    'foul-play':       ('FOUL_PLAY', 'Pursuit', 'Uses the foe\'s', 'power against it.'),
    'simple-beam':     ('FAIL', 'Psybeam', 'Changes ability.', 'Fails here.', 'SIMPLE BEAM'),
    'entrainment':     ('FAIL', 'Teleport', 'Changes ability.', 'Fails here.', 'ENTRAINMENT'),
    'after-you':       ('FAIL', 'Teleport', 'Lets the foe go.', 'Fails here.'),
    'round':           ('NORMAL_HIT', 'Sing', 'A song that hurts', 'the foe.'),
    'echoed-voice':    ('NORMAL_HIT', 'Screech', 'An echoing voice.', '', 'ECHOED VOICE'),
    'clear-smog':      ('CLEAR_SMOG', 'Smog', 'Smog that removes', 'stat changes.'),
    'stored-power':    ('STORED_POWER', 'PsychicM', 'Stronger the more', 'stats are up.', 'STORED POWER'),
    'quick-guard':     ('FAIL', 'Protect', 'Guards allies.', 'Fails here.', 'QUICK GUARD'),
    'ally-switch':     ('FAIL', 'Teleport', 'Swaps with ally.', 'Fails here.', 'ALLY SWITCH'),
    'shell-smash':     ('SHELL_SMASH', 'Harden', 'Cuts DEFs, sharply', 'ups ATK/SPA/SPE.', 'SHELL SMASH'),
    'heal-pulse':      ('HEAL', 'Recover', 'A pulse that', 'restores HP.'),
    'hex':             ('HEX', 'NightShade', 'Twice as strong if', 'foe has status.'),
    'circle-throw':    ('NORMAL_HIT', 'SeismicToss', 'Throws the foe; it', 'goes last.', 'CIRCLE THROW'),
    'incinerate':      ('NORMAL_HIT', 'Flamethrower', 'Flames that hit', 'the foe.', 'INCINERATE'),
    'quash':           ('FAIL', 'Leer', 'Delays the foe.', 'Fails here.'),
    'reflect-type':    ('REFLECT_TYPE', 'PsychUp', 'Copies the foe\'s', 'types.', 'REFLECT TYPE'),
    'final-gambit':    ('FINAL_GAMBIT', 'Selfdestruct', 'Risks all: damage', 'equals user\'s HP.', 'FINAL GAMBIT'),
    'inferno':         ('BURN_HIT', 'FireBlast', 'Intense fire that', 'always burns.'),
    'struggle-bug':    ('SP_ATK_DOWN_HIT', 'FurySwipes', 'Resists and cuts', 'SPCL.ATK.', 'STRUGGLE BUG'),
    'bulldoze':        ('SPEED_DOWN_HIT', 'Magnitude', 'Stomps the ground', 'and cuts SPEED.'),
    'frost-breath':    ('NORMAL_HIT', 'IcyWind', 'A cold breath that', 'often crits.', 'FROST BREATH'),
    'dragon-tail':     ('DRAGON_TAIL', 'Slam', 'A tail swing; it', 'goes last.', 'DRAGON TAIL'),
    'work-up':         ('WORK_UP', 'Growth', 'Raises ATTACK and', 'SPCL.ATK.'),
    'wild-charge':     ('RECOIL_HIT', 'Spark', 'An electric rush.', 'Hurts the user.', 'WILD CHARGE'),
    'razor-shell':     ('DEFENSE_DOWN_HIT', 'Clamp', 'Sharp shells that', 'may cut DEFENSE.', 'RAZOR SHELL'),
    'cotton-guard':    ('COTTON_GUARD', 'CottonSpore', 'Cotton that very', 'sharply ups DEF.', 'COTTON GUARD'),
    'hurricane':       ('CONFUSE_HIT', 'Twister', 'A fierce wind that', 'may confuse.'),
    'snarl':           ('SP_ATK_DOWN_HIT', 'Roar', 'A snarl that cuts', 'SPCL.ATK.'),
    'icicle-crash':    ('FLINCH_HIT', 'IcyWind', 'Icicles that may', 'cause flinching.', 'ICICLE CRASH'),
    'belch':           ('NORMAL_HIT', 'Sludge', 'A powerful belch.', ''),
    'sticky-web':      ('FAIL', 'SpiderWeb', 'A web for switch-', 'ins. Fails here.'),
    'fell-stinger':    ('NORMAL_HIT', 'PoisonSting', 'A sharp stinger.', '', 'FELL STINGER'),
    'phantom-force':   ('FLY', 'NightShade', 'Vanishes, then', 'strikes.', 'PHANTOMFORCE'),
    'noble-roar':      ('NOBLE_ROAR', 'Roar', 'Cuts the foe\'s', 'ATTACK & SPCL.ATK.'),
    'petal-blizzard':  ('NORMAL_HIT', 'PetalDance', 'A storm of petals.', '', 'PETAL BLIZZD'),
    'freeze-dry':      ('FREEZE_DRY', 'IcyWind', 'May freeze. Strong', 'against WATER.', 'FREEZE-DRY'),
    'boomburst':       ('NORMAL_HIT', 'Screech', 'A destructive', 'sound.'),
    'play-nice':       ('ATTACK_DOWN', 'Charm', 'Befriends the foe', 'to cut ATTACK.'),
    'mystical-fire':   ('SP_ATK_DOWN_HIT', 'Flamethrower', 'Magic fire that', 'cuts SPCL.ATK.', 'MYSTIC FIRE'),
    'spiky-shield':    ('PROTECT', 'Protect', 'Protects with', 'spikes.', 'SPIKY SHIELD'),
    'misty-terrain':   ('TERRAIN', 'Mist', 'A mist that blocks', 'status problems.', 'MISTY TERRN'),
    'electric-terrain': ('TERRAIN', 'Thundershock', 'Electricity that', 'blocks sleep.', 'ELEC.TERRAIN'),
    'baby-doll-eyes':  ('ATTACK_DOWN', 'Charm', 'Cute eyes that cut', 'ATTACK first.', 'BABYDOLLEYES'),
    'nuzzle':          ('PARALYZE_HIT', 'Charm', 'Cheeks that always', 'paralyze.'),
    'infestation':     ('TRAP_TARGET', 'StringShot', 'Bugs that trap the', 'foe 2-5 turns.', 'INFESTATION'),
    'power-up-punch':  ('POWER_UP_PUNCH', 'MegaPunch', 'A punch that ups', 'the user\'s ATTACK.', 'POWERUPPUNCH'),
    'origin-pulse':    ('NORMAL_HIT', 'HydroPump', 'Beams of glowing', 'blue light.', 'ORIGIN PULSE'),
    'precipice-blades': ('NORMAL_HIT', 'Earthquake', 'Blades of stone', 'from the ground.', 'PRECIPICE BL'),
    'dragon-ascent':   ('CLOSE_COMBAT', 'SkyAttack', 'Strong, but cuts', 'user\'s DEF/SP.DEF.', 'DRAGONASCENT'),
    'first-impression': ('PRIORITY_HIT', 'QuickAttack', 'A strong first', 'strike.', 'FIRST IMPRES'),
    'leafage':         ('NORMAL_HIT', 'RazorLeaf', 'Leaves that strike', 'the foe.'),
    'throat-chop':     ('THROAT_CHOP', 'KarateChop', 'A chop to the', 'throat.', 'THROAT CHOP'),
    'lunge':           ('ATTACK_DOWN_HIT', 'TakeDown', 'A lunge that cuts', 'ATTACK.'),
    'power-trip':      ('STORED_POWER', 'MegaPunch', 'Stronger the more', 'stats are up.'),
    'liquidation':     ('DEFENSE_DOWN_HIT', 'Waterfall', 'Water that may cut', 'DEFENSE.', 'LIQUIDATION'),
    'stuff-cheeks':    ('DEFENSE_UP_2', 'DefenseCurl', 'Eats to sharply', 'raise DEFENSE.', 'STUFF CHEEKS'),
    'life-dew':        ('HEAL', 'Bubble', 'Water that', 'restores HP.'),
    'dual-wingbeat':   ('DOUBLE_HIT', 'WingAttack', 'Strikes with wings', 'twice in a row.', 'DUALWINGBEAT'),
    'headlong-rush':   ('CLOSE_COMBAT', 'TakeDown', 'Strong, but cuts', 'user\'s DEF/SP.DEF.', 'HEADLONGRUSH'),
    'axe-kick':        ('CONFUSE_HIT', 'HiJumpKick', 'A heel drop that', 'may confuse.'),
    'shed-tail':       ('SUBSTITUTE', 'Substitute', 'Makes a decoy with', 'its own HP.'),
    'snowscape':       ('HAIL', 'Blizzard', 'A snowstorm that', 'hurts all but ICE.'),
}

# Second batch: the moves the original 251 Pokémon's modern learnsets need. Numbered after
# the first batch (#483 on) so the earlier moves keep their numbers.
MOVES_2 = {
    'follow-me':       ('FAIL', 'Attract', 'Draws attacks;', 'fails alone.'),
    'nature-power':    ('NORMAL_HIT', 'TriAttack', 'An attack using', 'nature\'s power.', 'NATURE POWER'),
    'overheat':        ('LEAF_STORM', 'FireBlast', 'Strong, but cuts', 'SPCL.ATK sharply.'),
    'revenge':         ('PAYBACK', 'Counter', 'Stronger if hit', 'first this turn.'),
    'icicle-spear':    ('MULTI_HIT', 'IcyWind', 'Shoots icicles 2-5', 'times in a row.', 'ICICLE SPEAR'),
    'gyro-ball':       ('GYRO_BALL', 'RapidSpin', 'Stronger if user', 'is slower.'),
    'u-turn':          ('U_TURN', 'Fly', 'An attack before', 'darting back.'),
    'dark-pulse':      ('FLINCH_HIT', 'FaintAttack', 'Dark waves that', 'may cause flinch.'),
    'vacuum-wave':     ('PRIORITY_HIT', 'Swift', 'A vacuum that', 'always hits first.', 'VACUUM WAVE'),
    'aura-sphere':     ('ALWAYS_HIT', 'ZapCannon', 'A blast of aura', 'that never misses.', 'AURA SPHERE'),
    'drain-punch':     ('LEECH_HIT', 'MegaDrain', 'A punch that', 'drains HP.', 'DRAIN PUNCH'),
    'giga-impact':     ('HYPER_BEAM', 'HyperBeam', 'Powerful, but the', 'user must rest.', 'GIGA IMPACT'),
    'power-whip':      ('NORMAL_HIT', 'VineWhip', 'Violently whirls', 'vines at the foe.'),
    'cross-poison':    ('POISON_HIT', 'Slash', 'May poison. High', 'crit ratio.', 'CROSS POISON'),
    'stealth-rock':    ('STEALTH_ROCK', 'RockThrow', 'Floats rocks', 'around the foe.', 'STEALTH ROCK'),
    'wood-hammer':     ('RECOIL_33', 'Slam', 'Heavy slam. Hurts', 'the user too.'),
    'rage-powder':     ('FAIL', 'Poisonpowder', 'Draws attacks;', 'fails alone.', 'RAGE POWDER'),
    'low-sweep':       ('SPEED_DOWN_HIT', 'LowKick', 'A low kick that', 'cuts SPEED.'),
    'sludge-wave':     ('POISON_HIT', 'Surf', 'A wave of sludge', 'that may poison.', 'SLUDGE WAVE'),
    'acrobatics':      ('ACROBATICS', 'WingAttack', 'Stronger if the', 'user has no item.', 'ACROBATICS'),
    'retaliate':       ('NORMAL_HIT', 'Slash', 'Avenges a fainted', 'ally.'),
    'electroweb':      ('SPEED_DOWN_HIT', 'SpiderWeb', 'An electric net', 'that cuts SPEED.', 'ELECTROWEB'),
    'drill-run':       ('NORMAL_HIT', 'HornDrill', 'A spinning drill.', 'High crit ratio.'),
    'dual-chop':       ('DOUBLE_HIT', 'KarateChop', 'Chops the foe', 'twice in a row.'),
    'psystrike':       ('PSYSHOCK', 'PsychicM', 'Psychic waves that', 'hit DEFENSE.'),
    'grassy-terrain':  ('TERRAIN', 'Growth', 'A grassy field', 'restores HP.', 'GRASSY TERRN'),
    'magnetic-flux':   ('COSMIC_POWER', 'ThunderWave', 'Raises DEFENSE and', 'SPCL.DEF.', 'MAGNETICFLUX'),
    'eerie-impulse':   ('SP_ATK_DOWN_2', 'Supersonic', 'Waves that sharply', 'cut SPCL.ATK.', 'EERIEIMPULSE'),
    'sparkling-aria':  ('NORMAL_HIT', 'Sing', 'A song that sends', 'bubbles out.', 'SPARKLE ARIA'),
    'high-horsepower': ('NORMAL_HIT', 'Stomp', 'A fierce charge', 'at the foe.', 'HIGHHORSEPWR'),
    'strength-sap':    ('STRENGTH_SAP', 'GigaDrain', 'Heals by the foe\'s', 'ATK, then cuts it.', 'STRENGTH SAP'),
    'toxic-thread':    ('POISON', 'StringShot', 'Poison threads', 'that poison.', 'TOXIC THREAD'),
    'laser-focus':     ('FOCUS_ENERGY', 'FocusEnergy', 'Focuses to land', 'critical hits.', 'LASER FOCUS'),
    'smart-strike':    ('ALWAYS_HIT', 'HornAttack', 'A sharp horn that', 'never misses.', 'SMART STRIKE'),
    'stomping-tantrum': ('HACK_POWER', 'Stomp', 'A furious stomping', 'attack.', 'STOMPTANTRUM'),
    'tearful-look':    ('NOBLE_ROAR', 'Charm', 'Cuts the foe\'s', 'ATK and SPCL.ATK.', 'TEARFUL LOOK'),
    'aurora-veil':     ('AURORA_VEIL', 'AuroraBeam', 'Cuts damage taken.', 'Needs hail.', 'AURORA VEIL'),
    'wave-crash':      ('RECOIL_33', 'Waterfall', 'Water slam. Hurts', 'the user too.'),
    'psyshield-bash':  ('DEFENSE_UP_HIT', 'Headbutt', 'A psychic rush;', 'raises DEFENSE.', 'PSYSHLD BASH'),
    'barb-barrage':    ('POISON_HIT', 'PinMissile', 'Barbs that may', 'poison.', 'BARB BARRAGE'),
    'raging-fury':     ('RAMPAGE', 'Thrash', 'Rampages 2-3 turns', 'and then confuses.'),
    'chilly-reception': ('HAIL', 'PowderSnow', 'A bad joke that', 'brings on snow.', 'CHILLY RECEP'),
    'tidy-up':         ('DRAGON_DANCE', 'Sharpen', 'Tidies up: ups', 'ATTACK and SPEED.'),
    'hyper-drill':     ('NORMAL_HIT', 'HornDrill', 'A spinning drill', 'that pierces.', 'HYPER DRILL'),
    'twin-beam':       ('DOUBLE_HIT', 'Psybeam', 'Beams that hit', 'twice in a row.'),
    'rage-fist':       ('NORMAL_HIT', 'MegaPunch', 'A punch of pure', 'rage.'),
    'raging-bull':     ('BRICK_BREAK', 'TakeDown', 'A charge that', 'breaks screens.', 'RAGING BULL'),
    'comeuppance':     ('METAL_BURST', 'Counter', 'Returns damage', 'with more power.', 'COMEUPPANCE'),
    'storm-throw':     ('NORMAL_HIT', 'SeismicToss', 'A throw. High crit', 'ratio.', 'STORM THROW'),
}

# Third batch: the Scarlet/Violet TM moves the game lacked (tools/hack/sv_tms.py), #532 on.
MOVES_3 = {
    'trailblaze':      ('FLAME_CHARGE', 'VineWhip', 'Blazes a trail;', 'raises SPEED.'),
    'pounce':          ('SPEED_DOWN_HIT', 'Headbutt', 'Pounces on the foe', 'and cuts SPEED.'),
    'chilling-water':  ('ATTACK_DOWN_HIT', 'WaterGun', 'Icy water that', 'cuts ATTACK.', 'CHILLINWATER'),
    'avalanche':       ('PAYBACK', 'Blizzard', 'Stronger if hit', 'first this turn.'),
    'volt-switch':     ('U_TURN', 'Thundershock', 'Hits, then the', 'user switches out.', 'VOLT SWITCH'),
    'psychic-fangs':   ('BRICK_BREAK', 'Bite', 'Psychic fangs that', 'break barriers.', 'PSYCHICFANGS'),
    'grass-knot':      ('HACK_POWER', 'VineWhip', 'Stronger the more', 'the foe weighs.'),
    'body-press':      ('BODY_PRESS', 'BodySlam', 'Hits using the', "user's DEFENSE."),
    'ice-spinner':     ('ICE_SPINNER', 'RapidSpin', 'An icy spin that', 'ends terrains.', 'ICE SPINNER'),
    'pollen-puff':     ('POLLEN_PUFF', 'CottonSpore', 'A pollen bomb; the', 'user heals a bit.', 'POLLEN PUFF'),
    'psychic-terrain': ('TERRAIN', 'PsychicM', 'Psychic field: no', 'priority moves.', 'PSYCHICTERRN'),
    'blast-burn':      ('HYPER_BEAM', 'FireBlast', 'Powerful, but the', 'user must rest.', 'BLAST BURN'),
    'hydro-cannon':    ('HYPER_BEAM', 'HydroPump', 'Powerful, but the', 'user must rest.', 'HYDRO CANNON'),
    'frenzy-plant':    ('HYPER_BEAM', 'PetalDance', 'Powerful, but the', 'user must rest.', 'FRENZY PLANT'),
    'focus-blast':     ('SP_DEF_DOWN_HIT', 'ZapCannon', 'May cut SPCL.DEF.', 'Hard to aim.', 'FOCUS BLAST'),
    'trick-room':      ('TRICK_ROOM', 'Barrier', 'Slower #MON move', 'first for 5 turns.', 'TRICK ROOM'),
    'draco-meteor':    ('LEAF_STORM', 'Outrage', 'Strong, but cuts', 'SPCL.ATK sharply.', 'DRACO METEOR'),
    'steel-beam':      ('STEEL_BEAM', 'ZapCannon', 'Strong; costs the', 'user half its HP.', 'STEEL BEAM'),
    'scald':           ('BURN_HIT', 'Surf', 'Boiling water', 'that may burn.'),
    'heat-crash':      ('HEAVY_SLAM', 'FlameWheel', 'Stronger the more', 'the user outweighs'),
    'solar-blade':     ('SOLARBEAM', 'Slash', 'Absorbs light,', 'slashes next turn.', 'SOLAR BLADE'),
    'grassy-glide':    ('NORMAL_HIT', 'RazorLeaf', 'Strikes first on', 'GRASSY TERRAIN.', 'GRASSY GLIDE'),
    'burning-jealousy': ('BURNING_JEALOUSY', 'FireSpin', 'Burns a foe whose', 'stats rose.', 'BURNJEALOUSY'),
    'flip-turn':       ('U_TURN', 'Waterfall', 'Hits, then the', 'user switches out.', 'FLIP TURN'),
    'poltergeist':     ('POLTERGEIST', 'NightShade', "Hurls the foe's", 'held item at it.'),
    'lash-out':        ('HACK_POWER', 'FaintAttack', 'Stronger if its', 'stats fell.', 'LASH OUT'),
    'scale-shot':      ('SCALE_SHOT', 'SpikeCannon', 'Hits 2-5 times; up', 'SPEED, cuts DEF.', 'SCALE SHOT'),
    'misty-explosion': ('SELFDESTRUCT', 'Explosion', 'User faints. Best', 'on MISTY TERRAIN.', 'MISTYEXPLOSN'),
    'temper-flare':    ('HACK_POWER', 'FlameWheel', 'Stronger if last', 'move failed.', 'TEMPER FLARE'),
    'supercell-slam':  ('JUMP_KICK', 'Spark', 'If it misses, the', 'user is hurt.', 'SUPERCELL SL'),
    'triple-axel':     ('TRIPLE_KICK', 'IcyWind', 'Kicks 3 times,', 'ever stronger.', 'TRIPLE AXEL'),
    'coaching':        ('COACHING', 'BatonPass', 'Switches; the next', 'gets ATK/DEF up.'),
    'scorching-sands': ('BURN_HIT', 'SandAttack', 'Hot sand that may', 'burn the foe.', 'SCORCHSANDS'),
    'expanding-force': ('NORMAL_HIT', 'PsychicM', 'Stronger on', 'PSYCHIC TERRAIN.', 'EXPANDFORCE'),
    'skitter-smack':   ('SP_ATK_DOWN_HIT', 'FuryAttack', 'Skitters behind to', 'cut SPCL.ATK.', 'SKITTERSMACK'),
    'meteor-beam':     ('METEOR_BEAM', 'HyperBeam', 'Ups SPCL.ATK, then', 'fires next turn.', 'METEOR BEAM'),
    'breaking-swipe':  ('ATTACK_DOWN_HIT', 'Slash', 'A tail swipe that', 'cuts ATTACK.', 'BREAKINGSWIP'),
    'hard-press':      ('HACK_POWER', 'Vicegrip', 'Stronger the more', 'HP the foe has.', 'HARD PRESS'),
    'dragon-cheer':    ('FOCUS_ENERGY', 'FocusEnergy', 'Cheers to raise', 'critical hit ratio', 'DRAGON CHEER'),
    'alluring-voice':  ('ALLURING_VOICE', 'Sing', 'Confuses a foe', 'whose stats rose.', 'ALLURINGVOIC'),
    'psychic-noise':   ('PSYCHIC_NOISE', 'Psywave', 'Noise that stops', 'healing 2 turns.', 'PSYCHICNOISE'),
    'upper-hand':      ('UPPER_HAND', 'MachPunch', 'Beats a priority', 'move; flinches.', 'UPPER HAND'),
}

# Fourth batch: moves of the Pokémon added after Sylveon (tools/hack/new_pokemon.py add), as close
# to the originals as the engine allows. HACK_HIT / HACK_STATUS: by the move
# (engine/battle/hack_commands_3.asm, BattleCommand_HackHit / BattleCommand_HackStatus).
MOVES_4 = {
    'aqua-cutter':     ('NORMAL_HIT', 'Bubblebeam', 'Water as sharp as', 'a blade. High crit', 'AQUA CUTTER'),
    'aromatic-mist':   ('FAIL', 'SweetScent', 'Ups an ally\'s', 'SPCL.DEF. Fails.', 'AROMATICMIST'),
    'brutal-swing':    ('NORMAL_HIT', 'FaintAttack', 'Swings its body', 'around violently.', 'BRUTAL SWING'),
    'chloroblast':     ('STEEL_BEAM', 'Solarbeam', 'Strong; costs the', 'user half its HP.', 'CHLOROBLAST'),
    'dire-claw':       ('HACK_HIT', 'Slash', 'May poison, para-', 'lyze or put asleep', 'DIRE CLAW'),
    'dragon-hammer':   ('NORMAL_HIT', 'Outrage', 'Slams its body', 'like a hammer.', 'DRAGONHAMMER'),
    'eerie-spell':     ('HACK_HIT', 'PsychicM', 'Psychic power that', 'cuts the foe\'s PP.', 'EERIE SPELL'),
    'fiery-wrath':     ('FLINCH_HIT', 'NightShade', 'Dark wrath. May', 'make foes flinch.', 'FIERY WRATH'),
    'freezing-glare':  ('FREEZE_HIT', 'Glare', 'A psychic glare', 'that may freeze.', 'FREEZE GLARE'),
    'infernal-parade': ('HACK_HIT', 'FireSpin', 'May burn; double', 'vs. status foes.', 'INFRNLPARADE'),
    'me-first':        ('MIRROR_MOVE', 'MirrorMove', 'Copies the foe\'s', 'move.', 'ME FIRST'),
    'meteor-assault':  ('HYPER_BEAM', 'Extremespeed', 'Powerful, but the', 'user must rest.', 'METEOR ASSLT'),
    'obstruct':        ('PROTECT', 'Protect', 'Protects the user', 'from attacks.', 'OBSTRUCT'),
    'parting-shot':    ('HACK_STATUS', 'Leer', 'Cuts ATK & SPCL.', 'ATK, then switches', 'PARTING SHOT'),
    'rock-wrecker':    ('HYPER_BEAM', 'RockSlide', 'Powerful, but the', 'user must rest.', 'ROCK WRECKER'),
    'sacred-sword':    ('NORMAL_HIT', 'Slash', 'A sword slash.', '', 'SACRED SWORD'),
    'shadow-bone':     ('DEFENSE_DOWN_HIT', 'BoneClub', 'A ghostly bone', 'that may cut DEF.', 'SHADOW BONE'),
    'shell-side-arm':  ('POISON_HIT', 'SludgeBomb', 'A shell blast that', 'may poison.', 'SHELLSIDEARM'),
    'snatch':          ('FAIL', 'Mimic', 'Steals a move.', 'Fails here.', 'SNATCH'),
    'stone-axe':       ('HACK_HIT', 'RockSlide', 'Hits; pointed', 'stones float.', 'STONE AXE'),
    'strange-steam':   ('CONFUSE_HIT', 'Smog', 'Steam that may', 'confuse the foe.', 'STRANGESTEAM'),
    'thunderous-kick': ('DEFENSE_DOWN_HIT', 'HiJumpKick', 'A kick that cuts', 'the foe\'s DEFENSE.', 'THUNDRS KICK'),
    'venom-drench':    ('HACK_STATUS', 'Acid', 'Poisoned foes lose', 'ATK,SP.ATK,SPEED.', 'VENOM DRENCH'),
}
ALL_MOVES = {**MOVES, **MOVES_2, **MOVES_3, **MOVES_4}

# The moves added earlier by hand (data/moves: FAIRY_WIND ... MOONBLAST); skipped here.
EXISTING = {'fairy-wind', 'disarming-voice', 'draining-kiss', 'dazzling-gleam', 'play-rough', 'moonblast'}

HIGH_CRIT = {'cross-poison', 'drill-run', 'storm-throw', 'blaze-kick', 'air-cutter', 'leaf-blade', 'poison-tail', 'night-slash', 'shadow-claw',
             'psycho-cut', 'stone-edge', 'frost-breath', 'aqua-cutter', 'dire-claw', 'stone-axe'}

# Effects added by the hack and not implemented yet -> the existing effect used meanwhile.
FALLBACK = {
    'STOCKPILE': 'DEFENSE_UP', 'HAIL': 'SANDSTORM', 'FLATTER': 'SWAGGER', 'BURN': 'BURN_HIT',
    'MEMENTO': 'ATTACK_DOWN_2', 'FACADE': 'NORMAL_HIT', 'FAIL': 'SPLASH', 'TRICK': 'SPLASH',
    'AQUA_RING': 'HEAL', 'SUPERPOWER': 'NORMAL_HIT', 'BRICK_BREAK': 'NORMAL_HIT', 'YAWN': 'SLEEP',
    'KNOCK_OFF': 'NORMAL_HIT', 'ENDEAVOR': 'SUPER_FANG', 'ERUPTION': 'NORMAL_HIT',
    'HEART_SWAP': 'PSYCH_UP', 'TAIL_GLOW': 'SP_ATK_UP_2', 'METEOR_MASH': 'ATTACK_UP_HIT',
    'WEATHER_BALL': 'NORMAL_HIT', 'TICKLE': 'ATTACK_DOWN', 'COSMIC_POWER': 'DEFENSE_UP',
    'BULK_UP': 'ATTACK_UP', 'CALM_MIND': 'SP_ATK_UP', 'DRAGON_DANCE': 'SPEED_UP',
    'PSYCHO_BOOST': 'NORMAL_HIT', 'BRINE': 'NORMAL_HIT', 'ACUPRESSURE': 'ATTACK_UP_2',
    'METAL_BURST': 'COUNTER', 'CLOSE_COMBAT': 'NORMAL_HIT', 'PAYBACK': 'NORMAL_HIT',
    'PSYCHO_SHIFT': 'SPLASH', 'POWER_TRICK': 'SPLASH', 'POWER_SWAP': 'PSYCH_UP',
    'GUARD_SWAP': 'PSYCH_UP', 'RECOIL_33': 'RECOIL_HIT', 'RECOIL_50': 'RECOIL_HIT',
    'LEAF_STORM': 'NORMAL_HIT', 'CHARGE_BEAM': 'NORMAL_HIT', 'HONE_CLAWS': 'ATTACK_UP',
    'VENOSHOCK': 'NORMAL_HIT', 'QUIVER_DANCE': 'SP_ATK_UP', 'HEAVY_SLAM': 'NORMAL_HIT',
    'ELECTRO_BALL': 'NORMAL_HIT', 'SOAK': 'SPLASH', 'FLAME_CHARGE': 'NORMAL_HIT', 'COIL': 'ATTACK_UP',
    'ACID_SPRAY': 'SP_DEF_DOWN_HIT', 'CLEAR_SMOG': 'NORMAL_HIT', 'STORED_POWER': 'NORMAL_HIT',
    'SHELL_SMASH': 'ATTACK_UP_2', 'HEX': 'NORMAL_HIT', 'REFLECT_TYPE': 'SPLASH',
    'FINAL_GAMBIT': 'SUPER_FANG', 'WORK_UP': 'ATTACK_UP', 'COTTON_GUARD': 'DEFENSE_UP_2',
    'NOBLE_ROAR': 'ATTACK_DOWN', 'POWER_UP_PUNCH': 'ATTACK_UP_HIT', 'HAMMER_ARM': 'NORMAL_HIT',
    # third batch (sv_tms.py)
    'U_TURN': 'NORMAL_HIT', 'GRASS_KNOT': 'NORMAL_HIT', 'BODY_PRESS': 'NORMAL_HIT', 'ICE_SPINNER': 'NORMAL_HIT',
    'POLLEN_PUFF': 'NORMAL_HIT', 'TERRAIN': 'SPLASH', 'TRICK_ROOM': 'SPLASH', 'STEEL_BEAM': 'NORMAL_HIT',
    'BURNING_JEALOUSY': 'NORMAL_HIT', 'POLTERGEIST': 'NORMAL_HIT', 'LASH_OUT': 'NORMAL_HIT',
    'SCALE_SHOT': 'MULTI_HIT', 'MISTY_EXPLOSION': 'SELFDESTRUCT', 'TEMPER_FLARE': 'NORMAL_HIT',
    'COACHING': 'BULK_UP', 'EXPANDING_FORCE': 'NORMAL_HIT', 'METEOR_BEAM': 'SKULL_BASH', 'HARD_PRESS': 'NORMAL_HIT',
    'ALLURING_VOICE': 'NORMAL_HIT', 'PSYCHIC_NOISE': 'NORMAL_HIT', 'UPPER_HAND': 'FLINCH_HIT',
}

# Power for moves PokéAPI lists without one, where the hack uses a fixed power
POWER_OVERRIDES = {'spit-up': 100, 'fling': 1, 'nature-power': 80}
# Effect chances PokéAPI leaves out (its newest moves) and accuracy it lists as 0
CHANCE_OVERRIDES = {'thunderous-kick': 100, 'stone-axe': 100, 'eerie-spell': 100, 'dire-claw': 50,
                    'infernal-parade': 30, 'pounce': 100, 'trailblaze': 100, 'chilling-water': 100, 'upper-hand': 100,
                    'alluring-voice': 100, 'psychic-noise': 100}
ACCURACY_OVERRIDES = {'dragon-cheer': 100}
# Category for moves the hack treats differently from PokéAPI
CATEGORY_OVERRIDES = {'nature-power': 'SPECIAL'}

# Constants that would clash with assembler keywords
CONST_OVERRIDES = {'round': 'ROUND_M'}

NAME_OVERRIDES = {}


def constant(ident):
    return CONST_OVERRIDES.get(ident, ident.upper().replace('-', '_'))


def default_name(ident, given):
    name = given or ident.upper().replace('-', ' ')
    if len(name) > 12:
        name = name.replace(' ', '')
    assert len(name) <= 12, (ident, name)
    return name


def camel(c):
    return ''.join(w.capitalize() for w in c.split('_'))


def rows(d, name):
    with open(os.path.join(d, name + '.csv'), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def effect_name(eff, implemented):
    return eff if eff in implemented else FALLBACK.get(eff, eff)


def implemented_effects():
    s = open(os.path.join(ROOT, 'constants', 'move_effect_constants.asm'), encoding='utf-8').read()
    return set(re.findall(r'const EFFECT_(\w+)', s))


def replace_block(path, block, anchor_before):
    """Replace the generated block in PATH, or insert it before ANCHOR_BEFORE."""
    s = open(path, encoding='utf-8', newline='').read()
    begin, end = '; hack: generated moves (tools/hack/new_moves.py)\n', '; hack: end of generated moves\n'
    text = begin + block + end
    if begin in s:
        a = s.index(begin)
        b = s.index(end, a) + len(end)
        s = s[:a] + text + s[b:]
    else:
        assert s.count(anchor_before) == 1, (path, anchor_before)
        s = s.replace(anchor_before, text + anchor_before)
    open(path, 'w', encoding='utf-8', newline='').write(s)


def main():
    d = sys.argv[1]
    moves = {r['identifier']: r for r in rows(d, 'moves')}
    types = {r['id']: r['identifier'].upper() for r in rows(d, 'types')}
    types['14'] = 'PSYCHIC_TYPE'
    cats = {'1': 'STATUS', '2': 'PHYSICAL', '3': 'SPECIAL'}
    impl = implemented_effects()
    order = (sorted((m for m in MOVES if m not in EXISTING), key=lambda m: int(moves[m]['id']))
             + sorted(MOVES_2, key=lambda m: int(moves[m]['id']))
             + sorted(MOVES_3, key=lambda m: int(moves[m]['id']))
             + sorted(MOVES_4, key=lambda m: int(moves[m]['id'])))

    consts, names, attrs, descptrs, descs, anims = [], [], [], [], [], []
    descptrs2, descs2 = [], []   # second batch: own table and section (data/moves/descriptions_2.asm)
    for i, m in enumerate(order):
        eff, anim, d1, d2, *nm = ALL_MOVES[m]
        r = moves[m]
        c = constant(m)
        consts.append('\tconst %-16s ; %x\n' % (c, 0x102 + i))
        names.append('\tli "%s"\n' % default_name(m, nm[0] if nm else None))
        power = POWER_OVERRIDES.get(m, int(r['power'] or 0))
        acc = ACCURACY_OVERRIDES.get(m, int(r['accuracy'] or 100))
        cat = CATEGORY_OVERRIDES.get(m, cats[r['damage_class_id']])
        if cat == 'STATUS':
            power = 0
        elif power == 0:
            power = 1                  # variable-power moves (power computed in battle)
        chance = CHANCE_OVERRIDES.get(m, int(r['effect_chance'] or 0))
        attrs.append('\tmove EFFECT_%-21s %3d, %-13s %3d, %2d, %3d, %-8s ;%s\n'
                     % (effect_name(eff, impl) + ',', power, types[r['type_id']] + ',', acc,
                        int(r['pp']), chance, cat, c))
        (descptrs if m in MOVES else descptrs2).append('\tdw %sDescription\n' % camel(c))
        for line in (d1, d2):
            assert len(line) <= 18, (m, line)
        (descs if m in MOVES else descs2).append('%sDescription:\n\tdb   "%s"\n\tnext "%s@"\n\n' % (camel(c), d1, d2))
        anims.append('\tdw BattleAnim_%s\n' % anim)

    mv = os.path.join(ROOT, 'data', 'moves')
    replace_block(os.path.join(ROOT, 'constants', 'move_constants.asm'), ''.join(consts),
                  'DEF NUM_ATTACKS EQU const_value - 1\n')
    replace_block(os.path.join(mv, 'names.asm'), ''.join(names), '\tassert_list_length NUM_ATTACKS\n')
    replace_block(os.path.join(mv, 'moves.asm'), ''.join(attrs), '.IndirectEnd::\n')
    replace_block(os.path.join(mv, 'descriptions.asm'), ''.join(descptrs), '.IndirectEnd::\n')
    s = open(os.path.join(mv, 'descriptions.asm'), encoding='utf-8', newline='').read()
    begin = '; hack: generated move descriptions (tools/hack/new_moves.py)\n'
    if begin in s:
        s = s[:s.index(begin)]
    s = s.rstrip('\n') + '\n\n' + begin + ''.join(descs)
    open(os.path.join(mv, 'descriptions.asm'), 'w', encoding='utf-8', newline='').write(s)
    with open(os.path.join(mv, 'descriptions_2.asm'), 'w', encoding='utf-8', newline='') as f:
        f.write('; hack: generated by tools/hack/new_moves.py (moves from FOLLOW_ME on)\n\n'
                'MoveDescriptions2:\n' + ''.join(descptrs2) + '.IndirectEnd::\n\n' + ''.join(descs2))
    replace_block(os.path.join(mv, 'animations.asm'), ''.join(anims), '\tassert_table_length NUM_ATTACKS + 1\n')
    crit = ''.join('\tdw %s\n' % constant(m) for m in sorted(HIGH_CRIT, key=lambda m: int(moves[m]['id'])))
    replace_block(os.path.join(mv, 'critical_hit_moves.asm'), crit, '\tdw -1\n')
    pending = sorted({ALL_MOVES[m][0] for m in order} - impl)
    print('%d moves generated; %d effects still use a fallback: %s' % (len(order), len(pending), ' '.join(pending)))


if __name__ == '__main__':
    main()
