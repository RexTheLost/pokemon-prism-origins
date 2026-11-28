	db 0 ; species ID placeholder

	db  40,  30,  50, 100,  55,  55
	;   hp  atk  def  spd  sat  sdf

	db ELECTRIC, ELECTRIC ; type
	db 190 ; catch rate
	db 103 ; base exp
	db PRZCUREBERRY, MAGNET ; items
	db GENDER_UNKNOWN ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/voltorb/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_MINERAL, EGG_MINERAL ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, ROLLOUT, TOXIC, HIDDEN_POWER, SNORE, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, THUNDER, RETURN, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, THIEF, TAKE_DOWN, AGILITY, CHARGE_BEAM, FACADE, VOLT_SWITCH, FOUL_PLAY, ELECTRO_BALL, LIGHT_SCREEN, THUNDER_WAVE, TAUNT, EERIE_IMPULSE, SUBSTITUTE, THUNDERBOLT, HELPING_HAND, ELECTRIC_TERRAIN, WILD_CHARGE, CHARGE, GYRO_BALL, DOUBLE_EDGE, ELECTROWEB, METAL_SOUND, FLASH
	; end
