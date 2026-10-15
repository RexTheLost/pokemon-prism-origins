#!/usr/bin/env python3
"""
Test helpers: put the player anywhere, with any event flags, without playing there.

teleport(): from the Route 29 snapshot (evolution_test.py), sets event flags, the map and the
coordinates, and has the overworld loop enter the map as after a warp.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from autopilot import Autopilot, ROOT  # noqa: E402
import evolution_test as et  # noqa: E402


def event_numbers():
    out, n = {}, 0
    for ln in open(os.path.join(ROOT, 'constants', 'event_flags.asm'), encoding='utf-8'):
        ln = ln.split(';')[0].strip()
        if ln.startswith('const_def'):
            n = int(ln.split()[1]) if len(ln.split()) > 1 else 0
        elif ln.startswith('const_skip'):
            n += int(ln.split()[1]) if len(ln.split()) > 1 else 1
        elif ln.startswith('const_next'):
            n = int(ln.split()[1])
        elif ln.startswith('const '):
            out[ln.split()[1]] = n
            n += 1
    return out


EVENTS = event_numbers()


def set_event(p, name, on=True):
    n = EVENTS[name]
    mem = p.emu.memory(2)
    addr = p.L['wEventFlags'] + n // 8
    v = int(mem[addr])
    mem[addr] = (v | (1 << (n % 8))) if on else (v & ~(1 << (n % 8)))


def event(p, name):
    n = EVENTS[name]
    return bool(p.ram('wEventFlags', n // 8) >> (n % 8) & 1)


MAPSETUP_WARP, MAPSTATUS_ENTER, SPAWN_N_A = 0xf1, 1, 0xff
H_MAP_ENTRY_METHOD = 0xff9f
# HRAM starts with the OAM DMA routine (ld a, HIGH(wShadowOAM) / ldh [rDMA], a / ...): it marks
# where HRAM is in an emulator save state (the emulator doesn't expose HRAM directly)
DMA_ROUTINE = re.compile(re.escape(bytes.fromhex('3e')) + b'.' + re.escape(bytes.fromhex('e0463e283d20fdc9')), re.S)


def set_hram(p, addr, value):
    state = bytearray(p.emu.save_state())
    m = DMA_ROUTINE.search(bytes(state))
    assert m, 'HRAM not found in the save state'
    state[m.start() + addr - 0xff80] = value
    p.emu.load_state(bytes(state))


def get_hram(p, addr):
    state = bytes(p.emu.save_state())
    m = DMA_ROUTINE.search(state)
    assert m, 'HRAM not found in the save state'
    return state[m.start() + addr - 0xff80]


H_HOURS = 0xff94


def set_hour(p, hour):
    """Shift the game's clock (wStartHour, added to the real-time clock) to about HOUR."""
    now = get_hram(p, H_HOURS)
    mem = p.emu.memory(2)
    mem[p.L['wStartHour']] = (p.ram('wStartHour') + hour - now) % 24


def teleport(rom, sym, out, map_name, x, y, setup=None):
    """An Autopilot standing at (x, y) on map MAP_NAME, from the Route 29 snapshot; setup(p)
    can change RAM (event flags...) first. The map is entered the way a warp enters it (its
    attributes, objects, callbacks and scene scripts), with no warp spawn point."""
    state = et.overworld_snapshot(rom, sym, out)
    p = Autopilot(rom, sym, out)
    p.step((), 2)
    p.emu.load_state(state)
    if setup:
        setup(p)
    group, number = p.maps[map_name]
    mem = p.emu.memory(2)
    for name, v in (('wMapGroup', group), ('wMapNumber', number), ('wXCoord', x), ('wYCoord', y),
                    ('wDefaultSpawnpoint', SPAWN_N_A), ('wMapStatus', MAPSTATUS_ENTER)):
        mem[p.L[name]] = v
    set_hram(p, H_MAP_ENTRY_METHOD, MAPSETUP_WARP)
    p.step((), 240)
    return p
