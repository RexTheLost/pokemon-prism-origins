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
	dw BattleCommand_VariablePower
	dw BattleCommand_KnockOff
	dw BattleCommand_BrickBreak
	dw BattleCommand_ClearSmog
	dw BattleCommand_ButItFailed
	dw BattleCommand_BurnStatus
	dw BattleCommand_RecoilThird
	dw BattleCommand_RecoilHalf
	dw BattleCommand_StartHail
	dw BattleCommand_Yawn
	dw BattleCommand_AquaRing
	dw BattleCommand_SwapStats
	dw BattleCommand_PowerTrick
	dw BattleCommand_Soak
	dw BattleCommand_ReflectType
	dw BattleCommand_Acupressure
	dw BattleCommand_PsychoShift
	dw BattleCommand_FaintUser
	dw BattleCommand_Endeavor
	dw BattleCommand_FinalGambit
	dw BattleCommand_MetalBurst
	dw BattleCommand_Trick
	dw BattleCommand_SwapAttackStats
	dw BattleCommand_FoulPlay
	dw BattleCommand_FoulPlayDone
	dw BattleCommand_FreezeDry
	dw BattleCommand_StrengthSap
	dw BattleCommand_AuroraVeil
	dw BattleCommand_UTurn
	dw BattleCommand_Coaching
	dw BattleCommand_HelpingHand
	dw BattleCommand_EndTerrain
	dw BattleCommand_PollenPuff
	dw BattleCommand_Terrain
	dw BattleCommand_TrickRoom
	dw BattleCommand_SteelBeam
	dw BattleCommand_StatsRoseGate
	dw BattleCommand_Poltergeist
	dw BattleCommand_UpperHand
	dw BattleCommand_Imprison
	dw BattleCommand_Gravity
	dw BattleCommand_Taunt
	dw BattleCommand_ToxicSpikes
	dw BattleCommand_StealthRock
	dw BattleCommand_SkillSwap
	dw BattleCommand_Tailwind
	dw BattleCommand_ChargeUp
	dw BattleCommand_SmackDown
	dw BattleCommand_HealBlock
	dw BattleCommand_ThroatChop
	dw BattleCommand_DragonTail
	dw BattleCommand_BodyPress
	dw BattleCommand_CheckUproar
	dw BattleCommand_Uproar
	dw BattleCommand_FlingCheck
	dw BattleCommand_Fling
	dw BattleCommand_BugBite
	dw BattleCommand_HackHit
	dw BattleCommand_HackStatus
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
	call StatChangesApply
	pop hl
	jr .loop

StatChangesApply:
; Apply stat change a (a StatChangeEffects entry).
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


; offsets in a battle_struct (macros/ram.asm)
DEF BMON_ITEM  EQU 1
DEF BMON_HP    EQU 16
DEF BMON_MAXHP EQU 18
DEF BMON_ATTACK EQU 20
DEF BMON_SPEED EQU 24

GetUserAndFoeMons:
; hl = the user's battle struct, de = the foe's.
	ld hl, wBattleMon
	ld de, wEnemyMon
	ldh a, [hBattleTurn]
	and a
	ret z
	ld hl, wEnemyMon
	ld de, wBattleMon
	ret

GetUserMovePower:
; hl = the user's move power (in its move struct).
	ld hl, wPlayerMoveStructPower
	ldh a, [hBattleTurn]
	and a
	ret z
	ld hl, wEnemyMoveStructPower
	ret

DoubleUserMovePower:
	call GetUserMovePower
	sla [hl]
	ret nc
	ld [hl], $ff
	ret

SetUserMovePower:
; Set the user's move power to a.
	push hl
	push bc
	ld b, a
	call GetUserMovePower
	ld [hl], b
	pop bc
	pop hl
	ret

BattleCommand_VariablePower:
; Set the power of moves whose power depends on the battle (before damagestats).
	ld a, BATTLE_VARS_MOVE_EFFECT
	call GetBattleVar
	push af
	call HackVariablePower ; hack: Scarlet/Violet TM moves (hack_commands_3.asm)
	pop bc
	ret c
	ld a, b
	ld hl, .Effects
	ld e, 3
	call IsInArray
	ret nc
	inc hl
	ld a, [hli]
	ld h, [hl]
	ld l, a
	jp hl

.Effects:
	dbw EFFECT_FACADE,       .Facade
	dbw EFFECT_HEX,          .Hex
	dbw EFFECT_VENOSHOCK,    .Venoshock
	dbw EFFECT_BRINE,        .Brine
	dbw EFFECT_PAYBACK,      .Payback
	dbw EFFECT_ERUPTION,     .Eruption
	dbw EFFECT_STORED_POWER, .StoredPower
	dbw EFFECT_ELECTRO_BALL, .ElectroBall
	dbw EFFECT_HEAVY_SLAM,   .HeavySlam
	dbw EFFECT_KNOCK_OFF,    .KnockOff
	dbw EFFECT_WEATHER_BALL, .WeatherBall
	dbw EFFECT_GYRO_BALL,   .GyroBall
	dbw EFFECT_ACROBATICS,  .Acrobatics
	db -1

.Facade:
; x2 if the user has a status problem
	ld a, BATTLE_VARS_STATUS
	call GetBattleVar
	and ALL_STATUS
	ret z
	jp DoubleUserMovePower

.Hex:
; x2 if the foe has a status problem
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	and ALL_STATUS
	ret z
	jp DoubleUserMovePower

.Venoshock:
; x2 if the foe is poisoned
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	bit PSN, a
	ret z
	jp DoubleUserMovePower

.Brine:
; x2 if the foe has half its HP or less
	call GetUserAndFoeMons
	ld hl, BMON_HP
	add hl, de
	ld a, [hli]
	ld b, a
	ld c, [hl]          ; bc = HP
	sla c
	rl b                ; bc = 2 * HP
	ld hl, BMON_MAXHP
	add hl, de
	ld a, [hli]
	ld e, [hl]
	ld d, a             ; de = max HP
	ld a, d
	cp b
	ret c               ; max HP < 2 * HP
	jr nz, .brine_double
	ld a, e
	cp c
	ret c
.brine_double
	jp DoubleUserMovePower

.Payback:
; x2 if the foe moved first this turn
	farcall CheckOpponentWentFirst
	ret z
	jp DoubleUserMovePower

.Eruption:
; 150 * HP / max HP (at least 1)
	call GetUserAndFoeMons
	ld d, h
	ld e, l
	xor a
	ldh [hMultiplicand + 0], a
	ld hl, BMON_HP
	add hl, de
	ld a, [hli]
	ldh [hMultiplicand + 1], a
	ld a, [hl]
	ldh [hMultiplicand + 2], a
	ld a, 150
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
	ld a, [hQuotient + 3]
	and a
	jr nz, .eruption_ok
	inc a
.eruption_ok
	jp SetUserMovePower

.StoredPower:
; 20 + 20 for each stage the user's stats are raised (at most 255)
	ld hl, wPlayerStatLevels
	ldh a, [hBattleTurn]
	and a
	jr z, .got_levels
	ld hl, wEnemyStatLevels
.got_levels
	ld b, NUM_LEVEL_STATS - 1 ; not ABILITY
	ld c, 1
.stored_loop
	ld a, [hli]
	sub BASE_STAT_LEVEL
	jr c, .stored_next
	jr z, .stored_next
	add c
	ld c, a
.stored_next
	dec b
	jr nz, .stored_loop
	ld a, c             ; 1 + boosts
	cp 13
	jr c, .stored_ok
	ld a, 12            ; 12 * 20 = 240
.stored_ok
	ld b, a
	xor a
.stored_mult
	add 20
	dec b
	jr nz, .stored_mult
	jp SetUserMovePower

.ElectroBall:
; Speed ratio user/foe: < 1: 40, 1: 60, 2: 80, 3: 120, 4 or more: 150
	call GetUserAndFoeMons
	push de
	ld de, BMON_SPEED
	add hl, de
	ld a, [hli]
	ld l, [hl]
	ld h, a             ; hl = user's Speed
	pop de
	push hl
	ld hl, BMON_SPEED
	add hl, de
	ld a, [hli]
	ld c, [hl]
	ld b, a             ; bc = foe's Speed
	pop hl
	call Ratio
	ld hl, .ElectroBallPowers
	jr .PowerFromTable

.ElectroBallPowers:
	db 40, 60, 80, 120, 150, 150

.HeavySlam:
; Weight ratio user/foe: < 2: 40, 2: 60, 3: 80, 4: 100, 5 or more: 120
	ld a, [wBattleMonSpecies]
	ld b, a
	ld a, [wEnemyMonSpecies]
	ld c, a
	ldh a, [hBattleTurn]
	and a
	jr z, .heavy_got
	ld a, b
	ld b, c
	ld c, a
.heavy_got
	push bc
	ld a, c
	call GetSpeciesWeight
	pop bc
	push hl             ; foe's weight
	ld a, b
	call GetSpeciesWeight ; hl = user's weight
	pop bc
	call Ratio
	ld hl, .HeavySlamPowers

.PowerFromTable:
; a = power from table hl at index e
	ld d, 0
	add hl, de
	ld a, [hl]
	jp SetUserMovePower

.HeavySlamPowers:
	db 40, 40, 60, 80, 100, 120

.KnockOff:
; x1.5 if the foe holds an item
	call GetUserAndFoeMons
	ld hl, BMON_ITEM
	add hl, de
	ld a, [hl]
	and a
	ret z
	call GetUserMovePower
	ld a, [hl]
	srl a
	add [hl]
	ret c
	ld [hl], a
	ret

.WeatherBall:
; In weather: type of the weather, power 100
	ld a, [wBattleWeather]
	ld hl, .WeatherBallTypes
	ld e, 2
	call IsInArray
	ret nc
	inc hl
	ld b, [hl]
	ld a, BATTLE_VARS_MOVE_TYPE
	call GetBattleVarAddr
	ld [hl], b
	jp DoubleUserMovePower

.GyroBall:
; 25 * foe's Speed / user's Speed + 1, at most 150
	call GetUserAndFoeMons
	push hl
	ld hl, BMON_SPEED
	add hl, de
	xor a
	ldh [hMultiplicand + 0], a
	ld a, [hli]
	ldh [hMultiplicand + 1], a
	ld a, [hl]
	ldh [hMultiplicand + 2], a
	ld a, 25
	ldh [hMultiplier], a
	call Multiply
	pop hl
	ld de, BMON_SPEED
	add hl, de
	ld a, [hli]
	ld b, a
	ld c, [hl]
	call DivideByBC
	ldh a, [hQuotient + 2]
	and a
	jr nz, .gyro_max
	ldh a, [hQuotient + 3]
	inc a
	jr z, .gyro_max
	cp 150 + 1
	jr c, .gyro_ok
.gyro_max
	ld a, 150
.gyro_ok
	jp SetUserMovePower

.Acrobatics:
; x2 if the user holds no item
	call GetUserAndFoeMons
	ld de, BMON_ITEM
	add hl, de
	ld a, [hl]
	and a
	ret nz
	jp DoubleUserMovePower

.WeatherBallTypes:
	db WEATHER_RAIN,      WATER
	db WEATHER_SUN,       FIRE
	db WEATHER_SANDSTORM, ROCK
	db WEATHER_HAIL,      ICE
	db -1

Ratio:
; e = how many times bc fits in hl (0-5).
	ld a, b
	or c
	jr nz, .ok
	inc c
.ok
	ld e, 0
.loop
	ld a, l
	sub c
	ld l, a
	ld a, h
	sbc b
	ld h, a
	ret c
	inc e
	ld a, e
	cp 5
	jr c, .loop
	ret

GetSpeciesWeight:
; hl = weight of 8-bit species a (0.1 kg).
	call GetPokemonIndexFromID
	dec hl
	add hl, hl
	ld de, PokemonWeights
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ret

DivideByBC:
; hProduct / bc -> hQuotient (bc < $100: divide; else divide both by 4 first, like the
; damage code does).
.shrink
	ld a, b
	and a
	jr z, .go
	srl b
	rr c
	ld a, [hProduct + 1]
	srl a
	ld [hProduct + 1], a
	ld a, [hProduct + 2]
	rr a
	ld [hProduct + 2], a
	ld a, [hProduct + 3]
	rr a
	ld [hProduct + 3], a
	jr .shrink
.go
	ld a, c
	and a
	jr nz, .div
	inc a
.div
	ldh [hDivisor], a
	ld b, 4
	jp Divide

BattleCommand_KnockOff:
; After a hit, the foe loses its held item (for this battle).
	ld a, [wAttackMissed]
	and a
	ret nz
	call GetUserAndFoeMons
	ld hl, BMON_ITEM
	add hl, de
	ld a, [hl]
	and a
	ret z
	ld [wNamedObjectIndex], a
	ld [hl], 0
	call GetItemName
	ld hl, .KnockedOffText
	jp BattleTextbox

.KnockedOffText:
	text "<USER> knocked"
	line "off <TARGET>'s"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	prompt

BattleCommand_BrickBreak:
; Break the foe's REFLECT and LIGHT SCREEN.
	ld hl, wEnemyScreens
	ldh a, [hBattleTurn]
	and a
	jr z, .got_screens
	ld hl, wPlayerScreens
.got_screens
	ld a, [hl]
	and (1 << SCREENS_REFLECT) | (1 << SCREENS_LIGHT_SCREEN)
	ret z
	ld a, [hl]
	and ~((1 << SCREENS_REFLECT) | (1 << SCREENS_LIGHT_SCREEN))
	ld [hl], a
	ld hl, .ShatteredText
	jp BattleTextbox

.ShatteredText:
	text "The wall"
	line "shattered!"
	prompt

BattleCommand_ClearSmog:
; After a hit, the foe's stat changes are removed.
	ld a, [wAttackMissed]
	and a
	ret nz
	ld hl, wEnemyStatLevels
	ldh a, [hBattleTurn]
	and a
	jr z, .got_levels
	ld hl, wPlayerStatLevels
.got_levels
	ld b, NUM_LEVEL_STATS
	ld a, BASE_STAT_LEVEL
.reset
	ld [hli], a
	dec b
	jr nz, .reset
	ldh a, [hBattleTurn]
	and a
	jr z, .calc_enemy
	farcall CalcPlayerStats
	jr .text
.calc_enemy
	farcall CalcEnemyStats
.text
	ld hl, .StatChangesRemovedText
	jp BattleTextbox

.StatChangesRemovedText:
	text "<TARGET>'s stat"
	line "changes were"
	cont "removed!"
	prompt

INCLUDE "data/pokemon/weights.asm"
