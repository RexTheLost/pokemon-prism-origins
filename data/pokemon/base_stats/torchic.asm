	db 0 ; species ID placeholder

	db  45,  60,  40,  45,  70,  50
	;   hp  atk  def  spd  sat  sdf

	db FIRE, FIRE ; type
	db 45 ; catch rate
	db 62 ; base exp
	db ICE_BERRY, CHARCOAL ; items
	db GENDER_F12_5 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/torchic/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, TOXIC, ROCK_SMASH, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, ENDURE, FRUSTRATION, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, FIRE_BLAST, SWIFT, DETECT, REST, ATTRACT, TAKE_DOWN, AGILITY, LOW_KICK, FIRE_SPIN, FACADE, AERIAL_ACE, ROCK_TOMB, FLAME_CHARGE, SHADOW_CLAW, BODY_SLAM, ROCK_SLIDE, SWORDS_DANCE, SUBSTITUTE, WILL_O_WISP, HEAT_WAVE, FLAMETHROWER, HELPING_HAND, BATON_PASS, REVERSAL, OVERHEAT, FLARE_BLITZ, UPROAR, DOUBLE_EDGE, TEMPER_FLARE, FEATHER_DANCE, CUT, STRENGTH
	; end
