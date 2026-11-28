; hack: outdoor naps (route and cave benches, the Sleeping Bag): a guard Pokemon, and the
; things that can happen while the player sleeps (engine/events/nap.asm, NapOutdoorScript).
; About 1 nap in 4 something happens: a wild Pokemon after the bag (60%), a hurt wild
; Pokemon (25%), an Egg (5%), 3 items (5%), a TM (3%), an Egg and a TM (1%), a Burglar (1%).

	const_def 1
	const NAPEVENT_THIEF    ; 1
	const NAPEVENT_HURT     ; 2
	const NAPEVENT_EGG      ; 3
	const NAPEVENT_ITEMS    ; 4
	const NAPEVENT_TM       ; 5
	const NAPEVENT_EGG_TM   ; 6
	const NAPEVENT_BURGLAR  ; 7

NapIsOutdoors:
; special: wScriptVar = TRUE on a route or in a cave (out in the open)
	ld a, [wEnvironment]
	cp ROUTE
	jr z, .yes
	cp CAVE
	jr z, .yes
	cp DUNGEON
	jr z, .yes
	xor a
	jr .done
.yes
	ld a, TRUE
.done
	ld [wScriptVar], a
	ret

NapChooseGuard:
; special: the player picks the Pokemon that keeps watch (wNapGuard: party slot + 1, 0 = none)
	xor a
	ld [wNapGuard], a
	farcall SelectMonFromParty
	ret c
	ld a, [wCurPartySpecies]
	cp EGG
	ret z
	ld a, MON_HP
	call GetPartyParamLocation
	ld a, [hli]
	or [hl]
	ret z ; (a fainted Pokemon can't keep watch)
	ld a, [wCurPartyMon]
	inc a
	ld [wNapGuard], a
	ret

NapNoGuard:
	xor a
	ld [wNapGuard], a
	ret

NapGuardParam:
; hl = the guard's party struct field a (wCurPartyMon = the guard)
	push af
	ld a, [wNapGuard]
	dec a
	ld [wCurPartyMon], a
	pop af
	jp GetPartyParamLocation

NapGuardReward:
; special: the guard gets friendship (2 per hour) and experience (its level per hour) for the
; hours it kept watch (wNapHoursLeft); wStringBuffer1 = its name. wScriptVar = TRUE if there
; was a guard.
	xor a
	ld [wScriptVar], a
	ld a, [wNapGuard]
	and a
	ret z
	ld a, TRUE
	ld [wScriptVar], a
	ld a, [wNapGuard]
	dec a
	ld hl, wPartyMonNicknames
	call GetNickname ; -> wStringBuffer1
	ld a, [wNapHoursLeft]
	and a
	ret z
	ld c, a
	; friendship
	ld a, MON_HAPPINESS
	call NapGuardParam
	ld a, c
	add a
	jr c, .max_friendship
	add [hl]
	jr nc, .friendship
.max_friendship
	ld a, $ff
.friendship
	ld [hl], a
	; experience: level x hours
	ld a, MON_LEVEL
	call NapGuardParam
	ld b, [hl]
	xor a
	ld d, a
	ld e, a
.mult
	ld a, e
	add b
	ld e, a
	jr nc, .no_carry
	inc d
.no_carry
	dec c
	jr nz, .mult
	ld a, MON_EXP + 2
	call NapGuardParam
	ld a, [hl]
	add e
	ld [hld], a
	ld a, [hl]
	adc d
	ld [hld], a
	ld a, [hl]
	adc 0
	ld [hl], a
	ret

NapOutdoorEvent:
; special: wScriptVar = NAPEVENT_* (0 = nothing happened)
	xor a
	ld [wScriptVar], a
	call Random
.chance ; (tests change the next byte: NapOutdoorEvent.chance)
	cp 25 percent
	ret nc
.roll ; 0-99
	call Random
	cp 200
	jr nc, .roll
	srl a
	ld hl, .Table
.find
	cp [hl]
	inc hl
	jr c, .got
	inc hl
	jr .find
.got
	ld a, [hl]
	ld [wScriptVar], a
	cp NAPEVENT_HURT + 1
	ret nc
	; a thief or a hurt Pokemon: one of this place's wild Pokemon
	farcall NapPickAreaMon
	ret c
	xor a
	ld [wScriptVar], a
	ret

.Table:
; (roll below, event)
	db 60, NAPEVENT_THIEF
	db 85, NAPEVENT_HURT
	db 90, NAPEVENT_EGG
	db 95, NAPEVENT_ITEMS
	db 98, NAPEVENT_TM
	db 99, NAPEVENT_EGG_TM
	db 100, NAPEVENT_BURGLAR

NapMonName:
; wStringBuffer1 = the name of wNapMonSpecies
	ld a, [wNapMonSpecies]
	ld [wNamedObjectIndex], a
	jp GetPokemonName

NapNameMon:
; special: wStringBuffer1 = the name of this nap's wild Pokemon
	jp NapMonName

NapThiefSetup:
; special: a wild Pokemon (wNapMonSpecies) goes for the bag. wScriptVar: 1 the guard chased
; it off, 2 it grabbed something (wNapLoot: the item, or 0 = money: wNapLootAmount) and
; there's a battle, 3 the same but the guard was too weak, 4 there was nothing to take.
; wStringBuffer1 = the Pokemon, wStringBuffer2 = the item, wStringBuffer3 = the guard.
	call NapMonName
	ld a, [wNapGuard]
	and a
	jr z, .steal
	dec a
	ld hl, wPartyMonNicknames
	call GetNickname
	ld hl, wStringBuffer1
	ld de, wStringBuffer3
	ld bc, MON_NAME_LENGTH
	call CopyBytes
	call NapMonName
	ld a, MON_LEVEL
	call NapGuardParam
	ld a, [wNapMonLevel]
	cp [hl]
	jr z, .chased
	jr c, .chased
	ld a, 3
	jr .steal_with
.chased
	ld a, 1
	ld [wScriptVar], a
	ret

.steal
	ld a, 2
.steal_with
	ld [wScriptVar], a
	; an item from the items pocket (70%), else money
	call Random
	cp 70 percent
	jr nc, .money
	ld a, [wNumItems]
	and a
	jr z, .money
	ld c, a
.pick
	call Random
	and %11111
	cp c
	jr nc, .pick
	ld hl, wItems
	add a
	ld e, a
	ld d, 0
	add hl, de
	ld a, [hl]
	ld [wNapLoot], a
	ld [wCurItem], a
	ld a, 1
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call TossItem
	ld a, [wNapLoot]
	ld [wNamedObjectIndex], a
	call GetItemName
	ld hl, wStringBuffer1
	ld de, wStringBuffer2
	ld bc, ITEM_NAME_LENGTH
	call CopyBytes
	jp NapMonName

.money
	xor a
	ld [wNapLoot], a
	; 1/8 of the money, at most 5000
	ld a, [wMoney]
	ld h, a
	ld a, [wMoney + 1]
	ld l, a
	ld a, [wMoney + 2]
	ld c, a
	ld b, 3
.shift
	srl h
	rr l
	rr c
	dec b
	jr nz, .shift
	ld a, h
	and a
	jr nz, .cap
	ld a, l
	cp HIGH(5000)
	jr c, .amount
	jr nz, .cap
	ld a, c
	cp LOW(5000)
	jr c, .amount
.cap
	ld l, HIGH(5000)
	ld c, LOW(5000)
.amount
	ld a, l
	or c
	jr z, .nothing
	ld a, l
	ld [wNapLootAmount], a
	ld a, c
	ld [wNapLootAmount + 1], a
	xor a
	ldh [hMoneyTemp], a
	ld a, l
	ldh [hMoneyTemp + 1], a
	ld a, c
	ldh [hMoneyTemp + 2], a
	ld de, wMoney
	ld bc, hMoneyTemp
	farcall TakeMoney
	ret

.nothing
	ld a, 4
	ld [wScriptVar], a
	ret

NapThiefBattle:
; special: the wild battle with the thief (TryEnemyFlee: it tries to run every turn)
	ld a, 1 << 7
	ld [wBattleScriptFlags], a
	ld a, [wNapMonSpecies]
	ld [wTempWildMonSpecies], a
	ld a, [wNapMonLevel]
	ld [wCurPartyLevel], a
	ld a, TRUE
	ld [wNapThief], a
	ret

NapThiefResult:
; special: after the battle; wScriptVar = TRUE if the thief was beaten or caught (the loot
; comes back), else FALSE (it got away with it)
	xor a
	ld [wNapThief], a
	ld [wScriptVar], a
	ld a, [wBattleResult]
	and ~BATTLERESULT_BITMASK
	cp WIN
	ret nz
	ld a, TRUE
	ld [wScriptVar], a
	ld a, [wNapLoot]
	and a
	jr z, .money
	ld [wCurItem], a
	ld a, 1
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	jp ReceiveItem

.money
	xor a
	ldh [hMoneyTemp], a
	ld a, [wNapLootAmount]
	ldh [hMoneyTemp + 1], a
	ld a, [wNapLootAmount + 1]
	ldh [hMoneyTemp + 2], a
	ld de, wMoney
	ld bc, hMoneyTemp
	farcall GiveMoney
	ret

NapMaybeJoin:
; special: 1 in 10, the chased-off Pokemon wants to come along (wScriptVar = TRUE)
	xor a
	ld [wScriptVar], a
	call Random
	cp 10 percent
	ret nc
	ld a, TRUE
	ld [wScriptVar], a
	ret

NapGiveAreaMon:
; special: wNapMonSpecies at wNapMonLevel joins the party (or the PC)
	ld a, [wNapMonSpecies]
	ld [wCurPartySpecies], a
	ld a, [wNapMonLevel]
	ld [wCurPartyLevel], a
	xor a
	ld [wCurItem], a
	ld b, 0
	farcall GivePoke
	ret

NapHurtFeed:
; special: feed a Berry to the hurt Pokemon. wScriptVar: 0 no Berry in the bag, 1 it joins,
; 2 it leaves a gift (wNapLoot)
	call NapMonName
	ld hl, NapBerries
.find
	ld a, [hli]
	and a
	jr z, .none
	ld [wCurItem], a
	push hl
	ld hl, wNumItems
	call CheckItem
	pop hl
	jr nc, .find
	ld a, 1
	ld [wItemQuantityChange], a
	ld hl, wNumItems
	call TossItem
	call Random
	and 1
	jr z, .gift
	ld a, 1
	ld [wScriptVar], a
	ret
.gift
	call Random
	and 7
	ld e, a
	ld d, 0
	ld hl, NapGifts
	add hl, de
	ld a, [hl]
	ld [wNapLoot], a
	ld a, 2
	ld [wScriptVar], a
	ret
.none
	xor a
	ld [wScriptVar], a
	ret

NapBerries:
	db BERRY, BITTER_BERRY, MINT_BERRY, ICE_BERRY, BURNT_BERRY, PRZCUREBERRY, PSNCUREBERRY
	db GOLD_BERRY, MYSTERYBERRY, MIRACLEBERRY, 0

NapGifts: ; (shiny things and treats)
	db NUGGET, PEARL, BIG_PEARL, STARDUST, STAR_PIECE, TINYMUSHROOM, BIG_MUSHROOM, GOLD_BERRY

NapLootToScriptVar:
; special: wScriptVar = wNapLoot (for verbosegiveitem ITEM_FROM_MEM)
	ld a, [wNapLoot]
	ld [wScriptVar], a
	ret

NapAreaEgg:
; special: an Egg of one of this place's wild Pokemon (its first stage); wScriptVar = TRUE if
; given (FALSE: no room, or no wild Pokemon here)
	xor a
	ld [wScriptVar], a
	farcall NapPickAreaMon
	ret nc
	ld a, [wNapMonSpecies]
	ld [wCurPartySpecies], a
	farcall GetLowestEvolutionStage
	xor a ; PARTYMON
	ld [wMonType], a
	ld a, EGG_LEVEL
	ld [wCurPartyLevel], a
	farcall GiveEgg
	ret nc
	ld a, TRUE
	ld [wScriptVar], a
	ret

NapRandomItem:
; special: wScriptVar = a random everyday item
	call Random
	and %1111
	ld e, a
	ld d, 0
	ld hl, .Items
	add hl, de
	ld a, [hl]
	ld [wScriptVar], a
	ret

.Items:
	db POTION, POTION, SUPER_POTION, POKE_BALL, POKE_BALL, GREAT_BALL, ANTIDOTE, PARLYZ_HEAL
	db AWAKENING, BURN_HEAL, REPEL, ESCAPE_ROPE, BERRY, BITTER_BERRY, ETHER, SLEEPING_BAG

NapRandomTM:
; special: wCurTMNum = a random TM (TM51 on)
.again
	call Random
	cp NUM_TMS - NUM_TM_ITEMS
	jr nc, .again
	add FIRST_SV_TM
	ld [wCurTMNum], a
	ret

NapBurglarSetup:
; special: the Burglar's trainer battle, his team by the player's badges
	ld hl, wJohtoBadges
	ld b, 2
	call CountSetBits
	ld a, [wNumSetBits]
	ld e, BURGLAR_NAP_1
	cp 3
	jr c, .got
	inc e
	cp 6
	jr c, .got
	inc e
	cp 9
	jr c, .got
	inc e
.got
	ld a, (1 << 7) | 1
	ld [wBattleScriptFlags], a
	ld a, BURGLAR
	ld [wOtherTrainerClass], a
	ld a, e
	ld [wOtherTrainerID], a
	ret
