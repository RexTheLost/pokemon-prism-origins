Route10North_MapScripts:
	def_scene_scripts

	def_callbacks

PowerPlantSign:
	jumptext PowerPlantSignText

Route10PokecenterSign:
	jumpstd PokecenterSignScript

PowerPlantSignText:
	text "KANTO POWER PLANT"
	done

Route10NorthZapdosGalar:
; hack: a Galarian bird, after the Elite Four (engine/events/gen3_legendaries.asm)
	faceplayer
	opentext
	writetext Route10NorthZapdosGalarText
	cry ZAPDOS_GALAR
	pause 15
	closetext
	loadvar VAR_BATTLETYPE, BATTLETYPE_FORCEITEM
	loadwildmon ZAPDOS_GALAR, 60
	startbattle
	disappear LAST_TALKED
	reloadmapafterbattle
	end

Route10NorthZapdosGalarText:
	text "Gyaoo!"
	done





QuestFind113:
	setval FIND_113
	jumpstd QuestFindScript

QuestFind115:
	setval FIND_115
	jumpstd QuestFindScript

Route10North_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 11,  1, ROUTE_10_POKECENTER_1F, 1
	warp_event  3,  9, POWER_PLANT, 1

	def_coord_events

	def_bg_events
	bg_event 15, 10, BGEVENT_READ, QuestFind115 ; quest
	bg_event  2,  1, BGEVENT_READ, QuestFind113 ; quest
	bg_event  2, 10, BGEVENT_READ, PowerPlantSign ; hack: left of the door (the bench is on the right)
	bg_event 12,  1, BGEVENT_READ, Route10PokecenterSign

	def_object_events
	object_event  7,  3, SPRITE_MOLTRES, SPRITEMOVEDATA_POKEMON, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, Route10NorthZapdosGalar, EVENT_ROUTE_10_NORTH_ZAPDOS_GALAR ; hack
