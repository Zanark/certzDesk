"""Three stacked red enamel plates for the Get Started with Redis study pin."""

from math import dist

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps


W, H, S = 464, 426, 4
SIZE = W * S, H * S


def shape(points, radius=17):
    """Round each corner between the two adjacent edge tangents."""
    vertices = []
    for i, b in enumerate(points):
        def tangent(p):
            t = min(.48, radius / dist(b, p))
            return [(1 - t) * u + t * v for u, v in zip(b, p)]

        a, c = tangent(points[i - 1]), tangent(points[(i + 1) % len(points)])
        for n in range(17):
            t = n / 16
            vertices.append(tuple(round(S * ((1 - t)**2 * x + 2 * (1 - t) * t * y + t**2 * z))
                                  for x, y, z in zip(a, b, c)))
    mask = Image.new("L", SIZE)
    ImageDraw.Draw(mask).polygon(vertices, fill=255)
    return mask, vertices


def shade(stops, horizontal=False):
    """Interpolate a strip of enamel or metal using coordinates on the finished pin."""
    strip = Image.new("RGB", (1, (W if horizontal else H) * S), stops[0][1])
    for (y0, a), (y1, b) in zip(stops, stops[1:]):
        ramp = ImageOps.colorize(Image.linear_gradient("L"), a, b)
        strip.paste(ramp.resize((1, (y1 - y0) * S)), (0, y0 * S))
    strip.paste(stops[-1][1], (0, stops[-1][0] * S, 1, strip.height))
    return (strip.transpose(Image.Transpose.TRANSPOSE) if horizontal else strip).resize(SIZE)


def label(canvas, text, face, size, center, tracking=0):
    font = ImageFont.truetype(face, size * S)
    mask = Image.new("L", (W * S, 2 * font.size))
    draw = ImageDraw.Draw(mask)
    for i, letter in enumerate(text):
        x = font.getlength(text[:i + 1]) - font.getlength(letter) + i * tracking * S
        draw.text((x, 0), letter, 255, font=font)
    mask = mask.crop(mask.getbbox())
    x, y = (W * S - mask.width) // 2, center * S - mask.height // 2
    canvas.paste("#560820", (x, y + 2 * S), mask)
    canvas.paste("#fffaf3", (x, y), mask)


def key(canvas):
    mask = Image.new("L", SIZE)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((153 * S, 40 * S, 228 * S, 88 * S), 255)
    draw.ellipse((173 * S, 52 * S, 208 * S, 76 * S), 0)
    for box in [(220, 56, 310, 72), (264, 68, 280, 82), (290, 68, 310, 88)]:
        draw.rounded_rectangle([v * S for v in box], 3 * S, 255)
    canvas.paste("#940522", (0, 7 * S), mask.filter(ImageFilter.GaussianBlur(3 * S)))
    for offset, color in ((5, "#cd735d"), (2, "#ffe4c3"), (0, "#fffaf1")):
        canvas.paste(color, (0, offset * S), mask)


def render(identifier, original):
    """Draw the key-and-stack study face from scratch, without sampling any logo pixels."""
    if identifier != "redis-getstarted":
        raise ValueError(identifier)
    canvas = Image.new("RGB", SIZE, "#31141e")
    outline = Image.new("L", SIZE)
    metal = shade([(0, "#5f5666"), (31, "#fffaf4"), (64, "#c8c3ce"), (107, "#7e7183"),
                   (138, "#ecdcce"), (164, "#fffcef"), (238, "#ac9a9e"), (287, "#66586a"),
                   (327, "#fbe4d6"), (357, "#ffffff"), (402, "#827078"), (464, "#ffdfca")], True)

    def slab(y, wall, front, bevel, base, dark=False, foot=False):
        left = [(232, y - 80), (4, y), (4, y + wall), (bevel, base)]
        point = [(232, 421)] if foot else []
        body, edge = shape(left + point + [(W - x, h) for x, h in reversed(left[1:])])
        shadow = body.filter(ImageFilter.GaussianBlur(5 * S))
        canvas.paste("#490a21", (0, 5 * S), shadow)
        outline.paste(255, mask=body)
        end = shade([(0, "#6e0220"), (17, "#ff7564"), (28, "#f84239"),
                     (bevel - 9, "#b4081e"), (bevel, "#e92930"), (W - bevel, "#a60c23"),
                     (W - bevel + 8, "#7c001e"), (437, "#5b001a"), (451, "#ad1229"),
                     (464, "#c22232")], True)
        end = Image.blend(end, shade([(y, "#ff4933"), (base, "#4c001a")]), .18)
        canvas.paste(end, mask=body)
        face = [(bevel, front), (W - bevel, front), (W - bevel, base), *point, (bevel, base)]
        if dark:
            enamel = shade([(front, "#392537"), (front + 22, "#332537"), (base, "#18101f")])
        else:
            enamel = shade([(front, "#ff4a39"), (front + 8, "#ec2330"), (base - 13, "#b60724"),
                            (421 if foot else base, "#8d0421")])
        canvas.paste(enamel, mask=shape(face, 2)[0])
        top = [left[0], left[1], (bevel, front), (W - bevel, front), (W - 4, y)]
        lid = shade([(y - 80, "#ff8362"), (y - 33, "#ff4937"), (front, "#de0d22")])
        cap, lip = shape(top)
        canvas.paste(lid, mask=cap)
        ImageDraw.Draw(canvas).line(lip + lip[:1], "#ff966d", 2 * S, joint="curve")
        for width, fill in ((9, "#491224"), (7, "#ffddcb"), (6, metal), (2, "#371420")):
            rim = Image.new("L", SIZE)
            ImageDraw.Draw(rim).line(edge + edge[:1], 255, 2 * width * S, joint="curve")
            canvas.paste(fill, mask=ImageChops.darker(rim, body))

    slab(300, 48, 304, 108, 392, foot=True)
    slab(180, 79, 212, 49, 292, dark=True)
    slab(84, 63, 117, 113, 205)
    key(canvas)
    label(canvas, "Redis", "segoeuib.ttf", 68, 156)
    label(canvas, "GET STARTED", "segoeuib.ttf", 48, 248, 1)
    label(canvas, "STUDY", "seguisb.ttf", 45, 349, 8)

    result = canvas.resize((W, H), Image.Resampling.LANCZOS)
    alpha = outline.resize((W, H), Image.Resampling.BOX)
    alpha = ImageChops.darker(alpha, ImageOps.mirror(alpha))
    result.paste("black", mask=alpha.point(lambda p: 0 if p else 255))
    result.putalpha(alpha)
    return result
