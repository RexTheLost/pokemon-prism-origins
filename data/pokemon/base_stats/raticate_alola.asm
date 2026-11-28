	db 0 ; species ID placeholder

	db  75,  71,  70,  77,  40,  80
	;   hp  atk  def  spd  sat  sdf

	db DARK, NORMAL ; type
	db 127 ; catch rate
	db 145 ; base exp
	db BITTER_BERRY, BLACKGLASSES ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/raticate_alola/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm ROAR, TOXIC, HIDDEN_POWER, SUNNY_DAY, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, FRUSTRATION, IRON_TAIL, RETURN, SHADOW_BALL, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, REST, ATTRACT, THIEF, FACADE, SNARL, VENOSHOCK, U_TURN, SHADOW_CLAW, BULK_UP, GRASS_KNOT, TAUNT, SWORDS_DANCE, DARK_PULSE, SUBSTITUTE, ICE_BEAM, GIGA_IMPACT, SLUDGE_WAVE
	; end
