	db 0 ; species ID placeholder

	db  75, 110, 105, 100,  30,  70
	;   hp  atk  def  spd  sat  sdf

	db FIGHTING, WATER ; type
	db 45 ; catch rate
	db 172 ; base exp
	db BERRY, BLACKBELT_I ; items
	db GENDER_F0 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/tauros_paldea_aqua/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, HYPER_BEAM, PROTECT, RAIN_DANCE, ENDURE, EARTHQUAKE, DIG, SWAGGER, SLEEP_TALK, SANDSTORM, REST, THIEF, TAKE_DOWN, SCARY_FACE, WATER_PULSE, TRAILBLAZE, CHILLING_WATER, FACADE, BULLDOZE, ROCK_TOMB, SMART_STRIKE, ZEN_HEADBUTT, BULK_UP, BODY_SLAM, STOMPING_TANTRUM, ROCK_SLIDE, BODY_PRESS, IRON_HEAD, SUBSTITUTE, DRILL_RUN, LIQUIDATION, REVERSAL, HYDRO_PUMP, WILD_CHARGE, STONE_EDGE, GIGA_IMPACT, OUTRAGE, CLOSE_COMBAT, HIGH_HORSEPOWER, LASH_OUT, DOUBLE_EDGE, ENDEAVOR, SURF, WHIRLPOOL
	; end
