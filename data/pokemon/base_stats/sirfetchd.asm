	db 0 ; species ID placeholder

	db  62, 135,  95,  65,  68,  82
	;   hp  atk  def  spd  sat  sdf

	db FIGHTING, FIGHTING ; type
	db 45 ; catch rate
	db 177 ; base exp
	db BERRY, BLACKBELT_I ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/sirfetchd/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_FLYING, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm ROCK_SMASH, SUNNY_DAY, SNORE, PROTECT, ENDURE, SLEEP_TALK, DETECT, REST, ATTRACT, STEEL_WING, FURY_CUTTER, FACADE, BRICK_BREAK, BODY_SLAM, POISON_JAB, SWORDS_DANCE, SUBSTITUTE, IRON_DEFENSE, HELPING_HAND, BRAVE_BIRD, CLOSE_COMBAT, SOLAR_BLADE, THROAT_CHOP
	; end
