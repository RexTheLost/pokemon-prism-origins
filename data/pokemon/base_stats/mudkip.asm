	db 0 ; species ID placeholder

	db  50,  70,  50,  40,  50,  50
	;   hp  atk  def  spd  sat  sdf

	db WATER, WATER ; type
	db 45 ; catch rate
	db 62 ; base exp
	db BERRY, MYSTIC_WATER ; items
	db GENDER_F12_5 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/mudkip/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_MONSTER, EGG_WATER_1 ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, ROLLOUT, ROAR, TOXIC, ROCK_SMASH, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, IRON_TAIL, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, DEFENSE_CURL, REST, ATTRACT, TAKE_DOWN, WATER_PULSE, LOW_KICK, CHILLING_WATER, FACADE, MUD_SHOT, ROCK_TOMB, AVALANCHE, BODY_SLAM, ROCK_SLIDE, SUBSTITUTE, LIQUIDATION, AMNESIA, EARTH_POWER, ICE_BEAM, HYDRO_PUMP, UPROAR, DOUBLE_EDGE, ENDEAVOR, MUDDY_WATER, SLUDGE_WAVE, SURF, STRENGTH, WHIRLPOOL, WATERFALL
	; end
