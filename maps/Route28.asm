Route28_MapScripts:
	def_scene_scripts

	def_callbacks

Route28Sign:
	jumptext Route28SignText

Route28HiddenRareCandy:
	hiddenitem RARE_CANDY, EVENT_ROUTE_28_HIDDEN_RARE_CANDY

Route28SignText:
	text "ROUTE 28"
	done

; hack: TM balls (tools/hack/sv_tm_balls.py)
Route28TMLowKick:
	tmball LOW_KICK

Route28TMBraveBird:
	tmball BRAVE_BIRD






QuestFind24:
	setval FIND_24
	jumpstd QuestFindScript

QuestFind78:
	setval FIND_78
	jumpstd QuestFindScript

Route28_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  7,  3, ROUTE_28_STEEL_WING_HOUSE, 1
	warp_event 33,  5, VICTORY_ROAD_GATE, 7

	def_coord_events

	def_bg_events
	bg_event 16, 15, BGEVENT_READ, QuestFind78 ; quest
	bg_event 22, 11, BGEVENT_READ, QuestFind24 ; quest
	bg_event 31,  5, BGEVENT_READ, Route28Sign
	bg_event 25,  2, BGEVENT_ITEM, Route28HiddenRareCandy

	def_object_events
	object_event  8, 10, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route28TMLowKick, EVENT_ROUTE_28_TM_LOW_KICK ; sv_tm_balls
	object_event 15,  6, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route28TMBraveBird, EVENT_ROUTE_28_TM_BRAVE_BIRD ; sv_tm_balls
