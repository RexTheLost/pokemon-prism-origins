MoveEffectPriorities:
; hack: modern priorities + 8 (BASE_PRIORITY); moves can also be listed by number in
; HackMovePriorities (data/moves/hack_priorities.asm), which is checked first.
	db EFFECT_PROTECT,      BASE_PRIORITY + 4
	db EFFECT_ENDURE,       BASE_PRIORITY + 4
	db EFFECT_PRIORITY_HIT, BASE_PRIORITY + 1
	db EFFECT_FORCE_SWITCH, BASE_PRIORITY - 6
	db EFFECT_COUNTER,      BASE_PRIORITY - 5
	db EFFECT_MIRROR_COAT,  BASE_PRIORITY - 5
	db -1
