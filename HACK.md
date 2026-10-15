# Crystal hack (private, on branch `hack`)

Based on pret/pokecrystal (commit 3bc8daa). The original ROM is Pokémon Crystal (UE) v1.1,
SHA-1 f2f52230b536214ef7c9924f483392993e226cfb (D:\AI\PC.gbc, never modified).

## Building (Windows, Git Bash)

```
. /d/AI/tools/env_crystal.sh      # RGBDS 1.0.4, WinLibs GCC, make
make -C tools CC=gcc              # once: helper tools
make crystal CC=gcc               # -> pokecrystal.gbc
```

Before the first change, `make crystal11` was verified to reproduce the original ROM exactly.
Since the 16-bit port the build no longer matches the original (expected).

## 16-bit Pokémon numbers

Ported from pokecrystal16 (AX6 / vulcandth, https://github.com/vulcandth/pokecrystal16),
branch `expand-mon-ID` (51 commits replayed onto pret/pokecrystal 3bc8daa; reference copy
in `D:\AI\ref\pokecrystal16`, git remote `pc16`). Species stay 8-bit inside the game; an
index table (`wPokemonIndexTable`, saved to SRAM) maps them to 16-bit species numbers, so
the game can have up to 65535 species. Note: pokecrystal16 drops the version differences
and builds a single `pokecrystal.gbc`.

## Cartridge

4 MB MBC30 (MBC3 with the real-time clock, 256 ROM banks): same header type as the original
(MBC3+TIMER+RAM+BATTERY); emulators treat an MBC3 ROM over 2 MB as MBC30. Banks $80-$ff are
new space (`layout.link`). Works in SameBoy and mGBA (also BGB/Emulicious); not in emulators
or flash carts without MBC30 support. The Stadium 2 checksums still cover only the first 2 MB.

## Testing

`tools/hacktest/run.py ROM FRAMES OUT_DIR [--inputs FILE] [--shots ..] [--every N] [--core mgba]`
runs the ROM on a libretro core (`D:\AI\tools\libretro`) and saves screenshots.

## Plans

* All current Pokémon (beyond the 251), with their types
* Various other features, to be decided

`tools/hacktest/route_starter.py ROM SYM OUT_DIR` plays from power-on with an autopilot
(`autopilot.py`: walks to map coordinates read from RAM, presses through dialogue): new game,
Elm's lab, Cyndaquil, Route 29, first wild battle; checks the 16-bit species indexes.

## Types

Modern (Generation 6+) type chart: the Fairy type (`FAIRY`, after `DARK`, so it's a special
type like the other non-physical ones), and Steel no longer resists Ghost and Dark.
Retyped like the modern games: Clefairy, Clefable, Cleffa, Togepi, Snubbull, Granbull (Fairy),
Jigglypuff, Wigglytuff, Igglybuff (Normal/Fairy), Mr. Mime (Psychic/Fairy), Togetic
(Fairy/Flying), Marill, Azumarill (Water/Fairy); moves Sweet Kiss, Charm and Moonlight are
Fairy. Hidden Power can't be Fairy (as in the modern games); Conversion 2 can pick it.

`tools/hacktest/type_chart_test.py ROM SYM` runs the battle engine's lookup on the ROM's table
for every attacking type against all 171 single/dual defending types (with and without
Foresight) and compares with an independently typed modern chart.

## 16-bit move numbers

Also from pokecrystal16 (branch `expand-move-ID`, 14 commits): moves stay 8-bit inside the
game, mapped to 16-bit move numbers by `wMoveIndexTable` (saved to SRAM), so moves past the
original 251 can be added. The move table format changed (`data/moves/moves.asm`: no
animation column, the move name is a comment).

New moves (after BEAT_UP, Generation 6+ stats; animations borrowed from existing moves for
now): Fairy Wind, Disarming Voice, Draining Kiss (drains half, as Crystal's draining moves
do), Dazzling Gleam, Play Rough, Moonblast. Nothing learns them yet (modern learnsets come
with the new Pokémon). Fairy is a "special" type in this engine (physical/special by type),
so Play Rough is special here.

## Physical/special split

Every move has a category (`MOVE_CATEGORY`, the last column in `data/moves/moves.asm`):
`PHYSICAL`, `SPECIAL` or `STATUS`, as in the modern games. Damage uses Attack/Defense for
physical moves and Special Attack/Special Defense for special ones, whatever the type.
Counter answers physical moves and Mirror Coat special ones. The AI's Counter/Mirror Coat
logic uses categories; its Amnesia/Curse logic compares the player's Attack and Special
Attack (it used to guess from the player's types). The battle move box shows the category
above the type ("PHYSICAL" / "/FIRE").

The categories of the original moves were filled in by `tools/hack/move_categories.py`
(modern categories, checked against PokéAPI's data); `moves.asm` is now the source.
`route_starter.py` checks the split in battle: with the foe's Defense at 999 and Special
Defense at 1, Play Rough (Fairy, physical) does 1 damage and Moonblast (Fairy, special) 78.
