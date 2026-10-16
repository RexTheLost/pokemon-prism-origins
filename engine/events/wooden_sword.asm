; hack: the Wooden Sword (from Mom, when she starts saving money). Used from the Pack (or
; SELECT), it cuts the tall grass in front of the player, like Cut, but not trees, and it
; needs no badge and no Pokémon.

_WoodenSword:
	ld hl, .WoodenSwordScript
	call QueueScript
	ld a, $1
	ld [wItemEffectSucceeded], a
	ret

.WoodenSwordScript:
	refreshmap
	special UpdateTimePals
	callasm .CheckGrass
	iffalse .NothingToCut
	opentext
	writetext .SwungText
	refreshmap
	callasm CutDownTreeOrGrass
	closetext
	end

.NothingToCut:
	jumptext .NoGrassText

.CheckGrass:
; wScriptVar = TRUE if the player faces tall grass that Cut could cut (trees don't count)
	xor a
	ld [wScriptVar], a
	ld a, -1 ; (only written when there is something to cut)
	ld [wCutWhirlpoolAnimationType], a
	farcall CheckMapForSomethingToCut
	ld a, [wCutWhirlpoolAnimationType]
	cp 1 ; grass
	ret nz
	ld a, TRUE
	ld [wScriptVar], a
	ret

.SwungText:
	text "<PLAYER> swung the"
	line "WOODEN SWORD!"
	done

.NoGrassText:
	text "There's no tall"
	line "grass to cut here."
	done
