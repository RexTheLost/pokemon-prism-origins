	db 0 ; species ID placeholder

	db  60,  55,  50,  45,  40,  55
	;   hp  atk  def  spd  sat  sdf

	db BUG, POISON ; type
	db 190 ; catch rate
	db 75 ; base exp
	db BERRY, SILVERPOWDER ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/venonat/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_BUG, EGG_BUG ; egg groups

	; tm/hm learnset
	tmhm TOXIC, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, GIGA_DRAIN, ENDURE, FRUSTRATION, SOLARBEAM, RETURN, PSYCHIC_M, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SLUDGE_BOMB, SWIFT, REST, ATTRACT, THIEF, TAKE_DOWN, AGILITY, ACID_SPRAY, STRUGGLE_BUG, PSYBEAM, CONFUSE_RAY, POUNCE, FACADE, NIGHT_SHADE, VENOSHOCK, ZEN_HEADBUTT, TOXIC_SPIKES, LEECH_LIFE, SKILL_SWAP, SUBSTITUTE, ENERGY_BALL, BATON_PASS, BUG_BUZZ, BUG_BITE, LUNGE, ENDEAVOR, SKITTER_SMACK, PSYCHIC_NOISE, FLASH
	; end
