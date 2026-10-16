#!/usr/bin/env python3
"""
Poster test (hack): the poster on the wall next to the PC in Pokémon Centers. Standing below it
(Cherrygrove, and Indigo Plateau, whose PC corner is elsewhere) and pressing A shows the
full-screen picture (the screen's tiles are the picture's tilemap); B goes back to the map
(same map and position, the poster block still there, the player can walk).

Usage: poster_test.py ROM SYM OUT_DIR
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import teleport as tp  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))


def main():
    rom, sym, out = sys.argv[1:4]
    tilemap = list(open(os.path.join(ROOT, 'gfx', 'pics_hack', 'joy_poster.tilemap'), 'rb').read())
    results = []

    def check(ok, info):
        results.append(ok)
        print('%s  %s' % ('PASS' if ok else 'FAIL', info), flush=True)

    for mp, x, y in (('CHERRYGROVE_POKECENTER_1F', 8, 1), ('INDIGO_PLATEAU_POKECENTER_1F', 6, 7)):
        p = tp.teleport(rom, sym, out, mp, x, y)
        try:
            p.shot('poster_wall_%s' % mp.lower())
            p.step(('up',), 2)
            p.step((), 10)
            p.step(('a',), 4)
            shown = False
            for _ in range(40):
                p.step((), 10)
                if [p.ram('wTilemap', i) for i in range(360)] == tilemap:
                    shown = True
                    break
            p.step((), 60)
            p.shot('poster_picture_%s' % mp.lower())
            check(shown, '%s: A on the poster shows the picture' % mp)
            p.step(('b',), 4)
            p.step((), 120)
            p.shot('poster_back_%s' % mp.lower())
            back = p.map() == p.maps[mp] and p.pos() == (x, y)
            p.walk('down')
            p.step((), 30)
            check(back and p.pos() == (x, y + 1), '%s: B goes back to the map (at %s, then walks to %s)' % (mp, (x, y), p.pos()))
        finally:
            p.close()
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
