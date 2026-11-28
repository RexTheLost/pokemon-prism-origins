	db 0 ; species ID placeholder

	db  70,  60, 125,  55, 115,  70
	;   hp  atk  def  spd  sat  sdf

	db ROCK, WATER ; type
	db 45 ; catch rate
	db 199 ; base exp
	db BERRY, HARD_STONE ; items
	db GENDER_F12_5 ; gender ratio
	db 100 ; unknown 1
	db 30 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/omastar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_WATER_1, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, ROLLOUT, TOXIC, ROCK_SMASH, HIDDEN_POWER, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SANDSTORM, REST, ATTRACT, THIEF, FACADE, MUD_SHOT, ROCK_TOMB, BODY_SLAM, ROCK_BLAST, ROCK_SLIDE, SPIKES, TOXIC_SPIKES, SUBSTITUTE, IRON_DEFENSE, CRUNCH, LIQUIDATION, STEALTH_ROCK, EARTH_POWER, ICE_BEAM, HYDRO_PUMP, STONE_EDGE, GIGA_IMPACT, GYRO_BALL, SCALD, MUDDY_WATER, SURF, WHIRLPOOL, WATERFALL
	; end
