	db 0 ; species ID placeholder

	db  50,  80,  95,  10,  10,  45
	;   hp  atk  def  spd  sat  sdf

	db ROCK, ROCK ; type
	db 255 ; catch rate
	db 58 ; base exp
	db BERRY, HARD_STONE ; items
	db GENDER_F50 ; gender ratio
	db 100 ; unknown 1
	db 20 ; step cycles to hatch
	db 5 ; unknown 2
	INCBIN "gfx/pokemon/bonsly/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	dn EGG_NONE, EGG_NONE ; egg groups

	; tm/hm learnset
	tmhm HEADBUTT, CURSE, ROLLOUT, TOXIC, PSYCH_UP, HIDDEN_POWER, SUNNY_DAY, SNORE, PROTECT, ENDURE, FRUSTRATION, EARTHQUAKE, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SANDSTORM, DEFENSE_CURL, REST, ATTRACT, THIEF, TAKE_DOWN, FAKE_TEARS, LOW_KICK, TRAILBLAZE, FACADE, BULLDOZE, MUD_SHOT, ROCK_TOMB, BRICK_BREAK, FOUL_PLAY, BODY_SLAM, ROCK_BLAST, GRASS_KNOT, STOMPING_TANTRUM, ROCK_SLIDE, SPIKES, POWER_GEM, SUBSTITUTE, STEALTH_ROCK, CALM_MIND, HELPING_HAND, EARTH_POWER, STONE_EDGE, SAND_TOMB, SMACK_DOWN, DOUBLE_EDGE
	; end
