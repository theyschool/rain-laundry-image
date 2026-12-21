"""One Image: Rain Starts the Second the Laundry Goes Out.

A flat 1024x1024 Pillow scene: sunshine on the left half of the yard, one
smug rain cloud parked exactly over the clothesline on the right, the first
fat drops already spotting the white shirt, and the owner sprinting in with
the basket. Writes /output/entry.png (entry.png when run locally).
"""

import os

from PIL import Image, ImageDraw

W = H = 1024

SUNNY = (190, 226, 242)
GREY = (148, 168, 186)
SUN = (250, 196, 64)
CLOUD = (86, 100, 118)
CLOUD_DARK = (66, 78, 96)
GRASS = (96, 168, 92)
GRASS_DARK = (74, 140, 74)
INK = (38, 42, 54)
WHITE = (255, 255, 255)
RAIN = (70, 120, 190)
WOOD = (130, 88, 54)


def shirt(d, cx, top, color):
    """A T-shirt hanging from the line by two pegs."""
    d.polygon([(cx - 62, top + 26), (cx - 118, top + 92), (cx - 66, top + 128),
               (cx - 62, top + 238), (cx + 62, top + 238), (cx + 62, top + 128),
               (cx + 118, top + 92), (cx + 62, top + 26)], fill=color)
    d.arc([cx - 34, top + 6, cx + 34, top + 62], 0, 180, fill=color, width=16)
    for dx in (-48, 48):
        d.rounded_rectangle([cx + dx - 8, top - 16, cx + dx + 8, top + 30], 5, fill=(240, 170, 60))


def pants(d, cx, top, color):
    d.rectangle([cx - 58, top + 18, cx + 58, top + 66], fill=color)
    d.polygon([(cx - 58, top + 66), (cx - 6, top + 66), (cx - 14, top + 252), (cx - 62, top + 252)], fill=color)
    d.polygon([(cx + 6, top + 66), (cx + 58, top + 66), (cx + 62, top + 252), (cx + 14, top + 252)], fill=color)
    for dx in (-44, 44):
        d.rounded_rectangle([cx + dx - 8, top - 16, cx + dx + 8, top + 30], 5, fill=(240, 170, 60))


def dress(d, cx, top, color):
    d.polygon([(cx - 40, top + 20), (cx + 40, top + 20), (cx + 88, top + 248),
               (cx - 88, top + 248)], fill=color)
    d.rectangle([cx - 46, top + 104, cx + 46, top + 128], fill=WHITE)
    for dx in (-32, 32):
        d.rounded_rectangle([cx + dx - 8, top - 16, cx + dx + 8, top + 30], 5, fill=(240, 170, 60))


def towel(d, cx, top, color, stripe):
    d.rectangle([cx - 66, top + 16, cx + 66, top + 220], fill=color)
    d.rectangle([cx - 66, top + 176, cx + 66, top + 198], fill=stripe)
    for dx in (-50, 50):
        d.rounded_rectangle([cx + dx - 8, top - 16, cx + dx + 8, top + 30], 5, fill=(240, 170, 60))


def owner(d, cx, ground):
    """The owner mid-sprint, basket in hand, staring up at the cloud."""
    # running legs
    d.line([cx - 8, ground - 150, cx - 92, ground - 58], fill=INK, width=34)
    d.line([cx + 16, ground - 150, cx + 96, ground - 96], fill=INK, width=34)
    d.ellipse([cx - 122, ground - 76, cx - 66, ground - 40], fill=(206, 52, 58))
    d.ellipse([cx + 78, ground - 118, cx + 134, ground - 82], fill=(206, 52, 58))
    # torso leaning into the run
    d.polygon([(cx - 58, ground - 330), (cx + 44, ground - 352),
               (cx + 62, ground - 140), (cx - 44, ground - 128)], fill=(44, 128, 128))
    # back arm pumping, front arm reaching for the shirt
    d.line([cx - 40, ground - 310, cx - 118, ground - 220], fill=(44, 128, 128), width=30)
    d.line([cx + 40, ground - 330, cx + 138, ground - 408], fill=(44, 128, 128), width=30)
    d.ellipse([cx + 124, ground - 430, cx + 162, ground - 392], fill=(240, 196, 160))
    # head: wide eyes up at the cloud, open mouth
    d.ellipse([cx - 52, ground - 470, cx + 56, ground - 362], (240, 196, 160))
    d.pieslice([cx - 56, ground - 478, cx + 60, ground - 370], 180, 345, fill=(70, 48, 34))
    d.ellipse([cx + 8, ground - 436, cx + 34, ground - 404], WHITE)
    d.ellipse([cx + 18, ground - 436, cx + 34, ground - 420], INK)
    d.ellipse([cx + 16, ground - 392, cx + 44, ground - 362], (150, 60, 50))
    # laundry basket trailing behind, one sock escaping
    d.polygon([(cx - 218, ground - 250), (cx - 92, ground - 250),
               (cx - 112, ground - 150), (cx - 198, ground - 150)], fill=(240, 170, 60))
    for i in range(4):
        x = cx - 202 + i * 30
        d.line([x, ground - 244, x + 8, ground - 158], fill=(200, 132, 36), width=7)
    d.ellipse([cx - 210, ground - 286, cx - 150, ground - 240], WHITE)
    d.ellipse([cx - 164, ground - 292, cx - 104, ground - 242], (120, 170, 230))
    d.polygon([(cx - 252, ground - 318), (cx - 224, ground - 330),
               (cx - 216, ground - 282), (cx - 240, ground - 272)], fill=(206, 52, 58))


def main():
    img = Image.new("RGB", (W, H), SUNNY)
    d = ImageDraw.Draw(img)
    # sky split: sunshine left, rain grey right, hard edge over the line
    d.rectangle([560, 0, W, 820], fill=GREY)
    d.polygon([(560, 0), (640, 0), (560, 820), (480, 820)], fill=(168, 196, 210))
    # sun with rays, top left, still shining on the dry half
    for dx, dy in ((-120, 0), (120, 0), (0, -120), (-86, -86), (86, -86), (-86, 86), (86, 86)):
        d.line([150 + dx * 0.72, 150 + dy * 0.72, 150 + dx, 150 + dy], fill=SUN, width=16)
    d.ellipse([82, 82, 218, 218], fill=SUN)
    d.ellipse([118, 132, 140, 154], fill=INK)
    d.ellipse([164, 132, 186, 154], fill=INK)
    d.arc([122, 140, 182, 196], 15, 165, fill=INK, width=8)
    # the one cloud, parked over the laundry
    for box in ([560, 92, 790, 252], [680, 56, 950, 252], [820, 104, 1010, 252]):
        d.ellipse(box, fill=CLOUD)
    d.rounded_rectangle([576, 180, 996, 262], 40, fill=CLOUD)
    d.rounded_rectangle([576, 226, 996, 262], 18, fill=CLOUD_DARK)
    # grass, fence, puddle already forming
    d.rectangle([0, 800, W, H], fill=GRASS)
    d.rectangle([0, 800, W, 828], fill=GRASS_DARK)
    for x in range(24, 1024, 92):
        d.polygon([(x, 806), (x + 20, 752), (x + 40, 806), (x + 40, 852), (x, 852)],
                  fill=(222, 206, 178))
    d.ellipse([600, 928, 920, 986], fill=(140, 180, 205))
    d.ellipse([660, 942, 860, 976], fill=(170, 202, 224))
    # clothesline posts and line
    for x in (86, 938):
        d.line([x, 356, x, 856], fill=WOOD, width=18)
        d.line([x - 44, 392, x + 44, 392], fill=WOOD, width=12)
    d.line([86, 378, 938, 378], fill=INK, width=6)
    # the laundry, left dry to right doomed
    towel(d, 196, 378, (250, 196, 64), (240, 120, 40))
    dress(d, 356, 378, (206, 52, 58))
    shirt(d, 528, 378, WHITE)
    pants(d, 692, 378, (70, 100, 180))
    shirt(d, 848, 378, (96, 178, 150))
    # first fat drops: streaks only under the cloud, splashes on the shirt
    drops = [(600, 320), (668, 300), (724, 336), (786, 306), (846, 330), (908, 302),
             (640, 430), (760, 452), (880, 440), (700, 560), (820, 580), (930, 540),
             (620, 660), (780, 690), (900, 660)]
    for x, y in drops:
        d.line([x, y, x - 14, y + 52], fill=RAIN, width=9)
    for x, y, r in ((500, 470, 17), (548, 530, 13), (516, 580, 11), (700, 520, 12), (852, 500, 12)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(170, 202, 230))
    # a bird on the dry end of the line, watching it happen
    d.ellipse([250, 318, 312, 366], fill=(70, 110, 180))
    d.ellipse([292, 300, 332, 340], fill=(90, 140, 205))
    d.polygon([(330, 316), (356, 324), (330, 334)], fill=(240, 150, 50))
    d.ellipse([312, 314, 324, 326], fill=INK)
    d.polygon([(254, 340), (214, 362), (256, 366)], fill=(52, 86, 145))
    owner(d, 700, 972)
    # one fat drop splashing on his head as he runs
    for dx, dy in ((-30, -18), (-10, -30), (14, -30), (32, -16)):
        d.line([700, 502, 700 + dx, 502 + dy], fill=RAIN, width=8)

    path = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    img.save(path, "PNG")
    print(path, img.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
