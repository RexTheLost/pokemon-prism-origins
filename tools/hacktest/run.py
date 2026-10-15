#!/usr/bin/env python3
"""
Run a ROM headlessly (SameBoy core, see retro.py) with scripted joypad input and save
screenshots. Used to check the hack.

Usage: run.py ROM FRAMES OUT_DIR [--inputs FILE] [--shots F1,F2,...] [--every N]
Input file lines: "FRAME BUTTON [HOLD]" (emulator frames; buttons a b select start up down
left right; HOLD defaults to 4).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from retro import Retro  # noqa: E402


def load_inputs(path):
    events = []
    if path:
        for ln in open(path, encoding='utf-8'):
            ln = ln.split('#', 1)[0].split()
            if ln:
                start = int(ln[0])
                events.append((start, start + (int(ln[2]) if len(ln) > 2 else 4), ln[1].lower()))
    return events


def run(rom, frames, events, on_frame, core='sameboy'):
    emu = Retro(rom, core=core)
    try:
        for frame in range(1, frames + 1):
            emu.buttons = {b for s, e, b in events if s <= frame < e}
            emu.run()
            if on_frame(frame, emu) is False:
                break
    finally:
        emu.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rom')
    ap.add_argument('frames', type=int)
    ap.add_argument('out')
    ap.add_argument('--inputs')
    ap.add_argument('--shots', default='')
    ap.add_argument('--every', type=int, default=0)
    ap.add_argument('--core', default='sameboy')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    shots = {int(x) for x in a.shots.split(',') if x} | {a.frames}

    def on_frame(frame, emu):
        if frame in shots or (a.every and frame % a.every == 0):
            emu.screenshot(os.path.join(a.out, 'f%06d.png' % frame))
    run(a.rom, a.frames, load_inputs(a.inputs), on_frame, a.core)


if __name__ == '__main__':
    main()
