"""Compose the three capability-level panel sheets into one compact grid figure.

The three source sheets (notification, identification, interaction) each contain
the same six device conditions laid out 2 columns x 3 rows. This script slices
those 18 panels out and re-lays them as a 6 (device) x 3 (capability) grid, so
that all eighteen device-by-capability cells fit in a single figure instead of
three full-width ones. No panel content is altered.
"""

from PIL import Image, ImageDraw, ImageFont

FIGDIR = "../1_Paper/LaTeX_Source/figures"
SRC = {
    "Notification": f"{FIGDIR}/fig-notification.png",
    "Identification": f"{FIGDIR}/fig-identification.png",
    "Interaction": f"{FIGDIR}/fig-interaction.png",
}
LEVELS = ["Notification", "Identification", "Interaction"]

# Panel crop boxes within each 2400x1635 source sheet, in device order.
COLS = [(10, 1200), (1210, 2400)]
ROWS = [(90, 580), (605, 1100), (1120, 1615)]
DEVICE_ORDER = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]

CELL_W, CELL_H = 1190, 495
GAP, MARGIN, HEADER_H = 18, 18, 84
INK = (31, 41, 51)
RULE = (200, 206, 211)


def load_font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def slice_panels(path):
    """Return the six device panels of one capability sheet, in device order."""
    sheet = Image.open(path).convert("RGB")
    panels = []
    for r, c in DEVICE_ORDER:
        y0, y1 = ROWS[r]
        x0, x1 = COLS[c]
        panels.append(sheet.crop((x0, y0, x1, y1)).resize((CELL_W, CELL_H),
                                                          Image.LANCZOS))
    return panels


def main():
    columns = [slice_panels(SRC[level]) for level in LEVELS]

    width = MARGIN * 2 + 3 * CELL_W + 2 * GAP
    height = MARGIN * 2 + HEADER_H + 6 * CELL_H + 5 * GAP
    canvas = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(canvas)
    font = load_font(52)

    for ci, level in enumerate(LEVELS):
        x = MARGIN + ci * (CELL_W + GAP)
        draw.text((x + CELL_W // 2, MARGIN + HEADER_H // 2), level,
                  fill=INK, font=font, anchor="mm")
        draw.line([(x, MARGIN + HEADER_H - 8), (x + CELL_W, MARGIN + HEADER_H - 8)],
                  fill=RULE, width=3)

    for ri in range(6):
        for ci in range(3):
            x = MARGIN + ci * (CELL_W + GAP)
            y = MARGIN + HEADER_H + ri * (CELL_H + GAP)
            canvas.paste(columns[ci][ri], (x, y))

    canvas.save(f"{FIGDIR}/fig-conditions-grid.png", optimize=True)
    print("wrote", f"{FIGDIR}/fig-conditions-grid.png", canvas.size)


if __name__ == "__main__":
    main()
