CanLearnTMHMMove:
; Return c nonzero if wCurPartySpecies can learn wPutativeTMHMMove by TM, HM or tutor.
; hack: the flags are read from the base data in ROM (GetBaseTMHMFlag); more than 128 TMs.
	ld a, [wCurPartySpecies]
	ld [wCurSpecies], a
	push de
	ld a, [wPutativeTMHMMove]
	call GetMoveIndexFromID
	ld b, h
	ld c, l
	ld hl, TMHMMoves
	ld e, 0 ; flag number
.loop
	ld a, [hli]
	ld d, a
	ld a, [hli]
	push af
	or d
	jr z, .end
	pop af
	cp b
	jr nz, .next
	ld a, d
	cp c
	jr z, .found
.next
	inc e
	jr .loop

.end
	pop af
	pop de
	ld c, 0
	ret

.found
	ld c, e
	call GetBaseTMHMFlag
	pop de
	ret

GetBaseTMHMFlag::
; hack: c = nonzero if flag c (TM number - 1) is set in the base data of wCurSpecies.
	push de
	ld e, c
	ld a, [wCurSpecies]
	call GetPokemonIndexFromID
	ld b, h
	ld c, l
	ld a, BANK(BaseData)
	ld hl, BaseData
	call LoadIndirectPointer
	ld d, a ; bank
	ld a, e
	srl a
	srl a
	srl a
	add LOW(BASE_TMHM)
	ld c, a
	ld b, 0
	add hl, bc
	ld a, d
	call GetFarByte
	ld d, a
	ld a, e
	and 7
	inc a
	ld c, a
	ld a, d
.shift
	dec c
	jr z, .got
	rrca
	jr .shift
.got
	and 1
	ld c, a
	pop de
	ret

GetTMHMMove:
	ld a, [wTempTMHM]
	dec a
	ld c, a ; hack: more than 128 TMs (16-bit offset)
	ld b, 0
	ld hl, TMHMMoves
	add hl, bc
	add hl, bc
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call GetMoveIDFromIndex
	ld [wTempTMHM], a
	ret

INCLUDE "data/moves/tmhm_moves.asm"
