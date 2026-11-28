	db 0 ; species ID placeholder

	db  90, 125,  90, 100,  85,  90
	;   hp  atk  def  spd  sat  sdf

	db FIGHTING, FLYING ; type
	db 3 ; catch rate
	db 255 ; base exp
	db BERRY, BLACKBELT_I ; items
	db GENDER_UNKNOWN ; gender ratio
	db 100 ; unknown 1
	db 80 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/zapdos_galar/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_SLOW ; growth rate
	dn EGG_NONE, EGG_NONE ; egg groups

	; tm/hm learnset
	tmhm ROCK_SMASH, SUNNY_DAY, SNORE, HYPER_BEAM, PROTECT, RAIN_DANCE, ENDURE, SLEEP_TALK, SANDSTORM, SWIFT, DETECT, REST, STEEL_WING, TAKE_DOWN, AGILITY, SCARY_FACE, LOW_KICK, ACROBATICS, TRAILBLAZE, FACADE, AERIAL_ACE, LOW_SWEEP, BRICK_BREAK, U_TURN, BULK_UP, LIGHT_SCREEN, STOMPING_TANTRUM, TAUNT, SUBSTITUTE, TAILWIND, HELPING_HAND, REVERSAL, GIGA_IMPACT, HURRICANE, BRAVE_BIRD, CLOSE_COMBAT, KNOCK_OFF, DUAL_WINGBEAT, DOUBLE_EDGE, ENDEAVOR, COACHING, THROAT_CHOP, FLY
	; end
