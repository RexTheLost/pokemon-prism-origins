	db 0 ; species ID placeholder

	db  60,  65,  70,  40,  85,  75
	;   hp  atk  def  spd  sat  sdf

	db GRASS, POISON ; type
	db 120 ; catch rate
	db 132 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/gloom/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_PLANT, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SUNNY_DAY, SWEET_SCENT, SNORE, PROTECT, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, REST, ATTRACT, CHARM, ACID_SPRAY, TRAILBLAZE, FACADE, MAGICAL_LEAF, VENOSHOCK, BULLET_SEED, SEED_BOMB, GRASS_KNOT, SWORDS_DANCE, SUBSTITUTE, ENERGY_BALL, HELPING_HAND, POLLEN_PUFF, GRASSY_TERRAIN, LEAF_STORM, GRASSY_GLIDE, PETAL_BLIZZARD, CUT, FLASH
	; end
