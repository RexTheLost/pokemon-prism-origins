MoveDescriptions::
; entries correspond to move ids (see constants/move_constants.asm)
	indirect_table 2, 1
	indirect_entries FOLLOW_ME - 1, MoveDescriptions1
	indirect_entries NUM_ATTACKS, MoveDescriptions2 ; hack: data/moves/descriptions_2.asm
	indirect_table_end

MoveDescriptions1:
	dw PoundDescription
	dw KarateChopDescription
	dw DoubleslapDescription
	dw CometPunchDescription
	dw MegaPunchDescription
	dw PayDayDescription
	dw FirePunchDescription
	dw IcePunchDescription
	dw ThunderpunchDescription
	dw ScratchDescription
	dw VicegripDescription
	dw GuillotineDescription
	dw RazorWindDescription
	dw SwordsDanceDescription
	dw CutDescription
	dw GustDescription
	dw WingAttackDescription
	dw WhirlwindDescription
	dw FlyDescription
	dw BindDescription
	dw SlamDescription
	dw VineWhipDescription
	dw StompDescription
	dw DoubleKickDescription
	dw MegaKickDescription
	dw JumpKickDescription
	dw RollingKickDescription
	dw SandAttackDescription
	dw HeadbuttDescription
	dw HornAttackDescription
	dw FuryAttackDescription
	dw HornDrillDescription
	dw TackleDescription
	dw BodySlamDescription
	dw WrapDescription
	dw TakeDownDescription
	dw ThrashDescription
	dw DoubleEdgeDescription
	dw TailWhipDescription
	dw PoisonStingDescription
	dw TwineedleDescription
	dw PinMissileDescription
	dw LeerDescription
	dw BiteDescription
	dw GrowlDescription
	dw RoarDescription
	dw SingDescription
	dw SupersonicDescription
	dw SonicboomDescription
	dw DisableDescription
	dw AcidDescription
	dw EmberDescription
	dw FlamethrowerDescription
	dw MistDescription
	dw WaterGunDescription
	dw HydroPumpDescription
	dw SurfDescription
	dw IceBeamDescription
	dw BlizzardDescription
	dw PsybeamDescription
	dw BubblebeamDescription
	dw AuroraBeamDescription
	dw HyperBeamDescription
	dw PeckDescription
	dw DrillPeckDescription
	dw SubmissionDescription
	dw LowKickDescription
	dw CounterDescription
	dw SeismicTossDescription
	dw StrengthDescription
	dw AbsorbDescription
	dw MegaDrainDescription
	dw LeechSeedDescription
	dw GrowthDescription
	dw RazorLeafDescription
	dw SolarbeamDescription
	dw PoisonpowderDescription
	dw StunSporeDescription
	dw SleepPowderDescription
	dw PetalDanceDescription
	dw StringShotDescription
	dw DragonRageDescription
	dw FireSpinDescription
	dw ThundershockDescription
	dw ThunderboltDescription
	dw ThunderWaveDescription
	dw ThunderDescription
	dw RockThrowDescription
	dw EarthquakeDescription
	dw FissureDescription
	dw DigDescription
	dw ToxicDescription
	dw ConfusionDescription
	dw PsychicMDescription
	dw HypnosisDescription
	dw MeditateDescription
	dw AgilityDescription
	dw QuickAttackDescription
	dw RageDescription
	dw TeleportDescription
	dw NightShadeDescription
	dw MimicDescription
	dw ScreechDescription
	dw DoubleTeamDescription
	dw RecoverDescription
	dw HardenDescription
	dw MinimizeDescription
	dw SmokescreenDescription
	dw ConfuseRayDescription
	dw WithdrawDescription
	dw DefenseCurlDescription
	dw BarrierDescription
	dw LightScreenDescription
	dw HazeDescription
	dw ReflectDescription
	dw FocusEnergyDescription
	dw BideDescription
	dw MetronomeDescription
	dw MirrorMoveDescription
	dw SelfdestructDescription
	dw EggBombDescription
	dw LickDescription
	dw SmogDescription
	dw SludgeDescription
	dw BoneClubDescription
	dw FireBlastDescription
	dw WaterfallDescription
	dw ClampDescription
	dw SwiftDescription
	dw SkullBashDescription
	dw SpikeCannonDescription
	dw ConstrictDescription
	dw AmnesiaDescription
	dw KinesisDescription
	dw SoftboiledDescription
	dw HiJumpKickDescription
	dw GlareDescription
	dw DreamEaterDescription
	dw PoisonGasDescription
	dw BarrageDescription
	dw LeechLifeDescription
	dw LovelyKissDescription
	dw SkyAttackDescription
	dw TransformDescription
	dw BubbleDescription
	dw DizzyPunchDescription
	dw SporeDescription
	dw FlashDescription
	dw PsywaveDescription
	dw SplashDescription
	dw AcidArmorDescription
	dw CrabhammerDescription
	dw ExplosionDescription
	dw FurySwipesDescription
	dw BonemerangDescription
	dw RestDescription
	dw RockSlideDescription
	dw HyperFangDescription
	dw SharpenDescription
	dw ConversionDescription
	dw TriAttackDescription
	dw SuperFangDescription
	dw SlashDescription
	dw SubstituteDescription
	dw StruggleDescription
	dw SketchDescription
	dw TripleKickDescription
	dw ThiefDescription
	dw SpiderWebDescription
	dw MindReaderDescription
	dw NightmareDescription
	dw FlameWheelDescription
	dw SnoreDescription
	dw CurseDescription
	dw FlailDescription
	dw Conversion2Description
	dw AeroblastDescription
	dw CottonSporeDescription
	dw ReversalDescription
	dw SpiteDescription
	dw PowderSnowDescription
	dw ProtectDescription
	dw MachPunchDescription
	dw ScaryFaceDescription
	dw FaintAttackDescription
	dw SweetKissDescription
	dw BellyDrumDescription
	dw SludgeBombDescription
	dw MudSlapDescription
	dw OctazookaDescription
	dw SpikesDescription
	dw ZapCannonDescription
	dw ForesightDescription
	dw DestinyBondDescription
	dw PerishSongDescription
	dw IcyWindDescription
	dw DetectDescription
	dw BoneRushDescription
	dw LockOnDescription
	dw OutrageDescription
	dw SandstormDescription
	dw GigaDrainDescription
	dw EndureDescription
	dw CharmDescription
	dw RolloutDescription
	dw FalseSwipeDescription
	dw SwaggerDescription
	dw MilkDrinkDescription
	dw SparkDescription
	dw FuryCutterDescription
	dw SteelWingDescription
	dw MeanLookDescription
	dw AttractDescription
	dw SleepTalkDescription
	dw HealBellDescription
	dw ReturnDescription
	dw PresentDescription
	dw FrustrationDescription
	dw SafeguardDescription
	dw PainSplitDescription
	dw SacredFireDescription
	dw MagnitudeDescription
	dw DynamicpunchDescription
	dw MegahornDescription
	dw DragonbreathDescription
	dw BatonPassDescription
	dw EncoreDescription
	dw PursuitDescription
	dw RapidSpinDescription
	dw SweetScentDescription
	dw IronTailDescription
	dw MetalClawDescription
	dw VitalThrowDescription
	dw MorningSunDescription
	dw SynthesisDescription
	dw MoonlightDescription
	dw HiddenPowerDescription
	dw CrossChopDescription
	dw TwisterDescription
	dw RainDanceDescription
	dw SunnyDayDescription
	dw CrunchDescription
	dw MirrorCoatDescription
	dw PsychUpDescription
	dw ExtremespeedDescription
	dw AncientpowerDescription
	dw ShadowBallDescription
	dw FutureSightDescription
	dw RockSmashDescription
	dw WhirlpoolDescription
	dw BeatUpDescription
	dw FairyWindDescription
	dw DisarmingVoiceDescription
	dw DrainingKissDescription
	dw DazzlingGleamDescription
	dw PlayRoughDescription
	dw MoonblastDescription
; hack: generated moves (tools/hack/new_moves.py)
	dw FakeOutDescription
	dw UproarDescription
	dw StockpileDescription
	dw SpitUpDescription
	dw SwallowDescription
	dw HeatWaveDescription
	dw HailDescription
	dw TormentDescription
	dw FlatterDescription
	dw WillOWispDescription
	dw MementoDescription
	dw FacadeDescription
	dw FocusPunchDescription
	dw ChargeDescription
	dw TauntDescription
	dw HelpingHandDescription
	dw TrickDescription
	dw RolePlayDescription
	dw WishDescription
	dw IngrainDescription
	dw SuperpowerDescription
	dw MagicCoatDescription
	dw RecycleDescription
	dw BrickBreakDescription
	dw YawnDescription
	dw KnockOffDescription
	dw EndeavorDescription
	dw EruptionDescription
	dw SkillSwapDescription
	dw ImprisonDescription
	dw GrudgeDescription
	dw DiveDescription
	dw ArmThrustDescription
	dw TailGlowDescription
	dw LusterPurgeDescription
	dw MistBallDescription
	dw FeatherDanceDescription
	dw TeeterDanceDescription
	dw BlazeKickDescription
	dw SlackOffDescription
	dw HyperVoiceDescription
	dw PoisonFangDescription
	dw CrushClawDescription
	dw MeteorMashDescription
	dw AstonishDescription
	dw WeatherBallDescription
	dw AromatherapyDescription
	dw FakeTearsDescription
	dw AirCutterDescription
	dw RockTombDescription
	dw MetalSoundDescription
	dw TickleDescription
	dw CosmicPowerDescription
	dw WaterSpoutDescription
	dw ShadowPunchDescription
	dw ExtrasensoryDescription
	dw SandTombDescription
	dw SheerColdDescription
	dw MuddyWaterDescription
	dw BulletSeedDescription
	dw AerialAceDescription
	dw IronDefenseDescription
	dw BlockDescription
	dw HowlDescription
	dw DragonClawDescription
	dw BulkUpDescription
	dw BounceDescription
	dw MudShotDescription
	dw PoisonTailDescription
	dw CovetDescription
	dw MagicalLeafDescription
	dw CalmMindDescription
	dw LeafBladeDescription
	dw DragonDanceDescription
	dw RockBlastDescription
	dw ShockWaveDescription
	dw WaterPulseDescription
	dw DoomDesireDescription
	dw PsychoBoostDescription
	dw RoostDescription
	dw GravityDescription
	dw HammerArmDescription
	dw HealingWishDescription
	dw BrineDescription
	dw FeintDescription
	dw PluckDescription
	dw TailwindDescription
	dw AcupressureDescription
	dw MetalBurstDescription
	dw CloseCombatDescription
	dw PaybackDescription
	dw AssuranceDescription
	dw FlingDescription
	dw PsychoShiftDescription
	dw PowerTrickDescription
	dw GastroAcidDescription
	dw CopycatDescription
	dw PowerSwapDescription
	dw GuardSwapDescription
	dw LastResortDescription
	dw WorrySeedDescription
	dw SuckerPunchDescription
	dw ToxicSpikesDescription
	dw AquaRingDescription
	dw MagnetRiseDescription
	dw FlareBlitzDescription
	dw ForcePalmDescription
	dw RockPolishDescription
	dw PoisonJabDescription
	dw NightSlashDescription
	dw AquaTailDescription
	dw SeedBombDescription
	dw AirSlashDescription
	dw XScissorDescription
	dw BugBuzzDescription
	dw DragonPulseDescription
	dw DragonRushDescription
	dw PowerGemDescription
	dw EnergyBallDescription
	dw BraveBirdDescription
	dw EarthPowerDescription
	dw SwitcherooDescription
	dw NastyPlotDescription
	dw BulletPunchDescription
	dw IceShardDescription
	dw ShadowClawDescription
	dw ThunderFangDescription
	dw IceFangDescription
	dw FireFangDescription
	dw ShadowSneakDescription
	dw PsychoCutDescription
	dw ZenHeadbuttDescription
	dw FlashCannonDescription
	dw DefogDescription
	dw DischargeDescription
	dw LavaPlumeDescription
	dw LeafStormDescription
	dw GunkShotDescription
	dw IronHeadDescription
	dw StoneEdgeDescription
	dw BugBiteDescription
	dw ChargeBeamDescription
	dw AquaJetDescription
	dw HeadSmashDescription
	dw DoubleHitDescription
	dw HoneClawsDescription
	dw WideGuardDescription
	dw GuardSplitDescription
	dw PowerSplitDescription
	dw WonderRoomDescription
	dw PsyshockDescription
	dw VenoshockDescription
	dw AutotomizeDescription
	dw MagicRoomDescription
	dw SmackDownDescription
	dw QuiverDanceDescription
	dw HeavySlamDescription
	dw ElectroBallDescription
	dw SoakDescription
	dw FlameChargeDescription
	dw CoilDescription
	dw AcidSprayDescription
	dw FoulPlayDescription
	dw SimpleBeamDescription
	dw EntrainmentDescription
	dw AfterYouDescription
	dw RoundMDescription
	dw EchoedVoiceDescription
	dw ClearSmogDescription
	dw StoredPowerDescription
	dw QuickGuardDescription
	dw AllySwitchDescription
	dw ShellSmashDescription
	dw HealPulseDescription
	dw HexDescription
	dw CircleThrowDescription
	dw IncinerateDescription
	dw QuashDescription
	dw ReflectTypeDescription
	dw FinalGambitDescription
	dw InfernoDescription
	dw StruggleBugDescription
	dw BulldozeDescription
	dw FrostBreathDescription
	dw DragonTailDescription
	dw WorkUpDescription
	dw WildChargeDescription
	dw RazorShellDescription
	dw CottonGuardDescription
	dw HurricaneDescription
	dw SnarlDescription
	dw IcicleCrashDescription
	dw BelchDescription
	dw StickyWebDescription
	dw FellStingerDescription
	dw PhantomForceDescription
	dw NobleRoarDescription
	dw PetalBlizzardDescription
	dw FreezeDryDescription
	dw MistyTerrainDescription
	dw BoomburstDescription
	dw PlayNiceDescription
	dw MysticalFireDescription
	dw SpikyShieldDescription
	dw ElectricTerrainDescription
	dw BabyDollEyesDescription
	dw NuzzleDescription
	dw InfestationDescription
	dw PowerUpPunchDescription
	dw OriginPulseDescription
	dw PrecipiceBladesDescription
	dw DragonAscentDescription
	dw FirstImpressionDescription
	dw LeafageDescription
	dw ThroatChopDescription
	dw LungeDescription
	dw PowerTripDescription
	dw LiquidationDescription
	dw StuffCheeksDescription
	dw LifeDewDescription
	dw DualWingbeatDescription
	dw HeadlongRushDescription
	dw AxeKickDescription
	dw ShedTailDescription
	dw SnowscapeDescription
; hack: end of generated moves
.IndirectEnd::

InvalidMoveDescription:
	db "?@"

PoundDescription:
	db   "Pounds with fore-"
	next "legs or tail.@"

KarateChopDescription:
	db   "Has a high criti-"
	next "cal hit ratio.@"

DoubleslapDescription:
	db   "Repeatedly slaps"
	next "2-5 times.@"

CometPunchDescription:
	db   "Repeatedly punches"
	next "2-5 times.@"

MegaPunchDescription:
	db   "A powerful punch"
	next "thrown very hard.@"

PayDayDescription:
	db   "Throws coins. Gets"
	next "them back later.@"

FirePunchDescription:
	db   "A fiery punch. May"
	next "cause a burn.@"

IcePunchDescription:
	db   "An icy punch. May"
	next "cause freezing.@"

ThunderpunchDescription:
	db   "An electric punch."
	next "It may paralyze.@"

ScratchDescription:
	db   "Scratches with"
	next "sharp claws.@"

VicegripDescription:
	db   "Grips with power-"
	next "ful pincers.@"

GuillotineDescription:
	db   "A one-hit KO,"
	next "pincer attack.@"

RazorWindDescription:
	db   "1st turn: Prepare"
	next "2nd turn: Attack@"

SwordsDanceDescription:
	db   "A dance that in-"
	next "creases ATTACK.@"

CutDescription:
	db   "Cuts using claws,"
	next "scythes, etc.@"

GustDescription:
	db   "Whips up a strong"
	next "gust of wind.@"

WingAttackDescription:
	db   "Strikes the target"
	next "with wings.@"

WhirlwindDescription:
	db   "Blows away the foe"
	next "& ends battle.@"

FlyDescription:
	db   "1st turn: Fly"
	next "2nd turn: Attack@"

BindDescription:
	db   "Binds the target"
	next "for 2-5 turns.@"

SlamDescription:
	db   "Slams the foe with"
	next "a tail, vine, etc.@"

VineWhipDescription:
	db   "Whips the foe with"
	next "slender vines.@"

StompDescription:
	db   "An attack that may"
	next "cause flinching.@"

DoubleKickDescription:
	db   "A double kicking"
	next "attack.@"

MegaKickDescription:
	db   "A powerful kicking"
	next "attack.@"

JumpKickDescription:
	db   "May miss, damaging"
	next "the user.@"

RollingKickDescription:
	db   "A fast, spinning"
	next "kick.@"

SandAttackDescription:
	db   "Reduces accuracy"
	next "by throwing sand.@"

HeadbuttDescription:
	db   "An attack that may"
	next "make foe flinch.@"

HornAttackDescription:
	db   "An attack using a"
	next "horn to jab.@"

FuryAttackDescription:
	db   "Jabs the target"
	next "2-5 times.@"

HornDrillDescription:
	db   "A one-hit KO,"
	next "drill attack.@"

TackleDescription:
	db   "A full-body charge"
	next "attack.@"

BodySlamDescription:
	db   "An attack that may"
	next "cause paralysis.@"

WrapDescription:
	db   "Squeezes the foe"
	next "for 2-5 turns.@"

TakeDownDescription:
	db   "A tackle that also"
	next "hurts the user.@"

ThrashDescription:
	db   "Works 2-3 turns"
	next "and confuses user.@"

DoubleEdgeDescription:
	db   "A tackle that also"
	next "hurts the user.@"

TailWhipDescription:
	db   "Lowers the foe's"
	next "DEFENSE.@"

PoisonStingDescription:
	db   "An attack that may"
	next "poison the target.@"

TwineedleDescription:
	db   "Jabs the foe twice"
	next "using stingers.@"

PinMissileDescription:
	db   "Fires pins that"
	next "strike 2-5 times.@"

LeerDescription:
	db   "Reduces the foe's"
	next "DEFENSE.@"

BiteDescription:
	db   "An attack that may"
	next "cause flinching.@"

GrowlDescription:
	db   "Reduces the foe's"
	next "ATTACK.@"

RoarDescription:
	db   "Scares wild foes"
	next "to end battle.@"

SingDescription:
	db   "May cause the foe"
	next "to fall asleep.@"

SupersonicDescription:
	db   "Sound waves that"
	next "cause confusion.@"

SonicboomDescription:
	db   "Always inflicts"
	next "20HP damage.@"

DisableDescription:
	db   "Disables the foe's"
	next "most recent move.@"

AcidDescription:
	db   "An attack that may"
	next "lower DEFENSE.@"

EmberDescription:
	db   "An attack that may"
	next "inflict a burn.@"

FlamethrowerDescription:
	db   "An attack that may"
	next "inflict a burn.@"

MistDescription:
	db   "Prevents stat"
	next "reduction.@"

WaterGunDescription:
	db   "Squirts water to"
	next "attack.@"

HydroPumpDescription:
	db   "A powerful water-"
	next "type attack.@"

SurfDescription:
	db   "A strong water-"
	next "type attack.@"

IceBeamDescription:
	db   "An attack that may"
	next "freeze the foe.@"

BlizzardDescription:
	db   "An attack that may"
	next "freeze the foe.@"

PsybeamDescription:
	db   "An attack that may"
	next "confuse the foe.@"

BubblebeamDescription:
	db   "An attack that may"
	next "lower SPEED.@"

AuroraBeamDescription:
	db   "An attack that may"
	next "lower ATTACK.@"

HyperBeamDescription:
	db   "1st turn: Attack"
	next "2nd turn: Rest@"

PeckDescription:
	db   "Jabs the foe with"
	next "a beak, etc.@"

DrillPeckDescription:
	db   "A strong, spin-"
	next "ning-peck attack.@"

SubmissionDescription:
	db   "An attack that al-"
	next "so hurts the user.@"

LowKickDescription:
	db   "An attack that may"
	next "cause flinching.@"

CounterDescription:
	db   "Returns a physical"
	next "blow double.@"

SeismicTossDescription:
	db   "The user's level"
	next "equals damage HP.@"

StrengthDescription:
	db   "A powerful physi-"
	next "cal attack.@"

AbsorbDescription:
	db   "Steals 1/2 of the"
	next "damage inflicted.@"

MegaDrainDescription:
	db   "Steals 1/2 of the"
	next "damage inflicted.@"

LeechSeedDescription:
	db   "Steals HP from the"
	next "foe on every turn.@"

GrowthDescription:
	db   "Raises the SPCL."
	next "ATK rating.@"

RazorLeafDescription:
	db   "Has a high criti-"
	next "cal hit ratio.@"

SolarbeamDescription:
	db   "1st turn: Prepare"
	next "2nd turn: Attack@"

PoisonpowderDescription:
	db   "A move that may"
	next "poison the foe.@"

StunSporeDescription:
	db   "A move that may"
	next "paralyze the foe.@"

SleepPowderDescription:
	db   "May cause the foe"
	next "to fall asleep.@"

PetalDanceDescription:
	db   "Works 2-3 turns"
	next "and confuses user.@"

StringShotDescription:
	db   "A move that lowers"
	next "the foe's SPEED.@"

DragonRageDescription:
	db   "Always inflicts"
	next "40HP damage.@"

FireSpinDescription:
	db   "Traps foe in fire"
	next "for 2-5 turns.@"

ThundershockDescription:
	db   "An attack that may"
	next "cause paralysis.@"

ThunderboltDescription:
	db   "An attack that may"
	next "cause paralysis.@"

ThunderWaveDescription:
	db   "A move that may"
	next "cause paralysis.@"

ThunderDescription:
	db   "An attack that may"
	next "cause paralysis.@"

RockThrowDescription:
	db   "Drops rocks on the"
	next "enemy.@"

EarthquakeDescription:
	db   "Tough but useless"
	next "vs. flying foes.@"

FissureDescription:
	db   "A ground-type,"
	next "one-hit KO attack.@"

DigDescription:
	db   "1st turn: Burrow"
	next "2nd turn: Attack@"

ToxicDescription:
	db   "A poison move with"
	next "increasing damage.@"

ConfusionDescription:
	db   "An attack that may"
	next "cause confusion.@"

PsychicMDescription:
	db   "An attack that may"
	next "lower SPCL.DEF.@"

HypnosisDescription:
	db   "May put the foe to"
	next "sleep.@"

MeditateDescription:
	db   "Raises the user's"
	next "ATTACK.@"

AgilityDescription:
	db   "Sharply increases"
	next "the user's SPEED.@"

QuickAttackDescription:
	db   "Lets the user get"
	next "in the first hit.@"

RageDescription:
	db   "Raises ATTACK if"
	next "the user is hit.@"

TeleportDescription:
	db   "A move for fleeing"
	next "from battle.@"

NightShadeDescription:
	db   "The user's level"
	next "equals damage HP.@"

MimicDescription:
	db   "Copies a move used"
	next "by the foe.@"

ScreechDescription:
	db   "Sharply reduces"
	next "the foe's DEFENSE.@"

DoubleTeamDescription:
	db   "Heightens evasive-"
	next "ness.@"

RecoverDescription:
	db   "Restores HP by 1/2"
	next "the max HP.@"

HardenDescription:
	db   "Raises the user's"
	next "DEFENSE.@"

MinimizeDescription:
	db   "Heightens evasive-"
	next "ness.@"

SmokescreenDescription:
	db   "Lowers the foe's"
	next "accuracy.@"

ConfuseRayDescription:
	db   "A move that causes"
	next "confusion.@"

WithdrawDescription:
	db   "Heightens the"
	next "user's DEFENSE.@"

DefenseCurlDescription:
	db   "Heightens the"
	next "user's DEFENSE.@"

BarrierDescription:
	db   "Sharply increases"
	next "user's DEFENSE.@"

LightScreenDescription:
	db   "Ups SPCL.DEF with"
	next "a wall of light.@"

HazeDescription:
	db   "Eliminates all"
	next "stat changes.@"

ReflectDescription:
	db   "Raises DEFENSE"
	next "with a barrier.@"

FocusEnergyDescription:
	db   "Raises the criti-"
	next "cal hit ratio.@"

BideDescription:
	db   "Waits 2-3 turns &"
	next "hits back double.@"

MetronomeDescription:
	db   "Randomly uses any"
	next "#MON move.@"

MirrorMoveDescription:
	db   "Counters with the"
	next "same move.@"

SelfdestructDescription:
	db   "Powerful but makes"
	next "the user faint.@"

EggBombDescription:
	db   "Eggs are hurled at"
	next "the foe.@"

LickDescription:
	db   "An attack that may"
	next "cause paralysis.@"

SmogDescription:
	db   "An attack that may"
	next "poison the foe.@"

SludgeDescription:
	db   "An attack that may"
	next "poison the foe.@"

BoneClubDescription:
	db   "An attack that may"
	next "cause flinching.@"

FireBlastDescription:
	db   "An attack that"
	next "may cause a burn.@"

WaterfallDescription:
	db   "An aquatic charge"
	next "attack.@"

ClampDescription:
	db   "Traps the foe for"
	next "2-5 turns.@"

SwiftDescription:
	db   "An attack that"
	next "never misses.@"

SkullBashDescription:
	db   "1st turn: Prepare"
	next "2nd turn: Attack@"

SpikeCannonDescription:
	db   "Fires spikes to"
	next "hit 2-5 times.@"

ConstrictDescription:
	db   "An attack that may"
	next "lower SPEED.@"

AmnesiaDescription:
	db   "Sharply raises the"
	next "user's SPCL.DEF.@"

KinesisDescription:
	db   "Reduces the foe's"
	next "accuracy.@"

SoftboiledDescription:
	db   "Restores HP by 1/2"
	next "the user's max HP.@"

HiJumpKickDescription:
	db   "May miss and hurt"
	next "the user.@"

GlareDescription:
	db   "A move that may"
	next "cause paralysis.@"

DreamEaterDescription:
	db   "Steals HP from a"
	next "sleeping victim.@"

PoisonGasDescription:
	db   "A move that may"
	next "poison the foe.@"

BarrageDescription:
	db   "Throws orbs to hit"
	next "2-5 times.@"

LeechLifeDescription:
	db   "Steals 1/2 of the"
	next "damage inflicted.@"

LovelyKissDescription:
	db   "May cause the foe"
	next "to fall asleep.@"

SkyAttackDescription:
	db   "1st turn: Prepare"
	next "2nd turn: Attack@"

TransformDescription:
	db   "The user assumes"
	next "the foe's guise.@"

BubbleDescription:
	db   "An attack that may"
	next "reduce SPEED.@"

DizzyPunchDescription:
	db   "An attack that may"
	next "cause confusion.@"

SporeDescription:
	db   "A move that"
	next "induces sleep.@"

FlashDescription:
	db   "Blinds the foe to"
	next "reduce accuracy.@"

PsywaveDescription:
	db   "An attack with"
	next "variable power.@"

SplashDescription:
	db   "Has no effect"
	next "whatsoever.@"

AcidArmorDescription:
	db   "Sharply raises the"
	next "user's DEFENSE.@"

CrabhammerDescription:
	db   "Has a high criti-"
	next "cal hit ratio.@"

ExplosionDescription:
	db   "Very powerful but"
	next "makes user faint.@"

FurySwipesDescription:
	db   "Quickly scratches"
	next "2-5 times.@"

BonemerangDescription:
	db   "An attack that"
	next "strikes twice.@"

RestDescription:
	db   "Sleep for 2 turns"
	next "to fully recover.@"

RockSlideDescription:
	db   "An attack that may"
	next "cause flinching.@"

HyperFangDescription:
	db   "An attack that may"
	next "cause flinching.@"

SharpenDescription:
	db   "A move that raises"
	next "the user's ATTACK.@"

ConversionDescription:
	db   "Change user's type"
	next "to a move's type.@"

TriAttackDescription:
	db   "Fires three kinds"
	next "of beams at once.@"

SuperFangDescription:
	db   "Cuts the foe's HP"
	next "by 1/2.@"

SlashDescription:
	db   "Has a high criti-"
	next "cal hit ratio.@"

SubstituteDescription:
	db   "Makes a decoy with"
	next "1/4 user's max HP.@"

StruggleDescription:
	db   "Used only if all"
	next "PP are exhausted.@"

SketchDescription:
	db   "Copies the foe's"
	next "move permanently.@"

TripleKickDescription:
	db   "Hits three times"
	next "with rising power.@"

ThiefDescription:
	db   "An attack that may"
	next "steal a held item.@"

SpiderWebDescription:
	db   "Prevents fleeing"
	next "or switching.@"

MindReaderDescription:
	db   "Ensures the next"
	next "attack will hit.@"

NightmareDescription:
	db   "A sleeper loses"
	next "1/4 HP every turn.@"

FlameWheelDescription:
	db   "An attack that may"
	next "cause a burn.@"

SnoreDescription:
	db   "An attack useable"
	next "only while asleep.@"

CurseDescription:
	db   "Works differently"
	next "for ghost-types.@"

FlailDescription:
	db   "Stronger if the"
	next "user's HP is low.@"

Conversion2Description:
	db   "The user's type is"
	next "made resistant.@"

AeroblastDescription:
	db   "Has a high criti-"
	next "cal hit ratio.@"

CottonSporeDescription:
	db   "Sharply reduces"
	next "the foe's SPEED.@"

ReversalDescription:
	db   "Stronger if the"
	next "user's HP is low.@"

SpiteDescription:
	db   "Cuts the PP of the"
	next "foe's last move.@"

PowderSnowDescription:
	db   "An attack that may"
	next "cause freezing.@"

ProtectDescription:
	db   "Foils attack that"
	next "turn. It may fail.@"

MachPunchDescription:
	db   "A fast punch that"
	next "lands first.@"

ScaryFaceDescription:
	db   "Sharply reduces"
	next "the foe's SPEED.@"

FaintAttackDescription:
	db   "An attack that"
	next "never misses.@"

SweetKissDescription:
	db   "A move that causes"
	next "confusion.@"

BellyDrumDescription:
	db   "Reduces own HP to"
	next "maximize ATTACK.@"

SludgeBombDescription:
	db   "An attack that may"
	next "poison the foe.@"

MudSlapDescription:
	db   "Reduces the foe's"
	next "accuracy.@"

OctazookaDescription:
	db   "An attack that may"
	next "reduce accuracy.@"

SpikesDescription:
	db   "Hurts foes when"
	next "they switch out.@"

ZapCannonDescription:
	db   "An attack that"
	next "always paralyzes.@"

ForesightDescription:
	db   "Negates accuracy"
	next "reduction moves.@"

DestinyBondDescription:
	db   "The foe faints if"
	next "the user does.@"

PerishSongDescription:
	db   "Both user and foe"
	next "faint in 3 turns.@"

IcyWindDescription:
	db   "An icy attack that"
	next "lowers SPEED.@"

DetectDescription:
	db   "Evades attack that"
	next "turn. It may fail.@"

BoneRushDescription:
	db   "An attack that"
	next "hits 2-5 times.@"

LockOnDescription:
	db   "Ensures the next"
	next "attack will hit.@"

OutrageDescription:
	db   "Works 2-3 turns"
	next "and confuses user.@"

SandstormDescription:
	db   "Inflicts damage"
	next "every turn.@"

GigaDrainDescription:
	db   "Steals 1/2 of the"
	next "damage inflicted.@"

EndureDescription:
	db   "Always leaves at"
	next "least 1HP.@"

CharmDescription:
	db   "Sharply lowers the"
	next "foe's ATTACK.@"

RolloutDescription:
	db   "Attacks 5 turns"
	next "with rising power.@"

FalseSwipeDescription:
	db   "Leaves the foe"
	next "with at least 1HP.@"

SwaggerDescription:
	db   "Causes confusion"
	next "and raises ATTACK.@"

MilkDrinkDescription:
	db   "Restores HP by 1/2"
	next "the max HP.@"

SparkDescription:
	db   "An attack that may"
	next "cause paralysis.@"

FuryCutterDescription:
	db   "Successive hits"
	next "raise power.@"

SteelWingDescription:
	db   "Stiff wings strike"
	next "the foe.@"

MeanLookDescription:
	db   "Prevents fleeing"
	next "or switching.@"

AttractDescription:
	db   "Makes the opposite"
	next "gender infatuated.@"

SleepTalkDescription:
	db   "Randomly attacks"
	next "while asleep.@"

HealBellDescription:
	db   "Eliminates all"
	next "status problems.@"

ReturnDescription:
	db   "An attack that is"
	next "based on loyalty.@"

PresentDescription:
	db   "A bomb that may"
	next "restore HP.@"

FrustrationDescription:
	db   "An attack based on"
	next "lack of loyalty.@"

SafeguardDescription:
	db   "Prevents all"
	next "status problems.@"

PainSplitDescription:
	db   "Adds user & foe's"
	next "HPs. Shares total.@"

SacredFireDescription:
	db   "An attack that may"
	next "inflict a burn.@"

MagnitudeDescription:
	db   "A ground attack"
	next "with random power.@"

DynamicpunchDescription:
	db   "An attack that"
	next "always confuses.@"

MegahornDescription:
	db   "A powerful charge"
	next "attack.@"

DragonbreathDescription:
	db   "A strong breath"
	next "attack.@"

BatonPassDescription:
	db   "Switches while"
	next "keeping effects.@"

EncoreDescription:
	db   "Makes the foe re-"
	next "peat 2-6 times.@"

PursuitDescription:
	db   "Heavily strikes"
	next "switching #MON.@"

RapidSpinDescription:
	db   "A high-speed"
	next "spinning attack.@"

SweetScentDescription:
	db   "Reduces the foe's"
	next "evasiveness.@"

IronTailDescription:
	db   "An attack that may"
	next "reduce DEFENSE.@"

MetalClawDescription:
	db   "An attack that may"
	next "up user's ATTACK.@"

VitalThrowDescription:
	db   "A 2nd-strike move"
	next "that never misses.@"

MorningSunDescription:
	db   "Restores HP"
	next "(varies by time).@"

SynthesisDescription:
	db   "Restores HP"
	next "(varies by time).@"

MoonlightDescription:
	db   "Restores HP"
	next "(varies by time).@"

HiddenPowerDescription:
	db   "The power varies"
	next "with the #MON.@"

CrossChopDescription:
	db   "Has a high criti-"
	next "cal hit ratio.@"

TwisterDescription:
	db   "Whips up a tornado"
	next "to attack.@"

RainDanceDescription:
	db   "Boosts water-type"
	next "moves for 5 turns.@"

SunnyDayDescription:
	db   "Boosts fire-type"
	next "moves for 5 turns.@"

CrunchDescription:
	db   "An attack that may"
	next "lower SPCL.DEF.@"

MirrorCoatDescription:
	db   "Counters a SPCL."
	next "ATK move double.@"

PsychUpDescription:
	db   "Copies the foe's"
	next "stat changes.@"

ExtremespeedDescription:
	db   "A powerful first-"
	next "strike move.@"

AncientpowerDescription:
	db   "An attack that may"
	next "raise all stats.@"

ShadowBallDescription:
	db   "An attack that may"
	next "lower SPCL.DEF.@"

FutureSightDescription:
	db   "An attack that"
	next "hits on 3rd turn.@"

RockSmashDescription:
	db   "An attack that may"
	next "lower DEFENSE.@"

WhirlpoolDescription:
	db   "Traps the foe for"
	next "2-5 turns.@"

BeatUpDescription:
	db   "Party #MON join"
	next "in the attack.@"

FairyWindDescription:
	db   "A gust of fairy"
	next "wind.@"

DisarmingVoiceDescription:
	db   "A charming cry"
	next "that never misses.@"

DrainingKissDescription:
	db   "A kiss that steals"
	next "the foe's HP.@"

DazzlingGleamDescription:
	db   "A powerful flash"
	next "of light.@"

PlayRoughDescription:
	db   "An attack that may"
	next "lower ATTACK.@"

MoonblastDescription:
	db   "Moon power. May"
	next "lower SPCL.ATK.@"

; hack: generated move descriptions (tools/hack/new_moves.py)
FakeOutDescription:
	db   "Hits first; makes"
	next "the foe flinch.@"

UproarDescription:
	db   "An uproar that"
	next "damages the foe.@"

StockpileDescription:
	db   "Stores power: ups"
	next "DEF and SPCL.DEF.@"

SpitUpDescription:
	db   "Releases stored"
	next "power at the foe.@"

SwallowDescription:
	db   "Swallows stored"
	next "power to heal.@"

HeatWaveDescription:
	db   "A hot wind that"
	next "may burn the foe.@"

HailDescription:
	db   "A hailstorm that"
	next "hurts all but ICE.@"

TormentDescription:
	db   "Stops the foe from"
	next "repeating moves.@"

FlatterDescription:
	db   "Confuses the foe,"
	next "but ups SPCL.ATK.@"

WillOWispDescription:
	db   "A ghostly flame"
	next "that burns.@"

MementoDescription:
	db   "The user faints to"
	next "sharply cut stats.@"

FacadeDescription:
	db   "Doubles in power"
	next "if user has status@"

FocusPunchDescription:
	db   "A powerful punch"
	next "that comes last.@"

ChargeDescription:
	db   "Charges power and"
	next "raises SPCL.DEF.@"

TauntDescription:
	db   "Taunts the foe to"
	next "stop its moves.@"

HelpingHandDescription:
	db   "Helps an ally."
	next "Fails alone.@"

TrickDescription:
	db   "Swaps held items"
	next "with the foe.@"

RolePlayDescription:
	db   "Mimics the foe's"
	next "stat changes.@"

WishDescription:
	db   "A wish that"
	next "restores HP.@"

IngrainDescription:
	db   "Roots to restore"
	next "HP every turn.@"

SuperpowerDescription:
	db   "Strong, but lowers"
	next "ATTACK & DEFENSE.@"

MagicCoatDescription:
	db   "Reflects moves."
	next "Fails here.@"

RecycleDescription:
	db   "Recycles an item."
	next "Fails here.@"

BrickBreakDescription:
	db   "Breaks barriers"
	next "like REFLECT.@"

YawnDescription:
	db   "Makes the foe fall"
	next "asleep next turn.@"

KnockOffDescription:
	db   "Knocks away the"
	next "foe's held item.@"

EndeavorDescription:
	db   "Cuts the foe's HP"
	next "to equal user's.@"

EruptionDescription:
	db   "Stronger the more"
	next "HP the user has.@"

SkillSwapDescription:
	db   "Swaps stat changes"
	next "with the foe.@"

ImprisonDescription:
	db   "Seals moves."
	next "Fails here.@"

GrudgeDescription:
	db   "A grudge on the"
	next "foe. Fails here.@"

DiveDescription:
	db   "Dives on the 1st,"
	next "hits on the 2nd.@"

ArmThrustDescription:
	db   "Thrusts 2 to 5"
	next "times in a row.@"

TailGlowDescription:
	db   "Drastically raises"
	next "SPCL.ATK.@"

LusterPurgeDescription:
	db   "A light that may"
	next "cut SPCL.DEF.@"

MistBallDescription:
	db   "A mist that may"
	next "cut SPCL.ATK.@"

FeatherDanceDescription:
	db   "Sharply lowers"
	next "the foe's ATTACK.@"

TeeterDanceDescription:
	db   "A wobbly dance"
	next "that confuses.@"

BlazeKickDescription:
	db   "A kick that may"
	next "burn. High crits.@"

SlackOffDescription:
	db   "Slacks off to"
	next "restore HP.@"

HyperVoiceDescription:
	db   "A loud, damaging"
	next "shout.@"

PoisonFangDescription:
	db   "A bite that may"
	next "poison the foe.@"

CrushClawDescription:
	db   "A claw that may"
	next "cut DEFENSE.@"

MeteorMashDescription:
	db   "A punch that may"
	next "raise ATTACK.@"

AstonishDescription:
	db   "Startles; may make"
	next "the foe flinch.@"

WeatherBallDescription:
	db   "Its type changes"
	next "with the weather.@"

AromatherapyDescription:
	db   "A scent that heals"
	next "party status.@"

FakeTearsDescription:
	db   "Fake crying that"
	next "cuts SPCL.DEF.@"

AirCutterDescription:
	db   "Wind blades with"
	next "high crit ratio.@"

RockTombDescription:
	db   "Rocks that hit and"
	next "cut SPEED.@"

MetalSoundDescription:
	db   "A screech: sharply"
	next "cuts SPCL.DEF.@"

TickleDescription:
	db   "Tickles to cut"
	next "ATTACK & DEFENSE.@"

CosmicPowerDescription:
	db   "Raises DEFENSE and"
	next "SPCL.DEF.@"

WaterSpoutDescription:
	db   "Stronger the more"
	next "HP the user has.@"

ShadowPunchDescription:
	db   "A shadowy punch"
	next "that never misses.@"

ExtrasensoryDescription:
	db   "An odd power that"
	next "may cause flinch.@"

SandTombDescription:
	db   "Traps the foe in"
	next "sand 2-5 turns.@"

SheerColdDescription:
	db   "A one-hit KO if"
	next "it hits.@"

MuddyWaterDescription:
	db   "Muddy water that"
	next "may cut accuracy.@"

BulletSeedDescription:
	db   "Shoots seeds 2-5"
	next "times in a row.@"

AerialAceDescription:
	db   "A fast attack that"
	next "never misses.@"

IronDefenseDescription:
	db   "Hardens the body:"
	next "sharply ups DEF.@"

BlockDescription:
	db   "Blocks the way so"
	next "the foe can't run.@"

HowlDescription:
	db   "A howl that raises"
	next "ATTACK.@"

DragonClawDescription:
	db   "Slashes with sharp"
	next "claws.@"

BulkUpDescription:
	db   "Raises ATTACK and"
	next "DEFENSE.@"

BounceDescription:
	db   "Bounces up, then"
	next "lands on the foe.@"

MudShotDescription:
	db   "Hurls mud that"
	next "cuts SPEED.@"

PoisonTailDescription:
	db   "May poison. High"
	next "crit ratio.@"

CovetDescription:
	db   "Steals the foe's"
	next "held item.@"

MagicalLeafDescription:
	db   "Leaves that never"
	next "miss.@"

CalmMindDescription:
	db   "Raises SPCL.ATK"
	next "and SPCL.DEF.@"

LeafBladeDescription:
	db   "A leaf blade with"
	next "high crit ratio.@"

DragonDanceDescription:
	db   "Raises ATTACK and"
	next "SPEED.@"

RockBlastDescription:
	db   "Hurls rocks 2-5"
	next "times in a row.@"

ShockWaveDescription:
	db   "A jolt that never"
	next "misses.@"

WaterPulseDescription:
	db   "A pulse that may"
	next "confuse the foe.@"

DoomDesireDescription:
	db   "Strikes the foe"
	next "2 turns later.@"

PsychoBoostDescription:
	db   "Strong, but cuts"
	next "the user's SP.ATK.@"

RoostDescription:
	db   "Lands to rest and"
	next "restore HP.@"

GravityDescription:
	db   "Strong gravity."
	next "Fails here.@"

HammerArmDescription:
	db   "A heavy fist that"
	next "cuts user's SPEED.@"

HealingWishDescription:
	db   "A wish to heal an"
	next "ally. Fails here.@"

BrineDescription:
	db   "Doubles in power"
	next "on a weak foe.@"

FeintDescription:
	db   "A quick feint"
	next "attack.@"

PluckDescription:
	db   "Pecks at the foe."
	next "@"

TailwindDescription:
	db   "A tailwind that"
	next "sharply ups SPEED.@"

AcupressureDescription:
	db   "Sharply raises a"
	next "random stat.@"

MetalBurstDescription:
	db   "Returns damage"
	next "with more power.@"

CloseCombatDescription:
	db   "Strong, but cuts"
	next "user's DEF/SP.DEF.@"

PaybackDescription:
	db   "Stronger if the"
	next "user moves last.@"

AssuranceDescription:
	db   "An attack that"
	next "ensures damage.@"

FlingDescription:
	db   "Flings an object"
	next "at the foe.@"

PsychoShiftDescription:
	db   "Passes the user's"
	next "status to the foe.@"

PowerTrickDescription:
	db   "Swaps ATTACK and"
	next "DEFENSE.@"

GastroAcidDescription:
	db   "Stops abilities."
	next "Fails here.@"

CopycatDescription:
	db   "Copies the foe's"
	next "last move.@"

PowerSwapDescription:
	db   "Swaps ATK & SP.ATK"
	next "changes with foe.@"

GuardSwapDescription:
	db   "Swaps DEF & SP.DEF"
	next "changes with foe.@"

LastResortDescription:
	db   "A strong last-"
	next "resort attack.@"

WorrySeedDescription:
	db   "Plants a seed that"
	next "worries. Fails.@"

SuckerPunchDescription:
	db   "Strikes first with"
	next "a sneaky punch.@"

ToxicSpikesDescription:
	db   "Scatters spikes"
	next "around the foe.@"

AquaRingDescription:
	db   "A veil of water"
	next "heals each turn.@"

MagnetRiseDescription:
	db   "Levitates with"
	next "magnetism. Fails.@"

FlareBlitzDescription:
	db   "A fiery charge."
	next "Hurts the user.@"

ForcePalmDescription:
	db   "A shock wave that"
	next "may paralyze.@"

RockPolishDescription:
	db   "Polishes the body:"
	next "sharply ups SPEED.@"

PoisonJabDescription:
	db   "A stab that may"
	next "poison the foe.@"

NightSlashDescription:
	db   "A slash with high"
	next "crit ratio.@"

AquaTailDescription:
	db   "Swings its tail"
	next "like a wave.@"

SeedBombDescription:
	db   "Slams down a hard"
	next "seed shell.@"

AirSlashDescription:
	db   "An air blade that"
	next "may cause flinch.@"

XScissorDescription:
	db   "Slashes in a"
	next "cross shape.@"

BugBuzzDescription:
	db   "A buzz that may"
	next "cut SPCL.DEF.@"

DragonPulseDescription:
	db   "A shock wave from"
	next "its mouth.@"

DragonRushDescription:
	db   "A tackle that may"
	next "cause flinching.@"

PowerGemDescription:
	db   "Gem light that"
	next "damages the foe.@"

EnergyBallDescription:
	db   "Nature power that"
	next "may cut SPCL.DEF.@"

BraveBirdDescription:
	db   "A low dive. Hurts"
	next "the user too.@"

EarthPowerDescription:
	db   "The ground erupts;"
	next "may cut SPCL.DEF.@"

SwitcherooDescription:
	db   "Swaps held items"
	next "very fast.@"

NastyPlotDescription:
	db   "Plots to sharply"
	next "raise SPCL.ATK.@"

BulletPunchDescription:
	db   "A fast punch that"
	next "strikes first.@"

IceShardDescription:
	db   "Ice chunks that"
	next "strike first.@"

ShadowClawDescription:
	db   "A shadow claw with"
	next "high crit ratio.@"

ThunderFangDescription:
	db   "A bite that may"
	next "paralyze.@"

IceFangDescription:
	db   "A bite that may"
	next "freeze the foe.@"

FireFangDescription:
	db   "A bite that may"
	next "burn the foe.@"

ShadowSneakDescription:
	db   "A shadow that"
	next "strikes first.@"

PsychoCutDescription:
	db   "Mind blades with"
	next "high crit ratio.@"

ZenHeadbuttDescription:
	db   "A focused butt;"
	next "may cause flinch.@"

FlashCannonDescription:
	db   "Light that may"
	next "cut SPCL.DEF.@"

DefogDescription:
	db   "Blows fog away to"
	next "cut evasion.@"

DischargeDescription:
	db   "A flare of power"
	next "that may paralyze.@"

LavaPlumeDescription:
	db   "Scarlet flames"
	next "that may burn.@"

LeafStormDescription:
	db   "Strong, but cuts"
	next "SPCL.ATK sharply.@"

GunkShotDescription:
	db   "Filthy junk that"
	next "may poison.@"

IronHeadDescription:
	db   "A hard headbutt;"
	next "may cause flinch.@"

StoneEdgeDescription:
	db   "Sharp stones with"
	next "high crit ratio.@"

BugBiteDescription:
	db   "A biting attack."
	next "@"

ChargeBeamDescription:
	db   "An electric beam;"
	next "may raise SP.ATK.@"

AquaJetDescription:
	db   "A water jet that"
	next "strikes first.@"

HeadSmashDescription:
	db   "A huge headbutt."
	next "Badly hurts user.@"

DoubleHitDescription:
	db   "Hits the foe twice"
	next "in a row.@"

HoneClawsDescription:
	db   "Ups ATTACK and"
	next "accuracy.@"

WideGuardDescription:
	db   "Guards allies."
	next "Fails here.@"

GuardSplitDescription:
	db   "Shares DEF & SPDEF"
	next "changes with foe.@"

PowerSplitDescription:
	db   "Shares ATK & SPATK"
	next "changes with foe.@"

WonderRoomDescription:
	db   "A bizarre room."
	next "Fails here.@"

PsyshockDescription:
	db   "Odd waves that hit"
	next "the foe's DEFENSE.@"

VenoshockDescription:
	db   "Twice as strong on"
	next "a poisoned foe.@"

AutotomizeDescription:
	db   "Sheds parts to"
	next "sharply up SPEED.@"

MagicRoomDescription:
	db   "A bizarre room."
	next "Fails here.@"

SmackDownDescription:
	db   "Throws a stone at"
	next "the foe.@"

QuiverDanceDescription:
	db   "Ups SPCL.ATK, SP."
	next "DEF and SPEED.@"

HeavySlamDescription:
	db   "Stronger the more"
	next "the user weighs.@"

ElectroBallDescription:
	db   "Stronger if user"
	next "is faster.@"

SoakDescription:
	db   "Drenches the foe:"
	next "it becomes WATER.@"

FlameChargeDescription:
	db   "Flames that hit"
	next "and raise SPEED.@"

CoilDescription:
	db   "Ups ATTACK, DEF."
	next "and accuracy.@"

AcidSprayDescription:
	db   "Acid that sharply"
	next "cuts SPCL.DEF.@"

FoulPlayDescription:
	db   "Uses the foe's"
	next "power against it.@"

SimpleBeamDescription:
	db   "Changes ability."
	next "Fails here.@"

EntrainmentDescription:
	db   "Changes ability."
	next "Fails here.@"

AfterYouDescription:
	db   "Lets the foe go."
	next "Fails here.@"

RoundMDescription:
	db   "A song that hurts"
	next "the foe.@"

EchoedVoiceDescription:
	db   "An echoing voice."
	next "@"

ClearSmogDescription:
	db   "Smog that removes"
	next "stat changes.@"

StoredPowerDescription:
	db   "Stronger the more"
	next "stats are up.@"

QuickGuardDescription:
	db   "Guards allies."
	next "Fails here.@"

AllySwitchDescription:
	db   "Swaps with ally."
	next "Fails here.@"

ShellSmashDescription:
	db   "Cuts DEFs, sharply"
	next "ups ATK/SPA/SPE.@"

HealPulseDescription:
	db   "A pulse that"
	next "restores HP.@"

HexDescription:
	db   "Twice as strong if"
	next "foe has status.@"

CircleThrowDescription:
	db   "Throws the foe; it"
	next "goes last.@"

IncinerateDescription:
	db   "Flames that hit"
	next "the foe.@"

QuashDescription:
	db   "Delays the foe."
	next "Fails here.@"

ReflectTypeDescription:
	db   "Copies the foe's"
	next "types.@"

FinalGambitDescription:
	db   "Risks all: damage"
	next "equals user's HP.@"

InfernoDescription:
	db   "Intense fire that"
	next "always burns.@"

StruggleBugDescription:
	db   "Resists and cuts"
	next "SPCL.ATK.@"

BulldozeDescription:
	db   "Stomps the ground"
	next "and cuts SPEED.@"

FrostBreathDescription:
	db   "A cold breath that"
	next "often crits.@"

DragonTailDescription:
	db   "A tail swing; it"
	next "goes last.@"

WorkUpDescription:
	db   "Raises ATTACK and"
	next "SPCL.ATK.@"

WildChargeDescription:
	db   "An electric rush."
	next "Hurts the user.@"

RazorShellDescription:
	db   "Sharp shells that"
	next "may cut DEFENSE.@"

CottonGuardDescription:
	db   "Cotton that very"
	next "sharply ups DEF.@"

HurricaneDescription:
	db   "A fierce wind that"
	next "may confuse.@"

SnarlDescription:
	db   "A snarl that cuts"
	next "SPCL.ATK.@"

IcicleCrashDescription:
	db   "Icicles that may"
	next "cause flinching.@"

BelchDescription:
	db   "A powerful belch."
	next "@"

StickyWebDescription:
	db   "A web for switch-"
	next "ins. Fails here.@"

FellStingerDescription:
	db   "A sharp stinger."
	next "@"

PhantomForceDescription:
	db   "Vanishes, then"
	next "strikes.@"

NobleRoarDescription:
	db   "Cuts the foe's"
	next "ATTACK & SPCL.ATK.@"

PetalBlizzardDescription:
	db   "A storm of petals."
	next "@"

FreezeDryDescription:
	db   "May freeze. Strong"
	next "against WATER.@"

MistyTerrainDescription:
	db   "A mist that blocks"
	next "status problems.@"

BoomburstDescription:
	db   "A destructive"
	next "sound.@"

PlayNiceDescription:
	db   "Befriends the foe"
	next "to cut ATTACK.@"

MysticalFireDescription:
	db   "Magic fire that"
	next "cuts SPCL.ATK.@"

SpikyShieldDescription:
	db   "Protects with"
	next "spikes.@"

ElectricTerrainDescription:
	db   "Electricity that"
	next "blocks sleep.@"

BabyDollEyesDescription:
	db   "Cute eyes that cut"
	next "ATTACK first.@"

NuzzleDescription:
	db   "Cheeks that always"
	next "paralyze.@"

InfestationDescription:
	db   "Bugs that trap the"
	next "foe 2-5 turns.@"

PowerUpPunchDescription:
	db   "A punch that ups"
	next "the user's ATTACK.@"

OriginPulseDescription:
	db   "Beams of glowing"
	next "blue light.@"

PrecipiceBladesDescription:
	db   "Blades of stone"
	next "from the ground.@"

DragonAscentDescription:
	db   "Strong, but cuts"
	next "user's DEF/SP.DEF.@"

FirstImpressionDescription:
	db   "A strong first"
	next "strike.@"

LeafageDescription:
	db   "Leaves that strike"
	next "the foe.@"

ThroatChopDescription:
	db   "A chop to the"
	next "throat.@"

LungeDescription:
	db   "A lunge that cuts"
	next "ATTACK.@"

PowerTripDescription:
	db   "Stronger the more"
	next "stats are up.@"

LiquidationDescription:
	db   "Water that may cut"
	next "DEFENSE.@"

StuffCheeksDescription:
	db   "Eats to sharply"
	next "raise DEFENSE.@"

LifeDewDescription:
	db   "Water that"
	next "restores HP.@"

DualWingbeatDescription:
	db   "Strikes with wings"
	next "twice in a row.@"

HeadlongRushDescription:
	db   "Strong, but cuts"
	next "user's DEF/SP.DEF.@"

AxeKickDescription:
	db   "A heel drop that"
	next "may confuse.@"

ShedTailDescription:
	db   "Makes a decoy with"
	next "its own HP.@"

SnowscapeDescription:
	db   "A snowstorm that"
	next "hurts all but ICE.@"

