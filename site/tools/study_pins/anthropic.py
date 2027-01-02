"""Claude exam studies with the supplied Anthropic profile print and an inset bookplate."""

from PIL import Image, ImageDraw, ImageFont, ImageOps


LABELS = {
    "anthropic-claude-certified-associate-foundations": ("Associate", "FOUNDATIONS"),
    "anthropic-claude-certified-architect-foundations": ("Architect", "FOUNDATIONS"),
    "anthropic-claude-certified-architect-professional": ("Architect", "PROFESSIONAL"),
    "anthropic-claude-certified-developer-foundations": ("Developer", "FOUNDATIONS"),
    "anthropic-claude-certified-developer-professional": ("Developer", "PROFESSIONAL"),
}
SIZE = 440, 540
S = 4
CLAY = "#cc785c"


def _shape(box, top_radius, bottom_radius, inset=0):
    left, top, right, bottom = (v * S for v in box)
    mask = Image.new("L", (SIZE[0] * S, SIZE[1] * S))
    draw = ImageDraw.Draw(mask)
    n = round(inset * S)
    a, b = top_radius * S - n, bottom_radius * S - n
    x0, y0, x1, y1 = left + n, top + n, right - n - 1, bottom - n - 1
    draw.rounded_rectangle((x0, y0, x1, y0 + 2 * a), a, 255)
    draw.rounded_rectangle((x0, y1 - 2 * b, x1, y1), b, 255)
    draw.rectangle((x0, y0 + a, x1, y1 - b), 255)
    return mask


def _tablet(professional):
    outline = (4, 4, 436, 536)
    plate = (23, 349, 417, 517)
    face = Image.new("RGB", (SIZE[0] * S, SIZE[1] * S), "#633a2a")
    light = Image.linear_gradient("L")
    light = Image.blend(light, light.transpose(Image.Transpose.TRANSPOSE), 0.47)
    glint = light.point(lambda x: 4 * abs(x % 128 - 64))
    champagne = ImageOps.colorize(glint, "#b47744", "#fff6d9", "#f1ca91").resize(face.size)
    tones = ("#64362f", "#301a1c") if professional else ("#453b36", "#1e1918")
    enamel = ImageOps.colorize(light, *tones).resize(face.size)
    for inset, finish in ((1.5, champagne), (7, "#753c27"), (8.5, "#ffd7a8"),
                          (10, "#a95940"), (13, CLAY)):
        face.paste(finish, (0, 0, *face.size), _shape(outline, 96, 56, inset))
    for inset, finish in ((0, "#813e2d"), (2.5, champagne), (5.5, "#180f0d"), (8, enamel)):
        face.paste(finish, (0, 0, *face.size), _shape(plate, 27, 37, inset))
    face.putalpha(_shape(outline, 96, 56))
    return face


def _label(face, text, center, family, size, color, tracking=0):
    font = ImageFont.truetype(family, size * S)
    ink = Image.new("L", (face.width, 2 * font.size))
    draw = ImageDraw.Draw(ink)
    x = 0
    for run in text if tracking else (text,):
        draw.text((x, 0), run, 255, font)
        x += font.getlength(run) + tracking * S
    ink = ink.crop(ink.getbbox())
    if ink.width > 330 * S:
        raise ValueError(f"Bookplate lettering exceeds the inset: {text}")
    x, y = (face.width - ink.width) // 2, center * S - ink.height // 2
    face.paste(color, (x, y, x + ink.width, y + ink.height), ink)


def render(identifier, original, mark):
    subject, level = LABELS[identifier]
    if original.mode != "RGBA" or mark.mode != "RGBA" or mark.size != (553, 436):
        raise ValueError("Expected an RGBA study and the supplied 553 x 436 RGBA profile print")
    face = _tablet(level == "PROFESSIONAL")
    _label(face, subject, 395, "georgiab.ttf", 48, "#fff8eb")
    _label(face, level, 446, "segoeuib.ttf", 34, "#ffcf9f", 1.75)
    _label(face, "STUDY", 485, "seguisb.ttf", 27, "#ffedcf", 6)
    draw = ImageDraw.Draw(face)
    for x in (89, 289):
        draw.rounded_rectangle((x*S, 484*S, (x+62)*S, 486*S), S, "#d79e70")

    result = face.resize(SIZE, Image.Resampling.BICUBIC)
    # Center the printed artwork, not the uneven margins of the supplied canvas.
    print_area = mark.resize((312, 312), Image.Resampling.LANCZOS, box=(57, 14, 457, 414))
    result.alpha_composite(print_area, (64, 29))
    return result
