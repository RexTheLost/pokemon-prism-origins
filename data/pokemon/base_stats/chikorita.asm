	db 0 ; species ID placeholder

	db  45,  49,  65,  45,  49,  65
	;   hp  atk  def  spd  sat  sdf

	db GRASS, GRASS ; type
	db 45 ; catch rate
	db 64 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F12_5 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/chikorita/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_MONSTER, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, TOXIC, HIDDEN_POWER, SUNNY_DAY, SWEET_SCENT, SNORE, PROTECT, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, IRON_TAIL, RETURN, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, REST, ATTRACT, FURY_CUTTER, TAKE_DOWN, CHARM, FAKE_TEARS, TRAILBLAZE, FACADE, MAGICAL_LEAF, BULLET_SEED, BODY_SLAM, SEED_BOMB, REFLECT, LIGHT_SCREEN, GRASS_KNOT, SWORDS_DANCE, SUBSTITUTE, ENERGY_BALL, ENCORE, HELPING_HAND, GRASSY_TERRAIN, LEAF_STORM, SOLAR_BLADE, GRASSY_GLIDE, DOUBLE_EDGE, CUT, FLASH
	; end
