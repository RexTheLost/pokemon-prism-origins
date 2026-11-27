; hack: how many of each TM/HM the player has. TM numbers: 1-50 TM01-TM50 and
; FIRST_HM_TMNUM on HM01-HM07 (in wTMsHMs, saved with the player data as in Crystal);
; FIRST_SV_TM to NUM_TMS the Scarlet/Violet TMs (in wSVTMCounts, WRAM bank 2).

GetTMCount::
; Return in a how many of TM number c the player has. Preserves bc, de, hl.
	push hl
	push bc
	call _GetTMCountAddress
	jr nc, .bank1
	ldh a, [rSVBK]
	ld b, a
	ld a, BANK(wSVTMCounts)
	ldh [rSVBK], a
	ld c, [hl]
	ld a, b
	ldh [rSVBK], a
	ld a, c
	jr .done
.bank1
	ld a, [hl]
.done
	pop bc
	pop hl
	ret

SetTMCount::
; Set how many of TM number c the player has to a. Preserves all registers.
	push hl
	push bc
	push af
	call _GetTMCountAddress
	jr nc, .bank1
	ldh a, [rSVBK]
	ld b, a
	ld a, BANK(wSVTMCounts)
	ldh [rSVBK], a
	pop af
	ld [hl], a
	ld c, a
	ld a, b
	ldh [rSVBK], a
	ld a, c
	jr .done
.bank1
	pop af
	ld [hl], a
.done
	pop bc
	pop hl
	ret

_GetTMCountAddress:
; hl = where TM number c's count is; carry if it's in wSVTMCounts.
	ld a, c
	cp FIRST_SV_TM
	jr c, .legacy
	cp FIRST_HM_TMNUM
	jr c, .sv
	sub FIRST_HM_TMNUM - NUM_TM_ITEMS - 1 ; HM01 -> NUM_TM_ITEMS + 1
.legacy
	ld hl, wTMsHMs - 1
	call .add
	and a
	ret

.sv
	ld hl, wSVTMCounts - FIRST_SV_TM
	call .add
	scf
	ret

.add
	add l
	ld l, a
	ret nc
	inc h
	ret
