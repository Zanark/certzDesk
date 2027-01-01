"""Neo4j study pins: a white graph node with two silver-linked terminals."""

from math import cos, pi, sin

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps


SIDE, SCALE = 464, 4
INK, LINK, BLUE, GREEN = "#132d46", "#154879", "#007aca", "#36ae4d"
TOPICS = {
    "neo4j-certifiedprofessional": ("Professional", 52),
    "neo4j-generativeai": ("Generative AI", 47),
    "neo4j-graphdatascience": ("Data Science", 50),
}


def scaled(*values):
    return tuple(round(x * SCALE) for x in values)


def line(draw, points, width, color):
    draw.line([scaled(*p) for p in points], color, round(width * SCALE), joint="curve")


def disk(draw, x, y, r, color):
    left, top, right, bottom = scaled(x - r, y - r, x + r, y + r)
    draw.ellipse((left, top, right - 1, bottom - 1), color)


def die():
    size = scaled(SIDE, SIDE)
    image = Image.new("RGBA", size, INK + "00")
    draw = ImageDraw.Draw(image)
    axis = Image.linear_gradient("L")
    axis = Image.blend(axis, axis.transpose(Image.Transpose.TRANSPOSE), .42)
    metal = Image.new("RGB", (1, 9))
    for i, color in enumerate(("#708aa0", "#f9ffff", "#839ab1", "#e3f5ff", "#7d94aa",
                               "#f9ffff", "#91a9bf", "#fffefe", "#586e82")):
        metal.paste(color, (0, i, 1, i + 1))
    strips = metal.resize((1, 256), Image.Resampling.BILINEAR).split()
    silver = Image.merge("RGB", [axis.point(list(ch.tobytes())) for ch in strips]).resize(size)
    ends = [(45, 419), (419, 45)]
    for w, col in ((34, INK), (31, "#adc5db"), (23, "#e5f5ff"), (20, LINK), (17, BLUE)):
        line(draw, ends, w, col)

    def roundel(x, y, r, rim, light, dark, inset=8):
        disk(draw, x, y, r, INK)
        mask = Image.new("L", size)
        disk(ImageDraw.Draw(mask), x, y, r - 1.6, 255)
        image.paste(silver, (0, 0), mask)
        disk(draw, x, y, r - 6, "#e3f6ff")
        disk(draw, x, y, r - 7, rim)
        core = r - inset
        mask = Image.new("L", scaled(2 * core, 2 * core))
        ImageDraw.Draw(mask).ellipse((0, 0, mask.width - 1, mask.height - 1), 255)
        enamel = ImageOps.colorize(axis, light, dark).resize(mask.size)
        image.paste(enamel, scaled(x - core, y - core), mask)

    roundel(*ends[0], 40, "#1b7547", "#65cc50", "#169647")
    roundel(*ends[1], 40, LINK, "#12a8ee", "#0068c4")
    roundel(232, 232, 205, BLUE, "#ffffff", "#edf5fd", 13)
    return image


def sparkle(draw, x, y, radius, color):
    points = []
    for i in range(120):
        angle = i * pi / 60
        u, v = cos(angle), sin(angle)
        points.append(scaled(x + radius * u**3, y + radius * v**3))
    draw.polygon(points, color)
    draw.line(points + points[:2], color, width=4 * SCALE, joint="curve")


def emblem(draw, identifier):
    if identifier == "neo4j-certifiedprofessional":
        line(draw, [(210, 203), (273, 203)], 12, LINK)
        line(draw, [(320, 160), (273, 203), (320, 246)], 12, LINK)
        disk(draw, 273, 203, 24, GREEN)
        for y in (160, 246):
            disk(draw, 320, y, 22, BLUE)
        # Draw the database tiers back to front, with the lip of each disc inset.
        for y, color in ((217, "#0066b6"), (187, BLUE), (157, "#008fe2")):
            draw.ellipse(scaled(125, y + 12, 234, y + 48), color)
            draw.rectangle(scaled(125, y, 234, y + 30), color)
            draw.ellipse(scaled(125, y - 10, 234, y + 26), "#f8fcff")
        draw.ellipse(scaled(125, 139, 234, 175), "#0099ed")
    elif identifier == "neo4j-generativeai":
        nodes = [(132, 206), (173, 160), (199, 211), (153, 251)]
        line(draw, nodes, 11, LINK)
        line(draw, [nodes[2], (288, 211)], 11, BLUE)
        for point, radius, color in zip(nodes, (16, 19, 23, 16), (BLUE, BLUE, GREEN, BLUE)):
            disk(draw, *point, radius, color)
        sparkle(draw, 288, 211, 55, BLUE)
        sparkle(draw, 329, 159, 17, GREEN)
    else:
        nodes = [(145, 211), (203, 170), (261, 191), (319, 150)]
        line(draw, nodes, 11, LINK)
        for x, y in nodes:
            draw.rounded_rectangle(scaled(x - 18, y + 27, x + 18, 264), 5 * SCALE, BLUE)
            disk(draw, x, y, 17, GREEN if x == 319 else "#0096df")


def label(image, text, y, points, color, face="segoeuib.ttf", spacing=0):
    font = ImageFont.truetype(face, points * SCALE)
    mask = Image.new("L", scaled(SIDE, points * 2))
    draw = ImageDraw.Draw(mask)
    x = 0
    for run in text if spacing else (text,):
        draw.text((x, 0), run, 255, font=font)
        x += font.getlength(run) + spacing * SCALE
    mask = mask.crop(mask.getbbox())
    image.paste(color, ((image.width - mask.width) // 2, y * SCALE - mask.height // 2), mask)


def render(identifier, original):
    title, size = TOPICS[identifier]
    image = die()
    icon = Image.new("RGBA", image.size)
    emblem(ImageDraw.Draw(icon), identifier)
    shadow = icon.getchannel("A").filter(ImageFilter.GaussianBlur(1.5 * SCALE))
    image.paste(INK, scaled(0, 3), shadow.point(lambda v: v // 6))
    image.alpha_composite(icon)
    label(image, "Neo4j", 98, 52, "#006dba")
    label(image, title, 306, size, INK)
    label(image, "STUDY", 362, 35, LINK, "seguisb.ttf", 6)
    face = image.convert("RGB").resize((SIDE, SIDE), Image.Resampling.LANCZOS)
    face.putalpha(image.getchannel("A").resize(face.size, Image.Resampling.BOX))
    return face
