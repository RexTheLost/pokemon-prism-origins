	object_const_def
	const LAVENDERSPEECHHOUSE_POKEFAN_F
	const LAVENDERSPEECHHOUSE_CHANNELER ; hack: regional variant gift

LavenderSpeechHouse_MapScripts:
	def_scene_scripts

	def_callbacks

LavenderSpeechHousePokefanFScript:
	jumptextfaceplayer LavenderSpeechHousePokefanFText

LavenderSpeechHouseBookshelf:
	jumpstd PictureBookshelfScript

LavenderSpeechHousePokefanFText:
	text "LAVENDER is a"
	line "tiny, quiet town"

	para "at the foot of the"
	line "mountains."

	para "It's gotten a bit"
	line "busier since the"

	para "RADIO TOWER was"
	line "built."
	done


LavenderSpeechHouseChannelerScript: ; hack
	setval TALKER_124 ; quest
	callstd QuestTalkScript ; quest
	faceplayer
	opentext
	checkevent EVENT_GOT_MAROWAK_ALOLA
	iftrue .Given
	writetext .IntroText
	yesorno
	iffalse .Refused
	readvar VAR_PARTYCOUNT
	ifequal PARTY_LENGTH, .PartyFull
	writetext .GiveText
	promptbutton
	waitsfx
	getmonname STRING_BUFFER_3, MAROWAK_ALOLA
	writetext .ReceivedText
	playsound SFX_CAUGHT_MON
	waitsfx
	givepoke MAROWAK_ALOLA, 30
	setevent EVENT_GOT_MAROWAK_ALOLA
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

.IntroText:
	text "This MAROWAK came"
	line "from a far island."
	cont "Its bone burns"
	cont "with ghost fire."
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
	text "Its fire dance"
	line "honors the past."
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

LavenderSpeechHouse_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  2,  7, LAVENDER_TOWN, 3
	warp_event  3,  7, LAVENDER_TOWN, 3

	def_coord_events

	def_bg_events
	bg_event  0,  1, BGEVENT_READ, LavenderSpeechHouseBookshelf
	bg_event  1,  1, BGEVENT_READ, LavenderSpeechHouseBookshelf

	def_object_events
	object_event  2,  3, SPRITE_POKEFAN_F, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, LavenderSpeechHousePokefanFScript, -1
	object_event  5,  2, SPRITE_GRANNY, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, LavenderSpeechHouseChannelerScript, -1 ; hack
