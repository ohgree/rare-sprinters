import subprocess
import sys
from pathlib import Path

SIZE = 256
COLUMNS = 25
ROWS = 20
PITCH = 8
DOT_RADIUS = 2.2
GRID_TOP = 30
SPRINTER = (17, 7)
SPRINTER_RADIUS = 2.8
GLOW_RADIUS = 15

BACKGROUND = "#15171a"
CROWD = "#474f46"
RED = "#ff3b30"
TEXT = "#ebe8e1"


def draw() -> str:
    left = (SIZE - (COLUMNS - 1) * PITCH) / 2
    crowd = "".join(
        f'<circle cx="{left + column * PITCH}" cy="{GRID_TOP + row * PITCH}" r="{DOT_RADIUS}" fill="{CROWD}"/>'
        for row in range(ROWS)
        for column in range(COLUMNS)
        if (column, row) != SPRINTER
    )
    x = left + SPRINTER[0] * PITCH
    y = GRID_TOP + SPRINTER[1] * PITCH

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">
<defs><radialGradient id="glow"><stop offset="0" stop-color="{RED}" stop-opacity="0.55"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient></defs>
<rect width="{SIZE}" height="{SIZE}" fill="{BACKGROUND}"/>
{crowd}
<circle cx="{x}" cy="{y}" r="{GLOW_RADIUS}" fill="url(#glow)"/>
<circle cx="{x}" cy="{y}" r="{SPRINTER_RADIUS}" fill="{RED}"/>
<text x="{SIZE / 2}" y="222" text-anchor="middle" font-family="Helvetica Neue" font-weight="bold" font-size="20" letter-spacing="1.5" fill="{TEXT}">RARE SPRINTERS</text>
</svg>"""


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent.parent / "preview.png"

    subprocess.run(
        ["rsvg-convert", "-w", str(SIZE), "-h", str(SIZE), "-o", str(output)],
        input=draw().encode(),
        check=True,
    )


main()
