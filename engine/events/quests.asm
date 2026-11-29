; hack: rumour board quests (the notes on the Pokémon Center boards; data from
; tools/hack/quests.py in data/events/quest_data.asm). A note's steps only count while it's
; carried. People with a step start their scripts with setval TALKER_<n> / callstd
; QuestTalkScript; FIND spots run QuestFindScript; VISIT steps are checked on every step
; (QuestStepCheck, from CountStep); KO steps count wild Pokémon knocked out (QuestKnockOut).
;
; A note is a byte ("ref"): 1-NUM_QUESTS a board's own quest (its state in wQuestState);
; NOTE_GENERIC + i a carried generic quest (wGenericNotes entry i: board + 1 (0: free),
; which one, steps done, knock-out count); NOTE_PREVIEW the generic quest on the board slot being read.

DEF QUEST_ENTRY_SIZE EQU 18
DEF QSTEP_SIZE EQU 12
DEF wQuestEntry EQUS "wStringBuffer4" ; species, board, needs, money, item, count, title, teaser, steps, number of steps
DEF wQuestStep EQUS "wStringBuffer5"  ; type, args 1-4, flags, hint, say
DEF wQuestFarText EQUS "wStringBuffer3"
DEF wPreviewBoard EQUS "wStringBuffer1"     ; (wBoardIndex) the board and generic quest
DEF wPreviewGeneric EQUS "wStringBuffer1 + 16" ; of NOTE_PREVIEW
DEF NOTE_GENERIC EQU $c0
DEF NOTE_PREVIEW EQU $ff
DEF GENERIC_FREE EQU 0 ; wGenericNotes board: not in use (else board + 1)

SECTION "Quests", ROMX

; ---- the quest RAM (WRAM bank 2) ----------------------------------------------------------

QuestRead::
; a = [hl] in the quest RAM
	push bc
	ldh a, [rSVBK]
	ld b, a
	ld a, BANK(wQuestRAM)
	ldh [rSVBK], a
	ld c, [hl]
	ld a, b
	ldh [rSVBK], a
	ld a, c
	pop bc
	ret

QuestWrite::
; [hl] = a in the quest RAM (a kept)
	push bc
	ld c, a
	ldh a, [rSVBK]
	ld b, a
	ld a, BANK(wQuestRAM)
	ldh [rSVBK], a
	ld [hl], c
	ld a, b
	ldh [rSVBK], a
	ld a, c
	pop bc
	ret

QuestStateAddr::
; hl = the state of quest a (1-NUM_QUESTS)
	push de
	ld e, a
	ld d, 0
	ld hl, wQuestState - 1
	add hl, de
	pop de
	ret

GenericNoteAddr::
; hl = wGenericNotes entry a (0-MAX_GENERIC_NOTES - 1)
	push de
	add a
	add a
	ld e, a
	ld d, 0
	ld hl, wGenericNotes
	add hl, de
	pop de
	ret

LoadQuestEntry::
; wQuestEntry = quest a's table entry
	dec a
	ld hl, QuestTable
	ld bc, QUEST_ENTRY_SIZE
	call AddNTimes
	ld de, wQuestEntry
	ld bc, QUEST_ENTRY_SIZE
	ld a, BANK(QuestTable)
	jp FarCopyBytes

LoadGenericEntry::
; wQuestEntry = generic quest e of board d
	push de
	ld a, d
	ld hl, GenericTable
	ld bc, GENERIC_PER_BOARD * QUEST_ENTRY_SIZE
	call AddNTimes
	pop de
	ld a, e
	ld bc, QUEST_ENTRY_SIZE
	call AddNTimes
	ld de, wQuestEntry
	ld bc, QUEST_ENTRY_SIZE
	ld a, BANK(GenericTable)
	jp FarCopyBytes

LoadNoteEntry::
; wQuestEntry = the entry of note a
	cp NOTE_PREVIEW
	jr z, .preview
	cp NOTE_GENERIC
	jr nc, .generic
	jp LoadQuestEntry
.preview
	ld a, [wPreviewBoard]
	ld d, a
	ld a, [wPreviewGeneric]
	ld e, a
	jp LoadGenericEntry
.generic
	sub NOTE_GENERIC
	call GenericNoteAddr
	call QuestRead
	dec a
	ld d, a
	inc hl
	call QuestRead
	ld e, a
	jp LoadGenericEntry

NoteStepsDone::
; a = the steps done of note a
	cp NOTE_PREVIEW
	jr z, .none
	cp NOTE_GENERIC
	jr nc, .generic
	call QuestStateAddr
	call QuestRead
	and QUEST_STEPS_DONE
	ret
.none
	xor a
	ret
.generic
	sub NOTE_GENERIC
	call GenericNoteAddr
	inc hl
	inc hl
	jp QuestRead

LoadQuestStep::
; wQuestStep = step a of the quest in wQuestEntry
	ld hl, wQuestEntry + 15
	push af
	ld a, [hli]
	ld h, [hl]
	ld l, a
	pop af
	ld bc, QSTEP_SIZE
	call AddNTimes
	ld a, [wQuestEntry + 14]
	ld de, wQuestStep
	ld bc, QSTEP_SIZE
	jp FarCopyBytes

FirstNote:
; wQuestIter = the first note to look at
	ld a, 1
	ld [wQuestIter], a
	ret

NextNote:
; wQuestIter = the next note after it (the board's quests, then the carried generic ones);
; carry if there are no more
	ld a, [wQuestIter]
	cp NOTE_GENERIC
	jr nc, .generic
	inc a
	cp NUM_QUESTS + 1
	jr c, .store
	ld a, NOTE_GENERIC - 1
.generic
	inc a
	cp NOTE_GENERIC + MAX_GENERIC_NOTES
	jr nc, .end
	push af
	sub NOTE_GENERIC
	call GenericNoteAddr
	call QuestRead
	cp GENERIC_FREE
	pop bc
	ld a, b
	jr z, .generic
.store
	ld [wQuestIter], a
	and a
	ret
.end
	scf
	ret

QuestActiveStep:
; note wQuestIter: carry if it's carried, not done, and what it needs is done; then
; wQuestEntry and wQuestStep (its next step, wQuestStepNo) are loaded
	ld a, [wQuestIter]
	cp NOTE_GENERIC
	jr nc, .generic
	call QuestStateAddr
	call QuestRead
	bit QUEST_DONE_F, a
	jr nz, .no
	bit QUEST_TAKEN_F, a
	jr z, .no
	and QUEST_STEPS_DONE
	ld [wQuestStepNo], a
	ld a, [wQuestIter]
	call LoadQuestEntry
	ld a, [wQuestEntry + 3]
	and a
	jr z, .loaded
	call QuestStateAddr
	call QuestRead
	bit QUEST_DONE_F, a
	jr z, .no
	jr .loaded
.generic
	cp NOTE_PREVIEW
	jr z, .no
	sub NOTE_GENERIC
	call GenericNoteAddr
	call QuestRead
	cp GENERIC_FREE
	jr z, .no
	ld a, [wQuestIter]
	call NoteStepsDone
	ld [wQuestStepNo], a
	ld a, [wQuestIter]
	call LoadNoteEntry
.loaded
	ld a, [wQuestStepNo]
	ld b, a
	ld a, [wQuestEntry + 17]
	cp b
	jr z, .no
	jr c, .no
	ld a, [wQuestStepNo]
	call LoadQuestStep
	scf
	ret
.no
	and a
	ret

QuestStepE4OK:
; carry unless the step needs the Elite Four beaten and they aren't
	ld a, [wQuestStep + 5]
	bit QSTEP_E4_F, a
	scf
	ret z
	ld de, EVENT_BEAT_ELITE_FOUR
	ld b, CHECK_FLAG
	call EventFlagAction
	ld a, c
	and a
	ret z
	scf
	ret

; ---- people --------------------------------------------------------------------------------

QuestTalkCheck::
; special: wScriptVar = a talker; out: 0 nothing for them, 1 a step to do (talk, show, give,
; egg), 2 a rematch (wQuestPending: the note)
	ld a, [wScriptVar]
	ld [wQuestFound], a
	call FirstNote
.loop
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_VISIT
	jr nc, .next
	ld a, [wQuestStep + 1]
	ld b, a
	ld a, [wQuestFound]
	cp b
	jr nz, .next
	call QuestStepE4OK
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_SHOW
	jr z, .show
	cp QSTEP_EGG
	jr z, .egg
	cp QSTEP_GIVE
	jr nz, .found
	call QuestHasGiveItems
	jr nc, .next
	jr .found
.show
	call QuestHasShowMon
	jr nc, .next
	jr .found
.egg
	call QuestFindEgg
	jr nc, .next
.found
	ld a, [wQuestIter]
	ld [wQuestPending], a
	ld a, [wQuestStep]
	cp QSTEP_BATTLE
	ld a, 2
	jr z, .done
	ld a, 1
	jr .done
.next
	call NextNote
	jr nc, .loop
	xor a
.done
	ld [wScriptVar], a
	ret

QuestHasShowMon:
; carry if the step's Pokémon is in the party (high byte $ff: any Pokémon of ShowLists entry
; low byte)
	ld a, [wQuestStep + 3]
	cp $ff
	jr z, .list
	ld a, [wQuestStep + 2]
	ld l, a
	ld a, [wQuestStep + 3]
	ld h, a
.one
	call GetPokemonIDFromIndex
	ld b, a
	ld hl, wPartySpecies
.loop
	ld a, [hli]
	cp -1
	jr z, .no
	cp b
	jr nz, .loop
	scf
	ret
.no
	and a
	ret

.list
	ld a, [wQuestStep + 2]
	ld hl, ShowLists
	ld bc, SHOW_LIST_SIZE
	call AddNTimes
	ld a, BANK(ShowLists)
	call GetFarByte
	ld c, a
.next_species
	inc hl
	ld a, BANK(ShowLists)
	call GetFarByte
	ld e, a
	inc hl
	ld a, BANK(ShowLists)
	call GetFarByte
	ld d, a
	push hl
	push bc
	ld h, d
	ld l, e
	call .one
	pop bc
	pop hl
	ret c
	dec c
	jr nz, .next_species
	and a
	ret

QuestFindEgg:
; carry if there's an Egg in the party: wCurPartyMon = the first one
	ld hl, wPartySpecies
	ld c, 0
.loop
	ld a, [hli]
	cp -1
	jr z, .no
	cp EGG
	jr z, .yes
	inc c
	jr .loop
.yes
	ld a, c
	ld [wCurPartyMon], a
	scf
	ret
.no
	and a
	ret

QuestHasGiveItems:
; carry if the bag has the step's items (tossed and put back); count 0: just shown
	ld a, [wQuestStep + 2]
	ld [wCurItem], a
	ld a, [wQuestStep + 3]
	and a
	jr nz, .count
	ld hl, wNumItems
	jp CheckItem
.count
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call TossItem
	ret nc
	ld hl, wNumItems
	call ReceiveItem
	scf
	ret

QuestLoadTrainer::
; special: the rematch of the pending note's step (as loadtrainer)
	ld a, [wQuestPending]
	ld [wQuestIter], a
	call QuestActiveStep
	ret nc
	ld a, (1 << 7) | 1
	ld [wBattleScriptFlags], a
	ld a, [wQuestStep + 2]
	ld [wOtherTrainerClass], a
	ld a, [wQuestStep + 3]
	ld [wOtherTrainerID], a
	ret

; ---- places, finds, knock-outs -------------------------------------------------------------

QuestStepCheck::
; from CountStep: carry (and QuestVisitScript queued) if a carried note's VISIT step is here
	call FirstNote
.loop
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_GRASS
	jr z, .grass
	cp QSTEP_VISIT
	jr nz, .next
	ld a, [wQuestStep + 1]
	ld b, a
	ld a, [wMapGroup]
	cp b
	jr nz, .next
	ld a, [wQuestStep + 2]
	ld b, a
	ld a, [wMapNumber]
	cp b
	jr nz, .next
	jr .visit_time
.grass
; anywhere, in tall grass
	ld a, [wPlayerTileCollision]
	cp COLL_TALL_GRASS
	jr z, .rumor_ok
	cp COLL_LONG_GRASS
	jr nz, .next
	jr .rumor_ok
.visit_time
	ld a, [wQuestStep + 3]
	and a
	jr z, .time_ok
	ld b, a
	ld a, [wTimeOfDay]
	ld c, 1
	and a
	jr z, .got_mask
.mask
	sla c
	dec a
	jr nz, .mask
.got_mask
	ld a, c
	and b
	jr z, .next
.time_ok
	ld a, [wQuestStep + 4]
	and a
	jr z, .rumor_ok
	farcall UpdateTodaysRumor
	ld a, [wQuestStep + 4]
	ld b, a
	ld a, [wRumor]
	cp b
	jr nz, .next
.rumor_ok
	call QuestStepE4OK
	jr nc, .next
	ld a, [wQuestIter]
	ld [wQuestPending], a
	ld a, BANK(QuestVisitScript)
	ld hl, QuestVisitScript
	call CallScript
	scf
	ret
.next
	call NextNote
	jr nc, .loop
	and a
	ret

QuestFindCheck::
; special: wScriptVar = a find; out: TRUE if a carried note's FIND step is it
	ld a, [wScriptVar]
	ld [wQuestFound], a
	call FirstNote
.loop
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_FIND
	jr nz, .next
	ld a, [wQuestStep + 1]
	ld b, a
	ld a, [wQuestFound]
	cp b
	jr nz, .next
	call QuestStepE4OK
	jr nc, .next
	ld a, [wQuestIter]
	ld [wQuestPending], a
	ld a, TRUE
	ld [wScriptVar], a
	ret
.next
	call NextNote
	jr nc, .loop
	xor a
	ld [wScriptVar], a
	ret

QuestNapCheck::
; special, after an outdoor nap: TRUE if a carried note's NAP step is done by it (its region:
; 0 anywhere, 1 Johto, 2 Kanto)
	call FirstNote
.loop
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_NAP
	jr nz, .next
	ld a, [wQuestStep + 1]
	and a
	jr z, .found
	push af
	ld a, [wMapGroup]
	ld b, a
	ld a, [wMapNumber]
	ld c, a
	call GetWorldMapLocation
	pop bc
	cp KANTO_LANDMARK
	ld a, 1 ; Johto
	jr c, .region
	inc a ; Kanto
.region
	cp b
	jr nz, .next
.found
	call QuestStepE4OK
	jr nc, .next
	ld a, [wQuestIter]
	ld [wQuestPending], a
	ld a, TRUE
	ld [wScriptVar], a
	ret
.next
	call NextNote
	jr nc, .loop
	xor a
	ld [wScriptVar], a
	ret

QuestFishCheck::
; from FishFunction: a carried note's FISH step here with this rod or a better one?
; (wQuestFound TRUE and wQuestPending; QuestFishStep in the fishing script does it)
	xor a
	ld [wQuestFound], a
	call FirstNote
.loop
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_FISH
	jr nz, .next
	ld a, [wQuestStep + 1]
	ld b, a
	ld a, [wMapGroup]
	cp b
	jr nz, .next
	ld a, [wQuestStep + 2]
	ld b, a
	ld a, [wMapNumber]
	cp b
	jr nz, .next
	ld a, [wQuestStep + 3]
	ld b, a
	ld a, [wFishingRodUsed]
	cp b
	jr c, .next
	call QuestStepE4OK
	jr nc, .next
	ld a, [wQuestIter]
	ld [wQuestPending], a
	ld a, TRUE
	ld [wQuestFound], a
	ret
.next
	call NextNote
	jr nc, .loop
	ret

QuestFishStep::
; special in the fishing scripts (text box open): the FISH step QuestFishCheck found
	ld a, [wQuestFound]
	and a
	ret z
	xor a
	ld [wQuestFound], a
	jp QuestDoStep

QuestKnockOut::
; from FaintEnemyPokemon in a wild battle: carried generic notes with a KO step for this
; Pokémon here count it; the step is done once the count is reached
	ld a, [wTempEnemyMonSpecies]
	call GetPokemonIndexFromID
	ld a, l
	ld [wQuestFound], a
	ld a, h
	ld [wStringBuffer3], a ; (the high byte)
	ld a, NOTE_GENERIC - 1
	ld [wQuestIter], a
.next
	call NextNote
	ret c
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
	cp QSTEP_KO
	jr nz, .next
	ld a, [wQuestStep + 1]
	ld b, a
	ld a, [wQuestFound]
	cp b
	jr nz, .next
	ld a, [wQuestStep + 2]
	ld b, a
	ld a, [wStringBuffer3]
	cp b
	jr nz, .next
	ld a, [wQuestStep + 3]
	ld b, a
	ld a, [wMapGroup]
	cp b
	jr nz, .next
	ld a, [wQuestStep + 4]
	ld b, a
	ld a, [wMapNumber]
	cp b
	jr nz, .next
	ld a, [wQuestIter]
	sub NOTE_GENERIC
	call GenericNoteAddr
	inc hl
	inc hl
	inc hl
	call QuestRead
	inc a
	call QuestWrite
	ld b, a
	ld a, [wQuestStep + 5]
	srl a ; the count
	cp b
	jr z, .reached
	jr nc, .next
.reached
	xor a
	call QuestWrite
	dec hl
	call QuestRead
	inc a
	call QuestWrite
	jr .next

; ---- doing a step --------------------------------------------------------------------------

QuestDoStep::
; special (with the text box open): the pending note's step happens: its text, the items it
; takes, and when it's the last one the Pokédex entry (a rumour) or the pay
	ld a, [wQuestPending]
	ld [wQuestIter], a
	call QuestActiveStep
	ret nc
	ld a, [wQuestStep]
	cp QSTEP_EGG
	jr z, .egg
	cp QSTEP_GIVE
	jr nz, .said
	ld a, [wQuestStep + 2]
	ld [wCurItem], a
	ld a, [wQuestStep + 3]
	and a ; (0: only shown)
	jr z, .said
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call TossItem
	jr .said

.egg
; the first Egg is handed over; the step is done only if it's the Pokémon asked for
	call QuestFindEgg
	ret nc
	call QuestEggMatches
	push af
	xor a ; REMOVE_PARTY
	ld [wPokemonWithdrawDepositParameter], a
	farcall RemoveMonFromPartyOrBox
	pop af
	jr c, .said
	ld hl, QuestEggWrongText
	jp PrintText

.said
	ld hl, wQuestStep + 9
	call QuestPrintFar
	ld a, [wQuestIter]
	cp NOTE_GENERIC
	jr nc, .generic_step
	call QuestStateAddr
	call QuestRead
	inc a
	call QuestWrite
	and QUEST_STEPS_DONE
	ld b, a
	ld a, [wQuestEntry + 17]
	cp b
	ret nz
; a board quest's last step: done
	call QuestRead
	set QUEST_DONE_F, a
	call QuestWrite
	ld a, [wQuestIter]
	call QuestDropCarried
	ld a, [wQuestEntry]
	ld e, a
	ld a, [wQuestEntry + 1]
	ld d, a
	or e
	jr z, QuestPay
	push de
	call SetSeenMonIndex
	pop hl
	call GetPokemonIDFromIndex
	ld [wNamedObjectIndex], a
	call GetPokemonName
	ld hl, QuestDexFilledText
	jp PrintText

.generic_step
	sub NOTE_GENERIC
	call GenericNoteAddr
	inc hl
	inc hl
	call QuestRead
	inc a
	call QuestWrite
	ld b, a
	ld a, [wQuestEntry + 17]
	cp b
	ret nz
; a generic quest's last step: it's off the list, and pays more with more badges
	dec hl
	dec hl
	ld a, GENERIC_FREE
	call QuestWrite
	ld a, [wQuestIter]
	call QuestDropCarried
	ld hl, wBadges
	ld b, 2
	call CountSetBits
	ld c, a
	ld a, [wQuestEntry + 4]
	ld l, a
	ld a, [wQuestEntry + 5]
	ld h, a
	ld de, 100
.badge
	ld a, c
	and a
	jr z, .paid
	add hl, de
	dec c
	jr .badge
.paid
	ld a, l
	ld [wQuestEntry + 4], a
	ld a, h
	ld [wQuestEntry + 5], a
	; fallthrough

QuestPay:
	ld a, [wQuestEntry + 4]
	ld e, a
	ld a, [wQuestEntry + 5]
	ld d, a
	or e
	jr z, .item
	ld a, [wQuestEntry + 7]
	bit PAY_COINS_F, a
	jr nz, .coins
	xor a
	ldh [hMoneyTemp], a
	ld a, d
	ldh [hMoneyTemp + 1], a
	ld a, e
	ldh [hMoneyTemp + 2], a
	ld bc, hMoneyTemp
	ld de, wMoney
	farcall GiveMoney
	ld de, SFX_TRANSACTION
	call PlaySFX
	ld hl, QuestGotMoneyText
	call PrintText
	jr .item
.coins
	ld a, d
	ldh [hMoneyTemp], a
	ld a, e
	ldh [hMoneyTemp + 1], a
	ld bc, hMoneyTemp
	farcall GiveCoins
	ld de, SFX_TRANSACTION
	call PlaySFX
	ld hl, QuestGotCoinsText
	call PrintText
.item
	ld a, [wQuestEntry + 6]
	and a
	ret z
	ld [wCurItem], a
	ld [wNamedObjectIndex], a
	cp TM_EXT
	jr nz, .not_tm
	farcall NapRandomTM ; (wCurTMNum)
.not_tm
	ld a, [wQuestEntry + 7]
	and $3f ; (without PAY_COINS_F and QUEST_DAILY_F)
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call ReceiveItem
	call GetItemName
	ld de, SFX_ITEM
	call PlaySFX
	ld hl, QuestGotItemText
	jp PrintText

QuestEggMatches:
; carry if the Egg wCurPartyMon is the step's Pokémon (and knows its move, if any)
	ld a, [wCurPartyMon]
	ld hl, wPartyMon1Species
	ld bc, PARTYMON_STRUCT_LENGTH
	call AddNTimes
	push hl
	ld a, [hl]
	call GetPokemonIndexFromID
	ld a, [wQuestStep + 2]
	cp l
	jr nz, .no
	ld a, [wQuestStep + 3]
	cp h
	jr nz, .no
	ld a, [wQuestStep + 5]
	srl a
	ld b, a ; the move's high byte
	ld a, [wQuestStep + 4]
	or b
	jr z, .yes
	pop hl
	push hl
	ld bc, MON_MOVES
	add hl, bc
	ld c, NUM_MOVES
.move
	ld a, [hli]
	push hl
	push bc
	call GetMoveIndexFromID
	ld a, [wQuestStep + 4]
	cp l
	jr nz, .not_it
	ld a, [wQuestStep + 5]
	srl a
	cp h
	jr z, .move_ok
.not_it
	pop bc
	pop hl
	dec c
	jr nz, .move
.no
	pop hl
	and a
	ret
.move_ok
	pop bc
	pop hl
.yes
	pop hl
	scf
	ret

QuestPrintFar:
; print the text at the far pointer (dba) at hl
	ld de, wQuestFarText
	ld a, TX_FAR
	ld [de], a
	inc de
	ld a, [hli]
	ld c, a
	ld a, [hli]
	ld [de], a
	inc de
	ld a, [hl]
	ld [de], a
	inc de
	ld a, c
	ld [de], a
	inc de
	ld a, TX_END
	ld [de], a
	ld hl, wQuestFarText
	jp PrintText

; ---- carried notes -------------------------------------------------------------------------

QuestTakeNote::
; note a pulled down from its board: a board quest is marked taken; for NOTE_PREVIEW a
; generic note is made (carry if there's no room). Either way it joins the carried list.
	cp NOTE_PREVIEW
	jr z, .generic
	push af
	call QuestStateAddr
	call QuestRead
	set QUEST_TAKEN_F, a
	call QuestWrite
	pop af
	jr .carry
.generic
	ld c, 0
.find
	ld a, c
	call GenericNoteAddr
	call QuestRead
	cp GENERIC_FREE
	jr z, .free
	inc c
	ld a, c
	cp MAX_GENERIC_NOTES
	jr c, .find
	scf
	ret
.free
	ld a, [wPreviewBoard]
	inc a
	call QuestWrite
	inc hl
	ld a, [wPreviewGeneric]
	call QuestWrite
	inc hl
	xor a
	call QuestWrite
	inc hl
	call QuestWrite
	ld a, c
	add NOTE_GENERIC
.carry
	ld c, a
	ldh a, [rSVBK]
	push af
	ld a, BANK(wQuestRAM)
	ldh [rSVBK], a
	ld hl, wCarriedCount
	ld a, [hl]
	inc [hl]
	ld e, a
	ld d, 0
	ld hl, wCarriedNotes
	add hl, de
	ld [hl], c
	pop af
	ldh [rSVBK], a
	and a
	ret

QuestDropCarried:
; note a off the carried list
	ld c, a
	ldh a, [rSVBK]
	push af
	ld a, BANK(wQuestRAM)
	ldh [rSVBK], a
	ld hl, wCarriedNotes
	ld a, [wCarriedCount]
	and a
	jr z, .done
	ld b, a
.find
	ld a, [hl]
	cp c
	jr z, .found
	inc hl
	dec b
	jr nz, .find
	jr .done
.found
	dec b
	jr z, .last
.shift
	inc hl
	ld a, [hld]
	ld [hli], a
	dec b
	jr nz, .shift
.last
	ld hl, wCarriedCount
	dec [hl]
.done
	pop af
	ldh [rSVBK], a
	ret

; ---- the boards' generic quests ------------------------------------------------------------

QuestRefillBoards::
; from the daily reset (and the first time a board is read): finished daily jobs go back on
; their boards; then every slot whose own note was pulled down (or that never had one) and
; is empty gets a generic quest (a seed, 1-255)
	ld hl, wQuestFlags
	call QuestRead
	set 0, a
	call QuestWrite
	ld a, 1
.daily
	ld [wQuestIter], a
	call LoadQuestEntry
	ld a, [wQuestEntry + 7]
	bit QUEST_DAILY_F, a
	jr z, .next_daily
	ld a, [wQuestIter]
	call QuestStateAddr
	call QuestRead
	bit QUEST_DONE_F, a
	jr z, .next_daily
	xor a
	call QuestWrite
.next_daily
	ld a, [wQuestIter]
	inc a
	cp NUM_QUESTS + 1
	jr c, .daily
	ld c, 0 ; board
.board
	ld b, 0 ; slot
.slot
	push bc
	; the board's own quest on this slot
	ld a, c
	ld hl, QuestBoards + 5
	push bc
	ld bc, BOARD_ENTRY_SIZE
	call AddNTimes
	pop bc
	ld e, b
	ld d, 0
	add hl, de
	ld a, BANK(QuestBoards)
	call GetFarByte
	and a
	jr z, .free
	call QuestStateAddr
	call QuestRead
	bit QUEST_TAKEN_F, a
	jr z, .skip
.free
	pop bc
	push bc
	call BoardSlotAddr
	call QuestRead
	and a
	jr nz, .skip
.seed
	call Random
	and a
	jr z, .seed
	call QuestWrite
.skip
	pop bc
	inc b
	ld a, b
	cp BOARD_SLOTS
	jr c, .slot
	inc c
	ld a, c
	cp NUM_BOARDS
	jr c, .board
	ret

QuestBoardsInit::
; the first time a board is read: the generic quests are put up
	ld hl, wQuestFlags
	call QuestRead
	bit 0, a
	ret nz
	jp QuestRefillBoards

BoardSlotAddr::
; hl = wBoardGeneric entry of board c, slot b
	push bc
	push de
	ld a, c
	ld hl, wBoardGeneric
	push bc
	ld bc, BOARD_SLOTS
	call AddNTimes
	pop bc
	ld e, b
	ld d, 0
	add hl, de
	pop de
	pop bc
	ret

; ---- scripts and text ----------------------------------------------------------------------

QuestTalkScript::
; callstd at the top of a person's script (wScriptVar = their TALKER_*): back to their own
; script if no carried note needs them
	special QuestTalkCheck
	iffalse .none
	ifequal 2, .rematch
	faceplayer
	opentext
	special QuestDoStep
	closetext
	endall
.none
	end
.rematch
	faceplayer
	opentext
	writetext QuestRematchText
	waitbutton
	closetext
	winlosstext QuestRematchBeatenText, 0
	special QuestLoadTrainer
	startbattle
	reloadmapafterbattle
	opentext
	special QuestDoStep
	closetext
	endall

QuestFindScript::
; jumpstd from a FIND spot (wScriptVar = its FIND_*)
	special QuestFindCheck
	iffalse .nothing
	opentext
	playsound SFX_ITEM
	special QuestDoStep
	closetext
.nothing
	end

QuestVisitScript:
; from QuestStepCheck: the pending note's VISIT step happened
	opentext
	special QuestDoStep
	closetext
	end

QuestRematchText:
	text "Your note? Then"
	line "let's battle"
	cont "again!"
	done

QuestEggWrongText:
	text "Thanks, but this"
	line "EGG isn't the one"
	cont "I asked for."

	para "I'll raise it"
	line "anyway. Could you"
	cont "try another?"
	prompt

QuestDexFilledText:
	text_ram wStringBuffer1
	text "'s #DEX"
	line "entry was filled"
	cont "in!"
	prompt

QuestGotMoneyText:
	text "<PLAYER> received"
	line "¥@"
	text_decimal hMoneyTemp, 3, 6
	text "!"
	prompt

QuestGotCoinsText:
	text "<PLAYER> received"
	line "@"
	text_decimal hMoneyTemp, 2, 4
	text " coins!"
	prompt

QuestGotItemText:
	text "<PLAYER> received"
	line "@"
	text_ram wStringBuffer1
	text " ×@"
	text_decimal wItemQuantityChange, 1, 2
	text "!"
	prompt
