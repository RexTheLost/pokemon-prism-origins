	db 0 ; species ID placeholder

	db  40,  40,  35,  70,  50, 100
	;   hp  atk  def  spd  sat  sdf

	db WATER, POISON ; type
	db 190 ; catch rate
	db 105 ; base exp
	db BERRY, MYSTIC_WATER ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/tentacool/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_3, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, FRUSTRATION, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, ATTRACT, THIEF, WATER_PULSE, ACID_SPRAY, CONFUSE_RAY, POUNCE, CHILLING_WATER, FACADE, HEX, MUD_SHOT, VENOSHOCK, DAZZLING_GLEAM, POISON_JAB, SWORDS_DANCE, TOXIC_SPIKES, GUNK_SHOT, SUBSTITUTE, LIQUIDATION, ICE_BEAM, HYDRO_PUMP, HAZE, KNOCK_OFF, FLIP_TURN, MUDDY_WATER, SLUDGE_WAVE, THROAT_CHOP, CUT, SURF, WHIRLPOOL, WATERFALL
	; end
