"""
Minimal headless libretro host (ctypes), used by romtest.py to run ROMs on an
accurate emulator core (SameBoy by default) with scripted input.

Only what the tests need is implemented: video capture, joypad input,
memory access (WRAM / SRAM / VRAM) and save states. Audio is discarded.
"""
import ctypes as C
import os

import numpy as np

# Environment commands
ENV_GET_CAN_DUPE = 3
ENV_GET_SYSTEM_DIRECTORY = 9
ENV_SET_PIXEL_FORMAT = 10
ENV_GET_VARIABLE = 15
ENV_GET_VARIABLE_UPDATE = 17
ENV_GET_SAVE_DIRECTORY = 31
ENV_GET_INPUT_BITMASKS = 51
ENV_SET_MEMORY_MAPS = 36

PIXEL_0RGB1555, PIXEL_XRGB8888, PIXEL_RGB565 = 0, 1, 2

MEMORY_SAVE_RAM = 0
MEMORY_SYSTEM_RAM = 2
MEMORY_VIDEO_RAM = 3

JOYPAD = {'b': 0, 'select': 2, 'start': 3, 'up': 4, 'down': 5, 'left': 6, 'right': 7, 'a': 8}
DEVICE_JOYPAD = 1


class GameInfo(C.Structure):
    _fields_ = [('path', C.c_char_p), ('data', C.c_void_p), ('size', C.c_size_t), ('meta', C.c_char_p)]


class MemoryDescriptor(C.Structure):
    _fields_ = [('flags', C.c_uint64), ('ptr', C.c_void_p), ('offset', C.c_size_t), ('start', C.c_size_t),
                ('select', C.c_size_t), ('disconnect', C.c_size_t), ('len', C.c_size_t), ('addrspace', C.c_char_p)]


class MemoryMap(C.Structure):
    _fields_ = [('descriptors', C.POINTER(MemoryDescriptor)), ('num_descriptors', C.c_uint)]


class Variable(C.Structure):
    _fields_ = [('key', C.c_char_p), ('value', C.c_char_p)]


ENV_CB = C.CFUNCTYPE(C.c_bool, C.c_uint, C.c_void_p)
VIDEO_CB = C.CFUNCTYPE(None, C.c_void_p, C.c_uint, C.c_uint, C.c_size_t)
AUDIO_CB = C.CFUNCTYPE(None, C.c_int16, C.c_int16)
AUDIO_BATCH_CB = C.CFUNCTYPE(C.c_size_t, C.c_void_p, C.c_size_t)
POLL_CB = C.CFUNCTYPE(None)
STATE_CB = C.CFUNCTYPE(C.c_int16, C.c_uint, C.c_uint, C.c_uint, C.c_uint)

CORES_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'tools', 'libretro'))


class Retro:
    def __init__(self, rom, core='sameboy', options=None, workdir=None):
        path = core if core.endswith('.dll') else os.path.join(
            os.environ.get('LIBRETRO_CORES', CORES_DIR), core + '_libretro.dll')
        self.lib = C.CDLL(path)
        self.options = {k.encode(): v.encode() for k, v in (options or {}).items()}
        self._optbufs = {}
        self.pixel_format = PIXEL_0RGB1555
        self.frame = None
        self.buttons = set()
        self.memory_map = []        # (start, length, pointer) from the core's memory map, if it gives one
        self.workdir = os.path.abspath(workdir or os.path.dirname(os.path.abspath(rom)))
        self._dirbuf = C.c_char_p(self.workdir.encode())

        # Keep callback objects alive for the lifetime of the core
        self._cbs = [ENV_CB(self._env), VIDEO_CB(self._video), AUDIO_CB(lambda l, r: None),
                     AUDIO_BATCH_CB(lambda d, n: n), POLL_CB(lambda: None), STATE_CB(self._input)]
        L = self.lib
        L.retro_set_environment(self._cbs[0])
        L.retro_set_video_refresh(self._cbs[1])
        L.retro_set_audio_sample(self._cbs[2])
        L.retro_set_audio_sample_batch(self._cbs[3])
        L.retro_set_input_poll(self._cbs[4])
        L.retro_set_input_state(self._cbs[5])
        L.retro_init()

        with open(rom, 'rb') as f:
            self._rom = f.read()
        self._rombuf = C.create_string_buffer(self._rom, len(self._rom))
        info = GameInfo(os.path.abspath(rom).encode(), C.cast(self._rombuf, C.c_void_p), len(self._rom), None)
        if not L.retro_load_game(C.byref(info)):
            raise RuntimeError('core failed to load ' + rom)

        L.retro_get_memory_data.restype = C.c_void_p
        L.retro_get_memory_size.restype = C.c_size_t
        L.retro_serialize_size.restype = C.c_size_t
        L.retro_serialize.restype = C.c_bool
        L.retro_unserialize.restype = C.c_bool

        # The core fills RAM with random values at power-on (like real
        # hardware). Clear it so runs are repeatable and comparable.
        # (Only for SameBoy: mGBA's reported memory regions crash when written here.)
        for kind in ((MEMORY_SYSTEM_RAM, MEMORY_VIDEO_RAM) if 'sameboy' in path else ()):
            mem = self.memory(kind)
            if mem is not None:
                mem[:] = 0

    # ---- callbacks ----
    def _env(self, cmd, data):
        cmd &= 0xffff
        if cmd == ENV_SET_PIXEL_FORMAT:
            self.pixel_format = C.cast(data, C.POINTER(C.c_int)).contents.value
            return True
        if cmd in (ENV_GET_SYSTEM_DIRECTORY, ENV_GET_SAVE_DIRECTORY):
            C.cast(data, C.POINTER(C.c_char_p))[0] = self._dirbuf
            return True
        if cmd == ENV_GET_CAN_DUPE:
            C.cast(data, C.POINTER(C.c_bool))[0] = True
            return True
        if cmd == ENV_GET_VARIABLE:
            var = C.cast(data, C.POINTER(Variable)).contents
            val = self.options.get(var.key)
            if val is None:
                return False
            buf = self._optbufs.setdefault(val, C.c_char_p(val))
            var.value = buf.value
            return True
        if cmd == ENV_SET_MEMORY_MAPS:
            mm = C.cast(data, C.POINTER(MemoryMap)).contents
            for i in range(mm.num_descriptors):
                d = mm.descriptors[i]
                if d.ptr and d.len:
                    self.memory_map.append((d.start, d.len, d.ptr + d.offset))
            return True
        if cmd == ENV_GET_VARIABLE_UPDATE:
            C.cast(data, C.POINTER(C.c_bool))[0] = False
            return True
        return False

    def _video(self, data, width, height, pitch):
        if not data:        # duped frame: keep the previous one
            return
        if self.pixel_format == PIXEL_XRGB8888:
            buf = np.ctypeslib.as_array(C.cast(data, C.POINTER(C.c_uint32)), (height, pitch // 4))
            px = buf[:, :width]
            r, g, b = (px >> 16) & 0xff, (px >> 8) & 0xff, px & 0xff
        else:
            buf = np.ctypeslib.as_array(C.cast(data, C.POINTER(C.c_uint16)), (height, pitch // 2))
            px = buf[:, :width].astype(np.uint32)
            if self.pixel_format == PIXEL_RGB565:
                r, g, b = (px >> 11) & 0x1f, (px >> 5) & 0x3f, px & 0x1f
                r, g, b = r << 3, g << 2, b << 3
            else:
                r, g, b = ((px >> 10) & 0x1f) << 3, ((px >> 5) & 0x1f) << 3, (px & 0x1f) << 3
        self.frame = np.stack([r, g, b], axis=-1).astype(np.uint8)

    def _input(self, port, device, index, id_):
        if port != 0 or device != DEVICE_JOYPAD:
            return 0
        if id_ == 256:      # RETRO_DEVICE_ID_JOYPAD_MASK
            return sum(1 << JOYPAD[b] for b in self.buttons)
        return 1 if any(JOYPAD[b] == id_ for b in self.buttons) else 0

    # ---- API ----
    def run(self, frames=1):
        for _ in range(frames):
            self.lib.retro_run()

    def memory(self, kind):
        ptr = self.lib.retro_get_memory_data(kind)
        size = self.lib.retro_get_memory_size(kind)
        if not ptr or not size:
            return None
        return np.ctypeslib.as_array(C.cast(ptr, C.POINTER(C.c_uint8)), (size,))

    def bus(self, address, size=1):
        """bytes at a system bus address (e.g. GBA 0x02000000 EWRAM), from the core's memory map"""
        for start, length, ptr in self.memory_map:
            if start <= address and address + size <= start + length:
                return np.ctypeslib.as_array(C.cast(ptr + address - start, C.POINTER(C.c_uint8)), (size,))
        raise KeyError('address %x not in the memory map' % address)

    def save_state(self):
        size = self.lib.retro_serialize_size()
        buf = C.create_string_buffer(size)
        if not self.lib.retro_serialize(buf, size):
            raise RuntimeError('serialize failed')
        return buf.raw

    def load_state(self, data):
        buf = C.create_string_buffer(data, len(data))
        if not self.lib.retro_unserialize(buf, len(data)):
            raise RuntimeError('unserialize failed')

    def screenshot(self, path):
        from PIL import Image
        Image.fromarray(self.frame).save(path)

    def close(self):
        self.lib.retro_unload_game()
        self.lib.retro_deinit()
