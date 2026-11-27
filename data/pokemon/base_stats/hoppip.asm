	db 0 ; species ID placeholder

	db  35,  35,  40,  50,  35,  55
	;   hp  atk  def  spd  sat  sdf

	db GRASS, FLYING ; type
	db 255 ; catch rate
	db 74 ; base exp
	db NO_ITEM, NO_ITEM ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/hoppip/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_FAIRY, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, TOXIC, PSYCH_UP, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, DEFENSE_CURL, REST, ATTRACT, THIEF, TAKE_DOWN, CHARM, ACROBATICS, TRAILBLAZE, FACADE, AERIAL_ACE, MAGICAL_LEAF, FLING, BULLET_SEED, U_TURN, SEED_BOMB, REFLECT, LIGHT_SCREEN, DAZZLING_GLEAM, GRASS_KNOT, SWORDS_DANCE, SUBSTITUTE, TAILWIND, ENERGY_BALL, ENCORE, HELPING_HAND, POLLEN_PUFF, BATON_PASS, GRASSY_TERRAIN, LEAF_STORM, LUNGE, DOUBLE_EDGE, FLASH
	; end
