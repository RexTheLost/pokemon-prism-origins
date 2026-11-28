; hack: the Generation 3 legendaries. They appear once the Elite Four is beaten; any that
; haven't been caught appear again each time the player enters the Hall of Fame.

Gen3Legendaries:
; Static ones: show the object again (clear its event flag) if the species isn't caught.
	ld hl, Gen3StaticLegendaries
.loop
	ld a, [hli]
	ld e, a
	ld a, [hli]
	ld d, a
	and e
	inc a
	jr z, .roamers
	ld a, [hli]
	ld c, a
	ld a, [hli]
	ld b, a
	push hl
	push bc
	call CheckCaughtMonIndex
	ld a, c
	pop de
	and a
	jr nz, .next
	ld b, RESET_FLAG
	call EventFlagAction
.next
	pop hl
	jr .loop

.roamers
; Latias and Latios: (re)start roaming if not caught and not roaming now.
	ld de, LATIAS
	call CheckCaughtMonIndex
	ld a, c
	and a
	jr nz, .latios
	ld a, [wRoamMon3Species]
	and a
	jr nz, .latios
	ld hl, LATIAS
	call GetPokemonIDFromIndex
	ld [wRoamMon3Species], a
	ld a, 40
	ld [wRoamMon3Level], a
	ld a, GROUP_ROUTE_45
	ld [wRoamMon3MapGroup], a
	ld a, MAP_ROUTE_45
	ld [wRoamMon3MapNumber], a
	xor a ; generate new stats
	ld [wRoamMon3HP], a

.latios
	ld de, LATIOS
	call CheckCaughtMonIndex
	ld a, c
	and a
	ret nz
	ld a, [wRoamMon4Species]
	and a
	ret nz
	ld hl, LATIOS
	call GetPokemonIDFromIndex
	ld [wRoamMon4Species], a
	ld a, 40
	ld [wRoamMon4Level], a
	ld a, GROUP_ROUTE_5
	ld [wRoamMon4MapGroup], a
	ld a, MAP_ROUTE_5
	ld [wRoamMon4MapNumber], a
	xor a ; generate new stats
	ld [wRoamMon4HP], a
	ret

HideGen3Legendaries:
; New game: the static ones are hidden (their object event flags set).
	ld hl, Gen3StaticLegendaries
.loop
	ld a, [hli]
	and [hl]
	inc a
	ret z
	inc hl
	ld a, [hli]
	ld e, a
	ld a, [hli]
	ld d, a
	push hl
	ld b, SET_FLAG
	call EventFlagAction
	pop hl
	jr .loop

Gen3StaticLegendaries:
; species, object event flag
	dw DEOXYS, EVENT_MT_MOON_SQUARE_DEOXYS
	dw RAYQUAZA, EVENT_DRAGONS_DEN_B1F_RAYQUAZA
	dw REGIROCK, EVENT_RUINS_OF_ALPH_REGIROCK
	dw REGISTEEL, EVENT_RUINS_OF_ALPH_REGISTEEL
	dw REGICE, EVENT_RUINS_OF_ALPH_REGICE
	dw KYOGRE, EVENT_WHIRL_ISLAND_KYOGRE
	dw GROUDON, EVENT_CINNABAR_VOLCANO_GROUDON
	dw JIRACHI, EVENT_LAKE_OF_RAGE_JIRACHI
	dw ARTICUNO_GALAR, EVENT_ICE_PATH_B3F_ARTICUNO_GALAR
	dw ZAPDOS_GALAR, EVENT_ROUTE_10_NORTH_ZAPDOS_GALAR
	dw MOLTRES_GALAR, EVENT_SILVER_CAVE_OUTSIDE_MOLTRES_GALAR
	dw -1
