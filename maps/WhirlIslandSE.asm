WhirlIslandSE_MapScripts:
	def_scene_scripts

	def_callbacks




QuestFind16:
	setval FIND_16
	jumpstd QuestFindScript

QuestFind61:
	setval FIND_61
	jumpstd QuestFindScript

WhirlIslandSE_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  5, 13, ROUTE_41, 4
	warp_event  5,  3, WHIRL_ISLAND_B1F, 6

	def_coord_events

	def_bg_events
	bg_event  5, 16, BGEVENT_READ, QuestFind61 ; quest
	bg_event  5, 10, BGEVENT_READ, QuestFind16 ; quest

	def_object_events
