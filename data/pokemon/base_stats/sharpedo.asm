	db 0 ; species ID placeholder

	db  70, 120,  40,  95,  95,  40
	;   hp  atk  def  spd  sat  sdf

	db WATER, DARK ; type
	db 60 ; catch rate
	db 161 ; base exp
	db NO_ITEM, DEEP_SEA_TOOTH ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/sharpedo/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_2, EGG_WATER_2 ; egg groups

	; tm/hm learnset
	tmhm ROAR, TOXIC, ROCK_SMASH, HIDDEN_POWER, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, EARTHQUAKE, RETURN, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, ATTRACT, THIEF, FURY_CUTTER, AGILITY, SCARY_FACE, ICE_FANG, FACADE, BULLDOZE, SNARL, ROCK_TOMB, AVALANCHE, ZEN_HEADBUTT, PSYCHIC_FANGS, POISON_JAB, TAUNT, DARK_PULSE, SUBSTITUTE, CRUNCH, LIQUIDATION, ICE_BEAM, HYDRO_PUMP, GIGA_IMPACT, CLOSE_COMBAT, SCALD, UPROAR, SURF, STRENGTH, WHIRLPOOL, WATERFALL
	; end
