PrintMoveDescription:
	push hl
	ld a, [wCurSpecies]
	call GetMoveIndexFromID
	ld b, h
	ld c, l
	ld a, BANK(MoveDescriptions)
	ld hl, MoveDescriptions
	call LoadDoubleIndirectPointer
	jr nz, .ok
	ld a, BANK(InvalidMoveDescription)
	ld hl, InvalidMoveDescription
.ok
	ld d, h
	ld e, l
	pop hl
	jp FarPlaceString

; hack: the descriptions have their own section (main.asm)
