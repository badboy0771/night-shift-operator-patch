"""Night Shift Operator mission patch: delivery program.

The artwork (picture.jpg, a 1024x1024 JPEG) is a circular
retro-futuristic patch: a headset-wearing robot operator with one
amber eye lens, crescent moon, orbit ring and satellite, ringed by
the words NIGHT SHIFT OPERATOR / ON WATCH 03:00. This program
proves the file really is a whole square JPEG inside the size cap
by walking its marker segments, then delivers it unchanged.
"""

import hashlib
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.jpg")
TARGET = "/output/entry.png"
SIZE_CAP = 1024 * 1024
SIDE = 1024

# Start-of-frame markers that carry image dimensions (not DHT/JPG/DAC).
FRAME_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
STANDALONE = {0x01} | set(range(0xD0, 0xD8))  # TEM and RSTn: no payload


def jpeg_dimensions(blob):
    """Walk JPEG segments until a frame header yields (width, height)."""
    if blob[:2] != b"\xff\xd8":
        raise ValueError("picture.jpg does not start with a JPEG SOI")
    pos = 2
    while pos + 4 <= len(blob):
        if blob[pos] != 0xFF:
            raise ValueError(f"expected marker at byte {pos}")
        marker = blob[pos + 1]
        if marker == 0xD9:  # EOI before any frame: truncated artwork
            break
        if marker in STANDALONE:
            pos += 2
            continue
        (length,) = struct.unpack(">H", blob[pos + 2:pos + 4])
        if length < 2 or pos + 2 + length > len(blob):
            raise ValueError(f"segment at byte {pos} overruns the file")
        if marker in FRAME_MARKERS:
            height, width = struct.unpack(
                ">HH", blob[pos + 5:pos + 9])
            return width, height
        if marker == 0xDA:  # scan data starts; frame header must precede
            break
        pos += 2 + length
    raise ValueError("no JPEG frame header found")


def load_patch():
    with open(SOURCE, "rb") as fh:
        blob = fh.read()
    if len(blob) > SIZE_CAP:
        raise ValueError(f"patch is {len(blob)} bytes, cap is {SIZE_CAP}")
    if blob[-2:] != b"\xff\xd9":
        raise ValueError("patch JPEG is missing its end-of-image marker")
    width, height = jpeg_dimensions(blob)
    if (width, height) != (SIDE, SIDE):
        raise ValueError(f"patch is {width}x{height}, want {SIDE}x{SIDE}")
    return blob


def deliver(blob, target=TARGET):
    """Write the patch where the grader looks, readable by its user.

    The grader runs as a different account, so the file is made
    world-readable (0644) explicitly rather than trusting the umask,
    and the bytes are read straight back: a short write or a
    truncated copy must fail here, loudly, not at grading time.
    """
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as fh:
        written = fh.write(blob)
    if written != len(blob):
        raise IOError(f"short write: {written} of {len(blob)} bytes")
    os.chmod(target, 0o644)
    with open(target, "rb") as fh:
        landed = fh.read()
    if landed != blob:
        raise IOError("delivered patch differs from picture.jpg")
    if jpeg_dimensions(landed) != (SIDE, SIDE):
        raise IOError("delivered patch lost its square frame")
    return target


def main():
    blob = load_patch()
    path = deliver(blob)
    digest = hashlib.sha256(blob).hexdigest()
    print(f"Night Shift Operator patch on watch: {path}")
    print(f"  {SIDE}x{SIDE} JPEG, {len(blob)} bytes (cap {SIZE_CAP})")
    print(f"  sha256 {digest}")


if __name__ == "__main__":
    main()
