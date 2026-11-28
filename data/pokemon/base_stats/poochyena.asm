	db 0 ; species ID placeholder

	db  35,  55,  35,  35,  30,  30
	;   hp  atk  def  spd  sat  sdf

	db DARK, DARK ; type
	db 255 ; catch rate
	db 56 ; base exp
	db BITTER_BERRY, PSNCUREBERRY ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/poochyena/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, ROAR, TOXIC, ROCK_SMASH, PSYCH_UP, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, IRON_TAIL, RETURN, DIG, SHADOW_BALL, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, REST, ATTRACT, THIEF, TAKE_DOWN, CHARM, SCARY_FACE, FIRE_FANG, THUNDER_FANG, ICE_FANG, TRAILBLAZE, FACADE, SNARL, FOUL_PLAY, PSYCHIC_FANGS, TAUNT, DARK_PULSE, SUBSTITUTE, CRUNCH, HYPER_VOICE, PLAY_ROUGH, HELPING_HAND, NASTY_PLOT, SPITE, SUPER_FANG, UPROAR, LASH_OUT, DOUBLE_EDGE, ENDEAVOR
	; end
