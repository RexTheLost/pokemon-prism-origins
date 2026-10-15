#!/usr/bin/env python3
"""
Draws all blocks (metatiles) of a tileset in a numbered grid, to find block IDs by sight.
Tiles $00-$5f come from the first 96 tiles of gfx/tilesets/NAME.png, $80-$df from the next 96
(the second VRAM bank); others ($60-$7f: font/map tiles) are drawn grey.

Usage: tileset_blocks.py NAME OUT.png   (NAME as in gfx/tilesets, e.g. house)
"""
import os
import sys

from PIL import Image, ImageDraw

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))


def main():
    name, out = sys.argv[1], sys.argv[2]
    gfx = Image.open(os.path.join(ROOT, 'gfx', 'tilesets', name + '.png')).convert('L')
    tiles = [gfx.crop((x * 8, y * 8, x * 8 + 8, y * 8 + 8))
             for y in range(gfx.height // 8) for x in range(gfx.width // 8)]
    meta = open(os.path.join(ROOT, 'data', 'tilesets', name + '_metatiles.bin'), 'rb').read()
    n = len(meta) // 16
    cols, scale, pad = 8, 3, 14
    cell = 32 * scale + pad
    img = Image.new('RGB', (cols * cell, (n + cols - 1) // cols * cell), 'white')
    d = ImageDraw.Draw(img)
    grey = Image.new('L', (8, 8), 160)
    for b in range(n):
        block = Image.new('L', (32, 32))
        for k in range(16):
            t = meta[b * 16 + k]
            if t < 0x60:
                idx = t
            elif t >= 0x80:
                idx = t - 0x80 + 0x60
            else:
                idx = None
            tile = tiles[idx] if idx is not None and idx < len(tiles) else grey
            block.paste(tile, ((k % 4) * 8, (k // 4) * 8))
        x, y = (b % cols) * cell, (b // cols) * cell
        img.paste(block.resize((32 * scale, 32 * scale), Image.NEAREST).convert('RGB'), (x, y + pad))
        d.text((x + 2, y), '%02x' % b, fill='red')
    img.save(out)


if __name__ == '__main__':
    main()
