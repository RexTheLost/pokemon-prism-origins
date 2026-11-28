	db 0 ; species ID placeholder

	db  60,  50,  70, 150,  80,  80
	;   hp  atk  def  spd  sat  sdf

	db ELECTRIC, GRASS ; type
	db 60 ; catch rate
	db 172 ; base exp
	db PRZCUREBERRY, MAGNET ; items
	db GENDER_UNKNOWN ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/electrode_hisui/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_MINERAL, EGG_MINERAL ; egg groups

	; tm/hm learnset
	tmhm CURSE, ROLLOUT, HYPER_BEAM, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, SOLARBEAM, THUNDER, SLEEP_TALK, SWIFT, REST, THIEF, TAKE_DOWN, AGILITY, SCARY_FACE, CHARGE_BEAM, FACADE, VOLT_SWITCH, BULLET_SEED, FOUL_PLAY, SEED_BOMB, ELECTRO_BALL, REFLECT, GRASS_KNOT, THUNDER_WAVE, TAUNT, SUBSTITUTE, ENERGY_BALL, THUNDERBOLT, ELECTRIC_TERRAIN, GRASSY_TERRAIN, WILD_CHARGE, GIGA_IMPACT, LEAF_STORM, CHARGE, GYRO_BALL, GRASSY_GLIDE, DOUBLE_EDGE, SUPERCELL_SLAM, ELECTROWEB
	; end
