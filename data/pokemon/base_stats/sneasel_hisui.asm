	db 0 ; species ID placeholder

	db  55,  95,  55, 115,  35,  75
	;   hp  atk  def  spd  sat  sdf

	db FIGHTING, POISON ; type
	db 60 ; catch rate
	db 86 ; base exp
	db NO_ITEM, NO_ITEM ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/sneasel_hisui/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm TOXIC, ROCK_SMASH, SUNNY_DAY, PROTECT, RAIN_DANCE, ENDURE, DIG, SHADOW_BALL, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, THIEF, TAKE_DOWN, AGILITY, LOW_KICK, ACID_SPRAY, TRAILBLAZE, FACADE, POISON_TAIL, AERIAL_ACE, METAL_CLAW, LOW_SWEEP, FLING, VENOSHOCK, FALSE_SWIPE, BRICK_BREAK, SHADOW_CLAW, BULK_UP, GRASS_KNOT, POISON_JAB, TAUNT, SWORDS_DANCE, TOXIC_SPIKES, GUNK_SHOT, SUBSTITUTE, X_SCISSOR, CALM_MIND, REVERSAL, NASTY_PLOT, GIGA_IMPACT, FOCUS_BLAST, CLOSE_COMBAT, SPITE, VACUUM_WAVE, FOCUS_PUNCH, LASH_OUT, COACHING, SLUDGE_WAVE, THROAT_CHOP
	; end
