	db 0 ; species ID placeholder

	db  75, 125, 100,  45,  70,  80
	;   hp  atk  def  spd  sat  sdf

	db ROCK, BUG ; type
	db 45 ; catch rate
	db 173 ; base exp
	db BERRY, HARD_STONE ; items
	db GENDER_F12_5 ; gender ratio
	db 100 ; unknown 1
	db 30 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/armaldo/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_FAST ; growth rate
	dn EGG_WATER_3, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, TOXIC, ROCK_SMASH, HIDDEN_POWER, SUNNY_DAY, SNORE, HYPER_BEAM, PROTECT, ENDURE, FRUSTRATION, IRON_TAIL, EARTHQUAKE, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SANDSTORM, REST, ATTRACT, FURY_CUTTER, LOW_KICK, FACADE, BULLDOZE, MUD_SHOT, ROCK_TOMB, FALSE_SWIPE, BRICK_BREAK, SHADOW_CLAW, BODY_SLAM, ROCK_BLAST, STOMPING_TANTRUM, ROCK_SLIDE, SWORDS_DANCE, FLASH_CANNON, SUBSTITUTE, IRON_DEFENSE, X_SCISSOR, LIQUIDATION, STEALTH_ROCK, EARTH_POWER, STONE_EDGE, GIGA_IMPACT, CUT, STRENGTH
	; end
