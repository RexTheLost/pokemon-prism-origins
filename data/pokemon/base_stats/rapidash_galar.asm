	db 0 ; species ID placeholder

	db  65, 100,  70, 105,  80,  80
	;   hp  atk  def  spd  sat  sdf

	db PSYCHIC_TYPE, FAIRY ; type
	db 60 ; catch rate
	db 175 ; base exp
	db MINT_BERRY, TWISTEDSPOON ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/rapidash_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm SNORE, HYPER_BEAM, PROTECT, ENDURE, IRON_TAIL, PSYCHIC_M, SLEEP_TALK, SWIFT, REST, ATTRACT, CHARM, AGILITY, LOW_KICK, FACADE, STORED_POWER, SMART_STRIKE, ZEN_HEADBUTT, BODY_SLAM, DAZZLING_GLEAM, SWORDS_DANCE, IMPRISON, SUBSTITUTE, DRILL_RUN, PLAY_ROUGH, CALM_MIND, BATON_PASS, PSYCHIC_TERRAIN, MISTY_TERRAIN, WILD_CHARGE, GIGA_IMPACT, TRICK_ROOM, HIGH_HORSEPOWER, FUTURE_SIGHT, THROAT_CHOP
	; end
