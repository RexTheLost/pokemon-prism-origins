; hack: napping on beds, sofas, armchairs and benches (collision COLL_NAP, see
; data/collision/collision_stdscripts.asm): the party's HP is restored up to 75% (status
; problems, PP and fainted Pokémon stay as they are), then the player sets the day and time.

NapScript::
	opentext
	writetext NapAskText
	yesorno
	iffalse .decline
	closetext
	special FadeOutToBlack
	special ReloadSpritesNoPalettes
	special NapHealParty
	playmusic MUSIC_HEAL
	pause 60
	special RestartMapMusic
	special FadeInFromBlack
	opentext
	writetext NapWokeUpText
	waitbutton
	special NapSetClock
.find_tms ; hack: TMs found during the nap (1 in 50 for each hour slept)
	special NapFindTM
	iffalse .done
	writetext NapFoundTMText
	promptbutton
	verbosegiveitem TM_EXT
	sjump .find_tms

.done
	closetext
	reloadmap ; the day/night palettes of the new time
	end

.decline
	closetext
	end

NapAskText:
	text "It looks comfy."
	line "Take a nap?"
	done

NapWokeUpText:
	text "<PLAYER> took a"
	line "nice nap!"

	para "The #MON feel"
	line "a little better."

	para "What time is it"
	line "now?"
	done

NapFoundTMText:
	text "Huh? Something"
	line "was tucked under"
	cont "the cushions!"
	done

NapHealParty:
; Each Pokémon that hasn't fainted gets its HP up to 75% of its max HP (if lower).
	ld a, [wPartyCount]
	and a
	ret z
	ld c, a
	ld hl, wPartyMon1HP
.loop
	push bc
	push hl
	ld a, [hli]
	ld d, a
	ld a, [hli]
	ld e, a             ; de = HP; hl = max HP
	or d
	jr z, .next         ; fainted: stays fainted
	ld a, [hli]
	ld b, a
	ld c, [hl]          ; bc = max HP
	ld h, b
	ld l, c
	srl b
	rr c
	srl b
	rr c                ; bc = max HP / 4
	ld a, l
	sub c
	ld l, a
	ld a, h
	sbc b
	ld h, a             ; hl = max HP - max HP / 4
	ld a, e
	sub l
	ld a, d
	sbc h
	jr nc, .next        ; already at 75% or more
	ld b, h
	ld c, l
	pop hl
	push hl
	ld a, b
	ld [hli], a
	ld [hl], c
.next
	pop hl
	ld de, PARTYMON_STRUCT_LENGTH
	add hl, de
	pop bc
	dec c
	jr nz, .loop
	ret

NapSetClock:
; The clock screen of RestartClock (day of the week, hour, minute); B keeps the time.
	ld hl, wOptions
	ld a, [hl]
	push af
	set NO_TEXT_SCROLL, [hl]
	call LoadStandardMenuHeader
	call ClearSprites
	call ClearTilemap
	ld hl, .SetClockText
	call PrintText
	ld b, 0
	farcall NapHoursSlept ; hack: for NapFindTM
	farcall RestartClock.SetClock
	ld b, 1
	farcall NapHoursSlept
	call ExitMenu
	pop af
	ld [wOptions], a
	ret

.SetClockText:
	text_far _ClockSetWithControlPadText
	text_end
