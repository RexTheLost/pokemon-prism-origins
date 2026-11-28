; hack: Scarlet/Violet TMs (TM51 on): TM shops, TMs found after battles and naps.
; See tools/hack/sv_tms.py and HACK.txt.

TMShop_PlaceMenuTM:
; The TM shop's list (TMShop): the move's name, with "TMnn" under it (the price is on its right).
	push de
	ld a, [wMenuSelection]
	ld [wCurTMNum], a
	ld [wTempTMHM], a
	predef GetTMHMMove
	ld a, [wTempTMHM]
	ld [wNamedObjectIndex], a
	call GetMoveName
	pop hl
	push hl
	call PlaceString
	ld a, TM_EXT
	ld [wNamedObjectIndex], a
	call GetItemName
	pop hl
	ld bc, SCREEN_WIDTH
	add hl, bc
	jp PlaceString

TMShop_PlaceMenuPrice:
	push de
	ld a, [wMenuSelection]
	ld [wCurTMNum], a
	ld a, TM_EXT
	ld [wCurItem], a
	farcall GetItemPrice
	ld a, d
	ld [wTMShopPrice], a
	ld a, e
	ld [wTMShopPrice + 1], a
	pop hl
	ld bc, SCREEN_WIDTH
	add hl, bc
	ld de, wTMShopPrice
	lb bc, PRINTNUM_MONEY | 2, 5
	jp PrintNum

TMShop_UpdateDescription:
	ld a, [wMenuSelection]
	cp -1
	jr z, .cancel
	ld [wCurTMNum], a
	ld a, TM_EXT
	ld [wMenuSelection], a
	farcall UpdateItemDescription
	ld a, [wCurTMNum]
	ld [wMenuSelection], a
	ret

.cancel
	farcall UpdateItemDescription
	ret

WildTMDrop::
; A beaten wild Pokémon leaves a random TM (TM51 on) its species can learn, 1 time in 20.
	call Random
.chance ; (tests change the next byte: WildTMDrop.chance)
	cp 13 ; 13/256: about 1 in 20
	ret nc
	ld a, [wEnemyMonSpecies]
	ld [wCurSpecies], a
	call CountLearnableSVTMs
	ld a, d
	and a
	ret z ; none
	call Random
	ld b, a
.mod
	ld a, b
	cp d
	jr c, .got
	sub d
	ld b, a
	jr .mod
.got
	call GetLearnableSVTM
	call ReceiveSVTM
	ret nc ; no room for it
	ld de, SFX_ITEM
	call PlaySFX
	ld hl, .LeftBehindText
	call PrintText
	jp WaitSFX

.LeftBehindText:
	text "The wild #MON"
	line "left something!"

	para "<PLAYER> found"
	line "@"
	text_ram wStringBuffer3
	text ":"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	prompt

CountLearnableSVTMs:
; d = how many TMs from TM51 on wCurSpecies can learn
	ld d, 0
	ld e, FIRST_SV_TM - 1 ; flag number
.loop
	ld c, e
	push de
	farcall GetBaseTMHMFlag
	pop de
	ld a, c
	and a
	jr z, .next
	inc d
.next
	inc e
	ld a, e
	cp NUM_TMS
	jr c, .loop
	ret

GetLearnableSVTM:
; wCurTMNum = the b-th (from 0) TM from TM51 on that wCurSpecies can learn
	ld e, FIRST_SV_TM - 1
.loop
	ld c, e
	push de
	push bc
	farcall GetBaseTMHMFlag
	ld a, c
	pop bc
	pop de
	and a
	jr z, .next
	ld a, b
	and a
	jr z, .found
	dec b
.next
	inc e
	jr .loop

.found
	ld a, e
	inc a
	ld [wCurTMNum], a
	ret

ReceiveSVTM:
; Put one TM wCurTMNum in the Pack: carry if it fit. wStringBuffer3 = "TMnn",
; wStringBuffer1 = its move's name.
	ld a, TM_EXT
	ld [wCurItem], a
	ld a, 1
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call ReceiveItem
	ret nc
	ld a, TM_EXT
	ld [wNamedObjectIndex], a
	call GetItemName
	ld hl, wStringBuffer3
	call CopyName2
	ld a, [wCurTMNum]
	ld [wTempTMHM], a
	predef GetTMHMMove
	ld a, [wTempTMHM]
	ld [wNamedObjectIndex], a
	call GetMoveName
	scf
	ret

NapFindTM:
; special: wScriptVar = TRUE and wCurTMNum = a random TM (TM51 on) if one is found in the
; hours of the nap still left (1 in 50 for each hour), else FALSE.
	ld hl, wNapHoursLeft
.loop
	ld a, [hl]
	and a
	jr z, .none
	dec [hl]
	call Random
.chance ; (tests change the next byte: NapFindTM.chance)
	cp 5 ; 5/256: about 1 in 50
	jr nc, .loop
.again
	call Random
	cp NUM_TMS - NUM_TM_ITEMS
	jr nc, .again
	add FIRST_SV_TM
	ld [wCurTMNum], a
	ld a, TRUE
	ld [wScriptVar], a
	ret

.none
	xor a ; FALSE
	ld [wScriptVar], a
	ret

NapHoursSlept:
; hack: called around the nap's clock screen. b = 0: remember the time; b = 1: wNapHoursLeft =
; the hours between it and now (the clock only goes forward: 0-167).
	push bc
	call UpdateTime
	call GetWeekday
	ld c, a
	ldh a, [hHours]
	ld e, a
	; hours since the start of the week = day * 24 + hour (up to 167)
	ld a, c
	add a
	add a
	add a ; day * 8
	ld c, a
	add a ; day * 16
	add c ; day * 24
	add e
	pop bc
	ld c, a
	ld a, b
	and a
	jr nz, .after
	ld a, c
	ld [wNapHoursLeft], a
	ret

.after
	ld a, [wNapHoursLeft]
	ld b, a
	ld a, c
	sub b
	jr nc, .ok
	add 7 * 24
.ok
	ld [wNapHoursLeft], a
	ret
