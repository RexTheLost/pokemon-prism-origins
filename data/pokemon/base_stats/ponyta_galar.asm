	db 0 ; species ID placeholder

	db  50,  85,  55,  90,  65,  65
	;   hp  atk  def  spd  sat  sdf

	db PSYCHIC_TYPE, PSYCHIC_TYPE ; type
	db 190 ; catch rate
	db 82 ; base exp
	db MINT_BERRY, TWISTEDSPOON ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/ponyta_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm SNORE, PROTECT, ENDURE, IRON_TAIL, PSYCHIC_M, SLEEP_TALK, SWIFT, REST, ATTRACT, CHARM, AGILITY, LOW_KICK, FACADE, STORED_POWER, ZEN_HEADBUTT, BODY_SLAM, DAZZLING_GLEAM, IMPRISON, SUBSTITUTE, PLAY_ROUGH, CALM_MIND, WILD_CHARGE, HIGH_HORSEPOWER, FUTURE_SIGHT
	; end
