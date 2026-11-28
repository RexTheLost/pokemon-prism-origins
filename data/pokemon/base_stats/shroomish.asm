	db 0 ; species ID placeholder

	db  60,  40,  60,  35,  40,  60
	;   hp  atk  def  spd  sat  sdf

	db GRASS, GRASS ; type
	db 255 ; catch rate
	db 59 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/shroomish/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_FAIRY, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, TOXIC, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, ATTRACT, TAKE_DOWN, CHARM, FAKE_TEARS, POUNCE, FACADE, MAGICAL_LEAF, VENOSHOCK, BULLET_SEED, FALSE_SWIPE, ZEN_HEADBUTT, BODY_SLAM, SEED_BOMB, DRAIN_PUNCH, GRASS_KNOT, GUNK_SHOT, SUBSTITUTE, ENERGY_BALL, HELPING_HAND, GRASSY_TERRAIN, FLASH
	; end
