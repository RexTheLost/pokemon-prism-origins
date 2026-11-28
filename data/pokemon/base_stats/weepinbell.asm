	db 0 ; species ID placeholder

	db  65,  90,  50,  55,  85,  45
	;   hp  atk  def  spd  sat  sdf

	db GRASS, POISON ; type
	db 120 ; catch rate
	db 151 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/weepinbell/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_PLANT, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SUNNY_DAY, SWEET_SCENT, SNORE, PROTECT, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, ATTRACT, THIEF, ACID_SPRAY, TRAILBLAZE, POUNCE, FACADE, MAGICAL_LEAF, VENOSHOCK, BULLET_SEED, BODY_SLAM, SEED_BOMB, REFLECT, GRASS_KNOT, POISON_JAB, SWORDS_DANCE, LEECH_LIFE, SUBSTITUTE, ENERGY_BALL, ENCORE, GRASSY_TERRAIN, LEAF_STORM, KNOCK_OFF, BUG_BITE, LUNGE, WEATHER_BALL, GRASSY_GLIDE, SLUDGE_WAVE, CUT, FLASH
	; end
