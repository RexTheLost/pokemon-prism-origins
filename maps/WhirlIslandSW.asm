	object_const_def
	const WHIRLISLANDSW_POKE_BALL

WhirlIslandSW_MapScripts:
	def_scene_scripts

	def_callbacks

WhirlIslandSWUltraBall:
	itemball ULTRA_BALL



QuestFind62:
	setval FIND_62
	jumpstd QuestFindScript

QuestFind65:
	setval FIND_65
	jumpstd QuestFindScript

WhirlIslandSW_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  5,  7, ROUTE_41, 3
	warp_event 17,  3, WHIRL_ISLAND_B1F, 5
	warp_event  3,  3, WHIRL_ISLAND_B1F, 4
	warp_event  3, 15, WHIRL_ISLAND_NW, 3
	warp_event 17, 15, WHIRL_ISLAND_B2F, 4

	def_coord_events

	def_bg_events
	bg_event 16, 12, BGEVENT_READ, QuestFind65 ; quest
	bg_event 12, 10, BGEVENT_READ, QuestFind62 ; quest

	def_object_events
	object_event 15,  2, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, WhirlIslandSWUltraBall, EVENT_WHIRL_ISLAND_SW_ULTRA_BALL
