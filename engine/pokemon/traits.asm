; hack: a Pokémon's traits byte (MON_TRAITS / *Traits): shiny (TRAIT_SHINY_F), female
; (TRAIT_FEMALE_F) and the Special Defense DV (TRAIT_SPDEF_DV_MASK). In the original game
; all three came from the DVs; now they are their own values:
;  - wild Pokémon, gifts: rolled (RandomTraits): shiny 1 in 8192, gender by the species'
;    ratio, Special Defense DV 0-15
;  - eggs (EggTraits): shiny 1 in 64 if a parent is shiny, else 1 in 8192
;  - trainers, in-game trades, the Odd Egg, roamers, Pokémon from elsewhere: from their DVs,
;    as the original game did (TraitsFromDVs), so nothing about them changes
; Called with farcall: inputs in bc/de, the result in b.

GetSpeciesGenderRatio:
; a = gender ratio (BASE_GENDER) of 8-bit species c
	push hl
	push bc
	ld a, c
	call GetPokemonIndexFromID
	ld b, h
	ld c, l
	ld hl, BaseData
	ld a, BANK(BaseData)
	call LoadIndirectPointer
	jr z, .unknown
	ld bc, BASE_GENDER
	add hl, bc
	call GetFarByte
	jr .done
.unknown
	ld a, GENDER_UNKNOWN
.done
	pop bc
	pop hl
	ret

GenderBitFromValue:
; a = 1 << TRAIT_FEMALE_F if a Pokémon of species c with gender value a (0-255) is female,
; else 0 (the values up to the species' ratio are female, as in GetGender)
	push de
	ld d, a
	call GetSpeciesGenderRatio
	cp GENDER_UNKNOWN
	jr z, .male
	and a ; GENDER_F0
	jr z, .male
	cp GENDER_F100
	jr z, .female
	cp d
	jr c, .male
.female
	ld a, 1 << TRAIT_FEMALE_F
	pop de
	ret
.male
	xor a
	pop de
	ret

CheckShinyDVs:
; carry if the DVs at hl are the original game's shiny ones (Defense, Speed and Special 10,
; Attack 2, 3, 6, 7, 10, 11, 14 or 15)
	push hl
	ld a, [hl]
	and %0010 << 4
	jr z, .no
	ld a, [hli]
	and %1111
	cp 10
	jr nz, .no
	ld a, [hl]
	and %1111 << 4
	cp 10 << 4
	jr nz, .no
	ld a, [hl]
	and %1111
	cp 10
	jr nz, .no
	pop hl
	scf
	ret
.no
	pop hl
	and a
	ret

TraitsFromDVs:
; b = traits from the DVs at de, for 8-bit species c, as the original game derived them
	push de
	push hl
	ld h, d
	ld l, e
	ld a, [hli]
	and $f0
	ld b, a
	ld a, [hld]
	and $f0
	swap a
	or b                ; Attack DV, Speed DV: the gender value GetGender used
	call GenderBitFromValue
	ld b, a
	inc hl
	ld a, [hld]
	and $f              ; the Special DV
	or b
	ld b, a
	call CheckShinyDVs
	jr nc, .done
	set TRAIT_SHINY_F, b
.done
	pop hl
	pop de
	ret

RandomTraits:
; b = new traits for 8-bit species c
	call Random
	call GenderBitFromValue
	ld b, a
	call Random
	and TRAIT_SPDEF_DV_MASK
	or b
	ld b, a
	call RollShiny
	ret nc
	set TRAIT_SHINY_F, b
	ret

RollShiny:
; carry 1 time in 8192
	call Random
	and a
	ret nz
	call Random
	cp 8
	ret

EggTraits:
; wEggMonTraits for the egg; its gender was rolled before (in wTempMonTraits, for choosing
; the parent of its DVs); de = the traits of the parent whose Defense DV it got (its Special
; Defense DV is inherited the same way: 3 bits, the 4th random), or 0 when none
	ld a, [wTempMonTraits]
	and 1 << TRAIT_FEMALE_F
	ld b, a
	ld a, d
	or e
	jr z, .random_spdef
	ld a, [de]
	and %0111
	ld c, a
	call Random
	and %1000
	or c
	jr .got_spdef
.random_spdef
	call Random
	and TRAIT_SPDEF_DV_MASK
.got_spdef
	or b
	ld b, a
	ld a, [wBreedMon1Traits]
	ld c, a
	ld a, [wBreedMon2Traits]
	or c
	bit TRAIT_SHINY_F, a
	jr z, .normal_odds
	call Random         ; a shiny parent: 1 in 64
	cp 4
	jr nc, .store
	jr .shiny
.normal_odds
	call RollShiny
	jr nc, .store
.shiny
	set TRAIT_SHINY_F, b
.store
	ld a, b
	ld [wEggMonTraits], a
	ret
