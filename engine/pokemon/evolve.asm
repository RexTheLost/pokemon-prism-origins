EvolvePokemon:
	ld hl, wEvolvableFlags
	xor a
	ld [hl], a
	ld a, [wCurPartyMon]
	ld c, a
	ld b, SET_FLAG
	call EvoFlagAction
EvolveAfterBattle:
	xor a
	ld [wMonTriedToEvolve], a
	dec a
	ld [wCurPartyMon], a
	push hl
	push bc
	push de
	ld hl, wPartyCount

	push hl

EvolveAfterBattle_MasterLoop:
	ld hl, wCurPartyMon
	inc [hl]

	pop hl

	inc hl
	ld a, [hl]
	cp $ff
	jp z, .ReturnToMap

	ld [wEvolutionOldSpecies], a

	push hl
	ld a, [wCurPartyMon]
	ld c, a
	ld hl, wEvolvableFlags
	ld b, CHECK_FLAG
	call EvoFlagAction
	ld a, c
	and a
	jp z, EvolveAfterBattle_MasterLoop

	ld a, [wEvolutionOldSpecies]
	call GetPokemonIndexFromID
	ld b, h
	ld c, l
	ld hl, EvosAttacksPointers
	ld a, BANK(EvosAttacksPointers)
	call LoadDoubleIndirectPointer
	ldh [hTemp], a

	push hl
	xor a
	ld [wMonType], a
	predef CopyMonToTempMon
	pop hl

.loop
	call GetNextEvoAttackByte
	and a
	jr z, EvolveAfterBattle_MasterLoop

	ld b, a

	cp EVOLVE_TRADE
	jp z, .trade

	ld a, [wLinkMode]
	and a
	jp nz, .dont_evolve_check

	ld a, b
	cp EVOLVE_ITEM
	jp z, .item
	cp EVOLVE_ITEM_GENDER ; hack
	jp z, .item_gender

	ld a, [wForceEvolution]
	and a
	jp nz, .dont_evolve_check

	ld a, b
	cp EVOLVE_LEVEL
	jp z, .level

	cp EVOLVE_HAPPINESS
	jr z, .happiness

	cp EVOLVE_PERSONALITY ; hack
	jr z, .personality

	cp EVOLVE_ITEM_GENDER ; hack: later generations' methods
	jp nc, .later_methods

; EVOLVE_STAT
	call GetNextEvoAttackByte
	ld c, a
	ld a, [wTempMonLevel]
	cp c
	jp c, .skip_evolution_species_parameter

	call IsMonHoldingEverstone
	jp z, .skip_evolution_species_parameter

	push hl
	ld de, wTempMonAttack
	ld hl, wTempMonDefense
	ld c, 2
	call CompareBytes
	ld c, ATK_EQ_DEF
	jr z, .got_tyrogue_evo
	ld c, ATK_LT_DEF
	jr c, .got_tyrogue_evo
	ld c, ATK_GT_DEF
.got_tyrogue_evo
	pop hl

	call GetNextEvoAttackByte
	cp c
	jp nz, .skip_evolution_species
	jp .proceed

.personality
; hack: like a level-up evolution, but only if the parity of the Attack DV matches
; (Wurmple: about half evolve into each of its two evolutions)
	call GetNextEvoAttackByte
	ld c, a
	ld a, [wTempMonLevel]
	cp c
	jp c, .skip_evolution_species_parameter
	call IsMonHoldingEverstone
	jp z, .skip_evolution_species_parameter
	ld a, [wTempMonDVs]
	swap a
	and 1
	ld c, a
	call GetNextEvoAttackByte
	cp c
	jp nz, .skip_evolution_species
	jp .proceed

.happiness
	ld a, [wTempMonHappiness]
	cp HAPPINESS_TO_EVOLVE
	jp c, .skip_evolution_species_parameter

	call IsMonHoldingEverstone
	jp z, .skip_evolution_species_parameter

	call GetNextEvoAttackByte
	cp TR_ANYTIME
	jp z, .proceed
	cp TR_FAIRY_MOVE ; hack
	jr z, .happiness_fairy_move
	cp TR_MORNDAY
	jr z, .happiness_daylight

; TR_NITE
	ld a, [wTimeOfDay]
	cp NITE_F
	jp nz, .skip_evolution_species
	jp .proceed

.happiness_daylight
	ld a, [wTimeOfDay]
	cp NITE_F
	jp z, .skip_evolution_species
	jp .proceed

.happiness_fairy_move
; hack: high friendship and knows a Fairy-type move (Eevee -> Sylveon)
	push hl
	push bc
	ld de, wTempMonMoves
	ld b, NUM_MOVES
.fairy_move_loop
	ld a, [de]
	and a
	jr z, .fairy_move_next
	push de
	push bc
	ld l, a
	ld a, MOVE_TYPE
	call GetMoveAttribute
	pop bc
	pop de
	cp FAIRY
	jr z, .fairy_move_found
.fairy_move_next
	inc de
	dec b
	jr nz, .fairy_move_loop
	pop bc
	pop hl
	jp .skip_evolution_species

.fairy_move_found
	pop bc
	pop hl
	jp .proceed

.item_gender
; hack: a stone or item used on a Pokémon of the given gender (Kirlia -> Gallade)
	call GetNextEvoAttackByte
	ld b, a
	call GetNextEvoAttackByte
	ld c, a
	ld a, [wCurItem]
	cp b
	jp nz, .skip_evolution_species
	ld a, [wForceEvolution]
	and a
	jp z, .skip_evolution_species
	ld a, [wLinkMode]
	and a
	jp nz, .skip_evolution_species
	ld a, [wTempMonTraits]
	rlca
	rlca ; TRAIT_FEMALE_F -> bit 0
	and 1
	cp c
	jp nz, .skip_evolution_species
	jp .proceed

.later_methods
; hack: EVOLVE_MOVE and the other level-up methods of later generations (two parameters)
	push af
	call IsMonHoldingEverstone
	jr z, .later_everstone
	pop af
	cp EVOLVE_MOVE
	jr z, .knows_move
	cp EVOLVE_HOLD
	jr z, .hold
	cp EVOLVE_PARTY
	jp z, .party
	cp EVOLVE_LEVEL_TIME
	jr z, .level_time
	cp EVOLVE_CRITS
	jp z, .crits
	cp EVOLVE_MOVE_USES
	jp z, .move_uses
	jp .skip_evolution_species_two_parameters

.later_everstone
	pop af
	jp .skip_evolution_species_two_parameters

.knows_move
	call GetNextEvoAttackByte
	ld c, a
	call GetNextEvoAttackByte
	ld b, a
	call .TempMonKnowsMoveBC
	jp nc, .skip_evolution_species
	jp .proceed

.hold
	call GetNextEvoAttackByte
	ld b, a
	call GetNextEvoAttackByte
	ld c, a
	ld a, [wTempMonItem]
	cp b
	jp nz, .skip_evolution_species
	call .TimeMatchesC
	jp nz, .skip_evolution_species
	xor a
	ld [wTempMonItem], a ; used up
	jp .proceed

.level_time
	call GetNextEvoAttackByte
	ld b, a
	call GetNextEvoAttackByte
	ld c, a
	ld a, [wTempMonLevel]
	cp b
	jp c, .skip_evolution_species
	call .TimeMatchesC
	jp nz, .skip_evolution_species
	jp .proceed

.party
	call GetNextEvoAttackByte
	ld c, a
	call GetNextEvoAttackByte
	ld b, a
	push hl
	ld hl, wPartySpecies
.party_loop
	ld a, [hli]
	cp -1
	jr z, .party_no
	cp EGG
	jr z, .party_loop
	push hl
	push bc
	call GetPokemonIndexFromID
	pop bc
	ld a, l
	cp c
	jr nz, .party_next
	ld a, h
	cp b
	jr z, .party_yes
.party_next
	pop hl
	jr .party_loop
.party_yes
	pop hl
	pop hl
	jp .proceed
.party_no
	pop hl
	jp .skip_evolution_species

.crits
; critical hits it landed in the battle that just ended (wCritCounts)
	call GetNextEvoAttackByte
	ld b, a
	call GetNextEvoAttackByte
	ld a, [wBattleMode]
	and a
	jp z, .skip_evolution_species
	push hl
	ld a, [wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, wCritCounts
	add hl, de
	ld a, [hl]
	pop hl
	cp b
	jp c, .skip_evolution_species
	jp .proceed

.move_uses
; its party slot's count of uses of the evolution's move (wMoveUseCounts; see HackCountMoveUse)
	call GetNextEvoAttackByte
	call GetNextEvoAttackByte
	push hl
	ld a, [wCurPartyMon]
	ld e, a
	ld d, 0
	ld hl, wMoveUseCounts
	add hl, de
	ld a, [hl]
	pop hl
	cp MOVE_USES_TO_EVOLVE
	jp c, .skip_evolution_species
	jp .proceed

.TimeMatchesC:
; z if the time of day fits trigger c (TR_ANYTIME, TR_MORNDAY, TR_NITE)
	ld a, c
	cp TR_ANYTIME
	ret z
	ld a, [wTimeOfDay]
	cp NITE_F
	ld a, c
	jr z, .time_nite
	cp TR_MORNDAY
	ret
.time_nite
	cp TR_NITE
	ret

.TempMonKnowsMoveBC:
; carry if one of wTempMonMoves is move (index) bc; keeps hl
	push hl
	ld hl, wTempMonMoves
	ld e, NUM_MOVES
.knows_loop
	ld a, [hli]
	and a
	jr z, .knows_next
	push hl
	push de
	push bc
	call GetMoveIndexFromID
	pop bc
	ld a, l
	cp c
	jr nz, .knows_no
	ld a, h
	cp b
	jr nz, .knows_no
	pop de
	pop hl
	pop hl
	scf
	ret
.knows_no
	pop de
	pop hl
.knows_next
	dec e
	jr nz, .knows_loop
	pop hl
	and a
	ret

.trade
	ld a, [wLinkMode]
	and a
	jr z, .trade_by_level ; hack

	call IsMonHoldingEverstone
	jp z, .skip_evolution_species_parameter

	call GetNextEvoAttackByte
	ld b, a
	inc a
	jr z, .proceed

	ld a, [wLinkMode]
	cp LINK_TIMECAPSULE
	jp z, .skip_evolution_species

	ld a, [wTempMonItem]
	cp b
	jp nz, .skip_evolution_species

	xor a
	ld [wTempMonItem], a
	jr .proceed

.trade_by_level
; hack: trade evolutions also happen on level-up from TRADE_EVOLVE_LEVEL; if the trade
; needs a held item, the Pokémon must hold it, and it's used up
	ld a, [wForceEvolution]
	and a
	jp nz, .skip_evolution_species_parameter
	ld a, [wTempMonLevel]
	cp TRADE_EVOLVE_LEVEL
	jp c, .skip_evolution_species_parameter
	call IsMonHoldingEverstone
	jp z, .skip_evolution_species_parameter
	call GetNextEvoAttackByte
	ld b, a
	inc a
	jr z, .proceed
	ld a, [wTempMonItem]
	cp b
	jp nz, .skip_evolution_species
	xor a
	ld [wTempMonItem], a
	jr .proceed

.item
	call GetNextEvoAttackByte
	ld b, a
	ld a, [wCurItem]
	cp b
	jp nz, .skip_evolution_species

	ld a, [wForceEvolution]
	and a
	jp z, .skip_evolution_species
	ld a, [wLinkMode]
	and a
	jp nz, .skip_evolution_species
	jr .proceed

.level
	call GetNextEvoAttackByte
	ld b, a
	ld a, [wTempMonLevel]
	cp b
	jp c, .skip_evolution_species
	call IsMonHoldingEverstone
	jp z, .skip_evolution_species
	call IsHeldItemForLaterTradeEvo ; hack
	jp c, .skip_evolution_species

.proceed
	ld a, [wTempMonLevel]
	ld [wCurPartyLevel], a
	ld a, $1
	ld [wMonTriedToEvolve], a

	ldh a, [hTemp]
	call GetFarWord
	call GetPokemonIDFromIndex
	ld [wEvolutionNewSpecies], a
	ld a, [wCurPartyMon]
	ld hl, wPartyMonNicknames
	call GetNickname
	call CopyName1
	ld hl, EvolvingText
	call PrintText

	ld c, 50
	call DelayFrames

	xor a
	ldh [hBGMapMode], a
	hlcoord 0, 0
	lb bc, 12, 20
	call ClearBox

	ld a, $1
	ldh [hBGMapMode], a
	call ClearSprites

	farcall EvolutionAnimation

	push af
	call ClearSprites
	pop af
	jp c, CancelEvolution

	ld hl, CongratulationsYourPokemonText
	call PrintText

	ld a, [wEvolutionNewSpecies]
	ld [wCurSpecies], a
	ld [wTempMonSpecies], a
	ld [wNamedObjectIndex], a
	call GetPokemonName

	push hl
	ld hl, EvolvedIntoText
	call PrintTextboxText
	farcall StubbedTrainerRankings_MonsEvolved

	ld de, MUSIC_NONE
	call PlayMusic
	ld de, SFX_CAUGHT_MON
	call PlaySFX
	call WaitSFX

	ld c, 40
	call DelayFrames

	call ClearTilemap
	call UpdateSpeciesNameIfNotNicknamed
	call GetBaseData

	ld hl, wTempMonExp + 2
	ld de, wTempMonMaxHP
	ld b, TRUE
	predef CalcMonStats

	ld a, [wCurPartyMon]
	ld hl, wPartyMons
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld e, l
	ld d, h
	ld bc, MON_MAXHP
	add hl, bc
	ld a, [hli]
	ld b, a
	ld c, [hl]
	ld hl, wTempMonMaxHP + 1
	ld a, [hld]
	sub c
	ld c, a
	ld a, [hl]
	sbc b
	ld b, a
	ld hl, wTempMonHP + 1
	ld a, [hl]
	add c
	ld [hld], a
	ld a, [hl]
	adc b
	ld [hl], a

	ld hl, wTempMonSpecies
	ld bc, PARTYMON_STRUCT_LENGTH
	call CopyBytes

	ld a, [wCurSpecies]
	ld [wTempSpecies], a
	xor a
	ld [wMonType], a
	ld a, [wEvolutionOldSpecies] ; hack: the move menus share its RAM (TryShedinja needs it)
	push af
	ld a, [wCurPartyLevel] ; hack: first the moves learned on evolution (level EVOLUTION_MOVE)
	push af
	ld a, EVOLUTION_MOVE
	ld [wCurPartyLevel], a
	call LearnLevelMoves
	pop af
	ld [wCurPartyLevel], a
	call LearnLevelMoves
	pop af
	ld [wEvolutionOldSpecies], a
	ld a, [wTempSpecies]
	call SetSeenAndCaughtMon

	ld a, [wTempSpecies]
	call GetPokemonIndexFromID
	ld a, l
	sub LOW(UNOWN)
	if HIGH(UNOWN) == 0
		or h
	else
		jr nz, .skip_unown
		if HIGH(UNOWN) == 1
			dec h
		else
			ld a, h
			cp HIGH(UNOWN)
		endc
	endc
	jr nz, .skip_unown
	ld hl, wTempMonDVs
	predef GetUnownLetter
	callfar UpdateUnownDex

.skip_unown
	call TryShedinja ; hack
	pop de
	pop hl
	ld a, [wTempMonSpecies]
	ld [hl], a
	push hl
	ld l, e
	ld h, d
	jp EvolveAfterBattle_MasterLoop

.dont_evolve_check
	ld a, b
	cp EVOLVE_STAT ; hack: EVOLVE_STAT and later types have two parameters
	jr c, .skip_evolution_species_parameter
.skip_evolution_species_two_parameters
	inc hl
.skip_evolution_species_parameter
	inc hl
.skip_evolution_species
	inc hl
	inc hl
	jp .loop

.UnusedReturnToMap: ; unreferenced
	pop hl
.ReturnToMap:
	pop de
	pop bc
	pop hl
	ld a, [wLinkMode]
	and a
	ret nz
	ld a, [wBattleMode]
	and a
	ret nz
	ld a, [wMonTriedToEvolve]
	and a
	call nz, RestartMapMusic
	ret

UpdateSpeciesNameIfNotNicknamed:
	ld a, [wCurSpecies]
	push af
	ld a, [wBaseSpecies]
	ld [wNamedObjectIndex], a
	call GetPokemonName
	pop af
	ld [wCurSpecies], a
	ld hl, wStringBuffer1
	ld de, wStringBuffer2
.loop
	ld a, [de]
	inc de
	cp [hl]
	inc hl
	ret nz
	cp '@'
	jr nz, .loop

	ld a, [wCurPartyMon]
	ld bc, MON_NAME_LENGTH
	ld hl, wPartyMonNicknames
	call AddNTimes
	push hl
	ld a, [wCurSpecies]
	ld [wNamedObjectIndex], a
	call GetPokemonName
	ld hl, wStringBuffer1
	pop de
	ld bc, MON_NAME_LENGTH
	jp CopyBytes

CancelEvolution:
	ld hl, StoppedEvolvingText
	call PrintText
	call ClearTilemap
	jp EvolveAfterBattle_MasterLoop

IsMonHoldingEverstone:
	push hl
	ld a, [wCurPartyMon]
	ld hl, wPartyMon1Item
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	ld a, [hl]
	cp EVERSTONE
	pop hl
	ret

CongratulationsYourPokemonText:
	text_far _CongratulationsYourPokemonText
	text_end

EvolvedIntoText:
	text_far _EvolvedIntoText
	text_end

StoppedEvolvingText:
	text_far _StoppedEvolvingText
	text_end

EvolvingText:
	text_far _EvolvingText
	text_end

LearnLevelMoves:
	ld a, [wTempSpecies]
	ld [wCurPartySpecies], a
	call GetPokemonIndexFromID
	ld b, h
	ld c, l
	ld hl, EvosAttacksPointers
	ld a, BANK(EvosAttacksPointers)
	call LoadDoubleIndirectPointer
	ldh [hTemp], a
	call SkipEvolutions

.find_move
	call GetNextEvoAttackByte
	and a
	jr z, .done

	ld b, a
	ld a, [wCurPartyLevel]
	cp b
	call GetNextEvoAttackByte
	ld e, a
	call GetNextEvoAttackByte
	ld d, a
	jr nz, .find_move

	push hl
	ld h, d
	ld l, e
	call GetMoveIDFromIndex
	ld d, a
	ld hl, wPartyMon1Moves
	ld a, [wCurPartyMon]
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes

	ld b, NUM_MOVES
.check_move
	call GetNextEvoAttackByte
	cp d
	jr z, .has_move
	dec b
	jr nz, .check_move
	jr .learn
.has_move

	pop hl
	jr .find_move

.learn
	ld a, d
	ld [wPutativeTMHMMove], a
	ld [wNamedObjectIndex], a
	call GetMoveName
	call CopyName1
	predef LearnMove
	pop hl
	jr .find_move

.done
	ld a, [wCurPartySpecies]
	ld [wTempSpecies], a
	ret

FillMoves:
; Fill in moves at de for wCurPartySpecies at wCurPartyLevel

	push hl
	push de
	push bc
	ld a, [wCurPartySpecies]
	call GetPokemonIndexFromID
	ld b, h
	ld c, l
	ld hl, EvosAttacksPointers
	ld a, BANK(EvosAttacksPointers)
	call LoadDoubleIndirectPointer
	ldh [hTemp], a
	call SkipEvolutions
	jr .GetLevel

.NextMove:
	pop de
.GetMove:
	inc hl
	inc hl
.GetLevel:
	call GetNextEvoAttackByte
	and a
	jp z, .done
	ld b, a
	ld a, [wCurPartyLevel]
	cp b
	jp c, .done
	ld a, [wSkipMovesBeforeLevelUp]
	and a
	jr z, .CheckMove
	ld a, [wPrevPartyLevel]
	cp b
	jr nc, .GetMove

.CheckMove:
	push de
	ld c, NUM_MOVES
	ldh a, [hTemp]
	push hl
	call GetFarWord
	call GetMoveIDFromIndex
	pop hl
	ld b, a
.CheckRepeat:
	ld a, [de]
	inc de
	cp b
	jr z, .NextMove
	dec c
	jr nz, .CheckRepeat
	pop de
	push de
	ld c, NUM_MOVES
.CheckSlot:
	ld a, [de]
	and a
	jr z, .LearnMove
	inc de
	dec c
	jr nz, .CheckSlot
	pop de
	push de
	push hl
	ld h, d
	ld l, e
	call ShiftMoves
	ld a, [wEvolutionOldSpecies]
	and a
	jr z, .ShiftedMove
	push de
	ld bc, wPartyMon1PP - (wPartyMon1Moves + NUM_MOVES - 1)
	add hl, bc
	ld d, h
	ld e, l
	call ShiftMoves
	pop de

.ShiftedMove:
	pop hl

.LearnMove:
	ldh a, [hTemp]
	push hl
	call GetFarWord
	call GetMoveIDFromIndex
	pop hl
	ld b, a
	ld [de], a
	ld a, [wEvolutionOldSpecies]
	and a
	jr z, .NextMove
	push hl
	ld a, b
	ld hl, MON_PP - MON_MOVES
	add hl, de
	push hl
	ld l, a
	ld a, MOVE_PP
	call GetMoveAttribute
	pop hl
	ld [hl], a
	pop hl
	jp .NextMove

.done
	pop bc
	pop de
	pop hl
	ret

ShiftMoves:
	ld c, NUM_MOVES - 1
.loop
	inc de
	ld a, [de]
	ld [hli], a
	dec c
	jr nz, .loop
	ret

EvoFlagAction:
	push de
	ld d, $0
	predef SmallFarFlagAction
	pop de
	ret

GetLowestEvolutionStage:: ; (hack: also for nap Eggs)
; Return the first mon to evolve into wCurPartySpecies.
; Instead of looking it up, we just load it from a table. This is a lot more efficient.
	ld a, [wCurPartySpecies]
	call GetPokemonIndexFromID
	ld bc, FirstEvoStages - 2
	add hl, hl
	add hl, bc
	ld a, BANK(FirstEvoStages)
	call GetFarWord
	call GetPokemonIDFromIndex
	ld [wCurPartySpecies], a
	ret

SkipEvolutions::
; Receives a pointer to the evos and attacks for a mon in b:hl, and skips to the attacks.
	ld a, b
	call GetFarByte
	inc hl
	and a
	ret z
	cp EVOLVE_STAT ; hack: EVOLVE_STAT and later types have two parameters
	jr c, .no_extra_skip
	inc hl
.no_extra_skip
	inc hl
	inc hl
	inc hl
	jr SkipEvolutions

DetermineEvolutionItemResults::
; in: b:de: pointer to evos and attacks struct, wCurItem: item
; out: de: species ID or zero; a, b, hl: clobbered
	ld h, d
	ld l, e
	ld de, 0
	ld a, b
	ldh [hTemp], a
.loop
	call GetNextEvoAttackByte
	and a
	ret z
	cp EVOLVE_ITEM_GENDER ; hack: an item for one gender (the evolution itself checks the gender)
	jr z, .item_gender
	cp EVOLVE_STAT ; hack: EVOLVE_STAT and later types have two parameters
	jr nc, .skip_species_two_parameters
	cp EVOLVE_ITEM
	jr nz, .skip_species_parameter
	call GetNextEvoAttackByte
	ld b, a
	ld a, [wCurItem]
	cp b
	jr nz, .skip_species
.got_species
	ldh a, [hTemp]
	call GetFarWord
	ld d, h
	ld e, l
	ret

.item_gender
; (the gender of party Pokémon wCurPartyMon)
	call GetNextEvoAttackByte
	ld b, a
	call GetNextEvoAttackByte
	ld c, a
	ld a, [wCurItem]
	cp b
	jr nz, .skip_species
	push hl
	push bc
	ld a, [wCurPartyMon]
	ld hl, wPartyMon1Traits
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	pop bc
	ld a, [hl]
	pop hl
	rlca
	rlca ; TRAIT_FEMALE_F -> bit 0
	and 1
	cp c
	jr z, .got_species
	jr .skip_species

.skip_species_two_parameters
	inc hl
.skip_species_parameter
	inc hl
.skip_species
	inc hl
	inc hl
	jr .loop

GetNextEvoAttackByte:
	ldh a, [hTemp]
	call GetFarByte
	inc hl
	ret

TryShedinja:
; hack: when Nincada evolves, Shedinja also appears in an empty party slot if there's a
; Poké Ball in the bag (the ball is used up), as in the modern games.
	ld a, [wEvolutionOldSpecies]
	call GetPokemonIndexFromID
	ld a, h
	cp HIGH(NINCADA)
	ret nz
	ld a, l
	cp LOW(NINCADA)
	ret nz
	ld a, [wPartyCount]
	cp PARTY_LENGTH
	ret nc
; (the item being used, eg. a Rare Candy, is used up after this: keep it)
	ld a, [wCurItem]
	push af
	ld a, [wItemQuantityChange]
	push af
	ld a, [wCurItemQuantity]
	push af
	ld a, POKE_BALL
	ld [wCurItem], a
	ld hl, wNumBalls
	call CheckItem
	jr nc, .no_ball
	ld a, 1
	ld [wItemQuantityChange], a
	ld a, -1
	ld [wCurItemQuantity], a
	ld hl, wNumBalls
	call TossItem
	scf
.no_ball
	pop bc
	ld a, b
	ld [wCurItemQuantity], a
	pop bc
	ld a, b
	ld [wItemQuantityChange], a
	pop bc
	ld a, b
	ld [wCurItem], a
	ret nc

; the new slot
	ld a, [wPartyCount]
	ld e, a                 ; e = new slot
	inc a
	ld [wPartyCount], a
	ld hl, SHEDINJA
	call GetPokemonIDFromIndex
	ld [wCurSpecies], a
	ld [wCurPartySpecies], a
	ld hl, wPartySpecies
	ld d, 0
	add hl, de
	ld [hli], a
	ld [hl], -1

; copy the evolved mon (Ninjask), then make it Shedinja
	push de
	ld a, [wCurPartyMon]
	ld hl, wPartyMons
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	push hl
	ld a, e
	ld hl, wPartyMons
	call AddNTimes
	ld d, h
	ld e, l
	pop hl
	push de
	call CopyBytes
	pop hl                  ; hl = Shedinja's struct
	ld a, [wCurSpecies]
	ld [hl], a              ; MON_SPECIES
	ld bc, MON_ITEM
	add hl, bc
	ld [hl], NO_ITEM
	ld bc, MON_STATUS - MON_ITEM
	add hl, bc
	xor a
	ld [hl], a
	push hl
	call GetBaseData
	pop hl
	ld bc, MON_STAT_EXP - 1 - MON_STATUS
	add hl, bc              ; stat exp - 1
	push hl
	ld bc, MON_MAXHP - (MON_STAT_EXP - 1)
	add hl, bc
	ld d, h
	ld e, l                 ; de = max HP
	pop hl
	push de
	ld b, TRUE
	predef CalcMonStats
	pop hl                  ; max HP
	ld a, [hli]
	ld b, a
	ld c, [hl]
	ld de, MON_HP - MON_MAXHP - 1
	add hl, de
	ld a, b
	ld [hli], a             ; HP = max HP
	ld [hl], c
	pop de                  ; e = new slot

; nickname and OT
	push de
	ld a, [wCurSpecies]
	ld [wNamedObjectIndex], a
	call GetPokemonName
	ld a, e
	ld hl, wPartyMonNicknames
	ld bc, MON_NAME_LENGTH
	call AddNTimes
	ld d, h
	ld e, l
	ld hl, wStringBuffer1
	ld bc, MON_NAME_LENGTH
	call CopyBytes
	pop de
	push de
	ld a, [wCurPartyMon]
	ld hl, wPartyMonOTs
	ld bc, NAME_LENGTH
	call AddNTimes
	push hl
	ld a, e
	ld hl, wPartyMonOTs
	ld bc, NAME_LENGTH
	call AddNTimes
	ld d, h
	ld e, l
	pop hl
	ld bc, NAME_LENGTH
	call CopyBytes
	pop de

	ld a, [wCurSpecies]
	call SetSeenAndCaughtMon
	ld hl, ShedinjaAppearedText
	jp PrintText

ShedinjaAppearedText:
	text "A #MON appeared"
	line "in the empty BALL!"
	prompt

IsHeldItemForLaterTradeEvo:
; hack: carry if the Pokémon holds the item that one of the following evolutions of its
; list needs (EVOLVE_TRADE), so a Slowpoke holding a King's Rock waits for Slowking
; instead of becoming Slowbro. hl points to the current evolution's species.
	ld a, [wTempMonItem]
	and a
	ret z
	ld c, a
	push hl
	inc hl
	inc hl
.loop
	call GetNextEvoAttackByte
	and a
	jr z, .no
	ld b, a
	call GetNextEvoAttackByte ; first parameter
	ld e, a
	ld a, b
	cp EVOLVE_STAT ; EVOLVE_STAT and later types have two parameters
	jr c, .one_parameter
	inc hl
.one_parameter
	inc hl
	inc hl
	ld a, b
	cp EVOLVE_TRADE
	jr nz, .loop
	ld a, e
	cp c
	jr nz, .loop
	pop hl
	scf
	ret
.no
	pop hl
	and a
	ret
