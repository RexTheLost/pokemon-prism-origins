; hack: REGISTEEL's chamber at the Ruins of Alph (after the Elite Four)

	object_const_def
	const RUINSOFALPHREGISTEELCHAMBER_REGISTEEL

RuinsOfAlphRegisteelChamber_MapScripts:
	def_scene_scripts

	def_callbacks

RuinsOfAlphRegisteelChamberRegisteel:
	faceplayer
	opentext
	writetext RuinsOfAlphRegisteelChamberRegisteelText
	cry REGISTEEL
	pause 15
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM
	loadwildmon REGISTEEL, 40
	startbattle
	disappear RUINSOFALPHREGISTEELCHAMBER_REGISTEEL
	reloadmapafterbattle
	end

RuinsOfAlphRegisteelChamberRegisteelText:
	text "Gigigigi!"
	done

RuinsOfAlphRegisteelChamber_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  9, RUINS_OF_ALPH_OUTSIDE, 13
	warp_event  4,  9, RUINS_OF_ALPH_OUTSIDE, 13

	def_coord_events

	def_bg_events

	def_object_events
	object_event  3,  3, SPRITE_REGISTEEL, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_EMOTE, OBJECTTYPE_SCRIPT, 0, RuinsOfAlphRegisteelChamberRegisteel, EVENT_RUINS_OF_ALPH_REGISTEEL
