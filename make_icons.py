"""
Generate the TRIZ Bench app icon at all sizes needed for a PWA.

Motif: two opposing wedges (a warm 'improve' pole and a cool 'degrade' pole)
driving toward the centre, resolved by a bright node where they meet.
It reads as 'contradiction -> resolution', the heart of TRIZ.
"""
from PIL import Image, ImageDraw

INK   = (33, 30, 26, 255)     # #211E1A  tile / background
WARM  = (200, 123, 35, 255)   # #C87B23  improving pole (amber)
COOL  = (46, 122, 126, 255)   # #2E7A7E  degrading pole (teal)
SPARK = (242, 237, 225, 255)  # #F2EDE1  resolution node (cream)
SS    = 4                     # supersample factor for antialiasing


def draw_motif(draw, S, scale=1.0, cx=None, cy=None):
    """Draw the two wedges + node onto `draw`, centred, at a given scale."""
    if cx is None:
        cx = S / 2
    if cy is None:
        cy = S / 2
    u = S / 512.0 * scale  # unit relative to a 512 master

    # geometry (relative to a 512 master, centred at 256,256)
    def P(x, y):
        return (cx + (x - 256) * u, cy + (y - 256) * u)

    # left warm wedge -> points right toward centre
    draw.polygon([P(112, 150), P(112, 362), P(248, 256)], fill=WARM)
    # right cool wedge -> points left toward centre
    draw.polygon([P(400, 150), P(400, 362), P(264, 256)], fill=COOL)

    # resolution node: a bright disc bridging the two tips
    r = 46 * u
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SPARK)
    # thin ink ring inside the node for a crisp 'cell' feel
    r2 = 30 * u
    draw.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=INK)
    r3 = 17 * u
    draw.ellipse([cx - r3, cy - r3, cx + r3, cy + r3], fill=SPARK)


def make(size, rounded=True, motif_scale=1.0, radius_frac=0.22):
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if rounded:
        rad = int(S * radius_frac)
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=rad, fill=INK)
    else:
        d.rectangle([0, 0, S - 1, S - 1], fill=INK)
    draw_motif(d, S, scale=motif_scale)
    return img.resize((size, size), Image.LANCZOS)


# 'any' icons – rounded tile, motif at full scale
make(512).save("icon-512.png")
make(192).save("icon-192.png")
make(32).save("favicon-32.png")
make(16).save("favicon-16.png")

# maskable icon – full bleed, motif inside the ~80% safe zone
make(512, rounded=False, motif_scale=0.66).save("icon-maskable-512.png")

# apple touch icon – iOS applies its own mask, so full-bleed square
make(180, rounded=False, motif_scale=0.78).save("apple-touch-icon.png")

# a multi-size favicon.ico
ico = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
d = ImageDraw.Draw(ico)
d.rounded_rectangle([0, 0, 255, 255], radius=int(256 * 0.22), fill=INK)
draw_motif(d, 256)
ico.save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

print("icons written")
