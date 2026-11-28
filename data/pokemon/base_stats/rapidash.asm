	db 0 ; species ID placeholder

	db  65, 100,  70, 105,  80,  80
	;   hp  atk  def  spd  sat  sdf

	db FIRE, FIRE ; type
	db 60 ; catch rate
	db 192 ; base exp
	db ICE_BERRY, CHARCOAL ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/rapidash/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, TOXIC, HIDDEN_POWER, SUNNY_DAY, SNORE, HYPER_BEAM, PROTECT, ENDURE, FRUSTRATION, SOLARBEAM, IRON_TAIL, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, FIRE_BLAST, SWIFT, REST, ATTRACT, CHARM, AGILITY, LOW_KICK, FIRE_SPIN, FACADE, SMART_STRIKE, BODY_SLAM, POISON_JAB, SWORDS_DANCE, SUBSTITUTE, DRILL_RUN, WILL_O_WISP, HEAT_WAVE, FLAMETHROWER, PLAY_ROUGH, BATON_PASS, WILD_CHARGE, GIGA_IMPACT, OVERHEAT, FLARE_BLITZ, HIGH_HORSEPOWER, SOLAR_BLADE, THROAT_CHOP, STRENGTH
	; end
