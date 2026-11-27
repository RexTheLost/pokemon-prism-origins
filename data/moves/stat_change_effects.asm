; hack: the stat changes of the new multi-stat moves (see BattleCommand_StatChanges in
; engine/battle/hack_commands.asm). Changes are applied in order.

MACRO user_up ; stat
	db \1
ENDM
MACRO user_up2 ; stat
	db \1 | STATCHANGE_SHARPLY
ENDM
MACRO user_down ; stat
	db \1 | STATCHANGE_DOWN
ENDM
MACRO user_down2 ; stat
	db \1 | STATCHANGE_DOWN | STATCHANGE_SHARPLY
ENDM
MACRO foe_down ; stat
	db \1 | STATCHANGE_FOE | STATCHANGE_DOWN
ENDM
MACRO foe_down2 ; stat
	db \1 | STATCHANGE_FOE | STATCHANGE_DOWN | STATCHANGE_SHARPLY
ENDM

StatChangeEffects:
	db EFFECT_SCALE_SHOT ; hack: after its hits
	user_down DEFENSE
	user_up SPEED
	db -1

	db EFFECT_BULK_UP
	user_up ATTACK
	user_up DEFENSE
	db -1

	db EFFECT_CALM_MIND
	user_up SP_ATTACK
	user_up SP_DEFENSE
	db -1

	db EFFECT_DRAGON_DANCE
	user_up ATTACK
	user_up SPEED
	db -1

	db EFFECT_COSMIC_POWER
	user_up DEFENSE
	user_up SP_DEFENSE
	db -1

	db EFFECT_STOCKPILE
	user_up DEFENSE
	user_up SP_DEFENSE
	db -1

	db EFFECT_QUIVER_DANCE
	user_up SP_ATTACK
	user_up SP_DEFENSE
	user_up SPEED
	db -1

	db EFFECT_COIL
	user_up ATTACK
	user_up DEFENSE
	user_up ACCURACY
	db -1

	db EFFECT_HONE_CLAWS
	user_up ATTACK
	user_up ACCURACY
	db -1

	db EFFECT_WORK_UP
	user_up ATTACK
	user_up SP_ATTACK
	db -1

	db EFFECT_SHELL_SMASH
	user_down DEFENSE
	user_down SP_DEFENSE
	user_up2 ATTACK
	user_up2 SP_ATTACK
	user_up2 SPEED
	db -1

	db EFFECT_TAIL_GLOW ; +3
	user_up2 SP_ATTACK
	user_up SP_ATTACK
	db -1

	db EFFECT_COTTON_GUARD ; +3
	user_up2 DEFENSE
	user_up DEFENSE
	db -1

	db EFFECT_TICKLE
	foe_down ATTACK
	foe_down DEFENSE
	db -1

	db EFFECT_NOBLE_ROAR
	foe_down ATTACK
	foe_down SP_ATTACK
	db -1

	db EFFECT_SUPERPOWER
	user_down ATTACK
	user_down DEFENSE
	db -1

	db EFFECT_CLOSE_COMBAT
	user_down DEFENSE
	user_down SP_DEFENSE
	db -1

	db EFFECT_PSYCHO_BOOST
	user_down2 SP_ATTACK
	db -1

	db EFFECT_LEAF_STORM
	user_down2 SP_ATTACK
	db -1

	db EFFECT_HAMMER_ARM
	user_down SPEED
	db -1

	db EFFECT_METEOR_MASH ; (effect chance)
	user_up ATTACK
	db -1

	db EFFECT_CHARGE_BEAM ; (effect chance)
	user_up SP_ATTACK
	db -1

	db EFFECT_FLAME_CHARGE
	user_up SPEED
	db -1

	db EFFECT_POWER_UP_PUNCH
	user_up ATTACK
	db -1

	db EFFECT_ACID_SPRAY
	foe_down2 SP_DEFENSE
	db -1

	db EFFECT_MEMENTO
	foe_down2 ATTACK
	foe_down2 SP_ATTACK
	db -1

	db -1 ; end
