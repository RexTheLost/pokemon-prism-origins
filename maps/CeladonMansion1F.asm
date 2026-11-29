	object_const_def
	const CELADONMANSION1F_GRANNY
	const CELADONMANSION1F_GROWLITHE1
	const CELADONMANSION1F_CLEFAIRY
	const CELADONMANSION1F_GROWLITHE2
	const CELADONMANSION1F_SCIENTIST ; hack: regional variant gift

CeladonMansion1F_MapScripts:
	def_scene_scripts

	def_callbacks

CeladonMansionManager:
	jumptextfaceplayer CeladonMansionManagerText

CeladonMansion1FMeowth:
	opentext
	writetext CeladonMansion1FMeowthText
	cry MEOWTH
	waitbutton
	closetext
	end

CeladonMansion1FClefairy:
	opentext
	writetext CeladonMansion1FClefairyText
	cry CLEFAIRY
	waitbutton
	closetext
	end

CeladonMansion1FNidoranF:
	opentext
	writetext CeladonMansion1FNidoranFText
	cry NIDORAN_F
	waitbutton
	closetext
	end

CeladonMansionManagersSuiteSign:
	jumptext CeladonMansionManagersSuiteSignText

CeladonMansion1FBookshelf:
	jumpstd PictureBookshelfScript

CeladonMansionManagerText:
	text "My dear #MON"
	line "keep me company,"

	para "so I don't ever"
	line "feel lonely."

	para "MEOWTH even brings"
	line "money home."
	done

CeladonMansion1FMeowthText:
	text "MEOWTH: Meow!"
	done

CeladonMansion1FClefairyText:
	text "CLEFAIRY: Clef"
	line "cleff!"
	done

CeladonMansion1FNidoranFText:
	text "NIDORAN: Kya"
	line "kyaoo!"
	done

CeladonMansionManagersSuiteSignText:
	text "CELADON MANSION"
	line "MANAGER'S SUITE"
	done


CeladonMansion1FScientistScript: ; hack
	setval TALKER_128 ; quest
	callstd QuestTalkScript ; quest
	faceplayer
	opentext
	checkevent EVENT_GOT_WEEZING_GALAR
	iftrue .Given
	checkevent EVENT_BEAT_ELITE_FOUR
	iffalse .NotYet
	writetext .IntroText
	yesorno
	iffalse .Refused
	readvar VAR_PARTYCOUNT
	ifequal PARTY_LENGTH, .PartyFull
	writetext .GiveText
	promptbutton
	waitsfx
	getmonname STRING_BUFFER_3, WEEZING_GALAR
	writetext .ReceivedText
	playsound SFX_CAUGHT_MON
	waitsfx
	givepoke WEEZING_GALAR, 40
	setevent EVENT_GOT_WEEZING_GALAR
.Given:
	writetext .AfterText
	waitbutton
	closetext
	end

.Refused:
	writetext .RefusedText
	waitbutton
	closetext
	end

.PartyFull:
	writetext .PartyFullText
	waitbutton
	closetext
	end

.NotYet:
	writetext .NotYetText
	waitbutton
	closetext
	end

.IntroText:
	text "This WEEZING eats"
	line "dirty air and"
	cont "breathes it out"
	cont "clean. Take it!"
	done

.GiveText:
	text "Here you go!"
	done

.ReceivedText:
	text "<PLAYER> received"
	line "@"
	text_ram wStringBuffer3
	text "!"
	done

.AfterText:
	text "Its top hat is"
	line "made of gas!"
	done

.RefusedText:
	text "Oh… Come back if"
	line "you change your"
	cont "mind."
	done

.PartyFullText:
	text "You have no room"
	line "for it in your"
	cont "party."
	done

.NotYetText:
	text "I study #MON"
	line "that clean the"
	cont "air. Come back as"
	cont "CHAMPION."
	done

CeladonMansion1F_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  6,  9, CELADON_CITY, 2
	warp_event  7,  9, CELADON_CITY, 2
	warp_event  3,  0, CELADON_CITY, 3
	warp_event  0,  0, CELADON_MANSION_2F, 1
	warp_event  7,  0, CELADON_MANSION_2F, 4

	def_coord_events

	def_bg_events
	bg_event  5,  8, BGEVENT_UP, CeladonMansionManagersSuiteSign
	bg_event  0,  3, BGEVENT_READ, CeladonMansion1FBookshelf
	bg_event  2,  3, BGEVENT_READ, CeladonMansion1FBookshelf

	def_object_events
	object_event  1,  5, SPRITE_GRANNY, SPRITEMOVEDATA_SPINRANDOM_SLOW, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonMansionManager, -1
	object_event  2,  6, SPRITE_GROWLITHE, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonMansion1FMeowth, -1
	object_event  3,  4, SPRITE_CLEFAIRY, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonMansion1FClefairy, -1
	object_event  4,  4, SPRITE_GROWLITHE, SPRITEMOVEDATA_POKEMON, 2, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, CeladonMansion1FNidoranF, -1
	object_event  7,  4, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CeladonMansion1FScientistScript, -1 ; hack
