	db 0 ; species ID placeholder

	db  55,  70,  45,  60,  70,  50
	;   hp  atk  def  spd  sat  sdf

	db FIRE, FIRE ; type
	db 190 ; catch rate
	db 91 ; base exp
	db BURNT_BERRY, BURNT_BERRY ; items
	db GENDER_F25 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/growlithe/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, ROAR, TOXIC, ROCK_SMASH, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, ENDURE, FRUSTRATION, IRON_TAIL, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, FIRE_BLAST, SWIFT, REST, ATTRACT, THIEF, TAKE_DOWN, CHARM, AGILITY, SCARY_FACE, FIRE_FANG, THUNDER_FANG, FIRE_SPIN, FACADE, SNARL, FLAME_CHARGE, PSYCHIC_FANGS, BODY_SLAM, SUBSTITUTE, WILL_O_WISP, CRUNCH, HEAT_WAVE, FLAMETHROWER, PLAY_ROUGH, HELPING_HAND, REVERSAL, WILD_CHARGE, OUTRAGE, OVERHEAT, FLARE_BLITZ, CLOSE_COMBAT, DOUBLE_EDGE, TEMPER_FLARE, STRENGTH
	; end
