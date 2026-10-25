#!/usr/bin/env python3
"""Image dimensions without an imaging library.

The brief requires width and height on every img so the page does not jump while the
pictures load. That needs the real pixel dimensions of each file, and the build must not
depend on Pillow being installed. WebP and PNG both carry their dimensions in the first
fifty bytes, so they are read here directly.

    python3 tools/imgdim.py polity/assets/img/01-p04-buxar.webp
"""
import os
import struct
import sys


def webp_size(data):
    if data[:4] != b'RIFF' or data[8:12] != b'WEBP':
        return None
    kind = data[12:16]
    if kind == b'VP8X':
        w = int.from_bytes(data[24:27], 'little') + 1
        h = int.from_bytes(data[27:30], 'little') + 1
        return w, h
    if kind == b'VP8 ':
        # a lossy frame header: dimensions sit after the 3 byte start code and 2 bytes of
        # version and flags, and are 14 bits each
        i = data.find(b'\x9d\x01\x2a')
        if i < 0:
            return None
        w, h = struct.unpack('<HH', data[i + 3:i + 7])
        return w & 0x3fff, h & 0x3fff
    if kind == b'VP8L':
        bits = int.from_bytes(data[21:25], 'little')
        w = (bits & 0x3FFF) + 1
        h = ((bits >> 14) & 0x3FFF) + 1
        return w, h
    return None


def png_size(data):
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        return None
    w, h = struct.unpack('>II', data[16:24])
    return w, h


def size(path):
    """(width, height) of a webp or png, or None if it cannot be read."""
    try:
        with open(path, 'rb') as fh:
            head = fh.read(64)
    except OSError:
        return None
    for fn in (webp_size, png_size):
        got = fn(head)
        if got:
            return got
    return None


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p, size(p))
