	db 0 ; species ID placeholder

	db  55,  45,  45,  15,  25,  25
	;   hp  atk  def  spd  sat  sdf

	db POISON, GROUND ; type
	db 255 ; catch rate
	db 42 ; base exp
	db PSNCUREBERRY, POISON_BARB ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/wooper_paldea/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_WATER_1, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm CURSE, TOXIC, PROTECT, RAIN_DANCE, ENDURE, EARTHQUAKE, DIG, MUD_SLAP, SLEEP_TALK, SLUDGE_BOMB, SANDSTORM, REST, TAKE_DOWN, WATER_PULSE, LOW_KICK, ACID_SPRAY, TRAILBLAZE, CHILLING_WATER, FACADE, POISON_TAIL, BULLDOZE, MUD_SHOT, ROCK_TOMB, VENOSHOCK, BODY_SLAM, POISON_JAB, STOMPING_TANTRUM, ROCK_SLIDE, BODY_PRESS, SPIKES, TOXIC_SPIKES, GUNK_SHOT, SUBSTITUTE, LIQUIDATION, STEALTH_ROCK, AMNESIA, HELPING_HAND, EARTH_POWER, HYDRO_PUMP, STONE_EDGE, HAZE, DOUBLE_EDGE, SLUDGE_WAVE, SURF, WATERFALL
	; end
