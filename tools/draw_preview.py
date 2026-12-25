import subprocess
from pathlib import Path

ROOT = Path(__file__).parent.parent
MOD = ROOT / "Contents" / "mods" / "RareSprinters" / "42"

BACKGROUND = "#15171a"
CROWD = "#474f46"
RED = "#ff3b30"
TEXT = "#ebe8e1"

GLOW = f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{RED}" stop-opacity="0.55"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient></defs>'


def grid(size, columns, rows, pitch, top, radius, sprinter, sprinter_radius, glow_radius):
    left = (size - (columns - 1) * pitch) / 2
    crowd = "".join(
        f'<circle cx="{left + column * pitch}" cy="{top + row * pitch}" r="{radius}" fill="{CROWD}"/>'
        for row in range(rows)
        for column in range(columns)
        if (column, row) != sprinter
    )
    x = left + sprinter[0] * pitch
    y = top + sprinter[1] * pitch

    return (
        f'<rect width="{size}" height="{size}" fill="{BACKGROUND}"/>'
        f"{crowd}"
        f'<circle cx="{x}" cy="{y}" r="{glow_radius}" fill="url(#glow)"/>'
        f'<circle cx="{x}" cy="{y}" r="{sprinter_radius}" fill="{RED}"/>'
    )


def svg(size, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">{GLOW}{body}</svg>'


def poster():
    title = f'<text x="128" y="222" text-anchor="middle" font-family="Helvetica Neue" font-weight="bold" font-size="20" letter-spacing="1.5" fill="{TEXT}">RARE SPRINTERS</text>'

    return svg(256, grid(256, 25, 20, 8, 30, 2.2, (17, 7), 2.8, 15) + title)


def icon():
    return svg(64, grid(64, 5, 5, 11, 10, 3.2, (3, 1), 3.8, 13))


def render(image, pixels, output):
    subprocess.run(
        ["rsvg-convert", "-w", str(pixels), "-h", str(pixels), "-o", str(output)],
        input=image.encode(),
        check=True,
    )


render(poster(), 256, ROOT / "preview.png")
render(poster(), 512, MOD / "poster.png")
render(icon(), 64, MOD / "icon.png")
