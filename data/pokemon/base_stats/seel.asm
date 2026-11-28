	db 0 ; species ID placeholder

	db  65,  45,  55,  45,  45,  70
	;   hp  atk  def  spd  sat  sdf

	db WATER, WATER ; type
	db 190 ; catch rate
	db 100 ; base exp
	db BERRY, MYSTIC_WATER ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/seel/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_WATER_1, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, IRON_TAIL, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, REST, ATTRACT, THIEF, TAKE_DOWN, CHARM, WATER_PULSE, CHILLING_WATER, FACADE, FLING, AVALANCHE, SNOWSCAPE, SMART_STRIKE, BODY_SLAM, SUBSTITUTE, DRILL_RUN, ENCORE, ICE_SPINNER, HELPING_HAND, ICE_BEAM, HYDRO_PUMP, HAZE, ICICLE_SPEAR, UPROAR, WEATHER_BALL, FLIP_TURN, DOUBLE_EDGE, MUDDY_WATER, TRIPLE_AXEL, SURF, WHIRLPOOL, WATERFALL
	; end
