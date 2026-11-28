	db 0 ; species ID placeholder

	db  38,  30,  41,  60,  30,  41
	;   hp  atk  def  spd  sat  sdf

	db DARK, NORMAL ; type
	db 255 ; catch rate
	db 56 ; base exp
	db BITTER_BERRY, BLACKGLASSES ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 15 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/zigzagoon_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_GROUND, EGG_GROUND ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, SUNNY_DAY, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, IRON_TAIL, THUNDER, DIG, SHADOW_BALL, SLEEP_TALK, SWIFT, REST, ATTRACT, THIEF, FAKE_TEARS, SCARY_FACE, FACADE, SNARL, MUD_SHOT, FLING, BODY_SLAM, SEED_BOMB, GRASS_KNOT, THUNDER_WAVE, TAUNT, GUNK_SHOT, SUBSTITUTE, TRICK, HYPER_VOICE, THUNDERBOLT, HELPING_HAND, ICE_BEAM, SURF, WHIRLPOOL
	; end
