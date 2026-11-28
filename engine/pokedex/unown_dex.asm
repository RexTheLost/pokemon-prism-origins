UpdateUnownDex:
; hack: wUnownDex is in WRAM bank 2
	ldh a, [rSVBK]
	push af
	ld a, BANK(wUnownDex)
	ldh [rSVBK], a
	call .update
	pop af
	ldh [rSVBK], a
	ret

.update
	ld a, [wUnownLetter]
	ld c, a
	ld b, NUM_UNOWN
	ld hl, wUnownDex
.loop
	ld a, [hli]
	and a
	jr z, .done
	cp c
	ret z
	dec b
	jr nz, .loop
	ret

.done
	dec hl
	ld [hl], c
	ret

PrintUnownWord:
	hlcoord 4, 15
	ld bc, 12
	ld a, ' '
	call ByteFill
	ld a, [wDexCurUnownIndex]
	ld e, a
	call UnownDexByte ; hack
	ld e, a
	ld d, 0
	ld hl, UnownWords
	add hl, de
	add hl, de
	ld a, [hli]
	ld e, a
	ld d, [hl]
	hlcoord 4, 15
.loop
	ld a, [de]
	cp -1
	ret z
	inc de
	ld [hli], a
	jr .loop

INCLUDE "data/pokemon/unown_words.asm"
