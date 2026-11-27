; hack: more battle commands for the new moves (status, weather, swaps and others).
; Included in the "Hack Battle Commands" section after hack_commands.asm.

GetHackMovePriority:
; If move b is in HackMovePriorities, return its priority in c, with carry.
	ld a, b
	call GetMoveIndexFromID
	ld d, h
	ld e, l
	ld hl, HackMovePriorities
.loop
	ld a, [hli]
	ld c, a
	ld a, [hli]
	ld b, a
	and c
	inc a
	jr z, .not_found    ; -1
	ld a, [hli]
	push af
	ld a, b
	cp d
	jr nz, .next
	ld a, c
	cp e
	jr nz, .next
	pop af
	ld c, a
	scf
	ret
.next
	pop af
	jr .loop
.not_found
	; hack: Grassy Glide strikes first on Grassy Terrain
	ld a, [wTerrain]
	cp TERRAIN_GRASSY
	jr nz, .no
	ld hl, GRASSY_GLIDE
	ld a, d
	cp h
	jr nz, .no
	ld a, e
	cp l
	jr nz, .no
	ld c, BASE_PRIORITY + 1
	scf
	ret
.no
	and a
	ret

INCLUDE "data/moves/hack_priorities.asm"

BattleCommand_SwapAttackStats:
; Psyshock: around damagestats/damagecalc, swap the user's Attack and Special Attack and
; make the move physical, so the user's Special Attack hits the foe's Defense.
; Used twice (before and after), which undoes it.
	ld hl, wBattleMonAttack
	ld de, wPlayerStats
	ld bc, wPlayerMoveStructCategory
	ldh a, [hBattleTurn]
	and a
	jr z, .go
	ld hl, wEnemyMonAttack
	ld de, wEnemyStats
	ld bc, wEnemyMoveStructCategory
.go
	ld a, [bc]
	xor PHYSICAL ^ SPECIAL
	ld [bc], a
	call .Swap
	ld h, d
	ld l, e
.Swap:
; swap the words at hl (Attack) and hl+6 (Special Attack)
	ld b, 2
.swap_loop
	push hl
	ld a, [hl]
	ld c, a
	ld a, l
	add 6
	ld l, a
	jr nc, .no_carry
	inc h
.no_carry
	ld a, [hl]
	ld [hl], c
	pop hl
	ld [hl], a
	inc hl
	dec b
	jr nz, .swap_loop
	ret

BattleCommand_FoulPlay:
; Foul Play: until foulplaydone, the user attacks with the foe's Attack.
	ld hl, wBattleMonAttack
	ld de, wEnemyMonAttack
	ld bc, wPlayerStats
	ldh a, [hBattleTurn]
	and a
	jr z, .go
	ld hl, wEnemyMonAttack
	ld de, wBattleMonAttack
	ld bc, wEnemyStats
.go
	; save the user's Attack (battle and unmodified copies)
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
	; and use the foe's (its battle Attack, which includes its stat changes, for both)
	ld a, [de]
	ld [hli], a
	ld [bc], a
	inc de
	inc bc
	ld a, [de]
	ld [hl], a
	ld [bc], a
	ret

BattleCommand_FoulPlayDone:
	ld hl, wBattleMonAttack
	ld bc, wPlayerStats
	ldh a, [hBattleTurn]
	and a
	jr z, .go
	ld hl, wEnemyMonAttack
	ld bc, wEnemyStats
.go
	ld a, [wHackBattleTemp]
	ld [hli], a
	ld a, [wHackBattleTemp + 1]
	ld [hl], a
	ld a, [wHackBattleTemp + 2]
	ld [bc], a
	inc bc
	ld a, [wHackBattleTemp + 3]
	ld [bc], a
	ret

BattleCommand_FreezeDry:
; Freeze-Dry is super effective against WATER (after stab applied the type chart, which
; made it not very effective): x4 against WATER types.
	call GetFoeTypes
	ld a, [hli]
	cp WATER
	jr z, .water
	ld a, [hl]
	cp WATER
	ret nz
.water
	ld hl, wCurDamage + 1
	ld b, 2             ; double twice
.double
	sla [hl]
	dec hl
	rl [hl]
	inc hl
	jr nc, .ok
	ld a, $ff
	ld [hld], a
	ld [hli], a
.ok
	dec b
	jr nz, .double
	ld a, [wTypeModifier]
	ld b, a
	and $80             ; STAB bit
	ld c, a
	ld a, b
	and EFFECTIVENESS_MASK
	add a
	add a
	cp EFFECTIVENESS_MASK
	jr c, .mod_ok
	ld a, EFFECTIVENESS_MASK
.mod_ok
	or c
	ld [wTypeModifier], a
	ret

BattleCommand_ButItFailed:
; For moves that only work in double battles or with Abilities.
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

BattleCommand_BurnStatus:
; Will-O-Wisp: burn the foe.
	ld hl, DoesntAffectText
	ld a, [wTypeModifier]
	and EFFECTIVENESS_MASK
	jr z, .failed
	call GetFoeTypes
	ld a, [hli]
	cp FIRE
	jr z, .failed
	ld a, [hl]
	cp FIRE
	jr z, .failed
	ld hl, DidntAffect1Text
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	and a
	jr nz, .failed
	push hl
	farcall CheckSubstituteOpp
	pop hl
	jr nz, .failed
	ld a, [wAttackMissed]
	and a
	jr nz, .failed
	farcall AnimateCurrentMove
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVarAddr
	set BRN, [hl]
	call UpdateOpponentInParty
	farcall ApplyBrnEffectOnAttack
	call RefreshBattleHuds
	ld hl, WasBurnedText
	call StdBattleTextbox
	farcall UseHeldStatusHealingItem
	ret

.failed
	push hl
	farcall AnimateFailedMove
	pop hl
	jp StdBattleTextbox

GetFoeTypes:
; hl = the foe's types.
	ld hl, wEnemyMonType1
	ldh a, [hBattleTurn]
	and a
	ret z
	ld hl, wBattleMonType1
	ret

GetUserTypes:
; hl = the user's types.
	ld hl, wBattleMonType1
	ldh a, [hBattleTurn]
	and a
	ret z
	ld hl, wEnemyMonType1
	ret

BattleCommand_RecoilThird:
; Recoil of 1/3 of the damage dealt (Brave Bird, Flare Blitz): the original recoil
; command takes 1/4, so give it 4/3 of the damage.
	ld a, 4
	ld c, 3
	jr RecoilFraction

BattleCommand_RecoilHalf:
; Recoil of 1/2 of the damage dealt (Head Smash).
	ld a, 2
	ld c, 1
	; fallthrough

RecoilFraction:
; Recoil of damage * a / c / 4.
	push af
	ld a, [wCurDamage]
	ld d, a
	ld a, [wCurDamage + 1]
	ld e, a
	push de             ; the real damage, restored afterwards
	xor a
	ldh [hMultiplicand + 0], a
	ld a, d
	ldh [hMultiplicand + 1], a
	ld a, e
	ldh [hMultiplicand + 2], a
	pop de
	pop af
	push de
	ldh [hMultiplier], a
	push bc
	call Multiply
	pop bc
	ld a, c
	ldh [hDivisor], a
	ld b, 4
	call Divide
	ldh a, [hQuotient + 2]
	ld [wCurDamage], a
	ldh a, [hQuotient + 3]
	ld [wCurDamage + 1], a
	farcall BattleCommand_Recoil
	pop de
	ld a, d
	ld [wCurDamage], a
	ld a, e
	ld [wCurDamage + 1], a
	ret

BattleCommand_StartHail:
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	jr z, .failed
	ld a, WEATHER_HAIL
	ld [wBattleWeather], a
	ld a, 5
	ld [wWeatherCount], a
	farcall AnimateCurrentMove
	ld hl, .StartedToHailText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.StartedToHailText:
	text "It started to"
	line "snow!"
	prompt

HandleHail:
; Hail between turns (from HandleWeather): count down, message, and 1/16 damage to
; everything that isn't ICE-type.
	ld hl, wWeatherCount
	dec [hl]
	jr z, .ended
	ld hl, .HailContinuesText
	jp BattleTextbox ; hack: snow (Scarlet/Violet) does no damage; ICE types get x1.5 DEF
	ldh a, [hSerialConnectionStatus]
	cp USING_EXTERNAL_CLOCK
	jr z, .enemy_first
	call SetPlayerTurn
	call .Damage
	call SetEnemyTurn
	jr .Damage

.enemy_first
	call SetEnemyTurn
	call .Damage
	call SetPlayerTurn

.Damage:
	ld a, BATTLE_VARS_SUBSTATUS3
	call GetBattleVar
	bit SUBSTATUS_UNDERGROUND, a
	ret nz
	call GetUserTypes
	ld a, [hli]
	cp ICE
	ret z
	ld a, [hl]
	cp ICE
	ret z
	farcall GetSixteenthMaxHP
	farcall SubtractHPFromUser
	ld hl, .BuffetedText
	jp BattleTextbox

.ended
	xor a ; WEATHER_NONE
	ld [wBattleWeather], a
	ld hl, .HailStoppedText
	jp BattleTextbox

.HailContinuesText:
	text "Snow continues to"
	line "fall."
	prompt

.HailStoppedText:
	text "The snow stopped."
	prompt

.BuffetedText:
	text "<USER> is"
	line "buffeted by the"
	cont "hail!"
	prompt

BattleCommand_Yawn:
; The foe falls asleep at the end of the next turn.
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	and a
	jr nz, .failed
	ld a, BATTLE_VARS_SUBSTATUS2_OPP
	call GetBattleVarAddr
	ld a, [hl]
	and (1 << SUBSTATUS_YAWN) | (1 << SUBSTATUS_YAWN_NEW)
	jr nz, .failed
	push hl
	farcall CheckSubstituteOpp
	pop hl
	jr nz, .failed
	set SUBSTATUS_YAWN_NEW, [hl]
	farcall AnimateCurrentMove
	ld hl, .MadeDrowsyText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.MadeDrowsyText:
	text "<USER> made"
	line "<TARGET> drowsy!"
	prompt

BattleCommand_AquaRing:
; Aqua Ring / Ingrain: restore 1/16 of max HP every turn (Ingrain also stops switching).
	ld a, BATTLE_VARS_SUBSTATUS2
	call GetBattleVarAddr
	bit SUBSTATUS_AQUA_RING, [hl]
	jr nz, .failed
	set SUBSTATUS_AQUA_RING, [hl]
	farcall AnimateCurrentMove
	ld a, BATTLE_VARS_MOVE_EFFECT
	call GetBattleVar
	cp EFFECT_INGRAIN
	ld hl, .VeilText
	jp nz, BattleTextbox
	ld a, BATTLE_VARS_SUBSTATUS5
	call GetBattleVarAddr
	set SUBSTATUS_CANT_RUN, [hl]
	ld hl, .RootsText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.VeilText:
	text "<USER> surrounded"
	line "itself with a veil"
	cont "of water!"
	prompt

.RootsText:
	text "<USER> planted"
	line "its roots!"
	prompt

HandleHackResidualEffects:
; Between turns: terrains and the other Scarlet/Violet TM moves' effects counting down
; (hack_commands_3.asm), Aqua Ring/Ingrain healing, then Yawn.
	call HackFieldResidual
	ldh a, [hSerialConnectionStatus]
	cp USING_EXTERNAL_CLOCK
	jr z, .enemy_first
	call SetPlayerTurn
	call .Side
	call SetEnemyTurn
	jr .Side

.enemy_first
	call SetEnemyTurn
	call .Side
	call SetPlayerTurn

.Side:
	call .AquaRing
	; fallthrough

.Yawn:
	ld a, BATTLE_VARS_SUBSTATUS2
	call GetBattleVarAddr
	bit SUBSTATUS_YAWN_NEW, [hl]
	jr z, .not_new
	res SUBSTATUS_YAWN_NEW, [hl]
	set SUBSTATUS_YAWN, [hl]
	ret
.not_new
	bit SUBSTATUS_YAWN, [hl]
	ret z
	res SUBSTATUS_YAWN, [hl]
	ld a, BATTLE_VARS_STATUS
	call GetBattleVarAddr
	ld a, [hl]
	and a
	ret nz
	; Safeguard protects
	push hl
	ld hl, wPlayerScreens
	ldh a, [hBattleTurn]
	and a
	jr z, .got_screens
	ld hl, wEnemyScreens
.got_screens
	bit SCREENS_SAFEGUARD, [hl]
	pop hl
	ret nz
.random_turns
	call BattleRandom
	and SLP_MASK
	jr z, .random_turns
	cp 4
	jr nc, .random_turns ; 1-3 turns
	inc a
	ld [hl], a
	call UpdateUserInParty
	call RefreshBattleHuds
	ld hl, .FellAsleepText
	jp BattleTextbox

.AquaRing:
	ld a, BATTLE_VARS_SUBSTATUS2
	call GetBattleVar
	bit SUBSTATUS_AQUA_RING, a
	ret z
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
	ret z               ; fainted
	ld a, [hli]
	cp b
	jr nz, .heal
	ld a, [hl]
	cp c
	ret z               ; full HP
.heal
	farcall GetSixteenthMaxHP
	farcall SwitchTurnCore
	farcall RestoreHP
	farcall SwitchTurnCore
	ld hl, .RestoredText
	jp BattleTextbox

.FellAsleepText:
	text "<USER> fell"
	line "asleep!"
	prompt

.RestoredText:
	text "<USER> restored"
	line "some HP!"
	prompt

BattleCommand_SwapStats:
; Heart Swap (Skill Swap), Power Swap/Split, Guard Swap/Split: swap stat changes.
	ld a, BATTLE_VARS_MOVE_EFFECT
	call GetBattleVar
	ld de, .HeartSwap
	cp EFFECT_HEART_SWAP
	jr z, .go
	ld de, .PowerSwap
	cp EFFECT_POWER_SWAP
	jr z, .go
	ld de, .GuardSwap
.go
	ld hl, wPlayerStatLevels
	ld bc, wEnemyStatLevels
.loop
	ld a, [de]
	inc de
	cp -1
	jr z, .done
	push hl
	push bc
	push de
	ld e, a
	ld d, 0
	add hl, de
	push hl
	ld h, b
	ld l, c
	add hl, de
	ld d, h
	ld e, l
	pop hl
	ld a, [de]
	ld b, [hl]
	ld [hl], a
	ld a, b
	ld [de], a
	pop de
	pop bc
	pop hl
	jr .loop

.done
	farcall CalcPlayerStats
	farcall CalcEnemyStats
	farcall AnimateCurrentMove
	ld hl, .SwappedText
	jp BattleTextbox

.HeartSwap: db ATTACK, DEFENSE, SPEED, SP_ATTACK, SP_DEFENSE, ACCURACY, EVASION, -1
.PowerSwap: db ATTACK, SP_ATTACK, -1
.GuardSwap: db DEFENSE, SP_DEFENSE, -1

.SwappedText:
	text "<USER> swapped"
	line "stat changes with"
	cont "<TARGET>!"
	prompt

BattleCommand_PowerTrick:
; Swap the user's ATTACK and DEFENSE.
	ld hl, wBattleMonAttack
	ld de, wPlayerStats
	ldh a, [hBattleTurn]
	and a
	jr z, .go
	ld hl, wEnemyMonAttack
	ld de, wEnemyStats
.go
	call .Swap
	ld h, d
	ld l, e
	call .Swap
	farcall AnimateCurrentMove
	ld hl, .SwitchedText
	jp BattleTextbox

.Swap:
; swap the words at hl and hl+2
	ld b, 2
.swap_loop
	ld a, [hl]
	inc hl
	inc hl
	ld c, [hl]
	ld [hl], a
	dec hl
	dec hl
	ld [hl], c
	inc hl
	dec b
	jr nz, .swap_loop
	ret

.SwitchedText:
	text "<USER> switched"
	line "its ATTACK and"
	cont "DEFENSE!"
	prompt

BattleCommand_Soak:
; The foe becomes WATER-type.
	ld a, [wAttackMissed]
	and a
	jr nz, .failed
	call GetFoeTypes
	ld a, [hli]
	cp WATER
	jr nz, .soak
	ld a, [hl]
	cp WATER
	jr z, .failed
.soak
	ld a, WATER
	ld [hld], a
	ld [hl], a
	farcall AnimateCurrentMove
	ld hl, .BecameWaterText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.BecameWaterText:
	text "<TARGET> became"
	line "WATER-type!"
	prompt

BattleCommand_ReflectType:
; The user's types become the foe's.
	call GetFoeTypes
	ld d, h
	ld e, l
	call GetUserTypes
	ld a, [de]
	ld [hli], a
	inc de
	ld a, [de]
	ld [hl], a
	farcall AnimateCurrentMove
	ld hl, .ReflectedText
	jp BattleTextbox

.ReflectedText:
	text "<USER>'s type"
	line "became the same"
	cont "as <TARGET>'s!"
	prompt

BattleCommand_Acupressure:
; Sharply raise a random stat that can still go up.
	ld hl, wPlayerStatLevels
	ldh a, [hBattleTurn]
	and a
	jr z, .got_levels
	ld hl, wEnemyStatLevels
.got_levels
; any stat not maxed?
	push hl
	ld b, NUM_LEVEL_STATS - 1
.check
	ld a, [hli]
	cp MAX_STAT_LEVEL
	jr c, .can
	dec b
	jr nz, .check
	pop hl
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.can
	pop hl
.pick
	call BattleRandom
	and %111
	cp NUM_LEVEL_STATS - 1
	jr nc, .pick
	ld e, a
	ld d, 0
	push hl
	add hl, de
	ld a, [hl]
	pop hl
	cp MAX_STAT_LEVEL
	jr nc, .pick
	ld a, e
	or STATCHANGE_SHARPLY
	ld c, a
	push bc
	farcall AnimateCurrentMove
	pop bc
	ld a, c
	jp StatChangesApply

BattleCommand_PsychoShift:
; Pass the user's status problem to the foe.
	ld a, [wAttackMissed]
	and a
	jr nz, .failed
	ld a, BATTLE_VARS_STATUS
	call GetBattleVarAddr
	ld a, [hl]
	and a
	jr z, .failed
	ld b, a
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVarAddr
	ld a, [hl]
	and a
	jr nz, .failed
	push hl
	farcall CheckSubstituteOpp
	pop hl
	jr nz, .failed
	ld [hl], b
	ld a, BATTLE_VARS_STATUS
	call GetBattleVarAddr
	ld [hl], 0
	call UpdateUserInParty
	call UpdateOpponentInParty
	farcall CalcPlayerStats ; (undo the user's burn/paralysis penalties)
	farcall CalcEnemyStats
	farcall ApplyBrnEffectOnAttack
	farcall ApplyPrzEffectOnSpeed
	call RefreshBattleHuds
	farcall AnimateCurrentMove
	ld hl, .ShiftedText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.ShiftedText:
	text "<USER> shifted"
	line "its status to"
	cont "<TARGET>!"
	prompt

BattleCommand_FaintUser:
; Memento, Final Gambit: the user faints (if the move worked).
	ld a, [wAttackMissed]
	and a
	ret nz
	ld hl, wBattleMonHP
	ldh a, [hBattleTurn]
	and a
	jr z, .got_hp
	ld hl, wEnemyMonHP
.got_hp
	xor a
	ld [hli], a
	ld [hl], a
	call UpdateUserInParty
	jp RefreshBattleHuds

BattleCommand_Endeavor:
; Damage = the foe's HP - the user's HP (fails if the foe's HP isn't higher).
	call GetUserAndFoeMons
	push de
	ld de, BMON_HP
	add hl, de
	ld a, [hli]
	ld c, [hl]
	ld b, a             ; bc = user's HP
	pop hl
	ld de, BMON_HP
	add hl, de
	ld a, [hli]
	ld l, [hl]
	ld h, a             ; hl = foe's HP
	ld a, l
	sub c
	ld e, a
	ld a, h
	sbc b
	ld d, a             ; de = foe - user
	jr c, .fail
	or e
	jr z, .fail
	ld a, d
	ld [wCurDamage], a
	ld a, e
	ld [wCurDamage + 1], a
	ret
.fail
	ld a, 1
	ld [wAttackMissed], a
	ret

BattleCommand_FinalGambit:
; Damage = the user's HP.
	call GetUserAndFoeMons
	ld de, BMON_HP
	add hl, de
	ld a, [hli]
	ld [wCurDamage], a
	ld a, [hl]
	ld [wCurDamage + 1], a
	ret

BattleCommand_MetalBurst:
; Like Counter/Mirror Coat for any damaging move, with 1.5x the damage.
	ld a, 1
	ld [wAttackMissed], a
	ld a, BATTLE_VARS_LAST_COUNTER_MOVE_OPP
	call GetBattleVar
	and a
	ret z
	farcall BattleCommand_ResetTypeMatchup
	ld a, [wTypeMatchup]
	and a
	ret z
	farcall CheckOpponentWentFirst
	ret z
	ld a, BATTLE_VARS_LAST_COUNTER_MOVE_OPP
	call GetBattleVar
	ld de, wStringBuffer1
	call GetMoveData
	ld a, [wStringBuffer1 + MOVE_POWER]
	and a
	ret z
	ld hl, wCurDamage
	ld a, [hli]
	ld b, a
	ld c, [hl]
	or c
	ret z
; damage * 3 / 2
	ld h, b
	ld l, c
	srl b
	rr c
	add hl, bc
	jr nc, .ok
	ld hl, $ffff
.ok
	ld a, h
	ld [wCurDamage], a
	ld a, l
	ld [wCurDamage + 1], a
	xor a
	ld [wAttackMissed], a
	ret

BattleCommand_Trick:
; Swap held items with the foe (for this battle).
	ld a, [wAttackMissed]
	and a
	jr nz, .failed
	call GetUserAndFoeMons
	push de
	ld de, BMON_ITEM
	add hl, de
	pop de
	push hl
	ld h, d
	ld l, e
	ld de, BMON_ITEM
	add hl, de
	pop de              ; de = user's item, hl = foe's item
	ld a, [de]
	ld b, [hl]
	or b
	jr z, .failed
	ld a, [de]
	ld [hl], a
	ld a, b
	ld [de], a
	farcall AnimateCurrentMove
	ld hl, .SwitchedItemsText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	ld hl, ButItFailedText
	jp StdBattleTextbox

.SwitchedItemsText:
	text "<USER> switched"
	line "items with"
	cont "<TARGET>!"
	prompt

BattleCommand_StrengthSap:
; Strength Sap: the user regains as much HP as the foe's Attack stat (before the
; attackdown that follows in the move's script lowers it)
	ld a, [wAttackMissed]
	and a
	ret nz
	call GetUserAndFoeMons
	ld hl, BMON_ATTACK
	add hl, de
	ld a, [hli]
	ld b, a
	ld c, [hl]
	farcall SwitchTurnCore
	farcall RestoreHP
	farcall SwitchTurnCore
	call UpdateUserInParty
	call RefreshBattleHuds
	ld hl, .RegainedText
	jp BattleTextbox

.RegainedText:
	text "<USER>"
	line "regained health!"
	prompt

BattleCommand_AuroraVeil:
; Aurora Veil: REFLECT and LIGHT SCREEN at once for 5 turns; only works in hail
	ld a, [wBattleWeather]
	cp WEATHER_HAIL
	jr nz, .failed
	ld hl, wPlayerScreens
	ld bc, wPlayerLightScreenCount
	ldh a, [hBattleTurn]
	and a
	jr z, .got_screens
	ld hl, wEnemyScreens
	ld bc, wEnemyLightScreenCount
.got_screens
	ld a, [hl]
	and (1 << SCREENS_LIGHT_SCREEN) | (1 << SCREENS_REFLECT)
	cp (1 << SCREENS_LIGHT_SCREEN) | (1 << SCREENS_REFLECT)
	jr z, .failed
	set SCREENS_LIGHT_SCREEN, [hl]
	set SCREENS_REFLECT, [hl]
	ld a, 5
	ld [bc], a              ; light screen count
	inc bc
	ld [bc], a              ; reflect count
	farcall AnimateCurrentMove
	ld hl, .VeilText
	jp BattleTextbox

.failed
	farcall AnimateFailedMove
	farcall PrintButItFailed
	ret

.VeilText:
	text "An aurora shields"
	line "<USER>!"
	prompt
