	db 0 ; species ID placeholder

	db  90,  85,  90,  90, 100, 125
	;   hp  atk  def  spd  sat  sdf

	db DARK, FLYING ; type
	db 3 ; catch rate
	db 255 ; base exp
	db BITTER_BERRY, BLACKGLASSES ; items
	db GENDER_UNKNOWN ; gender ratio
	db 100 ; unknown 1
	db 80 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/moltres_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_NONE, EGG_NONE ; egg groups

	; tm/hm learnset
	tmhm SUNNY_DAY, SNORE, HYPER_BEAM, PROTECT, RAIN_DANCE, ENDURE, SHADOW_BALL, SLEEP_TALK, SANDSTORM, SWIFT, REST, THIEF, STEEL_WING, TAKE_DOWN, AGILITY, SCARY_FACE, ACROBATICS, FACADE, AERIAL_ACE, HEX, SNARL, U_TURN, FOUL_PLAY, AIR_SLASH, TAUNT, IMPRISON, DARK_PULSE, SUBSTITUTE, TAILWIND, HYPER_VOICE, HELPING_HAND, NASTY_PLOT, GIGA_IMPACT, HURRICANE, BRAVE_BIRD, SPITE, DUAL_WINGBEAT, LASH_OUT, PAIN_SPLIT, FLY
	; end
