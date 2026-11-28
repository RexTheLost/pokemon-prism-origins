; Pokémon traded from RBY do not have held items, so GSC usually interprets the
; catch rate as an item. However, if the catch rate appears in this table, the
; item associated with the table entry is used instead.

TimeCapsule_CatchRateItems:
	db DEEP_SEA_TOOTH, LEFTOVERS
	db DEEP_SEA_SCALE, BITTER_BERRY
	db PRISM_SCALE, GOLD_BERRY
	db SEA_INCENSE, BERRY
	db LAX_INCENSE, BERRY
	db FAIRY_FEATHER, BERRY
	db $87, BERRY ; (hack: $87 is now WOODEN_SWORD)
	db OVAL_STONE, BERRY
	db ITEM_C3, BERRY
	db SLEEPING_BAG, BERRY
	db ITEM_FA, BERRY
	db -1,      BERRY
	db 0 ; end
