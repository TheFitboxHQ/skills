"""Shared visual assets for the scaffold erector lesson (PDF + video)."""
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/opentype/inter/"
INK = (17, 17, 17); Y = (255, 196, 0); GREY = (110, 110, 110); PAPER = (255, 255, 255); STEEL = (70, 78, 88); TIMBER = (196, 140, 72); RED = (204, 40, 40)
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)

def stripes(d, x0, y0, x1, y1, w=40):
    d.rectangle([x0, y0, x1, y1], fill=Y)
    for x in range(x0 - (y1 - y0), x1, w * 2):
        d.polygon([(x, y1), (x + w, y1), (x + w + (y1 - y0), y0), (x + (y1 - y0), y0)], fill=INK)
    d.rectangle([x1, y0, x1 + 3000, y1], fill=PAPER)  # trim overflow (caller places at right edge)

def scaffold_diagram(path, W=1800, H=1500, labels=True):
    im = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(im)
    g = H - 120  # ground
    d.rectangle([0, g, W, H], fill=(225, 220, 210))
    xs = [260, 640, 1020]; lifts = [g - 300, g - 600, g - 900]; top = g - 1210
    # building wall
    d.rectangle([1250, 120, W, g], fill=(232, 232, 232)); d.text((1500, g - 70), "BUILDING", font=font("Bold", 36), fill=GREY)
    for x in xs:  # sole boards, base plates, standards
        d.rectangle([x - 70, g - 22, x + 70, g], fill=TIMBER)
        d.rectangle([x - 34, g - 34, x + 34, g - 22], fill=INK)
        d.rectangle([x - 9, top, x + 9, g - 34], fill=STEEL)
    for y in lifts:  # ledgers + boards
        d.rectangle([xs[0] - 30, y - 8, xs[-1] + 30, y + 8], fill=STEEL)
    yb = lifts[2]
    d.rectangle([xs[0], yb - 30, xs[-1], yb - 8], fill=TIMBER)                 # boards on top lift
    d.rectangle([xs[0], yb - 62, xs[-1], yb - 30], outline=INK, width=0, fill=(230, 180, 110))  # toe board
    d.rectangle([xs[0] - 30, yb - 290, xs[-1] + 30, yb - 276], fill=Y)          # guardrail
    d.rectangle([xs[0] - 30, yb - 175, xs[-1] + 30, yb - 163], fill=Y)          # mid rail
    d.line([xs[0], g - 40, xs[1], lifts[0]], fill=INK, width=10)               # bracing
    d.line([xs[1], lifts[0], xs[2], lifts[1]], fill=INK, width=10)
    d.line([xs[2], lifts[1] - 4, 1250, lifts[1] - 4], fill=RED, width=12)      # tie
    d.rectangle([1236, lifts[1] - 22, 1262, lifts[1] + 14], fill=RED)
    if labels:
        L = [("Standard (upright)", xs[0], lifts[0] + 150, 30, lifts[0] + 150),
             ("Ledger", xs[1] + 120, lifts[1], 1300, lifts[1] + 80),
             ("Platform boards", (xs[1] + xs[2]) // 2, yb - 20, 1300, yb + 60),
             ("Toe board", xs[2] - 60, yb - 46, 1300, yb - 120),
             ("Guardrail", xs[2] - 40, yb - 283, 1300, yb - 330),
             ("Mid rail", xs[1] + 200, yb - 169, 1300, yb - 225),
             ("Bracing", (xs[0] + xs[1]) // 2, (g - 40 + lifts[0]) // 2, 30, lifts[0] - 60),
             ("Tie to building", 1150, lifts[1] - 4, 1300, lifts[1] - 70),
             ("Base plate", xs[1] + 34, g - 28, 1300, g - 180),
             ("Sole board", xs[2] + 70, g - 11, 1300, g - 110)]
        f = font("Bold", 30)
        for t, px, py, lx, ly in L:
            tw = d.textlength(t, font=f)
            bx = lx if lx < 600 else lx
            d.line([px, py, bx + (tw + 30 if lx < 600 else 0), ly + 22], fill=INK, width=3)
            d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=INK)
            d.rectangle([bx, ly, bx + tw + 30, ly + 46], fill=INK)
            d.text((bx + 15, ly + 6), t, font=f, fill=PAPER)
    im.save(path)

def icon(path, kind, S=400):
    im = Image.new("RGB", (S, S), INK); d = ImageDraw.Draw(im); c = S // 2
    if kind == "parts":
        for x in (110, 290): d.rectangle([x - 12, 60, x + 12, 340], fill=Y)
        for y in (120, 230, 330): d.rectangle([80, y - 10, 320, y + 10], fill=PAPER)
    elif kind == "base":
        d.rectangle([60, 290, 340, 330], fill=(196, 140, 72)); d.rectangle([150, 255, 250, 290], fill=PAPER); d.rectangle([188, 60, 212, 255], fill=Y)
    elif kind == "erect":
        for i in range(3): d.rectangle([90 + i * 80, 300 - i * 80, 170 + i * 80, 320 - i * 80], fill=Y)
        d.polygon([(300, 70), (340, 130), (260, 130)], fill=PAPER)
    elif kind == "harness":
        d.ellipse([150, 50, 250, 150], fill=PAPER); d.line([200, 150, 200, 280], fill=PAPER, width=26)
        d.line([200, 180, 120, 250], fill=PAPER, width=20); d.line([200, 180, 280, 250], fill=PAPER, width=20)
        d.line([200, 280, 140, 360], fill=PAPER, width=22); d.line([200, 280, 260, 360], fill=PAPER, width=22)
        d.line([200, 160, 330, 40], fill=Y, width=12)
    elif kind == "tag":
        d.rounded_rectangle([110, 70, 290, 340], 16, fill=(40, 160, 70)); d.ellipse([180, 95, 220, 135], fill=INK)
        d.line([150, 230, 190, 270, 260, 180], fill=PAPER, width=22)
    elif kind == "helmet":
        d.pieslice([70, 90, 330, 350], 180, 360, fill=Y); d.rectangle([50, 210, 350, 240], fill=Y); d.rectangle([185, 95, 215, 210], fill=(220, 168, 0))
    im.save(path)

if __name__ == "__main__":
    import sys, os
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    scaffold_diagram(f"{o}/diagram.png")
    scaffold_diagram(f"{o}/diagram_plain.png", labels=False)
    for k in ["parts", "base", "erect", "harness", "tag", "helmet"]: icon(f"{o}/i_{k}.png", k)
