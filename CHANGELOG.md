# Pokémon Prism: changelog

Pokémon Prism is a hack of Pokémon Crystal. This is a plain list of what's different from
Crystal. Where to find the new Pokémon and items is in
[NEW_POKEMON_AND_ITEMS.md](NEW_POKEMON_AND_ITEMS.md); the technical notes are in
[HACK.md](HACK.md).

## Name and presentation
- The game is called **Pokémon Prism** (ROM file `pokemon_prism.gbc`, its own save file).
- New title screen: "PRISM VERSION", a shimmering opal crystal behind the logo, a lavender Suicune.

## Pokémon
- **All 135 Generation 3 Pokémon** (#252-386: Treecko to Deoxys) with their sprites, Pokédex
  entries, menu icons, stats and modern learnsets.
- Gen 3 Pokémon live in the wild across Johto and Kanto (grass, caves, surfing, fishing), by
  time of day.
- **Every Gen 3 Pokémon has its own cry**, made from its real cry.
- Gen 3 special evolutions work: Wurmple (Silcoon or Cascoon), Nincada (Ninjask + Shedinja),
  Clamperl, Feebas, and the incense babies Azurill and Wynaut.
- **Trade evolutions also happen at level 40**, for every generation. If the trade needs a held
  item, the Pokémon still has to hold it, and it's used up.

## Legendaries (after the Elite Four)
- Regirock, Regice and Registeel in new chambers at the Ruins of Alph.
- Kyogre in a new chamber in the Whirl Islands; Groudon in a new volcano cave under Cinnabar Island.
- Rayquaza in the Dragon's Den, Deoxys at Mt. Moon Square, Jirachi at the Lake of Rage at night.
- Latias and Latios roam Johto and Kanto.
- The new areas are guarded by trainers until you beat the Elite Four; legendaries you didn't
  catch come back after your next Elite Four win.
- They appear on the map as their own Pokémon (not stand-ins).

## Types and battles
- **Fairy type** and the modern type chart (Steel no longer resists Ghost and Dark).
- 13 older Pokémon retyped to Fairy (Clefairy, Togepi, Snubbull and others); Charm, Sweet Kiss
  and Moonlight are Fairy moves.
- **Physical/special split**: each move is physical or special on its own, as in modern games.
- **280 new moves** with their effects, including the Fairy attacks (Moonblast, Play Rough...).
- **Modern learnsets** (Scarlet/Violet) for the original 251 Pokémon too, with evolution moves.
- Modern movesets for trainers; Falkner's Pidgey line keeps Mud-Slap.
- Roaming legendaries don't know Roar.

## Shiny, gender and stats
- Shininess and gender are no longer decided by a Pokémon's DVs: each Pokémon has its own
  traits. Shiny odds stay 1 in 8192 (1 in 64 for eggs with a shiny parent).
- Pokémon have a separate **Special Defense DV**.

## New features
- **Naps**: beds, sofas, armchairs, seats and benches let you take a nap. It heals your Pokémon to
  75% HP (status problems stay) and lets you set the time of day when you wake up.
- **Benches along the routes** to nap on (Route 32's is just inside Union Cave).
- **Wooden Sword**: Mom gives it to you when she starts saving your money. It cuts tall grass in
  front of you, so you can avoid wild Pokémon (no badge or Pokémon needed).
- **Fairy Feather**: a held item that powers up Fairy-type moves.
- A Nurse Joy poster next to the PC in every Pokémon Center; read it to see the full picture.
- New items in shops: Sea Incense, Lax Incense, Fairy Feather (Goldenrod Dept. Store), Deep Sea
  Tooth and Deep Sea Scale (Olivine), Prism Scale (Mahogany).

## Under the hood
- 4 MB cartridge (double Crystal's space), keeping the real-time clock.
- Room for up to 65,535 Pokémon and moves (16-bit numbers, based on pokecrystal16), for the
  generations still to come.
- Faster saving, and many fixes and clean-ups from pokecrystal16.
- Fixed bugs: a map graphics glitch with more than 128 map blocks, outdoor maps showing the wrong
  sprite for some characters, and others.
- Automatic tests that play the game to check the changes work (battles, evolutions, eggs, PC,
  naps, legendaries, cries, shops...).

## Not done (yet)
- Pokémon from Generation 4 onward.
- Gen 3 Pokémon have no footprints in the Pokédex.
- Deep Sea Tooth/Scale don't have their held battle effects (only used for evolution).
