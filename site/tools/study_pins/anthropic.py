"""Cut Claude exam studies around the supplied profile and its projecting nodes."""

from functools import cache

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

from course_pins.anthropic import CLAY, CROP, HUB, ORIGIN, OUTER_NODES, PROFILE, RIM_RADII


LABELS = {
    "anthropic-claude-certified-associate-foundations": ("Associate", "FOUNDATIONS"),
    "anthropic-claude-certified-architect-foundations": ("Architect", "FOUNDATIONS"),
    "anthropic-claude-certified-architect-professional": ("Architect", "PROFESSIONAL"),
    "anthropic-claude-certified-developer-foundations": ("Developer", "FOUNDATIONS"),
    "anthropic-claude-certified-developer-professional": ("Developer", "PROFESSIONAL"),
}
SIZE = 440, 540
S = 4
PRINT = (39, 8, 391, 360)
PLATE = (18, 357, 422, 529)


def _plate(inset):
    left, top, right, bottom = (v * S for v in PLATE)
    mask = Image.new("L", (SIZE[0] * S, SIZE[1] * S))
    draw = ImageDraw.Draw(mask)
    n = round(inset * S)
    a, b = 37 * S - n, 47 * S - n
    x0, y0, x1, y1 = left + n, top + n, right - n - 1, bottom - n - 1
    draw.rounded_rectangle((x0, y0, x1, y0 + 2 * a), a, 255)
    draw.rounded_rectangle((x0, y1 - 2 * b, x1, y1), b, 255)
    draw.rectangle((x0, y0 + a, x1, y1 - b), 255)
    return mask


def _profile_mask(radius):
    scale = S * (PRINT[2] - PRINT[0]) / (CROP[2] - CROP[0])

    def point(x, y):
        return (round(PRINT[0] * S + (x - CROP[0]) * scale),
                round(PRINT[1] * S + (y - CROP[1]) * scale))

    # Flatten the same cubic segments as the course die at authoring resolution.
    head = [point(*ORIGIN)]
    start = ORIGIN
    for x1, y1, x2, y2, x3, y3 in PROFILE:
        for step in range(1, 49):
            t = step / 48
            u = 1 - t
            a, b, c, d = u**3, 3 * u**2 * t, 3 * u * t**2, t**3
            head.append(point(a * start[0] + b * x1 + c * x2 + d * x3,
                              a * start[1] + b * y1 + c * y2 + d * y3))
        start = (x3, y3)
    mask = Image.new("L", (SIZE[0] * S, SIZE[1] * S))
    draw = ImageDraw.Draw(mask)
    width = round(2 * radius * scale)
    draw.line(head, 255, width, joint="curve")
    draw.polygon(head, fill=255)
    for x, y, r in OUTER_NODES:
        draw.line([point(*HUB), point(x, y)], 255, width)
        span = r + radius
        draw.ellipse([point(x - span, y - span), point(x + span, y + span)], 255)
    return mask


@cache
def _blank(professional):
    face = Image.new("RGB", (SIZE[0] * S, SIZE[1] * S), "#633a2a")
    light = Image.linear_gradient("L")
    light = Image.blend(light, light.transpose(Image.Transpose.TRANSPOSE), 0.47)
    glint = light.point(lambda x: 4 * abs(x % 128 - 64))
    champagne = ImageOps.colorize(glint, "#b47744", "#fff6d9", "#f1ca91").resize(face.size)
    tones = ("#64362f", "#301a1c") if professional else ("#453b36", "#1e1918")
    enamel = ImageOps.colorize(light, *tones).resize(face.size)
    outside, metal, border, field = map(_profile_mask, RIM_RADII)
    for mask, finish in ((metal, champagne), (border, "#763824"), (field, CLAY)):
        face.paste(finish, (0, 0, *face.size), mask)
    for inset, finish in ((0, "#512c20"), (3, champagne), (9, "#69331f"), (12, enamel)):
        face.paste(finish, (0, 0, *face.size), _plate(inset))
    face.putalpha(ImageChops.lighter(outside, _plate(0)))
    field.paste(0, (0, PLATE[1] * S, *face.size))
    return face, field.resize(SIZE, Image.Resampling.BOX).crop(PRINT)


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
    blank, print_mask = _blank(level == "PROFESSIONAL")
    face = blank.copy()
    _label(face, subject, 401, "georgiab.ttf", 48, "#fff8eb")
    _label(face, level, 450, "segoeuib.ttf", 34, "#ffcf9f", 1.75)
    _label(face, "STUDY", 490, "seguisb.ttf", 27, "#ffedcf", 6)
    draw = ImageDraw.Draw(face)
    for x in (89, 289):
        draw.rounded_rectangle((x*S, 489*S, (x+62)*S, 491*S), S, "#d79e70")

    result = face.resize(SIZE, Image.Resampling.BICUBIC)
    print_area = mark.resize(print_mask.size, Image.Resampling.LANCZOS, box=CROP)
    result.paste(print_area, PRINT, print_mask)
    return result
