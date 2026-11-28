	db 0 ; species ID placeholder

	db  60,  55, 100,  30,  65, 100
	;   hp  atk  def  spd  sat  sdf

	db GHOST, GHOST ; type
	db 60 ; catch rate
	db 144 ; base exp
	db MINT_BERRY, SPELL_TAG ; items
	db GENDER_F75 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/corsola_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_FAST ; growth rate
	dn EGG_WATER_1, EGG_WATER_3 ; egg groups

	; tm/hm learnset
	tmhm CURSE, SUNNY_DAY, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, GIGA_DRAIN, ENDURE, EARTHQUAKE, DIG, PSYCHIC_M, SHADOW_BALL, SLEEP_TALK, SANDSTORM, REST, ATTRACT, FACADE, BULLDOZE, HEX, ROCK_TOMB, BODY_SLAM, REFLECT, LIGHT_SCREEN, ROCK_BLAST, STOMPING_TANTRUM, ROCK_SLIDE, POWER_GEM, SUBSTITUTE, IRON_DEFENSE, WILL_O_WISP, LIQUIDATION, STEALTH_ROCK, AMNESIA, CALM_MIND, EARTH_POWER, ICE_BEAM, HYDRO_PUMP, STONE_EDGE, ICICLE_SPEAR, SCALD, THROAT_CHOP, SURF, WHIRLPOOL
	; end
