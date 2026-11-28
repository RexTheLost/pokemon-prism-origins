	db 0 ; species ID placeholder

	db  40,  40,  50,  30,  30,  30
	;   hp  atk  def  spd  sat  sdf

	db GRASS, GRASS ; type
	db 255 ; catch rate
	db 44 ; base exp
	db MIRACLEBERRY, MIRACLE_SEED ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/seedot/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_GROUND, EGG_PLANT ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, ROLLOUT, TOXIC, ROCK_SMASH, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, DIG, SHADOW_BALL, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, DEFENSE_CURL, REST, ATTRACT, TAKE_DOWN, TRAILBLAZE, FACADE, MAGICAL_LEAF, BULLET_SEED, FALSE_SWIPE, FOUL_PLAY, BODY_SLAM, SEED_BOMB, GRASS_KNOT, SUBSTITUTE, ENERGY_BALL, AMNESIA, GRASSY_TERRAIN, NASTY_PLOT, LEAF_STORM, SPITE, GRASSY_GLIDE, DOUBLE_EDGE, ENDEAVOR, FLASH
	; end
