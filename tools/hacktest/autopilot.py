#!/usr/bin/env python3
"""
Autopilot for testing the hack: plays the game from power-on by following a route of
steps (walk to map coordinates, press A through dialogue, wait for a map/battle), reading
the game's state from RAM (labels from pokemon_prism.sym). Saves screenshots along the way.

Used by routes like tools/hacktest/route_starter.py.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from retro import Retro, MEMORY_SYSTEM_RAM, MEMORY_SAVE_RAM  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..'))


def load_symbols(sym):
    """name -> index into SameBoy's system RAM (WRAM bank n at n*$1000)."""
    out = {}
    for ln in open(sym, encoding='utf-8', errors='replace'):
        m = re.match(r'([0-9a-f]{2}):([0-9a-f]{4}) (\S+)', ln)
        if not m:
            continue
        bank, addr, name = int(m.group(1), 16), int(m.group(2), 16), m.group(3)
        if 0xc000 <= addr < 0xd000:
            out[name] = addr - 0xc000
        elif 0xd000 <= addr < 0xe000:
            out[name] = max(bank, 1) * 0x1000 + addr - 0xd000
    return out


def load_maps():
    """MAP_NAME -> (group, number), from constants/map_constants.asm."""
    maps, group, num = {}, 0, 0
    for ln in open(os.path.join(ROOT, 'constants', 'map_constants.asm'), encoding='utf-8'):
        ln = ln.split(';')[0].strip()
        if ln.startswith('newgroup'):
            group, num = group + 1, 0
        elif ln.startswith('map_const'):
            num += 1
            maps[ln.split()[1].rstrip(',')] = (group, num)
    return maps


DIRS = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}


class Autopilot:
    def __init__(self, rom, sym, out, core='sameboy', sram=None):
        self.emu = Retro(rom, core=core)
        if sram is not None:        # a save file from an earlier run (see save_ram)
            self.emu.memory(MEMORY_SAVE_RAM)[:] = list(sram)
        self.L = load_symbols(sym)
        self.maps = load_maps()
        self.out = out
        self.frame = 0
        self.stop_in_battle = True      # goto() stops when a battle starts
        os.makedirs(out, exist_ok=True)

    # ---- state ----
    def ram(self, name, offset=0):
        return int(self.emu.memory(MEMORY_SYSTEM_RAM)[self.L[name] + offset])

    def pos(self):
        return self.ram('wXCoord'), self.ram('wYCoord')

    def map(self):
        return self.ram('wMapGroup'), self.ram('wMapNumber')

    def in_battle(self):
        return self.ram('wBattleMode') != 0

    def species_index(self, slot_id):
        """16-bit species index for an 8-bit species ID (via the index table in WRAM)."""
        if slot_id == 0:
            return 0
        base = self.L['wPokemonIndexTableEntries'] + (slot_id - 1) * 2
        mem = self.emu.memory(MEMORY_SYSTEM_RAM)
        return int(mem[base]) | int(mem[base + 1]) << 8

    def move_index(self, slot_id):
        """16-bit move index for an 8-bit move ID (via the move index table in WRAM)."""
        if slot_id == 0:
            return 0
        base = self.L['wMoveIndexTableEntries'] + (slot_id - 1) * 2
        mem = self.emu.memory(MEMORY_SYSTEM_RAM)
        return int(mem[base]) | int(mem[base + 1]) << 8

    def screen_text(self):
        """The text on screen (from wTilemap), as rows of 20 characters (letters, digits, spaces)."""
        mem = self.emu.memory(MEMORY_SYSTEM_RAM)
        base = self.L['wTilemap']
        rows = []
        for y in range(18):
            row = ''
            for x in range(20):
                c = int(mem[base + y * 20 + x])
                if 0x80 <= c <= 0x99:
                    row += chr(ord('A') + c - 0x80)
                elif 0xf6 <= c <= 0xff:
                    row += chr(ord('0') + c - 0xf6)
                else:
                    row += ' '
            rows.append(row)
        return '\n'.join(rows)

    def wait_text(self, text, limit=1500, button='b'):
        """Press a button (B by default) until the text appears on screen."""
        self.wait_until(lambda: text in self.screen_text(), limit, button, 'text ' + repr(text))

    def save_ram(self):
        return bytes(self.emu.memory(MEMORY_SAVE_RAM))

    # ---- running ----
    MAX_FRAMES = 120000     # hard stop (about 33 minutes of game time)

    def step(self, buttons=(), frames=1):
        if self.frame >= self.MAX_FRAMES:
            self.shot('max_frames')
            raise RuntimeError('ran out of frames (map %s, pos %s)' % (self.map(), self.pos()))
        for _ in range(frames):
            self.emu.buttons = set(buttons)
            self.emu.run()
            self.frame += 1

    def shot(self, name):
        print('  [%6d] %s: map %s pos %s' % (self.frame, name, self.map(), self.pos()), flush=True)
        path = os.path.join(self.out, '%06d_%s.png' % (self.frame, name))
        self.emu.screenshot(path)
        return path

    def mash(self, frames, button='a'):
        """Tap a button every few frames (advance text)."""
        end = self.frame + frames
        while self.frame < end:
            self.step((button,), 4)
            self.step((), 12)

    def wait_until(self, cond, limit, button='a', what='condition'):
        end = self.frame + limit
        while self.frame < end:
            if cond():
                return
            if button:
                self.step((button,), 4)
                self.step((), 12)
            else:
                self.step((), 1)
        self.shot('timeout')
        raise RuntimeError('timed out waiting for %s at frame %d (map %s, pos %s)'
                           % (what, self.frame, self.map(), self.pos()))

    def wait_map(self, name, limit=3000, button='a'):
        target = self.maps[name]
        self.wait_until(lambda: self.map() == target, limit, button, 'map ' + name)

    def walk(self, direction):
        """Take one step; if blocked (text box, event), press B instead. True if moved."""
        before = (self.map(), self.pos())
        for _ in range(24):
            self.step((direction,), 1)
            if (self.map(), self.pos()) != before:
                self.step((), 8)        # finish the step
                return True
        self.step((), 4)
        self.step(('b',), 4)   # B advances text without talking to anyone
        self.step((), 12)
        return False

    def goto(self, x, y, order='xy', limit=4000):
        """Walk to map coordinates on the current map (straight lines, given axis order)."""
        end = self.frame + limit
        blocked = 0
        while self.frame < end:
            px, py = self.pos()
            if (px, py) == (x, y) or (self.stop_in_battle and self.in_battle()):
                return
            if blocked >= 3:
                # Something (an NPC) is in the way: sidestep, then try again
                for side in (('left', 'right') if order[0] == 'y' else ('up', 'down')):
                    if self.walk(side):
                        break
                self.mash(60, 'b')
                blocked = 0
                continue
            moved = False
            # (fall back to the other axis, eg. after a sidestep)
            for axis in order + ('yx' if order == 'x' else 'xy'):
                if axis == 'x' and px != x:
                    moved = self.walk('right' if x > px else 'left')
                    break
                if axis == 'y' and py != y:
                    moved = self.walk('down' if y > py else 'up')
                    break
            blocked = 0 if moved else blocked + 1
        self.shot('timeout')
        raise RuntimeError('could not reach %s from %s on map %s' % ((x, y), self.pos(), self.map()))

    def face(self, direction):
        self.step((direction,), 3)
        self.step((), 8)

    def close(self):
        self.emu.close()
