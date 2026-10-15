; hack: KYOGRE's cave (after the Elite Four)

	object_const_def
	const WHIRLISLANDKYOGRECHAMBER_KYOGRE

WhirlIslandKyogreChamber_MapScripts:
	def_scene_scripts

	def_callbacks

WhirlIslandKyogreChamberKyogre:
	faceplayer
	opentext
	writetext WhirlIslandKyogreChamberKyogreText
	cry KYOGRE
	pause 15
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM
	loadwildmon KYOGRE, 70
	startbattle
	disappear WHIRLISLANDKYOGRECHAMBER_KYOGRE
	reloadmapafterbattle
	end

WhirlIslandKyogreChamberKyogreText:
	text "Gyuuuuun!"
	done

WhirlIslandKyogreChamber_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  9, 13, WHIRL_ISLAND_B2F, 5

	def_coord_events

	def_bg_events

	def_object_events
	object_event  9,  5, SPRITE_LAPRAS, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, WhirlIslandKyogreChamberKyogre, EVENT_WHIRL_ISLAND_KYOGRE
