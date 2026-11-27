	db 0 ; species ID placeholder

	db  43,  80,  65,  35,  50,  35
	;   hp  atk  def  spd  sat  sdf

	db WATER, WATER ; type
	db 205 ; catch rate
	db 62 ; base exp
	db NO_ITEM, NO_ITEM ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/corphish/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_1, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm TOXIC, ROCK_SMASH, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, REST, ATTRACT, THIEF, FURY_CUTTER, TAKE_DOWN, WATER_PULSE, CHILLING_WATER, FACADE, METAL_CLAW, MUD_SHOT, ROCK_TOMB, FLING, FALSE_SWIPE, BRICK_BREAK, BODY_SLAM, ROCK_SLIDE, TAUNT, SWORDS_DANCE, DRAGON_DANCE, SUBSTITUTE, IRON_DEFENSE, X_SCISSOR, CRUNCH, LIQUIDATION, ICE_BEAM, HYDRO_PUMP, KNOCK_OFF, DOUBLE_EDGE, ENDEAVOR, MUDDY_WATER, CUT, SURF, STRENGTH, WHIRLPOOL, WATERFALL
	; end
