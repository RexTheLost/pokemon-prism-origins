	db 0 ; species ID placeholder

	db  65,  95,  85,  85,  55,  55
	;   hp  atk  def  spd  sat  sdf

	db DARK, POISON ; type
	db 45 ; catch rate
	db 88 ; base exp
	db BITTER_BERRY, BLACKGLASSES ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/qwilfish_hisui/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_WATER_2, EGG_WATER_2 ; egg groups

	; tm/hm learnset
	tmhm CURSE, TOXIC, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, SHADOW_BALL, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, TAKE_DOWN, AGILITY, SCARY_FACE, WATER_PULSE, ACID_SPRAY, CHILLING_WATER, FACADE, POISON_TAIL, HEX, MUD_SHOT, VENOSHOCK, POISON_JAB, TAUNT, SWORDS_DANCE, SPIKES, TOXIC_SPIKES, DARK_PULSE, GUNK_SHOT, SUBSTITUTE, CRUNCH, LIQUIDATION, REVERSAL, ICE_BEAM, HYDRO_PUMP, GIGA_IMPACT, HAZE, SPITE, GYRO_BALL, LASH_OUT, SCALE_SHOT, PAIN_SPLIT, DOUBLE_EDGE, THROAT_CHOP, SURF, WATERFALL
	; end
