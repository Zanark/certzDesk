"""Seat the complete open-handed Hugging Face mark above an original study nameplate."""

from PIL import Image, ImageColor, ImageDraw, ImageFont


LABELS = {
    "huggingface-agentsfundamentals": ("AGENTS", "BASICS"),
    "huggingface-agentscompletion": ("AGENTS", "FULL"),
    "huggingface-mcpfundamentals": ("MCP", "BASICS"),
    "huggingface-mcpcompletion": ("MCP", "FULL"),
}
SCALE = 4
INK, CREAM, GOLD = "#342834", "#fffaf0", "#ffda84"
BRASS = ("#b77626", "#fff4c3", "#d49b44", "#ffedae", "#ab6a26", "#ffe3a1", "#b37530")


def scaled(*values):
    return tuple(round(value * SCALE) for value in values)


def finish(image, bounds, radius, colors):
    bounds = scaled(*bounds)
    mask = Image.new("L", image.size)
    ImageDraw.Draw(mask).rounded_rectangle(bounds, round(radius * SCALE), 255)
    if isinstance(colors, str):
        image.paste(colors, (0, 0, *image.size), mask)
        return
    vertical = Image.linear_gradient("L")
    light = Image.blend(vertical, vertical.transpose(Image.Transpose.TRANSPOSE), .48 if colors == BRASS else .12)
    ramp = Image.new("RGB", (1, len(colors)))
    ramp.putdata([ImageColor.getrgb(color) for color in colors])
    channels = ramp.resize((1, 256), Image.Resampling.BILINEAR).split()
    wash = Image.merge("RGB", [light.point(list(channel.tobytes())) for channel in channels])
    area = mask.getbbox()
    mask = mask.crop(area)
    image.paste(wash.resize(mask.size), area, mask)


def inlay(image, subject):
    draw = ImageDraw.Draw(image)

    def disc(x, y, r, color):
        finish(image, (x - r, y - r, x + r, y + r), r, color)

    for radius, color in ((47, "#26191c"), (44.5, BRASS), (39, "#704322"), (37, "#fffae8")):
        disc(79, 86, radius, color)
    if subject == "AGENTS":
        draw.line(scaled(79, 62, 79, 78), INK, 6 * SCALE)
        disc(79, 62, 6, INK)
        finish(image, (49, 82, 109, 98), 5, INK)
        finish(image, (55, 72, 103, 108), 10, INK)
        for x in (69, 89):
            finish(image, (x - 4, 84, x + 4, 96), 4, GOLD)
    else:
        for x, y in ((79, 62), (57, 100), (101, 100)):
            draw.line(scaled(79, 86, x, y), INK, 8 * SCALE)
            disc(x, y, 8, INK)
        disc(79, 86, 13, INK)
        disc(79, 86, 5, GOLD)


def lettering(image, subject, level):
    draw = ImageDraw.Draw(image)
    title = ImageFont.truetype("segoeuib.ttf", 39 * SCALE)
    qualifier = ImageFont.truetype("segoeuib.ttf", 27 * SCALE)
    study = ImageFont.truetype("seguisb.ttf", 26 * SCALE)

    def place(x, y, text, font, fill, anchor):
        _, top, _, bottom = font.getbbox(text)
        draw.text((x * SCALE, y * SCALE - (top + bottom) / 2), text, fill, font, anchor + "a")

    center = 280
    divider = center + (title.getlength(subject) - qualifier.getlength(level)) / (2 * SCALE)
    place(divider - 15, 66, subject, title, CREAM, "r")
    place(divider + 15, 66, level, qualifier, GOLD, "l")
    draw.rounded_rectangle(scaled(divider - 1.5, 53, divider + 1.5, 79), 1.5 * SCALE, "#d5a258")
    tracking = 5.5
    x = center - (study.getlength("STUDY") / SCALE + 4 * tracking) / 2
    for letter in "STUDY":
        place(x, 109, letter, study, GOLD, "l")
        x += study.getlength(letter) / SCALE + tracking
    for x in (158, 350):
        draw.rounded_rectangle(scaled(x, 107.5, x + 52, 110.5), 1.5 * SCALE, "#d5a258")


def render(identifier, original, mark):
    subject, level = LABELS[identifier]
    if mark.mode != "RGBA" or mark.size != (512, 512):
        raise ValueError("Expected the supplied 512 px RGBA Hugging Face mark")
    enamel = ("#554152", "#382a41", "#261e30") if subject == "AGENTS" else ("#5e4031", "#3f2826", "#2d1d22")
    plate = Image.new("RGBA", scaled(456, 162))
    for inset, fill in ((0, "#58321e"), (3, BRASS), (10, "#35221d"), (13, enamel)):
        finish(plate, (inset, inset, 456 - inset, 162 - inset), 38 - inset, fill)
    inlay(plate, subject)
    lettering(plate, subject, level)
    face = plate.resize((456, 162), Image.Resampling.LANCZOS)
    face.putalpha(plate.getchannel("A").resize(face.size, Image.Resampling.BILINEAR))
    result = Image.new("RGBA", (480, 540))
    result.alpha_composite(face, (12, 366))
    # Only transparent padding falls outside the canvas. The white outline sits over the edge.
    left, top, right, _ = mark.getbbox()
    result.alpha_composite(mark, ((result.width - left - right) // 2, 12 - top))
    return result
