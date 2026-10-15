; hack: REGICE's chamber at the Ruins of Alph (after the Elite Four)

	object_const_def
	const RUINSOFALPHREGICECHAMBER_REGICE

RuinsOfAlphRegiceChamber_MapScripts:
	def_scene_scripts

	def_callbacks

RuinsOfAlphRegiceChamberRegice:
	faceplayer
	opentext
	writetext RuinsOfAlphRegiceChamberRegiceText
	cry REGICE
	pause 15
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM
	loadwildmon REGICE, 40
	startbattle
	disappear RUINSOFALPHREGICECHAMBER_REGICE
	reloadmapafterbattle
	end

RuinsOfAlphRegiceChamberRegiceText:
	text "Pikiiin!"
	done

RuinsOfAlphRegiceChamber_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  9, RUINS_OF_ALPH_OUTSIDE, 14
	warp_event  4,  9, RUINS_OF_ALPH_OUTSIDE, 14

	def_coord_events

	def_bg_events

	def_object_events
	object_event  3,  3, SPRITE_MONSTER, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, RuinsOfAlphRegiceChamberRegice, EVENT_RUINS_OF_ALPH_REGICE
