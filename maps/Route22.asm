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

Route22_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 13,  5, VICTORY_ROAD_GATE, 1

	def_coord_events

	def_bg_events
	bg_event 15,  7, BGEVENT_READ, VictoryRoadEntranceSign

	def_object_events
	object_event 11, 14, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route22TMFlareBlitz, EVENT_ROUTE_22_TM_FLARE_BLITZ ; sv_tm_balls
	object_event 17,  2, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route22TMSolarBlade, EVENT_ROUTE_22_TM_SOLAR_BLADE ; sv_tm_balls
