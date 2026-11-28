#!/usr/bin/env python3
"""
Mock-up of the Pokémon Center rumour board screens (hack), drawn on the Game Boy Color's
8x8 tile grid at 160x144 with the game's own font, for review before the real graphics.

  board_mockup.py OUT.png
"""
import os
import random
import re
import sys

from PIL import Image, ImageDraw

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))
W, H = 160, 144

CORK = [(140, 92, 52), (176, 122, 72), (204, 156, 100), (110, 70, 40)]
WOOD = [(88, 52, 28), (124, 78, 40), (156, 104, 56)]
PAPER = (248, 240, 208)
PAPER_JOB = (208, 228, 248)
PAPER_DONE = (200, 196, 176)
INK = (40, 32, 24)
PIN = {'rumour': (216, 48, 48), 'job': (48, 96, 216), 'done': (120, 120, 120)}
WHITE = (248, 248, 248)


def charmap():
    m = {}
    for ln in open(os.path.join(ROOT, 'constants', 'charmap.asm'), encoding='utf-8'):
        r = re.match(r'\s*charmap "(.)",\s*\$([0-9a-f]{2})', ln)
        if r and r.group(1) not in m:
            m[r.group(1)] = int(r.group(2), 16)
    return m


FONT = Image.open(os.path.join(ROOT, 'gfx', 'font', 'font.png')).convert('L')
CMAP = charmap()


def text(img, x, y, s, colour=INK):
    """Draw S with the game font at tile-pixel X, Y (8 px per character)."""
    px = img.load()
    for i, ch in enumerate(s):
        code = CMAP.get(ch, 0x7f)
        if code < 0x80:
            continue
        gx, gy = (code - 0x80) % 16 * 8, (code - 0x80) // 16 * 8
        for yy in range(8):
            for xx in range(8):
                if FONT.getpixel((gx + xx, gy + yy)) < 128:
                    px[x + i * 8 + xx, y + yy] = colour


def cork(img, x0, y0, x1, y1, seed=7):
    d = ImageDraw.Draw(img)
    d.rectangle((x0, y0, x1 - 1, y1 - 1), fill=CORK[1])
    rnd = random.Random(seed)
    px = img.load()
    for _ in range((x1 - x0) * (y1 - y0) // 5):
        x, y = rnd.randrange(x0, x1), rnd.randrange(y0, y1)
        px[x, y] = rnd.choice((CORK[0], CORK[2], CORK[0], CORK[3]))


def frame(img):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, H - 1), fill=WOOD[1])
    for i in range(0, W, 4):                       # wood grain
        d.line((i, 0, i + 2, 0), fill=WOOD[2])
    d.rectangle((0, 0, W - 1, 15), fill=WOOD[1])
    d.line((0, 15, W - 1, 15), fill=WOOD[0])
    for y in (3, 9):
        for x in range(0, W, 7):
            d.line((x, y, x + 3, y), fill=WOOD[2])


def note(img, x, y, kind, icon, selected=False):
    """A 24x24 note (3x3 tiles) at X, Y: paper, a pin, a big icon."""
    d = ImageDraw.Draw(img)
    paper = {'rumour': PAPER, 'job': PAPER_JOB, 'done': PAPER_DONE}[kind]
    d.polygon([(x + 2, y + 4), (x + 22, y + 3), (x + 23, y + 23), (x + 1, y + 22)], fill=paper)
    d.line((x + 1, y + 22, x + 23, y + 23), fill=CORK[3])     # shadow
    d.line((x + 23, y + 3, x + 23, y + 23), fill=CORK[3])
    for i, yy in enumerate((y + 15, y + 18)):                  # scribbles
        d.line((x + 5, yy, x + 19 - i * 4, yy), fill=(150, 140, 120))
    text(img, x + 8, y + 6, icon, INK if kind != 'done' else (110, 100, 90))
    c = PIN[kind]
    d.ellipse((x + 10, y + 1, x + 14, y + 5), fill=c)
    d.point((x + 11, y + 2), fill=WHITE)
    if selected:
        d.rectangle((x - 1, y + 1, x + 25, y + 25), outline=WHITE)
        d.rectangle((x - 2, y, x + 26, y + 26), outline=INK)


def box(img, y0, lines):
    d = ImageDraw.Draw(img)
    d.rectangle((0, y0, W - 1, H - 1), fill=WHITE)
    d.rectangle((1, y0 + 1, W - 2, H - 2), outline=INK)
    d.rectangle((3, y0 + 3, W - 4, H - 4), outline=INK)
    for i, s in enumerate(lines):
        text(img, 8, y0 + 8 + i * 16, s)


def board_screen():
    img = Image.new('RGB', (W, H))
    frame(img)
    d = ImageDraw.Draw(img)
    cork(img, 8, 16, W - 8, 104)
    d.rectangle((36, 2, 123, 13), fill=PAPER)                 # name plate
    text(img, 40, 4, 'ROUTE 32', INK)
    d.ellipse((38, 6, 39, 7), fill=WOOD[0])
    d.ellipse((120, 6, 121, 7), fill=WOOD[0])
    notes = [('rumour', '?'), ('rumour', '!'), ('done', '?'), ('job', '¥'),
             ('rumour', '?'), ('job', '¥'), ('rumour', '?'), ('rumour', '?'),
             ('job', '¥'), None, None, None]
    for i, n in enumerate(notes):
        x, y = 14 + (i % 4) * 36, 20 + (i // 4) * 28
        if n:
            note(img, x, y, n[0], n[1], selected=(i == 1))
        else:                                                  # not open yet: a lone pin
            d.ellipse((x + 10, y + 10, x + 13, y + 13), fill=CORK[3])
    box(img, 104, ['Black rats seen', 'at night!'])
    return img


def read_screen():
    img = Image.new('RGB', (W, H))
    frame(img)
    d = ImageDraw.Draw(img)
    cork(img, 8, 16, W - 8, H - 8)
    d.polygon([(10, 12), (150, 10), (151, 138), (9, 136)], fill=PAPER)
    d.ellipse((76, 8, 83, 15), fill=PIN['rumour'])
    d.point((78, 10), fill=WHITE)
    text(img, 16, 20, 'BLACK RATS SEEN')
    text(img, 16, 32, 'AT NIGHT!')
    d.line((16, 43, 143, 43), fill=(150, 140, 120))
    rows = [('✓', 'Fishing guru,'), (' ', 'ROUTE 32 CENTER'),
            ('▶', 'Search ROUTE 32'), (' ', 'grass at night'), (' ', 'on swarm day.'),
            ('-', '- - - - - - -')]
    marks = {'✓': None}
    for i, (m, s) in enumerate(rows):
        y = 50 + i * 12
        if m == '✓':                                            # a tick drawn by hand
            d.line((16, y + 4, 18, y + 6), fill=(48, 144, 48), width=2)
            d.line((18, y + 6, 22, y + 1), fill=(48, 144, 48), width=2)
        elif m == '▶':
            text(img, 16, y, '▶')
        elif m == '-':
            pass
        text(img, 28, y, s, INK if m != '-' else (170, 160, 140))
    text(img, 16, 124, 'A:TAKE IT B:BACK')
    return img


NOTE_PAGES = [
    ('rumour', ['BLACK RATS SEEN', 'AT NIGHT!'], 'ROUTE 32',
     [('tick', 'Fishing guru'), ('next', 'Search ROUTE 32'), ('', 'grass at night'),
      ('', 'on swarm day.')]),
    ('rumour', ['A ROCK THAT', 'FACES NORTH'], 'ROUTE 32',
     [('next', 'Hiker in UNION'), ('', 'CAVE B1F knows'), ('', 'more.')]),
    ('job', ['KING NEEDS', 'A CROWN'], 'CHERRYGROVE',
     [('next', 'Bring any shiny'), ('', 'item to the boy'), ('', 'in CHERRYGROVE.'),
      ('', 'Pay: ¥600')]),
    ('job', ['8 RATTATA ON', 'ROUTE 29'], 'CHERRYGROVE',
     [('next', 'Knocked out 3/8'), ('', 'Pay: ¥400 and a'), ('', 'LEVEL BALL')]),
]


def arrow(d, x, y, left, colour):
    pts = [(x + 5, y), (x, y + 4), (x + 5, y + 8)] if left else [(x, y), (x + 5, y + 4), (x, y + 8)]
    d.polygon(pts, fill=colour)


def gear_screen(page=1):
    """The Pokégear NOTES app: a flip-book of the notes you carry, one note per page, the
    other notes stacked behind it (later ones to the right, earlier ones to the left).
    Left/right flips."""
    total = len(NOTE_PAGES)
    img = Image.new('RGB', (W, H), (64, 72, 96))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, 15), fill=(40, 44, 64))
    text(img, 8, 4, 'NOTES', (232, 200, 72))
    pg = '%d/%d' % (page, total)
    text(img, W - 8 - 8 * len(pg), 4, pg, WHITE)
    paper = lambda k: PAPER if NOTE_PAGES[k][0] == 'rumour' else PAPER_JOB
    # the stack: each other note shows a 2 px edge (at most 3 a side), later ones right,
    # earlier ones left; the page on top is wide enough for 15 letters plus the step marks
    L, R = 8, 151
    for j, k in reversed(list(enumerate(range(page, total)))[:3]):
        o = 2 * (j + 1)
        d.rectangle((L + o, 20 + o, R + o, 130), fill=paper(k), outline=CORK[3])
    for j, k in reversed(list(enumerate(range(page - 2, -1, -1)))[:3]):
        o = 2 * (j + 1)
        d.rectangle((L - o, 20 + o, R - o, 130), fill=paper(k), outline=CORK[3])
    kind, title, town, steps = NOTE_PAGES[page - 1]
    d.rectangle((L, 19, R, 129), fill=paper(page - 1), outline=CORK[3])
    d.ellipse((76, 15, 83, 22), fill=PIN[kind])
    d.point((78, 17), fill=WHITE)
    for i, t in enumerate(title):
        text(img, 12, 26 + i * 10, t)
    text(img, 12, 48, town, (110, 100, 90))
    d.line((12, 58, 147, 58), fill=(150, 140, 120))
    for i, (m, t) in enumerate(steps):
        y = 64 + i * 12
        if m == 'tick':
            d.line((12, y + 4, 14, y + 6), fill=(48, 144, 48), width=2)
            d.line((14, y + 6, 18, y + 1), fill=(48, 144, 48), width=2)
        elif m == 'next':
            text(img, 11, y, '▶')
        text(img, 20, y, t)
    if page > 1:
        arrow(d, 4, 134, True, WHITE)
    if page < total:
        arrow(d, W - 10, 134, False, WHITE)
    text(img, 44, 134, 'FLIP PAGES', WHITE)
    return img


def main():
    out = sys.argv[1]
    shots = [board_screen(), read_screen(), gear_screen(1), gear_screen(3)]
    scale = 3
    sheet = Image.new('RGB', (W * len(shots) * scale + (len(shots) + 1) * 12, H * scale + 24), 'white')
    for i, im in enumerate(shots):
        sheet.paste(im.resize((W * scale, H * scale), Image.NEAREST), (12 + i * (W * scale + 12), 12))
    sheet.save(out)
    print(out)


if __name__ == '__main__':
    main()
