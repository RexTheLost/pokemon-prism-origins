SECTION "Evolutions and Attacks 3", ROMX ; hack

EvosAttacksPointers3::
	dw TreeckoEvosAttacks
	dw GrovyleEvosAttacks
	dw SceptileEvosAttacks
	dw TorchicEvosAttacks
	dw CombuskenEvosAttacks
	dw BlazikenEvosAttacks
	dw MudkipEvosAttacks
	dw MarshtompEvosAttacks
	dw SwampertEvosAttacks
	dw PoochyenaEvosAttacks
	dw MightyenaEvosAttacks
	dw ZigzagoonEvosAttacks
	dw LinooneEvosAttacks
	dw WurmpleEvosAttacks
	dw SilcoonEvosAttacks
	dw BeautiflyEvosAttacks
	dw CascoonEvosAttacks
	dw DustoxEvosAttacks
	dw LotadEvosAttacks
	dw LombreEvosAttacks
	dw LudicoloEvosAttacks
	dw SeedotEvosAttacks
	dw NuzleafEvosAttacks
	dw ShiftryEvosAttacks
	dw TaillowEvosAttacks
	dw SwellowEvosAttacks
	dw WingullEvosAttacks
	dw PelipperEvosAttacks
	dw RaltsEvosAttacks
	dw KirliaEvosAttacks
	dw GardevoirEvosAttacks
	dw SurskitEvosAttacks
	dw MasquerainEvosAttacks
	dw ShroomishEvosAttacks
	dw BreloomEvosAttacks
	dw SlakothEvosAttacks
	dw VigorothEvosAttacks
	dw SlakingEvosAttacks
	dw NincadaEvosAttacks
	dw NinjaskEvosAttacks
	dw ShedinjaEvosAttacks
	dw WhismurEvosAttacks
	dw LoudredEvosAttacks
	dw ExploudEvosAttacks
	dw MakuhitaEvosAttacks
	dw HariyamaEvosAttacks
	dw AzurillEvosAttacks
	dw NosepassEvosAttacks
	dw SkittyEvosAttacks
	dw DelcattyEvosAttacks
	dw SableyeEvosAttacks
	dw MawileEvosAttacks
	dw AronEvosAttacks
	dw LaironEvosAttacks
	dw AggronEvosAttacks
	dw MedititeEvosAttacks
	dw MedichamEvosAttacks
	dw ElectrikeEvosAttacks
	dw ManectricEvosAttacks
	dw PlusleEvosAttacks
	dw MinunEvosAttacks
	dw VolbeatEvosAttacks
	dw IllumiseEvosAttacks
	dw RoseliaEvosAttacks
	dw GulpinEvosAttacks
	dw SwalotEvosAttacks
	dw CarvanhaEvosAttacks
	dw SharpedoEvosAttacks
	dw WailmerEvosAttacks
	dw WailordEvosAttacks
	dw NumelEvosAttacks
	dw CameruptEvosAttacks
	dw TorkoalEvosAttacks
	dw SpoinkEvosAttacks
	dw GrumpigEvosAttacks
	dw SpindaEvosAttacks
	dw TrapinchEvosAttacks
	dw VibravaEvosAttacks
	dw FlygonEvosAttacks
	dw CacneaEvosAttacks
	dw CacturneEvosAttacks
	dw SwabluEvosAttacks
	dw AltariaEvosAttacks
	dw ZangooseEvosAttacks
	dw SeviperEvosAttacks
	dw LunatoneEvosAttacks
	dw SolrockEvosAttacks
	dw BarboachEvosAttacks
	dw WhiscashEvosAttacks
	dw CorphishEvosAttacks
	dw CrawdauntEvosAttacks
	dw BaltoyEvosAttacks
	dw ClaydolEvosAttacks
	dw LileepEvosAttacks
	dw CradilyEvosAttacks
	dw AnorithEvosAttacks
	dw ArmaldoEvosAttacks
	dw FeebasEvosAttacks
	dw MiloticEvosAttacks
	dw CastformEvosAttacks
	dw KecleonEvosAttacks
	dw ShuppetEvosAttacks
	dw BanetteEvosAttacks
	dw DuskullEvosAttacks
	dw DusclopsEvosAttacks
	dw TropiusEvosAttacks
	dw ChimechoEvosAttacks
	dw AbsolEvosAttacks
	dw WynautEvosAttacks
	dw SnoruntEvosAttacks
	dw GlalieEvosAttacks
	dw SphealEvosAttacks
	dw SealeoEvosAttacks
	dw WalreinEvosAttacks
	dw ClamperlEvosAttacks
	dw HuntailEvosAttacks
	dw GorebyssEvosAttacks
	dw RelicanthEvosAttacks
	dw LuvdiscEvosAttacks
	dw BagonEvosAttacks
	dw ShelgonEvosAttacks
	dw SalamenceEvosAttacks
	dw BeldumEvosAttacks
	dw MetangEvosAttacks
	dw MetagrossEvosAttacks
	dw RegirockEvosAttacks
	dw RegiceEvosAttacks
	dw RegisteelEvosAttacks
	dw LatiasEvosAttacks
	dw LatiosEvosAttacks
	dw KyogreEvosAttacks
	dw GroudonEvosAttacks
	dw RayquazaEvosAttacks
	dw JirachiEvosAttacks
	dw DeoxysEvosAttacks
.IndirectEnd::

TreeckoEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, GROVYLE
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, LEER
	dbw 3, LEAFAGE
	dbw 6, QUICK_ATTACK
	dbw 9, MEGA_DRAIN
	dbw 12, DETECT
	dbw 15, QUICK_GUARD
	dbw 18, ASSURANCE
	dbw 21, GIGA_DRAIN
	dbw 24, SLAM
	dbw 27, DOUBLE_TEAM
	dbw 30, ENERGY_BALL
	dbw 33, SCREECH
	dbw 36, ENDEAVOR
	dbw 39, LEAF_STORM
	db 0 ; no more level-up moves

GrovyleEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, SCEPTILE
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, LEER
	dbw 1, QUICK_ATTACK
	dbw 1, LEAFAGE
	dbw 9, MEGA_DRAIN
	dbw 12, DETECT
	dbw 15, QUICK_GUARD
	dbw 20, ASSURANCE
	dbw 25, GIGA_DRAIN
	dbw 30, SLAM
	dbw 35, DOUBLE_TEAM
	dbw 40, LEAF_BLADE
	dbw 45, SCREECH
	dbw 50, ENDEAVOR
	dbw 55, LEAF_STORM
	db 0 ; no more level-up moves

SceptileEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, LEER
	dbw 1, QUICK_ATTACK
	dbw 1, LEAFAGE
	dbw 5, MEGA_DRAIN
	dbw 12, DETECT
	dbw 15, QUICK_GUARD
	dbw 20, ASSURANCE
	dbw 25, GIGA_DRAIN
	dbw 30, SLAM
	dbw 35, DOUBLE_TEAM
	dbw 42, SCREECH
	dbw 49, ENDEAVOR
	dbw 56, LEAF_STORM
	dbw EVOLUTION_MOVE, LEAF_BLADE
	db 0 ; no more level-up moves

TorchicEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, COMBUSKEN
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 3, EMBER
	dbw 6, QUICK_ATTACK
	dbw 9, FLAME_CHARGE
	dbw 12, DETECT
	dbw 15, SAND_ATTACK
	dbw 18, AERIAL_ACE
	dbw 21, SLASH
	dbw 24, BOUNCE
	dbw 27, FOCUS_ENERGY
	dbw 30, FLAMETHROWER
	dbw 33, FEATHER_DANCE
	dbw 36, REVERSAL
	dbw 39, FLARE_BLITZ
	db 0 ; no more level-up moves

CombuskenEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, BLAZIKEN
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 1, EMBER
	dbw 1, QUICK_ATTACK
	dbw 9, FLAME_CHARGE
	dbw 12, DETECT
	dbw 15, SAND_ATTACK
	dbw 20, AERIAL_ACE
	dbw 25, SLASH
	dbw 30, BOUNCE
	dbw 35, FOCUS_ENERGY
	dbw 40, BLAZE_KICK
	dbw 45, BULK_UP
	dbw 50, REVERSAL
	dbw 55, FLARE_BLITZ
	dbw EVOLUTION_MOVE, DOUBLE_KICK
	db 0 ; no more level-up moves

BlazikenEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, DOUBLE_KICK
	dbw 1, GROWL
	dbw 1, QUICK_ATTACK
	dbw 9, FLAME_CHARGE
	dbw 12, DETECT
	dbw 15, SAND_ATTACK
	dbw 20, AERIAL_ACE
	dbw 25, SLASH
	dbw 30, BOUNCE
	dbw 35, FOCUS_ENERGY
	dbw 42, BULK_UP
	dbw 49, REVERSAL
	dbw 56, FLARE_BLITZ
	dbw 63, BRAVE_BIRD
	dbw EVOLUTION_MOVE, BLAZE_KICK
	db 0 ; no more level-up moves

MudkipEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, MARSHTOMP
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, GROWL
	dbw 3, WATER_GUN
	dbw 6, ROCK_SMASH
	dbw 9, ROCK_THROW
	dbw 12, PROTECT
	dbw 15, SUPERSONIC
	dbw 18, WATER_PULSE
	dbw 21, ROCK_SLIDE
	dbw 24, TAKE_DOWN
	dbw 27, AMNESIA
	dbw 30, SURF
	dbw 33, SCREECH
	dbw 36, ENDEAVOR
	dbw 39, HYDRO_PUMP
	db 0 ; no more level-up moves

MarshtompEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, SWAMPERT
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 9, ROCK_THROW
	dbw 12, PROTECT
	dbw 15, SUPERSONIC
	dbw 20, WATER_PULSE
	dbw 25, ROCK_SLIDE
	dbw 30, TAKE_DOWN
	dbw 35, AMNESIA
	dbw 40, MUDDY_WATER
	dbw 45, SCREECH
	dbw 50, ENDEAVOR
	dbw 55, HYDRO_PUMP
	dbw EVOLUTION_MOVE, MUD_SHOT
	db 0 ; no more level-up moves

SwampertEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 1, MUD_SHOT
	dbw 9, ROCK_THROW
	dbw 12, PROTECT
	dbw 15, SUPERSONIC
	dbw 20, WATER_PULSE
	dbw 25, ROCK_SLIDE
	dbw 30, TAKE_DOWN
	dbw 35, AMNESIA
	dbw 42, MUDDY_WATER
	dbw 49, SCREECH
	dbw 56, ENDEAVOR
	dbw 63, HYDRO_PUMP
	db 0 ; no more level-up moves

PoochyenaEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, MIGHTYENA
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 4, HOWL
	dbw 7, SAND_ATTACK
	dbw 10, BITE
	dbw 13, LEER
	dbw 16, ROAR
	dbw 19, SWAGGER
	dbw 22, ASSURANCE
	dbw 25, SCARY_FACE
	dbw 28, TAUNT
	dbw 31, CRUNCH
	dbw 34, YAWN
	dbw 36, TAKE_DOWN
	dbw 40, SUCKER_PUNCH
	dbw 44, PLAY_ROUGH
	db 0 ; no more level-up moves

MightyenaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SAND_ATTACK
	dbw 1, TACKLE
	dbw 1, BITE
	dbw 1, THIEF
	dbw 1, CRUNCH
	dbw 1, THUNDER_FANG
	dbw 1, ICE_FANG
	dbw 1, FIRE_FANG
	dbw 13, LEER
	dbw 13, HOWL
	dbw 16, ROAR
	dbw 20, SWAGGER
	dbw 24, ASSURANCE
	dbw 28, SCARY_FACE
	dbw 36, TAUNT
	dbw 44, YAWN
	dbw 48, TAKE_DOWN
	dbw 52, SUCKER_PUNCH
	dbw 56, PLAY_ROUGH
	dbw EVOLUTION_MOVE, SNARL
	db 0 ; no more level-up moves

ZigzagoonEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, LINOONE
	dbbw EVOLVE_LEVEL, 20, LINOONE
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, GROWL
	dbw 3, SAND_ATTACK
	dbw 6, TAIL_WHIP
	dbw 9, COVET
	dbw 12, HEADBUTT
	dbw 15, BABY_DOLL_EYES
	dbw 18, PIN_MISSILE
	dbw 21, REST
	dbw 24, TAKE_DOWN
	dbw 27, FLING
	dbw 30, FLAIL
	dbw 33, BELLY_DRUM
	dbw 36, DOUBLE_EDGE
	db 0 ; no more level-up moves

LinooneEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SAND_ATTACK
	dbw 1, TACKLE
	dbw 1, TAIL_WHIP
	dbw 1, PIN_MISSILE
	dbw 1, GROWL
	dbw 1, SLASH
	dbw 1, SWITCHEROO
	dbw 1, BABY_DOLL_EYES
	dbw 9, COVET
	dbw 12, HEADBUTT
	dbw 15, HONE_CLAWS
	dbw 18, FURY_SWIPES
	dbw 23, REST
	dbw 28, TAKE_DOWN
	dbw 33, FLING
	dbw 38, FLAIL
	dbw 43, BELLY_DRUM
	dbw 48, DOUBLE_EDGE
	dbw EVOLUTION_MOVE, SLASH
	db 0 ; no more level-up moves

WurmpleEvosAttacks:
	dbbbw EVOLVE_PERSONALITY, 7, 0, SILCOON
	dbbbw EVOLVE_PERSONALITY, 7, 1, CASCOON
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, STRING_SHOT
	dbw 5, POISON_STING
	dbw 15, BUG_BITE
	db 0 ; no more level-up moves

SilcoonEvosAttacks:
	dbbw EVOLVE_LEVEL, 10, BEAUTIFLY
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw EVOLUTION_MOVE, HARDEN
	db 0 ; no more level-up moves

BeautiflyEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GUST
	dbw 1, TACKLE
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 1, HARDEN
	dbw 1, BUG_BITE
	dbw 12, ABSORB
	dbw 15, STUN_SPORE
	dbw 17, MORNING_SUN
	dbw 20, AIR_CUTTER
	dbw 22, MEGA_DRAIN
	dbw 25, LEECH_LIFE
	dbw 27, ATTRACT
	dbw 30, WHIRLWIND
	dbw 32, GIGA_DRAIN
	dbw 35, BUG_BUZZ
	dbw 37, PROTECT
	dbw 40, QUIVER_DANCE
	dbw EVOLUTION_MOVE, GUST
	db 0 ; no more level-up moves

CascoonEvosAttacks:
	dbbw EVOLVE_LEVEL, 10, DUSTOX
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw EVOLUTION_MOVE, HARDEN
	db 0 ; no more level-up moves

DustoxEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GUST
	dbw 1, TACKLE
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 1, HARDEN
	dbw 1, BUG_BITE
	dbw 12, CONFUSION
	dbw 15, POISONPOWDER
	dbw 17, MOONLIGHT
	dbw 20, VENOSHOCK
	dbw 22, PSYBEAM
	dbw 25, LEECH_LIFE
	dbw 27, LIGHT_SCREEN
	dbw 30, WHIRLWIND
	dbw 32, TOXIC
	dbw 35, BUG_BUZZ
	dbw 37, PROTECT
	dbw 40, QUIVER_DANCE
	dbw EVOLUTION_MOVE, GUST
	db 0 ; no more level-up moves

LotadEvosAttacks:
	dbbw EVOLVE_LEVEL, 14, LOMBRE
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, ASTONISH
	dbw 3, ABSORB
	dbw 6, WATER_GUN
	dbw 9, MIST
	dbw 12, MEGA_DRAIN
	dbw 16, FLAIL
	dbw 20, BUBBLEBEAM
	dbw 24, LEECH_SEED
	dbw 28, GIGA_DRAIN
	dbw 33, RAIN_DANCE
	dbw 38, ZEN_HEADBUTT
	dbw 43, ENERGY_BALL
	db 0 ; no more level-up moves

LombreEvosAttacks:
	dbbw EVOLVE_ITEM, WATER_STONE, LUDICOLO
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 1, ABSORB
	dbw 1, FLAIL
	dbw 1, FAKE_OUT
	dbw 1, KNOCK_OFF
	dbw 1, TEETER_DANCE
	dbw 1, ASTONISH
	dbw 9, MIST
	dbw 12, MEGA_DRAIN
	dbw 18, FURY_SWIPES
	dbw 24, BUBBLEBEAM
	dbw 30, LEECH_SEED
	dbw 36, GIGA_DRAIN
	dbw 50, ZEN_HEADBUTT
	dbw 57, ENERGY_BALL
	dbw 64, HYDRO_PUMP
	db 0 ; no more level-up moves

LudicoloEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BUBBLEBEAM
	dbw 1, RAIN_DANCE
	dbw 1, FAKE_OUT
	db 0 ; no more level-up moves

SeedotEvosAttacks:
	dbbw EVOLVE_LEVEL, 14, NUZLEAF
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, HARDEN
	dbw 3, ABSORB
	dbw 6, ASTONISH
	dbw 9, GROWTH
	dbw 12, ROLLOUT
	dbw 15, MEGA_DRAIN
	dbw 18, PAYBACK
	dbw 21, HEADBUTT
	dbw 24, SUNNY_DAY
	dbw 27, SYNTHESIS
	dbw 30, SUCKER_PUNCH
	dbw 33, EXPLOSION
	db 0 ; no more level-up moves

NuzleafEvosAttacks:
	dbbw EVOLVE_ITEM, LEAF_STONE, SHIFTRY
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, ABSORB
	dbw 1, HARDEN
	dbw 1, EXPLOSION
	dbw 1, SWAGGER
	dbw 1, FAKE_OUT
	dbw 1, TORMENT
	dbw 1, ASTONISH
	dbw 1, AIR_CUTTER
	dbw 9, GROWTH
	dbw 12, ROLLOUT
	dbw 18, MEGA_DRAIN
	dbw 24, PAYBACK
	dbw 30, SYNTHESIS
	dbw 36, SUNNY_DAY
	dbw 43, EXTRASENSORY
	dbw 50, SUCKER_PUNCH
	dbw 57, LEAF_BLADE
	dbw EVOLUTION_MOVE, RAZOR_LEAF
	db 0 ; no more level-up moves

ShiftryEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SUNNY_DAY
	dbw 1, AIR_CUTTER
	dbw 1, PAYBACK
	dbw 1, HURRICANE
	dbw EVOLUTION_MOVE, LEAF_BLADE
	db 0 ; no more level-up moves

TaillowEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, SWELLOW
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, PECK
	dbw 5, FOCUS_ENERGY
	dbw 9, QUICK_ATTACK
	dbw 13, WING_ATTACK
	dbw 17, DOUBLE_TEAM
	dbw 21, AERIAL_ACE
	dbw 25, QUICK_GUARD
	dbw 29, AGILITY
	dbw 33, AIR_SLASH
	dbw 37, ENDEAVOR
	dbw 41, BRAVE_BIRD
	dbw 45, REVERSAL
	db 0 ; no more level-up moves

SwellowEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, PECK
	dbw 1, QUICK_ATTACK
	dbw 1, FOCUS_ENERGY
	dbw 1, PLUCK
	dbw 1, AIR_SLASH
	dbw 1, BRAVE_BIRD
	dbw 5, FOCUS_ENERGY
	dbw 9, QUICK_ATTACK
	dbw 13, WING_ATTACK
	dbw 17, DOUBLE_TEAM
	dbw 21, AERIAL_ACE
	dbw 27, QUICK_GUARD
	dbw 33, AGILITY
	dbw 39, AIR_SLASH
	dbw 45, ENDEAVOR
	dbw 51, BRAVE_BIRD
	dbw 57, REVERSAL
	db 0 ; no more level-up moves

WingullEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, PELIPPER
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 5, QUICK_ATTACK
	dbw 10, SUPERSONIC
	dbw 15, WING_ATTACK
	dbw 20, WATER_PULSE
	dbw 26, AGILITY
	dbw 30, AIR_SLASH
	dbw 35, MIST
	dbw 40, ROOST
	dbw 45, HURRICANE
	db 0 ; no more level-up moves

PelipperEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, SUPERSONIC
	dbw 1, WATER_GUN
	dbw 1, AGILITY
	dbw 1, QUICK_ATTACK
	dbw 1, PROTECT
	dbw 1, TAILWIND
	dbw 1, AIR_SLASH
	dbw 1, SOAK
	dbw 15, WING_ATTACK
	dbw 20, WATER_PULSE
	dbw 28, STOCKPILE
	dbw 28, SPIT_UP
	dbw 28, SWALLOW
	dbw 34, FLING
	dbw 41, MIST
	dbw 48, ROOST
	dbw 55, HURRICANE
	dbw 62, HYDRO_PUMP
	db 0 ; no more level-up moves

RaltsEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, KIRLIA
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, DISARMING_VOICE
	dbw 3, DOUBLE_TEAM
	dbw 6, CONFUSION
	dbw 9, HYPNOSIS
	dbw 12, DRAINING_KISS
	dbw 15, TELEPORT
	dbw 18, PSYBEAM
	dbw 21, LIFE_DEW
	dbw 24, CHARM
	dbw 27, CALM_MIND
	dbw 30, PSYCHIC_M
	dbw 33, HEAL_PULSE
	dbw 36, DREAM_EATER
	dbw 39, FUTURE_SIGHT
	db 0 ; no more level-up moves

KirliaEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, GARDEVOIR
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, CONFUSION
	dbw 1, DOUBLE_TEAM
	dbw 1, DISARMING_VOICE
	dbw 9, HYPNOSIS
	dbw 12, DRAINING_KISS
	dbw 15, TELEPORT
	dbw 18, PSYBEAM
	dbw 23, LIFE_DEW
	dbw 28, CHARM
	dbw 33, CALM_MIND
	dbw 38, PSYCHIC_M
	dbw 43, HEAL_PULSE
	dbw 48, DREAM_EATER
	dbw 53, FUTURE_SIGHT
	db 0 ; no more level-up moves

GardevoirEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, CONFUSION
	dbw 1, DOUBLE_TEAM
	dbw 1, CHARM
	dbw 1, HEALING_WISH
	dbw 1, HEAL_PULSE
	dbw 1, DISARMING_VOICE
	dbw 1, MISTY_TERRAIN
	dbw 1, MYSTICAL_FIRE
	dbw 9, HYPNOSIS
	dbw 12, DRAINING_KISS
	dbw 15, TELEPORT
	dbw 18, PSYBEAM
	dbw 23, LIFE_DEW
	dbw 28, WISH
	dbw 35, CALM_MIND
	dbw 42, PSYCHIC_M
	dbw 49, MOONBLAST
	dbw 56, DREAM_EATER
	dbw 63, FUTURE_SIGHT
	dbw EVOLUTION_MOVE, DAZZLING_GLEAM
	db 0 ; no more level-up moves

SurskitEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, MASQUERAIN
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 6, QUICK_ATTACK
	dbw 9, SWEET_SCENT
	dbw 14, SOAK
	dbw 17, BUBBLEBEAM
	dbw 22, AGILITY
	dbw 25, MIST
	dbw 25, HAZE
	dbw 35, BATON_PASS
	dbw 38, STICKY_WEB
	db 0 ; no more level-up moves

MasquerainEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WHIRLWIND
	dbw 1, WATER_GUN
	dbw 1, QUICK_ATTACK
	dbw 1, SWEET_SCENT
	dbw 1, SOAK
	dbw 17, GUST
	dbw 22, SCARY_FACE
	dbw 22, AIR_CUTTER
	dbw 26, STUN_SPORE
	dbw 32, AIR_SLASH
	dbw 38, GIGA_DRAIN
	dbw 44, BUG_BUZZ
	dbw 52, QUIVER_DANCE
	db 0 ; no more level-up moves

ShroomishEvosAttacks:
	dbbw EVOLVE_LEVEL, 23, BRELOOM
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, ABSORB
	dbw 5, STUN_SPORE
	dbw 8, LEECH_SEED
	dbw 12, MEGA_DRAIN
	dbw 15, HEADBUTT
	dbw 19, POISONPOWDER
	dbw 26, GIGA_DRAIN
	dbw 29, GROWTH
	dbw 33, TOXIC
	dbw 36, SEED_BOMB
	dbw 40, SPORE
	db 0 ; no more level-up moves

BreloomEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, ABSORB
	dbw 1, LEECH_SEED
	dbw 1, GROWTH
	dbw 1, POISONPOWDER
	dbw 1, STUN_SPORE
	dbw 1, TOXIC
	dbw 12, MEGA_DRAIN
	dbw 15, HEADBUTT
	dbw 19, FEINT
	dbw 22, COUNTER
	dbw 28, FORCE_PALM
	dbw 33, WORRY_SEED
	dbw 39, BRICK_BREAK
	dbw 44, SEED_BOMB
	dbw 50, DYNAMICPUNCH
	dbw 55, FOCUS_PUNCH
	dbw EVOLUTION_MOVE, MACH_PUNCH
	db 0 ; no more level-up moves

SlakothEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, VIGOROTH
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, YAWN
	dbw 6, ENCORE
	dbw 9, SLACK_OFF
	dbw 14, HEADBUTT
	dbw 17, AMNESIA
	dbw 22, COVET
	dbw 25, THROAT_CHOP
	dbw 30, COUNTER
	dbw 33, FLAIL
	dbw 38, PLAY_ROUGH
	db 0 ; no more level-up moves

VigorothEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, SLAKING
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, FOCUS_ENERGY
	dbw 1, ENCORE
	dbw 1, UPROAR
	dbw 14, FURY_SWIPES
	dbw 17, ENDURE
	dbw 23, SLASH
	dbw 27, THROAT_CHOP
	dbw 33, COUNTER
	dbw 37, FOCUS_PUNCH
	dbw 43, REVERSAL
	db 0 ; no more level-up moves

SlakingEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, ENCORE
	dbw 1, YAWN
	dbw 1, SLACK_OFF
	dbw 1, SUCKER_PUNCH
	dbw 17, AMNESIA
	dbw 23, COVET
	dbw 27, THROAT_CHOP
	dbw 33, COUNTER
	dbw 39, FLAIL
	dbw 45, FLING
	dbw 52, MEGA_KICK
	dbw 63, HAMMER_ARM
	dbw EVOLUTION_MOVE, SWAGGER
	db 0 ; no more level-up moves

NincadaEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, NINJASK
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SAND_ATTACK
	dbw 5, HARDEN
	dbw 10, FALSE_SWIPE
	dbw 15, MUD_SLAP
	dbw 21, ABSORB
	dbw 25, METAL_CLAW
	dbw 30, FURY_SWIPES
	dbw 35, MIND_READER
	dbw 40, DIG
	db 0 ; no more level-up moves

NinjaskEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SAND_ATTACK
	dbw 1, DIG
	dbw 1, SCREECH
	dbw 1, DOUBLE_TEAM
	dbw 1, HARDEN
	dbw 1, MUD_SLAP
	dbw 1, FALSE_SWIPE
	dbw 1, FURY_CUTTER
	dbw 1, BATON_PASS
	dbw 1, METAL_CLAW
	dbw 1, AERIAL_ACE
	dbw 15, AGILITY
	dbw 23, ABSORB
	dbw 29, BUG_BITE
	dbw 36, FURY_SWIPES
	dbw 43, MIND_READER
	dbw 50, SLASH
	dbw 57, SWORDS_DANCE
	dbw 64, X_SCISSOR
	dbw EVOLUTION_MOVE, SCREECH
	dbw EVOLUTION_MOVE, DOUBLE_TEAM
	dbw EVOLUTION_MOVE, FURY_CUTTER
	db 0 ; no more level-up moves

ShedinjaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SAND_ATTACK
	dbw 1, DIG
	dbw 1, HARDEN
	dbw 1, MUD_SLAP
	dbw 1, FALSE_SWIPE
	dbw 1, METAL_CLAW
	dbw 1, GRUDGE
	dbw 1, SHADOW_CLAW
	dbw 15, CONFUSE_RAY
	dbw 23, ABSORB
	dbw 29, SHADOW_SNEAK
	dbw 36, FURY_SWIPES
	dbw 43, MIND_READER
	dbw 50, SHADOW_BALL
	dbw 57, SPITE
	dbw 64, PHANTOM_FORCE
	db 0 ; no more level-up moves

WhismurEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, LOUDRED
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, ASTONISH
	dbw 5, ECHOED_VOICE
	dbw 10, HOWL
	dbw 15, REST
	dbw 15, SLEEP_TALK
	dbw 21, STOMP
	dbw 25, ROAR
	dbw 30, SUPERSONIC
	dbw 35, UPROAR
	dbw 40, SCREECH
	dbw 45, HYPER_VOICE
	db 0 ; no more level-up moves

LoudredEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, EXPLOUD
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, BITE
	dbw 1, ASTONISH
	dbw 1, HOWL
	dbw 1, ECHOED_VOICE
	dbw 15, REST
	dbw 15, SLEEP_TALK
	dbw 23, STOMP
	dbw 29, ROAR
	dbw 36, SUPERSONIC
	dbw 43, UPROAR
	dbw 50, SCREECH
	dbw 57, HYPER_VOICE
	dbw EVOLUTION_MOVE, BITE
	db 0 ; no more level-up moves

ExploudEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, BITE
	dbw 1, CRUNCH
	dbw 1, ASTONISH
	dbw 1, HOWL
	dbw 1, THUNDER_FANG
	dbw 1, ICE_FANG
	dbw 1, FIRE_FANG
	dbw 1, ECHOED_VOICE
	dbw 15, REST
	dbw 15, SLEEP_TALK
	dbw 23, STOMP
	dbw 29, ROAR
	dbw 36, SUPERSONIC
	dbw 45, UPROAR
	dbw 54, SCREECH
	dbw 63, HYPER_VOICE
	dbw 72, BOOMBURST
	dbw 81, HYPER_BEAM
	dbw EVOLUTION_MOVE, CRUNCH
	db 0 ; no more level-up moves

MakuhitaEvosAttacks:
	dbbw EVOLVE_LEVEL, 24, HARIYAMA
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, FOCUS_ENERGY
	dbw 4, SAND_ATTACK
	dbw 7, ARM_THRUST
	dbw 10, FAKE_OUT
	dbw 13, FORCE_PALM
	dbw 16, WHIRLWIND
	dbw 19, KNOCK_OFF
	dbw 22, BULK_UP
	dbw 25, BELLY_DRUM
	dbw 28, DETECT
	dbw 31, SEISMIC_TOSS
	dbw 34, FOCUS_PUNCH
	dbw 37, ENDURE
	dbw 40, CLOSE_COMBAT
	dbw 43, REVERSAL
	dbw 46, HEAVY_SLAM
	db 0 ; no more level-up moves

HariyamaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SAND_ATTACK
	dbw 1, TACKLE
	dbw 1, FOCUS_ENERGY
	dbw 1, ARM_THRUST
	dbw 1, BRINE
	dbw 10, FAKE_OUT
	dbw 13, FORCE_PALM
	dbw 16, WHIRLWIND
	dbw 19, KNOCK_OFF
	dbw 22, BULK_UP
	dbw 26, BELLY_DRUM
	dbw 30, DETECT
	dbw 34, SEISMIC_TOSS
	dbw 38, FOCUS_PUNCH
	dbw 42, ENDURE
	dbw 46, CLOSE_COMBAT
	dbw 50, REVERSAL
	dbw 54, HEAVY_SLAM
	dbw 60, HEADLONG_RUSH
	db 0 ; no more level-up moves

AzurillEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, MARILL
	db 0 ; no more evolutions
	dbw 1, TAIL_WHIP
	dbw 1, WATER_GUN
	dbw 1, SPLASH
	dbw 3, HELPING_HAND
	dbw 6, BUBBLEBEAM
	dbw 9, CHARM
	dbw 12, SLAM
	dbw 15, BOUNCE
	db 0 ; no more level-up moves

NosepassEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 4, HARDEN
	dbw 7, BLOCK
	dbw 10, ROCK_THROW
	dbw 13, THUNDER_WAVE
	dbw 16, REST
	dbw 19, SPARK
	dbw 22, ROCK_SLIDE
	dbw 25, POWER_GEM
	dbw 28, ROCK_BLAST
	dbw 31, DISCHARGE
	dbw 34, SANDSTORM
	dbw 37, EARTH_POWER
	dbw 40, STONE_EDGE
	dbw 43, ZAP_CANNON
	dbw 43, LOCK_ON
	db 0 ; no more level-up moves

SkittyEvosAttacks:
	dbbw EVOLVE_ITEM, MOON_STONE, DELCATTY
	db 0 ; no more evolutions
	dbw 1, TAIL_WHIP
	dbw 1, GROWL
	dbw 1, FAKE_OUT
	dbw 4, TACKLE
	dbw 7, SING
	dbw 10, ATTRACT
	dbw 13, DISARMING_VOICE
	dbw 16, FURY_SWIPES
	dbw 19, COPYCAT
	dbw 22, PAYBACK
	dbw 25, CHARM
	dbw 31, FACADE
	dbw 34, COVET
	dbw 37, HEAL_BELL
	dbw 40, DOUBLE_EDGE
	dbw 43, BABY_DOLL_EYES
	dbw 46, PLAY_ROUGH
	db 0 ; no more level-up moves

DelcattyEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, DOUBLE_EDGE
	dbw 1, TAIL_WHIP
	dbw 1, GROWL
	dbw 1, SING
	dbw 1, FURY_SWIPES
	dbw 1, CHARM
	dbw 1, ATTRACT
	dbw 1, HEAL_BELL
	dbw 1, FAKE_OUT
	dbw 1, FACADE
	dbw 1, COVET
	dbw 1, PAYBACK
	dbw 1, COPYCAT
	dbw 1, DISARMING_VOICE
	dbw 1, PLAY_ROUGH
	dbw 1, BABY_DOLL_EYES
	db 0 ; no more level-up moves

SableyeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 3, ASTONISH
	dbw 9, SHADOW_SNEAK
	dbw 12, FAKE_OUT
	dbw 15, DISABLE
	dbw 18, DETECT
	dbw 21, NIGHT_SHADE
	dbw 24, FURY_SWIPES
	dbw 27, KNOCK_OFF
	dbw 30, QUASH
	dbw 33, SHADOW_CLAW
	dbw 36, MEAN_LOOK
	dbw 39, POWER_GEM
	dbw 42, ZEN_HEADBUTT
	dbw 45, SHADOW_BALL
	dbw 48, FOUL_PLAY
	db 0 ; no more level-up moves

MawileEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, ASTONISH
	dbw 4, FAIRY_WIND
	dbw 8, BATON_PASS
	dbw 12, BITE
	dbw 16, STOCKPILE
	dbw 16, SPIT_UP
	dbw 16, SWALLOW
	dbw 20, SUCKER_PUNCH
	dbw 24, IRON_DEFENSE
	dbw 28, CRUNCH
	dbw 32, SWEET_SCENT
	dbw 36, IRON_HEAD
	dbw 40, TAUNT
	dbw 44, FAKE_TEARS
	dbw 48, PLAY_ROUGH
	db 0 ; no more level-up moves

AronEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, LAIRON
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, HARDEN
	dbw 4, METAL_CLAW
	dbw 8, ROCK_TOMB
	dbw 12, ROAR
	dbw 16, HEADBUTT
	dbw 20, PROTECT
	dbw 24, ROCK_SLIDE
	dbw 28, IRON_HEAD
	dbw 33, METAL_SOUND
	dbw 36, TAKE_DOWN
	dbw 40, AUTOTOMIZE
	dbw 44, IRON_TAIL
	dbw 48, IRON_DEFENSE
	dbw 52, HEAVY_SLAM
	dbw 56, DOUBLE_EDGE
	dbw 60, METAL_BURST
	db 0 ; no more level-up moves

LaironEvosAttacks:
	dbbw EVOLVE_LEVEL, 42, AGGRON
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, HARDEN
	dbw 1, METAL_CLAW
	dbw 1, ROCK_TOMB
	dbw 12, ROAR
	dbw 16, HEADBUTT
	dbw 20, PROTECT
	dbw 24, ROCK_SLIDE
	dbw 28, IRON_HEAD
	dbw 35, METAL_SOUND
	dbw 40, TAKE_DOWN
	dbw 46, AUTOTOMIZE
	dbw 52, IRON_TAIL
	dbw 58, IRON_DEFENSE
	dbw 64, HEAVY_SLAM
	dbw 70, DOUBLE_EDGE
	dbw 76, METAL_BURST
	db 0 ; no more level-up moves

AggronEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, HARDEN
	dbw 1, METAL_CLAW
	dbw 1, ROCK_TOMB
	dbw 12, ROAR
	dbw 16, HEADBUTT
	dbw 20, PROTECT
	dbw 24, ROCK_SLIDE
	dbw 28, IRON_HEAD
	dbw 35, METAL_SOUND
	dbw 40, TAKE_DOWN
	dbw 48, AUTOTOMIZE
	dbw 56, IRON_TAIL
	dbw 64, IRON_DEFENSE
	dbw 72, HEAVY_SLAM
	dbw 80, DOUBLE_EDGE
	dbw 88, METAL_BURST
	db 0 ; no more level-up moves

MedititeEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, MEDICHAM
	db 0 ; no more evolutions
	dbw 1, CONFUSION
	dbw 1, WORK_UP
	dbw 9, DETECT
	dbw 12, ENDURE
	dbw 15, FEINT
	dbw 17, FORCE_PALM
	dbw 20, PSYBEAM
	dbw 23, CALM_MIND
	dbw 25, ZEN_HEADBUTT
	dbw 28, HI_JUMP_KICK
	dbw 31, PSYCH_UP
	dbw 33, ACUPRESSURE
	dbw 36, POWER_TRICK
	dbw 39, REVERSAL
	dbw 41, RECOVER
	dbw 44, COUNTER
	db 0 ; no more level-up moves

MedichamEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, FIRE_PUNCH
	dbw 1, ICE_PUNCH
	dbw 1, THUNDERPUNCH
	dbw 1, CONFUSION
	dbw 1, DETECT
	dbw 1, WORK_UP
	dbw 12, ENDURE
	dbw 15, FEINT
	dbw 17, FORCE_PALM
	dbw 20, PSYBEAM
	dbw 23, CALM_MIND
	dbw 25, ZEN_HEADBUTT
	dbw 28, HI_JUMP_KICK
	dbw 31, PSYCH_UP
	dbw 33, ACUPRESSURE
	dbw 36, POWER_TRICK
	dbw 47, RECOVER
	dbw 53, COUNTER
	dbw 53, AXE_KICK
	db 0 ; no more level-up moves

ElectrikeEvosAttacks:
	dbbw EVOLVE_LEVEL, 26, MANECTRIC
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, THUNDER_WAVE
	dbw 4, LEER
	dbw 8, HOWL
	dbw 12, QUICK_ATTACK
	dbw 16, SHOCK_WAVE
	dbw 20, BITE
	dbw 24, THUNDER_FANG
	dbw 28, ROAR
	dbw 32, DISCHARGE
	dbw 36, CHARGE
	dbw 40, WILD_CHARGE
	dbw 44, THUNDER
	db 0 ; no more level-up moves

ManectricEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, LEER
	dbw 1, THUNDER_WAVE
	dbw 1, HOWL
	dbw 1, FIRE_FANG
	dbw 12, QUICK_ATTACK
	dbw 16, SHOCK_WAVE
	dbw 20, BITE
	dbw 24, THUNDER_FANG
	dbw 30, ROAR
	dbw 36, DISCHARGE
	dbw 42, CHARGE
	dbw 48, WILD_CHARGE
	dbw 54, THUNDER
	dbw 60, ELECTRIC_TERRAIN
	db 0 ; no more level-up moves

PlusleEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, THUNDER_WAVE
	dbw 1, QUICK_ATTACK
	dbw 1, PLAY_NICE
	dbw 4, HELPING_HAND
	dbw 7, SPARK
	dbw 10, ENCORE
	dbw 13, SWITCHEROO
	dbw 16, SWIFT
	dbw 19, ELECTRO_BALL
	dbw 22, COPYCAT
	dbw 26, CHARGE
	dbw 31, DISCHARGE
	dbw 34, BATON_PASS
	dbw 37, AGILITY
	dbw 40, LAST_RESORT
	dbw 43, THUNDER
	dbw 46, NASTY_PLOT
	dbw 49, ENTRAINMENT
	db 0 ; no more level-up moves

MinunEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, THUNDER_WAVE
	dbw 1, QUICK_ATTACK
	dbw 1, PLAY_NICE
	dbw 4, HELPING_HAND
	dbw 7, SPARK
	dbw 10, ENCORE
	dbw 13, SWITCHEROO
	dbw 16, SWIFT
	dbw 19, ELECTRO_BALL
	dbw 22, COPYCAT
	dbw 26, CHARGE
	dbw 31, DISCHARGE
	dbw 34, BATON_PASS
	dbw 37, AGILITY
	dbw 40, LAST_RESORT
	dbw 43, THUNDER
	dbw 46, NASTY_PLOT
	dbw 49, ENTRAINMENT
	db 0 ; no more level-up moves

VolbeatEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 5, DOUBLE_TEAM
	dbw 8, CONFUSE_RAY
	dbw 12, QUICK_ATTACK
	dbw 15, STRUGGLE_BUG
	dbw 19, MOONLIGHT
	dbw 22, TAIL_GLOW
	dbw 26, PROTECT
	dbw 29, ZEN_HEADBUTT
	dbw 33, HELPING_HAND
	dbw 36, BUG_BUZZ
	dbw 40, PLAY_ROUGH
	dbw 43, DOUBLE_EDGE
	dbw 47, INFESTATION
	db 0 ; no more level-up moves

IllumiseEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, PLAY_NICE
	dbw 5, SWEET_SCENT
	dbw 9, CHARM
	dbw 12, QUICK_ATTACK
	dbw 15, STRUGGLE_BUG
	dbw 19, MOONLIGHT
	dbw 22, WISH
	dbw 26, ENCORE
	dbw 29, FLATTER
	dbw 33, ZEN_HEADBUTT
	dbw 36, HELPING_HAND
	dbw 40, BUG_BUZZ
	dbw 43, PLAY_ROUGH
	dbw 47, INFESTATION
	db 0 ; no more level-up moves

RoseliaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, ABSORB
	dbw 1, GROWTH
	dbw 1, STUN_SPORE
	dbw 1, WORRY_SEED
	dbw 5, MEGA_DRAIN
	dbw 10, LEECH_SEED
	dbw 15, MAGICAL_LEAF
	dbw 20, TOXIC_SPIKES
	dbw 25, SWEET_SCENT
	dbw 30, GIGA_DRAIN
	dbw 35, SYNTHESIS
	dbw 40, TOXIC
	dbw 45, PETAL_BLIZZARD
	dbw 50, AROMATHERAPY
	dbw 55, INGRAIN
	dbw 60, PETAL_DANCE
	dbw EVOLUTION_MOVE, POISON_STING
	db 0 ; no more level-up moves

GulpinEvosAttacks:
	dbbw EVOLVE_LEVEL, 26, SWALOT
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 5, YAWN
	dbw 8, POISON_GAS
	dbw 10, SLUDGE
	dbw 12, AMNESIA
	dbw 17, ACID_SPRAY
	dbw 20, ENCORE
	dbw 25, TOXIC
	dbw 28, STOCKPILE
	dbw 28, SPIT_UP
	dbw 28, SWALLOW
	dbw 33, SLUDGE_BOMB
	dbw 36, GASTRO_ACID
	dbw 41, BELCH
	dbw 44, PAIN_SPLIT
	dbw 49, GUNK_SHOT
	db 0 ; no more level-up moves

SwalotEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POUND
	dbw 1, SLUDGE
	dbw 1, POISON_GAS
	dbw 1, YAWN
	dbw 1, GUNK_SHOT
	dbw 12, AMNESIA
	dbw 17, ACID_SPRAY
	dbw 20, ENCORE
	dbw 25, TOXIC
	dbw 30, STOCKPILE
	dbw 30, SPIT_UP
	dbw 30, SWALLOW
	dbw 37, SLUDGE_BOMB
	dbw 42, GASTRO_ACID
	dbw 49, BELCH
	dbw EVOLUTION_MOVE, BODY_SLAM
	db 0 ; no more level-up moves

CarvanhaEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, SHARPEDO
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, AQUA_JET
	dbw 4, POISON_FANG
	dbw 8, FOCUS_ENERGY
	dbw 12, SCARY_FACE
	dbw 16, BITE
	dbw 20, ICE_FANG
	dbw 24, SCREECH
	dbw 28, SWAGGER
	dbw 32, CRUNCH
	dbw 36, AGILITY
	dbw 40, LIQUIDATION
	dbw 44, TAKE_DOWN
	db 0 ; no more level-up moves

SharpedoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, FOCUS_ENERGY
	dbw 1, SLASH
	dbw 1, POISON_FANG
	dbw 1, NIGHT_SLASH
	dbw 1, AQUA_JET
	dbw 12, SCARY_FACE
	dbw 16, BITE
	dbw 20, ICE_FANG
	dbw 24, SCREECH
	dbw 28, SWAGGER
	dbw 34, CRUNCH
	dbw 40, AGILITY
	dbw 46, LIQUIDATION
	dbw 52, TAKE_DOWN
	dbw EVOLUTION_MOVE, SLASH
	db 0 ; no more level-up moves

WailmerEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, WAILORD
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 3, GROWL
	dbw 6, ASTONISH
	dbw 12, WATER_GUN
	dbw 15, MIST
	dbw 18, WATER_PULSE
	dbw 21, HEAVY_SLAM
	dbw 24, BRINE
	dbw 27, WHIRLPOOL
	dbw 30, DIVE
	dbw 33, BOUNCE
	dbw 36, BODY_SLAM
	dbw 39, REST
	dbw 42, AMNESIA
	dbw 45, HYDRO_PUMP
	dbw 48, WATER_SPOUT
	db 0 ; no more level-up moves

WailordEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 1, SPLASH
	dbw 1, ASTONISH
	dbw 1, SOAK
	dbw 1, NOBLE_ROAR
	dbw 15, MIST
	dbw 18, WATER_PULSE
	dbw 21, HEAVY_SLAM
	dbw 24, BRINE
	dbw 27, WHIRLPOOL
	dbw 30, DIVE
	dbw 33, BOUNCE
	dbw 36, BODY_SLAM
	dbw 39, REST
	dbw 44, AMNESIA
	dbw 49, HYDRO_PUMP
	dbw 54, WATER_SPOUT
	db 0 ; no more level-up moves

NumelEvosAttacks:
	dbbw EVOLVE_LEVEL, 33, CAMERUPT
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, GROWL
	dbw 5, EMBER
	dbw 8, FOCUS_ENERGY
	dbw 12, BULLDOZE
	dbw 15, INCINERATE
	dbw 19, AMNESIA
	dbw 22, LAVA_PLUME
	dbw 26, EARTH_POWER
	dbw 29, CURSE
	dbw 31, TAKE_DOWN
	dbw 40, EARTHQUAKE
	dbw 43, FLAMETHROWER
	dbw 47, DOUBLE_EDGE
	db 0 ; no more level-up moves

CameruptEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, GROWL
	dbw 1, EMBER
	dbw 1, FISSURE
	dbw 1, FOCUS_ENERGY
	dbw 1, ERUPTION
	dbw 12, BULLDOZE
	dbw 15, INCINERATE
	dbw 19, AMNESIA
	dbw 22, LAVA_PLUME
	dbw 26, EARTH_POWER
	dbw 29, CURSE
	dbw 31, TAKE_DOWN
	dbw 39, YAWN
	dbw 46, EARTHQUAKE
	dbw EVOLUTION_MOVE, ROCK_SLIDE
	db 0 ; no more level-up moves

TorkoalEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 1, SMOG
	dbw 4, WITHDRAW
	dbw 8, RAPID_SPIN
	dbw 12, SMOKESCREEN
	dbw 16, CLEAR_SMOG
	dbw 20, FLAME_WHEEL
	dbw 24, PROTECT
	dbw 28, LAVA_PLUME
	dbw 32, BODY_SLAM
	dbw 36, IRON_DEFENSE
	dbw 40, FLAMETHROWER
	dbw 44, CURSE
	dbw 48, HEAT_WAVE
	dbw 52, AMNESIA
	dbw 56, INFERNO
	dbw 60, SHELL_SMASH
	dbw 64, ERUPTION
	db 0 ; no more level-up moves

SpoinkEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, GRUMPIG
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 7, CONFUSION
	dbw 10, GROWL
	dbw 14, PSYBEAM
	dbw 18, PSYCH_UP
	dbw 22, CONFUSE_RAY
	dbw 29, REST
	dbw 29, POWER_GEM
	dbw 33, SNORE
	dbw 38, PSYSHOCK
	dbw 40, PAYBACK
	dbw 44, PSYCHIC_M
	dbw 50, BOUNCE
	db 0 ; no more level-up moves

GrumpigEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, PSYBEAM
	dbw 1, CONFUSION
	dbw 1, SPLASH
	dbw 1, BELCH
	dbw 18, PSYCH_UP
	dbw 22, CONFUSE_RAY
	dbw 26, ZEN_HEADBUTT
	dbw 29, POWER_GEM
	dbw 35, REST
	dbw 35, SNORE
	dbw 42, PSYSHOCK
	dbw 46, PAYBACK
	dbw 52, PSYCHIC_M
	dbw 60, BOUNCE
	dbw EVOLUTION_MOVE, TEETER_DANCE
	db 0 ; no more level-up moves

SpindaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 5, COPYCAT
	dbw 10, TEETER_DANCE
	dbw 14, PSYBEAM
	dbw 19, HYPNOSIS
	dbw 23, BODY_SLAM
	dbw 28, SUCKER_PUNCH
	dbw 32, TEETER_DANCE
	dbw 37, UPROAR
	dbw 41, PSYCH_UP
	dbw 46, DOUBLE_EDGE
	dbw 50, FLAIL
	dbw 55, THRASH
	db 0 ; no more level-up moves

TrapinchEvosAttacks:
	dbbw EVOLVE_LEVEL, 35, VIBRAVA
	db 0 ; no more evolutions
	dbw 1, SAND_ATTACK
	dbw 1, ASTONISH
	dbw 8, BITE
	dbw 12, MUD_SLAP
	dbw 16, SAND_TOMB
	dbw 20, BULLDOZE
	dbw 24, DIG
	dbw 28, CRUNCH
	dbw 32, SANDSTORM
	dbw 36, EARTH_POWER
	dbw 40, EARTHQUAKE
	dbw 44, SUPERPOWER
	dbw 48, FISSURE
	db 0 ; no more level-up moves

VibravaEvosAttacks:
	dbbw EVOLVE_LEVEL, 45, FLYGON
	db 0 ; no more evolutions
	dbw 1, SAND_ATTACK
	dbw 1, BITE
	dbw 1, DIG
	dbw 12, MUD_SLAP
	dbw 16, SAND_TOMB
	dbw 20, DRAGON_TAIL
	dbw 24, SCREECH
	dbw 28, BUG_BUZZ
	dbw 32, SANDSTORM
	dbw 38, EARTH_POWER
	dbw 44, EARTHQUAKE
	dbw 50, UPROAR
	dbw 56, DRAGON_RUSH
	dbw 62, BOOMBURST
	dbw EVOLUTION_MOVE, DRAGONBREATH
	db 0 ; no more level-up moves

FlygonEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SAND_ATTACK
	dbw 1, SUPERSONIC
	dbw 1, DRAGONBREATH
	dbw 1, BULLDOZE
	dbw 12, MUD_SLAP
	dbw 16, SAND_TOMB
	dbw 20, DRAGON_TAIL
	dbw 24, SCREECH
	dbw 28, BUG_BUZZ
	dbw 32, SANDSTORM
	dbw 38, EARTH_POWER
	dbw 44, EARTHQUAKE
	dbw 52, UPROAR
	dbw 60, DRAGON_RUSH
	dbw 68, BOOMBURST
	dbw EVOLUTION_MOVE, DRAGON_CLAW
	db 0 ; no more level-up moves

CacneaEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, CACTURNE
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, LEER
	dbw 4, ABSORB
	dbw 7, GROWTH
	dbw 10, LEECH_SEED
	dbw 13, SAND_ATTACK
	dbw 16, BULLET_SEED
	dbw 19, POWER_TRIP
	dbw 22, INGRAIN
	dbw 26, PAYBACK
	dbw 30, SPIKES
	dbw 34, SUCKER_PUNCH
	dbw 38, PIN_MISSILE
	dbw 42, ENERGY_BALL
	dbw 46, COTTON_SPORE
	dbw 50, SANDSTORM
	dbw 54, DESTINY_BOND
	db 0 ; no more level-up moves

CacturneEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, LEER
	dbw 1, ABSORB
	dbw 1, GROWTH
	dbw 1, DESTINY_BOND
	dbw 10, LEECH_SEED
	dbw 13, SAND_ATTACK
	dbw 16, BULLET_SEED
	dbw 19, POWER_TRIP
	dbw 22, INGRAIN
	dbw 26, PAYBACK
	dbw 30, SPIKES
	dbw 35, SUCKER_PUNCH
	dbw 38, PIN_MISSILE
	dbw 44, ENERGY_BALL
	dbw 49, COTTON_SPORE
	dbw 54, SANDSTORM
	dbw EVOLUTION_MOVE, SPIKY_SHIELD
	db 0 ; no more level-up moves

SwabluEvosAttacks:
	dbbw EVOLVE_LEVEL, 35, ALTARIA
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, PECK
	dbw 4, DISARMING_VOICE
	dbw 8, MIST
	dbw 12, FURY_ATTACK
	dbw 16, ROUND_M
	dbw 20, DRAGONBREATH
	dbw 24, SAFEGUARD
	dbw 28, SING
	dbw 32, COTTON_GUARD
	dbw 36, TAKE_DOWN
	dbw 40, MOONBLAST
	dbw 44, PERISH_SONG
	db 0 ; no more level-up moves

AltariaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, MIST
	dbw 1, PECK
	dbw 1, PLUCK
	dbw 1, DISARMING_VOICE
	dbw 12, FURY_ATTACK
	dbw 16, ROUND_M
	dbw 20, DRAGONBREATH
	dbw 24, SAFEGUARD
	dbw 28, SING
	dbw 32, COTTON_GUARD
	dbw 38, TAKE_DOWN
	dbw 44, MOONBLAST
	dbw 50, PERISH_SONG
	dbw 56, SKY_ATTACK
	dbw EVOLUTION_MOVE, DRAGON_PULSE
	db 0 ; no more level-up moves

ZangooseEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 5, QUICK_ATTACK
	dbw 8, FURY_CUTTER
	dbw 12, METAL_CLAW
	dbw 15, HONE_CLAWS
	dbw 19, SLASH
	dbw 22, POWER_TRIP
	dbw 26, CRUSH_CLAW
	dbw 29, FALSE_SWIPE
	dbw 33, SWITCHEROO
	dbw 36, DETECT
	dbw 40, X_SCISSOR
	dbw 43, TAUNT
	dbw 47, SWORDS_DANCE
	dbw 50, CLOSE_COMBAT
	db 0 ; no more level-up moves

SeviperEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, SWAGGER
	dbw 4, BITE
	dbw 6, LICK
	dbw 9, POISON_TAIL
	dbw 11, FEINT
	dbw 14, SCREECH
	dbw 19, GLARE
	dbw 21, POISON_FANG
	dbw 24, VENOSHOCK
	dbw 29, GASTRO_ACID
	dbw 31, POISON_JAB
	dbw 34, HAZE
	dbw 39, CRUNCH
	dbw 41, BELCH
	dbw 44, COIL
	dbw 46, SLUDGE_BOMB
	db 0 ; no more level-up moves

LunatoneEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, ROCK_THROW
	dbw 1, CONFUSION
	dbw 1, HARDEN
	dbw 1, MOONLIGHT
	dbw 1, MOONBLAST
	dbw 5, HYPNOSIS
	dbw 10, ROCK_POLISH
	dbw 15, ROCK_SLIDE
	dbw 20, PSYSHOCK
	dbw 25, COSMIC_POWER
	dbw 30, PSYCHIC_M
	dbw 35, STONE_EDGE
	dbw 40, FUTURE_SIGHT
	dbw 45, MAGIC_ROOM
	dbw 50, EXPLOSION
	db 0 ; no more level-up moves

SolrockEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, ROCK_THROW
	dbw 1, CONFUSION
	dbw 1, HARDEN
	dbw 1, MORNING_SUN
	dbw 1, FLARE_BLITZ
	dbw 5, HYPNOSIS
	dbw 10, ROCK_POLISH
	dbw 15, ROCK_SLIDE
	dbw 20, ZEN_HEADBUTT
	dbw 25, COSMIC_POWER
	dbw 30, PSYCHIC_M
	dbw 35, STONE_EDGE
	dbw 40, SOLARBEAM
	dbw 45, WONDER_ROOM
	dbw 50, EXPLOSION
	db 0 ; no more level-up moves

BarboachEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, WHISCASH
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, MUD_SLAP
	dbw 6, REST
	dbw 6, SNORE
	dbw 12, WATER_PULSE
	dbw 18, AMNESIA
	dbw 24, AQUA_TAIL
	dbw 31, MUDDY_WATER
	dbw 36, EARTHQUAKE
	dbw 42, FUTURE_SIGHT
	dbw 48, FISSURE
	db 0 ; no more level-up moves

WhiscashEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, REST
	dbw 1, SNORE
	dbw 1, MUD_SLAP
	dbw 1, TICKLE
	dbw 1, ZEN_HEADBUTT
	dbw 1, BELCH
	dbw 12, WATER_PULSE
	dbw 18, AMNESIA
	dbw 24, AQUA_TAIL
	dbw 33, MUDDY_WATER
	dbw 40, EARTHQUAKE
	dbw 48, FUTURE_SIGHT
	dbw 56, FISSURE
	dbw EVOLUTION_MOVE, THRASH
	db 0 ; no more level-up moves

CorphishEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, CRAWDAUNT
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, HARDEN
	dbw 4, LEER
	dbw 8, TAUNT
	dbw 12, BUBBLEBEAM
	dbw 16, KNOCK_OFF
	dbw 20, DOUBLE_HIT
	dbw 24, PROTECT
	dbw 28, NIGHT_SLASH
	dbw 32, RAZOR_SHELL
	dbw 36, SWORDS_DANCE
	dbw 40, CRUNCH
	dbw 44, CRABHAMMER
	dbw 48, ENDEAVOR
	dbw 52, GUILLOTINE
	db 0 ; no more level-up moves

CrawdauntEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, WATER_GUN
	dbw 1, HARDEN
	dbw 1, TAUNT
	dbw 12, BUBBLEBEAM
	dbw 16, KNOCK_OFF
	dbw 20, DOUBLE_HIT
	dbw 24, PROTECT
	dbw 28, NIGHT_SLASH
	dbw 34, RAZOR_SHELL
	dbw 40, SWORDS_DANCE
	dbw 46, CRUNCH
	dbw 52, CRABHAMMER
	dbw 58, ENDEAVOR
	dbw 64, GUILLOTINE
	dbw EVOLUTION_MOVE, SWIFT
	db 0 ; no more level-up moves

BaltoyEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, CLAYDOL
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw 1, MUD_SLAP
	dbw 3, RAPID_SPIN
	dbw 6, CONFUSION
	dbw 9, ROCK_TOMB
	dbw 12, POWER_TRICK
	dbw 15, PSYBEAM
	dbw 18, ANCIENTPOWER
	dbw 21, IMPRISON
	dbw 24, COSMIC_POWER
	dbw 27, EXTRASENSORY
	dbw 30, EARTH_POWER
	dbw 33, SELFDESTRUCT
	dbw 36, GUARD_SPLIT
	dbw 36, POWER_SPLIT
	dbw 39, SANDSTORM
	dbw 42, EXPLOSION
	db 0 ; no more level-up moves

ClaydolEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, HYPER_BEAM
	dbw 1, CONFUSION
	dbw 1, TELEPORT
	dbw 1, HARDEN
	dbw 1, MUD_SLAP
	dbw 1, RAPID_SPIN
	dbw 9, ROCK_TOMB
	dbw 12, POWER_TRICK
	dbw 15, PSYBEAM
	dbw 18, ANCIENTPOWER
	dbw 21, IMPRISON
	dbw 24, COSMIC_POWER
	dbw 27, EXTRASENSORY
	dbw 30, EARTH_POWER
	dbw 33, SELFDESTRUCT
	dbw 38, GUARD_SPLIT
	dbw 38, POWER_SPLIT
	dbw 43, SANDSTORM
	dbw 48, EXPLOSION
	dbw EVOLUTION_MOVE, HYPER_BEAM
	db 0 ; no more level-up moves

LileepEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, CRADILY
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, ASTONISH
	dbw 4, ACID
	dbw 8, CONFUSE_RAY
	dbw 12, INGRAIN
	dbw 16, ANCIENTPOWER
	dbw 20, MEGA_DRAIN
	dbw 24, BRINE
	dbw 28, AMNESIA
	dbw 32, GASTRO_ACID
	dbw 36, GIGA_DRAIN
	dbw 41, STOCKPILE
	dbw 41, SPIT_UP
	dbw 41, SWALLOW
	dbw 44, ENERGY_BALL
	db 0 ; no more level-up moves

CradilyEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, ACID
	dbw 1, LEECH_SEED
	dbw 1, CONFUSE_RAY
	dbw 1, ASTONISH
	dbw 12, INGRAIN
	dbw 16, ANCIENTPOWER
	dbw 20, MEGA_DRAIN
	dbw 24, BRINE
	dbw 28, AMNESIA
	dbw 32, GASTRO_ACID
	dbw 36, GIGA_DRAIN
	dbw 43, STOCKPILE
	dbw 43, SPIT_UP
	dbw 43, SWALLOW
	dbw 48, ENERGY_BALL
	db 0 ; no more level-up moves

AnorithEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, ARMALDO
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw 1, FURY_CUTTER
	dbw 4, WATER_GUN
	dbw 8, SMACK_DOWN
	dbw 12, METAL_CLAW
	dbw 16, ANCIENTPOWER
	dbw 20, BUG_BITE
	dbw 24, BRINE
	dbw 28, SLASH
	dbw 32, CRUSH_CLAW
	dbw 36, ROCK_BLAST
	dbw 41, PROTECT
	dbw 44, X_SCISSOR
	db 0 ; no more level-up moves

ArmaldoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, HARDEN
	dbw 1, FURY_CUTTER
	dbw 1, SMACK_DOWN
	dbw 12, METAL_CLAW
	dbw 16, ANCIENTPOWER
	dbw 20, BUG_BITE
	dbw 24, BRINE
	dbw 28, SLASH
	dbw 32, CRUSH_CLAW
	dbw 36, ROCK_BLAST
	dbw 43, PROTECT
	dbw 48, X_SCISSOR
	db 0 ; no more level-up moves

FeebasEvosAttacks:
	dbbw EVOLVE_TRADE, PRISM_SCALE, MILOTIC
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 15, TACKLE
	dbw 25, FLAIL
	db 0 ; no more level-up moves

MiloticEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, WRAP
	dbw 1, WATER_GUN
	dbw 1, SPLASH
	dbw 1, FLAIL
	dbw 4, DISARMING_VOICE
	dbw 8, TWISTER
	dbw 12, AQUA_RING
	dbw 16, ATTRACT
	dbw 20, LIFE_DEW
	dbw 24, DRAGON_TAIL
	dbw 28, RECOVER
	dbw 32, AQUA_TAIL
	dbw 36, SAFEGUARD
	dbw 40, SURF
	dbw 44, RAIN_DANCE
	dbw 48, COIL
	dbw 52, HYDRO_PUMP
	dbw EVOLUTION_MOVE, WATER_PULSE
	db 0 ; no more level-up moves

CastformEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 10, EMBER
	dbw 10, WATER_GUN
	dbw 10, POWDER_SNOW
	dbw 15, HEADBUTT
	dbw 20, RAIN_DANCE
	dbw 20, SUNNY_DAY
	dbw 20, HAIL
	dbw 25, WEATHER_BALL
	dbw 35, HYDRO_PUMP
	dbw 35, BLIZZARD
	dbw 35, FIRE_BLAST
	dbw 45, HURRICANE
	db 0 ; no more level-up moves

KecleonEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, TAIL_WHIP
	dbw 1, LICK
	dbw 1, THIEF
	dbw 1, ASTONISH
	dbw 4, BIND
	dbw 7, SHADOW_SNEAK
	dbw 10, FEINT
	dbw 13, FURY_SWIPES
	dbw 16, DISABLE
	dbw 18, PSYBEAM
	dbw 21, ANCIENTPOWER
	dbw 25, SLASH
	dbw 30, DETECT
	dbw 33, SHADOW_CLAW
	dbw 38, SCREECH
	dbw 42, SUBSTITUTE
	dbw 46, SUCKER_PUNCH
	dbw 50, FOUL_PLAY
	db 0 ; no more level-up moves

ShuppetEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, BANETTE
	db 0 ; no more evolutions
	dbw 1, ASTONISH
	dbw 4, SCREECH
	dbw 7, NIGHT_SHADE
	dbw 10, SPITE
	dbw 16, WILL_O_WISP
	dbw 19, SHADOW_SNEAK
	dbw 22, HEX
	dbw 26, CURSE
	dbw 30, SHADOW_BALL
	dbw 34, ROLE_PLAY
	dbw 38, SUCKER_PUNCH
	dbw 42, TRICK
	dbw 48, PHANTOM_FORCE
	db 0 ; no more level-up moves

BanetteEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, NIGHT_SHADE
	dbw 1, SCREECH
	dbw 1, SPITE
	dbw 16, WILL_O_WISP
	dbw 19, SHADOW_SNEAK
	dbw 22, HEX
	dbw 26, CURSE
	dbw 30, SHADOW_BALL
	dbw 34, ROLE_PLAY
	dbw 40, SUCKER_PUNCH
	dbw 46, TRICK
	dbw 53, PHANTOM_FORCE
	dbw EVOLUTION_MOVE, KNOCK_OFF
	db 0 ; no more level-up moves

DuskullEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, DUSCLOPS
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, ASTONISH
	dbw 4, DISABLE
	dbw 8, SHADOW_SNEAK
	dbw 12, CONFUSE_RAY
	dbw 16, NIGHT_SHADE
	dbw 20, PAYBACK
	dbw 24, WILL_O_WISP
	dbw 28, MEAN_LOOK
	dbw 32, HEX
	dbw 36, CURSE
	dbw 40, SHADOW_BALL
	dbw 44, FUTURE_SIGHT
	db 0 ; no more level-up moves

DusclopsEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, FIRE_PUNCH
	dbw 1, ICE_PUNCH
	dbw 1, THUNDERPUNCH
	dbw 1, BIND
	dbw 1, LEER
	dbw 1, DISABLE
	dbw 1, ASTONISH
	dbw 1, GRAVITY
	dbw 1, SHADOW_SNEAK
	dbw 12, CONFUSE_RAY
	dbw 16, NIGHT_SHADE
	dbw 20, PAYBACK
	dbw 24, WILL_O_WISP
	dbw 28, MEAN_LOOK
	dbw 32, HEX
	dbw 36, CURSE
	dbw 42, SHADOW_BALL
	dbw 48, FUTURE_SIGHT
	dbw EVOLUTION_MOVE, SHADOW_PUNCH
	db 0 ; no more level-up moves

TropiusEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GUST
	dbw 1, LEER
	dbw 1, GROWTH
	dbw 1, RAZOR_LEAF
	dbw 1, LEAF_STORM
	dbw 6, SWEET_SCENT
	dbw 10, STOMP
	dbw 16, MAGICAL_LEAF
	dbw 21, WHIRLWIND
	dbw 30, WIDE_GUARD
	dbw 36, AIR_SLASH
	dbw 41, BODY_SLAM
	dbw 46, OUTRAGE
	dbw 50, SYNTHESIS
	dbw 56, SOLARBEAM
	db 0 ; no more level-up moves

ChimechoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, GROWL
	dbw 1, CONFUSION
	dbw 1, ASTONISH
	dbw 1, HEALING_WISH
	dbw 13, YAWN
	dbw 16, STORED_POWER
	dbw 19, TAKE_DOWN
	dbw 22, EXTRASENSORY
	dbw 27, HEAL_BELL
	dbw 32, UPROAR
	dbw 37, SAFEGUARD
	dbw 42, DOUBLE_EDGE
	dbw 47, HEAL_PULSE
	db 0 ; no more level-up moves

AbsolEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, QUICK_ATTACK
	dbw 5, DOUBLE_TEAM
	dbw 10, KNOCK_OFF
	dbw 15, DETECT
	dbw 20, TAUNT
	dbw 25, SLASH
	dbw 30, NIGHT_SLASH
	dbw 35, FOCUS_ENERGY
	dbw 40, SUCKER_PUNCH
	dbw 45, SWORDS_DANCE
	dbw 50, FUTURE_SIGHT
	dbw 55, PERISH_SONG
	db 0 ; no more level-up moves

WynautEvosAttacks:
	dbbw EVOLVE_LEVEL, 15, WOBBUFFET
	db 0 ; no more evolutions
	dbw 1, COUNTER
	dbw 1, AMNESIA
	dbw 1, SPLASH
	dbw 1, DESTINY_BOND
	dbw 1, CHARM
	dbw 1, SAFEGUARD
	dbw 1, ENCORE
	dbw 1, MIRROR_COAT
	db 0 ; no more level-up moves

SnoruntEvosAttacks:
	dbbw EVOLVE_LEVEL, 42, GLALIE
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 1, POWDER_SNOW
	dbw 1, ASTONISH
	dbw 5, LEER
	dbw 10, DOUBLE_TEAM
	dbw 15, ICE_SHARD
	dbw 20, PROTECT
	dbw 25, ICY_WIND
	dbw 30, FROST_BREATH
	dbw 35, BITE
	dbw 40, ICE_FANG
	dbw 45, SNOWSCAPE
	dbw 50, WEATHER_BALL
	dbw 55, CRUNCH
	dbw 60, BLIZZARD
	db 0 ; no more level-up moves

GlalieEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 1, LEER
	dbw 1, DOUBLE_TEAM
	dbw 1, POWDER_SNOW
	dbw 1, ASTONISH
	dbw 1, SHEER_COLD
	dbw 15, ICE_SHARD
	dbw 20, PROTECT
	dbw 25, ICY_WIND
	dbw 30, FROST_BREATH
	dbw 35, BITE
	dbw 40, ICE_FANG
	dbw 47, SNOWSCAPE
	dbw 54, WEATHER_BALL
	dbw 61, CRUNCH
	dbw 68, BLIZZARD
	dbw EVOLUTION_MOVE, FREEZE_DRY
	db 0 ; no more level-up moves

SphealEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, SEALEO
	db 0 ; no more evolutions
	dbw 1, DEFENSE_CURL
	dbw 1, ROLLOUT
	dbw 4, GROWL
	dbw 8, WATER_GUN
	dbw 12, POWDER_SNOW
	dbw 16, REST
	dbw 20, SNORE
	dbw 24, BRINE
	dbw 28, AURORA_BEAM
	dbw 33, ENCORE
	dbw 36, BODY_SLAM
	dbw 40, SURF
	dbw 44, BLIZZARD
	dbw 48, HAIL
	dbw 52, SHEER_COLD
	db 0 ; no more level-up moves

SealeoEvosAttacks:
	dbbw EVOLVE_LEVEL, 44, WALREIN
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 1, DEFENSE_CURL
	dbw 1, ROLLOUT
	dbw 1, SWAGGER
	dbw 12, POWDER_SNOW
	dbw 16, REST
	dbw 20, SNORE
	dbw 24, BRINE
	dbw 28, AURORA_BEAM
	dbw 35, ENCORE
	dbw 40, BODY_SLAM
	dbw 46, SURF
	dbw 52, BLIZZARD
	dbw 58, HAIL
	dbw 64, SHEER_COLD
	dbw EVOLUTION_MOVE, SWAGGER
	db 0 ; no more level-up moves

WalreinEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 1, DEFENSE_CURL
	dbw 1, ROLLOUT
	dbw 1, SWAGGER
	dbw 1, CRUNCH
	dbw 1, ICE_FANG
	dbw 12, POWDER_SNOW
	dbw 16, REST
	dbw 20, SNORE
	dbw 24, BRINE
	dbw 28, AURORA_BEAM
	dbw 35, ENCORE
	dbw 40, BODY_SLAM
	dbw 48, SURF
	dbw 56, BLIZZARD
	dbw 64, HAIL
	dbw 72, SHEER_COLD
	db 0 ; no more level-up moves

ClamperlEvosAttacks:
	dbbw EVOLVE_TRADE, DEEP_SEA_TOOTH, HUNTAIL
	dbbw EVOLVE_TRADE, DEEP_SEA_SCALE, GOREBYSS
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, WHIRLPOOL
	dbw 1, IRON_DEFENSE
	dbw 50, SHELL_SMASH
	db 0 ; no more level-up moves

HuntailEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BITE
	dbw 1, WATER_GUN
	dbw 1, WHIRLPOOL
	dbw 1, IRON_DEFENSE
	dbw 1, SHELL_SMASH
	dbw 5, SCREECH
	dbw 9, SCARY_FACE
	dbw 11, RAIN_DANCE
	dbw 14, WATER_PULSE
	dbw 16, ICE_FANG
	dbw 19, BRINE
	dbw 23, SUCKER_PUNCH
	dbw 26, DIVE
	dbw 29, BATON_PASS
	dbw 34, CRUNCH
	dbw 39, AQUA_TAIL
	dbw 45, COIL
	dbw 50, HYDRO_PUMP
	db 0 ; no more level-up moves

GorebyssEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, CONFUSION
	dbw 1, WHIRLPOOL
	dbw 1, IRON_DEFENSE
	dbw 1, SHELL_SMASH
	dbw 5, RAIN_DANCE
	dbw 9, AGILITY
	dbw 11, DRAINING_KISS
	dbw 14, WATER_PULSE
	dbw 16, AMNESIA
	dbw 19, AQUA_RING
	dbw 23, SAFEGUARD
	dbw 26, DIVE
	dbw 29, BATON_PASS
	dbw 34, PSYCHIC_M
	dbw 39, AQUA_TAIL
	dbw 45, COIL
	dbw 50, HYDRO_PUMP
	db 0 ; no more level-up moves

RelicanthEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, HARDEN
	dbw 5, WATER_GUN
	dbw 10, ANCIENTPOWER
	dbw 15, YAWN
	dbw 20, DIVE
	dbw 25, TAKE_DOWN
	dbw 30, AQUA_TAIL
	dbw 35, REST
	dbw 40, FLAIL
	dbw 45, HYDRO_PUMP
	dbw 50, DOUBLE_EDGE
	dbw 55, HEAD_SMASH
	db 0 ; no more level-up moves

LuvdiscEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, CHARM
	dbw 4, WATER_GUN
	dbw 7, AGILITY
	dbw 13, WISH
	dbw 17, WATER_PULSE
	dbw 20, ATTRACT
	dbw 22, DRAINING_KISS
	dbw 26, FLAIL
	dbw 31, SWEET_KISS
	dbw 34, TAKE_DOWN
	dbw 37, BABY_DOLL_EYES
	dbw 40, AQUA_RING
	dbw 42, SOAK
	dbw 46, HYDRO_PUMP
	dbw 49, SAFEGUARD
	db 0 ; no more level-up moves

BagonEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, SHELGON
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, EMBER
	dbw 5, BITE
	dbw 10, DRAGONBREATH
	dbw 15, HEADBUTT
	dbw 20, SCARY_FACE
	dbw 25, CRUNCH
	dbw 31, DRAGON_CLAW
	dbw 35, ZEN_HEADBUTT
	dbw 40, FOCUS_ENERGY
	dbw 45, FLAMETHROWER
	dbw 50, OUTRAGE
	dbw 55, DOUBLE_EDGE
	db 0 ; no more level-up moves

ShelgonEvosAttacks:
	dbbw EVOLVE_LEVEL, 50, SALAMENCE
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, BITE
	dbw 1, EMBER
	dbw 1, DRAGONBREATH
	dbw 15, HEADBUTT
	dbw 20, SCARY_FACE
	dbw 25, CRUNCH
	dbw 33, DRAGON_CLAW
	dbw 39, ZEN_HEADBUTT
	dbw 46, FOCUS_ENERGY
	dbw 53, FLAMETHROWER
	dbw 60, OUTRAGE
	dbw 67, DOUBLE_EDGE
	dbw EVOLUTION_MOVE, PROTECT
	db 0 ; no more level-up moves

SalamenceEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, BITE
	dbw 1, EMBER
	dbw 1, PROTECT
	dbw 1, DRAGONBREATH
	dbw 1, ROOST
	dbw 1, DRAGON_TAIL
	dbw 1, DUAL_WINGBEAT
	dbw 15, HEADBUTT
	dbw 20, SCARY_FACE
	dbw 25, CRUNCH
	dbw 33, DRAGON_CLAW
	dbw 39, ZEN_HEADBUTT
	dbw 46, FOCUS_ENERGY
	dbw 55, FLAMETHROWER
	dbw 73, DOUBLE_EDGE
	dbw EVOLUTION_MOVE, FLY
	db 0 ; no more level-up moves

BeldumEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, METANG
	db 0 ; no more evolutions
	dbw 1, TACKLE
	db 0 ; no more level-up moves

MetangEvosAttacks:
	dbbw EVOLVE_LEVEL, 45, METAGROSS
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, BULLET_PUNCH
	dbw 1, HONE_CLAWS
	dbw 6, ZEN_HEADBUTT
	dbw 12, MAGNET_RISE
	dbw 18, FLASH_CANNON
	dbw 26, TAKE_DOWN
	dbw 34, PSYCHIC_M
	dbw 42, SCARY_FACE
	dbw 50, METEOR_MASH
	dbw 58, IRON_DEFENSE
	dbw 66, AGILITY
	dbw 74, HYPER_BEAM
	dbw EVOLUTION_MOVE, CONFUSION
	dbw EVOLUTION_MOVE, METAL_CLAW
	db 0 ; no more level-up moves

MetagrossEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TACKLE
	dbw 1, CONFUSION
	dbw 1, METAL_CLAW
	dbw 1, BULLET_PUNCH
	dbw 6, ZEN_HEADBUTT
	dbw 12, MAGNET_RISE
	dbw 16, FLASH_CANNON
	dbw 26, TAKE_DOWN
	dbw 34, PSYCHIC_M
	dbw 42, SCARY_FACE
	dbw 52, METEOR_MASH
	dbw 62, IRON_DEFENSE
	dbw 72, AGILITY
	dbw 82, HYPER_BEAM
	dbw EVOLUTION_MOVE, HAMMER_ARM
	db 0 ; no more level-up moves

RegirockEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, ROCK_THROW
	dbw 1, CHARGE_BEAM
	dbw 6, BULLDOZE
	dbw 12, ANCIENTPOWER
	dbw 18, STOMP
	dbw 24, ROCK_SLIDE
	dbw 30, CURSE
	dbw 36, IRON_DEFENSE
	dbw 42, HAMMER_ARM
	dbw 48, STONE_EDGE
	dbw 54, SUPERPOWER
	dbw 60, LOCK_ON
	dbw 66, ZAP_CANNON
	dbw 72, HYPER_BEAM
	dbw 78, EXPLOSION
	db 0 ; no more level-up moves

RegiceEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, ICY_WIND
	dbw 1, CHARGE_BEAM
	dbw 6, BULLDOZE
	dbw 12, ANCIENTPOWER
	dbw 18, STOMP
	dbw 24, ICE_BEAM
	dbw 30, CURSE
	dbw 36, AMNESIA
	dbw 42, HAMMER_ARM
	dbw 48, BLIZZARD
	dbw 54, SUPERPOWER
	dbw 60, LOCK_ON
	dbw 66, ZAP_CANNON
	dbw 72, HYPER_BEAM
	dbw 78, EXPLOSION
	db 0 ; no more level-up moves

RegisteelEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, METAL_CLAW
	dbw 1, CHARGE_BEAM
	dbw 6, BULLDOZE
	dbw 12, ANCIENTPOWER
	dbw 18, STOMP
	dbw 24, FLASH_CANNON
	dbw 24, IRON_HEAD
	dbw 30, CURSE
	dbw 36, AMNESIA
	dbw 36, IRON_DEFENSE
	dbw 42, HAMMER_ARM
	dbw 48, HEAVY_SLAM
	dbw 54, SUPERPOWER
	dbw 60, LOCK_ON
	dbw 66, ZAP_CANNON
	dbw 72, HYPER_BEAM
	dbw 78, EXPLOSION
	db 0 ; no more level-up moves

LatiasEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, CHARM
	dbw 1, STORED_POWER
	dbw 5, HELPING_HAND
	dbw 10, RECOVER
	dbw 15, CONFUSION
	dbw 20, TAILWIND
	dbw 25, DRAGONBREATH
	dbw 30, WISH
	dbw 35, MIST_BALL
	dbw 40, ZEN_HEADBUTT
	dbw 45, DRAGON_PULSE
	dbw 50, HEAL_PULSE
	dbw 55, REFLECT_TYPE
	dbw 60, PSYCHIC_M
	dbw 65, GUARD_SPLIT
	dbw 70, HEALING_WISH
	db 0 ; no more level-up moves

LatiosEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, DRAGON_DANCE
	dbw 1, STORED_POWER
	dbw 5, HELPING_HAND
	dbw 10, RECOVER
	dbw 15, CONFUSION
	dbw 20, TAILWIND
	dbw 25, DRAGONBREATH
	dbw 30, ALLY_SWITCH
	dbw 35, LUSTER_PURGE
	dbw 40, ZEN_HEADBUTT
	dbw 45, DRAGON_PULSE
	dbw 50, HEAL_PULSE
	dbw 55, SIMPLE_BEAM
	dbw 60, PSYCHIC_M
	dbw 65, POWER_SPLIT
	dbw 70, MEMENTO
	db 0 ; no more level-up moves

KyogreEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BODY_SLAM
	dbw 1, SCARY_FACE
	dbw 1, ANCIENTPOWER
	dbw 1, WATER_PULSE
	dbw 1, ORIGIN_PULSE
	dbw 9, AQUA_TAIL
	dbw 18, CALM_MIND
	dbw 27, MUDDY_WATER
	dbw 36, ICE_BEAM
	dbw 45, SHEER_COLD
	dbw 54, AQUA_RING
	dbw 72, HYDRO_PUMP
	dbw 81, DOUBLE_EDGE
	dbw 90, WATER_SPOUT
	db 0 ; no more level-up moves

GroudonEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCARY_FACE
	dbw 1, ANCIENTPOWER
	dbw 1, MUD_SHOT
	dbw 1, LAVA_PLUME
	dbw 1, PRECIPICE_BLADES
	dbw 9, EARTH_POWER
	dbw 18, BULK_UP
	dbw 27, EARTHQUAKE
	dbw 36, HAMMER_ARM
	dbw 45, FISSURE
	dbw 54, REST
	dbw 72, FIRE_BLAST
	dbw 81, SOLARBEAM
	dbw 90, ERUPTION
	db 0 ; no more level-up moves

RayquazaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCARY_FACE
	dbw 1, TWISTER
	dbw 1, ANCIENTPOWER
	dbw 1, AIR_SLASH
	dbw 1, DRAGON_ASCENT
	dbw 9, CRUNCH
	dbw 18, DRAGON_DANCE
	dbw 27, EXTREMESPEED
	dbw 36, DRAGON_PULSE
	dbw 45, HYPER_VOICE
	dbw 54, REST
	dbw 63, FLY
	dbw 72, HURRICANE
	dbw 81, OUTRAGE
	dbw 90, HYPER_BEAM
	db 0 ; no more level-up moves

JirachiEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, CONFUSION
	dbw 1, WISH
	dbw 7, SWIFT
	dbw 21, LIFE_DEW
	dbw 28, ZEN_HEADBUTT
	dbw 35, GRAVITY
	dbw 42, PSYCHIC_M
	dbw 49, METEOR_MASH
	dbw 56, HEALING_WISH
	dbw 63, REST
	dbw 70, FUTURE_SIGHT
	dbw 77, DOUBLE_EDGE
	dbw 84, COSMIC_POWER
	dbw 91, LAST_RESORT
	dbw 98, DOOM_DESIRE
	db 0 ; no more level-up moves

DeoxysEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, LEER
	dbw 7, NIGHT_SHADE
	dbw 13, TELEPORT
	dbw 19, KNOCK_OFF
	dbw 25, PSYSHOCK
	dbw 31, PSYCHIC_M
	dbw 37, GRAVITY
	dbw 43, SKILL_SWAP
	dbw 49, ZEN_HEADBUTT
	dbw 55, COSMIC_POWER
	dbw 61, RECOVER
	dbw 67, PSYCHO_BOOST
	dbw 73, HYPER_BEAM
	db 0 ; no more level-up moves

