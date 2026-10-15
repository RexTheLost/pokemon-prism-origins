# Crystal hack (private, on branch `hack`)

Based on pret/pokecrystal (commit 3bc8daa). The original ROM is Pokémon Crystal (UE) v1.1,
SHA-1 f2f52230b536214ef7c9924f483392993e226cfb (D:\AI\PC.gbc, never modified).

## Building (Windows, Git Bash)

```
. /d/AI/tools/env_crystal.sh      # RGBDS 1.0.4, WinLibs GCC, make
make -C tools CC=gcc              # once: helper tools
make crystal11 CC=gcc             # -> pokecrystal11.gbc
```

Before the first change, `make crystal11` was verified to reproduce the original ROM exactly.

## Plans

* All current Pokémon (beyond the 251), with their types
* Various other features, to be decided
