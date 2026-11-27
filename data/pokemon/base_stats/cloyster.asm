	db 0 ; species ID placeholder

	db  50,  95, 180,  70,  85,  45
	;   hp  atk  def  spd  sat  sdf

	db WATER, ICE ; type
	db 60 ; catch rate
	db 203 ; base exp
	db PEARL, BIG_PEARL ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/cloyster/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_3, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, ATTRACT, TAKE_DOWN, SCARY_FACE, WATER_PULSE, CHILLING_WATER, FACADE, MUD_SHOT, AVALANCHE, SNOWSCAPE, SMART_STRIKE, BODY_SLAM, LIGHT_SCREEN, ROCK_BLAST, POISON_JAB, SPIKES, TOXIC_SPIKES, SUBSTITUTE, IRON_DEFENSE, DRILL_RUN, LIQUIDATION, ICE_SPINNER, HELPING_HAND, ICE_BEAM, HYDRO_PUMP, GIGA_IMPACT, ICICLE_SPEAR, WEATHER_BALL, SURF, WHIRLPOOL, WATERFALL
	; end
