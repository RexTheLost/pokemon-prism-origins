	db 0 ; species ID placeholder

	db  40,  30,  30,  85,  55,  30
	;   hp  atk  def  spd  sat  sdf

	db WATER, FLYING ; type
	db 190 ; catch rate
	db 54 ; base exp
	db BERRY, MYSTIC_WATER ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/wingull/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_WATER_1, EGG_FLYING ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, ATTRACT, THIEF, STEEL_WING, TAKE_DOWN, AGILITY, WATER_PULSE, ACROBATICS, CHILLING_WATER, FACADE, AERIAL_ACE, AIR_CUTTER, SNOWSCAPE, U_TURN, AIR_SLASH, SUBSTITUTE, LIQUIDATION, TAILWIND, HELPING_HAND, ICE_BEAM, HYDRO_PUMP, HURRICANE, BRAVE_BIRD, KNOCK_OFF, DUAL_WINGBEAT, MUDDY_WATER, FEATHER_DANCE, FLY, SURF, WHIRLPOOL, WATERFALL
	; end
