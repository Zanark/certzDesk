"""Draw Azure study PNGs for review, offline on Windows. The site uses only the reviewed PNGs."""

import argparse
from functools import lru_cache
from math import cos, degrees, pi, sin
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps


WIDTH, HEIGHT, SCALE = 432, 456, 4
SIZE = (WIDTH * SCALE, HEIGHT * SCALE)
PLATE_TOP, PLATE_HEIGHT = 163, 122
REGULAR, BOLD = "segoeui.ttf", "segoeuib.ttf"
INK, WHITE, ICE, SKY = "#062e59", "#fcfeff", "#a4dcff", "#45affe"
TOPICS = {
    "postgres-ai": ("POSTGRES AI", "Folded elephant ears and circuit terminals"),
    "postgres-migrate": ("PG MIGRATE", "Database stack with a rightward transfer arrow"),
    "secure-network": ("NETWORK", "Three endpoints protecting a central lock"),
    "create-agent": ("AI AGENT", "Agent visor and antenna"),
    "azure-monitor": ("MONITOR", "Live pulse crossing a display"),
    "container-apps": ("CONTAINERS", "Three interlocking isometric containers"),
    "foundry-chat": ("AI CHAT", "Overlapping dialogue panels"),
    "agent-tools": ("AGENT TOOLS", "Open wrench and hex nut"),
    "sql-apps": ("SQL APPS", "App window with a database"),
    "foundry-start": ("FOUNDRY", "Ascending launch vehicle"),
    "azure-ops": ("CLOUD OPS", "Cloud with adjustable controls"),
    "cloud-guard": ("SECURITY", "Cloud with a checked shield"),
    "ai-search": ("AI SEARCH", "Search lens over indexed lines"),
    "secure-devops": ("DEVOPS", "Continuous delivery loop with a keyhole"),
    "mcp-tools": ("MCP TOOLS", "Three connectors on a hexagonal hub"),
    "sql-migrate": ("SQL MIGRATE", "Database with an upward migration path"),
    "secure-ai": ("SECURE AI", "Processor with a keyhole"),
    "defender-controls": ("DEFENDER", "Faceted shield with an inset compliance check"),
    "secure-storage": ("STORAGE", "File folder with a padlock"),
}


def scaled(values):
    return tuple(round(v * SCALE) for v in values)


def curve(a, b, c, d):
    for step in range(33):
        t = step / 32
        yield tuple((1 - t)**3 * u + 3 * t * (1 - t)**2 * v + 3 * t**2 * (1 - t) * w + t**3 * x
                    for u, v, w, x in zip(a, b, c, d))


def mirror(points):
    return [*points, *((WIDTH - x, y) for x, y in reversed(points))]


def shield():
    return mirror([
        *curve((216, 4), (207, 4), (200, 6), (191, 9)),
        *curve((83, 42), (63, 48), (54, 61), (54, 82)),
        *curve((54, 293), (54, 365), (137, 421), (201, 449)),
        *curve((201, 449), (206, 451), (211, 452), (216, 452)),
    ])


def ribbon(y, height):
    return mirror([
        *curve((216, y), (144, y), (74, y + 7), (22, y + 18)),
        *curve((22, y + 18), (9, y + 21), (3, y + 28), (5, y + 42)),
        *curve((18, y + height + 3), (20, y + height + 16), (27, y + height + 21), (39, y + height + 19)),
        *curve((39, y + height + 19), (94, y + height + 7), (154, y + height), (216, y + height)),
    ])


def inset(outline, margin=0):
    mask = Image.new("L", SIZE)
    draw = ImageDraw.Draw(mask)
    points = [scaled(p) for p in outline]
    draw.polygon(points, fill=255)
    if margin:
        draw.line(points + points[:1], fill=0, width=round(2 * margin * SCALE), joint="curve")
    # Use the same edge coverage on both halves, even at fractional-pixel corners.
    half = mask.crop((0, 0, SIZE[0] // 2, SIZE[1]))
    mask.paste(ImageOps.mirror(half), (SIZE[0] // 2, 0))
    return mask


def gradient(stops, slant=0):
    axis = Image.linear_gradient("L")
    if slant:
        axis = Image.blend(axis, axis.transpose(Image.Transpose.TRANSPOSE), slant)
    colors = Image.new("RGB", (1, 256))
    for (lo, a), (hi, b) in zip(stops, stops[1:]):
        colors.paste(ImageOps.colorize(Image.linear_gradient("L"), a, b).resize((1, hi - lo + 1)), (0, lo))
    return Image.merge("RGB", [axis.point(list(ch.tobytes())) for ch in colors.split()]).resize(SIZE)


def layer(target, source, mask):
    target.paste(source, (0, 0, *SIZE), mask)


@lru_cache(maxsize=1)
def blank():
    body, band = shield(), ribbon(PLATE_TOP, PLATE_HEIGHT)
    outline = inset(body)
    edge = inset(band)
    metal = gradient([(0, "#435976"), (32, "#f6fcff"), (60, "#8ea8bf"), (88, "#f2feff"),
                      (123, "#6e889f"), (147, "#c8dce9"), (177, "#ffffff"), (203, "#8195af"),
                      (230, "#e0ecf8"), (255, "#4d657c")], .57)
    image = Image.new("RGB", SIZE, "#142e4b")
    layer(image, metal, inset(body, 1.8))
    layer(image, "#daeefa", inset(body, 8))
    layer(image, "#08233e", inset(body, 10))
    lower = gradient([(0, "#0065b5"), (141, "#00448c"), (187, "#006cc1"), (255, "#00448f")], .14)
    enamel = inset(body, 14)
    layer(image, lower, enamel)
    crown = gradient([(0, "#143968"), (74, "#002050"), (153, "#001c42"), (255, "#00102e")], .21)
    top = enamel.copy()
    ImageDraw.Draw(top).rectangle((0, HEIGHT * SCALE // 2, *SIZE), fill=0)
    layer(image, crown, top)
    inner = ImageChops.subtract(enamel, inset(body, 16))
    layer(image, "#5da4e2", inner.point(lambda v: v // 2))
    shadow = Image.new("L", SIZE)
    shadow.paste(edge, scaled((0, 5)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(3 * SCALE))
    layer(image, "#00193a", ImageChops.multiply(shadow, outline).point(lambda v: v * .68))
    layer(image, "#11233b", edge)
    layer(image, metal, inset(band, 2))
    layer(image, "#415369", inset(band, 6))
    plate = gradient([(0, "#e5f0ff"), (int(255 * PLATE_TOP / HEIGHT), "#ffffff"),
                      (int(255 * (PLATE_TOP + PLATE_HEIGHT) / HEIGHT), "#f2f6fc"), (255, "#bcc9dd")])
    layer(image, plate, inset(band, 9))
    return image, ImageChops.lighter(outline, edge)


def lettering(text, face, pixels, tracking=0, radius=None):
    """Set the type on its baseline; keep each glyph rigid as it follows the ribbon."""
    font = ImageFont.truetype(face, pixels * SCALE)
    gap = tracking * font.size
    widths = [font.getlength(c) for c in text]
    x = -(sum(widths) + (len(text) - 1) * gap) / 2
    mask = Image.new("L", (round(-2 * x) + 2 * font.size, 3 * font.size))
    for char, width in zip(text, widths):
        center = x + width / 2
        x += width + gap
        if char == " ":
            continue
        tile = Image.new("L", (2 * font.size, 2 * font.size))
        ImageDraw.Draw(tile).text((font.size, font.size), char, 255, font=font, anchor="ms")
        dy = 0
        if radius:
            r = radius * SCALE
            angle = center / r
            center, dy = r * sin(angle), r * (1 - cos(angle))
            tile = tile.rotate(-degrees(angle), Image.Resampling.BICUBIC)
        pos = (round(mask.width / 2 + center) - font.size, round(font.size / 2 + dy))
        mask.paste(255, pos, tile)
    return mask.crop(mask.getbbox())


def centered(image, mask, y, color):
    image.paste(color, ((SIZE[0] - mask.width) // 2, round(y * SCALE - mask.height / 2)), mask)


def nameplate(image, title):
    # Size the entire run instead of narrowing the letters on longer names.
    for size in range(58, 44, -1):
        text = lettering(title, BOLD, size, .028, radius=1480)
        if text.width <= 326 * SCALE:
            break
    else:
        raise ValueError(f"Title exceeds the ribbon safe area: {title}")
    centered(image, text, PLATE_TOP + PLATE_HEIGHT / 2 + 4, "#282828")


def emblem(topic):
    art = Image.new("RGBA", (144 * SCALE, 144 * SCALE))
    draw = ImageDraw.Draw(art)

    def poly(points, color=WHITE):
        draw.polygon([scaled(p) for p in points], fill=color)

    def stroke(points, width, color=WHITE):
        draw.line([scaled(p) for p in points], fill=color, width=round(width * SCALE), joint="curve")

    def box(x1, y1, x2, y2, radius, color=WHITE):
        draw.rounded_rectangle(scaled((x1, y1, x2, y2)), radius * SCALE, fill=color)

    def dot(x, y, radius, color=WHITE):
        draw.ellipse(scaled((x - radius, y - radius, x + radius, y + radius)), fill=color)

    def check(x, y, size):
        stroke([(x - size, y), (x - size * .3, y + size * .67), (x + size, y - size * .68)],
               .44 * size, INK)

    def disk(x, y, r, color=WHITE):
        draw.ellipse(scaled((x-r, y-r*.34, x+r, y+r*.34)), fill=color)

    def database(x, y, r):
        for i, color in enumerate((WHITE, ICE, WHITE)):
            top = y - i * .75 * r
            box(x-r, top-r*.56, x+r, top, 0, color)
            disk(x, top, r, color)
        disk(x, y-2.04*r, r, INK)
        disk(x, y-2.13*r, r)

    def lock(x, y, r):
        box(x-.77*r, y-1.5*r, x+.77*r, y, .76*r, WHITE)
        box(x-.41*r, y-1.15*r, x+.41*r, y, .4*r, INK)
        box(x-r, y-.44*r, x+r, y+.94*r, .2*r, ICE)
        dot(x, y+.06*r, r*.21, INK)
        box(x-.1*r, y, x+.1*r, y+.57*r, 1, INK)

    def cloud():
        dot(34, 83, 26)
        dot(66, 62, 36)
        dot(109, 81, 28, ICE)
        box(31, 66, 110, 109, 4)
        dot(93, 82, 27)

    if topic == "defender-controls":
        left = [(72, 10), (123, 29), (123, 62), *curve((123, 62), (123, 94), (96, 122), (72, 134))]
        poly(left + [(144-x, y) for x, y in reversed(left)])
        poly(left, ICE)
        poly([(72, 10), (123, 29), (72, 41)], "#d5f4ff")
        check(72, 68, 31)
    elif topic == "container-apps":
        for x, y in ((72, 35), (41, 89), (103, 89)):
            poly([(x, y-29), (x+26, y-14), (x, y+1), (x-26, y-14)])
            poly([(x-26, y-9), (x-2, y+5), (x-2, y+33), (x-26, y+19)], ICE)
            poly([(x+26, y-9), (x+2, y+5), (x+2, y+33), (x+26, y+19)], SKY)
    elif topic == "foundry-chat":
        box(44, 50, 136, 112, 15, ICE)
        poly([(92, 108), (119, 130), (119, 108)], ICE)
        box(5, 12, 114, 93, 20, INK)
        box(7, 14, 107, 86, 15)
        poly([(23, 81), (23, 106), (52, 81)])
        for x in (32, 57, 82):
            dot(x, 50, 7, INK)
    elif topic == "azure-monitor":
        box(6, 17, 138, 108, 12)
        box(16, 27, 128, 93, 4, INK)
        stroke([(21, 62), (41, 62), (55, 41), (72, 81), (88, 54), (98, 62), (122, 62)], 8, ICE)
        poly([(58, 108), (86, 108), (91, 121), (53, 121)], ICE)
        box(38, 120, 106, 128, 4)
    elif topic == "create-agent":
        box(67, 19, 77, 45, 4, ICE)
        dot(72, 20, 10)
        box(6, 59, 138, 92, 8, SKY)
        box(19, 37, 125, 116, 23)
        box(30, 49, 114, 99, 15, INK)
        for x in (54, 90):
            box(x-6, 63, x+6, 85, 6, ICE)
    elif topic == "ai-search":
        stroke([(87, 87), (129, 129)], 20, ICE)
        dot(60, 60, 51)
        dot(60, 60, 39, INK)
        for y, end in ((42, 79), (59, 85), (76, 65)):
            box(36, y-4, end, y+4, 3, ICE)
    elif topic == "secure-network":
        stroke([(72, 18), (16, 112), (128, 112), (72, 18)], 9, ICE)
        for x, y in ((72, 18), (16, 112), (128, 112)):
            dot(x, y, 15)
            dot(x, y, 6, INK)
        lock(72, 77, 23)
    elif topic == "secure-storage":
        poly([(9, 111), (9, 25), (53, 25), (68, 40), (130, 40), (130, 111)], ICE)
        box(7, 51, 137, 121, 10)
        box(39, 45, 105, 113, 9, INK)
        lock(72, 86, 21)
    elif topic == "secure-ai":
        for x in (40, 61, 83, 104):
            box(x-5, 7, x+5, 137, 3, SKY)
            box(7, x-5, 137, x+5, 3, SKY)
        box(21, 21, 123, 123, 13)
        box(33, 33, 111, 111, 6, ICE)
        dot(72, 63, 16, INK)
        poly([(66, 69), (78, 69), (83, 97), (61, 97)], INK)
    elif topic == "postgres-migrate":
        database(48, 106, 38)
        stroke([(45, 73), (113, 73)], 27, INK)
        stroke([(45, 73), (113, 73)], 12, SKY)
        poly([(100, 45), (134, 73), (100, 101)])
    elif topic == "sql-migrate":
        database(65, 110, 42)
        dot(100, 91, 36, INK)
        poly([(99, 61), (124, 88), (107, 88), (107, 118), (91, 118), (91, 88), (74, 88)], ICE)
    elif topic == "sql-apps":
        box(7, 13, 125, 108, 10)
        box(16, 36, 116, 99, 3, INK)
        for x in (21, 35, 49):
            dot(x, 25, 4, INK)
        stroke([(44, 50), (28, 67), (44, 84)], 7, ICE)
        box(62, 41, 143, 137, 20, INK)
        database(102, 116, 34)
    elif topic == "postgres-ai":
        poly([(72, 25), (34, 16), (12, 28), (8, 53), (24, 91), (41, 78), (42, 47)], ICE)
        poly([(72, 25), (110, 16), (132, 28), (136, 53), (120, 91), (103, 78), (102, 47)], ICE)
        poly([(34, 50), (46, 22), (72, 12), (98, 22), (110, 50), (94, 89), (50, 89)], INK)
        poly([(42, 50), (51, 28), (72, 20), (93, 28), (102, 50), (87, 88), (57, 88)])
        for x in (57, 87):
            dot(x, 54, 5, INK)
        stroke([(72, 79), (72, 106), (89, 120), (111, 108)], 17)
        dot(114, 105, 10, SKY)
        stroke([(56, 74), (44, 99), (29, 103)], 7, ICE)
        dot(25, 104, 8, SKY)
    elif topic == "azure-ops":
        cloud()
        for y, x in ((66, 61), (88, 85)):
            box(36, y-4, 108, y+4, 4, INK)
            dot(x, y, 10, INK)
            dot(x, y, 4, ICE)
    elif topic == "cloud-guard":
        cloud()
        poly([(79, 55), (117, 68), (114, 108), (79, 137), (44, 108), (41, 68)], INK)
        poly([(79, 63), (110, 74), (107, 104), (79, 127), (51, 104), (48, 74)], ICE)
        check(79, 92, 18)
    elif topic == "mcp-tools":
        for angle in (0, 2*pi/3, 4*pi/3):
            def port(x, y):
                return 72 + x*cos(angle) + y*sin(angle), 72 + x*sin(angle) - y*cos(angle)
            stroke([port(0, 25), port(0, 57)], 10, ICE)
            for x in (-8, 8):
                stroke([port(x, 50), port(x, 70)], 6)
            poly([port(-16, 56), port(16, 56), port(16, 43), port(7, 36), port(-7, 36), port(-16, 43)])
        poly([(72, 39), (101, 55), (101, 89), (72, 105), (43, 89), (43, 55)], ICE)
        dot(72, 72, 14, INK)
    elif topic == "agent-tools":
        stroke([(33, 112), (93, 52)], 22)
        dot(32, 112, 14)
        dot(32, 112, 6, INK)
        dot(97, 47, 33)
        poly([(96, 10), (90, 42), (103, 55), (137, 47), (133, 12)], (0, 0, 0, 0))
        poly([(22, 23), (44, 23), (55, 42), (44, 61), (22, 61), (11, 42)], ICE)
        dot(33, 42, 9, INK)
    elif topic == "foundry-start":
        poly([(72, 48), (31, 79), (27, 114), (72, 93), (117, 114), (113, 79)], SKY)
        left = [(72, 7), *curve((72, 7), (46, 28), (42, 66), (56, 101))]
        poly(left + [(144-x, y) for x, y in reversed(left)])
        poly([(72, 7), *curve((72, 7), (98, 28), (102, 66), (88, 101)), (72, 101)], ICE)
        dot(72, 56, 13, INK)
        poly([(59, 108), (85, 108), (72, 137)])
    elif topic == "secure-devops":
        left = [*curve((105, 42), (78, 42), (66, 102), (39, 102)),
                *curve((39, 102), (-1, 102), (-1, 42), (39, 42))]
        dot(39, 42, 7, ICE)
        dot(105, 42, 7)
        stroke(left, 14, ICE)
        stroke([(144-x, y) for x, y in left], 14)
        dot(105, 68, 8)
        poly([(101, 69), (109, 69), (112, 85), (98, 85)])
    else:
        raise ValueError(f"No emblem for {topic}")
    return art.crop(art.getbbox())


@lru_cache(maxsize=1)
def emblem_area():
    # The bottom slopes inwards. A rectangular bounding box alone misses corner collisions.
    inside = inset(shield(), 38)
    ImageDraw.Draw(inside).rectangle((0, 0, SIZE[0], (PLATE_TOP + PLATE_HEIGHT + 21) * SCALE), fill=0)
    return inside


def seal(image, topic):
    drawing = emblem(topic)
    for height in range(90, 73, -2):
        icon = ImageOps.contain(drawing, scaled((135, height)), Image.Resampling.LANCZOS)
        x0, y0 = (SIZE[0] - icon.width) // 2, 353 * SCALE - icon.height // 2
        alpha = icon.getchannel("A")
        area = emblem_area().crop((x0, y0, x0 + icon.width, y0 + icon.height))
        if not ImageChops.subtract(alpha, area).getbbox():
            break
    else:
        raise ValueError(f"Emblem exceeds the shield safe area: {topic}")
    footprint = ImageOps.expand(alpha, 5 * SCALE).filter(ImageFilter.GaussianBlur(SCALE * 1.3))
    image.paste("#002653", (x0 - 5 * SCALE, y0 - 2 * SCALE), footprint)
    image.paste(icon, (x0, y0), alpha)


def finish(image, outline):
    face = image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    face.putalpha(outline.resize((WIDTH, HEIGHT), Image.Resampling.BOX))
    return face


def render(topic):
    base, outline = blank()
    image = base.copy()
    centered(image, lettering("Azure", BOLD, 53), 78, WHITE)
    centered(image, lettering("STUDY", REGULAR, 33, .2), 128, WHITE)
    nameplate(image, TOPICS[topic][0])
    seal(image, topic)
    return finish(image, outline)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for visual review")
    output = parser.parse_args().output
    output.mkdir(parents=True)
    for topic in TOPICS:
        render(topic).save(output / f"azure-applied-{topic}-study.png", optimize=True)
