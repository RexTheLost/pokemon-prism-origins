	db 0 ; species ID placeholder

	db  40,  50,  40,  90,  40,  40
	;   hp  atk  def  spd  sat  sdf

	db WATER, WATER ; type
	db 255 ; catch rate
	db 77 ; base exp
	db BERRY, MYSTIC_WATER ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/poliwag/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_WATER_1, EGG_WATER_1 ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, DIG, PSYCHIC_M, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, DEFENSE_CURL, REST, ATTRACT, THIEF, TAKE_DOWN, WATER_PULSE, LOW_KICK, CHILLING_WATER, FACADE, BULLDOZE, MUD_SHOT, BODY_SLAM, SUBSTITUTE, LIQUIDATION, ENCORE, AMNESIA, HELPING_HAND, EARTH_POWER, ICE_BEAM, HYDRO_PUMP, HAZE, FOCUS_PUNCH, WEATHER_BALL, DOUBLE_EDGE, ENDEAVOR, MUDDY_WATER, SURF, WHIRLPOOL, WATERFALL
	; end
