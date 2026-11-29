Route22_MapScripts:
	def_scene_scripts

	def_callbacks

VictoryRoadEntranceSign:
	jumptext VictoryRoadEntranceSignText

VictoryRoadEntranceSignText:
	text "#MON LEAGUE"

	para "VICTORY ROAD"
	line "ENTRANCE"
	done

; hack: TM balls (tools/hack/sv_tm_balls.py)
Route22TMFlareBlitz:
	tmball FLARE_BLITZ

Route22TMSolarBlade:
	tmball SOLAR_BLADE
















QuestFind25:
	setval FIND_25
	jumpstd QuestFindScript

QuestFind82:
	setval FIND_82
	jumpstd QuestFindScript

QuestFind83:
	setval FIND_83
	jumpstd QuestFindScript

Route22_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 13,  5, VICTORY_ROAD_GATE, 1

	def_coord_events

	def_bg_events
	bg_event 36, 14, BGEVENT_READ, QuestFind83 ; quest
	bg_event 37, 17, BGEVENT_READ, QuestFind82 ; quest
	bg_event 36, 15, BGEVENT_READ, QuestFind25 ; quest
	bg_event 15,  7, BGEVENT_READ, VictoryRoadEntranceSign

	def_object_events
	object_event 30,  2, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route22TMFlareBlitz, EVENT_ROUTE_22_TM_FLARE_BLITZ ; sv_tm_balls
	object_event 12,  8, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route22TMSolarBlade, EVENT_ROUTE_22_TM_SOLAR_BLADE ; sv_tm_balls
