; Trainer data structure:
; - db "NAME@", TRAINERTYPE_* constant
; - 1 to 6 Pokémon:
;    * for TRAINERTYPE_NORMAL:     db level, species
;    * for TRAINERTYPE_MOVES:      db level, species, 4 moves
;    * for TRAINERTYPE_ITEM:       db level, species, item
;    * for TRAINERTYPE_ITEM_MOVES: db level, species, item, 4 moves
; - db -1 ; end

SECTION "Enemy Trainer Parties 1", ROMX

FalknerGroup:
	next_list_item ; FALKNER (1)
	db "FALKNER@", TRAINERTYPE_ITEM_MOVES
	db 7
	dw SWABLU
	db BERRY
	dw PECK, DISARMING_VOICE, NO_MOVE, NO_MOVE
	db 9
	dw PIDGEOTTO
	db BERRY
	dw TACKLE, GUST, MUD_SLAP, NO_MOVE
	db -1 ; end

	end_list_items

WhitneyGroup:
	next_list_item ; WHITNEY (1)
	db "WHITNEY@", TRAINERTYPE_ITEM_MOVES
	db 18
	dw AZURILL
	db BERRY
	dw SLAM, BOUNCE, BUBBLEBEAM, WATER_GUN
	db 20
	dw MILTANK
	db PINK_BOW
	dw STOMP, ROLLOUT, ATTRACT, TACKLE
	db -1 ; end

	end_list_items

BugsyGroup:
	next_list_item ; BUGSY (1)
	db "BUGSY@", TRAINERTYPE_ITEM_MOVES
	db 14
	dw METAPOD
	db BERRY
	dw BUG_BITE, TACKLE, NO_MOVE, NO_MOVE
	db 14
	dw DUSTOX
	db BERRY
	dw BUG_BITE, POISON_STING, TACKLE, CONFUSION
	db 16
	dw SCYTHER
	db SHARP_BEAK
	dw FURY_CUTTER, WING_ATTACK, FALSE_SWIPE, QUICK_ATTACK
	db -1 ; end

	end_list_items

MortyGroup:
	next_list_item ; MORTY (1)
	db "MORTY@", TRAINERTYPE_ITEM_MOVES
	db 21
	dw GASTLY
	db BERRY
	dw LICK, ACID_SPRAY, PAYBACK, HYPNOSIS
	db 21
	dw SABLEYE
	db BERRY
	dw SNARL, SHADOW_SNEAK, LOW_KICK, CONFUSE_RAY
	db 25
	dw GENGAR
	db SPELL_TAG
	dw SHADOW_BALL, ACID_SPRAY, PAYBACK, HYPNOSIS
	db 23
	dw HAUNTER
	db BERRY
	dw NIGHT_SHADE, ACID_SPRAY, PAYBACK, HYPNOSIS
	db -1 ; end

	end_list_items

PryceGroup:
	next_list_item ; PRYCE (1)
	db "PRYCE@", TRAINERTYPE_ITEM_MOVES
	db 27
	dw SPHEAL
	db GOLD_BERRY
	dw ICY_WIND, BRINE, HIDDEN_POWER, TOXIC
	db 29
	dw DEWGONG
	db LEFTOVERS
	dw FLIP_TURN, AVALANCHE, FACADE, TOXIC
	db 31
	dw PILOSWINE
	db NEVERMELTICE
	dw ICE_FANG, BULLDOZE, FACADE, TOXIC
	db -1 ; end

	end_list_items

JasmineGroup:
	next_list_item ; JASMINE (1)
	db "JASMINE@", TRAINERTYPE_ITEM_MOVES
	db 30
	dw ARON
	db GOLD_BERRY
	dw IRON_HEAD, ROCK_SLIDE, HEADBUTT, ROCK_TOMB
	db 30
	dw MAGNEMITE
	db LEFTOVERS
	dw THUNDERBOLT, GYRO_BALL, TACKLE, THUNDER_WAVE
	db 35
	dw STEELIX
	db METAL_COAT
	dw IRON_TAIL, BULLDOZE, CRUNCH, STEALTH_ROCK
	db -1 ; end

	end_list_items

ChuckGroup:
	next_list_item ; CHUCK (1)
	db "CHUCK@", TRAINERTYPE_ITEM_MOVES
	db 27
	dw BRELOOM
	db LEFTOVERS
	dw GIGA_DRAIN, LOW_KICK, HEADBUTT, TOXIC
	db 30
	dw POLIWRATH
	db MYSTIC_WATER
	dw SURF, LOW_KICK, BODY_SLAM, HYPNOSIS
	db -1 ; end

	end_list_items

ClairGroup:
	next_list_item ; CLAIR (1)
	db "CLAIR@", TRAINERTYPE_ITEM_MOVES
	db 37
	dw VIBRAVA
	db GOLD_BERRY
	dw BULLDOZE, DRAGON_TAIL, CRUNCH, TOXIC
	db 37
	dw DRAGONAIR
	db GOLD_BERRY
	dw DRAGON_RUSH, AQUA_TAIL, FACADE, TOXIC
	db 37
	dw DRAGONAIR
	db LEFTOVERS
	dw DRAGON_RUSH, AQUA_TAIL, FACADE, TOXIC
	db 40
	dw KINGDRA
	db MYSTIC_WATER
	dw FLIP_TURN, BREAKING_SWIPE, FACADE, TOXIC
	db -1 ; end

	end_list_items

Rival1Group:
	next_list_item ; RIVAL1 (1)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 5
	dw CHIKORITA
	db BERRY
	dw TACKLE, NO_MOVE, NO_MOVE, NO_MOVE
	db -1 ; end

	next_list_item ; RIVAL1 (2)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 5
	dw CYNDAQUIL
	db BERRY
	dw TACKLE, NO_MOVE, NO_MOVE, NO_MOVE
	db -1 ; end

	next_list_item ; RIVAL1 (3)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 5
	dw TOTODILE
	db BERRY
	dw SCRATCH, NO_MOVE, NO_MOVE, NO_MOVE
	db -1 ; end

	next_list_item ; RIVAL1 (4)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 12
	dw GULPIN
	db BERRY
	dw SLUDGE, POUND, YAWN, ACID_SPRAY
	db 14
	dw ZUBAT
	db BERRY
	dw ASTONISH, LEECH_LIFE, ABSORB, SUPERSONIC
	db 16
	dw BAYLEEF
	db MIRACLE_SEED
	dw RAZOR_LEAF, TACKLE, SYNTHESIS, NO_MOVE
	db -1 ; end

	next_list_item ; RIVAL1 (5)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 12
	dw GULPIN
	db BERRY
	dw SLUDGE, POUND, YAWN, ACID_SPRAY
	db 14
	dw ZUBAT
	db BERRY
	dw ASTONISH, LEECH_LIFE, ABSORB, SUPERSONIC
	db 16
	dw QUILAVA
	db CHARCOAL
	dw EMBER, QUICK_ATTACK, TACKLE, FIRE_SPIN
	db -1 ; end

	next_list_item ; RIVAL1 (6)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 12
	dw GULPIN
	db BERRY
	dw SLUDGE, POUND, YAWN, ACID_SPRAY
	db 14
	dw ZUBAT
	db BERRY
	dw ASTONISH, LEECH_LIFE, ABSORB, SUPERSONIC
	db 16
	dw CROCONAW
	db MYSTIC_WATER
	dw WATER_GUN, BITE, SCRATCH, NO_MOVE
	db -1 ; end

	next_list_item ; RIVAL1 (7)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 20
	dw HAUNTER
	db BERRY
	dw SHADOW_PUNCH, ACID_SPRAY, PAYBACK, HYPNOSIS
	db 18
	dw GULPIN
	db BERRY
	dw SLUDGE, POUND, MUD_SHOT, YAWN
	db 20
	dw ZUBAT
	db BERRY
	dw POISON_FANG, ASTONISH, LEECH_LIFE, SUPERSONIC
	db 22
	dw BAYLEEF
	db MIRACLE_SEED
	dw MAGICAL_LEAF, TACKLE, SYNTHESIS, RAZOR_LEAF
	db -1 ; end

	next_list_item ; RIVAL1 (8)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 20
	dw HAUNTER
	db BERRY
	dw SHADOW_PUNCH, ACID_SPRAY, PAYBACK, HYPNOSIS
	db 18
	dw SEVIPER
	db BERRY
	dw POISON_TAIL, BITE, POUNCE, TRAILBLAZE
	db 20
	dw ZUBAT
	db BERRY
	dw POISON_FANG, ASTONISH, LEECH_LIFE, SUPERSONIC
	db 22
	dw QUILAVA
	db CHARCOAL
	dw EMBER, QUICK_ATTACK, FLAME_WHEEL, FLAME_CHARGE
	db -1 ; end

	next_list_item ; RIVAL1 (9)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 20
	dw HAUNTER
	db BERRY
	dw SHADOW_PUNCH, ACID_SPRAY, PAYBACK, HYPNOSIS
	db 18
	dw ROSELIA
	db BERRY
	dw MAGICAL_LEAF, POISON_STING, WEATHER_BALL, STUN_SPORE
	db 20
	dw ZUBAT
	db BERRY
	dw POISON_FANG, ASTONISH, LEECH_LIFE, SUPERSONIC
	db 22
	dw CROCONAW
	db MYSTIC_WATER
	dw CHILLING_WATER, FLAIL, LOW_KICK, ICE_FANG
	db -1 ; end

	next_list_item ; RIVAL1 (10)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 30
	dw GOLBAT
	db GOLD_BERRY
	dw POISON_FANG, WING_ATTACK, BITE, SUPERSONIC
	db 28
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_FANG, KNOCK_OFF, SKITTER_SMACK, GLARE
	db 30
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, BODY_SLAM, KNOCK_OFF, SWALLOW
	db 32
	dw SNEASEL
	db LEFTOVERS
	dw KNOCK_OFF, AVALANCHE, LOW_KICK, LOW_SWEEP
	db 32
	dw MEGANIUM
	db MIRACLE_SEED
	dw MAGICAL_LEAF, BODY_SLAM, KNOCK_OFF, SYNTHESIS
	db -1 ; end

	next_list_item ; RIVAL1 (11)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 30
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, BODY_SLAM, KNOCK_OFF, SWALLOW
	db 28
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_FANG, KNOCK_OFF, SKITTER_SMACK, GLARE
	db 30
	dw HAUNTER
	db GOLD_BERRY
	dw SHADOW_BALL, VENOSHOCK, SKITTER_SMACK, HYPNOSIS
	db 32
	dw SNEASEL
	db LEFTOVERS
	dw KNOCK_OFF, AVALANCHE, LOW_KICK, LOW_SWEEP
	db 32
	dw QUILAVA
	db CHARCOAL
	dw EMBER, SWIFT, AERIAL_ACE, FIRE_FANG
	db -1 ; end

	next_list_item ; RIVAL1 (12)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 30
	dw GOLBAT
	db GOLD_BERRY
	dw POISON_FANG, WING_ATTACK, BITE, SUPERSONIC
	db 28
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_FANG, KNOCK_OFF, SKITTER_SMACK, GLARE
	db 30
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, BODY_SLAM, KNOCK_OFF, SWALLOW
	db 32
	dw SNEASEL
	db LEFTOVERS
	dw KNOCK_OFF, AVALANCHE, LOW_KICK, LOW_SWEEP
	db 32
	dw FERALIGATR
	db MYSTIC_WATER
	dw FLIP_TURN, CRUNCH, SLASH, FLAIL
	db -1 ; end

	next_list_item ; RIVAL1 (13)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 34
	dw ROSELIA
	db GOLD_BERRY
	dw GRASS_KNOT, VENOSHOCK, SHADOW_BALL, TOXIC
	db 36
	dw GOLBAT
	db LEFTOVERS
	dw POISON_FANG, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db 35
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, BODY_SLAM, FIRE_PUNCH, SWALLOW
	db 35
	dw HAUNTER
	db GOLD_BERRY
	dw SHADOW_BALL, VENOSHOCK, GIGA_DRAIN, TOXIC
	db 35
	dw KADABRA
	db GOLD_BERRY
	dw PSYCHIC_M, SHADOW_BALL, GRASS_KNOT, RECOVER
	db 38
	dw MEGANIUM
	db MIRACLE_SEED
	dw GRASS_KNOT, BODY_SLAM, ZEN_HEADBUTT, SYNTHESIS
	db -1 ; end

	next_list_item ; RIVAL1 (14)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 34
	dw ROSELIA
	db GOLD_BERRY
	dw GRASS_KNOT, VENOSHOCK, SHADOW_BALL, TOXIC
	db 36
	dw GOLBAT
	db LEFTOVERS
	dw POISON_FANG, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db 35
	dw MAGNETON
	db GOLD_BERRY
	dw VOLT_SWITCH, FLASH_CANNON, TRI_ATTACK, TOXIC
	db 35
	dw HAUNTER
	db GOLD_BERRY
	dw SHADOW_BALL, VENOSHOCK, GIGA_DRAIN, TOXIC
	db 35
	dw DUSTOX
	db GOLD_BERRY
	dw U_TURN, VENOSHOCK, FACADE, MOONLIGHT
	db 38
	dw TYPHLOSION
	db CHARCOAL
	dw ERUPTION, SHADOW_BALL, DOUBLE_EDGE, TOXIC
	db -1 ; end

	next_list_item ; RIVAL1 (15)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 34
	dw DUSTOX
	db GOLD_BERRY
	dw U_TURN, VENOSHOCK, FACADE, MOONLIGHT
	db 36
	dw GOLBAT
	db LEFTOVERS
	dw POISON_FANG, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db 34
	dw ROSELIA
	db GOLD_BERRY
	dw GRASS_KNOT, VENOSHOCK, SHADOW_BALL, TOXIC
	db 35
	dw HAUNTER
	db GOLD_BERRY
	dw SHADOW_BALL, VENOSHOCK, GIGA_DRAIN, TOXIC
	db 35
	dw KADABRA
	db GOLD_BERRY
	dw PSYCHIC_M, SHADOW_BALL, GRASS_KNOT, RECOVER
	db 38
	dw FERALIGATR
	db MYSTIC_WATER
	dw FLIP_TURN, CRUNCH, ICE_PUNCH, TOXIC
	db -1 ; end

	end_list_items

PokemonProfGroup:

WillGroup:
	next_list_item ; WILL (1)
	db "WILL@", TRAINERTYPE_ITEM_MOVES
	db 40
	dw GRUMPIG
	db GOLD_BERRY
	dw PSYCHIC_M, BELCH, POWER_GEM, TOXIC
	db 41
	dw MEDICHAM
	db GOLD_BERRY
	dw HI_JUMP_KICK, ZEN_HEADBUTT, TAKE_DOWN, RECOVER
	db 41
	dw EXEGGUTOR
	db GOLD_BERRY
	dw LEAF_STORM, PSYCHIC_M, SLUDGE_BOMB, SYNTHESIS
	db 41
	dw SLOWBRO
	db LEFTOVERS
	dw SURF, PSYCHIC_M, FIRE_BLAST, SLACK_OFF
	db 42
	dw XATU
	db TWISTEDSPOON
	dw PSYCHIC_M, AIR_SLASH, SHADOW_BALL, WISH
	db -1 ; end

	end_list_items

PKMNTrainerGroup:
	next_list_item ; CAL (1)
	db "CAL@", TRAINERTYPE_NORMAL
	db 10
	dw CHIKORITA
	db 10
	dw CYNDAQUIL
	db 10
	dw TOTODILE
	db -1 ; end

	next_list_item ; CAL (2)
	db "CAL@", TRAINERTYPE_NORMAL
	db 30
	dw BAYLEEF
	db 30
	dw QUILAVA
	db 30
	dw CROCONAW
	db -1 ; end

	next_list_item ; CAL (3)
	db "CAL@", TRAINERTYPE_NORMAL
	db 50
	dw MEGANIUM
	db 50
	dw TYPHLOSION
	db 50
	dw FERALIGATR
	db -1 ; end

	end_list_items

BrunoGroup:
	next_list_item ; BRUNO (1)
	db "BRUNO@", TRAINERTYPE_ITEM_MOVES
	db 42
	dw HITMONTOP
	db GOLD_BERRY
	dw CLOSE_COMBAT, EARTHQUAKE, TAKE_DOWN, TOXIC
	db 42
	dw MEDICHAM
	db GOLD_BERRY
	dw HI_JUMP_KICK, ZEN_HEADBUTT, TAKE_DOWN, RECOVER
	db 42
	dw BRELOOM
	db GOLD_BERRY
	dw SEED_BOMB, BRICK_BREAK, TAKE_DOWN, TOXIC
	db 43
	dw ONIX
	db LEFTOVERS
	dw ROCK_SLIDE, EARTHQUAKE, IRON_TAIL, TOXIC
	db 46
	dw MACHAMP
	db BLACKBELT_I
	dw BRICK_BREAK, EARTHQUAKE, STRENGTH, BULK_UP
	db -1 ; end

	end_list_items

KarenGroup:
	next_list_item ; KAREN (1)
	db "KAREN@", TRAINERTYPE_ITEM_MOVES
	db 42
	dw SHARPEDO
	db GOLD_BERRY
	dw LIQUIDATION, CRUNCH, EARTHQUAKE, TOXIC
	db 42
	dw SHIFTRY
	db GOLD_BERRY
	dw LEAF_BLADE, LASH_OUT, TAKE_DOWN, SYNTHESIS
	db 45
	dw GENGAR
	db LEFTOVERS
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 44
	dw MURKROW
	db GOLD_BERRY
	dw FOUL_PLAY, AERIAL_ACE, TAKE_DOWN, TOXIC
	db 47
	dw HOUNDOOM
	db CHARCOAL
	dw FOUL_PLAY, FIRE_BLAST, SLUDGE_BOMB, NASTY_PLOT
	db -1 ; end

	end_list_items

KogaGroup:
	next_list_item ; KOGA (1)
	db "KOGA@", TRAINERTYPE_ITEM_MOVES
	db 40
	dw DUSTOX
	db GOLD_BERRY
	dw U_TURN, SLUDGE_BOMB, FACADE, MOONLIGHT
	db 41
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 43
	dw FORRETRESS
	db LEFTOVERS
	dw BUG_BITE, SMART_STRIKE, EARTHQUAKE, TOXIC
	db 42
	dw MUK
	db GOLD_BERRY
	dw GUNK_SHOT, TAKE_DOWN, BRICK_BREAK, TOXIC
	db 44
	dw CROBAT
	db POISON_BARB
	dw CROSS_POISON, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db -1 ; end

	end_list_items

ChampionGroup:
	next_list_item ; CHAMPION (1)
	db "LANCE@", TRAINERTYPE_ITEM_MOVES
	db 44
	dw ALTARIA
	db GOLD_BERRY
	dw BREAKING_SWIPE, AERIAL_ACE, EARTHQUAKE, TOXIC
	db 47
	dw DRAGONITE
	db GOLD_BERRY
	dw DRAGON_RUSH, AERIAL_ACE, EARTHQUAKE, ROOST
	db 47
	dw DRAGONITE
	db LEFTOVERS
	dw DRAGON_RUSH, AERIAL_ACE, EARTHQUAKE, ROOST
	db 46
	dw FLYGON
	db GOLD_BERRY
	dw EARTHQUAKE, DRAGON_CLAW, SUPERPOWER, TOXIC
	db 46
	dw CHARIZARD
	db GOLD_BERRY
	dw FIRE_BLAST, HURRICANE, SOLARBEAM, TOXIC
	db 50
	dw DRAGONITE
	db DRAGON_SCALE
	dw DRAGON_RUSH, AERIAL_ACE, EARTHQUAKE, DRAGON_DANCE
	db -1 ; end

	end_list_items

BrockGroup:
	next_list_item ; BROCK (1)
	db "BROCK@", TRAINERTYPE_ITEM_MOVES
	db 41
	dw CRADILY
	db GOLD_BERRY
	dw STONE_EDGE, SEED_BOMB, EARTHQUAKE, SWORDS_DANCE
	db 41
	dw ANORITH
	db GOLD_BERRY
	dw ROCK_SLIDE, X_SCISSOR, BODY_SLAM, SWORDS_DANCE
	db 42
	dw OMASTAR
	db GOLD_BERRY
	dw ANCIENTPOWER, SURF, BLIZZARD, TOXIC
	db 44
	dw ONIX
	db HARD_STONE
	dw STONE_EDGE, EARTHQUAKE, BODY_SLAM, DRAGON_DANCE
	db 42
	dw KABUTOPS
	db LEFTOVERS
	dw STONE_EDGE, LIQUIDATION, BODY_SLAM, SWORDS_DANCE
	db -1 ; end

	end_list_items

MistyGroup:
	next_list_item ; MISTY (1)
	db "MISTY@", TRAINERTYPE_ITEM_MOVES
	db 42
	dw SHARPEDO
	db GOLD_BERRY
	dw LIQUIDATION, CRUNCH, EARTHQUAKE, TOXIC
	db 42
	dw QUAGSIRE
	db GOLD_BERRY
	dw AQUA_TAIL, EARTHQUAKE, BODY_PRESS, TOXIC
	db 44
	dw LAPRAS
	db LEFTOVERS
	dw SURF, ICICLE_SPEAR, EARTHQUAKE, LIFE_DEW
	db 47
	dw STARMIE
	db MYSTIC_WATER
	dw HYDRO_PUMP, PSYCHIC_M, ICE_BEAM, RECOVER
	db -1 ; end

	end_list_items

LtSurgeGroup:
	next_list_item ; LT_SURGE (1)
	db "LT.SURGE@", TRAINERTYPE_ITEM_MOVES
	db 44
	dw RAICHU
	db LEFTOVERS
	dw THUNDERPUNCH, TAKE_DOWN, BRICK_BREAK, TOXIC
	db 40
	dw ELECTRODE
	db GOLD_BERRY
	dw THUNDER, SWIFT, GYRO_BALL, TOXIC
	db 40
	dw MANECTRIC
	db GOLD_BERRY
	dw THUNDER, SWIFT, SNARL, TOXIC
	db 40
	dw PLUSLE
	db GOLD_BERRY
	dw THUNDER, LAST_RESORT, GRASS_KNOT, TOXIC
	db 46
	dw ELECTABUZZ
	db MAGNET
	dw THUNDERBOLT, PSYCHIC_M, SWIFT, TOXIC
	db -1 ; end

	end_list_items

ScientistGroup:
	next_list_item ; SCIENTIST (1)
	db "ROSS@", TRAINERTYPE_NORMAL
	db 22
	dw ARON
	db 22
	dw KOFFING
	db -1 ; end

	next_list_item ; SCIENTIST (2)
	db "MITCH@", TRAINERTYPE_NORMAL
	db 24
	dw DITTO
	db -1 ; end

	next_list_item ; SCIENTIST (3)
	db "JED@", TRAINERTYPE_NORMAL
	db 20
	dw MAGNEMITE
	db 20
	dw MAGNEMITE
	db 20
	dw BELDUM
	db -1 ; end

	next_list_item ; SCIENTIST (4)
	db "MARC@", TRAINERTYPE_NORMAL
	db 27
	dw ARON
	db 27
	dw MAGNEMITE
	db 27
	dw MAGNEMITE
	db -1 ; end

	next_list_item ; SCIENTIST (5)
	db "RICH@", TRAINERTYPE_MOVES
	db 30
	dw PORYGON
	dw CONVERSION, CONVERSION2, AGILITY, PSYBEAM
	db -1 ; end

	end_list_items

ErikaGroup:
	next_list_item ; ERIKA (1)
	db "ERIKA@", TRAINERTYPE_ITEM_MOVES
	db 42
	dw TANGELA
	db GOLD_BERRY
	dw SOLARBEAM, SLUDGE_BOMB, ANCIENTPOWER, TOXIC
	db 41
	dw TROPIUS
	db GOLD_BERRY
	dw LEAF_STORM, HURRICANE, EARTHQUAKE, TOXIC
	db 46
	dw VICTREEBEL
	db LEFTOVERS
	dw LEAF_BLADE, POISON_JAB, LUNGE, SYNTHESIS
	db 46
	dw BELLOSSOM
	db MIRACLE_SEED
	dw SOLARBEAM, MOONBLAST, SLUDGE_BOMB, QUIVER_DANCE
	db -1 ; end

	end_list_items

YoungsterGroup:
	next_list_item ; YOUNGSTER (1)
	db "JOEY@", TRAINERTYPE_NORMAL
	db 4
	dw TAILLOW
	db -1 ; end

	next_list_item ; YOUNGSTER (2)
	db "MIKEY@", TRAINERTYPE_NORMAL
	db 2
	dw TAILLOW
	db 4
	dw RATTATA
	db -1 ; end

	next_list_item ; YOUNGSTER (3)
	db "ALBERT@", TRAINERTYPE_NORMAL
	db 6
	dw TAILLOW
	db 8
	dw ZUBAT
	db -1 ; end

	next_list_item ; YOUNGSTER (4)
	db "GORDON@", TRAINERTYPE_NORMAL
	db 10
	dw WOOPER
	db -1 ; end

	next_list_item ; YOUNGSTER (5)
	db "SAMUEL@", TRAINERTYPE_NORMAL
	db 7
	dw SWABLU
	db 10
	dw SANDSHREW
	db 8
	dw SPEAROW
	db 8
	dw SPEAROW
	db -1 ; end

	next_list_item ; YOUNGSTER (6)
	db "IAN@", TRAINERTYPE_NORMAL
	db 10
	dw SWABLU
	db 12
	dw DIGLETT
	db -1 ; end

	next_list_item ; YOUNGSTER (7)
	db "JOEY@", TRAINERTYPE_NORMAL
	db 15
	dw RATTATA
	db -1 ; end

	next_list_item ; YOUNGSTER (8)
	db "JOEY@", TRAINERTYPE_MOVES
	db 21
	dw RATICATE
	dw TAIL_WHIP, QUICK_ATTACK, TAKE_DOWN, SCARY_FACE
	db -1 ; end

	next_list_item ; YOUNGSTER (9)
	db "WARREN@", TRAINERTYPE_NORMAL
	db 35
	dw FEAROW
	db -1 ; end

	next_list_item ; YOUNGSTER (10)
	db "JIMMY@", TRAINERTYPE_NORMAL
	db 33
	dw SWELLOW
	db 33
	dw ARBOK
	db -1 ; end

	next_list_item ; YOUNGSTER (11)
	db "OWEN@", TRAINERTYPE_NORMAL
	db 35
	dw GROWLITHE
	db -1 ; end

	next_list_item ; YOUNGSTER (12)
	db "JASON@", TRAINERTYPE_NORMAL
	db 33
	dw SWELLOW
	db 33
	dw CROBAT
	db -1 ; end

	next_list_item ; YOUNGSTER (13)
	db "JOEY@", TRAINERTYPE_MOVES
	db 30
	dw RATICATE
	dw TAIL_WHIP, QUICK_ATTACK, TAKE_DOWN, CRUNCH
	db -1 ; end

	next_list_item ; YOUNGSTER (14)
	db "JOEY@", TRAINERTYPE_MOVES
	db 37
	dw RATICATE
	dw HYPER_BEAM, QUICK_ATTACK, DOUBLE_EDGE, TAKE_DOWN
	db -1 ; end

	end_list_items

SECTION "Enemy Trainer Parties 2", ROMX

SchoolboyGroup:
	next_list_item ; SCHOOLBOY (1)
	db "JACK@", TRAINERTYPE_NORMAL
	db 12
	dw LOTAD
	db 15
	dw VOLTORB
	db -1 ; end

	next_list_item ; SCHOOLBOY (2)
	db "KIPP@", TRAINERTYPE_NORMAL
	db 27
	dw VOLTORB
	db 27
	dw CACNEA
	db 31
	dw VOLTORB
	db 31
	dw MAGNETON
	db -1 ; end

	next_list_item ; SCHOOLBOY (3)
	db "ALAN@", TRAINERTYPE_NORMAL
	db 16
	dw TANGELA
	db -1 ; end

	next_list_item ; SCHOOLBOY (4)
	db "JOHNNY@", TRAINERTYPE_NORMAL
	db 29
	dw LILEEP
	db 31
	dw WEEPINBELL
	db 33
	dw VICTREEBEL
	db -1 ; end

	next_list_item ; SCHOOLBOY (5)
	db "DANNY@", TRAINERTYPE_NORMAL
	db 31
	dw JYNX
	db 31
	dw BRELOOM
	db 31
	dw MAGMAR
	db -1 ; end

	next_list_item ; SCHOOLBOY (6)
	db "TOMMY@", TRAINERTYPE_NORMAL
	db 32
	dw TROPIUS
	db 34
	dw ALAKAZAM
	db -1 ; end

	next_list_item ; SCHOOLBOY (7)
	db "DUDLEY@", TRAINERTYPE_NORMAL
	db 35
	dw ODDISH
	db -1 ; end

	next_list_item ; SCHOOLBOY (8)
	db "JOE@", TRAINERTYPE_NORMAL
	db 33
	dw TROPIUS
	db 33
	dw VAPOREON
	db -1 ; end

	next_list_item ; SCHOOLBOY (9)
	db "BILLY@", TRAINERTYPE_NORMAL
	db 27
	dw PARAS
	db 27
	dw LILEEP
	db 27
	dw POLIWHIRL
	db 35
	dw DITTO
	db -1 ; end

	next_list_item ; SCHOOLBOY (10)
	db "CHAD@", TRAINERTYPE_NORMAL
	db 19
	dw TROPIUS
	db -1 ; end

	next_list_item ; SCHOOLBOY (11)
	db "NATE@", TRAINERTYPE_NORMAL
	db 32
	dw LEDIAN
	db 32
	dw CACTURNE
	db -1 ; end

	next_list_item ; SCHOOLBOY (12)
	db "RICKY@", TRAINERTYPE_NORMAL
	db 32
	dw LILEEP
	db 32
	dw DITTO
	db -1 ; end

	next_list_item ; SCHOOLBOY (13)
	db "JACK@", TRAINERTYPE_NORMAL
	db 14
	dw SEEDOT
	db 17
	dw VOLTORB
	db -1 ; end

	next_list_item ; SCHOOLBOY (14)
	db "JACK@", TRAINERTYPE_NORMAL
	db 28
	dw GROVYLE
	db 31
	dw ELECTRODE
	db -1 ; end

	next_list_item ; SCHOOLBOY (15)
	db "ALAN@", TRAINERTYPE_NORMAL
	db 17
	dw LILEEP
	db 17
	dw YANMA
	db -1 ; end

	next_list_item ; SCHOOLBOY (16)
	db "ALAN@", TRAINERTYPE_NORMAL
	db 20
	dw NATU
	db 22
	dw TANGELA
	db 20
	dw LOMBRE
	db 25
	dw YANMA
	db -1 ; end

	next_list_item ; SCHOOLBOY (17)
	db "CHAD@", TRAINERTYPE_NORMAL
	db 19
	dw MR__MIME
	db 19
	dw SHROOMISH
	db -1 ; end

	next_list_item ; SCHOOLBOY (18)
	db "CHAD@", TRAINERTYPE_NORMAL
	db 27
	dw CACNEA
	db 31
	dw MAGNETON
	db -1 ; end

	next_list_item ; SCHOOLBOY (19)
	db "JACK@", TRAINERTYPE_NORMAL
	db 30
	dw GROVYLE
	db 33
	dw GROWLITHE
	db 33
	dw ELECTRODE
	db -1 ; end

	next_list_item ; SCHOOLBOY (20)
	db "JACK@", TRAINERTYPE_MOVES
	db 35
	dw ELECTRODE
	dw SCREECH, SELFDESTRUCT, ROLLOUT, LIGHT_SCREEN
	db 35
	dw GROVYLE
	dw ASSURANCE, GIGA_DRAIN, SLAM, DOUBLE_TEAM
	db 37
	dw VILEPLUME
	dw SOLARBEAM, SLEEP_POWDER, ACID, MOONLIGHT
	db -1 ; end

	next_list_item ; SCHOOLBOY (21)
	db "ALAN@", TRAINERTYPE_NORMAL
	db 27
	dw NATU
	db 27
	dw BRELOOM
	db 30
	dw QUAGSIRE
	db 30
	dw YANMA
	db -1 ; end

	next_list_item ; SCHOOLBOY (22)
	db "ALAN@", TRAINERTYPE_MOVES
	db 35
	dw XATU
	dw PECK, NIGHT_SHADE, SWIFT, FUTURE_SIGHT
	db 32
	dw TANGELA
	dw POISONPOWDER, VINE_WHIP, BIND, MEGA_DRAIN
	db 32
	dw TROPIUS
	dw STOMP, MAGICAL_LEAF, WHIRLWIND, WIDE_GUARD
	db 35
	dw QUAGSIRE
	dw TAIL_WHIP, SLAM, AMNESIA, EARTHQUAKE
	db -1 ; end

	next_list_item ; SCHOOLBOY (23)
	db "CHAD@", TRAINERTYPE_NORMAL
	db 30
	dw CACNEA
	db 34
	dw MAGNETON
	db -1 ; end

	next_list_item ; SCHOOLBOY (24)
	db "CHAD@", TRAINERTYPE_MOVES
	db 34
	dw CACTURNE
	dw INGRAIN, PAYBACK, SPIKES, SPIKY_SHIELD
	db 38
	dw MAGNETON
	dw TRI_ATTACK, THUNDER_WAVE, SCREECH, SWIFT
	db -1 ; end

	end_list_items

BirdKeeperGroup:
	next_list_item ; BIRD_KEEPER (1)
	db "ROD@", TRAINERTYPE_NORMAL
	db 7
	dw TAILLOW
	db 7
	dw PIDGEY
	db -1 ; end

	next_list_item ; BIRD_KEEPER (2)
	db "ABE@", TRAINERTYPE_NORMAL
	db 9
	dw SWABLU
	db -1 ; end

	next_list_item ; BIRD_KEEPER (3)
	db "BRYAN@", TRAINERTYPE_NORMAL
	db 12
	dw SWABLU
	db 14
	dw PIDGEOTTO
	db -1 ; end

	next_list_item ; BIRD_KEEPER (4)
	db "THEO@", TRAINERTYPE_NORMAL
	db 17
	dw PIDGEY
	db 15
	dw TAILLOW
	db 19
	dw PIDGEY
	db 15
	dw SWABLU
	db 15
	dw PIDGEY
	db -1 ; end

	next_list_item ; BIRD_KEEPER (5)
	db "TOBY@", TRAINERTYPE_NORMAL
	db 15
	dw TAILLOW
	db 16
	dw DODUO
	db 17
	dw DODUO
	db -1 ; end

	next_list_item ; BIRD_KEEPER (6)
	db "DENIS@", TRAINERTYPE_NORMAL
	db 18
	dw SWABLU
	db 20
	dw FEAROW
	db 18
	dw SPEAROW
	db -1 ; end

	next_list_item ; BIRD_KEEPER (7)
	db "VANCE@", TRAINERTYPE_NORMAL
	db 25
	dw SWELLOW
	db 25
	dw PIDGEOTTO
	db -1 ; end

	next_list_item ; BIRD_KEEPER (8)
	db "HANK@", TRAINERTYPE_NORMAL
	db 12
	dw TAILLOW
	db 34
	dw PIDGEOT
	db -1 ; end

	next_list_item ; BIRD_KEEPER (9)
	db "ROY@", TRAINERTYPE_NORMAL
	db 29
	dw SWELLOW
	db 35
	dw FEAROW
	db -1 ; end

	next_list_item ; BIRD_KEEPER (10)
	db "BORIS@", TRAINERTYPE_NORMAL
	db 30
	dw DODUO
	db 28
	dw SWABLU
	db 32
	dw DODRIO
	db -1 ; end

	next_list_item ; BIRD_KEEPER (11)
	db "BOB@", TRAINERTYPE_NORMAL
	db 34
	dw SWELLOW
	db -1 ; end

	next_list_item ; BIRD_KEEPER (12)
	db "JOSE@", TRAINERTYPE_NORMAL
	db 36
	dw FARFETCH_D
	db -1 ; end

	next_list_item ; BIRD_KEEPER (13)
	db "PETER@", TRAINERTYPE_NORMAL
	db 6
	dw TAILLOW
	db 6
	dw PIDGEY
	db 8
	dw SPEAROW
	db -1 ; end

	next_list_item ; BIRD_KEEPER (14)
	db "JOSE@", TRAINERTYPE_NORMAL
	db 34
	dw FARFETCH_D
	db -1 ; end

	next_list_item ; BIRD_KEEPER (15)
	db "PERRY@", TRAINERTYPE_NORMAL
	db 34
	dw FARFETCH_D
	db -1 ; end

	next_list_item ; BIRD_KEEPER (16)
	db "BRET@", TRAINERTYPE_NORMAL
	db 32
	dw SWELLOW
	db 32
	dw FEAROW
	db -1 ; end

	next_list_item ; BIRD_KEEPER (17)
	db "JOSE@", TRAINERTYPE_MOVES
	db 40
	dw FARFETCH_D
	dw KNOCK_OFF, LEER, FLY, SLASH
	db -1 ; end

	next_list_item ; BIRD_KEEPER (18)
	db "VANCE@", TRAINERTYPE_NORMAL
	db 32
	dw PIDGEOTTO
	db 32
	dw SWELLOW
	db -1 ; end

	next_list_item ; BIRD_KEEPER (19)
	db "VANCE@", TRAINERTYPE_MOVES
	db 38
	dw PIDGEOT
	dw AGILITY, QUICK_ATTACK, WHIRLWIND, FLY
	db 38
	dw SWELLOW
	dw DOUBLE_TEAM, AERIAL_ACE, QUICK_GUARD, AGILITY
	db -1 ; end

	end_list_items

LassGroup:
	next_list_item ; LASS (1)
	db "CARRIE@", TRAINERTYPE_MOVES
	db 18
	dw TREECKO
	dw MEGA_DRAIN, DETECT, QUICK_GUARD, ASSURANCE
	db -1 ; end

	next_list_item ; LASS (2)
	db "BRIDGET@", TRAINERTYPE_NORMAL
	db 15
	dw NUZLEAF
	db 15
	dw JIGGLYPUFF
	db 15
	dw JIGGLYPUFF
	db -1 ; end

	next_list_item ; LASS (3)
	db "ALICE@", TRAINERTYPE_NORMAL
	db 30
	dw GLOOM
	db 34
	dw ARBOK
	db 30
	dw GROVYLE
	db -1 ; end

	next_list_item ; LASS (4)
	db "KRISE@", TRAINERTYPE_NORMAL
	db 12
	dw SHROOMISH
	db 15
	dw CUBONE
	db -1 ; end

	next_list_item ; LASS (5)
	db "CONNIE@", TRAINERTYPE_NORMAL
	db 21
	dw LOMBRE
	db -1 ; end

	next_list_item ; LASS (6)
	db "LINDA@", TRAINERTYPE_NORMAL
	db 30
	dw CACNEA
	db 32
	dw IVYSAUR
	db 34
	dw VENUSAUR
	db -1 ; end

	next_list_item ; LASS (7)
	db "LAURA@", TRAINERTYPE_NORMAL
	db 28
	dw SHIFTRY
	db 31
	dw PIDGEOTTO
	db 31
	dw BELLOSSOM
	db -1 ; end

	next_list_item ; LASS (8)
	db "SHANNON@", TRAINERTYPE_NORMAL
	db 29
	dw PARAS
	db 29
	dw SHIFTRY
	db 32
	dw PARASECT
	db -1 ; end

	next_list_item ; LASS (9)
	db "MICHELLE@", TRAINERTYPE_NORMAL
	db 32
	dw CACTURNE
	db 33
	dw HOPPIP
	db 34
	dw JUMPLUFF
	db -1 ; end

	next_list_item ; LASS (10)
	db "DANA@", TRAINERTYPE_MOVES
	db 18
	dw LOMBRE
	dw ASTONISH, MIST, MEGA_DRAIN, FURY_SWIPES
	db 18
	dw PSYDUCK
	dw SCRATCH, TAIL_WHIP, DISABLE, CONFUSION
	db -1 ; end

	next_list_item ; LASS (11)
	db "ELLEN@", TRAINERTYPE_NORMAL
	db 30
	dw SHIFTRY
	db 34
	dw GRANBULL
	db -1 ; end

	next_list_item ; LASS (12)
	db "CONNIE@", TRAINERTYPE_NORMAL
	db 21
	dw LOMBRE
	db -1 ; end

	next_list_item ; LASS (13)
	db "CONNIE@", TRAINERTYPE_NORMAL
	db 21
	dw MARILL
	db -1 ; end

	next_list_item ; LASS (14)
	db "DANA@", TRAINERTYPE_MOVES
	db 21
	dw NUZLEAF
	dw GROWTH, ROLLOUT, MEGA_DRAIN, RAZOR_LEAF
	db 21
	dw PSYDUCK
	dw SCRATCH, TAIL_WHIP, DISABLE, CONFUSION
	db -1 ; end

	next_list_item ; LASS (15)
	db "DANA@", TRAINERTYPE_MOVES
	db 29
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db 29
	dw AMPHAROS
	dw TACKLE, THUNDERSHOCK, THUNDER_WAVE, COTTON_SPORE
	db -1 ; end

	next_list_item ; LASS (16)
	db "DANA@", TRAINERTYPE_MOVES
	db 32
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db 32
	dw AMPHAROS
	dw TACKLE, THUNDERPUNCH, THUNDER_WAVE, COTTON_SPORE
	db -1 ; end

	next_list_item ; LASS (17)
	db "DANA@", TRAINERTYPE_MOVES
	db 36
	dw AMPHAROS
	dw SWIFT, THUNDERPUNCH, THUNDER_WAVE, COTTON_SPORE
	db 36
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db -1 ; end

	end_list_items

JanineGroup:
	next_list_item ; JANINE (1)
	db "JANINE@", TRAINERTYPE_ITEM_MOVES
	db 36
	dw CROBAT
	db GOLD_BERRY
	dw CROSS_POISON, WING_ATTACK, CRUNCH, TOXIC
	db 36
	dw WEEZING
	db GOLD_BERRY
	dw SLUDGE_BOMB, BODY_SLAM, GYRO_BALL, TOXIC
	db 36
	dw SWALOT
	db LEFTOVERS
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWORDS_DANCE
	db 33
	dw DUSTOX
	db GOLD_BERRY
	dw U_TURN, SLUDGE_BOMB, FACADE, MOONLIGHT
	db 39
	dw VENOMOTH
	db SILVERPOWDER
	dw BUG_BUZZ, SLUDGE_BOMB, PSYCHIC_M, QUIVER_DANCE
	db -1 ; end

	end_list_items

CooltrainerMGroup:
	next_list_item ; COOLTRAINERM (1)
	db "NICK@", TRAINERTYPE_MOVES
	db 26
	dw CARVANHA
	dw SCARY_FACE, BITE, ICE_FANG, SCREECH
	db 26
	dw SQUIRTLE
	dw WITHDRAW, WATER_GUN, BITE, RAIN_DANCE
	db 26
	dw BULBASAUR
	dw LEECH_SEED, POISONPOWDER, SLEEP_POWDER, RAZOR_LEAF
	db -1 ; end

	next_list_item ; COOLTRAINERM (2)
	db "AARON@", TRAINERTYPE_NORMAL
	db 24
	dw IVYSAUR
	db 24
	dw MARSHTOMP
	db 24
	dw WARTORTLE
	db -1 ; end

	next_list_item ; COOLTRAINERM (3)
	db "PAUL@", TRAINERTYPE_NORMAL
	db 34
	dw DRATINI
	db 34
	dw FEEBAS
	db 34
	dw DRATINI
	db -1 ; end

	next_list_item ; COOLTRAINERM (4)
	db "CODY@", TRAINERTYPE_NORMAL
	db 34
	dw WAILMER
	db 36
	dw SEADRA
	db -1 ; end

	next_list_item ; COOLTRAINERM (5)
	db "MIKE@", TRAINERTYPE_NORMAL
	db 37
	dw DRAGONAIR
	db -1 ; end

	next_list_item ; COOLTRAINERM (6)
	db "GAVEN@", TRAINERTYPE_MOVES
	db 35
	dw VICTREEBEL
	dw WRAP, TOXIC, ACID, RAZOR_LEAF
	db 35
	dw KINGLER
	dw BUBBLEBEAM, STOMP, HAMMER_ARM, PROTECT
	db 35
	dw WHISCASH
	dw AMNESIA, AQUA_TAIL, MUDDY_WATER, THRASH
	db -1 ; end

	next_list_item ; COOLTRAINERM (7)
	db "GAVEN@", TRAINERTYPE_ITEM_MOVES
	db 39
	dw VICTREEBEL
	db NO_ITEM
	dw GIGA_DRAIN, TOXIC, SLUDGE_BOMB, RAZOR_LEAF
	db 39
	dw KINGLER
	db KINGS_ROCK
	dw SURF, STOMP, HAMMER_ARM, BLIZZARD
	db 39
	dw WHISCASH
	db NO_ITEM
	dw AMNESIA, AQUA_TAIL, MUDDY_WATER, THRASH
	db -1 ; end

	next_list_item ; COOLTRAINERM (8)
	db "RYAN@", TRAINERTYPE_MOVES
	db 25
	dw PELIPPER
	dw AIR_SLASH, SOAK, WING_ATTACK, WATER_PULSE
	db 27
	dw ELECTABUZZ
	dw THUNDERPUNCH, LIGHT_SCREEN, SWIFT, SCREECH
	db -1 ; end

	next_list_item ; COOLTRAINERM (9)
	db "JAKE@", TRAINERTYPE_MOVES
	db 33
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db 35
	dw GOLDUCK
	dw CONFUSION, SCREECH, PSYCH_UP, FURY_SWIPES
	db -1 ; end

	next_list_item ; COOLTRAINERM (10)
	db "GAVEN@", TRAINERTYPE_MOVES
	db 32
	dw VICTREEBEL
	dw WRAP, TOXIC, ACID, RAZOR_LEAF
	db 32
	dw SHARPEDO
	dw BITE, ICE_FANG, SCREECH, SWAGGER
	db 32
	dw FLAREON
	dw SAND_ATTACK, QUICK_ATTACK, BITE, FIRE_SPIN
	db -1 ; end

	next_list_item ; COOLTRAINERM (11)
	db "BLAKE@", TRAINERTYPE_MOVES
	db 33
	dw MAGNETON
	dw THUNDERBOLT, SUPERSONIC, SWIFT, SCREECH
	db 31
	dw QUAGSIRE
	dw WATER_GUN, SLAM, AMNESIA, EARTHQUAKE
	db 31
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db -1 ; end

	next_list_item ; COOLTRAINERM (12)
	db "BRIAN@", TRAINERTYPE_MOVES
	db 35
	dw WHISCASH
	dw AMNESIA, AQUA_TAIL, MUDDY_WATER, THRASH
	db -1 ; end

	next_list_item ; COOLTRAINERM (13)
	db "ERICK@", TRAINERTYPE_NORMAL
	db 10
	dw BULBASAUR
	db 10
	dw CHARMANDER
	db 10
	dw MUDKIP
	db -1 ; end

	next_list_item ; COOLTRAINERM (14)
	db "ANDY@", TRAINERTYPE_NORMAL
	db 10
	dw BULBASAUR
	db 10
	dw CHARMANDER
	db 10
	dw WAILMER
	db -1 ; end

	next_list_item ; COOLTRAINERM (15)
	db "TYLER@", TRAINERTYPE_NORMAL
	db 10
	dw LOTAD
	db 10
	dw CHARMANDER
	db 10
	dw SQUIRTLE
	db -1 ; end

	next_list_item ; COOLTRAINERM (16)
	db "SEAN@", TRAINERTYPE_NORMAL
	db 35
	dw FLAREON
	db 35
	dw LUDICOLO
	db 35
	dw TAUROS
	db -1 ; end

	next_list_item ; COOLTRAINERM (17)
	db "KEVIN@", TRAINERTYPE_NORMAL
	db 38
	dw RHYHORN
	db 35
	dw MARSHTOMP
	db 35
	dw WARTORTLE
	db -1 ; end

	next_list_item ; COOLTRAINERM (18)
	db "STEVE@", TRAINERTYPE_NORMAL
	db 14
	dw BULBASAUR
	db 14
	dw WAILMER
	db 14
	dw SQUIRTLE
	db -1 ; end

	next_list_item ; COOLTRAINERM (19)
	db "ALLEN@", TRAINERTYPE_MOVES
	db 27
	dw CHARMELEON
	dw EMBER, SMOKESCREEN, FLAMETHROWER, SCARY_FACE
	db -1 ; end

	next_list_item ; COOLTRAINERM (20)
	db "DARIN@", TRAINERTYPE_MOVES
	db 37
	dw MARSHTOMP
	dw ROCK_SLIDE, TAKE_DOWN, AMNESIA, MUD_SHOT
	db -1 ; end

	end_list_items

CooltrainerFGroup:
	next_list_item ; COOLTRAINERF (1)
	db "GWEN@", TRAINERTYPE_NORMAL
	db 26
	dw EEVEE
	db 22
	dw FLAREON
	db 22
	dw MARSHTOMP
	db 22
	dw JOLTEON
	db -1 ; end

	next_list_item ; COOLTRAINERF (2)
	db "LOIS@", TRAINERTYPE_MOVES
	db 25
	dw PELIPPER
	dw AIR_SLASH, SOAK, WING_ATTACK, WATER_PULSE
	db 25
	dw NINETALES
	dw EMBER, QUICK_ATTACK, CONFUSE_RAY, TAIL_WHIP
	db -1 ; end

	next_list_item ; COOLTRAINERF (3)
	db "FRAN@", TRAINERTYPE_NORMAL
	db 37
	dw SEADRA
	db -1 ; end

	next_list_item ; COOLTRAINERF (4)
	db "LOLA@", TRAINERTYPE_NORMAL
	db 34
	dw FEEBAS
	db 36
	dw DRAGONAIR
	db -1 ; end

	next_list_item ; COOLTRAINERF (5)
	db "KATE@", TRAINERTYPE_NORMAL
	db 26
	dw CORPHISH
	db 28
	dw CLOYSTER
	db -1 ; end

	next_list_item ; COOLTRAINERF (6)
	db "IRENE@", TRAINERTYPE_NORMAL
	db 22
	dw WINGULL
	db 24
	dw SEAKING
	db -1 ; end

	next_list_item ; COOLTRAINERF (7)
	db "KELLY@", TRAINERTYPE_NORMAL
	db 27
	dw MARILL
	db 24
	dw BARBOACH
	db 24
	dw WARTORTLE
	db -1 ; end

	next_list_item ; COOLTRAINERF (8)
	db "JOYCE@", TRAINERTYPE_MOVES
	db 36
	dw PIKACHU
	dw QUICK_ATTACK, DOUBLE_TEAM, THUNDERBOLT, THUNDER
	db 32
	dw PELIPPER
	dw WATER_PULSE, STOCKPILE, SPIT_UP, SWALLOW
	db -1 ; end

	next_list_item ; COOLTRAINERF (9)
	db "BETH@", TRAINERTYPE_MOVES
	db 36
	dw RAPIDASH
	dw STOMP, FIRE_SPIN, MEGAHORN, AGILITY
	db -1 ; end

	next_list_item ; COOLTRAINERF (10)
	db "REENA@", TRAINERTYPE_NORMAL
	db 31
	dw PELIPPER
	db 33
	dw NIDOQUEEN
	db 31
	dw STARMIE
	db -1 ; end

	next_list_item ; COOLTRAINERF (11)
	db "MEGAN@", TRAINERTYPE_MOVES
	db 32
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db 32
	dw IVYSAUR
	dw GROWL, LEECH_SEED, POISONPOWDER, RAZOR_LEAF
	db 32
	dw VENUSAUR
	dw BODY_SLAM, SLEEP_POWDER, RAZOR_LEAF, SWEET_SCENT
	db -1 ; end

	next_list_item ; COOLTRAINERF (12)
	db "BETH@", TRAINERTYPE_MOVES
	db 39
	dw RAPIDASH
	dw STOMP, FIRE_SPIN, MEGAHORN, AGILITY
	db -1 ; end

	next_list_item ; COOLTRAINERF (13)
	db "CAROL@", TRAINERTYPE_NORMAL
	db 35
	dw ELECTRODE
	db 35
	dw STARMIE
	db 35
	dw CRAWDAUNT
	db -1 ; end

	next_list_item ; COOLTRAINERF (14)
	db "QUINN@", TRAINERTYPE_NORMAL
	db 38
	dw IVYSAUR
	db 38
	dw WHISCASH
	db -1 ; end

	next_list_item ; COOLTRAINERF (15)
	db "EMMA@", TRAINERTYPE_NORMAL
	db 28
	dw CARVANHA
	db -1 ; end

	next_list_item ; COOLTRAINERF (16)
	db "CYBIL@", TRAINERTYPE_MOVES
	db 25
	dw BUTTERFREE
	dw CONFUSION, SLEEP_POWDER, WHIRLWIND, GUST
	db 25
	dw LUDICOLO
	dw BUBBLEBEAM, RAIN_DANCE, FAKE_OUT, NO_MOVE
	db -1 ; end

	next_list_item ; COOLTRAINERF (17)
	db "JENN@", TRAINERTYPE_NORMAL
	db 24
	dw CARVANHA
	db 26
	dw STARMIE
	db -1 ; end

	next_list_item ; COOLTRAINERF (18)
	db "BETH@", TRAINERTYPE_ITEM_MOVES
	db 43
	dw WAILORD
	db FOCUS_BAND
	dw DIVE, BOUNCE, BODY_SLAM, REST
	db -1 ; end

	next_list_item ; COOLTRAINERF (19)
	db "REENA@", TRAINERTYPE_NORMAL
	db 34
	dw STARMIE
	db 36
	dw NIDOQUEEN
	db 34
	dw CRAWDAUNT
	db -1 ; end

	next_list_item ; COOLTRAINERF (20)
	db "REENA@", TRAINERTYPE_ITEM_MOVES
	db 38
	dw STARMIE
	db NO_ITEM
	dw COSMIC_POWER, PSYCHIC_M, WATERFALL, CONFUSE_RAY
	db 40
	dw NIDOQUEEN
	db PINK_BOW
	dw EARTHQUAKE, DOUBLE_KICK, TOXIC, BODY_SLAM
	db 38
	dw CRAWDAUNT
	db NO_ITEM
	dw PROTECT, NIGHT_SLASH, RAZOR_SHELL, SWIFT
	db -1 ; end

	next_list_item ; COOLTRAINERF (21)
	db "CARA@", TRAINERTYPE_MOVES
	db 33
	dw FEEBAS
	dw SPLASH, TACKLE, FLAIL, NO_MOVE
	db 33
	dw HORSEA
	dw SMOKESCREEN, LEER, WHIRLPOOL, TWISTER
	db 35
	dw SEADRA
	dw SWIFT, LEER, WATERFALL, TWISTER
	db -1 ; end

	end_list_items

BeautyGroup:
	next_list_item ; BEAUTY (1)
	db "VICTORIA@", TRAINERTYPE_NORMAL
	db 9
	dw AZURILL
	db 13
	dw SENTRET
	db 17
	dw SENTRET
	db -1 ; end

	next_list_item ; BEAUTY (2)
	db "SAMANTHA@", TRAINERTYPE_MOVES
	db 16
	dw SKITTY
	dw SING, ATTRACT, DISARMING_VOICE, FURY_SWIPES
	db 16
	dw MEOWTH
	dw SCRATCH, GROWL, BITE, PAY_DAY
	db -1 ; end

	next_list_item ; BEAUTY (3)
	db "JULIE@", TRAINERTYPE_NORMAL
	db 15
	dw AZURILL
	db -1 ; end

	next_list_item ; BEAUTY (4)
	db "JACLYN@", TRAINERTYPE_NORMAL
	db 15
	dw SENTRET
	db -1 ; end

	next_list_item ; BEAUTY (5)
	db "BRENDA@", TRAINERTYPE_NORMAL
	db 16
	dw FURRET
	db -1 ; end

	next_list_item ; BEAUTY (6)
	db "CASSIE@", TRAINERTYPE_NORMAL
	db 28
	dw LINOONE
	db 34
	dw BUTTERFREE
	db -1 ; end

	next_list_item ; BEAUTY (7)
	db "CAROLINE@", TRAINERTYPE_NORMAL
	db 30
	dw MARILL
	db 32
	dw SEEL
	db 30
	dw LOUDRED
	db -1 ; end

	next_list_item ; BEAUTY (8)
	db "CARLENE@", TRAINERTYPE_NORMAL
	db 15
	dw ZIGZAGOON
	db -1 ; end

	next_list_item ; BEAUTY (9)
	db "JESSICA@", TRAINERTYPE_NORMAL
	db 15
	dw SENTRET
	db -1 ; end

	next_list_item ; BEAUTY (10)
	db "RACHAEL@", TRAINERTYPE_NORMAL
	db 15
	dw SENTRET
	db -1 ; end

	next_list_item ; BEAUTY (11)
	db "ANGELICA@", TRAINERTYPE_NORMAL
	db 15
	dw SENTRET
	db -1 ; end

	next_list_item ; BEAUTY (12)
	db "KENDRA@", TRAINERTYPE_NORMAL
	db 15
	dw SENTRET
	db -1 ; end

	next_list_item ; BEAUTY (13)
	db "VERONICA@", TRAINERTYPE_NORMAL
	db 15
	dw SKITTY
	db -1 ; end

	next_list_item ; BEAUTY (14)
	db "JULIA@", TRAINERTYPE_NORMAL
	db 32
	dw KECLEON
	db 32
	dw EXEGGCUTE
	db 35
	dw PARASECT
	db -1 ; end

	next_list_item ; BEAUTY (15)
	db "THERESA@", TRAINERTYPE_NORMAL
	db 15
	dw AZURILL
	db -1 ; end

	next_list_item ; BEAUTY (16)
	db "VALERIE@", TRAINERTYPE_MOVES
	db 17
	dw HOPPIP
	dw SYNTHESIS, TAIL_WHIP, TACKLE, POISONPOWDER
	db 17
	dw SWABLU
	dw DISARMING_VOICE, MIST, FURY_ATTACK, ROUND_M
	db -1 ; end

	next_list_item ; BEAUTY (17)
	db "OLIVIA@", TRAINERTYPE_NORMAL
	db 19
	dw CASTFORM
	db -1 ; end

	end_list_items

PokemaniacGroup:
	next_list_item ; POKEMANIAC (1)
	db "LARRY@", TRAINERTYPE_NORMAL
	db 10
	dw SLOWPOKE
	db -1 ; end

	next_list_item ; POKEMANIAC (2)
	db "ANDREW@", TRAINERTYPE_NORMAL
	db 24
	dw MAROWAK
	db 24
	dw TRAPINCH
	db -1 ; end

	next_list_item ; POKEMANIAC (3)
	db "CALVIN@", TRAINERTYPE_NORMAL
	db 26
	dw KECLEON
	db -1 ; end

	next_list_item ; POKEMANIAC (4)
	db "SHANE@", TRAINERTYPE_NORMAL
	db 16
	dw NIDORINA
	db 16
	dw BARBOACH
	db -1 ; end

	next_list_item ; POKEMANIAC (5)
	db "BEN@", TRAINERTYPE_NORMAL
	db 19
	dw SLOWBRO
	db -1 ; end

	next_list_item ; POKEMANIAC (6)
	db "BRENT@", TRAINERTYPE_NORMAL
	db 19
	dw LICKITUNG
	db -1 ; end

	next_list_item ; POKEMANIAC (7)
	db "RON@", TRAINERTYPE_NORMAL
	db 19
	dw TRAPINCH
	db -1 ; end

	next_list_item ; POKEMANIAC (8)
	db "ETHAN@", TRAINERTYPE_NORMAL
	db 31
	dw TRAPINCH
	db 31
	dw RHYDON
	db -1 ; end

	next_list_item ; POKEMANIAC (9)
	db "BRENT@", TRAINERTYPE_NORMAL
	db 25
	dw KANGASKHAN
	db -1 ; end

	next_list_item ; POKEMANIAC (10)
	db "BRENT@", TRAINERTYPE_MOVES
	db 36
	dw VIGOROTH
	dw ENDURE, SLASH, THROAT_CHOP, COUNTER
	db -1 ; end

	next_list_item ; POKEMANIAC (11)
	db "ISSAC@", TRAINERTYPE_MOVES
	db 12
	dw SPINDA
	dw TACKLE, COPYCAT, TEETER_DANCE, NO_MOVE
	db -1 ; end

	next_list_item ; POKEMANIAC (12)
	db "DONALD@", TRAINERTYPE_NORMAL
	db 10
	dw SLOWPOKE
	db 10
	dw BALTOY
	db -1 ; end

	next_list_item ; POKEMANIAC (13)
	db "ZACH@", TRAINERTYPE_NORMAL
	db 27
	dw TRAPINCH
	db -1 ; end

	next_list_item ; POKEMANIAC (14)
	db "BRENT@", TRAINERTYPE_MOVES
	db 41
	dw CHANSEY
	dw DOUBLE_EDGE, LIGHT_SCREEN, TAKE_DOWN, HEAL_PULSE
	db -1 ; end

	next_list_item ; POKEMANIAC (15)
	db "MILLER@", TRAINERTYPE_NORMAL
	db 17
	dw NUMEL
	db 17
	dw NIDOQUEEN
	db -1 ; end

	end_list_items

GruntMGroup:
	next_list_item ; GRUNTM (1)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 14
	dw GULPIN
	db -1 ; end

	next_list_item ; GRUNTM (2)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 7
	dw WHISMUR
	db 9
	dw ZUBAT
	db 9
	dw ZUBAT
	db -1 ; end

	next_list_item ; GRUNTM (3)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 24
	dw RATICATE
	db 24
	dw LINOONE
	db -1 ; end

	next_list_item ; GRUNTM (4)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 23
	dw GRIMER
	db 23
	dw GULPIN
	db 25
	dw MUK
	db -1 ; end

	next_list_item ; GRUNTM (5)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 21
	dw WHISMUR
	db 21
	dw ZIGZAGOON
	db 23
	dw RATTATA
	db 23
	dw RATTATA
	db 23
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (6)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 26
	dw ZUBAT
	db 26
	dw GULPIN
	db -1 ; end

	next_list_item ; GRUNTM (7)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 23
	dw KOFFING
	db 23
	dw GRIMER
	db 23
	dw ZUBAT
	db 23
	dw SKITTY
	db -1 ; end

	next_list_item ; GRUNTM (8)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 26
	dw WEEZING
	db -1 ; end

	next_list_item ; GRUNTM (9)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 24
	dw LINOONE
	db 26
	dw KOFFING
	db -1 ; end

	next_list_item ; GRUNTM (10)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 22
	dw GULPIN
	db 24
	dw GOLBAT
	db 22
	dw GRIMER
	db -1 ; end

	next_list_item ; GRUNTM (11)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 23
	dw ROSELIA
	db 23
	dw KOFFING
	db 25
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (12)
	db "EXECUTIVE@", TRAINERTYPE_NORMAL
	db 33
	dw HOUNDOUR
	db -1 ; end

	next_list_item ; GRUNTM (13)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 27
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (14)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 24
	dw RATICATE
	db 24
	dw SEVIPER
	db -1 ; end

	next_list_item ; GRUNTM (15)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 26
	dw GRIMER
	db 23
	dw DUSTOX
	db -1 ; end

	next_list_item ; GRUNTM (16)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 16
	dw WHISMUR
	db 16
	dw RATTATA
	db 16
	dw RATTATA
	db 16
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (17)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 18
	dw DUSTOX
	db -1 ; end

	next_list_item ; GRUNTM (18)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 17
	dw ZIGZAGOON
	db 17
	dw ZUBAT
	db 17
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (19)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 18
	dw DUSTOX
	db 18
	dw VENONAT
	db -1 ; end

	next_list_item ; GRUNTM (20)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 17
	dw SKITTY
	db 19
	dw ZUBAT
	db -1 ; end

	next_list_item ; GRUNTM (21)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 16
	dw ROSELIA
	db 17
	dw GRIMER
	db 18
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (22)
	db "EXECUTIVE@", TRAINERTYPE_NORMAL
	db 36
	dw GOLBAT
	db -1 ; end

	next_list_item ; GRUNTM (23)
	db "EXECUTIVE@", TRAINERTYPE_NORMAL
	db 30
	dw KOFFING
	db -1 ; end

	next_list_item ; GRUNTM (24)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 25
	dw ROSELIA
	db 25
	dw KOFFING
	db -1 ; end

	next_list_item ; GRUNTM (25)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 24
	dw KOFFING
	db 24
	dw SEVIPER
	db -1 ; end

	next_list_item ; GRUNTM (26)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 15
	dw RATTATA
	db 15
	dw WHISMUR
	db -1 ; end

	next_list_item ; GRUNTM (27)
	db "EXECUTIVE@", TRAINERTYPE_NORMAL
	db 22
	dw ZUBAT
	db -1 ; end

	next_list_item ; GRUNTM (28)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 19
	dw ZANGOOSE
	db -1 ; end

	next_list_item ; GRUNTM (29)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 9
	dw ZIGZAGOON
	db 9
	dw RATTATA
	db -1 ; end

	next_list_item ; GRUNTM (30)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 25
	dw SEVIPER
	db 25
	dw GOLBAT
	db 30
	dw ARBOK
	db -1 ; end

	next_list_item ; GRUNTM (31)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 30
	dw GOLBAT
	db -1 ; end

	end_list_items

GentlemanGroup:
	next_list_item ; GENTLEMAN (1)
	db "PRESTON@", TRAINERTYPE_NORMAL
	db 18
	dw NUMEL
	db 18
	dw GROWLITHE
	db -1 ; end

	next_list_item ; GENTLEMAN (2)
	db "EDWARD@", TRAINERTYPE_NORMAL
	db 33
	dw DELCATTY
	db -1 ; end

	next_list_item ; GENTLEMAN (3)
	db "GREGORY@", TRAINERTYPE_NORMAL
	db 37
	dw PIKACHU
	db 33
	dw MANECTRIC
	db -1 ; end

	next_list_item ; GENTLEMAN (4)
	db "VIRGIL@", TRAINERTYPE_NORMAL
	db 20
	dw PONYTA
	db -1 ; end

	next_list_item ; GENTLEMAN (5)
	db "ALFRED@", TRAINERTYPE_NORMAL
	db 20
	dw LINOONE
	db -1 ; end

	end_list_items

SkierGroup:
	next_list_item ; SKIER (1)
	db "ROXANNE@", TRAINERTYPE_NORMAL
	db 28
	dw JYNX
	db -1 ; end

	next_list_item ; SKIER (2)
	db "CLARISSA@", TRAINERTYPE_NORMAL
	db 28
	dw DEWGONG
	db -1 ; end

	end_list_items

TeacherGroup:
	next_list_item ; TEACHER (1)
	db "COLETTE@", TRAINERTYPE_NORMAL
	db 36
	dw MAWILE
	db -1 ; end

	next_list_item ; TEACHER (2)
	db "HILLARY@", TRAINERTYPE_NORMAL
	db 32
	dw ZANGOOSE
	db 36
	dw CUBONE
	db -1 ; end

	next_list_item ; TEACHER (3)
	db "SHIRLEY@", TRAINERTYPE_NORMAL
	db 35
	dw JIGGLYPUFF
	db -1 ; end

	end_list_items

SabrinaGroup:
	next_list_item ; SABRINA (1)
	db "SABRINA@", TRAINERTYPE_ITEM_MOVES
	db 46
	dw ESPEON
	db GOLD_BERRY
	dw PSYCHIC_M, DAZZLING_GLEAM, POWER_GEM, MORNING_SUN
	db 46
	dw GARDEVOIR
	db LEFTOVERS
	dw PSYCHIC_M, DAZZLING_GLEAM, SHADOW_BALL, CALM_MIND
	db 48
	dw ALAKAZAM
	db TWISTEDSPOON
	dw PSYCHIC_M, DAZZLING_GLEAM, SHADOW_BALL, RECOVER
	db -1 ; end

	end_list_items

BugCatcherGroup:
	next_list_item ; BUG_CATCHER (1)
	db "DON@", TRAINERTYPE_NORMAL
	db 3
	dw CATERPIE
	db 3
	dw SURSKIT
	db -1 ; end

	next_list_item ; BUG_CATCHER (2)
	db "ROB@", TRAINERTYPE_NORMAL
	db 32
	dw DUSTOX
	db 32
	dw BUTTERFREE
	db -1 ; end

	next_list_item ; BUG_CATCHER (3)
	db "ED@", TRAINERTYPE_NORMAL
	db 30
	dw DUSTOX
	db 30
	dw BEEDRILL
	db 30
	dw BEEDRILL
	db -1 ; end

	next_list_item ; BUG_CATCHER (4)
	db "WADE@", TRAINERTYPE_NORMAL
	db 2
	dw CATERPIE
	db 2
	dw CATERPIE
	db 3
	dw WEEDLE
	db 2
	dw ANORITH
	db -1 ; end

	next_list_item ; BUG_CATCHER (5)
	db "BENNY@", TRAINERTYPE_NORMAL
	db 7
	dw WURMPLE
	db 9
	dw KAKUNA
	db 12
	dw BEEDRILL
	db -1 ; end

	next_list_item ; BUG_CATCHER (6)
	db "AL@", TRAINERTYPE_NORMAL
	db 12
	dw DUSTOX
	db 12
	dw WEEDLE
	db -1 ; end

	next_list_item ; BUG_CATCHER (7)
	db "JOSH@", TRAINERTYPE_NORMAL
	db 13
	dw PARAS
	db -1 ; end

	next_list_item ; BUG_CATCHER (8)
	db "ARNIE@", TRAINERTYPE_NORMAL
	db 15
	dw DUSTOX
	db -1 ; end

	next_list_item ; BUG_CATCHER (9)
	db "KEN@", TRAINERTYPE_NORMAL
	db 30
	dw DUSTOX
	db 32
	dw PINSIR
	db -1 ; end

	next_list_item ; BUG_CATCHER (10)
	db "WADE@", TRAINERTYPE_NORMAL
	db 9
	dw CASCOON
	db 9
	dw METAPOD
	db 10
	dw KAKUNA
	db 9
	dw METAPOD
	db -1 ; end

	next_list_item ; BUG_CATCHER (11)
	db "WADE@", TRAINERTYPE_NORMAL
	db 14
	dw BUTTERFREE
	db 14
	dw DUSTOX
	db 15
	dw BEEDRILL
	db 14
	dw BUTTERFREE
	db -1 ; end

	next_list_item ; BUG_CATCHER (12)
	db "DOUG@", TRAINERTYPE_NORMAL
	db 34
	dw DUSTOX
	db -1 ; end

	next_list_item ; BUG_CATCHER (13)
	db "ARNIE@", TRAINERTYPE_NORMAL
	db 19
	dw VENONAT
	db -1 ; end

	next_list_item ; BUG_CATCHER (14)
	db "ARNIE@", TRAINERTYPE_MOVES
	db 28
	dw DUSTOX
	dw VENOSHOCK, PSYBEAM, LEECH_LIFE, LIGHT_SCREEN
	db -1 ; end

	next_list_item ; BUG_CATCHER (15)
	db "WADE@", TRAINERTYPE_MOVES
	db 24
	dw BUTTERFREE
	dw CONFUSION, POISONPOWDER, SUPERSONIC, WHIRLWIND
	db 24
	dw BUTTERFREE
	dw CONFUSION, STUN_SPORE, SUPERSONIC, WHIRLWIND
	db 25
	dw BEEDRILL
	dw FURY_ATTACK, FOCUS_ENERGY, VENOSHOCK, BUG_BITE
	db 24
	dw DUSTOX
	dw POISONPOWDER, MOONLIGHT, VENOSHOCK, PSYBEAM
	db -1 ; end

	next_list_item ; BUG_CATCHER (16)
	db "WADE@", TRAINERTYPE_MOVES
	db 30
	dw BUTTERFREE
	dw CONFUSION, POISONPOWDER, SUPERSONIC, GUST
	db 30
	dw DUSTOX
	dw PSYBEAM, LEECH_LIFE, LIGHT_SCREEN, WHIRLWIND
	db 32
	dw BEEDRILL
	dw FURY_ATTACK, VENOSHOCK, ASSURANCE, DOUBLE_TEAM
	db 34
	dw BUTTERFREE
	dw PSYBEAM, SLEEP_POWDER, GUST, WHIRLWIND
	db -1 ; end

	next_list_item ; BUG_CATCHER (17)
	db "ARNIE@", TRAINERTYPE_MOVES
	db 36
	dw VENOMOTH
	dw BUG_BUZZ, SUPERSONIC, PSYBEAM, LEECH_LIFE
	db -1 ; end

	next_list_item ; BUG_CATCHER (18)
	db "ARNIE@", TRAINERTYPE_MOVES
	db 40
	dw DUSTOX
	dw TOXIC, BUG_BUZZ, PROTECT, QUIVER_DANCE
	db -1 ; end

	next_list_item ; BUG_CATCHER (19)
	db "WAYNE@", TRAINERTYPE_NORMAL
	db 8
	dw ANORITH
	db 10
	dw PARAS
	db -1 ; end

	end_list_items

FisherGroup:
	next_list_item ; FISHER (1)
	db "JUSTIN@", TRAINERTYPE_NORMAL
	db 5
	dw MAGIKARP
	db 5
	dw MUDKIP
	db 15
	dw MAGIKARP
	db 5
	dw MAGIKARP
	db -1 ; end

	next_list_item ; FISHER (2)
	db "RALPH@", TRAINERTYPE_NORMAL
	db 10
	dw GOLDEEN
	db -1 ; end

	next_list_item ; FISHER (3)
	db "ARNOLD@", TRAINERTYPE_NORMAL
	db 34
	dw CRAWDAUNT
	db -1 ; end

	next_list_item ; FISHER (4)
	db "KYLE@", TRAINERTYPE_NORMAL
	db 28
	dw RELICANTH
	db 31
	dw POLIWHIRL
	db 31
	dw SEAKING
	db -1 ; end

	next_list_item ; FISHER (5)
	db "HENRY@", TRAINERTYPE_NORMAL
	db 8
	dw POLIWAG
	db 8
	dw CARVANHA
	db -1 ; end

	next_list_item ; FISHER (6)
	db "MARVIN@", TRAINERTYPE_NORMAL
	db 10
	dw MAGIKARP
	db 10
	dw WINGULL
	db 15
	dw MAGIKARP
	db 15
	dw GYARADOS
	db -1 ; end

	next_list_item ; FISHER (7)
	db "TULLY@", TRAINERTYPE_NORMAL
	db 18
	dw QWILFISH
	db -1 ; end

	next_list_item ; FISHER (8)
	db "ANDRE@", TRAINERTYPE_NORMAL
	db 27
	dw GYARADOS
	db -1 ; end

	next_list_item ; FISHER (9)
	db "RAYMOND@", TRAINERTYPE_NORMAL
	db 22
	dw MAGIKARP
	db 22
	dw MAGIKARP
	db 22
	dw SPHEAL
	db 22
	dw MAGIKARP
	db -1 ; end

	next_list_item ; FISHER (10)
	db "WILTON@", TRAINERTYPE_NORMAL
	db 23
	dw SPHEAL
	db 23
	dw GOLDEEN
	db 25
	dw SEAKING
	db -1 ; end

	next_list_item ; FISHER (11)
	db "EDGAR@", TRAINERTYPE_MOVES
	db 25
	dw WAILMER
	dw MIST, WATER_PULSE, HEAVY_SLAM, BRINE
	db 25
	dw REMORAID
	dw LOCK_ON, PSYBEAM, AURORA_BEAM, BUBBLEBEAM
	db -1 ; end

	next_list_item ; FISHER (12)
	db "JONAH@", TRAINERTYPE_NORMAL
	db 25
	dw WINGULL
	db 29
	dw OCTILLERY
	db 25
	dw REMORAID
	db 29
	dw CLOYSTER
	db -1 ; end

	next_list_item ; FISHER (13)
	db "MARTIN@", TRAINERTYPE_NORMAL
	db 32
	dw BARBOACH
	db 32
	dw REMORAID
	db -1 ; end

	next_list_item ; FISHER (14)
	db "STEPHEN@", TRAINERTYPE_NORMAL
	db 25
	dw BARBOACH
	db 25
	dw MAGIKARP
	db 31
	dw QWILFISH
	db 31
	dw TENTACRUEL
	db -1 ; end

	next_list_item ; FISHER (15)
	db "BARNEY@", TRAINERTYPE_NORMAL
	db 30
	dw SHARPEDO
	db 30
	dw GYARADOS
	db 30
	dw GYARADOS
	db -1 ; end

	next_list_item ; FISHER (16)
	db "RALPH@", TRAINERTYPE_NORMAL
	db 17
	dw GOLDEEN
	db -1 ; end

	next_list_item ; FISHER (17)
	db "RALPH@", TRAINERTYPE_NORMAL
	db 17
	dw RELICANTH
	db 19
	dw GOLDEEN
	db -1 ; end

	next_list_item ; FISHER (18)
	db "TULLY@", TRAINERTYPE_NORMAL
	db 23
	dw QWILFISH
	db -1 ; end

	next_list_item ; FISHER (19)
	db "TULLY@", TRAINERTYPE_NORMAL
	db 32
	dw CLAMPERL
	db 32
	dw GOLDEEN
	db 32
	dw QWILFISH
	db -1 ; end

	next_list_item ; FISHER (20)
	db "WILTON@", TRAINERTYPE_NORMAL
	db 29
	dw FEEBAS
	db 29
	dw GOLDEEN
	db 32
	dw SEAKING
	db -1 ; end

	next_list_item ; FISHER (21)
	db "SCOTT@", TRAINERTYPE_NORMAL
	db 30
	dw RELICANTH
	db 30
	dw QWILFISH
	db 34
	dw SEAKING
	db -1 ; end

	next_list_item ; FISHER (22)
	db "WILTON@", TRAINERTYPE_MOVES
	db 34
	dw SEALEO
	dw REST, SNORE, BRINE, AURORA_BEAM
	db 34
	dw SEAKING
	dw SUPERSONIC, WATERFALL, FLAIL, HORN_ATTACK
	db 38
	dw REMORAID
	dw PSYBEAM, AURORA_BEAM, BUBBLEBEAM, HYPER_BEAM
	db -1 ; end

	next_list_item ; FISHER (23)
	db "RALPH@", TRAINERTYPE_NORMAL
	db 30
	dw RELICANTH
	db 32
	dw GOLDEEN
	db -1 ; end

	next_list_item ; FISHER (24)
	db "RALPH@", TRAINERTYPE_MOVES
	db 35
	dw LUVDISC
	dw DRAINING_KISS, FLAIL, SWEET_KISS, TAKE_DOWN
	db 39
	dw SEAKING
	dw ENDURE, FLAIL, HORN_ATTACK, WATERFALL
	db -1 ; end

	next_list_item ; FISHER (25)
	db "TULLY@", TRAINERTYPE_MOVES
	db 34
	dw LUVDISC
	dw DRAINING_KISS, FLAIL, SWEET_KISS, TAKE_DOWN
	db 34
	dw SEAKING
	dw SUPERSONIC, RAIN_DANCE, WATERFALL, HORN_ATTACK
	db 37
	dw QWILFISH
	dw POISON_JAB, SURF, PIN_MISSILE, TAKE_DOWN
	db -1 ; end

	end_list_items

SwimmerMGroup:
	next_list_item ; SWIMMERM (1)
	db "HAROLD@", TRAINERTYPE_NORMAL
	db 32
	dw REMORAID
	db 30
	dw SPHEAL
	db -1 ; end

	next_list_item ; SWIMMERM (2)
	db "SIMON@", TRAINERTYPE_NORMAL
	db 20
	dw SURSKIT
	db 20
	dw TENTACOOL
	db -1 ; end

	next_list_item ; SWIMMERM (3)
	db "RANDALL@", TRAINERTYPE_NORMAL
	db 18
	dw SURSKIT
	db 20
	dw WARTORTLE
	db 18
	dw SHELLDER
	db -1 ; end

	next_list_item ; SWIMMERM (4)
	db "CHARLIE@", TRAINERTYPE_NORMAL
	db 21
	dw SHELLDER
	db 19
	dw CORPHISH
	db 19
	dw TENTACRUEL
	db -1 ; end

	next_list_item ; SWIMMERM (5)
	db "GEORGE@", TRAINERTYPE_NORMAL
	db 16
	dw CORPHISH
	db 17
	dw TENTACOOL
	db 16
	dw CLAMPERL
	db 19
	dw STARYU
	db 17
	dw TENTACOOL
	db 19
	dw REMORAID
	db -1 ; end

	next_list_item ; SWIMMERM (6)
	db "BERKE@", TRAINERTYPE_NORMAL
	db 23
	dw QWILFISH
	db -1 ; end

	next_list_item ; SWIMMERM (7)
	db "KIRK@", TRAINERTYPE_NORMAL
	db 20
	dw WINGULL
	db 20
	dw GYARADOS
	db -1 ; end

	next_list_item ; SWIMMERM (8)
	db "MATHEW@", TRAINERTYPE_NORMAL
	db 23
	dw KRABBY
	db -1 ; end

	next_list_item ; SWIMMERM (9)
	db "HAL@", TRAINERTYPE_NORMAL
	db 24
	dw SURSKIT
	db 25
	dw DEWGONG
	db 24
	dw SEEL
	db -1 ; end

	next_list_item ; SWIMMERM (10)
	db "PATON@", TRAINERTYPE_NORMAL
	db 26
	dw MARSHTOMP
	db 26
	dw PILOSWINE
	db -1 ; end

	next_list_item ; SWIMMERM (11)
	db "DARYL@", TRAINERTYPE_NORMAL
	db 24
	dw SHELLDER
	db 25
	dw CLOYSTER
	db 24
	dw CORPHISH
	db -1 ; end

	next_list_item ; SWIMMERM (12)
	db "WALTER@", TRAINERTYPE_NORMAL
	db 15
	dw HORSEA
	db 15
	dw LOTAD
	db 20
	dw SEADRA
	db -1 ; end

	next_list_item ; SWIMMERM (13)
	db "TONY@", TRAINERTYPE_NORMAL
	db 13
	dw LOTAD
	db 18
	dw STARMIE
	db 16
	dw HORSEA
	db -1 ; end

	next_list_item ; SWIMMERM (14)
	db "JEROME@", TRAINERTYPE_NORMAL
	db 26
	dw CLAMPERL
	db 28
	dw TENTACOOL
	db 30
	dw TENTACRUEL
	db 28
	dw GOLDEEN
	db -1 ; end

	next_list_item ; SWIMMERM (15)
	db "TUCKER@", TRAINERTYPE_NORMAL
	db 30
	dw CLAMPERL
	db 34
	dw CLOYSTER
	db -1 ; end

	next_list_item ; SWIMMERM (16)
	db "RICK@", TRAINERTYPE_NORMAL
	db 13
	dw MUDKIP
	db 18
	dw STARMIE
	db 16
	dw HORSEA
	db -1 ; end

	next_list_item ; SWIMMERM (17)
	db "CAMERON@", TRAINERTYPE_NORMAL
	db 34
	dw MARILL
	db -1 ; end

	next_list_item ; SWIMMERM (18)
	db "SETH@", TRAINERTYPE_NORMAL
	db 29
	dw QUAGSIRE
	db 29
	dw LUVDISC
	db 32
	dw QUAGSIRE
	db -1 ; end

	next_list_item ; SWIMMERM (19)
	db "JAMES@", TRAINERTYPE_NORMAL
	db 13
	dw MUDKIP
	db 18
	dw STARMIE
	db 16
	dw HORSEA
	db -1 ; end

	next_list_item ; SWIMMERM (20)
	db "LEWIS@", TRAINERTYPE_NORMAL
	db 13
	dw LUVDISC
	db 18
	dw STARMIE
	db 16
	dw HORSEA
	db -1 ; end

	next_list_item ; SWIMMERM (21)
	db "PARKER@", TRAINERTYPE_NORMAL
	db 32
	dw SEALEO
	db 32
	dw HORSEA
	db 35
	dw SEADRA
	db -1 ; end

	end_list_items

SwimmerFGroup:
	next_list_item ; SWIMMERF (1)
	db "ELAINE@", TRAINERTYPE_NORMAL
	db 21
	dw STARYU
	db -1 ; end

	next_list_item ; SWIMMERF (2)
	db "PAULA@", TRAINERTYPE_NORMAL
	db 19
	dw STARYU
	db 19
	dw CLAMPERL
	db -1 ; end

	next_list_item ; SWIMMERF (3)
	db "KAYLEE@", TRAINERTYPE_NORMAL
	db 18
	dw CLAMPERL
	db 20
	dw GOLDEEN
	db 20
	dw SEAKING
	db -1 ; end

	next_list_item ; SWIMMERF (4)
	db "SUSIE@", TRAINERTYPE_MOVES
	db 20
	dw SURSKIT
	dw QUICK_ATTACK, SWEET_SCENT, SOAK, BUBBLEBEAM
	db 22
	dw GOLDEEN
	dw PECK, TAIL_WHIP, SUPERSONIC, HORN_ATTACK
	db -1 ; end

	next_list_item ; SWIMMERF (5)
	db "DENISE@", TRAINERTYPE_NORMAL
	db 22
	dw SEEL
	db -1 ; end

	next_list_item ; SWIMMERF (6)
	db "KARA@", TRAINERTYPE_NORMAL
	db 20
	dw STARYU
	db 20
	dw RELICANTH
	db -1 ; end

	next_list_item ; SWIMMERF (7)
	db "WENDY@", TRAINERTYPE_MOVES
	db 21
	dw WINGULL
	dw QUICK_ATTACK, SUPERSONIC, WING_ATTACK, WATER_PULSE
	db 21
	dw HORSEA
	dw DRAGONBREATH, SMOKESCREEN, LEER, WATER_GUN
	db -1 ; end

	next_list_item ; SWIMMERF (8)
	db "LISA@", TRAINERTYPE_NORMAL
	db 28
	dw JYNX
	db -1 ; end

	next_list_item ; SWIMMERF (9)
	db "JILL@", TRAINERTYPE_NORMAL
	db 28
	dw SPHEAL
	db -1 ; end

	next_list_item ; SWIMMERF (10)
	db "MARY@", TRAINERTYPE_NORMAL
	db 20
	dw SEAKING
	db -1 ; end

	next_list_item ; SWIMMERF (11)
	db "KATIE@", TRAINERTYPE_NORMAL
	db 33
	dw DEWGONG
	db -1 ; end

	next_list_item ; SWIMMERF (12)
	db "DAWN@", TRAINERTYPE_NORMAL
	db 34
	dw SEALEO
	db -1 ; end

	next_list_item ; SWIMMERF (13)
	db "TARA@", TRAINERTYPE_NORMAL
	db 20
	dw SEAKING
	db -1 ; end

	next_list_item ; SWIMMERF (14)
	db "NICOLE@", TRAINERTYPE_NORMAL
	db 29
	dw MARSHTOMP
	db 29
	dw MARILL
	db 32
	dw LAPRAS
	db -1 ; end

	next_list_item ; SWIMMERF (15)
	db "LORI@", TRAINERTYPE_NORMAL
	db 32
	dw SEALEO
	db 32
	dw STARMIE
	db -1 ; end

	next_list_item ; SWIMMERF (16)
	db "JODY@", TRAINERTYPE_NORMAL
	db 20
	dw RELICANTH
	db -1 ; end

	next_list_item ; SWIMMERF (17)
	db "NIKKI@", TRAINERTYPE_NORMAL
	db 28
	dw CORPHISH
	db 28
	dw SEEL
	db 28
	dw SEEL
	db 28
	dw DEWGONG
	db -1 ; end

	next_list_item ; SWIMMERF (18)
	db "DIANA@", TRAINERTYPE_NORMAL
	db 37
	dw GOLDUCK
	db -1 ; end

	next_list_item ; SWIMMERF (19)
	db "BRIANA@", TRAINERTYPE_NORMAL
	db 35
	dw PELIPPER
	db 35
	dw SEAKING
	db -1 ; end

	end_list_items

SailorGroup:
	next_list_item ; SAILOR (1)
	db "EUGENE@", TRAINERTYPE_NORMAL
	db 17
	dw POLIWHIRL
	db 17
	dw COMBUSKEN
	db 19
	dw KRABBY
	db -1 ; end

	next_list_item ; SAILOR (2)
	db "HUEY@", TRAINERTYPE_NORMAL
	db 18
	dw POLIWAG
	db 18
	dw LOMBRE
	db -1 ; end

	next_list_item ; SAILOR (3)
	db "TERRELL@", TRAINERTYPE_NORMAL
	db 20
	dw POLIWHIRL
	db -1 ; end

	next_list_item ; SAILOR (4)
	db "KENT@", TRAINERTYPE_MOVES
	db 18
	dw CARVANHA
	dw POISON_FANG, FOCUS_ENERGY, SCARY_FACE, BITE
	db 20
	dw KRABBY
	dw BUBBLEBEAM, LEER, MUD_SHOT, HARDEN
	db -1 ; end

	next_list_item ; SAILOR (5)
	db "ERNEST@", TRAINERTYPE_NORMAL
	db 18
	dw MAKUHITA
	db 18
	dw MACHOP
	db 18
	dw POLIWHIRL
	db -1 ; end

	next_list_item ; SAILOR (6)
	db "JEFF@", TRAINERTYPE_NORMAL
	db 32
	dw RATICATE
	db 32
	dw HARIYAMA
	db -1 ; end

	next_list_item ; SAILOR (7)
	db "GARRETT@", TRAINERTYPE_NORMAL
	db 34
	dw KINGLER
	db -1 ; end

	next_list_item ; SAILOR (8)
	db "KENNETH@", TRAINERTYPE_NORMAL
	db 28
	dw MACHOP
	db 28
	dw MEDITITE
	db 28
	dw POLIWRATH
	db 28
	dw MACHOP
	db -1 ; end

	next_list_item ; SAILOR (9)
	db "STANLY@", TRAINERTYPE_NORMAL
	db 31
	dw MACHOP
	db 33
	dw MACHOKE
	db 26
	dw WAILMER
	db -1 ; end

	next_list_item ; SAILOR (10)
	db "HARRY@", TRAINERTYPE_NORMAL
	db 19
	dw WOOPER
	db -1 ; end

	next_list_item ; SAILOR (11)
	db "HUEY@", TRAINERTYPE_NORMAL
	db 28
	dw POLIWHIRL
	db 28
	dw MARSHTOMP
	db -1 ; end

	next_list_item ; SAILOR (12)
	db "HUEY@", TRAINERTYPE_NORMAL
	db 34
	dw POLIWHIRL
	db 34
	dw HARIYAMA
	db -1 ; end

	next_list_item ; SAILOR (13)
	db "HUEY@", TRAINERTYPE_MOVES
	db 38
	dw POLITOED
	dw WHIRLPOOL, RAIN_DANCE, BODY_SLAM, PERISH_SONG
	db 38
	dw BLAZIKEN
	dw SLASH, BOUNCE, FOCUS_ENERGY, BLAZE_KICK
	db -1 ; end

	end_list_items

SuperNerdGroup:
	next_list_item ; SUPER_NERD (1)
	db "STAN@", TRAINERTYPE_NORMAL
	db 20
	dw BELDUM
	db -1 ; end

	next_list_item ; SUPER_NERD (2)
	db "ERIC@", TRAINERTYPE_NORMAL
	db 11
	dw ARON
	db 11
	dw GRIMER
	db -1 ; end

	next_list_item ; SUPER_NERD (3)
	db "GREGG@", TRAINERTYPE_NORMAL
	db 20
	dw BELDUM
	db 20
	dw MAGNEMITE
	db 20
	dw MAGNEMITE
	db -1 ; end

	next_list_item ; SUPER_NERD (4)
	db "JAY@", TRAINERTYPE_NORMAL
	db 22
	dw ELECTRIKE
	db 22
	dw KOFFING
	db -1 ; end

	next_list_item ; SUPER_NERD (5)
	db "DAVE@", TRAINERTYPE_NORMAL
	db 24
	dw DITTO
	db -1 ; end

	next_list_item ; SUPER_NERD (6)
	db "SAM@", TRAINERTYPE_NORMAL
	db 34
	dw GRIMER
	db 34
	dw MANECTRIC
	db -1 ; end

	next_list_item ; SUPER_NERD (7)
	db "TOM@", TRAINERTYPE_NORMAL
	db 32
	dw MAGNEMITE
	db 32
	dw MAWILE
	db 32
	dw MAGNEMITE
	db -1 ; end

	next_list_item ; SUPER_NERD (8)
	db "PAT@", TRAINERTYPE_NORMAL
	db 36
	dw PORYGON
	db -1 ; end

	next_list_item ; SUPER_NERD (9)
	db "SHAWN@", TRAINERTYPE_NORMAL
	db 31
	dw MAGNEMITE
	db 33
	dw MUK
	db 31
	dw METANG
	db -1 ; end

	next_list_item ; SUPER_NERD (10)
	db "TERU@", TRAINERTYPE_NORMAL
	db 7
	dw ELECTRIKE
	db 11
	dw VOLTORB
	db 7
	dw MAGNEMITE
	db 9
	dw MAGNEMITE
	db -1 ; end

	next_list_item ; SUPER_NERD (11)
	db "RUSS@", TRAINERTYPE_NORMAL
	db 27
	dw ELECTRIKE
	db 27
	dw MAGNEMITE
	db 27
	dw MAGNEMITE
	db -1 ; end

	next_list_item ; SUPER_NERD (12)
	db "NORTON@", TRAINERTYPE_MOVES
	db 30
	dw PORYGON
	dw CONVERSION, CONVERSION2, AGILITY, PSYBEAM
	db -1 ; end

	next_list_item ; SUPER_NERD (13)
	db "HUGH@", TRAINERTYPE_MOVES
	db 39
	dw METANG
	dw TAKE_DOWN, PSYCHIC_M, CONFUSION, METAL_CLAW
	db -1 ; end

	next_list_item ; SUPER_NERD (14)
	db "MARKUS@", TRAINERTYPE_MOVES
	db 19
	dw BELDUM
	dw TACKLE, NO_MOVE, NO_MOVE, NO_MOVE
	db -1 ; end

	end_list_items

Rival2Group:
	next_list_item ; RIVAL2 (1)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 41
	dw ROSELIA
	db GOLD_BERRY
	dw SOLARBEAM, SLUDGE_BOMB, SHADOW_BALL, SYNTHESIS
	db 42
	dw GOLBAT
	db GOLD_BERRY
	dw SLUDGE_BOMB, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db 41
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 43
	dw GENGAR
	db GOLD_BERRY
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 43
	dw ALAKAZAM
	db LEFTOVERS
	dw PSYCHIC_M, SHADOW_BALL, GRASS_KNOT, RECOVER
	db 45
	dw MEGANIUM
	db MIRACLE_SEED
	dw SOLARBEAM, EARTHQUAKE, HYPER_BEAM, SYNTHESIS
	db -1 ; end

	next_list_item ; RIVAL2 (2)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 41
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_JAB, EARTHQUAKE, CRUNCH, TOXIC
	db 42
	dw GOLBAT
	db GOLD_BERRY
	dw SLUDGE_BOMB, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db 41
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 43
	dw GENGAR
	db GOLD_BERRY
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 43
	dw ALAKAZAM
	db LEFTOVERS
	dw PSYCHIC_M, SHADOW_BALL, GRASS_KNOT, RECOVER
	db 45
	dw TYPHLOSION
	db CHARCOAL
	dw ERUPTION, SHADOW_BALL, DOUBLE_EDGE, TOXIC
	db -1 ; end

	next_list_item ; RIVAL2 (3)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 41
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_JAB, EARTHQUAKE, CRUNCH, TOXIC
	db 42
	dw GOLBAT
	db GOLD_BERRY
	dw SLUDGE_BOMB, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db 41
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 43
	dw GENGAR
	db GOLD_BERRY
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 43
	dw ALAKAZAM
	db LEFTOVERS
	dw PSYCHIC_M, SHADOW_BALL, GRASS_KNOT, RECOVER
	db 45
	dw FERALIGATR
	db MYSTIC_WATER
	dw AQUA_TAIL, SUPERPOWER, EARTHQUAKE, TOXIC
	db -1 ; end

	next_list_item ; RIVAL2 (4)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 45
	dw ROSELIA
	db GOLD_BERRY
	dw SOLARBEAM, SLUDGE_BOMB, DAZZLING_GLEAM, SYNTHESIS
	db 48
	dw CROBAT
	db LEFTOVERS
	dw CROSS_POISON, WING_ATTACK, CRUNCH, TOXIC
	db 45
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 46
	dw GENGAR
	db GOLD_BERRY
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 46
	dw ALAKAZAM
	db GOLD_BERRY
	dw PSYCHIC_M, FOCUS_BLAST, DAZZLING_GLEAM, RECOVER
	db 50
	dw MEGANIUM
	db MIRACLE_SEED
	dw SOLARBEAM, EARTHQUAKE, HYPER_BEAM, SYNTHESIS
	db -1 ; end

	next_list_item ; RIVAL2 (5)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 45
	dw ROSELIA
	db GOLD_BERRY
	dw SOLARBEAM, SLUDGE_BOMB, DAZZLING_GLEAM, SYNTHESIS
	db 48
	dw CROBAT
	db LEFTOVERS
	dw CROSS_POISON, WING_ATTACK, CRUNCH, TOXIC
	db 45
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 46
	dw GENGAR
	db GOLD_BERRY
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 46
	dw ALAKAZAM
	db GOLD_BERRY
	dw PSYCHIC_M, FOCUS_BLAST, DAZZLING_GLEAM, RECOVER
	db 50
	dw TYPHLOSION
	db CHARCOAL
	dw ERUPTION, FOCUS_BLAST, SHADOW_BALL, TOXIC
	db -1 ; end

	next_list_item ; RIVAL2 (6)
	db "?@", TRAINERTYPE_ITEM_MOVES
	db 45
	dw ROSELIA
	db GOLD_BERRY
	dw SOLARBEAM, SLUDGE_BOMB, DAZZLING_GLEAM, SYNTHESIS
	db 48
	dw CROBAT
	db LEFTOVERS
	dw CROSS_POISON, WING_ATTACK, CRUNCH, TOXIC
	db 45
	dw SWALOT
	db GOLD_BERRY
	dw GUNK_SHOT, EARTHQUAKE, BODY_SLAM, SWALLOW
	db 46
	dw GENGAR
	db GOLD_BERRY
	dw SHADOW_BALL, SLUDGE_BOMB, PSYCHIC_M, TOXIC
	db 46
	dw ALAKAZAM
	db GOLD_BERRY
	dw PSYCHIC_M, FOCUS_BLAST, DAZZLING_GLEAM, RECOVER
	db 50
	dw FERALIGATR
	db MYSTIC_WATER
	dw AQUA_TAIL, SUPERPOWER, EARTHQUAKE, TOXIC
	db -1 ; end

	end_list_items

GuitaristGroup:
	next_list_item ; GUITARIST (1)
	db "CLYDE@", TRAINERTYPE_NORMAL
	db 34
	dw ELECTABUZZ
	db -1 ; end

	next_list_item ; GUITARIST (2)
	db "VINCENT@", TRAINERTYPE_NORMAL
	db 27
	dw ELECTRIKE
	db 33
	dw VOLTORB
	db 32
	dw MAGNEMITE
	db 32
	dw MAGNEMITE
	db -1 ; end

	end_list_items

HikerGroup:
	next_list_item ; HIKER (1)
	db "ANTHONY@", TRAINERTYPE_NORMAL
	db 16
	dw NUMEL
	db 18
	dw MACHAMP
	db -1 ; end

	next_list_item ; HIKER (2)
	db "RUSSELL@", TRAINERTYPE_NORMAL
	db 4
	dw NINCADA
	db 6
	dw GEODUDE
	db 8
	dw GEODUDE
	db -1 ; end

	next_list_item ; HIKER (3)
	db "PHILLIP@", TRAINERTYPE_NORMAL
	db 23
	dw BALTOY
	db 23
	dw GEODUDE
	db 23
	dw GRAVELER
	db -1 ; end

	next_list_item ; HIKER (4)
	db "LEONARD@", TRAINERTYPE_NORMAL
	db 23
	dw BALTOY
	db 25
	dw MACHOP
	db -1 ; end

	next_list_item ; HIKER (5)
	db "ANTHONY@", TRAINERTYPE_NORMAL
	db 11
	dw GEODUDE
	db 11
	dw BALTOY
	db -1 ; end

	next_list_item ; HIKER (6)
	db "BENJAMIN@", TRAINERTYPE_NORMAL
	db 14
	dw DIGLETT
	db 14
	dw NINCADA
	db 16
	dw DUGTRIO
	db -1 ; end

	next_list_item ; HIKER (7)
	db "ERIK@", TRAINERTYPE_NORMAL
	db 24
	dw NUMEL
	db 27
	dw GRAVELER
	db 27
	dw MACHOP
	db -1 ; end

	next_list_item ; HIKER (8)
	db "MICHAEL@", TRAINERTYPE_NORMAL
	db 25
	dw GEODUDE
	db 25
	dw NOSEPASS
	db 25
	dw GOLEM
	db -1 ; end

	next_list_item ; HIKER (9)
	db "PARRY@", TRAINERTYPE_NORMAL
	db 35
	dw ONIX
	db 33
	dw CAMERUPT
	db -1 ; end

	next_list_item ; HIKER (10)
	db "TIMOTHY@", TRAINERTYPE_MOVES
	db 27
	dw BALTOY
	dw ANCIENTPOWER, IMPRISON, COSMIC_POWER, EXTRASENSORY
	db 27
	dw DUGTRIO
	dw TRI_ATTACK, DIG, SAND_ATTACK, SLASH
	db -1 ; end

	next_list_item ; HIKER (11)
	db "BAILEY@", TRAINERTYPE_NORMAL
	db 13
	dw ANORITH
	db 13
	dw GEODUDE
	db 13
	dw GEODUDE
	db 13
	dw GEODUDE
	db 13
	dw NINCADA
	db -1 ; end

	next_list_item ; HIKER (12)
	db "ANTHONY@", TRAINERTYPE_NORMAL
	db 25
	dw NOSEPASS
	db 27
	dw GRAVELER
	db 29
	dw MACHOKE
	db -1 ; end

	next_list_item ; HIKER (13)
	db "TIM@", TRAINERTYPE_NORMAL
	db 31
	dw GRAVELER
	db 31
	dw NOSEPASS
	db 31
	dw GRAVELER
	db -1 ; end

	next_list_item ; HIKER (14)
	db "NOLAND@", TRAINERTYPE_NORMAL
	db 31
	dw WHISCASH
	db 33
	dw GOLEM
	db -1 ; end

	next_list_item ; HIKER (15)
	db "SIDNEY@", TRAINERTYPE_NORMAL
	db 34
	dw DUGTRIO
	db 32
	dw NOSEPASS
	db -1 ; end

	next_list_item ; HIKER (16)
	db "KENNY@", TRAINERTYPE_NORMAL
	db 27
	dw MARSHTOMP
	db 29
	dw GRAVELER
	db 31
	dw GOLEM
	db 29
	dw GRAVELER
	db -1 ; end

	next_list_item ; HIKER (17)
	db "JIM@", TRAINERTYPE_NORMAL
	db 35
	dw MACHAMP
	db -1 ; end

	next_list_item ; HIKER (18)
	db "DANIEL@", TRAINERTYPE_NORMAL
	db 11
	dw ONIX
	db -1 ; end

	next_list_item ; HIKER (19)
	db "PARRY@", TRAINERTYPE_MOVES
	db 35
	dw PILOSWINE
	dw EARTHQUAKE, BLIZZARD, REST, TAKE_DOWN
	db 35
	dw CAMERUPT
	dw EARTH_POWER, CURSE, TAKE_DOWN, ROCK_SLIDE
	db 38
	dw STEELIX
	dw DIG, IRON_TAIL, SANDSTORM, SLAM
	db -1 ; end

	next_list_item ; HIKER (20)
	db "PARRY@", TRAINERTYPE_NORMAL
	db 29
	dw ONIX
	db -1 ; end

	next_list_item ; HIKER (21)
	db "ANTHONY@", TRAINERTYPE_NORMAL
	db 30
	dw GRAVELER
	db 30
	dw SOLROCK
	db 32
	dw MACHOKE
	db -1 ; end

	next_list_item ; HIKER (22)
	db "ANTHONY@", TRAINERTYPE_MOVES
	db 34
	dw GRAVELER
	dw EARTHQUAKE, SELFDESTRUCT, DEFENSE_CURL, ROLLOUT
	db 36
	dw GOLEM
	dw EXPLOSION, SELFDESTRUCT, DEFENSE_CURL, ROLLOUT
	db 34
	dw CAMERUPT
	dw EARTH_POWER, CURSE, TAKE_DOWN, ROCK_SLIDE
	db -1 ; end

	end_list_items

BikerGroup:
	next_list_item ; BIKER (1)
	db "BENNY@", TRAINERTYPE_NORMAL
	db 20
	dw GULPIN
	db 20
	dw KOFFING
	db 20
	dw KOFFING
	db -1 ; end

	next_list_item ; BIKER (2)
	db "KAZU@", TRAINERTYPE_NORMAL
	db 20
	dw GULPIN
	db 20
	dw KOFFING
	db 20
	dw KOFFING
	db -1 ; end

	next_list_item ; BIKER (3)
	db "DWAYNE@", TRAINERTYPE_NORMAL
	db 27
	dw GULPIN
	db 28
	dw KOFFING
	db 29
	dw KOFFING
	db 30
	dw KOFFING
	db -1 ; end

	next_list_item ; BIKER (4)
	db "HARRIS@", TRAINERTYPE_NORMAL
	db 34
	dw FLAREON
	db -1 ; end

	next_list_item ; BIKER (5)
	db "ZEKE@", TRAINERTYPE_NORMAL
	db 32
	dw ROSELIA
	db 32
	dw KOFFING
	db -1 ; end

	next_list_item ; BIKER (6)
	db "CHARLES@", TRAINERTYPE_NORMAL
	db 30
	dw KOFFING
	db 30
	dw CHARMELEON
	db 30
	dw SEVIPER
	db -1 ; end

	next_list_item ; BIKER (7)
	db "RILEY@", TRAINERTYPE_NORMAL
	db 34
	dw SEVIPER
	db -1 ; end

	next_list_item ; BIKER (8)
	db "JOEL@", TRAINERTYPE_NORMAL
	db 32
	dw MAGMAR
	db 32
	dw TORKOAL
	db -1 ; end

	next_list_item ; BIKER (9)
	db "GLENN@", TRAINERTYPE_NORMAL
	db 28
	dw GULPIN
	db 30
	dw MAGMAR
	db 32
	dw WEEZING
	db -1 ; end

	end_list_items

BlaineGroup:
	next_list_item ; BLAINE (1)
	db "BLAINE@", TRAINERTYPE_ITEM_MOVES
	db 45
	dw MAGCARGO
	db GOLD_BERRY
	dw FIRE_BLAST, POWER_GEM, EARTH_POWER, RECOVER
	db 45
	dw CAMERUPT
	db LEFTOVERS
	dw ERUPTION, EARTH_POWER, FLASH_CANNON, TOXIC
	db 50
	dw RAPIDASH
	db CHARCOAL
	dw FIRE_BLAST, MEGAHORN, BODY_SLAM, SWORDS_DANCE
	db -1 ; end

	end_list_items

BurglarGroup:
	next_list_item ; BURGLAR (1)
	db "DUNCAN@", TRAINERTYPE_NORMAL
	db 23
	dw KOFFING
	db 25
	dw MAGMAR
	db 23
	dw SEVIPER
	db -1 ; end

	next_list_item ; BURGLAR (2)
	db "EDDIE@", TRAINERTYPE_MOVES
	db 26
	dw GROWLITHE
	dw ROAR, EMBER, LEER, TAKE_DOWN
	db 24
	dw GULPIN
	dw SLUDGE, AMNESIA, ACID_SPRAY, ENCORE
	db -1 ; end

	next_list_item ; BURGLAR (3)
	db "COREY@", TRAINERTYPE_NORMAL
	db 25
	dw KOFFING
	db 28
	dw MAGMAR
	db 25
	dw GULPIN
	db 30
	dw KOFFING
	db -1 ; end

	next_list_item ; BURGLAR (4)
	db "SID@", TRAINERTYPE_NORMAL
	db 7
	dw RATTATA
	db 8
	dw ZUBAT
	db -1 ; end

	next_list_item ; BURGLAR (5)
	db "SLY@", TRAINERTYPE_NORMAL
	db 21
	dw KOFFING
	db 22
	dw MURKROW
	db 21
	dw GRIMER
	db -1 ; end

	next_list_item ; BURGLAR (6)
	db "VIC@", TRAINERTYPE_NORMAL
	db 35
	dw WEEZING
	db 36
	dw HOUNDOUR
	db 37
	dw SNEASEL
	db -1 ; end

	next_list_item ; BURGLAR (7)
	db "MAX@", TRAINERTYPE_NORMAL
	db 50
	dw MUK_ALOLA
	db 52
	dw HONCHKROW
	db 51
	dw WEEZING_GALAR
	db 52
	dw WEAVILE
	db -1 ; end

	end_list_items

FirebreatherGroup:
	next_list_item ; FIREBREATHER (1)
	db "OTIS@", TRAINERTYPE_NORMAL
	db 29
	dw TORKOAL
	db 32
	dw WEEZING
	db 29
	dw MAGMAR
	db -1 ; end

	next_list_item ; FIREBREATHER (2)
	db "DICK@", TRAINERTYPE_NORMAL
	db 17
	dw CHARMELEON
	db -1 ; end

	next_list_item ; FIREBREATHER (3)
	db "NED@", TRAINERTYPE_NORMAL
	db 15
	dw KOFFING
	db 16
	dw GROWLITHE
	db 15
	dw GULPIN
	db -1 ; end

	next_list_item ; FIREBREATHER (4)
	db "BURT@", TRAINERTYPE_NORMAL
	db 32
	dw KOFFING
	db 32
	dw COMBUSKEN
	db -1 ; end

	next_list_item ; FIREBREATHER (5)
	db "BILL@", TRAINERTYPE_NORMAL
	db 6
	dw KOFFING
	db 6
	dw GULPIN
	db -1 ; end

	next_list_item ; FIREBREATHER (6)
	db "WALT@", TRAINERTYPE_NORMAL
	db 11
	dw TORKOAL
	db 13
	dw MAGMAR
	db -1 ; end

	next_list_item ; FIREBREATHER (7)
	db "RAY@", TRAINERTYPE_NORMAL
	db 9
	dw TORCHIC
	db -1 ; end

	next_list_item ; FIREBREATHER (8)
	db "LYLE@", TRAINERTYPE_NORMAL
	db 28
	dw KOFFING
	db 31
	dw FLAREON
	db 28
	dw ROSELIA
	db -1 ; end

	end_list_items

JugglerGroup:
	next_list_item ; JUGGLER (1)
	db "IRWIN@", TRAINERTYPE_NORMAL
	db 2
	dw MINUN
	db 6
	dw VOLTORB
	db 10
	dw VOLTORB
	db 14
	dw VOLTORB
	db -1 ; end

	next_list_item ; JUGGLER (2)
	db "FRITZ@", TRAINERTYPE_NORMAL
	db 29
	dw MR__MIME
	db 29
	dw MAGMAR
	db 29
	dw MANECTRIC
	db -1 ; end

	next_list_item ; JUGGLER (3)
	db "HORTON@", TRAINERTYPE_NORMAL
	db 33
	dw PLUSLE
	db 33
	dw ELECTRODE
	db 33
	dw ELECTRODE
	db 33
	dw ELECTRODE
	db -1 ; end

	next_list_item ; JUGGLER (4)
	db "IRWIN@", TRAINERTYPE_NORMAL
	db 6
	dw PLUSLE
	db 10
	dw VOLTORB
	db 14
	dw VOLTORB
	db 18
	dw VOLTORB
	db -1 ; end

	next_list_item ; JUGGLER (5)
	db "IRWIN@", TRAINERTYPE_NORMAL
	db 18
	dw PLUSLE
	db 22
	dw VOLTORB
	db 26
	dw VOLTORB
	db 30
	dw ELECTRODE
	db -1 ; end

	next_list_item ; JUGGLER (6)
	db "IRWIN@", TRAINERTYPE_NORMAL
	db 18
	dw MINUN
	db 22
	dw VOLTORB
	db 26
	dw VOLTORB
	db 30
	dw ELECTRODE
	db -1 ; end

	end_list_items

BlackbeltGroup:
	next_list_item ; BLACKBELT_T (1)
	db "KENJI@", TRAINERTYPE_NORMAL
	db 27
	dw ONIX
	db 30
	dw HITMONLEE
	db 27
	dw MEDITITE
	db 32
	dw MACHOKE
	db -1 ; end

	next_list_item ; BLACKBELT_T (2)
	db "YOSHI@", TRAINERTYPE_MOVES
	db 27
	dw HARIYAMA
	dw WHIRLWIND, KNOCK_OFF, BULK_UP, BELLY_DRUM
	db -1 ; end

	next_list_item ; BLACKBELT_T (3)
	db "KENJI@", TRAINERTYPE_MOVES
	db 33
	dw MEDITITE
	dw ZEN_HEADBUTT, HI_JUMP_KICK, PSYCH_UP, ACUPRESSURE
	db 38
	dw MACHAMP
	dw DUAL_CHOP, SCARY_FACE, THUNDERPUNCH, VITAL_THROW
	db 33
	dw STEELIX
	dw EARTHQUAKE, ROCK_THROW, IRON_TAIL, SANDSTORM
	db 36
	dw HITMONLEE
	dw ENDURE, HI_JUMP_KICK, MUD_SLAP, SWIFT
	db -1 ; end

	next_list_item ; BLACKBELT_T (4)
	db "LAO@", TRAINERTYPE_MOVES
	db 27
	dw HITMONCHAN
	dw DRAIN_PUNCH, THUNDERPUNCH, ICE_PUNCH, FIRE_PUNCH
	db -1 ; end

	next_list_item ; BLACKBELT_T (5)
	db "NOB@", TRAINERTYPE_MOVES
	db 25
	dw MACHOP
	dw LEER, FOCUS_ENERGY, VITAL_THROW, KNOCK_OFF
	db 25
	dw HARIYAMA
	dw FORCE_PALM, WHIRLWIND, KNOCK_OFF, BULK_UP
	db -1 ; end

	next_list_item ; BLACKBELT_T (6)
	db "KIYO@", TRAINERTYPE_NORMAL
	db 34
	dw HITMONLEE
	db 34
	dw COMBUSKEN
	db -1 ; end

	next_list_item ; BLACKBELT_T (7)
	db "LUNG@", TRAINERTYPE_NORMAL
	db 23
	dw MAKUHITA
	db 23
	dw MANKEY
	db 25
	dw PRIMEAPE
	db -1 ; end

	next_list_item ; BLACKBELT_T (8)
	db "KENJI@", TRAINERTYPE_NORMAL
	db 28
	dw COMBUSKEN
	db -1 ; end

	next_list_item ; BLACKBELT_T (9)
	db "WAI@", TRAINERTYPE_NORMAL
	db 30
	dw MEDITITE
	db 32
	dw MACHOKE
	db 34
	dw MACHOKE
	db -1 ; end

	end_list_items

ExecutiveMGroup:
	next_list_item ; EXECUTIVEM (1)
	db "EXECUTIVE@", TRAINERTYPE_ITEM_MOVES
	db 33
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_JAB, FACADE, KNOCK_OFF, TOXIC
	db 33
	dw KOFFING
	db LEFTOVERS
	dw SLUDGE_BOMB, FACADE, ASSURANCE, TOXIC
	db 35
	dw HOUNDOOM
	db CHARCOAL
	dw SNARL, INCINERATE, SHADOW_BALL, NASTY_PLOT
	db -1 ; end

	next_list_item ; EXECUTIVEM (2)
	db "EXECUTIVE@", TRAINERTYPE_ITEM_MOVES
	db 36
	dw GOLBAT
	db SHARP_BEAK
	dw POISON_FANG, WING_ATTACK, ZEN_HEADBUTT, TOXIC
	db -1 ; end

	next_list_item ; EXECUTIVEM (3)
	db "EXECUTIVE@", TRAINERTYPE_ITEM_MOVES
	db 30
	dw ROSELIA
	db GOLD_BERRY
	dw GIGA_DRAIN, VENOSHOCK, WEATHER_BALL, STUN_SPORE
	db 30
	dw KOFFING
	db GOLD_BERRY
	dw SLUDGE, ASSURANCE, SELFDESTRUCT, VENOSHOCK
	db 30
	dw SEVIPER
	db GOLD_BERRY
	dw POISON_FANG, KNOCK_OFF, SKITTER_SMACK, GLARE
	db 32
	dw WEEZING
	db POISON_BARB
	dw SLUDGE_BOMB, ASSURANCE, SELFDESTRUCT, SLUDGE
	db 30
	dw KOFFING
	db GOLD_BERRY
	dw SLUDGE, ASSURANCE, SELFDESTRUCT, VENOSHOCK
	db 30
	dw KOFFING
	db LEFTOVERS
	dw SLUDGE, ASSURANCE, SELFDESTRUCT, VENOSHOCK
	db -1 ; end

	next_list_item ; EXECUTIVEM (4)
	db "EXECUTIVE@", TRAINERTYPE_ITEM_MOVES
	db 22
	dw ROSELIA
	db BERRY
	dw MAGICAL_LEAF, POISON_STING, WEATHER_BALL, STUN_SPORE
	db 24
	dw RATICATE
	db PINK_BOW
	dw TAKE_DOWN, CRUNCH, CHARGE_BEAM, SWORDS_DANCE
	db 22
	dw KOFFING
	db BERRY
	dw SLUDGE, ASSURANCE, TACKLE, CLEAR_SMOG
	db -1 ; end

	end_list_items

PsychicGroup:
	next_list_item ; PSYCHIC_T (1)
	db "NATHAN@", TRAINERTYPE_NORMAL
	db 26
	dw SOLROCK
	db -1 ; end

	next_list_item ; PSYCHIC_T (2)
	db "FRANKLIN@", TRAINERTYPE_NORMAL
	db 37
	dw KADABRA
	db -1 ; end

	next_list_item ; PSYCHIC_T (3)
	db "HERMAN@", TRAINERTYPE_NORMAL
	db 30
	dw SPOINK
	db 30
	dw EXEGGCUTE
	db 30
	dw EXEGGUTOR
	db -1 ; end

	next_list_item ; PSYCHIC_T (4)
	db "FIDEL@", TRAINERTYPE_NORMAL
	db 34
	dw GRUMPIG
	db -1 ; end

	next_list_item ; PSYCHIC_T (5)
	db "GREG@", TRAINERTYPE_MOVES
	db 17
	dw DROWZEE
	dw HYPNOSIS, DISABLE, HEADBUTT, CONFUSION
	db -1 ; end

	next_list_item ; PSYCHIC_T (6)
	db "NORMAN@", TRAINERTYPE_MOVES
	db 17
	dw WYNAUT
	dw CHARM, SAFEGUARD, ENCORE, MIRROR_COAT
	db 20
	dw SLOWPOKE
	dw CURSE, BODY_SLAM, WATER_GUN, CONFUSION
	db -1 ; end

	next_list_item ; PSYCHIC_T (7)
	db "MARK@", TRAINERTYPE_MOVES
	db 13
	dw SPOINK
	dw SPLASH, CONFUSION, GROWL, NO_MOVE
	db 13
	dw ABRA
	dw TELEPORT, NO_MOVE, NO_MOVE, NO_MOVE
	db 15
	dw KADABRA
	dw TELEPORT, KINESIS, CONFUSION, PSYBEAM
	db -1 ; end

	next_list_item ; PSYCHIC_T (8)
	db "PHIL@", TRAINERTYPE_MOVES
	db 24
	dw SPOINK
	dw GROWL, PSYBEAM, PSYCH_UP, CONFUSE_RAY
	db 26
	dw KADABRA
	dw DISABLE, PSYBEAM, RECOVER, FUTURE_SIGHT
	db -1 ; end

	next_list_item ; PSYCHIC_T (9)
	db "RICHARD@", TRAINERTYPE_NORMAL
	db 36
	dw ESPEON
	db -1 ; end

	next_list_item ; PSYCHIC_T (10)
	db "GILBERT@", TRAINERTYPE_NORMAL
	db 30
	dw METANG
	db 30
	dw EXEGGCUTE
	db 34
	dw GIRAFARIG
	db -1 ; end

	next_list_item ; PSYCHIC_T (11)
	db "JARED@", TRAINERTYPE_NORMAL
	db 32
	dw MR__MIME
	db 32
	dw SPOINK
	db 35
	dw EXEGGCUTE
	db -1 ; end

	next_list_item ; PSYCHIC_T (12)
	db "RODNEY@", TRAINERTYPE_NORMAL
	db 29
	dw LUNATONE
	db 33
	dw HYPNO
	db -1 ; end

	end_list_items

PicnickerGroup:
	next_list_item ; PICNICKER (1)
	db "LIZ@", TRAINERTYPE_NORMAL
	db 9
	dw ROSELIA
	db -1 ; end

	next_list_item ; PICNICKER (2)
	db "GINA@", TRAINERTYPE_NORMAL
	db 9
	dw HOPPIP
	db 9
	dw ROSELIA
	db 12
	dw BULBASAUR
	db -1 ; end

	next_list_item ; PICNICKER (3)
	db "BROOKE@", TRAINERTYPE_MOVES
	db 16
	dw PIKACHU
	dw THUNDERSHOCK, GROWL, QUICK_ATTACK, DOUBLE_TEAM
	db -1 ; end

	next_list_item ; PICNICKER (4)
	db "KIM@", TRAINERTYPE_NORMAL
	db 15
	dw VULPIX
	db -1 ; end

	next_list_item ; PICNICKER (5)
	db "CINDY@", TRAINERTYPE_NORMAL
	db 36
	dw ROSELIA
	db -1 ; end

	next_list_item ; PICNICKER (6)
	db "HOPE@", TRAINERTYPE_NORMAL
	db 34
	dw FLAAFFY
	db -1 ; end

	next_list_item ; PICNICKER (7)
	db "SHARON@", TRAINERTYPE_NORMAL
	db 31
	dw ROSELIA
	db 33
	dw RAPIDASH
	db -1 ; end

	next_list_item ; PICNICKER (8)
	db "DEBRA@", TRAINERTYPE_NORMAL
	db 33
	dw SEAKING
	db -1 ; end

	next_list_item ; PICNICKER (9)
	db "GINA@", TRAINERTYPE_NORMAL
	db 14
	dw HOPPIP
	db 14
	dw ROSELIA
	db 17
	dw IVYSAUR
	db -1 ; end

	next_list_item ; PICNICKER (10)
	db "ERIN@", TRAINERTYPE_NORMAL
	db 16
	dw ROSELIA
	db 16
	dw PONYTA
	db -1 ; end

	next_list_item ; PICNICKER (11)
	db "LIZ@", TRAINERTYPE_NORMAL
	db 15
	dw ROSELIA
	db 15
	dw NIDORINA
	db -1 ; end

	next_list_item ; PICNICKER (12)
	db "LIZ@", TRAINERTYPE_NORMAL
	db 19
	dw WEEPINBELL
	db 19
	dw ROSELIA
	db 21
	dw NIDOQUEEN
	db -1 ; end

	next_list_item ; PICNICKER (13)
	db "HEIDI@", TRAINERTYPE_NORMAL
	db 32
	dw SKIPLOOM
	db 32
	dw ROSELIA
	db -1 ; end

	next_list_item ; PICNICKER (14)
	db "EDNA@", TRAINERTYPE_NORMAL
	db 30
	dw ROSELIA
	db 34
	dw RAICHU
	db -1 ; end

	next_list_item ; PICNICKER (15)
	db "GINA@", TRAINERTYPE_NORMAL
	db 26
	dw ROSELIA
	db 26
	dw SKIPLOOM
	db 29
	dw IVYSAUR
	db -1 ; end

	next_list_item ; PICNICKER (16)
	db "TIFFANY@", TRAINERTYPE_MOVES
	db 31
	dw ROSELIA
	dw MAGICAL_LEAF, TOXIC_SPIKES, SWEET_SCENT, GIGA_DRAIN
	db -1 ; end

	next_list_item ; PICNICKER (17)
	db "TIFFANY@", TRAINERTYPE_MOVES
	db 37
	dw CLEFAIRY
	dw ENCORE, METEOR_MASH, MOONLIGHT, METRONOME
	db -1 ; end

	next_list_item ; PICNICKER (18)
	db "ERIN@", TRAINERTYPE_NORMAL
	db 32
	dw ROSELIA
	db 32
	dw PONYTA
	db -1 ; end

	next_list_item ; PICNICKER (19)
	db "TANYA@", TRAINERTYPE_NORMAL
	db 37
	dw EXEGGUTOR
	db -1 ; end

	next_list_item ; PICNICKER (20)
	db "TIFFANY@", TRAINERTYPE_MOVES
	db 20
	dw CLEFAIRY
	dw ENCORE, SING, DISARMING_VOICE, METRONOME
	db -1 ; end

	next_list_item ; PICNICKER (21)
	db "ERIN@", TRAINERTYPE_MOVES
	db 36
	dw PONYTA
	dw AGILITY, STOMP, FIRE_SPIN, SUNNY_DAY
	db 34
	dw ROSELIA
	dw MAGICAL_LEAF, TOXIC_SPIKES, SWEET_SCENT, GIGA_DRAIN
	db 36
	dw PONYTA
	dw AGILITY, STOMP, FIRE_SPIN, SUNNY_DAY
	db -1 ; end

	next_list_item ; PICNICKER (22)
	db "LIZ@", TRAINERTYPE_NORMAL
	db 24
	dw ROSELIA
	db 26
	dw NIDORINO
	db 26
	dw NIDOQUEEN
	db -1 ; end

	next_list_item ; PICNICKER (23)
	db "LIZ@", TRAINERTYPE_MOVES
	db 30
	dw ROSELIA
	dw MAGICAL_LEAF, TOXIC_SPIKES, SWEET_SCENT, GIGA_DRAIN
	db 32
	dw NIDOKING
	dw EARTHQUAKE, DOUBLE_KICK, POISON_STING, IRON_TAIL
	db 32
	dw NIDOQUEEN
	dw EARTHQUAKE, DOUBLE_KICK, TAIL_WHIP, BODY_SLAM
	db -1 ; end

	next_list_item ; PICNICKER (24)
	db "GINA@", TRAINERTYPE_NORMAL
	db 30
	dw ROSELIA
	db 30
	dw SKIPLOOM
	db 32
	dw IVYSAUR
	db -1 ; end

	next_list_item ; PICNICKER (25)
	db "GINA@", TRAINERTYPE_MOVES
	db 33
	dw JUMPLUFF
	dw STUN_SPORE, SUNNY_DAY, LEECH_SEED, COTTON_SPORE
	db 33
	dw ROSELIA
	dw MAGICAL_LEAF, TOXIC_SPIKES, SWEET_SCENT, GIGA_DRAIN
	db 38
	dw VENUSAUR
	dw SOLARBEAM, RAZOR_LEAF, POWER_WHIP, PETAL_BLIZZARD
	db -1 ; end

	next_list_item ; PICNICKER (26)
	db "TIFFANY@", TRAINERTYPE_MOVES
	db 43
	dw ROSELIA
	dw SWEET_SCENT, GIGA_DRAIN, SYNTHESIS, TOXIC
	db -1 ; end

	end_list_items

CamperGroup:
	next_list_item ; CAMPER (1)
	db "ROLAND@", TRAINERTYPE_NORMAL
	db 9
	dw NIDORAN_M
	db -1 ; end

	next_list_item ; CAMPER (2)
	db "TODD@", TRAINERTYPE_NORMAL
	db 14
	dw PSYDUCK
	db -1 ; end

	next_list_item ; CAMPER (3)
	db "IVAN@", TRAINERTYPE_NORMAL
	db 10
	dw DIGLETT
	db 10
	dw NINCADA
	db 14
	dw DIGLETT
	db -1 ; end

	next_list_item ; CAMPER (4)
	db "ELLIOT@", TRAINERTYPE_NORMAL
	db 13
	dw BALTOY
	db 15
	dw MARILL
	db -1 ; end

	next_list_item ; CAMPER (5)
	db "BARRY@", TRAINERTYPE_NORMAL
	db 36
	dw SWAMPERT
	db -1 ; end

	next_list_item ; CAMPER (6)
	db "LLOYD@", TRAINERTYPE_NORMAL
	db 34
	dw CAMERUPT
	db -1 ; end

	next_list_item ; CAMPER (7)
	db "DEAN@", TRAINERTYPE_NORMAL
	db 33
	dw GOLDUCK
	db 31
	dw WHISCASH
	db -1 ; end

	next_list_item ; CAMPER (8)
	db "SID@", TRAINERTYPE_NORMAL
	db 32
	dw DUGTRIO
	db 29
	dw PRIMEAPE
	db 29
	dw RELICANTH
	db -1 ; end

	next_list_item ; CAMPER (9)
	db "HARVEY@", TRAINERTYPE_NORMAL
	db 15
	dw NIDORINO
	db -1 ; end

	next_list_item ; CAMPER (10)
	db "DALE@", TRAINERTYPE_NORMAL
	db 15
	dw LUNATONE
	db -1 ; end

	next_list_item ; CAMPER (11)
	db "TED@", TRAINERTYPE_NORMAL
	db 17
	dw MANKEY
	db -1 ; end

	next_list_item ; CAMPER (12)
	db "TODD@", TRAINERTYPE_NORMAL
	db 17
	dw GEODUDE
	db 17
	dw SOLROCK
	db 23
	dw PSYDUCK
	db -1 ; end

	next_list_item ; CAMPER (13)
	db "TODD@", TRAINERTYPE_NORMAL
	db 23
	dw SOLROCK
	db 23
	dw GEODUDE
	db 26
	dw PSYDUCK
	db -1 ; end

	next_list_item ; CAMPER (14)
	db "THOMAS@", TRAINERTYPE_NORMAL
	db 33
	dw LAIRON
	db 36
	dw GRAVELER
	db 40
	dw GOLBAT
	db 42
	dw GOLDUCK
	db -1 ; end

	next_list_item ; CAMPER (15)
	db "LEROY@", TRAINERTYPE_NORMAL
	db 33
	dw LUNATONE
	db 36
	dw GRAVELER
	db 40
	dw GOLBAT
	db 42
	dw GOLDUCK
	db -1 ; end

	next_list_item ; CAMPER (16)
	db "DAVID@", TRAINERTYPE_NORMAL
	db 33
	dw LAIRON
	db 36
	dw GRAVELER
	db 40
	dw GOLBAT
	db 42
	dw GOLDUCK
	db -1 ; end

	next_list_item ; CAMPER (17)
	db "JOHN@", TRAINERTYPE_NORMAL
	db 33
	dw LAIRON
	db 36
	dw GRAVELER
	db 40
	dw GOLBAT
	db 42
	dw GOLDUCK
	db -1 ; end

	next_list_item ; CAMPER (18)
	db "JERRY@", TRAINERTYPE_NORMAL
	db 37
	dw SANDSLASH
	db -1 ; end

	next_list_item ; CAMPER (19)
	db "SPENCER@", TRAINERTYPE_NORMAL
	db 17
	dw BARBOACH
	db 17
	dw SANDSLASH
	db 19
	dw ZUBAT
	db -1 ; end

	next_list_item ; CAMPER (20)
	db "TODD@", TRAINERTYPE_NORMAL
	db 30
	dw LUNATONE
	db 30
	dw GRAVELER
	db 30
	dw SLUGMA
	db 32
	dw PSYDUCK
	db -1 ; end

	next_list_item ; CAMPER (21)
	db "TODD@", TRAINERTYPE_MOVES
	db 33
	dw GRAVELER
	dw SELFDESTRUCT, ROCK_THROW, STEALTH_ROCK, ROCK_BLAST
	db 33
	dw LAIRON
	dw HEADBUTT, PROTECT, ROCK_SLIDE, IRON_HEAD
	db 36
	dw MAGCARGO
	dw ROCK_THROW, HARDEN, AMNESIA, FLAMETHROWER
	db 34
	dw GOLDUCK
	dw DISABLE, PSYCHIC_M, SURF, PSYCH_UP
	db -1 ; end

	next_list_item ; CAMPER (22)
	db "QUENTIN@", TRAINERTYPE_NORMAL
	db 30
	dw FEAROW
	db 30
	dw PRIMEAPE
	db 30
	dw NOSEPASS
	db -1 ; end

	end_list_items

ExecutiveFGroup:
	next_list_item ; EXECUTIVEF (1)
	db "EXECUTIVE@", TRAINERTYPE_ITEM_MOVES
	db 32
	dw ROSELIA
	db GOLD_BERRY
	dw GIGA_DRAIN, VENOSHOCK, WEATHER_BALL, STUN_SPORE
	db 32
	dw VILEPLUME
	db LEFTOVERS
	dw GIGA_DRAIN, VENOSHOCK, MOONBLAST, MOONLIGHT
	db 32
	dw MURKROW
	db BLACKGLASSES
	dw ASSURANCE, AERIAL_ACE, HEX, CONFUSE_RAY
	db -1 ; end

	next_list_item ; EXECUTIVEF (2)
	db "EXECUTIVE@", TRAINERTYPE_ITEM_MOVES
	db 23
	dw ROSELIA
	db BERRY
	dw MAGICAL_LEAF, POISON_STING, WEATHER_BALL, STUN_SPORE
	db 23
	dw GLOOM
	db BERRY
	dw GIGA_DRAIN, ACID, STUN_SPORE, ACID_SPRAY
	db 25
	dw MURKROW
	db BLACKGLASSES
	dw ASSURANCE, WING_ATTACK, ASTONISH, CONFUSE_RAY
	db -1 ; end

	end_list_items

SageGroup:
	next_list_item ; SAGE (1)
	db "CHOW@", TRAINERTYPE_NORMAL
	db 3
	dw BELLSPROUT
	db 3
	dw BELLSPROUT
	db 3
	dw BELLSPROUT
	db -1 ; end

	next_list_item ; SAGE (2)
	db "NICO@", TRAINERTYPE_NORMAL
	db 3
	dw BELLSPROUT
	db 3
	dw BELLSPROUT
	db 3
	dw BELLSPROUT
	db -1 ; end

	next_list_item ; SAGE (3)
	db "JIN@", TRAINERTYPE_NORMAL
	db 6
	dw BELLSPROUT
	db -1 ; end

	next_list_item ; SAGE (4)
	db "TROY@", TRAINERTYPE_NORMAL
	db 7
	dw BELLSPROUT
	db 7
	dw HOOTHOOT
	db -1 ; end

	next_list_item ; SAGE (5)
	db "JEFFREY@", TRAINERTYPE_NORMAL
	db 22
	dw HAUNTER
	db -1 ; end

	next_list_item ; SAGE (6)
	db "PING@", TRAINERTYPE_NORMAL
	db 16
	dw GASTLY
	db 16
	dw GASTLY
	db 16
	dw GASTLY
	db 16
	dw GASTLY
	db 16
	dw GASTLY
	db -1 ; end

	next_list_item ; SAGE (7)
	db "EDMOND@", TRAINERTYPE_NORMAL
	db 3
	dw BELLSPROUT
	db 3
	dw BELLSPROUT
	db 3
	dw BELLSPROUT
	db -1 ; end

	next_list_item ; SAGE (8)
	db "NEAL@", TRAINERTYPE_NORMAL
	db 6
	dw BELLSPROUT
	db -1 ; end

	next_list_item ; SAGE (9)
	db "LI@", TRAINERTYPE_NORMAL
	db 7
	dw BELLSPROUT
	db 7
	dw BELLSPROUT
	db 10
	dw HOOTHOOT
	db -1 ; end

	next_list_item ; SAGE (10)
	db "GAKU@", TRAINERTYPE_NORMAL
	db 32
	dw NOCTOWL
	db 32
	dw FLAREON
	db -1 ; end

	next_list_item ; SAGE (11)
	db "MASA@", TRAINERTYPE_NORMAL
	db 32
	dw NOCTOWL
	db 32
	dw JOLTEON
	db -1 ; end

	next_list_item ; SAGE (12)
	db "KOJI@", TRAINERTYPE_NORMAL
	db 32
	dw NOCTOWL
	db 32
	dw VAPOREON
	db -1 ; end

	end_list_items

MediumGroup:
	next_list_item ; MEDIUM (1)
	db "MARTHA@", TRAINERTYPE_NORMAL
	db 18
	dw DUSKULL
	db 20
	dw HAUNTER
	db 20
	dw GASTLY
	db -1 ; end

	next_list_item ; MEDIUM (2)
	db "GRACE@", TRAINERTYPE_NORMAL
	db 20
	dw SABLEYE
	db 20
	dw HAUNTER
	db -1 ; end

	next_list_item ; MEDIUM (3)
	db "BETHANY@", TRAINERTYPE_NORMAL
	db 25
	dw SABLEYE
	db -1 ; end

	next_list_item ; MEDIUM (4)
	db "MARGRET@", TRAINERTYPE_NORMAL
	db 25
	dw HAUNTER
	db -1 ; end

	next_list_item ; MEDIUM (5)
	db "ETHEL@", TRAINERTYPE_NORMAL
	db 25
	dw SABLEYE
	db -1 ; end

	next_list_item ; MEDIUM (6)
	db "REBECCA@", TRAINERTYPE_NORMAL
	db 35
	dw DUSKULL
	db 35
	dw HYPNO
	db -1 ; end

	next_list_item ; MEDIUM (7)
	db "DORIS@", TRAINERTYPE_NORMAL
	db 34
	dw SHUPPET
	db 36
	dw SLOWBRO
	db -1 ; end

	end_list_items

BoarderGroup:
	next_list_item ; BOARDER (1)
	db "RONALD@", TRAINERTYPE_NORMAL
	db 24
	dw SEEL
	db 25
	dw DEWGONG
	db 24
	dw SPHEAL
	db -1 ; end

	next_list_item ; BOARDER (2)
	db "BRAD@", TRAINERTYPE_NORMAL
	db 26
	dw SWINUB
	db 26
	dw SPHEAL
	db -1 ; end

	next_list_item ; BOARDER (3)
	db "DOUGLAS@", TRAINERTYPE_NORMAL
	db 24
	dw SPHEAL
	db 25
	dw CLOYSTER
	db 24
	dw SHELLDER
	db -1 ; end

	end_list_items

PokefanMGroup:
	next_list_item ; POKEFANM (1)
	db "WILLIAM@", TRAINERTYPE_ITEM
	db 14
	dw MINUN
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (2)
	db "DEREK@", TRAINERTYPE_ITEM
	db 17
	dw MINUN
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (3)
	db "ROBERT@", TRAINERTYPE_ITEM
	db 33
	dw QUAGSIRE
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (4)
	db "JOSHUA@", TRAINERTYPE_ITEM
	db 23
	dw MINUN
	db BERRY
	db 23
	dw ELECTRIKE
	db BERRY
	db 23
	dw PIKACHU
	db BERRY
	db 23
	dw PIKACHU
	db BERRY
	db 23
	dw PIKACHU
	db BERRY
	db 23
	dw PIKACHU
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (5)
	db "CARTER@", TRAINERTYPE_ITEM
	db 29
	dw PLUSLE
	db BERRY
	db 29
	dw CHARMANDER
	db BERRY
	db 29
	dw SQUIRTLE
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (6)
	db "TREVOR@", TRAINERTYPE_ITEM
	db 33
	dw PSYDUCK
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (7)
	db "BRANDON@", TRAINERTYPE_ITEM
	db 13
	dw ELECTRIKE
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (8)
	db "JEREMY@", TRAINERTYPE_ITEM
	db 28
	dw MEOWTH
	db BERRY
	db 28
	dw MEOWTH
	db BERRY
	db 28
	dw ELECTRIKE
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (9)
	db "COLIN@", TRAINERTYPE_ITEM
	db 32
	dw DELIBIRD
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (10)
	db "DEREK@", TRAINERTYPE_ITEM
	db 19
	dw ELECTRIKE
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (11)
	db "DEREK@", TRAINERTYPE_ITEM
	db 36
	dw PIKACHU
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (12)
	db "ALEX@", TRAINERTYPE_ITEM
	db 29
	dw MANECTRIC
	db BERRY
	db 29
	dw SLOWKING
	db BERRY
	db 29
	dw SEAKING
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (13)
	db "REX@", TRAINERTYPE_ITEM
	db 35
	dw PHANPY
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANM (14)
	db "ALLAN@", TRAINERTYPE_ITEM
	db 35
	dw TEDDIURSA
	db BERRY
	db -1 ; end

	end_list_items

KimonoGirlGroup:
	next_list_item ; KIMONO_GIRL (1)
	db "NAOKO@", TRAINERTYPE_NORMAL
	db 20
	dw SKIPLOOM
	db 20
	dw VULPIX
	db 18
	dw SKIPLOOM
	db -1 ; end

	next_list_item ; KIMONO_GIRL (2)
	db "NAOKO@", TRAINERTYPE_NORMAL
	db 17
	dw FLAREON
	db -1 ; end

	next_list_item ; KIMONO_GIRL (3)
	db "SAYO@", TRAINERTYPE_NORMAL
	db 17
	dw ESPEON
	db -1 ; end

	next_list_item ; KIMONO_GIRL (4)
	db "ZUKI@", TRAINERTYPE_NORMAL
	db 17
	dw UMBREON
	db -1 ; end

	next_list_item ; KIMONO_GIRL (5)
	db "KUNI@", TRAINERTYPE_NORMAL
	db 17
	dw VAPOREON
	db -1 ; end

	next_list_item ; KIMONO_GIRL (6)
	db "MIKI@", TRAINERTYPE_NORMAL
	db 17
	dw JOLTEON
	db -1 ; end

	next_list_item ; KIMONO_GIRL (7)
	db "MOMO@", TRAINERTYPE_MOVES
	db 17
	dw SYLVEON
	dw DISARMING_VOICE, QUICK_ATTACK, BITE, CHARM
	db -1 ; end

	end_list_items

TwinsGroup:
	next_list_item ; TWINS (1)
	db "AMY & MAY@", TRAINERTYPE_NORMAL
	db 10
	dw SPINARAK
	db 10
	dw LEDYBA
	db -1 ; end

	next_list_item ; TWINS (2)
	db "ANN & ANNE@", TRAINERTYPE_MOVES
	db 16
	dw CLEFAIRY
	dw GROWL, ENCORE, DISARMING_VOICE, METRONOME
	db 16
	dw JIGGLYPUFF
	dw SING, DEFENSE_CURL, POUND, DISABLE
	db -1 ; end

	next_list_item ; TWINS (3)
	db "ANN & ANNE@", TRAINERTYPE_MOVES
	db 16
	dw JIGGLYPUFF
	dw SING, DEFENSE_CURL, POUND, DISABLE
	db 16
	dw CLEFAIRY
	dw GROWL, ENCORE, DISARMING_VOICE, METRONOME
	db -1 ; end

	next_list_item ; TWINS (4)
	db "AMY & MAY@", TRAINERTYPE_NORMAL
	db 10
	dw LEDYBA
	db 10
	dw SPINARAK
	db -1 ; end

	next_list_item ; TWINS (5)
	db "JO & ZOE@", TRAINERTYPE_NORMAL
	db 35
	dw VICTREEBEL
	db 35
	dw VILEPLUME
	db -1 ; end

	next_list_item ; TWINS (6)
	db "JO & ZOE@", TRAINERTYPE_NORMAL
	db 35
	dw VILEPLUME
	db 35
	dw VICTREEBEL
	db -1 ; end

	next_list_item ; TWINS (7)
	db "MEG & PEG@", TRAINERTYPE_NORMAL
	db 31
	dw TEDDIURSA
	db 31
	dw PHANPY
	db -1 ; end

	next_list_item ; TWINS (8)
	db "MEG & PEG@", TRAINERTYPE_NORMAL
	db 31
	dw PHANPY
	db 31
	dw TEDDIURSA
	db -1 ; end

	next_list_item ; TWINS (9)
	db "LEA & PIA@", TRAINERTYPE_MOVES
	db 35
	dw DRATINI
	dw THUNDER_WAVE, TWISTER, FLAMETHROWER, DRAGON_RUSH
	db 35
	dw DRATINI
	dw THUNDER_WAVE, TWISTER, ICE_BEAM, DRAGON_RUSH
	db -1 ; end

	next_list_item ; TWINS (10)
	db "LEA & PIA@", TRAINERTYPE_MOVES
	db 38
	dw DRATINI
	dw THUNDER_WAVE, TWISTER, ICE_BEAM, DRAGON_RUSH
	db 38
	dw DRATINI
	dw THUNDER_WAVE, TWISTER, FLAMETHROWER, DRAGON_RUSH
	db -1 ; end

	end_list_items

PokefanFGroup:
	next_list_item ; POKEFANF (1)
	db "BEVERLY@", TRAINERTYPE_ITEM
	db 14
	dw SNUBBULL
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANF (2)
	db "RUTH@", TRAINERTYPE_ITEM
	db 17
	dw PIKACHU
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANF (3)
	db "BEVERLY@", TRAINERTYPE_ITEM
	db 18
	dw SNUBBULL
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANF (4)
	db "BEVERLY@", TRAINERTYPE_ITEM
	db 30
	dw GRANBULL
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANF (5)
	db "GEORGIA@", TRAINERTYPE_ITEM
	db 23
	dw SENTRET
	db BERRY
	db 23
	dw KECLEON
	db BERRY
	db 23
	dw CASTFORM
	db BERRY
	db 28
	dw FURRET
	db BERRY
	db 23
	dw SENTRET
	db BERRY
	db -1 ; end

	next_list_item ; POKEFANF (6)
	db "JAIME@", TRAINERTYPE_ITEM
	db 16
	dw MEOWTH
	db BERRY
	db -1 ; end

	end_list_items

RedGroup:
	next_list_item ; RED (1)
	db "RED@", TRAINERTYPE_ITEM_MOVES
	db 81
	dw PIKACHU
	db MAGNET
	dw WILD_CHARGE, FOCUS_PUNCH, BODY_SLAM, TOXIC
	db 73
	dw ESPEON
	db GOLD_BERRY
	dw PSYCHIC_M, HYPER_VOICE, ALLURING_VOICE, CALM_MIND
	db 75
	dw SNORLAX
	db GOLD_BERRY
	dw LAST_RESORT, FOCUS_PUNCH, EARTHQUAKE, SWALLOW
	db 77
	dw VENUSAUR
	db GOLD_BERRY
	dw LEAF_STORM, SLUDGE_BOMB, EARTH_POWER, SYNTHESIS
	db 77
	dw CHARIZARD
	db GOLD_BERRY
	dw OVERHEAT, HURRICANE, FOCUS_PUNCH, TOXIC
	db 77
	dw BLASTOISE
	db LEFTOVERS
	dw HYDRO_PUMP, ICE_BEAM, FOCUS_PUNCH, TOXIC
	db -1 ; end

	end_list_items

BlueGroup:
	next_list_item ; BLUE (1)
	db "BLUE@", TRAINERTYPE_ITEM_MOVES
	db 56
	dw SALAMENCE
	db GOLD_BERRY
	dw DRAGON_CLAW, AERIAL_ACE, DOUBLE_EDGE, DRAGON_DANCE
	db 54
	dw CHIMECHO
	db GOLD_BERRY
	dw PSYCHIC_M, ENERGY_BALL, HYPER_VOICE, CALM_MIND
	db 56
	dw RHYDON
	db GOLD_BERRY
	dw EARTHQUAKE, STONE_EDGE, MEGAHORN, SWORDS_DANCE
	db 58
	dw GYARADOS
	db GOLD_BERRY
	dw AQUA_TAIL, HURRICANE, EARTHQUAKE, DRAGON_DANCE
	db 58
	dw EXEGGUTOR
	db LEFTOVERS
	dw LEAF_STORM, PSYCHIC_M, SLUDGE_BOMB, CALM_MIND
	db 58
	dw ARCANINE
	db CHARCOAL
	dw FLARE_BLITZ, WILD_CHARGE, BODY_SLAM, TOXIC
	db -1 ; end

	end_list_items

OfficerGroup:
	next_list_item ; OFFICER (1)
	db "KEITH@", TRAINERTYPE_NORMAL
	db 17
	dw GROWLITHE
	db -1 ; end

	next_list_item ; OFFICER (2)
	db "DIRK@", TRAINERTYPE_NORMAL
	db 14
	dw TORCHIC
	db 14
	dw GROWLITHE
	db -1 ; end

	end_list_items

GruntFGroup:
	next_list_item ; GRUNTF (1)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 9
	dw ROSELIA
	db 11
	dw EKANS
	db -1 ; end

	next_list_item ; GRUNTF (2)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 26
	dw ARBOK
	db -1 ; end

	next_list_item ; GRUNTF (3)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 25
	dw ROSELIA
	db 25
	dw GLOOM
	db -1 ; end

	next_list_item ; GRUNTF (4)
	db "GRUNT@", TRAINERTYPE_NORMAL
	db 21
	dw EKANS
	db 23
	dw ODDISH
	db 21
	dw ROSELIA
	db 24
	dw GLOOM
	db -1 ; end

	next_list_item ; GRUNTF (5)
	db "GRUNT@", TRAINERTYPE_MOVES
	db 18
	dw ROSELIA
	dw WORRY_SEED, MEGA_DRAIN, LEECH_SEED, MAGICAL_LEAF
	db 18
	dw GLOOM
	dw ABSORB, SWEET_SCENT, STUN_SPORE, SLEEP_POWDER
	db -1 ; end

	end_list_items

MysticalmanGroup:
	next_list_item ; MYSTICALMAN (1)
	db "EUSINE@", TRAINERTYPE_MOVES
	db 23
	dw DROWZEE
	dw HEADBUTT, HYPNOSIS, DISABLE, CONFUSION
	db 23
	dw HAUNTER
	dw LICK, HYPNOSIS, MEAN_LOOK, CURSE
	db 25
	dw ELECTRODE
	dw SCREECH, SPARK, THUNDER, ROLLOUT
	db -1 ; end

	end_list_items
