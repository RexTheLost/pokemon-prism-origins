; hack: the rumour board on the wall of every Pokémon Center (tools/hack/rumour_board.py puts
; it there). Reading it shows the board full-screen: up to BOARD_SLOTS notes (4 open, 2 more
; per badge); A on a note reads it, A again pulls it down (QuestTakeNote) to carry in the
; Pokégear. Quest data: data/events/quest_data.asm (tools/hack/quests.py).

DEF wBoardEntry EQUS "wStringBuffer2"
DEF wBoardIndex EQUS "wStringBuffer1"
DEF wBoardCursor EQUS "wStringBuffer1 + 1"
DEF wBoardSlots EQUS "wStringBuffer1 + 2" ; BOARD_SLOTS kinds (SLOT_*)
DEF wBoardMid EQUS "wStringBuffer1 + 14"
DEF wBoardPal EQUS "wStringBuffer1 + 15"

	const_def
	const SLOT_LOCKED   ; not open yet (more badges)
	const SLOT_EMPTY    ; its note was pulled down (a generic quest comes tomorrow)
	const SLOT_QUEST    ; a note from the board's list
	const SLOT_GENERIC  ; a generic quest

; tiles (gfx/rumour_board/board.png, at vTiles2)
DEF BTILE_WOOD EQU $00
DEF BTILE_CORK EQU $01
DEF BTILE_PIN EQU $03
DEF BTILE_NOTE EQU $04
DEF BTILE_YEN EQU $0d
DEF BTILE_TICK EQU $0e
DEF BTILE_DOTS EQU $0f
; palettes
DEF BPAL_CORK EQU 0
DEF BPAL_WOOD EQU 1
DEF BPAL_PAPER EQU 2
DEF BPAL_JOB EQU 3
DEF BPAL_SELECTED EQU 4
DEF BPAL_TEXT_PAPER EQU 5 ; paper behind text (the font's background is colour 1)
DEF NOTE_FROM_POKEGEAR EQU 2

; (continues the "Quests" section: it calls QuestRead, LoadQuestEntry and the like)

RumourBoardScript::
	special RumourBoard
	end

RumourBoard::
	call FindBoard
	ret nc
	call QuestBoardsInit
; the board is drawn at the top left of the BG map: reset the map's scroll first (see
; NursePoster)
	farcall ReanchorBGMap_NoOAMUpdate
	call FadeToMenu
	ld a, SCREEN_HEIGHT_PX
	ldh [hWY], a
	xor a
	ld [wBoardCursor], a
	call BoardLoadGfx
.redraw
	call BoardComputeSlots
	call BoardDraw
.loop
	call DelayFrame
	call GetJoypad
	ldh a, [hJoyPressed]
	bit B_PAD_B, a
	jp nz, .exit
	bit B_PAD_A, a
	jp nz, .read
	ld hl, wBoardCursor
	ld c, [hl]
	bit B_PAD_RIGHT, a
	jr nz, .right
	bit B_PAD_LEFT, a
	jr nz, .left
	bit B_PAD_DOWN, a
	jr nz, .down
	bit B_PAD_UP, a
	jr z, .loop
; up: the row above (wrapping)
	ld a, c
	sub 4
	jr nc, .moved
	add BOARD_SLOTS
	jr .moved
.down
	ld a, c
	add 4
	cp BOARD_SLOTS
	jr c, .moved
	sub BOARD_SLOTS
	jr .moved
.right
	ld a, c
	and 3
	cp 3
	ld a, c
	jr z, .row_start
	inc a
	jr .moved
.row_start
	sub 3
	jr .moved
.left
	ld a, c
	and 3
	ld a, c
	jr z, .row_end
	dec a
	jr .moved
.row_end
	add 3
.moved
	ld [hl], a
	call BoardDraw
	jr .loop

.read
	call BoardCursorSlot
	ld a, [hl]
	cp SLOT_GENERIC
	jr z, .read_generic
	cp SLOT_QUEST
	jp nz, .loop
	call BoardCursorQuest
	ld [wQuestIter], a
	ld a, TRUE ; from the board: A takes it
	call ReadNoteScreen
	jp nc, .redraw
	ld a, [wQuestIter]
	call QuestTakeNote
	jr .took
.read_generic
	call BoardCursorPreview
	ld a, NOTE_PREVIEW
	ld [wQuestIter], a
	ld a, TRUE
	call ReadNoteScreen
	jp nc, .redraw
	ld a, NOTE_PREVIEW
	call QuestTakeNote
	jp c, .redraw ; (no room: MAX_GENERIC_NOTES carried)
	ld a, [wBoardCursor]
	ld b, a
	ld a, [wBoardIndex]
	ld c, a
	call BoardSlotAddr
	xor a
	call QuestWrite
.took
	call BoardComputeSlots
	call BoardDraw
	ld de, BoardTookNoteString
	hlcoord 1, 15
	call PlaceString
	call WaitBGMap
	call BoardWaitButton
	jp .redraw

.exit
	call ExitAllMenus
	jp CloseText

BoardWaitButton:
	ld c, 10
	call DelayFrames
.wait
	call DelayFrame
	call GetJoypad
	ldh a, [hJoyPressed]
	and PAD_A | PAD_B
	jr z, .wait
	ret

FindBoard:
; carry if this map has a board: wBoardEntry, wBoardIndex
	xor a
.loop
	ld [wBoardIndex], a
	ld hl, QuestBoards
	ld bc, BOARD_ENTRY_SIZE
	call AddNTimes
	ld a, BANK(QuestBoards)
	call GetFarByte
	ld b, a
	ld a, [wMapGroup]
	cp b
	jr nz, .next
	inc hl
	ld a, BANK(QuestBoards)
	call GetFarByte
	dec hl
	ld b, a
	ld a, [wMapNumber]
	cp b
	jr nz, .next
	ld de, wBoardEntry
	ld bc, BOARD_ENTRY_SIZE
	ld a, BANK(QuestBoards)
	call FarCopyBytes
	scf
	ret
.next
	ld a, [wBoardIndex]
	inc a
	cp NUM_BOARDS
	jr c, .loop
	and a
	ret

BoardLoadGfx:
	ld de, RumourBoardGFX
	ld hl, vTiles2
	lb bc, BANK(RumourBoardGFX), 16
	call Get2bpp
	ldh a, [rSVBK]
	push af
	ld a, BANK(wBGPals1)
	ldh [rSVBK], a
	ld hl, RumourBoardPalettes
	ld de, wBGPals1
	ld bc, 8 palettes
	call CopyBytes
	ld hl, RumourBoardPalettes
	ld de, wBGPals2
	ld bc, 8 palettes
	call CopyBytes
	pop af
	ldh [rSVBK], a
	ld a, TRUE
	ldh [hCGBPalUpdate], a
	ret

BoardComputeSlots:
; wBoardSlots: what's on each slot
	ld hl, wBadges
	ld b, 2
	call CountSetBits
	add a
	add FIRST_OPEN_SLOTS
	ld d, a ; slots open
	ld e, 0
.loop
	ld a, e
	cp d
	ld a, SLOT_LOCKED
	jr nc, .got
	ld hl, wBoardEntry + 5
	ld b, 0
	ld c, e
	add hl, bc
	ld a, [hl]
	and a
	jr z, .free
	call QuestStateAddr
	call QuestRead
	bit QUEST_TAKEN_F, a
	ld a, SLOT_QUEST
	jr z, .got
.free
	push de
	ld b, e
	ld a, [wBoardIndex]
	ld c, a
	call BoardSlotAddr
	call QuestRead
	pop de
	and a
	ld a, SLOT_GENERIC
	jr nz, .got
	ld a, SLOT_EMPTY
.got
	ld hl, wBoardSlots
	ld b, 0
	ld c, e
	add hl, bc
	ld [hl], a
	inc e
	ld a, e
	cp BOARD_SLOTS
	jr c, .loop
	ret

BoardCursorSlot:
; hl = the cursor's slot kind
	ld a, [wBoardCursor]
	ld hl, wBoardSlots
	ld c, a
	ld b, 0
	add hl, bc
	ret

BoardCursorPreview:
; wPreviewBoard/wPreviewGeneric = the generic quest on the cursor's slot
	ld a, [wBoardCursor]
	ld b, a
	ld a, [wBoardIndex]
	ld c, a
	call BoardSlotAddr
	call QuestRead
	and GENERIC_PER_BOARD - 1
	ld [wPreviewGeneric], a
	ret

BoardCursorQuest:
; a = the quest on the cursor's slot
	ld a, [wBoardCursor]
	ld hl, wBoardEntry + 5
	ld c, a
	ld b, 0
	add hl, bc
	ld a, [hl]
	ret

BoardDraw:
; the whole board: wood frame, cork, the plate, the notes, the cursor, the text box
	xor a
	ldh [hBGMapMode], a
	hlcoord 0, 0
	ld bc, SCREEN_AREA
	ld a, BTILE_WOOD
	call ByteFill
	hlcoord 0, 0, wAttrmap
	ld bc, SCREEN_AREA
	ld a, BPAL_WOOD
	call ByteFill
; cork (rows 2-13, columns 1-18), two speckle patterns
	ld b, 2
.cork_row
	ld c, 1
.cork_col
	push bc
	ld a, b
	add c
	and 1
	add BTILE_CORK
	push af
	call .coord
	pop af
	ld [hl], a
	ld de, wAttrmap - wTilemap
	add hl, de
	ld [hl], BPAL_CORK
	pop bc
	inc c
	ld a, c
	cp SCREEN_WIDTH - 1
	jr c, .cork_col
	inc b
	ld a, b
	cp 14
	jr c, .cork_row
; the plate
	hlcoord 4, 1
	ld a, ' '
	ld bc, 12
	call ByteFill
	hlcoord 4, 1, wAttrmap
	ld a, BPAL_TEXT_PAPER
	ld bc, 12
	call ByteFill
	ld a, [wBoardEntry + 2]
	ld hl, wBoardEntry + 3
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 5, 1
	call PlaceFarString
; the notes
	ld e, 0
.slots
	push de
	call .slot
	pop de
	inc e
	ld a, e
	cp BOARD_SLOTS
	jr c, .slots
; the text box and the cursor's teaser
	hlcoord 0, 14
	ld b, 2
	ld c, SCREEN_WIDTH - 2
	call Textbox
	call .teaser
	jp WaitBGMap2

.coord
; hl = wTilemap at (c, b)
	push bc
	push de
	ld hl, wTilemap
	ld a, b
	push bc
	ld bc, SCREEN_WIDTH
	call AddNTimes
	pop bc
	ld b, 0
	add hl, bc
	pop de
	pop bc
	ret

.slot
; slot e: its note, a bare pin or nothing; the cursor arrow left of it
	ld a, e
	and 3
	add a
	add a
	add 2
	ld c, a ; x
	ld a, e
	and %1100
	add 2
	ld b, a ; y
	ld hl, wBoardSlots
	ld d, 0
	add hl, de
	ld a, [hl]
	cp SLOT_LOCKED
	jr z, .pin
	cp SLOT_EMPTY
	jr z, .cursor
	push bc
	push de
	call .note_kind
	ld [wBoardMid], a
	ld a, d
	ld [wBoardPal], a
	pop de
	pop bc
	push de
	push bc
	call .coord
	ld a, BTILE_NOTE
	ld b, 3
.note_row
	push hl
	ld c, 3
.note_col
	ld [hl], a
	push af
	push hl
	ld de, wAttrmap - wTilemap
	add hl, de
	ld a, [wBoardPal]
	ld [hl], a
	pop hl
	pop af
	inc hl
	inc a
	dec c
	jr nz, .note_col
	pop hl
	ld de, SCREEN_WIDTH
	add hl, de
	dec b
	jr nz, .note_row
	pop bc
	push bc
	inc b
	inc c
	call .coord
	ld a, [wBoardMid]
	ld [hl], a
	pop bc
	pop de
	jr .cursor
.pin
	push bc
	inc b
	inc c
	call .coord
	ld [hl], BTILE_PIN
	pop bc
.cursor
	ld a, [wBoardCursor]
	cp e
	ret nz
	dec c
	inc b
	call .coord
	ld [hl], '▶'
	ld de, wAttrmap - wTilemap
	add hl, de
	ld [hl], BPAL_CORK
	ret

.note_kind
; slot e's note: a = its middle tile ("?" rumour, "¥" job or generic), d = its palette
	ld hl, wBoardSlots
	ld d, 0
	add hl, de
	ld a, [hl]
	cp SLOT_GENERIC
	jr z, .kind_job
	ld hl, wBoardEntry + 5
	add hl, de
	ld a, [hl]
	push de
	call LoadQuestEntry
	pop de
	ld a, [wQuestEntry]
	ld b, a
	ld a, [wQuestEntry + 1]
	or b
	jr z, .kind_job
	ld d, BPAL_PAPER
	ld a, BTILE_NOTE + 4
	jr .kind_selected
.kind_job
	ld d, BPAL_JOB
	ld a, BTILE_YEN
.kind_selected
	ld b, a
	ld a, [wBoardCursor]
	cp e
	ld a, b
	ret nz
	ld d, BPAL_SELECTED
	ret

.teaser
	call BoardCursorSlot
	ld a, [hl]
	ld de, BoardLockedString
	cp SLOT_LOCKED
	jr z, .place
	ld de, BoardEmptyString
	cp SLOT_EMPTY
	jr z, .place
	cp SLOT_GENERIC
	jr z, .generic_teaser
	call BoardCursorQuest
	call LoadQuestEntry
	jr .got_teaser
.generic_teaser
	call BoardCursorPreview
	ld a, NOTE_PREVIEW
	call LoadNoteEntry
.got_teaser
	ld a, [wQuestEntry + 11]
	ld hl, wQuestEntry + 12
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 1, 15
	jp PlaceFarString
.place
	hlcoord 1, 15
	jp PlaceString

ReadNoteScreen::
; quest wQuestIter full-screen: its title and checklist (done steps ticked, the next one's
; hint, later ones dotted). a = TRUE: from the board (A takes it, carry); FALSE: B only;
; NOTE_FROM_POKEGEAR: only drawn (PokegearNotes).
	ld [wQuestFound], a
	xor a
	ldh [hBGMapMode], a
	hlcoord 0, 0
	ld bc, SCREEN_AREA
	ld a, BTILE_WOOD
	call ByteFill
	hlcoord 0, 0, wAttrmap
	ld bc, SCREEN_AREA
	ld a, BPAL_WOOD
	call ByteFill
; the paper: rows 1-16, columns 1-18
	ld b, 16
	hlcoord 1, 1
.paper
	push bc
	push hl
	ld a, ' '
	ld bc, SCREEN_WIDTH - 2
	call ByteFill
	pop hl
	push hl
	ld de, wAttrmap - wTilemap
	add hl, de
	ld a, BPAL_TEXT_PAPER
	ld bc, SCREEN_WIDTH - 2
	call ByteFill
	pop hl
	ld bc, SCREEN_WIDTH
	add hl, bc
	pop bc
	dec b
	jr nz, .paper
; the title and a dotted line under it
	ld a, [wQuestIter]
	call LoadNoteEntry
	ld a, [wQuestEntry + 8]
	ld hl, wQuestEntry + 9
	ld e, [hl]
	inc hl
	ld d, [hl]
	hlcoord 2, 2
	call PlaceFarString
	hlcoord 2, 5
	ld a, BTILE_DOTS
	ld bc, SCREEN_WIDTH - 4
	call ByteFill
; the steps
	ld a, [wQuestIter]
	call NoteStepsDone
	ld [wQuestStepNo], a
	hlcoord 2, 6
	ld c, 0
.steps
	ld a, [wQuestEntry + 17]
	cp c
	jr z, .footer
	push bc
	push hl
	ld a, c
	call LoadQuestStep
	pop hl
	pop bc
	ld a, [wQuestStepNo]
	cp c
	jr z, .next_step
	jr c, .later
; done: a tick and the first line of its hint
	ld [hl], BTILE_TICK
	push bc
	push hl
	call .hint_first_line
	pop hl
	inc hl
	ld de, wStringBuffer3
	push hl
	call PlaceString
	pop hl
	ld bc, SCREEN_WIDTH - 2
	add hl, bc
	pop bc
	inc c
	jr .steps
.next_step
	ld [hl], '▶'
	push bc
	push hl
	inc hl
	ld a, [wQuestStep + 6]
	ld de, wQuestStep + 7
	push hl
	ld h, d
	ld l, e
	ld e, [hl]
	inc hl
	ld d, [hl]
	pop hl
	call PlaceFarString
	pop hl
	push hl
	call .ko_count
	pop hl
	ld bc, SCREEN_WIDTH * 3
	add hl, bc
	pop bc
	inc c
	jr .steps
.later
	push bc
	push hl
	inc hl
	ld a, BTILE_DOTS
	ld bc, 12
	call ByteFill
	pop hl
	ld bc, SCREEN_WIDTH
	add hl, bc
	pop bc
	inc c
	jr .steps
.footer
	ld de, NoteBackString
	ld a, [wQuestFound]
	and a
	jr z, .got_footer
	cp NOTE_FROM_POKEGEAR
	jr z, .pokegear
	ld de, NoteTakeString
.got_footer
	hlcoord 2, 16
	call PlaceString
	call WaitBGMap2
	ld c, 8
	call DelayFrames
.wait
	call DelayFrame
	call GetJoypad
	ldh a, [hJoyPressed]
	bit B_PAD_B, a
	jr nz, .back
	bit B_PAD_A, a
	jr z, .wait
	ld a, [wQuestFound]
	and a
	jr z, .wait
	scf
	ret
.back
	and a
	ret

.pokegear
; the flip-book: the caller (PokegearNotes) draws the rest and reads the buttons
	hlcoord 2, 16
	ld de, NoteFlipString
	jp PlaceString

.ko_count
; a carried generic note's KO step: "count/goal" at the end of the step's third line
	ld a, [wQuestStep]
	cp QSTEP_KO
	ret nz
	ld a, [wQuestIter]
	cp NOTE_PREVIEW
	ret z
	cp NOTE_GENERIC
	ret c
	push hl
	sub NOTE_GENERIC
	call GenericNoteAddr
	inc hl
	inc hl
	inc hl
	call QuestRead
	ld [wStringBuffer3], a
	ld a, [wQuestStep + 5]
	srl a
	ld [wStringBuffer3 + 1], a
	pop hl
	ld bc, SCREEN_WIDTH * 2 + 11
	add hl, bc
	ld de, wStringBuffer3
	lb bc, 1, 2
	call PrintNum
	ld [hl], '/'
	inc hl
	ld de, wStringBuffer3 + 1
	lb bc, 1, 2
	jp PrintNum

.hint_first_line
; wStringBuffer3 = the step's hint up to its first line break
	ld a, [wQuestStep + 6]
	ld hl, wQuestStep + 7
	push af
	ld a, [hli]
	ld h, [hl]
	ld l, a
	pop af
	ld de, wStringBuffer3
	ld bc, 16
	call FarCopyBytes
	ld hl, wStringBuffer3
	ld b, 16
.cut
	ld a, [hl]
	cp '@'
	ret z
	cp '<LF>'
	jr z, .end
	inc hl
	dec b
	jr nz, .cut
.end
	ld [hl], '@'
	ret

BoardTookNoteString:
	db "You took the note!<LF>See it in #GEAR.@"

BoardLockedString:
	db "More notes come<LF>with more BADGES.@"

BoardEmptyString:
	db "Nothing pinned<LF>here today.@"

NoteTakeString:
	db "A:TAKE IT B:BACK@"

NoteBackString:
	db "B:BACK@"

NoteFlipString:
	db "←→:FLIP B:BACK@"

NotesTitleString:
	db "NOTES@"

NoNotesString:
	db "No notes yet.<LF><LF>Take notes from<LF>the boards in<LF>#MON CENTERS.@"

PokegearNotes::
; the notes carried, as a flip-book: one note a page (the edges of the others along the
; sides), left/right flips, B goes back to the Pokégear
	call BoardLoadGfx
	xor a
	ldh [hBGMapMode], a
	ld [wBoardCursor], a ; the page
.draw
	ld hl, wCarriedCount
	call QuestRead
	and a
	jp z, .none
	ld b, a
	ld a, [wBoardCursor]
	cp b
	jr c, .page_ok
	ld a, b
	dec a
	ld [wBoardCursor], a
.page_ok
	ld e, a
	ld d, 0
	ld hl, wCarriedNotes
	add hl, de
	call QuestRead
	ld [wQuestIter], a
	ld a, NOTE_FROM_POKEGEAR
	call ReadNoteScreen
; the header: NOTES and the page number, on the wood
	hlcoord 1, 0
	ld de, NotesTitleString
	call PlaceString
	ld a, [wBoardCursor]
	inc a
	ld [wStringBuffer3], a
	ld hl, wCarriedCount
	call QuestRead
	ld [wStringBuffer3 + 1], a
	hlcoord 14, 0
	ld de, wStringBuffer3
	lb bc, 1, 2
	call PrintNum
	ld [hl], '/'
	inc hl
	ld de, wStringBuffer3 + 1
	lb bc, 1, 2
	call PrintNum
; the edges of the notes before (left) and after (right) this one
	ld a, [wBoardCursor]
	and a
	jr z, .no_before
	hlcoord 0, 2
	call .edge
.no_before
	ld a, [wBoardCursor]
	inc a
	ld b, a
	ld hl, wCarriedCount
	call QuestRead
	cp b
	jr z, .no_after
	hlcoord SCREEN_WIDTH - 1, 2
	call .edge
.no_after
	call WaitBGMap2
.wait
	call DelayFrame
	call GetJoypad
	ldh a, [hJoyPressed]
	bit B_PAD_B, a
	ret nz
	ld hl, wBoardCursor
	bit B_PAD_LEFT, a
	jr nz, .left
	bit B_PAD_RIGHT, a
	jr z, .wait
	ld a, [hl]
	inc a
	ld b, a
	push hl
	ld hl, wCarriedCount
	call QuestRead
	pop hl
	cp b
	jr z, .wait
	inc [hl]
	jr .flip
.left
	ld a, [hl]
	and a
	jr z, .wait
	dec [hl]
.flip
	ld de, SFX_READ_TEXT
	call PlaySFX
	jp .draw

.none
	ld a, NOTE_FROM_POKEGEAR
	ld [wQuestFound], a
	hlcoord 0, 0
	ld bc, SCREEN_AREA
	ld a, BTILE_WOOD
	call ByteFill
	hlcoord 0, 0, wAttrmap
	ld bc, SCREEN_AREA
	ld a, BPAL_WOOD
	call ByteFill
	hlcoord 1, 1
	lb bc, 16, SCREEN_WIDTH - 2
	call .paper
	hlcoord 2, 3
	ld de, NoNotesString
	call PlaceString
	hlcoord 2, 16
	ld de, NoteBackString
	call PlaceString
	hlcoord 1, 0
	ld de, NotesTitleString
	call PlaceString
	call WaitBGMap2
.none_wait
	call DelayFrame
	call GetJoypad
	ldh a, [hJoyPressed]
	and PAD_B | PAD_A
	jr z, .none_wait
	ret

.edge
; a column of paper edge from hl down 15 rows
	ld b, 15
.edge_loop
	ld [hl], ' '
	push hl
	ld de, wAttrmap - wTilemap
	add hl, de
	ld [hl], BPAL_TEXT_PAPER
	pop hl
	ld de, SCREEN_WIDTH
	add hl, de
	dec b
	jr nz, .edge_loop
	ret

.paper
; b rows of c paper tiles at hl
.paper_row
	push bc
	push hl
	ld b, 0
	ld a, ' '
	call ByteFill
	pop hl
	pop bc
	push bc
	push hl
	ld de, wAttrmap - wTilemap
	add hl, de
	ld b, 0
	ld a, BPAL_TEXT_PAPER
	call ByteFill
	pop hl
	ld de, SCREEN_WIDTH
	add hl, de
	pop bc
	dec b
	jr nz, .paper_row
	ret

RumourBoardGFX:
INCBIN "gfx/rumour_board/board.2bpp"

RumourBoardPalettes:
INCLUDE "gfx/rumour_board/board.pal"
