	db 0 ; species ID placeholder

	db  65,  90, 120,  60,  85,  70
	;   hp  atk  def  spd  sat  sdf

	db POISON, FAIRY ; type
	db 60 ; catch rate
	db 172 ; base exp
	db PSNCUREBERRY, POISON_BARB ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/weezing_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_INDETERMINATE, EGG_INDETERMINATE ; egg groups

	; tm/hm learnset
	tmhm CURSE, TOXIC, SUNNY_DAY, SNORE, HYPER_BEAM, PROTECT, RAIN_DANCE, ENDURE, THUNDER, SHADOW_BALL, SLEEP_TALK, SLUDGE_BOMB, FIRE_BLAST, REST, ATTRACT, THIEF, TAKE_DOWN, SCARY_FACE, ACID_SPRAY, PSYBEAM, FACADE, VENOSHOCK, BODY_SLAM, DAZZLING_GLEAM, TAUNT, TOXIC_SPIKES, DARK_PULSE, GUNK_SHOT, SUBSTITUTE, WILL_O_WISP, HEAT_WAVE, FLAMETHROWER, THUNDERBOLT, PLAY_ROUGH, MISTY_TERRAIN, GIGA_IMPACT, OVERHEAT, HAZE, SPITE, GYRO_BALL, MISTY_EXPLOSION, PAIN_SPLIT, DOUBLE_EDGE, SLUDGE_WAVE
	; end
