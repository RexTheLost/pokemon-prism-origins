; hack: rumour board quests (the notes on the Pokémon Center boards; data from
; tools/hack/quests.py in data/events/quest_data.asm). A quest's steps only count while its
; note is carried (QUEST_TAKEN_F); its state counts the steps done. People with a step
; start their scripts with setval TALKER_<n> / callstd QuestTalkScript; FIND spots run
; QuestFindScript; VISIT steps are checked on every step (QuestStepCheck, from CountStep).

DEF QUEST_ENTRY_SIZE EQU 18
DEF QSTEP_SIZE EQU 12
DEF wQuestEntry EQUS "wStringBuffer4" ; species, board, needs, money, item, count, title, teaser, steps, number of steps
DEF wQuestStep EQUS "wStringBuffer5"  ; type, args 1-4, flags, hint, say
DEF wQuestFarText EQUS "wStringBuffer3"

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

QuestActiveStep:
; quest a (in wQuestIter): carry if its note is carried, it isn't done and what it needs is
; done; then wQuestEntry and wQuestStep (its next step, wQuestStepNo) are loaded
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
	ld a, [wQuestStepNo]
	ld b, a
	ld a, [wQuestEntry + 17]
	cp b
	jr z, .no
	jr c, .no
	ld a, [wQuestEntry + 3]
	and a
	jr z, .needs_ok
	call QuestStateAddr
	call QuestRead
	bit QUEST_DONE_F, a
	jr z, .no
.needs_ok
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
; special: wScriptVar = a talker; out: 0 nothing for them, 1 a step to do (talk, show, give),
; 2 a rematch (wQuestPending: the quest)
	ld a, [wScriptVar]
	ld [wQuestFound], a
	ld a, 1
.loop
	ld [wQuestIter], a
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
	cp QSTEP_GIVE
	jr nz, .found
	call QuestHasGiveItems
	jr nc, .next
	jr .found
.show
	call QuestHasShowMon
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
	ld a, [wQuestIter]
	inc a
	cp NUM_QUESTS + 1
	jr c, .loop
	xor a
.done
	ld [wScriptVar], a
	ret

QuestHasShowMon:
; carry if the step's Pokémon is in the party
	ld a, [wQuestStep + 2]
	ld l, a
	ld a, [wQuestStep + 3]
	ld h, a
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

QuestHasGiveItems:
; carry if the bag has the step's items (tossed and put back)
	ld a, [wQuestStep + 2]
	ld [wCurItem], a
	ld a, [wQuestStep + 3]
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call TossItem
	ret nc
	ld hl, wNumItems
	call ReceiveItem
	scf
	ret

QuestLoadTrainer::
; special: the rematch of the pending quest's step (as loadtrainer)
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

; ---- places and finds ----------------------------------------------------------------------

QuestStepCheck::
; from CountStep: carry (and QuestVisitScript queued) if a carried note's VISIT step is here
	ld a, 1
.loop
	ld [wQuestIter], a
	call QuestActiveStep
	jr nc, .next
	ld a, [wQuestStep]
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
	ld a, [wQuestIter]
	inc a
	cp NUM_QUESTS + 1
	jr c, .loop
	and a
	ret

QuestFindCheck::
; special: wScriptVar = a find; out: TRUE if a carried note's FIND step is it
	ld a, [wScriptVar]
	ld [wQuestFound], a
	ld a, 1
.loop
	ld [wQuestIter], a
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
	ld a, [wQuestIter]
	inc a
	cp NUM_QUESTS + 1
	jr c, .loop
	xor a
	ld [wScriptVar], a
	ret

; ---- doing a step --------------------------------------------------------------------------

QuestDoStep::
; special (with the text box open): the pending quest's step happens: its text, the items it
; takes, and when it's the last one the Pokédex entry (a rumour) or the pay (a job)
	ld a, [wQuestPending]
	ld [wQuestIter], a
	call QuestActiveStep
	ret nc
	ld a, [wQuestStep]
	cp QSTEP_GIVE
	jr nz, .said
	ld a, [wQuestStep + 2]
	ld [wCurItem], a
	ld a, [wQuestStep + 3]
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call TossItem
.said
	ld hl, wQuestStep + 9
	call QuestPrintFar
	ld a, [wQuestIter]
	call QuestStateAddr
	call QuestRead
	inc a
	call QuestWrite
	and QUEST_STEPS_DONE
	ld b, a
	ld a, [wQuestEntry + 17]
	cp b
	ret nz
; the last step: done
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
	jr z, .job
	push de
	call SetSeenMonIndex
	pop hl
	call GetPokemonIDFromIndex
	ld [wNamedObjectIndex], a
	call GetPokemonName
	ld hl, QuestDexFilledText
	jp PrintText

.job
	ld a, [wQuestEntry + 4]
	ld e, a
	ld a, [wQuestEntry + 5]
	ld d, a
	or e
	jr z, .item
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
.item
	ld a, [wQuestEntry + 6]
	and a
	ret z
	ld [wCurItem], a
	ld [wNamedObjectIndex], a
	ld a, [wQuestEntry + 7]
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call ReceiveItem
	call GetItemName
	ld de, SFX_ITEM
	call PlaySFX
	ld hl, QuestGotItemText
	jp PrintText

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
; quest a: pulled down from its board (QUEST_TAKEN_F) and added to the carried notes
	push af
	call QuestStateAddr
	call QuestRead
	set QUEST_TAKEN_F, a
	call QuestWrite
	pop af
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
	ret

QuestDropCarried:
; note a (a quest, or $80 + a generic note) off the carried list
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
; from QuestStepCheck: the pending quest's VISIT step happened
	opentext
	special QuestDoStep
	closetext
	end

QuestRematchText:
	text "Your note? Then"
	line "let's battle"
	cont "again!"
	done

QuestRematchBeatenText:
	text "Okay, you win!"
	done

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

QuestGotItemText:
	text "<PLAYER> received"
	line "@"
	text_ram wStringBuffer1
	text " ×@"
	text_decimal wItemQuantityChange, 1, 2
	text "!"
	prompt
