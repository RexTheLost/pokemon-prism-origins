	db 0 ; species ID placeholder

	db  50,  50,  50,  50,  50,  50
	;   hp  atk  def  spd  sat  sdf

	db ICE, ICE ; type
	db 190 ; catch rate
	db 60 ; base exp
	db BURNT_BERRY, NEVERMELTICE ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/snorunt/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_FAIRY, EGG_MINERAL ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, ROLLOUT, TOXIC, HIDDEN_POWER, SNORE, BLIZZARD, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, FRUSTRATION, RETURN, SHADOW_BALL, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, REST, ATTRACT, TAKE_DOWN, FAKE_TEARS, ICE_FANG, WATER_PULSE, TRAILBLAZE, CHILLING_WATER, FACADE, HEX, AVALANCHE, SNOWSCAPE, BODY_SLAM, LIGHT_SCREEN, SPIKES, SUBSTITUTE, CRUNCH, ICE_SPINNER, HELPING_HAND, ICE_BEAM, SPITE, ICICLE_SPEAR, WEATHER_BALL, FLASH
	; end
