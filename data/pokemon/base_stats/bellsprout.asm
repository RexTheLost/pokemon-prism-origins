	db 0 ; species ID placeholder

	db  50,  75,  35,  40,  70,  30
	;   hp  atk  def  spd  sat  sdf

	db GRASS, POISON ; type
	db 255 ; catch rate
	db 84 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/bellsprout/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_PLANT, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SUNNY_DAY, SWEET_SCENT, SNORE, PROTECT, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, REST, ATTRACT, THIEF, ACID_SPRAY, TRAILBLAZE, POUNCE, FACADE, MAGICAL_LEAF, VENOSHOCK, BULLET_SEED, SEED_BOMB, REFLECT, GRASS_KNOT, POISON_JAB, SWORDS_DANCE, LEECH_LIFE, SUBSTITUTE, ENERGY_BALL, ENCORE, GRASSY_TERRAIN, LEAF_STORM, KNOCK_OFF, LUNGE, WEATHER_BALL, GRASSY_GLIDE, SLUDGE_WAVE, CUT, FLASH
	; end
