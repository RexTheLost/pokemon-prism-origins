#!/usr/bin/env python3
"""
Title screen (hack): writes the version label under the POKeMON logo in gfx/title/logo.png
("CRYSTAL VERSION" -> "PRISM VERSION"), in the original's style: bold white letters (2-pixel
strokes) on an outlined label, one label per word, centred where the original was.

  title_label.py "PRISM VERSION"

The label sits in logo rows 48-55, x 40-127 (screen tile row 9, columns 5-15, which use BG
palette 1: colour 1 = letters, colour 3 = outline).
"""
import os
import sys

from PIL import Image

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
LOGO = os.path.join(ROOT, 'gfx', 'title', 'logo.png')
TOP, LEFT, RIGHT = 48, 40, 128
LETTER, OUTLINE, CLEAR = 170, 0, 255    # grays for colours 1, 3, 0

# 6 rows; letters from the original label, P and M drawn to match
GLYPHS = {
    'A': ['.XXX.', 'XX.XX', 'XX.XX', 'XXXXX', 'XX.XX', 'XX.XX'],
    'C': ['.XXX.', 'XX.XX', 'XX...', 'XX...', 'XX.XX', '.XXX.'],
    'G': ['.XXX.', 'XX.XX', 'XX...', 'XX.XX', 'XX.XX', '.XXXX'],  # (drawn to match C: PRISM ORIGINS)
    'E': ['XXXX', 'XX..', 'XX..', 'XXXX', 'XX..', 'XXXX'],
    'I': ['XX'] * 6,
    'L': ['XX..', 'XX..', 'XX..', 'XX..', 'XX..', 'XXXX'],
    'M': ['XX...XX', 'XXX.XXX', 'XXXXXXX', 'XX.X.XX', 'XX...XX', 'XX...XX'],
    'N': ['XX..X', 'XXX.X', 'XXXXX', 'XXXXX', 'XX.XX', 'XX..X'],
    'O': ['.XXX.', 'XX.XX', 'XX.XX', 'XX.XX', 'XX.XX', '.XXX.'],
    'P': ['XXXX.', 'XX.XX', 'XX.XX', 'XXXX.', 'XX...', 'XX...'],
    'R': ['XXXX.', 'XX.XX', 'XX.XX', 'XXXX.', 'XX.XX', 'XX.XX'],
    'S': ['.XXX', 'XX..', 'XXX.', '.XXX', '..XX', 'XXXX'],
    'T': ['XXXX', '.XX.', '.XX.', '.XX.', '.XX.', '.XX.'],
    'V': ['XX.XX', 'XX.XX', 'XX.XX', 'XX.XX', '.XXX.', '.XXX.'],
    'Y': ['XX.XX', 'XX.XX', '.XXX.', '..XX.', '.XX..', '.XX..'],
}


def word(w):
    """8 rows of 'X' (letter) / '#' (outline)"""
    cols = ['#' * 6]
    for ch in w:
        g = GLYPHS[ch]
        cols += [''.join(r[x] for r in g).replace('.', '#') for x in range(len(g[0]))]
        cols.append('#' * 6)
    return ['#' * len(cols)] + [''.join(c[y] for c in cols) for y in range(6)] + ['#' * len(cols)]


def main():
    text = sys.argv[1].upper()
    words = [word(w) for w in text.split()]
    width = sum(len(w[0]) for w in words) + 4 * (len(words) - 1)
    assert width <= RIGHT - LEFT, 'label too wide: %d pixels' % width
    im = Image.open(LOGO)
    px = im.load()
    for y in range(TOP, TOP + 8):
        for x in range(LEFT, RIGHT):
            px[x, y] = CLEAR
    x = (LEFT + RIGHT) // 2 - width // 2
    for w in words:
        for dy, row in enumerate(w):
            for dx, c in enumerate(row):
                px[x + dx, TOP + dy] = LETTER if c == 'X' else OUTLINE
        x += len(w[0]) + 4
    im.save(LOGO)
    print('label "%s": %d pixels wide' % (text, width))


if __name__ == '__main__':
    main()
