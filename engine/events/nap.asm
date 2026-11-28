; hack: napping on beds, sofas, armchairs and benches (collision COLL_NAP, see
; data/collision/collision_stdscripts.asm): the party's HP is restored up to 75% (status
; problems, PP and fainted Pokémon stay as they are), then the player sets the day and time.
; Outdoors (route and cave benches, the Sleeping Bag) a Pokemon can keep watch, and things
; can happen while the player sleeps (NapOutdoorScript, engine/events/nap_events.asm).

NapScript::
	opentext
	writetext NapAskText
	yesorno
	iffalse .decline
	special NapIsOutdoors
	iftrue NapOutdoorScript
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
	special NapSetClock ; (back on the map in the new time's colors, with a text box)
.find_tms ; hack: TMs found during the nap (1 in 50 for each hour slept)
	special NapFindTM
	iffalse .done
	writetext NapFoundTMText
	promptbutton
	verbosegiveitem TM_EXT
	sjump .find_tms

.done
; hack: sometimes an Egg of a regional variant is found after the nap (NapFindEgg)
	special NapFindEgg
	ifequal 1, .egg_slowpoke
	ifequal 2, .egg_grimer
	ifequal 3, .egg_sneasel
	sjump .no_egg

.egg_slowpoke
	writetext NapFoundEggText
	promptbutton
	giveegg SLOWPOKE_GALAR, EGG_LEVEL
	sjump .got_egg

.egg_grimer
	writetext NapFoundEggText
	promptbutton
	giveegg GRIMER_ALOLA, EGG_LEVEL
	sjump .got_egg

.egg_sneasel
	writetext NapFoundEggText
	promptbutton
	giveegg SNEASEL_HISUI, EGG_LEVEL
.got_egg
	writetext NapGotEggText
	playsound SFX_GET_EGG
	waitsfx
	waitbutton
.no_egg
	closetext
	end

.decline
	closetext
	end

SleepingBagUse:
; hack: from the Sleeping Bag item: carry if it can't be used here (only outdoors: routes
; and caves, on foot or on the bike); else the nap's script runs when the bag closes
	ld a, [wEnvironment]
	cp ROUTE
	jr z, .outdoors
	cp CAVE
	jr z, .outdoors
	cp DUNGEON
	jr nz, .no
.outdoors
	ld a, [wPlayerState]
	cp PLAYER_NORMAL
	jr z, .ok
	cp PLAYER_BIKE
	jr nz, .no
.ok
	ld hl, SleepingBagScript
	call QueueScript
	and a
	ret
.no
	scf
	ret

SleepingBagScript:
	refreshmap
	special UpdateTimePals
	opentext
	writetext SleepingBagRolledOutText
	promptbutton
	sjump NapOutdoorScript

NapOutdoorScript:
; out in the open: a Pokemon can keep watch (NapChooseGuard), then something may happen
	writetext NapGuardAskText
	yesorno
	iffalse .no_guard
	special NapChooseGuard
	sjump .sleep
.no_guard
	special NapNoGuard
.sleep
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
	special QuestNapCheck ; hack: a rumour board note's NAP step
	iffalse .no_quest
	special QuestDoStep
.no_quest
	special NapGuardReward
	iffalse .event
	writetext NapGuardWatchedText
	waitbutton
.event
	special NapOutdoorEvent
	ifequal 1, NapThiefScript
	ifequal 2, NapHurtScript
	ifequal 3, NapEggScript
	ifequal 4, NapItemsScript
	ifequal 5, NapTMScript
	ifequal 6, NapEggTMScript
	ifequal 7, NapBurglarScript
	sjump NapScript.find_tms

NapThiefScript:
	special NapThiefSetup
	ifequal 1, .chased
	ifequal 4, .nothing
	ifequal 3, .guard_too_weak
	writetext NapThiefText
	sjump .took
.guard_too_weak
	writetext NapThiefGuardWeakText
.took
	promptbutton
	special NapLootToScriptVar
	iffalse .money
	writetext NapThiefTookItemText
	sjump .battle
.money
	writetext NapThiefTookMoneyText
.battle
	waitbutton
	closetext
	special NapThiefBattle
	startbattle
	reloadmapafterbattle
	special NapThiefResult
	opentext
	iffalse .lost
	writetext NapThiefRecoveredText
	waitbutton
	sjump NapScript.find_tms
.lost
	writetext NapThiefLostText
	waitbutton
	sjump NapScript.find_tms
.nothing
	writetext NapThiefNothingText
	waitbutton
	sjump NapScript.find_tms
.chased
	writetext NapThiefChasedText
	waitbutton
	special NapMaybeJoin
	iffalse NapScript.find_tms
	writetext NapJoinText
	waitbutton
	special NapGiveAreaMon
	sjump NapScript.find_tms

NapHurtScript:
	special NapNameMon
	writetext NapHurtText
	yesorno
	iffalse .leave
	special NapHurtFeed
	ifequal 0, .no_berry
	ifequal 1, .joins
	writetext NapHurtGiftText
	promptbutton
	special NapLootToScriptVar
	verbosegiveitem ITEM_FROM_MEM
	sjump NapScript.find_tms
.joins
	writetext NapHurtJoinText
	waitbutton
	special NapGiveAreaMon
	sjump NapScript.find_tms
.no_berry
	writetext NapHurtNoBerryText
	waitbutton
.leave
	writetext NapHurtLeftText
	waitbutton
	sjump NapScript.find_tms

NapEggScript:
	special NapAreaEgg
	iffalse NapScript.find_tms
	writetext NapAreaEggText
	playsound SFX_GET_EGG
	waitsfx
	waitbutton
	sjump NapScript.find_tms

NapItemsScript:
	writetext NapItemsText
	promptbutton
	special NapRandomItem
	verbosegiveitem ITEM_FROM_MEM
	special NapRandomItem
	verbosegiveitem ITEM_FROM_MEM
	special NapRandomItem
	verbosegiveitem ITEM_FROM_MEM
	sjump NapScript.find_tms

NapTMScript:
	writetext NapEventTMText
	promptbutton
	special NapRandomTM
	verbosegiveitem TM_EXT
	sjump NapScript.find_tms

NapEggTMScript:
	special NapAreaEgg
	iffalse NapTMScript
	writetext NapAreaEggText
	playsound SFX_GET_EGG
	waitsfx
	waitbutton
	sjump NapTMScript

NapBurglarScript:
	writetext NapBurglarText
	waitbutton
	closetext
	special NapBurglarSetup
	winlosstext NapBurglarBeatenText, 0
	startbattle
	reloadmapafterbattle
	opentext
	writetext NapBurglarFledText
	waitbutton
	sjump NapScript.find_tms

SleepingBagRolledOutText:
	text "<PLAYER> rolled out"
	line "a SLEEPING BAG."
	done

NapGuardAskText:
	text "Have a #MON"
	line "keep watch?"
	done

NapGuardWatchedText:
	text_ram wStringBuffer1
	text " kept watch"
	line "the whole time!"
	done

NapThiefText:
	text "Rustle, rustle…"
	line "A wild @"
	text_ram wStringBuffer1
	text_start
	cont "is in the bag!"
	done

NapThiefGuardWeakText:
	text_ram wStringBuffer3
	text " couldn't"
	line "stop the wild"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	done

NapThiefTookItemText:
	text "It grabbed the"
	line "@"
	text_ram wStringBuffer2
	text " and"
	cont "tries to run!"
	done

NapThiefTookMoneyText:
	text "It grabbed ¥@"
	text_decimal wNapLootAmount, 2, 5
	text_start
	line "and tries to run!"
	done

NapThiefRecoveredText:
	text "<PLAYER> got the"
	line "stolen things"
	cont "back!"
	done

NapThiefLostText:
	text "The thief got"
	line "away with it…"
	done

NapThiefNothingText:
	text "A wild @"
	text_ram wStringBuffer1
	text_start
	line "dug through the"
	cont "bag, but found"
	cont "nothing it liked."
	done

NapThiefChasedText:
	text_ram wStringBuffer3
	text " chased"
	line "off a wild"
	cont "@"
	text_ram wStringBuffer1
	text "!"
	done

NapJoinText:
	text "The wild @"
	text_ram wStringBuffer1
	text_start
	line "came back. It"
	cont "wants to join you!"
	done

NapHurtText:
	text "A hurt wild"
	line "@"
	text_ram wStringBuffer1
	text " is"
	cont "curled up nearby."

	para "Give it a BERRY?"
	done

NapHurtGiftText:
	text "It ate the BERRY"
	line "and left some-"
	cont "thing behind!"
	done

NapHurtJoinText:
	text "It ate the BERRY"
	line "and feels better!"

	para "It wants to come"
	line "along with you!"
	done

NapHurtNoBerryText:
	text "There's no BERRY"
	line "in the bag…"
	done

NapHurtLeftText:
	text "The #MON limped"
	line "away."
	done

NapAreaEggText:
	text "An EGG was left"
	line "next to <PLAYER>!"
	done

NapItemsText:
	text "Things are lying"
	line "all around!"
	done

NapEventTMText:
	text "Something was"
	line "left next to"
	cont "<PLAYER>!"
	done

NapBurglarText:
	text "<PLAYER> woke up"
	line "being dragged off"
	cont "with the bag!"

	para "BURGLAR: Heh! A"
	line "nice haul, and a"
	cont "sleepy kid too!"
	done

NapBurglarBeatenText:
	text "Argh! You're no"
	line "easy haul!"
	done

NapBurglarFledText:
	text "The BURGLAR ran"
	line "off empty-handed!"
	done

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

NapFoundEggText: ; hack
	text "Huh? An EGG was"
	line "lying next to"
	cont "<PLAYER>!"
	done

NapGotEggText:
	text "<PLAYER> took the"
	line "EGG."
	done

NapFindEgg:
; hack: about 1 nap in 10 leaves an Egg, if the party has room. wScriptVar: 0 none,
; 1 Galarian Slowpoke (Johto), 2 Alolan Grimer or 3 Hisuian Sneasel (Kanto)
	xor a
	ld [wScriptVar], a
	ld a, [wPartyCount]
	cp PARTY_LENGTH
	ret nc
	call Random
	cp 26
	ret nc
	farcall RegionCheck
	ld a, e
	and a
	ld a, 1
	jr z, .got
	call Random
	and 1
	add 2
.got
	ld [wScriptVar], a
	ret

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
	; the whole screen in the text palette (the map's palettes made the cleared screen green
	; with patches, and the clock's digits hard to read)
	hlcoord 0, 0, wAttrmap
	ld bc, SCREEN_WIDTH * SCREEN_HEIGHT
	ld a, PAL_BG_TEXT
	call ByteFill
	ld hl, .SetClockText
	call PrintText
	ld b, 0
	farcall NapHoursSlept ; hack: for NapFindTM
	farcall RestartClock.SetClock
	ld b, 1
	farcall NapHoursSlept
	call ExitMenu
	; back to the map in the colors of the new time of day at once (else the old ones
	; stayed until the overworld noticed, in the middle of the next message)
	farcall UpdateTimeOfDayPal
	call ReturnToMapWithSpeechTextbox
	pop af
	ld [wOptions], a
	ret

.SetClockText:
	text_far _ClockSetWithControlPadText
	text_end
