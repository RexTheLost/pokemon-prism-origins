	db 0 ; species ID placeholder

	db  90,  85,  85,  95, 125, 100
	;   hp  atk  def  spd  sat  sdf

	db PSYCHIC_TYPE, FLYING ; type
	db 3 ; catch rate
	db 255 ; base exp
	db MINT_BERRY, TWISTEDSPOON ; items
	db GENDER_UNKNOWN ; gender ratio
	db 100 ; unknown 1
	db 80 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/articuno_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_NONE, EGG_NONE ; egg groups

	; tm/hm learnset
	tmhm SUNNY_DAY, SNORE, HYPER_BEAM, PROTECT, RAIN_DANCE, ENDURE, PSYCHIC_M, SHADOW_BALL, DOUBLE_TEAM, SLEEP_TALK, SWIFT, DREAM_EATER, REST, STEEL_WING, TAKE_DOWN, AGILITY, SCARY_FACE, PSYBEAM, FACADE, AIR_CUTTER, STORED_POWER, SNOWSCAPE, PSYSHOCK, U_TURN, AIR_SLASH, REFLECT, LIGHT_SCREEN, IMPRISON, SKILL_SWAP, SUBSTITUTE, TRICK, TAILWIND, HYPER_VOICE, CALM_MIND, HELPING_HAND, GIGA_IMPACT, HURRICANE, TRICK_ROOM, BRAVE_BIRD, DUAL_WINGBEAT, FUTURE_SIGHT, EXPANDING_FORCE, PSYCHIC_NOISE, FLY
	; end
