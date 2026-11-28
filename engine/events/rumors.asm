; hack: radio rumors. Each day one rumor is picked (wRumor, cleared by the daily reset): a
; regional variant swarms one place that day (data/wild/swarm_grass.asm, swarm_water.asm, or
; fishing), and Prof. Oak's Pokemon Talk tells about it (engine/pokegear/radio.asm).

DEF NUM_RUMORS EQU 14
DEF RUMOR_ENTRY EQU 5

RumorTable:
; species, map, 0: grass/water swarm, 1: fishing (a rumor fish replaces half the bites)
	dw RATTATA_ALOLA
	map_id ROUTE_32
	db 0
	dw SANDSHREW_ALOLA
	map_id ICE_PATH_B1F
	db 0
	dw DIGLETT_ALOLA
	map_id DIGLETTS_CAVE
	db 0
	dw GEODUDE_ALOLA
	map_id ROUTE_46
	db 0
	dw PONYTA_GALAR
	map_id ROUTE_38
	db 0
	dw CORSOLA_GALAR
	map_id ROUTE_34
	db 0
	dw ZIGZAGOON_GALAR
	map_id ROUTE_30
	db 0
	dw VOLTORB_HISUI
	map_id ROUTE_10_NORTH
	db 0
	dw QWILFISH_HISUI
	map_id ROUTE_32
	db 1
	dw TAUROS_PALDEA_COMBAT
	map_id ROUTE_39
	db 0
	dw WOOPER_PALDEA
	map_id UNION_CAVE_1F
	db 0
	dw ARTICUNO_GALAR
	map_id ICE_PATH_B3F
	db 2 ; legend (after the Elite Four, while not caught)
	dw ZAPDOS_GALAR
	map_id ROUTE_10_NORTH
	db 2 ; legend (after the Elite Four, while not caught)
	dw MOLTRES_GALAR
	map_id SILVER_CAVE_OUTSIDE
	db 2 ; legend (after the Elite Four, while not caught)

UpdateTodaysRumor:
; wRumor = today's rumor (1-NUM_RUMORS), picked the first time it's needed each day
	ld a, [wRumor]
	and a
	ret nz
.pick
	call Random
	and %1111
	cp NUM_RUMORS
	jr nc, .pick
	inc a
	ld [wRumor], a
	; a legend only after the Elite Four, while it isn't caught
	dec a
	ld hl, RumorTable
	ld bc, RUMOR_ENTRY
	call AddNTimes
	push hl
	ld bc, 4
	add hl, bc
	ld a, [hl]
	pop hl
	cp 2
	ret nz
	ld a, [hli]
	ld h, [hl]
	ld l, a
	push hl
	ld de, EVENT_BEAT_ELITE_FOUR
	ld b, CHECK_FLAG
	call EventFlagAction
	pop de
	ld a, c
	and a
	jr z, .again
	call CheckCaughtMonIndex
	ld a, c
	and a
	ret z
.again
	xor a
	ld [wRumor], a
	jr .pick

GetRumorEntry:
; hl = today's entry in RumorTable
	call UpdateTodaysRumor
	ld a, [wRumor]
	dec a
	ld hl, RumorTable
	ld bc, RUMOR_ENTRY
	jp AddNTimes

HackRumorMapCheck::
; carry if today's rumor is a grass/water swarm on map de (keeps de)
	push de
	call GetRumorEntry
	pop de
	inc hl
	inc hl
	ld a, [hli]
	cp d
	jr nz, .no
	ld a, [hli]
	cp e
	jr nz, .no
	ld a, [hl]
	and a
	jr nz, .no
	scf
	ret
.no
	and a
	ret

HackRumorFish::
; a bite while fishing: wRumorTemp = the species ID of today's rumor fish if it's a fishing
; rumor here (half the time), else 0
	xor a
	ld [wRumorTemp], a
	call GetRumorEntry
	push hl
	inc hl
	inc hl
	ld a, [wMapGroup]
	cp [hl]
	jr nz, .no
	inc hl
	ld a, [wMapNumber]
	cp [hl]
	jr nz, .no
	inc hl
	ld a, [hl]
	and a
	jr z, .no
	call Random
	and 1
	jr z, .no
	pop hl
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call GetPokemonIDFromIndex
	ld [wRumorTemp], a
	ret
.no
	pop hl
	ret

HackRumorRadio::
; for Prof. Oak's Pokemon Talk: wMonOrItemNameBuffer = today's rumor Pokemon, wStringBuffer1 =
; its place, wRumorTemp = 1
	call GetRumorEntry
	push hl
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call GetPokemonIDFromIndex
	ld [wNamedObjectIndex], a
	call GetPokemonName
	ld hl, wStringBuffer1
	ld de, wMonOrItemNameBuffer
	ld bc, MON_NAME_LENGTH
	call CopyBytes
	pop hl
	inc hl
	inc hl
	ld a, [hli]
	ld b, a
	ld c, [hl]
	call GetWorldMapLocation
	ld e, a
	farcall GetLandmarkName
	call GetRumorEntry
	ld bc, 4
	add hl, bc
	ld a, [hl]
	cp 2
	ld a, 1 ; a swarm
	jr nz, .got
	ld a, 2 ; a legend
.got
	ld [wRumorTemp], a
	ret
