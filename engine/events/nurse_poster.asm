; hack: the poster on the wall next to the PC in Pokémon Centers. Reading it shows a
; full-screen picture (made by tools/hack/fullscreen_pic.py: up to 384 background tiles in
; both VRAM banks, 8 BG palettes, up to 40 8x8 sprites with 8 OBJ palettes) until A or B.

NursePosterScript::
	special NursePoster
	end

NursePoster:
; the poster is drawn at the top left of the BG map, so the map's scroll is reset first
; (as opentext does); without it the picture showed up shifted, and the map was drawn
; at the wrong scroll after closing it
	farcall ReanchorBGMap_NoOAMUpdate
	call FadeToMenu
	call _NursePoster
	call ExitAllMenus
	jp CloseText


_NursePoster:
	call ClearSprites
	call DisableLCD
; the reanchored map shows through the window (as under a textbox); hide it
	ld a, SCREEN_HEIGHT_PX
	ldh [hWY], a
; background tiles: 0-255 in VRAM bank 0, 256+ in bank 1 (tiles 0-127 at vTiles2, 128-255 at
; vTiles1, as the BG reads them)
	xor a
	ldh [rVBK], a
	ld hl, NursePosterTiles
	ld de, vTiles2
	ld bc, 128 tiles
	call CopyBytes
	ld de, vTiles1
	ld bc, 128 tiles
	call CopyBytes
	ld a, 1
	ldh [rVBK], a
	ld de, vTiles5
	ld bc, NursePosterTilesEnd - NursePosterTiles - 256 tiles
	call CopyBytes
	xor a
	ldh [rVBK], a
; sprite tiles at vTiles0 (8x8 sprites read tiles from $8000)
	ld hl, NursePosterSpriteTiles
	ld de, vTiles0
	ld bc, NursePosterSpriteTilesEnd - NursePosterSpriteTiles
	call CopyBytes
; tilemap and attributes
	ld hl, NursePosterTilemap
	decoord 0, 0
	ld bc, SCREEN_AREA
	call CopyBytes
	ld hl, NursePosterAttrmap
	decoord 0, 0, wAttrmap
	ld bc, SCREEN_AREA
	call CopyBytes
; sprites
	ld hl, NursePosterOAM
	ld de, wShadowOAM
	ld bc, NursePosterOAMEnd - NursePosterOAM
	call CopyBytes
; palettes
	ldh a, [rWBK]
	push af
	ld a, BANK(wBGPals1)
	ldh [rWBK], a
	ld hl, NursePosterBGPals
	ld de, wBGPals1
	ld bc, 8 palettes
	call CopyBytes
	ld hl, NursePosterBGPals
	ld de, wBGPals2
	ld bc, 8 palettes
	call CopyBytes
	ld hl, NursePosterOBPals
	ld de, wOBPals1
	ld bc, 8 palettes
	call CopyBytes
	ld hl, NursePosterOBPals
	ld de, wOBPals2
	ld bc, 8 palettes
	call CopyBytes
	pop af
	ldh [rWBK], a
	call EnableLCD
	call WaitBGMap2
	ld a, TRUE
	ldh [hCGBPalUpdate], a
; until A or B
	ld c, 20
	call DelayFrames
.wait
	call DelayFrame
	call GetJoypad
	ldh a, [hJoyPressed]
	and PAD_A | PAD_B
	jr z, .wait
	jp ClearSprites

NursePosterTiles:
	INCBIN "gfx/pics_hack/joy_poster.2bpp"
NursePosterTilesEnd:
	assert NursePosterTilesEnd - NursePosterTiles <= 384 tiles, "too many tiles for the poster"
	assert NursePosterTilesEnd - NursePosterTiles > 256 tiles, "_NursePoster copies 256 tiles to bank 0 first"

NursePosterSpriteTiles:
	INCBIN "gfx/pics_hack/joy_poster_obj.2bpp"
NursePosterSpriteTilesEnd:

NursePosterTilemap:
	INCBIN "gfx/pics_hack/joy_poster.tilemap"

NursePosterAttrmap:
	INCBIN "gfx/pics_hack/joy_poster.attrmap"

NursePosterOAM:
	INCBIN "gfx/pics_hack/joy_poster.oam"
NursePosterOAMEnd:

NursePosterBGPals:
INCLUDE "gfx/pics_hack/joy_poster.pal"

NursePosterOBPals:
INCLUDE "gfx/pics_hack/joy_poster_obj.pal"
