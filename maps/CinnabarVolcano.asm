; hack: GROUDON's cave (after the Elite Four)

	object_const_def
	const CINNABARVOLCANO_GROUDON

CinnabarVolcano_MapScripts:
	def_scene_scripts

	def_callbacks

CinnabarVolcanoGroudon:
	faceplayer
	opentext
	writetext CinnabarVolcanoGroudonText
	cry GROUDON
	pause 15
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM
	loadwildmon GROUDON, 70
	startbattle
	disappear CINNABARVOLCANO_GROUDON
	reloadmapafterbattle
	end

CinnabarVolcanoGroudonText:
	text "Guraaaah!"
	done

CinnabarVolcano_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  5,  5, CINNABAR_ISLAND, 2

	def_coord_events

	def_bg_events

	def_object_events
	object_event  5,  3, SPRITE_GROUDON, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, CinnabarVolcanoGroudon, EVENT_CINNABAR_VOLCANO_GROUDON
