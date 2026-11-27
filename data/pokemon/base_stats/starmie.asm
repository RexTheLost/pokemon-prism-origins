	db 0 ; species ID placeholder

	db  60,  75,  85, 115, 100,  85
	;   hp  atk  def  spd  sat  sdf

	db WATER, PSYCHIC_TYPE ; type
	db 60 ; catch rate
	db 207 ; base exp
	db STARDUST, STAR_PIECE ; items
	db GENDER_UNKNOWN ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/starmie/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_3, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm ROLLOUT, TOXIC, PSYCH_UP, HIDDEN_POWER, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, THUNDER, RETURN, PSYCHIC_M, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, DREAM_EATER, REST, NIGHTMARE, AGILITY, FACADE, AVALANCHE, PSYSHOCK, REFLECT, LIGHT_SCREEN, DAZZLING_GLEAM, GRASS_KNOT, THUNDER_WAVE, FLASH_CANNON, SKILL_SWAP, POWER_GEM, SUBSTITUTE, TRICK, THUNDERBOLT, ICE_BEAM, HYDRO_PUMP, GIGA_IMPACT, TRICK_ROOM, GYRO_BALL, SCALD, SURF, FLASH, WHIRLPOOL, WATERFALL
	; end
