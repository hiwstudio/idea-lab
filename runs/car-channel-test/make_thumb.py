import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 720
RED = (255, 38, 22)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

im = Image.open("thumb_base.png").convert("RGB")

# --- blur the other vehicle's licence plate (real vehicle, real person) ---
plate = (938, 262, 1044, 304)
region = im.crop(plate).filter(ImageFilter.GaussianBlur(14))
im.paste(region, plate)

d = ImageDraw.Draw(im)

# --- red arrow pointing at the overtaken car ---
def arrow(draw, tail, tip, shaft=30, head_w=94, head_l=80,
          fill=RED, outline=BLACK, ow=6):
    tx, ty = tail; px, py = tip
    dx, dy = px - tx, py - ty
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L          # unit along arrow
    nx, ny = -uy, ux                 # unit perpendicular
    bx, by = px - ux * head_l, py - uy * head_l   # base of head
    s, hw = shaft / 2, head_w / 2
    pts = [
        (tx + nx * s, ty + ny * s),
        (bx + nx * s, by + ny * s),
        (bx + nx * hw, by + ny * hw),
        (px, py),
        (bx - nx * hw, by - ny * hw),
        (bx - nx * s, by - ny * s),
        (tx - nx * s, ty - ny * s),
    ]
    draw.polygon(pts, fill=fill, outline=outline, width=ow)

arrow(d, tail=(596, 392), tip=(788, 258))

# --- text: 2 lines, heavy, left side, clear of progress bar + timestamp ---
f = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", 132)

def line(draw, xy, text, fill):
    draw.text(xy, text, font=f, fill=fill, stroke_width=9, stroke_fill=BLACK)
    return draw.textlength(text, font=f)

line(d, (54, 352), "SKILL", WHITE)
x = 54
x += line(d, (x, 476), "OR ", WHITE)
line(d, (x, 476), "LUCK?", RED)

im.save("thumb_v1.png")
im.convert("RGB").save("thumb_v1.jpg", quality=92)

# mandatory legibility check: does it read at browse size?
im.resize((168, 94), Image.LANCZOS).resize((504, 282), Image.NEAREST).save("thumb_v1_smallcheck.png")
print("saved thumb_v1.png / .jpg")
