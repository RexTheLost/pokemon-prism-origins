; hack: the Scarlet/Violet TM moves (tools/hack/sv_tms.py; HACK.txt, "Scarlet/Violet TMs"):
; terrains, Trick Room, Gravity, Tailwind, Taunt, Throat Chop, Heal Block, Uproar, hazards,
; switching moves (U-turn, Coaching, Helping Hand), Fling, Bug Bite and the rest, with the
; engine hooks they need (called from core.asm and effect_commands.asm).
; Player/enemy pairs of WRAM bytes: the enemy's follows the player's (ram/wram.asm).

; ---------------------------------------------------------------- helpers

HackUserByte:
; hl = player byte -> the user's
	ldh a, [hBattleTurn]
	and a
	ret z
	inc hl
	ret

HackFoeByte:
; hl = player byte -> the foe's
	ldh a, [hBattleTurn]
	and a
	ret nz
	inc hl
	ret

CpHLDE:
	ld a, h
	cp d
	ret nz
	ld a, l
	cp e
	ret

HackCurMoveIs:
; z if the current move's number is de. Preserves bc, hl.
	push bc
	push hl
	ld a, BATTLE_VARS_MOVE
	call GetBattleVar
	call GetMoveIndexFromID
	call CpHLDE
	pop hl
	pop bc
	ret

HackMoveIdIs:
; z if move a's number is de. Preserves bc, hl.
	push bc
	push hl
	call GetMoveIndexFromID
	call CpHLDE
	pop hl
	pop bc
	ret

HackFailed:
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

HackFailedEndMove:
	call HackFailed
	farcall EndMoveEffect
	ret

HackAnimText:
; animate the move, then print text hl
	push hl
	farcall AnimateCurrentMove
	pop hl
	jp BattleTextbox

UserIsGrounded:
; carry if the user is on the ground (not Flying-type, or Gravity, or Smack Down)
	ld hl, wBattleMonType1
	ld de, wPlayerHackStatus
	ldh a, [hBattleTurn]
	and a
	jr z, IsGroundedHLDE
	ld hl, wEnemyMonType1
	ld de, wEnemyHackStatus
	jr IsGroundedHLDE

FoeIsGrounded:
	ld hl, wEnemyMonType1
	ld de, wEnemyHackStatus
	ldh a, [hBattleTurn]
	and a
	jr z, IsGroundedHLDE
	ld hl, wBattleMonType1
	ld de, wPlayerHackStatus
IsGroundedHLDE:
	ld a, [wGravityCount]
	and a
	jr nz, .yes
	ld a, [de]
	bit HACKSTAT_GROUNDED, a
	jr nz, .yes
	ld a, [hli]
	cp FLYING
	jr z, .no
	ld a, [hl]
	cp FLYING
	jr z, .no
.yes
	scf
	ret
.no
	and a
	ret

HackMoveInList:
; carry if move b is in the list of move numbers hl (dw ..., -1). Preserves bc.
	push bc
	push de
	push hl
	ld a, b
	call GetMoveIndexFromID
	ld d, h
	ld e, l
	pop hl
.loop
	ld a, [hli]
	ld c, a
	ld a, [hli]
	ld b, a
	and c
	inc a
	jr z, .no
	ld a, b
	cp d
	jr nz, .loop
	ld a, c
	cp e
	jr nz, .loop
	pop de
	pop bc
	scf
	ret
.no
	pop de
	pop bc
	and a
	ret

HackGetMovePriority:
; a = the priority of move a (as GetMovePriority in core.asm)
	ld b, a
	push bc
	call GetHackMovePriority
	ld a, c
	pop bc
	ret c
	ld l, b
	ld a, MOVE_EFFECT
	call GetMoveAttribute
	ld b, a
	ld hl, MoveEffectPriorities
.loop
	ld a, BANK(MoveEffectPriorities)
	call GetFarByte
	inc hl
	cp -1
	jr z, .base
	cp b
	jr z, .found
	inc hl
	jr .loop
.found
	ld a, BANK(MoveEffectPriorities)
	jp GetFarByte
.base
	ld a, BASE_PRIORITY
	ret

MulDamage:
; wCurDamage = wCurDamage * b / c. Preserves de.
	push de
	ld hl, wCurDamage
	xor a
	ldh [hMultiplicand + 0], a
	ld a, [hli]
	ldh [hMultiplicand + 1], a
	ld a, [hl]
	ldh [hMultiplicand + 2], a
	ld a, b
	ldh [hMultiplier], a
	push bc
	call Multiply
	pop bc
	ld a, c
	ldh [hDivisor], a
	ld b, 4
	call Divide
	ldh a, [hQuotient + 1]
	and a
	ld a, $ff
	jr nz, .max
	ldh a, [hQuotient + 2]
	ld [wCurDamage], a
	ldh a, [hQuotient + 3]
	ld [wCurDamage + 1], a
	pop de
	ret
.max
	ld [wCurDamage], a
	ld [wCurDamage + 1], a
	pop de
	ret

HackMarkItemUsedUp:
; The user's held item stops working for the rest of the battle.
	ld hl, wPlayerItemsUsedUp
	ld a, [wCurBattleMon]
	ld b, a
	ldh a, [hBattleTurn]
	and a
	jr z, .go
	ld hl, wEnemyItemsUsedUp
	ld a, [wCurOTMon]
	ld b, a
.go
	ld a, 1
	inc b
.shift
	dec b
	jr z, .set
	add a
	jr .shift
.set
	or [hl]
	ld [hl], a
	ret

HackUserItem:
; a = the user's held item, or 0 if none or it doesn't work any more
	ld hl, wBattleMonItem
	ld de, wPlayerItemsUsedUp
	ld a, [wCurBattleMon]
	ld c, a
	ldh a, [hBattleTurn]
	and a
	jr z, HackItemOf
	ld hl, wEnemyMonItem
	ld de, wEnemyItemsUsedUp
	ld a, [wCurOTMon]
	ld c, a
	jr HackItemOf

HackFoeItem:
	ld hl, wEnemyMonItem
	ld de, wEnemyItemsUsedUp
	ld a, [wCurOTMon]
	ld c, a
	ldh a, [hBattleTurn]
	and a
	jr z, HackItemOf
	ld hl, wBattleMonItem
	ld de, wPlayerItemsUsedUp
	ld a, [wCurBattleMon]
	ld c, a
HackItemOf:
	ld a, [de]
	inc c
.shift
	dec c
	jr z, .got
	rrca
	jr .shift
.got
	and 1
	ld a, 0
	ret nz
	ld a, [hl]
	ret

HackItemUsedUp::
; From GetUserItem/GetOpponentItem: b = 0 if item b at hl (wBattleMonItem or wEnemyMonItem)
; doesn't work any more (Fling, Bug Bite).
	ld de, wPlayerItemsUsedUp
	ld a, [wCurBattleMon]
	ld c, a
	ld a, l
	cp LOW(wBattleMonItem)
	jr nz, .enemy
	ld a, h
	cp HIGH(wBattleMonItem)
	jr z, .go
.enemy
	ld de, wEnemyItemsUsedUp
	ld a, [wCurOTMon]
	ld c, a
.go
	ld a, [de]
	inc c
.shift
	dec c
	jr z, .got
	rrca
	jr .shift
.got
	and 1
	ret z
	ld b, 0
	ret

; ---------------------------------------------------------------- engine hooks

HackTurnStart::
; core.asm, BattleTurn: before the move order. Clears this turn's flags; Focus Punch.
	xor a
	ld [wPlayerTurnFlags], a
	ld [wEnemyTurnFlags], a
	ld a, [wBattlePlayerAction]
	and a
	jr nz, .enemy
	ld a, [wCurPlayerMove]
	ld de, FOCUS_PUNCH
	call HackMoveIdIs
	jr nz, .enemy
	call SetPlayerTurn
	call .Focus
.enemy
	ld a, [wCurEnemyMove]
	ld de, FOCUS_PUNCH
	call HackMoveIdIs
	ret nz
	call SetEnemyTurn
.Focus:
	ld hl, wPlayerHackStatus
	call HackUserByte
	set HACKSTAT_FOCUS, [hl]
	ld hl, .TighteningText
	jp BattleTextbox

.TighteningText:
	text "<USER>"
	line "is tightening its"
	cont "focus!"
	prompt

HackBeforeMove::
; effect_commands.asm, DoTurn: right before the move's effect script. Sets wTurnEnded if the
; move can't be used (Focus Punch after a hit, Taunt, Throat Chop, Heal Block, Gravity,
; Imprison, Psychic Terrain).
	ld hl, wPlayerLastMoveFlags
	call HackUserByte
	ld a, [hl]
	res LASTMOVE_FAILED, a
	bit THISMOVE_FAILED, a
	jr z, .last_ok
	set LASTMOVE_FAILED, a
.last_ok
	res THISMOVE_FAILED, a
	ld [hl], a
	ld hl, wPlayerTurnFlags
	call HackUserByte
	ld b, [hl]
	set TURNFLAG_MOVED, [hl]
	; Focus Punch: lost its focus if hit first this turn
	ld de, FOCUS_PUNCH
	call HackCurMoveIs
	jr nz, .not_focus
	bit TURNFLAG_DAMAGED, b
	jr z, .not_focus
	ld hl, .LostFocusText
	jr .cant

.not_focus
	ld a, BATTLE_VARS_MOVE
	call GetBattleVar
	ld b, a
	call HackMoveBlocked
	jr c, .cant
	call .PsychicTerrain
	ret nc
.cant
	call BattleTextbox
	ld hl, wPlayerLastMoveFlags
	call HackUserByte
	set THISMOVE_FAILED, [hl]
	ld a, 1
	ld [wTurnEnded], a
	ret

.PsychicTerrain:
; carry and hl = text if Psychic Terrain stops this priority move
	ld a, [wTerrain]
	cp TERRAIN_PSYCHIC
	jr nz, .ok
	ld a, BATTLE_VARS_MOVE
	call GetBattleVar
	call HackGetMovePriority
	cp BASE_PRIORITY + 1
	jr c, .ok
	ld a, BATTLE_VARS_MOVE_EFFECT
	call GetBattleVar
	ld hl, .SelfEffects
	ld de, 1
	call IsInArray
	jr c, .ok
	call FoeIsGrounded
	jr nc, .ok
	ld hl, .PsychicTerrainText
	scf
	ret
.ok
	and a
	ret

.SelfEffects:
	db EFFECT_PROTECT
	db EFFECT_ENDURE
	db EFFECT_HELPING_HAND
	db -1

.LostFocusText:
	text "<USER>"
	line "lost its focus and"
	cont "couldn't move!"
	prompt

.PsychicTerrainText:
	text "<TARGET>"
	line "is protected by"
	cont "PSYCHIC TERRAIN!"
	prompt

HackMoveBlocked:
; carry and hl = text if the user can't use move b now (Taunt, Throat Chop, Heal Block,
; Gravity, Imprison). Doesn't print. Preserves b.
	; Taunt: no status moves
	ld hl, wPlayerTauntCount
	call HackUserByte
	ld a, [hl]
	and a
	jr z, .no_taunt
	ld l, b
	ld a, MOVE_CATEGORY
	call GetMoveAttribute
	cp STATUS
	jr nz, .no_taunt
	ld hl, .TauntText
	scf
	ret
.no_taunt
	; Throat Chop: no sound moves
	ld hl, wPlayerThroatChopCount
	call HackUserByte
	ld a, [hl]
	and a
	jr z, .no_throat
	ld hl, SoundMoves
	call HackMoveInList
	ld hl, .ThroatChopText
	ret c
.no_throat
	; Heal Block: no healing moves
	ld hl, wPlayerHealBlockCount
	call HackUserByte
	ld a, [hl]
	and a
	jr z, .no_heal_block
	ld l, b
	ld a, MOVE_EFFECT
	call GetMoveAttribute
	push bc
	ld hl, .HealingEffects
	ld de, 1
	call IsInArray
	pop bc
	ld hl, .HealBlockText
	ret c
.no_heal_block
	; Gravity: no moves in the air
	ld a, [wGravityCount]
	and a
	jr z, .no_gravity
	ld hl, .GravityMoves
	call HackMoveInList
	ld hl, .GravityText
	ret c
.no_gravity
	; Imprison: not the moves the foe knows
	ld hl, wPlayerHackStatus
	call HackFoeByte
	bit HACKSTAT_IMPRISON, [hl]
	jr z, .ok
	ld hl, wEnemyMonMoves
	ldh a, [hBattleTurn]
	and a
	jr z, .got_foe_moves
	ld hl, wBattleMonMoves
.got_foe_moves
	ld c, NUM_MOVES
.imprison_loop
	ld a, [hli]
	and a
	jr z, .ok
	cp b
	jr z, .sealed
	dec c
	jr nz, .imprison_loop
.ok
	and a
	ret
.sealed
	ld hl, .ImprisonText
	scf
	ret

.HealingEffects:
	db EFFECT_HEAL
	db EFFECT_MORNING_SUN
	db EFFECT_SYNTHESIS
	db EFFECT_MOONLIGHT
	db EFFECT_STRENGTH_SAP
	db EFFECT_LEECH_HIT
	db EFFECT_DREAM_EATER
	db -1

.GravityMoves:
	dw FLY
	dw BOUNCE
	dw HI_JUMP_KICK
	dw JUMP_KICK
	dw SPLASH
	dw -1

.TauntText:
	text "<USER>"
	line "can't use that"
	cont "after the taunt!"
	prompt

.ThroatChopText:
	text "<USER>"
	line "can't use sound"
	cont "moves now!"
	prompt

.HealBlockText:
	text "<USER>"
	line "can't use healing"
	cont "moves now!"
	prompt

.GravityText:
	text "<USER>"
	line "can't use that in"
	cont "the gravity!"
	prompt

.ImprisonText:
	text "<USER>"
	line "can't use the"
	cont "sealed move!"
	prompt

SoundMoves:
	dw GROWL
	dw ROAR
	dw SING
	dw SUPERSONIC
	dw SCREECH
	dw SNORE
	dw PERISH_SONG
	dw HEAL_BELL
	dw UPROAR
	dw HYPER_VOICE
	dw METAL_SOUND
	dw BUG_BUZZ
	dw DISARMING_VOICE
	dw SNARL
	dw NOBLE_ROAR
	dw BOOMBURST
	dw ROUND_M
	dw ECHOED_VOICE
	dw ALLURING_VOICE
	dw PSYCHIC_NOISE
	dw -1

HackCheckSelectable::
; core.asm, MoveSelectionScreen: carry (and the reason printed) if the player can't pick the
; move under the cursor (wMenuCursorY, from 0).
	ld a, [wMenuCursorY]
	ld c, a
	ld b, 0
	ld hl, wBattleMonMoves
	add hl, bc
	ld b, [hl]
	ldh a, [hBattleTurn]
	push af
	xor a
	ldh [hBattleTurn], a
	call HackMoveBlocked
	jr nc, .ok
	call BattleTextbox
	pop af
	ldh [hBattleTurn], a
	scf
	ret
.ok
	pop af
	ldh [hBattleTurn], a
	and a
	ret

HackPlayerHasUsableMoves::
; core.asm, CheckPlayerHasUsableMoves: carry if the player has a move with PP that isn't
; disabled and that HackMoveBlocked allows (else the player uses Struggle).
	ldh a, [hBattleTurn]
	push af
	xor a
	ldh [hBattleTurn], a
	ld hl, wBattleMonMoves
	ld de, wBattleMonPP
	ld c, 0
.loop
	ld a, [hl]
	and a
	jr z, .none
	ld a, [de]
	and PP_MASK
	jr z, .next
	ld a, [wPlayerDisableCount]
	and a
	jr z, .not_disabled
	swap a
	and $f
	dec a
	cp c
	jr z, .next
.not_disabled
	push hl
	push de
	push bc
	ld b, [hl]
	call HackMoveBlocked
	pop bc
	pop de
	pop hl
	jr nc, .usable
.next
	inc hl
	inc de
	inc c
	ld a, c
	cp NUM_MOVES
	jr c, .loop
.none
	pop af
	ldh [hBattleTurn], a
	and a
	ret
.usable
	pop af
	ldh [hBattleTurn], a
	scf
	ret

HackAIScoreBlockedMoves::
; ai/move.asm, AIChooseMove: the moves the enemy can't use now get a bad score (80).
	ldh a, [hBattleTurn]
	push af
	ld a, 1
	ldh [hBattleTurn], a
	ld hl, wEnemyMonMoves
	ld de, wEnemyAIMoveScores
	ld c, NUM_MOVES
.loop
	ld a, [hli]
	and a
	jr z, .done
	push hl
	push de
	push bc
	ld b, a
	call HackMoveBlocked
	pop bc
	pop de
	pop hl
	jr nc, .next
	ld a, 80
	ld [de], a
.next
	inc de
	dec c
	jr nz, .loop
.done
	pop af
	ldh [hBattleTurn], a
	ret

HackSpeedOrder::
; core.asm, DetermineMoveOrder: compare speeds (Tailwind doubles a side's, Trick Room turns
; the order around). z: tie; else carry if the player goes first.
	ld hl, wBattleMonSpeed
	ld a, [hli]
	ld d, a
	ld e, [hl]
	ld a, [wPlayerTailwindCount]
	and a
	jr z, .player_done
	sla e
	rl d
.player_done
	ld hl, wEnemyMonSpeed
	ld a, [hli]
	ld b, a
	ld c, [hl]
	ld a, [wEnemyTailwindCount]
	and a
	jr z, .enemy_done
	sla c
	rl b
.enemy_done
	ld a, d
	cp b
	jr nz, .different
	ld a, e
	cp c
	ret z
.different
	push af
	ld a, [wTrickRoomCount]
	and a
	jr nz, .trick_room
	pop af
	ccf
	ret
.trick_room
	pop af
	ret

HackDamageModifiers::
; effect_commands.asm, BattleCommand_Stab (with the weather's): terrains, Charge, Helping
; Hand, snow, Expanding Force, Misty Explosion. wCurType = the move's type.
	ld a, [wCurType]
	ld d, a
	; Charge: the next Electric move x2
	ld a, d
	cp ELECTRIC
	jr nz, .no_charge
	ld hl, wPlayerHackStatus
	call HackUserByte
	bit HACKSTAT_CHARGED, [hl]
	jr z, .no_charge
	res HACKSTAT_CHARGED, [hl]
	lb bc, 2, 1
	call MulDamage
.no_charge
	; Helping Hand: x1.5
	ld hl, wPlayerHackStatus
	call HackUserByte
	bit HACKSTAT_HELPING_HAND, [hl]
	jr z, .no_help
	res HACKSTAT_HELPING_HAND, [hl]
	lb bc, 3, 2
	call MulDamage
.no_help
	; Snow: ICE types take 2/3 from physical moves (x1.5 Defense)
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	jr nz, .no_snow
	ld a, [wPlayerMoveStructCategory]
	ld hl, wEnemyMonType1
	ldh a, [hBattleTurn]
	and a
	jr z, .snow_got
	ld hl, wBattleMonType1
.snow_got
	ld a, [hli]
	cp ICE
	jr z, .snow_ice
	ld a, [hl]
	cp ICE
	jr nz, .no_snow
.snow_ice
	ld a, [wPlayerMoveStructCategory]
	ld b, a
	ldh a, [hBattleTurn]
	and a
	jr z, .snow_cat
	ld a, [wEnemyMoveStructCategory]
	ld b, a
.snow_cat
	ld a, b
	cp PHYSICAL
	jr nz, .no_snow
	lb bc, 2, 3
	call MulDamage
.no_snow
	ld a, [wTerrain]
	and a
	ret z
	ld e, a
	push de
	call UserIsGrounded
	pop de
	jr nc, .defender
	ld a, e
	cp TERRAIN_PSYCHIC
	jr nz, .not_psychic
	ld de, EXPANDING_FORCE
	call HackCurMoveIs
	ld a, [wCurType]
	ld d, a
	ld e, TERRAIN_PSYCHIC
	jr nz, .psychic_type
	lb bc, 3, 2
	call MulDamage
.psychic_type
	ld a, d
	cp PSYCHIC_TYPE
	jr nz, .defender
	jr .x13

.not_psychic
	cp TERRAIN_MISTY
	jr nz, .not_misty
	ld de, MISTY_EXPLOSION
	call HackCurMoveIs
	ld a, [wCurType]
	ld d, a
	ld e, TERRAIN_MISTY
	jr nz, .defender
	lb bc, 3, 2
	call MulDamage
	jr .defender

.not_misty
	cp TERRAIN_GRASSY
	jr nz, .not_grassy
	ld a, d
	cp GRASS
	jr nz, .defender
	jr .x13

.not_grassy
	; electric
	ld a, d
	cp ELECTRIC
	jr nz, .defender
.x13
	lb bc, 13, 10
	call MulDamage
.defender
	push de
	call FoeIsGrounded
	pop de
	ret nc
	ld a, e
	cp TERRAIN_MISTY
	jr nz, .not_misty_def
	ld a, d
	cp DRAGON
	ret nz
	lb bc, 1, 2
	jp MulDamage

.not_misty_def
	cp TERRAIN_GRASSY
	ret nz
	ld a, BATTLE_VARS_MOVE
	call GetBattleVar
	ld b, a
	ld hl, .GroundShakers
	call HackMoveInList
	ret nc
	lb bc, 1, 2
	jp MulDamage

.GroundShakers:
	dw EARTHQUAKE
	dw BULLDOZE
	dw MAGNITUDE
	dw -1

HackGroundedFoeTypes::
; effect_commands.asm, BattleCommand_Stab: d, e = the foe's types. A Flying-type foe brought
; down (Gravity, Smack Down) can be hit by Ground moves.
	ld a, BATTLE_VARS_MOVE_TYPE
	call GetBattleVar
	cp GROUND
	ret nz
	ld a, [wGravityCount]
	and a
	jr nz, .grounded
	ld hl, wPlayerHackStatus
	call HackFoeByte
	bit HACKSTAT_GROUNDED, [hl]
	ret z
.grounded
	ld a, d
	cp FLYING
	jr nz, .check_e
	ld d, e
.check_e
	ld a, e
	cp FLYING
	jr nz, .check_both
	ld e, d
.check_both
	ld a, d
	cp FLYING
	ret nz
	ld d, NORMAL
	ld e, NORMAL
	ret

HackSureHit::
; effect_commands.asm, BattleCommand_CheckHit: carry if the move can't miss now (Blizzard
; in snow).
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	jr nz, .no
	ld de, BLIZZARD
	call HackCurMoveIs
	jr nz, .no
	scf
	ret
.no
	and a
	ret

HackGravityAccuracy::
; effect_commands.asm, BattleCommand_CheckHit: Gravity: accuracy x5/3.
	ld a, [wGravityCount]
	and a
	ret z
	ld hl, wPlayerMoveStruct + MOVE_ACC
	ldh a, [hBattleTurn]
	and a
	jr z, .got
	ld hl, wEnemyMoveStruct + MOVE_ACC
.got
	ld a, [hl]
	ld c, a
	ld b, 0
	ld d, b
	ld e, c
	; bc = acc * 5
	sla c
	rl b
	sla c
	rl b
	ld a, c
	add e
	ld c, a
	ld a, b
	adc d
	ld b, a
	; / 3
	ld de, 0
.div
	ld a, c
	sub 3
	ld c, a
	ld a, b
	sbc 0
	ld b, a
	jr c, .done
	inc de
	jr .div
.done
	ld a, d
	and a
	ld a, $ff
	jr nz, .store
	ld a, e
.store
	ld [hl], a
	ret

HackStatsRose::
; BattleCommand_StatUpMessage: the user's stats rose this turn
	ld hl, wPlayerTurnFlags
	call HackUserByte
	set TURNFLAG_STATS_ROSE, [hl]
	ret

HackStatsFell::
; BattleCommand_StatDownMessage: the foe's stats fell this turn
	ld hl, wPlayerTurnFlags
	call HackFoeByte
	set TURNFLAG_STATS_FELL, [hl]
	ret

HackMoveFailed::
; BattleCommand_FailureText (a miss), AnimateFailedMove: the user's move failed
	push hl
	ld hl, wPlayerLastMoveFlags
	call HackUserByte
	set THISMOVE_FAILED, [hl]
	pop hl
	ret

HackTargetDamaged::
; BattleCommand_ApplyDamage: the foe was hit this turn (Focus Punch)
	ld hl, wPlayerTurnFlags
	call HackFoeByte
	set TURNFLAG_DAMAGED, [hl]
	ret

HackMistyTerrainProtects::
; SafeCheckSafeguard, BattleCommand_CheckSafeguard: nz if Misty Terrain protects the foe from
; status problems and confusion.
	ld a, [wTerrain]
	cp TERRAIN_MISTY
	jr nz, .no
	call FoeIsGrounded
	jr nc, .no
	or 1
	ret
.no
	xor a
	ret

HackSleepBlocked::
; BattleCommand_SleepTarget: carry (and the reason printed) if the foe can't fall asleep
; (an uproar, Electric Terrain).
	ld a, [wPlayerUproarCount]
	ld b, a
	ld a, [wEnemyUproarCount]
	or b
	ld hl, .UproarText
	jr nz, .blocked
	ld a, [wTerrain]
	cp TERRAIN_ELECTRIC
	jr nz, .ok
	call FoeIsGrounded
	ld hl, .ElectricText
	jr c, .blocked
.ok
	and a
	ret
.blocked
	push hl
	farcall AnimateFailedMove
	pop hl
	call BattleTextbox
	scf
	ret

.UproarText:
	text "But the uproar"
	line "prevents sleep!"
	prompt

.ElectricText:
	text "<TARGET>"
	line "is protected by"
	cont "ELECTRIC TERRAIN!"
	prompt

HackHealBlocked::
; core.asm, RestoreHP (heals the foe of hBattleTurn): carry if it can't heal (Heal Block)
	ld hl, wPlayerHealBlockCount
	call HackFoeByte
	ld a, [hl]
	and a
	ret z
	scf
	ret

HackClearHazards::
; Rapid Spin: also Stealth Rock and Toxic Spikes on the user's side
	ld hl, wPlayerHazards
	call HackUserByte
	ld a, [hl]
	and a
	ret z
	ld [hl], 0
	ld hl, .BlewAwayText
	jp BattleTextbox

.BlewAwayText:
	text "<USER>"
	line "blew away the"
	cont "hazards!"
	prompt

HackSwitchIn::
; core.asm, SpikesDamage (every switch-in, hBattleTurn = the side): clear what the last
; Pokémon had, then Stealth Rock and Toxic Spikes.
	xor a
	ld hl, wPlayerHackStatus
	call HackUserByte
	ld [hl], a
	ld hl, wPlayerTauntCount
	call HackUserByte
	ld [hl], a
	ld hl, wPlayerThroatChopCount
	call HackUserByte
	ld [hl], a
	ld hl, wPlayerHealBlockCount
	call HackUserByte
	ld [hl], a
	ld hl, wPlayerUproarCount
	call HackUserByte
	ld [hl], a
	ld hl, wPlayerLastMoveFlags
	call HackUserByte
	ld [hl], a
	; hazards on this side
	ld hl, wPlayerHazards
	call HackUserByte
	bit HAZARD_STEALTH_ROCK_F, [hl]
	call nz, .StealthRock
	ld hl, wPlayerHazards
	call HackUserByte
	ld a, [hl]
	and HAZARD_TOXIC_SPIKES_MASK
	ret z
	ld b, a
	push bc
	push hl
	call UserIsGrounded
	pop hl
	pop bc
	ret nc
	; a grounded Poison type takes them away
	ld de, wBattleMonType1
	ldh a, [hBattleTurn]
	and a
	jr z, .got_types
	ld de, wEnemyMonType1
.got_types
	ld a, [de]
	cp POISON
	jr z, .absorb
	cp STEEL
	ret z
	inc de
	ld a, [de]
	cp POISON
	jr z, .absorb
	cp STEEL
	ret z
	ld a, BATTLE_VARS_STATUS
	call GetBattleVarAddr
	ld a, [hl]
	and a
	ret nz
	ld [hl], 1 << PSN
	ld a, b
	cp 2
	jr c, .poisoned
	ld a, BATTLE_VARS_SUBSTATUS5
	call GetBattleVarAddr
	set SUBSTATUS_TOXIC, [hl]
	xor a
	ld hl, wPlayerToxicCount
	ld b, a
	ldh a, [hBattleTurn]
	and a
	jr z, .toxic_count
	ld hl, wEnemyToxicCount
.toxic_count
	ld [hl], b
.poisoned
	call UpdateUserInParty
	call RefreshBattleHuds
	ld hl, .PoisonedText
	jp BattleTextbox

.absorb
	ld a, [hl]
	and ~HAZARD_TOXIC_SPIKES_MASK
	ld [hl], a
	ld hl, .AbsorbedText
	jp BattleTextbox

.StealthRock:
; 1/8 of max HP, doubled or halved for each of its types weak or resistant to ROCK
	ld hl, wBattleMonType1
	ldh a, [hBattleTurn]
	and a
	jr z, .rock_types
	ld hl, wEnemyMonType1
.rock_types
	ld a, [hli]
	ld d, a
	ld e, [hl]
	ld b, 3 ; shift: 1/8
	ld a, d
	call .RockOn
	ld a, e
	cp d
	call nz, .RockOn
	ld a, b
	push af
	ld hl, .StealthRockText
	call BattleTextbox
	farcall GetMaxHP
	pop af
	and a
	jr z, .shifted
.shift
	srl b
	rr c
	dec a
	jr nz, .shift
.shifted
	ld a, b
	or c
	jr nz, .hurt
	inc c
.hurt
	farcall SubtractHPFromUser
	ret

.RockOn:
; b +- 1 by ROCK's effectiveness against type a
	push de
	ld e, a
	ld hl, TypeMatchups
.rock_loop
	ld a, BANK(TypeMatchups)
	call GetFarByte
	inc hl
	cp -1
	jr z, .rock_done
	cp -2
	jr z, .rock_loop
	cp ROCK
	jr nz, .rock_skip
	ld a, BANK(TypeMatchups)
	call GetFarByte
	cp e
	jr nz, .rock_skip
	inc hl
	ld a, BANK(TypeMatchups)
	call GetFarByte
	cp SUPER_EFFECTIVE
	jr z, .weak
	cp NOT_VERY_EFFECTIVE
	jr nz, .rock_done
	inc b
	jr .rock_done
.weak
	dec b
	jr .rock_done
.rock_skip
	inc hl
	inc hl
	jr .rock_loop
.rock_done
	pop de
	ret

.StealthRockText:
	text "Pointed stones"
	line "dug into"
	cont "<USER>!"
	prompt

.PoisonedText:
	text "<USER>"
	line "was poisoned by"
	cont "the spikes!"
	prompt

.AbsorbedText:
	text "The poison spikes"
	line "disappeared!"
	prompt

HackSwitchPrep::
; BattleCommand_BatonPass, before the next Pokémon comes in: U-turn, Coaching and Helping
; Hand pass nothing (stat changes and the rest are reset as for a normal switch).
	ld a, [wHackSwitchMode]
	and a
	ret z
	ldh a, [hBattleTurn]
	and a
	jr nz, .enemy
	farcall ResetPlayerStatLevels
	farcall NewBattleMonStatus
	ret
.enemy
	farcall ResetEnemyStatLevels
	farcall NewEnemyMonStatus
	ret

HackSwitchDone::
; BattleCommand_BatonPass, after the next Pokémon came in
	ld a, [wHackSwitchMode]
	push af
	xor a
	ld [wHackSwitchMode], a
	pop af
	cp SWITCHMODE_COACHING
	jr z, .coaching
	cp SWITCHMODE_HELPING_HAND
	ret nz
	ld hl, wPlayerHackStatus
	call HackUserByte
	set HACKSTAT_HELPING_HAND, [hl]
	ld hl, .CheeredText
	jp BattleTextbox
.coaching
	jp CoachingBoosts

.CheeredText:
	text "<USER>"
	line "is ready to help!"
	prompt

HackFieldResidual:
; From HandleHackResidualEffects (between turns)
	ld a, [wTerrain]
	cp TERRAIN_GRASSY
	jr nz, .no_grass
	call SetPlayerTurn
	call .GrassHeal
	call SetEnemyTurn
	call .GrassHeal
.no_grass
	ld a, [wPlayerUproarCount]
	ld b, a
	ld a, [wEnemyUproarCount]
	or b
	jr z, .no_uproar
	call SetPlayerTurn
	call HackWakeUp
	call SetEnemyTurn
	call HackWakeUp
.no_uproar
	ld hl, wTerrainCount
	ld de, .TerrainEndText
	call .Count
	ld a, [wTerrainCount]
	and a
	jr nz, .terrain_on
	ld [wTerrain], a
.terrain_on
	ld hl, wTrickRoomCount
	ld de, .TrickRoomEndText
	call .Count
	ld hl, wGravityCount
	ld de, .GravityEndText
	call .Count
	call SetPlayerTurn
	call .Side
	call SetEnemyTurn
.Side:
	ld hl, wPlayerTailwindCount
	call HackUserByte
	ld de, .TailwindEndText
	call .Count
	ld hl, wPlayerTauntCount
	call HackUserByte
	ld de, .TauntEndText
	call .Count
	ld hl, wPlayerHealBlockCount
	call HackUserByte
	ld de, .HealBlockEndText
	call .Count
	; the uproar ends after its last turn
	ld hl, wPlayerUproarCount
	call HackUserByte
	ld a, [hl]
	cp 1
	jr nz, .uproar_done
	ld a, BATTLE_VARS_SUBSTATUS3
	call GetBattleVar
	bit SUBSTATUS_RAMPAGE, a
	jr nz, .uproar_done
	ld [hl], 0
	ld hl, .CalmedText
	call BattleTextbox
.uproar_done
	ld hl, wPlayerThroatChopCount
	call HackUserByte
	ld a, [hl]
	and a
	ret z
	dec [hl]
	ret

.CalmedText:
	text "<USER>"
	line "calmed down."
	prompt

.Count:
; count down [hl]; text de when it runs out
	ld a, [hl]
	and a
	ret z
	dec [hl]
	ret nz
	ld h, d
	ld l, e
	jp BattleTextbox

.GrassHeal:
	push de
	call UserIsGrounded
	pop de
	ret nc
	ld hl, wBattleMonHP
	ldh a, [hBattleTurn]
	and a
	jr z, .got_hp
	ld hl, wEnemyMonHP
.got_hp
	ld a, [hli]
	ld b, a
	ld a, [hli]
	ld c, a
	or b
	ret z
	ld a, [hli]
	cp b
	jr nz, .heal
	ld a, [hl]
	cp c
	ret z
.heal
	farcall SwitchTurnCore
	call HackHealBlocked
	push af
	farcall SwitchTurnCore
	pop af
	ret c
	farcall GetSixteenthMaxHP
	farcall SwitchTurnCore
	farcall RestoreHP
	farcall SwitchTurnCore
	ld hl, .GrassHealText
	jp BattleTextbox

.GrassHealText:
	text "<USER>"
	line "restored HP with"
	cont "the grass!"
	prompt

.TerrainEndText:
	text "The battlefield"
	line "is normal again!"
	prompt

.TrickRoomEndText:
	text "The twisted"
	line "dimensions are"
	cont "normal again!"
	prompt

.GravityEndText:
	text "Gravity returned"
	line "to normal!"
	prompt

.TailwindEndText:
	text "<USER>'s"
	line "tailwind petered"
	cont "out!"
	prompt

.TauntEndText:
	text "<USER>'s"
	line "taunt wore off!"
	prompt

.HealBlockEndText:
	text "<USER>"
	line "can heal again!"
	prompt

HackWakeUp:
; The user wakes up (an uproar)
	ld a, BATTLE_VARS_STATUS
	call GetBattleVarAddr
	ld a, [hl]
	and SLP_MASK
	ret z
	ld a, [hl]
	and ~SLP_MASK
	ld [hl], a
	call UpdateUserInParty
	call RefreshBattleHuds
	ld hl, .WokeText
	jp BattleTextbox

.WokeText:
	text "<USER>"
	line "woke up in the"
	cont "uproar!"
	prompt

; ---------------------------------------------------------------- battle commands

BattleCommand_UTurn:
; U-turn, Volt Switch, Flip Turn: after hitting, the user switches out (if it can)
	ld a, [wAttackMissed]
	and a
	ret nz
	call HackUserAndFoeAlive
	ret z
	ld a, SWITCHMODE_SWITCH
	jp HackSwitchUser

HackUserAndFoeAlive:
; nz if both have HP
	ld hl, wBattleMonHP
	ld a, [hli]
	or [hl]
	ret z
	ld hl, wEnemyMonHP
	ld a, [hli]
	or [hl]
	ret

HackSwitchUser:
; The user switches out the way mode a says (wHackSwitchMode). Carry if there's nothing to
; switch to.
	ld [wHackSwitchMode], a
	ldh a, [hBattleTurn]
	and a
	jr nz, .enemy
	farcall CheckAnyOtherAlivePartyMons
	jr z, .none
	jr .go
.enemy
	ld a, [wBattleMode]
	dec a
	jr z, .none
	farcall CheckAnyOtherAliveEnemyMons
	jr z, .none
.go
	farcall BattleCommand_BatonPass
	xor a
	ld [wHackSwitchMode], a
	ret
.none
	xor a
	ld [wHackSwitchMode], a
	scf
	ret

BattleCommand_Coaching:
; The user switches out and the next one gets +1 Attack and Defense; with nothing to switch
; to, the user gets them.
	ld hl, CoachingText
	call HackAnimText
	ld a, SWITCHMODE_COACHING
	call HackSwitchUser
	ret nc
CoachingBoosts:
	xor a
	ld [wFailedMessage], a
	ld [wLoweredStat], a
	farcall BattleCommand_AttackUp
	farcall BattleCommand_StatUpMessage
	xor a
	ld [wFailedMessage], a
	ld a, DEFENSE
	ld [wLoweredStat], a
	farcall BattleCommand_DefenseUp
	farcall BattleCommand_StatUpMessage
	ret

CoachingText:
	text "<USER>"
	line "gives its team"
	cont "some advice!"
	prompt

BattleCommand_HelpingHand:
; The user switches out and the next one's next attack does x1.5
	ld a, SWITCHMODE_HELPING_HAND
	call HackSwitchUser
	ret nc
	jp HackFailed

BattleCommand_EndTerrain:
; Ice Spinner: ends the terrain after hitting
	ld a, [wAttackMissed]
	and a
	ret nz
	ld a, [wTerrain]
	and a
	ret z
	xor a
	ld [wTerrain], a
	ld [wTerrainCount], a
	ld hl, .EndedText
	jp BattleTextbox

.EndedText:
	text "The terrain"
	line "disappeared!"
	prompt

BattleCommand_PollenPuff:
; After hitting, the user heals 1/10 of its max HP
	ld a, [wAttackMissed]
	and a
	ret nz
	ld hl, wBattleMonHP
	ldh a, [hBattleTurn]
	and a
	jr z, .got_hp
	ld hl, wEnemyMonHP
.got_hp
	ld a, [hli]
	ld b, a
	ld a, [hli]
	ld c, a
	or b
	ret z
	ld a, [hli]
	cp b
	jr nz, .heal
	ld a, [hl]
	cp c
	ret z
.heal
	farcall SwitchTurnCore
	call HackHealBlocked
	push af
	farcall SwitchTurnCore
	pop af
	ret c
	farcall GetMaxHP
	; bc / 10
	ld de, 0
.div
	ld a, c
	sub 10
	ld c, a
	ld a, b
	sbc 0
	ld b, a
	jr c, .divided
	inc de
	jr .div
.divided
	ld b, d
	ld c, e
	ld a, b
	or c
	jr nz, .amount
	inc c
.amount
	farcall SwitchTurnCore
	farcall RestoreHP
	farcall SwitchTurnCore
	ld hl, .HealedText
	jp BattleTextbox

.HealedText:
	text "<USER>"
	line "restored some HP!"
	prompt

BattleCommand_Terrain:
; Psychic, Grassy, Misty or Electric Terrain for 5 turns (one terrain at a time)
	ld b, TERRAIN_PSYCHIC
	ld de, PSYCHIC_TERRAIN
	call HackCurMoveIs
	jr z, .got
	ld b, TERRAIN_GRASSY
	ld de, GRASSY_TERRAIN
	call HackCurMoveIs
	jr z, .got
	ld b, TERRAIN_MISTY
	ld de, MISTY_TERRAIN
	call HackCurMoveIs
	jr z, .got
	ld b, TERRAIN_ELECTRIC
.got
	ld a, [wTerrain]
	cp b
	jp z, HackFailed
	ld a, b
	ld [wTerrain], a
	ld a, TERRAIN_TURNS
	ld [wTerrainCount], a
	ld a, b
	dec a
	add a
	ld e, a
	ld d, 0
	ld hl, .Texts
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	jp HackAnimText

.Texts:
	dw .PsychicText
	dw .GrassyText
	dw .MistyText
	dw .ElectricText

.PsychicText:
	text "The battlefield"
	line "got weird!"
	prompt

.GrassyText:
	text "Grass grew to"
	line "cover the"
	cont "battlefield!"
	prompt

.MistyText:
	text "Mist swirled"
	line "around the"
	cont "battlefield!"
	prompt

.ElectricText:
	text "An electric"
	line "current ran across"
	cont "the battlefield!"
	prompt

BattleCommand_TrickRoom:
; 5 turns of the slower Pokémon moving first; using it again ends it
	ld a, [wTrickRoomCount]
	and a
	jr nz, .end
	ld a, TRICK_ROOM_TURNS
	ld [wTrickRoomCount], a
	ld hl, .TwistedText
	jp HackAnimText
.end
	xor a
	ld [wTrickRoomCount], a
	ld hl, .NormalText
	jp HackAnimText

.TwistedText:
	text "<USER>"
	line "twisted the"
	cont "dimensions!"
	prompt

.NormalText:
	text "The twisted"
	line "dimensions are"
	cont "normal again!"
	prompt

BattleCommand_SteelBeam:
; After hitting, the user loses half its max HP
	ld a, [wAttackMissed]
	and a
	ret nz
	ld hl, wBattleMonHP
	ldh a, [hBattleTurn]
	and a
	jr z, .got
	ld hl, wEnemyMonHP
.got
	ld a, [hli]
	or [hl]
	ret z
	farcall GetHalfMaxHP
	farcall SubtractHPFromUser
	ld hl, .HurtText
	jp BattleTextbox

.HurtText:
	text "<USER>"
	line "was hurt by the"
	cont "beam!"
	prompt

BattleCommand_StatsRoseGate:
; Burning Jealousy, Alluring Voice: the added effect only if the foe's stats rose this turn
	ld hl, wPlayerTurnFlags
	call HackFoeByte
	bit TURNFLAG_STATS_ROSE, [hl]
	ret nz
	ld a, 1
	ld [wEffectFailed], a
	ret

BattleCommand_Poltergeist:
; Fails if the foe holds no (working) item
	call HackFoeItem
	and a
	jp z, HackFailedEndMove
	ld [wNamedObjectIndex], a
	call GetItemName
	ld hl, .AboutToBeAttackedText
	jp BattleTextbox

.AboutToBeAttackedText:
	text "<TARGET>"
	line "is attacked by its"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	prompt

BattleCommand_UpperHand:
; Fails unless the foe chose a priority move this turn and hasn't moved yet
	ld hl, wPlayerTurnFlags
	call HackFoeByte
	bit TURNFLAG_MOVED, [hl]
	jp nz, HackFailedEndMove
	ld a, [wCurEnemyMove]
	ld hl, wEnemyIsSwitching
	ld b, a
	ldh a, [hBattleTurn]
	and a
	jr z, .got
	ld a, [wCurPlayerMove]
	ld b, a
	ld hl, wPlayerIsSwitching
.got
	ld a, [hl]
	and a
	jp nz, HackFailedEndMove
	ld a, b
	and a
	jp z, HackFailedEndMove
	inc a
	jp z, HackFailedEndMove
	ld a, b
	call HackGetMovePriority
	cp BASE_PRIORITY + 1
	jp c, HackFailedEndMove
	ret

BattleCommand_Imprison:
	ld hl, wPlayerHackStatus
	call HackUserByte
	bit HACKSTAT_IMPRISON, [hl]
	jp nz, HackFailed
	set HACKSTAT_IMPRISON, [hl]
	ld hl, .SealedText
	jp HackAnimText

.SealedText:
	text "<USER>"
	line "sealed its foe's"
	cont "shared moves!"
	prompt

BattleCommand_Gravity:
	ld a, [wGravityCount]
	and a
	jp nz, HackFailed
	ld a, GRAVITY_TURNS
	ld [wGravityCount], a
	ld hl, .GravityText
	jp HackAnimText

.GravityText:
	text "<USER>"
	line "can't use that in"
	cont "the gravity!"
	prompt

BattleCommand_Taunt:
; The foe can only use damaging moves for 3 turns
	ld a, [wAttackMissed]
	and a
	jp nz, HackFailed
	ld hl, wPlayerTauntCount
	call HackFoeByte
	ld a, [hl]
	and a
	jp nz, HackFailed
	ld [hl], TAUNT_TURNS
	push hl
	ld hl, wPlayerTurnFlags
	call HackFoeByte
	bit TURNFLAG_MOVED, [hl]
	pop hl
	jr z, .text
	inc [hl] ; it already moved this turn
.text
	ld hl, .FellForText
	jp HackAnimText

.FellForText:
	text "<TARGET>"
	line "fell for the"
	cont "taunt!"
	prompt

BattleCommand_ToxicSpikes:
	ld hl, wPlayerHazards
	call HackFoeByte
	ld a, [hl]
	and HAZARD_TOXIC_SPIKES_MASK
	cp 2
	jp nc, HackFailed
	inc [hl]
	ld hl, .ScatteredText
	jp HackAnimText

.ScatteredText:
	text "Poison spikes were"
	line "scattered around"
	cont "<TARGET>!"
	prompt

BattleCommand_StealthRock:
	ld hl, wPlayerHazards
	call HackFoeByte
	bit HAZARD_STEALTH_ROCK_F, [hl]
	jp nz, HackFailed
	set HAZARD_STEALTH_ROCK_F, [hl]
	ld hl, .FloatText
	jp HackAnimText

.FloatText:
	text "Pointed stones"
	line "float around"
	cont "<TARGET>!"
	prompt

BattleCommand_SkillSwap:
; Both Pokémon get new random types (as many as they had), until they switch out
	ld a, [wAttackMissed]
	and a
	jp nz, HackFailed
	ld hl, wBattleMonType1
	call .Scramble
	ld hl, wEnemyMonType1
	call .Scramble
	ld hl, .ScrambledText
	jp HackAnimText

.Scramble:
	ld a, [hli]
	ld b, a
	ld a, [hld]
	cp b
	push af ; z: one type
	call .Random
	ld [hli], a
	ld b, a
	pop af
	jr nz, .two
	ld [hl], b
	ret
.two
	call .Random
	cp b
	jr z, .two
	ld [hl], a
	ret

.Random:
	call BattleRandom
	and $1f
	cp .TypesEnd - .Types
	jr nc, .Random
	push hl
	ld e, a
	ld d, 0
	ld hl, .Types
	add hl, de
	ld a, [hl]
	pop hl
	ret

.Types:
	db NORMAL, FIGHTING, FLYING, POISON, GROUND, ROCK, BUG, GHOST, STEEL
	db FIRE, WATER, GRASS, ELECTRIC, PSYCHIC_TYPE, ICE, DRAGON, DARK, FAIRY
.TypesEnd:

.ScrambledText:
	text "The #MON's"
	line "types were"
	cont "scrambled!"
	prompt

BattleCommand_Tailwind:
	ld hl, wPlayerTailwindCount
	call HackUserByte
	ld a, [hl]
	and a
	jp nz, HackFailed
	ld [hl], TAILWIND_TURNS
	ld hl, .TailwindText
	jp HackAnimText

.TailwindText:
	text "<USER>"
	line "whipped up a"
	cont "tailwind!"
	prompt

BattleCommand_ChargeUp:
; Charge: the next Electric move does x2 (then SpclDef up, in the script)
	ld hl, wPlayerHackStatus
	call HackUserByte
	set HACKSTAT_CHARGED, [hl]
	ld hl, .ChargingText
	jp HackAnimText

.ChargingText:
	text "<USER>"
	line "began charging"
	cont "power!"
	prompt

BattleCommand_SmackDown:
; A Flying-type foe falls to the ground (Ground moves hit it) until it switches out
	ld a, [wAttackMissed]
	and a
	ret nz
	call HackUserAndFoeAlive
	ret z
	push de
	call FoeIsGrounded
	pop de
	ret c
	ld hl, wPlayerHackStatus
	call HackFoeByte
	set HACKSTAT_GROUNDED, [hl]
	ld hl, .FellText
	jp BattleTextbox

.FellText:
	text "<TARGET>"
	line "fell straight"
	cont "down!"
	prompt

BattleCommand_HealBlock:
; Psychic Noise: the foe can't heal for 2 turns
	ld a, [wAttackMissed]
	and a
	ret nz
	call HackUserAndFoeAlive
	ret z
	ld hl, wPlayerHealBlockCount
	call HackFoeByte
	ld a, [hl]
	and a
	ret nz
	ld [hl], HEAL_BLOCK_TURNS
	ld hl, .BlockedText
	jp BattleTextbox

.BlockedText:
	text "<TARGET>"
	line "can't heal for"
	cont "now!"
	prompt

BattleCommand_ThroatChop:
	ld a, [wAttackMissed]
	and a
	ret nz
	ld hl, wPlayerThroatChopCount
	call HackFoeByte
	ld [hl], THROAT_CHOP_TURNS
	ret

BattleCommand_DragonTail:
; After hitting, the foe is dragged out (Roar's effect)
	ld a, [wAttackMissed]
	and a
	ret nz
	call HackUserAndFoeAlive
	ret z
	farcall CheckSubstituteOpp
	ret nz
	farcall BattleCommand_ForceSwitch
	ret

BattleCommand_BodyPress:
; Body Press: until foulplaydone, the user attacks with its own Defense
	ld hl, wBattleMonAttack
	ld bc, wPlayerStats
	ldh a, [hBattleTurn]
	and a
	jr z, .go
	ld hl, wEnemyMonAttack
	ld bc, wEnemyStats
.go
	ld d, h
	ld e, l
	inc de
	inc de
	ld a, [hli]
	ld [wHackBattleTemp], a
	ld a, [hld]
	ld [wHackBattleTemp + 1], a
	ld a, [bc]
	ld [wHackBattleTemp + 2], a
	inc bc
	ld a, [bc]
	ld [wHackBattleTemp + 3], a
	dec bc
	ld a, [de]
	ld [hli], a
	ld [bc], a
	inc de
	inc bc
	ld a, [de]
	ld [hl], a
	ld [bc], a
	ret

BattleCommand_CheckUproar:
; While the uproar goes on, skip to the uproar command (no PP used)
	ld hl, wPlayerUproarCount
	call HackUserByte
	ld a, [hl]
	and a
	jr nz, .going
	ld [wHackBattleTemp + 7], a ; (a new uproar)
	ret
.going
	dec [hl]
	ld a, [hl]
	cp 1
	jr nz, .continue
	; the last turn: not locked in after it (the count ends between turns)
	ld a, BATTLE_VARS_SUBSTATUS3
	call GetBattleVarAddr
	res SUBSTATUS_RAMPAGE, [hl]
.continue
	ld a, 1
	ld [wHackBattleTemp + 7], a
	ld b, uproar_command
	farcall SkipToBattleCommand
	ret

BattleCommand_Uproar:
; Uproar: 3 turns in a row; nobody can sleep meanwhile
	ld a, [wHackBattleTemp + 7]
	and a
	jr z, .start
	xor a
	ld [wHackBattleTemp + 7], a
	ret
.start
	ld hl, wPlayerUproarCount
	call HackUserByte
	ld [hl], UPROAR_TURNS
	ld a, BATTLE_VARS_SUBSTATUS3
	call GetBattleVarAddr
	set SUBSTATUS_RAMPAGE, [hl]
	ld hl, .UproarText
	call BattleTextbox
	call HackWakeUp
	farcall SwitchTurnCore
	call HackWakeUp
	farcall SwitchTurnCore
	ret

.UproarText:
	text "<USER>"
	line "caused an uproar!"
	prompt

BattleCommand_FlingCheck:
; Fling: fails without a (working) held item
	call HackUserItem
	and a
	jp z, HackFailedEndMove
	ld [wNamedObjectIndex], a
	call GetItemName
	ld hl, .FlungText
	jp BattleTextbox

.FlungText:
	text "<USER>"
	line "flung its"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	prompt

BattleCommand_Fling:
; After Fling: the item doesn't work for the rest of the battle (the Pokémon keeps it); some
; items do something to the foe
	call HackUserItem
	push af
	call HackMarkItemUsedUp
	pop af
	ld e, a
	ld a, [wAttackMissed]
	and a
	ret nz
	call HackUserAndFoeAlive
	ret z
	ld a, e
	cp POISON_BARB
	jr z, .poison
	cp LIGHT_BALL
	jr z, .paralyze
	ld b, a
	farcall GetItemHeldEffect
	ld a, b
	cp HELD_FLINCH
	jr z, .flinch
	call HackIsBerryEffect
	ret nc
	farcall SwitchTurnCore
	call HackEatBerry
	farcall SwitchTurnCore
	ret

.poison
	xor a
	ld [wEffectFailed], a
	farcall BattleCommand_PoisonTarget
	ret

.paralyze
	xor a
	ld [wEffectFailed], a
	farcall BattleCommand_ParalyzeTarget
	ret

.flinch
	xor a
	ld [wEffectFailed], a
	farcall BattleCommand_FlinchTarget
	ret

BattleCommand_BugBite:
; After hitting, the user eats the foe's berry (which stops working for the foe this battle)
	ld a, [wAttackMissed]
	and a
	ret nz
	ld hl, wBattleMonHP
	ldh a, [hBattleTurn]
	and a
	jr z, .got
	ld hl, wEnemyMonHP
.got
	ld a, [hli]
	or [hl]
	ret z
	call HackFoeItem
	and a
	ret z
	push af
	ld b, a
	farcall GetItemHeldEffect
	call HackIsBerryEffect
	pop de ; d = item
	ret nc
	push bc
	push de
	farcall SwitchTurnCore
	call HackMarkItemUsedUp
	farcall SwitchTurnCore
	pop de
	ld a, d
	ld [wNamedObjectIndex], a
	call GetItemName
	ld hl, .AteText
	call BattleTextbox
	pop bc
	jp HackEatBerry

.AteText:
	text "<USER>"
	line "stole and ate"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	prompt

HackIsBerryEffect:
; carry if held effect b is a berry's
	ld a, b
	cp HELD_BERRY
	jr z, .yes
	cp HELD_HEAL_POISON
	jr c, .no
	cp HELD_HEAL_CONFUSION + 1
	ret ; carry if HELD_HEAL_POISON-HELD_HEAL_CONFUSION
.yes
	scf
	ret
.no
	and a
	ret

HackEatBerry:
; The user gets the effect of a berry with held effect b, param c
	ld a, b
	cp HELD_BERRY
	jr z, .heal
	ld d, 1 << PSN
	cp HELD_HEAL_POISON
	jr z, .cure
	ld d, 1 << FRZ
	cp HELD_HEAL_FREEZE
	jr z, .cure
	ld d, 1 << BRN
	cp HELD_HEAL_BURN
	jr z, .cure
	ld d, SLP_MASK
	cp HELD_HEAL_SLEEP
	jr z, .cure
	ld d, 1 << PAR
	cp HELD_HEAL_PARALYZE
	jr z, .cure
	cp HELD_HEAL_CONFUSION
	jr z, .confusion
	; HELD_HEAL_STATUS
	call .confusion
	ld d, $ff
.cure
	ld a, BATTLE_VARS_STATUS
	call GetBattleVarAddr
	ld a, [hl]
	and d
	ret z
	ld a, d
	cpl
	and [hl]
	ld [hl], a
	ld a, BATTLE_VARS_SUBSTATUS5
	call GetBattleVarAddr
	res SUBSTATUS_TOXIC, [hl]
	call UpdateUserInParty
	call RefreshBattleHuds
	ld hl, .CuredText
	jp BattleTextbox

.confusion
	ld a, BATTLE_VARS_SUBSTATUS3
	call GetBattleVarAddr
	bit SUBSTATUS_CONFUSED, [hl]
	ret z
	res SUBSTATUS_CONFUSED, [hl]
	ld hl, .ConfusionText
	jp BattleTextbox

.heal
	ld hl, wBattleMonHP
	ldh a, [hBattleTurn]
	and a
	jr z, .got_hp
	ld hl, wEnemyMonHP
.got_hp
	ld a, [hli]
	ld d, a
	ld a, [hli]
	ld e, a
	or d
	ret z
	ld a, [hli]
	cp d
	jr nz, .do_heal
	ld a, [hl]
	cp e
	ret z
.do_heal
	ld b, 0
	farcall SwitchTurnCore
	call HackHealBlocked
	jr c, .blocked
	farcall RestoreHP
	farcall SwitchTurnCore
	ld hl, .HealedText
	jp BattleTextbox
.blocked
	farcall SwitchTurnCore
	ret

.CuredText:
	text "<USER>'s"
	line "status returned"
	cont "to normal!"
	prompt

.ConfusionText:
	text "<USER>"
	line "is no longer"
	cont "confused!"
	prompt

.HealedText:
	text "<USER>"
	line "restored some HP!"
	prompt

; ---------------------------------------------------------------- variable power

HackVariablePower:
; From BattleCommand_VariablePower for the new effects (a = effect). Carry if handled.
	cp EFFECT_FLING
	jp z, .Fling
	cp EFFECT_HACK_POWER
	jr z, .by_move
	cp EFFECT_HACK_HIT
	jr z, .hack_hit
	and a
	ret

.hack_hit
; Infernal Parade: x2 if the foe has a status problem (like Hex)
	ld de, INFERNAL_PARADE
	call HackCurMoveIs
	jr nz, .handled
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	and ALL_STATUS
	jr z, .handled
	farcall DoubleUserMovePower
.handled
	scf
	ret

.by_move
; EFFECT_HACK_POWER: by the move (effects are one byte, so these share one)
	ld de, GRASS_KNOT
	call HackCurMoveIs
	jr z, .GrassKnot
	ld de, LOW_KICK
	call HackCurMoveIs
	jr z, .GrassKnot
	ld de, LASH_OUT
	call HackCurMoveIs
	jr z, .LashOut
	ld de, HARD_PRESS
	call HackCurMoveIs
	jp z, .HardPress
	jr .TemperFlare ; Temper Flare, Stomping Tantrum

.GrassKnot:
; by the foe's weight: < 10 kg 20, < 25 40, < 50 60, < 100 80, < 200 100, else 120
	ld a, [wEnemyMonSpecies]
	ld b, a
	ldh a, [hBattleTurn]
	and a
	jr z, .gk_got
	ld a, [wBattleMonSpecies]
	ld b, a
.gk_got
	ld a, b
	call GetSpeciesWeight ; hl
	ld de, .Weights
	ld b, 20
.gk_loop
	ld a, [de]
	ld c, a
	inc de
	ld a, [de]
	inc de
	cp $ff
	jr z, .gk_done
	cp h
	jr z, .gk_low
	jr nc, .gk_done ; weight < this
	jr .gk_next
.gk_low
	ld a, c
	cp l
	jr z, .gk_next
	jr nc, .gk_done
.gk_next
	ld a, b
	add 20
	ld b, a
	jr .gk_loop
.gk_done
	ld a, b
	call SetUserMovePower
	scf
	ret

.Weights:
	dw 100, 250, 500, 1000, 2000, -1

.LashOut:
; x2 if the user's stats fell this turn
	ld hl, wPlayerTurnFlags
	call HackUserByte
	bit TURNFLAG_STATS_FELL, [hl]
	jr .double_if_nz

.TemperFlare:
; x2 if the user's last move failed (also Stomping Tantrum)
	ld hl, wPlayerLastMoveFlags
	call HackUserByte
	bit LASTMOVE_FAILED, [hl]
.double_if_nz
	scf
	ret z
	call DoubleUserMovePower
	scf
	ret

.HardPress:
; 100 * foe's HP / its max HP (at least 1)
	call GetUserAndFoeMons
	xor a
	ldh [hMultiplicand + 0], a
	ld hl, BMON_HP
	add hl, de
	ld a, [hli]
	ldh [hMultiplicand + 1], a
	ld a, [hl]
	ldh [hMultiplicand + 2], a
	ld a, 100
	ldh [hMultiplier], a
	push de
	call Multiply
	pop de
	ld hl, BMON_MAXHP
	add hl, de
	ld a, [hli]
	ld b, a
	ld c, [hl]
	call DivideByBC
	ldh a, [hQuotient + 3]
	and a
	jr nz, .hp_ok
	inc a
.hp_ok
	call SetUserMovePower
	scf
	ret

.Fling:
; by the item: berries 10, a few items more, the rest 30
	call HackUserItem
	ld b, a
	ld hl, .FlingPowers
.fling_loop
	ld a, [hli]
	cp -1
	jr z, .fling_other
	cp b
	ld a, [hli]
	jr nz, .fling_loop
	jr .fling_set
.fling_other
	farcall GetItemHeldEffect
	call HackIsBerryEffect
	ld a, 10
	jr c, .fling_set
	ld a, 30
.fling_set
	call SetUserMovePower
	scf
	ret

.FlingPowers:
	db HARD_STONE,   100
	db THICK_CLUB,    90
	db QUICK_CLAW,    80
	db POISON_BARB,   70
	db DRAGON_FANG,   70
	db STICK,         60
	db SHARP_BEAK,    50
	db LUCKY_PUNCH,   40
	db LEFTOVERS,     10
	db SOFT_SAND,     10
	db METAL_POWDER,  10
	db FOCUS_BAND,    10
	db FAIRY_FEATHER, 10
	db -1

HackMistyTerrainText::
; BattleCommand_CheckSafeguard: Misty Terrain stopped a status move
	ld hl, .ProtectedText
	jp BattleTextbox

.ProtectedText:
	text "<TARGET>"
	line "is protected by"
	cont "MISTY TERRAIN!"
	prompt

HackAIRedundant::
; ai/redundant.asm, AI_Redundant: nz if the enemy's move with effect c would do nothing now
; (the Scarlet/Violet TM moves). Preserves bc.
	push bc
	ldh a, [hBattleTurn]
	push af
	ld a, 1
	ldh [hBattleTurn], a
	ld a, c
	call .Check
	pop bc ; (the flags stay)
	ld a, b
	ldh [hBattleTurn], a
	pop bc
	ret

.Check:
	cp EFFECT_TERRAIN
	jp z, .terrain
	cp EFFECT_TRICK_ROOM
	jp z, .trick_room
	cp EFFECT_GRAVITY
	jp z, .gravity
	cp EFFECT_TAILWIND
	jp z, .tailwind
	cp EFFECT_STEALTH_ROCK
	jp z, .stealth_rock
	cp EFFECT_TOXIC_SPIKES
	jp z, .toxic_spikes
	cp EFFECT_TAUNT
	jp z, .taunt
	cp EFFECT_IMPRISON
	jp z, .imprison
	cp EFFECT_POLTERGEIST
	jp z, .poltergeist
	cp EFFECT_FLING
	jp z, .fling
	cp EFFECT_HELPING_HAND
	jp z, .helping_hand
	cp EFFECT_UPPER_HAND
	jp z, .upper_hand
	cp EFFECT_HAIL
	jp z, .snow
.good
	xor a
	ret
.bad
	or 1
	ret

.terrain
	ld a, [wEnemyMoveStruct + MOVE_ANIM]
	call HackAITerrainOf
	ld a, [wTerrain]
	cp b
	jp z, .bad
	call HackAITerrainHelps
	jp nc, .bad
	jp .good

.trick_room
	ld a, [wTrickRoomCount] ; (using it again would end it)
	jr .bad_if_nonzero
.gravity
	ld a, [wGravityCount]
	jr .bad_if_nonzero
.tailwind
	ld a, [wEnemyTailwindCount]
	jr .bad_if_nonzero
.taunt
	ld a, [wPlayerTauntCount]
.bad_if_nonzero
	and a
	jp nz, .bad
	jp .good

.stealth_rock
	ld a, [wPlayerHazards]
	bit HAZARD_STEALTH_ROCK_F, a
	jp nz, .bad
	jp .good

.toxic_spikes
	ld a, [wPlayerHazards]
	and HAZARD_TOXIC_SPIKES_MASK
	cp 2
	jp nc, .bad
	jp .good

.imprison
	ld a, [wEnemyHackStatus]
	bit HACKSTAT_IMPRISON, a
	jp nz, .bad
	jp .good

.poltergeist
	call HackFoeItem
	and a
	jp z, .bad
	jp .good

.fling
	call HackUserItem
	and a
	jp z, .bad
	jp .good

.helping_hand
	ld a, [wBattleMode]
	dec a
	jp z, .bad ; (wild)
	farcall CheckAnyOtherAliveEnemyMons
	jp z, .bad
	jp .good

.snow
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	jp z, .bad
	call HackAISnowHelps
	jp nc, .bad
	jp .good

.upper_hand
; only worth it if the player knows a priority move
	ld hl, wBattleMonMoves
	ld c, NUM_MOVES
.upper_loop
	ld a, [hli]
	and a
	jp z, .bad
	push hl
	push bc
	call HackGetMovePriority
	pop bc
	pop hl
	cp BASE_PRIORITY + 1
	jp nc, .good
	dec c
	jr nz, .upper_loop
	jp .bad

HackAITerrainOf:
; b = the terrain move a sets
	call GetMoveIndexFromID
	ld b, TERRAIN_PSYCHIC
	ld de, PSYCHIC_TERRAIN
	call CpHLDE
	ret z
	ld b, TERRAIN_GRASSY
	ld de, GRASSY_TERRAIN
	call CpHLDE
	ret z
	ld b, TERRAIN_MISTY
	ld de, MISTY_TERRAIN
	call CpHLDE
	ret z
	ld b, TERRAIN_ELECTRIC
	ret

HackAITerrainHelps:
; carry if terrain b helps the enemy: it knows a damaging move the terrain boosts, or (Misty
; Terrain) the player knows a status move. Preserves b.
	ld a, b
	cp TERRAIN_MISTY
	jr z, .misty
	ld c, PSYCHIC_TYPE
	cp TERRAIN_PSYCHIC
	jr z, .got_type
	ld c, GRASS
	cp TERRAIN_GRASSY
	jr z, .got_type
	ld c, ELECTRIC
.got_type
	ld hl, wEnemyMonMoves
	ld e, NUM_MOVES
.type_loop
	ld a, [hli]
	and a
	jr z, .no
	push hl
	push bc
	push de
	ld d, a
	ld l, d
	ld a, MOVE_POWER
	call GetMoveAttribute
	and a
	jr z, .type_next
	ld l, d
	ld a, MOVE_TYPE
	call GetMoveAttribute
	pop de
	pop bc
	pop hl
	cp c
	jr z, .yes
	jr .type_continue
.type_next
	pop de
	pop bc
	pop hl
.type_continue
	dec e
	jr nz, .type_loop
.no
	and a
	ret
.yes
	scf
	ret

.misty
	ld hl, wBattleMonMoves
	ld e, NUM_MOVES
.status_loop
	ld a, [hli]
	and a
	jr z, .no
	push hl
	push bc
	push de
	ld l, a
	ld a, MOVE_CATEGORY
	call GetMoveAttribute
	pop de
	pop bc
	pop hl
	cp STATUS
	jr z, .yes
	dec e
	jr nz, .status_loop
	jr .no

HackAISnowHelps:
; carry if snow helps the enemy: it is ICE-type or knows Blizzard or Aurora Veil
	ld a, [wEnemyMonType1]
	cp ICE
	jr z, .yes
	ld a, [wEnemyMonType2]
	cp ICE
	jr z, .yes
	ld hl, wEnemyMonMoves
	ld c, NUM_MOVES
.loop
	ld a, [hli]
	and a
	jr z, .no
	ld b, a
	push hl
	ld hl, SnowMoves
	call HackMoveInList
	pop hl
	jr c, .yes
	dec c
	jr nz, .loop
.no
	and a
	ret
.yes
	scf
	ret

SnowMoves:
	dw BLIZZARD
	dw AURORA_VEIL
	dw -1

HackAIAdjustScores::
; ai/move.asm, AIChooseMove, after the scoring layers (lower is better): a terrain that helps
; and Snowscape when snow helps get -1; Blizzard and Aurora Veil while it snows -2; priority
; moves into Psychic Terrain against a grounded player are ruled out (80).
	ldh a, [hBattleTurn]
	push af
	ld a, 1
	ldh [hBattleTurn], a
	ld hl, wEnemyMonMoves
	ld de, wEnemyAIMoveScores
	ld c, NUM_MOVES
.loop
	ld a, [hli]
	and a
	jr z, .done
	push hl
	push de
	push bc
	ld b, a
	call .Adjust
	pop bc
	pop de
	pop hl
	inc de
	dec c
	jr nz, .loop
.done
	pop af
	ldh [hBattleTurn], a
	ret

.Adjust:
; move b, its score at de
	ld a, [de]
	cp 80
	ret nc ; can't be used anyway
	push de
	ld l, b
	ld a, MOVE_EFFECT
	call GetMoveAttribute
	pop de
	cp EFFECT_TERRAIN
	jr z, .terrain
	cp EFFECT_HAIL
	jr z, .snowscape
	; Psychic Terrain: priority moves fail against a grounded player
	ld a, [wTerrain]
	cp TERRAIN_PSYCHIC
	jr nz, .snow
	push de
	push bc
	ld a, b
	call HackGetMovePriority
	pop bc
	pop de
	cp BASE_PRIORITY + 1
	jr c, .snow
	push de
	push bc
	call FoeIsGrounded
	pop bc
	pop de
	jr nc, .snow
	ld a, 80
	ld [de], a
	ret

.snow
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	ret nz
	push de
	ld hl, SnowMoves
	call HackMoveInList
	pop de
	ret nc
	ld a, [de]
	sub 2
	jr .store

.terrain
	push de
	ld a, b
	call HackAITerrainOf
	ld a, [wTerrain]
	cp b
	jr z, .no_help
	call HackAITerrainHelps
	jr nc, .no_help
	pop de
	jr .favour
.no_help
	pop de
	ret

.snowscape
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	ret z
	push de
	call HackAISnowHelps
	pop de
	ret nc
.favour
	ld a, [de]
	dec a
.store
	jr z, .min
	jr c, .min
	ld [de], a
	ret
.min
	ld a, 1
	ld [de], a
	ret

; ---------------------------------------------------------------- moves of the Pokémon after Sylveon

BattleCommand_HackHit:
; EFFECT_HACK_HIT: after the hit, the move's own effect (its chance: effectchance)
	ld a, [wAttackMissed]
	and a
	ret nz
	ld de, DIRE_CLAW
	call HackCurMoveIs
	jr z, .DireClaw
	ld de, EERIE_SPELL
	call HackCurMoveIs
	jr z, .EerieSpell
	ld de, STONE_AXE
	call HackCurMoveIs
	jr z, .StoneAxe
; Infernal Parade: may burn
	farcall BattleCommand_BurnTarget
	ret

.DireClaw:
; poison, paralysis or sleep (one of the three at random)
	ld a, [wEffectFailed]
	and a
	ret nz
.dire_claw_pick
	call BattleRandom
	and %11
	cp 3
	jr z, .dire_claw_pick
	and a
	jr z, .dire_claw_poison
	dec a
	jr z, .dire_claw_paralyze
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	and a
	ret nz
	farcall BattleCommand_SleepTarget
	ret
.dire_claw_poison
	farcall BattleCommand_PoisonTarget
	ret
.dire_claw_paralyze
	farcall BattleCommand_ParalyzeTarget
	ret

.EerieSpell:
; cuts the PP of the foe's last move (like Spite)
	ld a, BATTLE_VARS_LAST_COUNTER_MOVE_OPP
	call GetBattleVar
	and a
	ret z
	farcall BattleCommand_Spite
	ret

.StoneAxe:
; pointed stones float around the foe (Stealth Rock), if they aren't already
	ld hl, wPlayerHazards
	call HackFoeByte
	bit HAZARD_STEALTH_ROCK_F, [hl]
	ret nz
	set HAZARD_STEALTH_ROCK_F, [hl]
	ld hl, BattleCommand_StealthRock.FloatText
	jp StdBattleTextbox

BattleCommand_HackStatus:
; EFFECT_HACK_STATUS
	ld a, [wAttackMissed]
	and a
	jp nz, HackFailed
	ld de, VENOM_DRENCH
	call HackCurMoveIs
	jr z, .VenomDrench
; Parting Shot: cuts the foe's ATTACK and SPCL.ATK, then the user switches out
	call .LowerAttack
	call .LowerSpAtk
	call HackUserAndFoeAlive
	ret z
	ld a, SWITCHMODE_SWITCH
	jp HackSwitchUser

.VenomDrench:
; cuts a poisoned foe's ATTACK, SPCL.ATK and SPEED
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	and 1 << PSN
	jp z, HackFailed
	call .LowerAttack
	call .LowerSpAtk
	xor a
	ld [wFailedMessage], a
	farcall BattleCommand_SpeedDown
	farcall BattleCommand_StatDownMessage
	ret

.LowerAttack:
	xor a
	ld [wFailedMessage], a
	farcall BattleCommand_AttackDown
	farcall BattleCommand_StatDownMessage
	ret

.LowerSpAtk:
	xor a
	ld [wFailedMessage], a
	farcall BattleCommand_SpecialAttackDown
	farcall BattleCommand_StatDownMessage
	ret
