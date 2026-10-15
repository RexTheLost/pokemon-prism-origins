; hack: battle script commands added for the new moves. They live in their own bank (the
; "Effect Commands" bank is full); DoMove dispatches commands from FIRST_HACK_COMMAND on to
; DoHackBattleCommand. Routines from the "Effect Commands" bank are reached with farcall.

DoHackBattleCommand:
; Run hack battle command e.
	ld a, e
	sub FIRST_HACK_COMMAND
	add a
	ld e, a
	ld d, 0
	ld hl, HackBattleCommandPointers
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	jp hl

HackBattleCommandPointers:
; entries correspond to the commands from FIRST_HACK_COMMAND on (macros/scripts/battle_commands.asm)
	table_width 2
	dw BattleCommand_StatChanges
	assert_table_length NUM_HACK_COMMANDS

BattleCommand_StatChanges:
; Apply the stat changes listed for this move's effect in StatChangeEffects:
; the user's or the foe's stats go up or down, one by one, with their messages.
; Nothing happens if the move missed, or if its effect chance failed.
	ld a, [wAttackMissed]
	and a
	ret nz
	ld a, [wEffectFailed]
	and a
	ret nz

	ld a, BATTLE_VARS_MOVE_EFFECT
	call GetBattleVar
	ld b, a
	ld hl, StatChangeEffects
.find
	ld a, [hli]
	cp -1
	ret z
	cp b
	jr z, .loop
.skip
	ld a, [hli]
	cp -1
	jr nz, .skip
	jr .find

.loop
	ld a, [hli]
	cp -1
	ret z
	push hl
	call .Apply
	pop hl
	jr .loop

.Apply:
	ld c, a
	and STATCHANGE_STAT_MASK | STATCHANGE_SHARPLY
	ld [wLoweredStat], a
	xor a
	ld [wFailedMessage], a
	bit STATCHANGE_FOE_F, c
	jr nz, .foe
	bit STATCHANGE_DOWN_F, c
	jr nz, .user_down

; Raise the user's stat (through the stat-raising commands, which handle the details)
	ld a, c
	and STATCHANGE_STAT_MASK
	bit STATCHANGE_SHARPLY_F, c
	jr z, .got_up_index
	add NUM_LEVEL_STATS - 1 ; skip ABILITY
.got_up_index
	add a
	ld e, a
	ld d, 0
	ld hl, .StatUpCommands
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ld a, BANK(BattleCommand_AttackUp)
	rst FarCall
	farcall BattleCommand_StatUpMessage
	jr .fail_text_up

.user_down
; Lower the user's own stat (like Curse does), with no Mist or Substitute checks
	farcall LowerStatFromLoweredStat
	farcall BattleCommand_SwitchTurn
	farcall BattleCommand_StatDownMessage
	farcall BattleCommand_SwitchTurn
	ret

.foe
; Lower the foe's stat, as the stat-lowering moves do
	farcall StatDownFromLoweredStat
	farcall BattleCommand_StatDownMessage
; Status moves say why a stat didn't change
	call .IsStatusMove
	ret nz
	farcall BattleCommand_StatDownFailText
	ret

.fail_text_up
	ld a, [wFailedMessage]
	cp 2 ; can't go any higher
	ret nz
	call .IsStatusMove
	ret nz
	farcall BattleCommand_StatUpFailText
	ret

.IsStatusMove:
; Return z if the current move doesn't deal damage.
	ld a, BATTLE_VARS_MOVE_POWER
	call GetBattleVar
	and a
	ret

.StatUpCommands:
	dw BattleCommand_AttackUp
	dw BattleCommand_DefenseUp
	dw BattleCommand_SpeedUp
	dw BattleCommand_SpecialAttackUp
	dw BattleCommand_SpecialDefenseUp
	dw BattleCommand_AccuracyUp
	dw BattleCommand_EvasionUp
	dw BattleCommand_AttackUp2
	dw BattleCommand_DefenseUp2
	dw BattleCommand_SpeedUp2
	dw BattleCommand_SpecialAttackUp2
	dw BattleCommand_SpecialDefenseUp2
	dw BattleCommand_AccuracyUp2
	dw BattleCommand_EvasionUp2

INCLUDE "data/moves/stat_change_effects.asm"
