	db 0 ; species ID placeholder

	db  85, 115,  95,  85,  65,  65
	;   hp  atk  def  spd  sat  sdf

	db DARK, POISON ; type
	db 135 ; catch rate
	db 179 ; base exp
	db BITTER_BERRY, BLACKGLASSES ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/overqwil/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_WATER_2, EGG_WATER_2 ; egg groups

	; tm/hm learnset
	tmhm CURSE, TOXIC, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, SHADOW_BALL, SLEEP_TALK, SLUDGE_BOMB, REST, TAKE_DOWN, AGILITY, SCARY_FACE, CHILLING_WATER, FACADE, POISON_TAIL, MUD_SHOT, VENOSHOCK, SMART_STRIKE, POISON_JAB, TAUNT, SWORDS_DANCE, SPIKES, TOXIC_SPIKES, DARK_PULSE, GUNK_SHOT, SUBSTITUTE, CRUNCH, LIQUIDATION, REVERSAL, ICE_BEAM, HYDRO_PUMP, GIGA_IMPACT, HAZE, SPITE, GYRO_BALL, LASH_OUT, SCALE_SHOT, PAIN_SPLIT, DOUBLE_EDGE, SLUDGE_WAVE, THROAT_CHOP, SURF, WATERFALL
	; end
