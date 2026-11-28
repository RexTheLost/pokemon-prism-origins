	db 0 ; species ID placeholder

	db  60,  75,  45,  55,  65,  50
	;   hp  atk  def  spd  sat  sdf

	db FIRE, ROCK ; type
	db 190 ; catch rate
	db 70 ; base exp
	db ICE_BERRY, CHARCOAL ; items
	db GENDER_F25 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/growlithe_hisui/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm ROAR, SUNNY_DAY, PROTECT, ENDURE, DIG, SLEEP_TALK, SANDSTORM, FIRE_BLAST, REST, TAKE_DOWN, AGILITY, SCARY_FACE, FIRE_FANG, THUNDER_FANG, FIRE_SPIN, FACADE, ROCK_TOMB, FLAME_CHARGE, SMART_STRIKE, PSYCHIC_FANGS, BODY_SLAM, ROCK_BLAST, ROCK_SLIDE, POWER_GEM, SUBSTITUTE, WILL_O_WISP, CRUNCH, STEALTH_ROCK, HEAT_WAVE, FLAMETHROWER, HELPING_HAND, REVERSAL, STONE_EDGE, OUTRAGE, OVERHEAT, FLARE_BLITZ, CLOSE_COMBAT, SMACK_DOWN, DOUBLE_EDGE, TEMPER_FLARE, SCORCHING_SANDS
	; end
