	db 0 ; species ID placeholder

	db  65,  40,  70,  70,  80, 140
	;   hp  atk  def  spd  sat  sdf

	db WATER, FLYING ; type
	db 25 ; catch rate
	db 168 ; base exp
	db BERRY, MYSTIC_WATER ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 25 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/mantine/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_1, EGG_WATER_1 ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, EARTHQUAKE, RETURN, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, ATTRACT, AGILITY, ACROBATICS, FACADE, BULLDOZE, ROCK_TOMB, BULLET_SEED, AIR_SLASH, BODY_SLAM, SEED_BOMB, ROCK_BLAST, ROCK_SLIDE, BODY_PRESS, IRON_HEAD, GUNK_SHOT, SUBSTITUTE, LIQUIDATION, AMNESIA, HELPING_HAND, ICE_BEAM, HYDRO_PUMP, GIGA_IMPACT, HURRICANE, SCALD, SURF, WHIRLPOOL, WATERFALL
	; end
