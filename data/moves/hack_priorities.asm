; hack: priorities of specific moves (modern priority + BASE_PRIORITY), checked before the
; per-effect MoveEffectPriorities. Moves with EFFECT_PRIORITY_HIT, EFFECT_PROTECT etc. that
; match their effect's priority aren't listed.

MACRO move_priority ; move, modern priority
	dw \1
	db BASE_PRIORITY + (\2)
ENDM

HackMovePriorities:
	move_priority VITAL_THROW,      -1
	move_priority EXTREMESPEED,     +2
	move_priority FAKE_OUT,         +3
	move_priority FEINT,            +2
	move_priority FIRST_IMPRESSION, +2
	move_priority ALLY_SWITCH,      +2
	move_priority HELPING_HAND,     +5
	move_priority MAGIC_COAT,       +4
	move_priority SPIKY_SHIELD,     +4
	move_priority WIDE_GUARD,       +3
	move_priority QUICK_GUARD,      +3
	move_priority BABY_DOLL_EYES,   +1
	move_priority FOCUS_PUNCH,      -3
	move_priority CIRCLE_THROW,     -6
	move_priority DRAGON_TAIL,      -6
	; Scarlet/Violet TM moves (tools/hack/sv_tms.py)
	move_priority UPPER_HAND,       +3
	move_priority AVALANCHE,        -4
	move_priority TRICK_ROOM,       -7
	dw -1
