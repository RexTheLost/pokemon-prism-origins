	db 0 ; species ID placeholder

	db  60,  70,  65,  90, 125, 105
	;   hp  atk  def  spd  sat  sdf

	db GRASS, POISON ; type
	db 75 ; catch rate
	db 232 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/roserade/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_FAIRY, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm TOXIC, PSYCH_UP, HIDDEN_POWER, SUNNY_DAY, SWEET_SCENT, SNORE, HYPER_BEAM, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, SHADOW_BALL, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, ATTRACT, FURY_CUTTER, FACADE, MAGICAL_LEAF, VENOSHOCK, BULLET_SEED, BODY_SLAM, SEED_BOMB, DAZZLING_GLEAM, GRASS_KNOT, POISON_JAB, SWORDS_DANCE, SPIKES, TOXIC_SPIKES, SUBSTITUTE, ENERGY_BALL, GRASSY_TERRAIN, GIGA_IMPACT, LEAF_STORM, UPROAR, WEATHER_BALL, CUT, FLASH
	; end
