	db 0 ; species ID placeholder

	db  78,  70,  61, 100,  50,  61
	;   hp  atk  def  spd  sat  sdf

	db DARK, NORMAL ; type
	db 90 ; catch rate
	db 147 ; base exp
	db BITTER_BERRY, BLACKGLASSES ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/linoone_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, SUNNY_DAY, SNORE, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, IRON_TAIL, THUNDER, DIG, SHADOW_BALL, SLEEP_TALK, SWIFT, REST, ATTRACT, THIEF, FAKE_TEARS, SCARY_FACE, FACADE, SNARL, MUD_SHOT, FLING, SHADOW_CLAW, BODY_SLAM, SEED_BOMB, GRASS_KNOT, THUNDER_WAVE, STOMPING_TANTRUM, TAUNT, BODY_PRESS, GUNK_SHOT, SUBSTITUTE, TRICK, HYPER_VOICE, THUNDERBOLT, HELPING_HAND, ICE_BEAM, GIGA_IMPACT, THROAT_CHOP, SURF, WHIRLPOOL
	; end
