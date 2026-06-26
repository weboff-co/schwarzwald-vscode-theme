#!/usr/bin/env python3
"""Generate 128x128 PNG icon for Weboff Schwarzwald VS Code theme."""

import struct
import zlib


def png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    chunk = chunk_type + data
    crc = struct.pack(">I", zlib.crc32(chunk) & 0xFFFFFFFF)
    return struct.pack(">I", len(data)) + chunk + crc


def create_icon(path: str) -> None:
    width = height = 128

    def pixel(x: int, y: int) -> tuple[int, int, int, int]:
        # Rounded rect background: deep forest green
        margin = 8
        radius = 24
        cx = max(margin, min(x, width - margin - 1))
        cy = max(margin, min(y, height - margin - 1))
        inside = margin <= x < width - margin and margin <= y < height - margin
        if not inside:
            return (0, 0, 0, 0)

        # Simple rounded corner mask
        corners = [
            (margin + radius, margin + radius),
            (width - margin - radius, margin + radius),
            (margin + radius, height - margin - radius),
            (width - margin - radius, height - margin - radius),
        ]
        for cx_c, cy_c in corners:
            if (x < margin + radius or x >= width - margin - radius) and (
                y < margin + radius or y >= height - margin - radius
            ):
                if (x - cx_c) ** 2 + (y - cy_c) ** 2 > radius**2:
                    return (0, 0, 0, 0)

        bg = (10, 16, 12, 255)

        # Gold "W" letterform (simplified geometric)
        letter_points = [
            (36, 88), (48, 44), (58, 72), (68, 44), (80, 88), (74, 88),
            (66, 56), (58, 82), (50, 56), (42, 88),
        ]
        gold = (212, 184, 74, 255)

        # Point-in-polygon for W
        inside_w = False
        j = len(letter_points) - 1
        for i, (xi, yi) in enumerate(letter_points):
            xj, yj = letter_points[j]
            if ((yi > y) != (yj > y)) and (
                x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi
            ):
                inside_w = not inside_w
            j = i

        # Thicken W with proximity
        min_dist = min(
            ((x - px) ** 2 + (y - py) ** 2) ** 0.5 for px, py in letter_points
        )
        if inside_w or min_dist < 6:
            return gold

        # Subtle gold accent line at bottom
        if 96 <= y <= 100 and 28 <= x <= 100:
            return (184, 149, 46, 180)

        return bg

    raw = b""
    for y in range(height):
        raw += b"\x00"
        for x in range(width):
            raw += bytes(pixel(x, y))

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += png_chunk(b"IHDR", ihdr)
    png += png_chunk(b"IDAT", zlib.compress(raw, 9))
    png += png_chunk(b"IEND", b"")

    with open(path, "wb") as f:
        f.write(png)


if __name__ == "__main__":
    create_icon("icon.png")
    print("Created icon.png")
