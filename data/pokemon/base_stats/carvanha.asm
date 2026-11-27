	db 0 ; species ID placeholder

	db  45,  90,  20,  65,  65,  20
	;   hp  atk  def  spd  sat  sdf

	db WATER, DARK ; type
	db 225 ; catch rate
	db 61 ; base exp
	db NO_ITEM, DEEP_SEA_TOOTH ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/carvanha/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_WATER_2, EGG_WATER_2 ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, ATTRACT, THIEF, FURY_CUTTER, AGILITY, SCARY_FACE, ICE_FANG, FACADE, SNARL, ZEN_HEADBUTT, PSYCHIC_FANGS, TAUNT, DARK_PULSE, SUBSTITUTE, CRUNCH, LIQUIDATION, ICE_BEAM, HYDRO_PUMP, SCALD, UPROAR, SURF, WHIRLPOOL, WATERFALL
	; end
