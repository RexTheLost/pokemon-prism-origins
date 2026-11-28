	db 0 ; species ID placeholder

	db  40,  50,  45,  70,  70,  45
	;   hp  atk  def  spd  sat  sdf

	db PSYCHIC_TYPE, FLYING ; type
	db 190 ; catch rate
	db 73 ; base exp
	db MINT_BERRY, TWISTEDSPOON ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/natu/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_FLYING, EGG_FLYING ; egg groups

	; tm/hm learnset
	tmhm TOXIC, PSYCH_UP, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, PSYCHIC_M, SHADOW_BALL, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, DREAM_EATER, REST, ATTRACT, THIEF, STEEL_WING, NIGHTMARE, FACADE, STORED_POWER, PSYSHOCK, ZEN_HEADBUTT, U_TURN, AIR_SLASH, REFLECT, LIGHT_SCREEN, DAZZLING_GLEAM, GRASS_KNOT, THUNDER_WAVE, IMPRISON, SKILL_SWAP, SUBSTITUTE, TRICK, HEAT_WAVE, CALM_MIND, BATON_PASS, TRICK_ROOM, FUTURE_SIGHT, FLASH
	; end
