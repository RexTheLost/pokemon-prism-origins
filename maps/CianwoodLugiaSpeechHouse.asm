	object_const_def
	const CIANWOODLUGIASPEECHHOUSE_TEACHER
	const CIANWOODLUGIASPEECHHOUSE_LASS
	const CIANWOODLUGIASPEECHHOUSE_TWIN
	const CIANWOODLUGIASPEECHHOUSE_GRAMPS ; hack: regional variant gift

CianwoodLugiaSpeechHouse_MapScripts:
	def_scene_scripts

	def_callbacks

CianwoodLugiaSpeechHouseTeacherScript:
	setval TALKER_71 ; quest
	callstd QuestTalkScript ; quest
	jumptextfaceplayer CianwoodLugiaSpeechHouseTeacherText

CianwoodLugiaSpeechHouseLassScript:
	setval TALKER_72 ; quest
	callstd QuestTalkScript ; quest
	jumptextfaceplayer CianwoodLugiaSpeechHouseLassText

CianwoodLugiaSpeechHouseTwinScript:
	setval TALKER_70 ; quest
	callstd QuestTalkScript ; quest
	jumptextfaceplayer CianwoodLugiaSpeechHouseTwinText

CianwoodLugiaSpeechHouseBookshelf:
	jumpstd PictureBookshelfScript

CianwoodLugiaSpeechHouseTeacherText:
	text "You came from"
	line "OLIVINE?"

	para "Do you remember"
	line "the four islands"
	cont "along the way?"

	para "I heard that a "
	line "mythical sea crea-"
	cont "ture is hiding in"
	cont "them."
	done

CianwoodLugiaSpeechHouseLassText:
	text "I heard that you"
	line "can only see it if"

	para "you have a SILVER"
	line "WING."

	para "It must have the"
	line "same scent as the"
	cont "creature."
	done

CianwoodLugiaSpeechHouseTwinText:
	text "I've heard that"
	line "the whirlpools"

	para "around the islands"
	line "are caused by the"
	cont "sea creature."

	para "You might need a"
	line "special move to"
	cont "get past them."
	done


CianwoodLugiaSpeechHouseGrampsScript: ; hack
	setval TALKER_67 ; quest
	callstd QuestTalkScript ; quest
	faceplayer
	opentext
	checkevent EVENT_GOT_EXEGGUTOR_ALOLA
	iftrue .Given
	writetext .IntroText
	yesorno
	iffalse .Refused
	readvar VAR_PARTYCOUNT
	ifequal PARTY_LENGTH, .PartyFull
	writetext .GiveText
	promptbutton
	waitsfx
	getmonname STRING_BUFFER_3, EXEGGUTOR_ALOLA
	writetext .ReceivedText
	playsound SFX_CAUGHT_MON
	waitsfx
	givepoke EXEGGUTOR_ALOLA, 30
	setevent EVENT_GOT_EXEGGUTOR_ALOLA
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
	text "This EXEGGUTOR"
	line "grew tall in the"
	cont "sun of a tropical"
	cont "island. Want it?"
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
	text "Mind its neck in"
	line "doorways!"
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

CianwoodLugiaSpeechHouse_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  2,  7, CIANWOOD_CITY, 6
	warp_event  3,  7, CIANWOOD_CITY, 6

	def_coord_events

	def_bg_events
	bg_event  0,  1, BGEVENT_READ, CianwoodLugiaSpeechHouseBookshelf
	bg_event  1,  1, BGEVENT_READ, CianwoodLugiaSpeechHouseBookshelf

	def_object_events
	object_event  2,  4, SPRITE_TEACHER, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CianwoodLugiaSpeechHouseTeacherScript, -1
	object_event  6,  5, SPRITE_LASS, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, CianwoodLugiaSpeechHouseLassScript, -1
	object_event  0,  2, SPRITE_TWIN, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, CianwoodLugiaSpeechHouseTwinScript, -1
	object_event  5,  2, SPRITE_GRAMPS, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, CianwoodLugiaSpeechHouseGrampsScript, -1 ; hack
