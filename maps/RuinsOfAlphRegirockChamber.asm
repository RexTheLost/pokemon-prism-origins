; hack: REGIROCK's chamber at the Ruins of Alph (after the Elite Four)

	object_const_def
	const RUINSOFALPHREGIROCKCHAMBER_REGIROCK

RuinsOfAlphRegirockChamber_MapScripts:
	def_scene_scripts

	def_callbacks

RuinsOfAlphRegirockChamberRegirock:
	faceplayer
	opentext
	writetext RuinsOfAlphRegirockChamberRegirockText
	cry REGIROCK
	pause 15
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM
	loadwildmon REGIROCK, 40
	startbattle
	disappear RUINSOFALPHREGIROCKCHAMBER_REGIROCK
	reloadmapafterbattle
	end

RuinsOfAlphRegirockChamberRegirockText:
	text "Zut-zutt!"
	done

RuinsOfAlphRegirockChamber_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  3,  9, RUINS_OF_ALPH_OUTSIDE, 12
	warp_event  4,  9, RUINS_OF_ALPH_OUTSIDE, 12

	def_coord_events

	def_bg_events

	def_object_events
	object_event  3,  3, SPRITE_REGIROCK, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, RuinsOfAlphRegirockChamberRegirock, EVENT_RUINS_OF_ALPH_REGIROCK
