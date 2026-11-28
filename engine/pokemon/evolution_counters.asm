; hack: counters for later generations' evolution methods (engine/pokemon/evolve.asm):
; - wCritCounts: critical hits each party Pokémon landed in this battle (EVOLVE_CRITS,
;   Galarian Farfetch'd -> Sirfetch'd); battle RAM, so it starts at 0 every battle
; - wMoveUseCounts: uses of Psyshield Bash, Rage Fist or Barb Barrage per party slot
;   (EVOLVE_MOVE_USES: Stantler -> Wyrdeer, Primeape -> Annihilape, Hisuian Qwilfish ->
;   Overqwil); saved (sMoveUseCounts), follows the Pokémon when the party is reordered and
;   resets when it leaves the party

HackCountCrit::
; called by BattleCommand_CriticalText: the player's Pokémon landed a critical hit
	push af
	push hl
	push de
	ldh a, [hBattleTurn]
	and a
	jr nz, .done
	ld a, [wCriticalHit]
	cp 1 ; (2: a one-hit KO)
	jr nz, .done
	ld a, [wCurBattleMon]
	ld e, a
	ld d, 0
	ld hl, wCritCounts
	add hl, de
	ld a, [hl]
	inc a
	jr z, .done
	ld [hl], a
	cp 3
	jr nz, .done
	; (so the evolution is checked after the battle even without a level-up)
	push bc
	ld a, [wCurBattleMon]
	ld c, a
	ld b, SET_FLAG
	ld hl, wEvolvableFlags
	ld d, 0
	predef SmallFarFlagAction
	pop bc
.done
	pop de
	pop hl
	pop af
	ret

HackCountMoveUse::
; called by DisplayUsedMoveText: the player's Pokémon uses a move; count the counted ones
	push af
	push bc
	push de
	push hl
	ldh a, [hBattleTurn]
	and a
	jr nz, .done
	ld a, [wLinkMode]
	and a
	jr nz, .done
	ld a, [wCurPlayerMove]
	and a
	jr z, .done
	call GetMoveIndexFromID
	ld de, .counted
.check
	ld a, [de]
	inc de
	ld c, a
	ld a, [de]
	inc de
	ld b, a
	or c
	jr z, .done
	ld a, l
	cp c
	jr nz, .check
	ld a, h
	cp b
	jr nz, .check
	ld a, [wCurBattleMon]
	ld e, a
	ld d, 0
	ld hl, wMoveUseCounts
	add hl, de
	ld a, [hl]
	inc a
	jr z, .done ; (stays at 255)
	ld [hl], a
.done
	pop hl
	pop de
	pop bc
	pop af
	ret

.counted
	dw PSYSHIELD_BASH, RAGE_FIST, BARB_BARRAGE
	dw 0

HackRemoveMoveUseCount::
; party slot wCurPartyMon is leaving the party: the later slots' counts move up, the last
; becomes 0
	push af
	push bc
	push de
	push hl
	ld a, [wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, wMoveUseCounts
	add hl, de
.shift
	ld a, e
	cp PARTY_LENGTH - 1
	jr nc, .last
	inc hl
	ld a, [hld]
	ld [hli], a
	inc e
	jr .shift
.last
	xor a
	ld [hl], a
	pop hl
	pop de
	pop bc
	pop af
	ret

HackSwapMoveUseCounts::
; party slots b and c trade places
	push af
	push de
	push hl
	ld hl, wMoveUseCounts
	ld e, b
	ld d, 0
	add hl, de
	ld d, h
	ld e, l ; de = slot b
	ld hl, wMoveUseCounts
	ld a, c
	add l
	ld l, a
	adc h
	sub l
	ld h, a ; hl = slot c
	ld a, [de]
	push af
	ld a, [hl]
	ld [de], a
	pop af
	ld [hl], a
	pop hl
	pop de
	pop af
	ret
