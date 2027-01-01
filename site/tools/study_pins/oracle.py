"""Offline OCI study faces with separate subject and level panels."""

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps


FACES = {
    "oracle-oci-foundations": ("Foundations", "ASSOCIATE", "cloud"),
    "oracle-oci-ai-foundations": ("AI Foundations", "ASSOCIATE", "chip"),
    "oracle-oci-architect-associate": ("Architect", "ASSOCIATE", "compass"),
    "oracle-oci-architect-professional": ("Architect", "PROFESSIONAL", "structure"),
    "oracle-oci-enterprise-ai-professional": ("Enterprise AI", "PROFESSIONAL", "tower"),
    "oracle-oci-data-science-professional": ("Data Science", "PROFESSIONAL", "lens"),
}
S = 4
W, H = 448, 468
SIZE = (W * S, H * S)
INK, SLATE, RED, OXIDE, IVORY = "#282827", "#474746", "#ce3024", "#a51f19", "#fffaf2"


def _die(inset):
    # Offset the diagonal cuts by the same normal distance as the vertical rails.
    cut = (2 ** .5 - 1) * inset
    points = [(W/2, inset), (64 + cut, inset), (34 + inset, 30 + cut),
              (34 + inset, 70 + cut), (inset, 104 + cut), (inset, H/2)]
    contour = [(W*S//2, H*S//2), (W*S//2, round(inset*S))]
    for i, (x, y) in enumerate(points[1:-1], 1):
        def tangent(other):
            dx, dy = other[0] - x, other[1] - y
            r = 10 / (dx * dx + dy * dy) ** .5
            return x + r * dx, y + r * dy

        a, b = tangent(points[i - 1]), tangent(points[i + 1])
        for j in range(9):
            t = j / 8
            contour.append(tuple(round(S * ((1 - t)**2 * v + 2*t*(1 - t)*m + t*t*w))
                                 for v, m, w in zip(a, (x, y), b)))
    contour.append((round(inset*S), H*S//2))
    mask = Image.new("L", SIZE)
    quadrant = Image.new("L", (W*S//2, H*S//2))
    ImageDraw.Draw(quadrant).polygon(contour, 255)
    mask.paste(quadrant)
    mask.paste(ImageOps.mirror(quadrant), (W*S//2, 0))
    mask.paste(ImageOps.flip(mask.crop((0, 0, W*S, H*S//2))), (0, H*S//2))
    return mask


def _enamel(level):
    face = Image.new("RGB", SIZE, "#565957")
    ramp = Image.linear_gradient("L")
    glint = ImageChops.add(ramp, ramp.rotate(90), scale=2).point(lambda x: 4*abs(x % 128 - 64))
    steel = ImageOps.colorize(glint, "#88827e", "#fffffc", "#c1bcb9")
    face.paste(steel.resize(SIZE), mask=_die(7))
    face.paste("#fffdf4", (0, 0, *SIZE), _die(13))
    face.paste("#544c44", (0, 0, *SIZE), _die(15))
    plate = ImageOps.colorize(ramp, "#f7f1e8", "#eee5d9", "#fffdf9").resize(SIZE)
    for y, head, foot in [(0, "#dc3b2c", "#b5271f"),
                          (H-107, "#474441", "#272524") if level == "PROFESSIONAL"
                          else (H-107, "#c02f25", "#a22219")]:
        band = ImageOps.colorize(ramp, head, foot).resize((W*S, 107*S))
        plate.paste(band, (0, y*S))
    face.paste(plate, mask=_die(17))
    return face


def _emblem(draw, kind):
    def p(x, y):
        return round((W/2 + .94*x)*S), round((203 + .94*y)*S)

    def poly(fill, *points):
        draw.polygon([p(*q) for q in points], fill)

    def dot(x, y, r, fill):
        draw.ellipse([p(x-r, y-r), p(x+r, y+r)], fill)

    def line(fill, width, *points):
        draw.line([p(*q) for q in points], fill, width*S, joint="curve")

    if kind == "cloud":
        for y, colour in [(26, SLATE), (51, INK)]:
            poly(colour, (-73, y), (0, y+13), (73, y), (73, y+15), (0, y+28), (-73, y+15))
        dot(-55, -15, 31, RED)
        dot(-6, -32, 48, RED)
        dot(49, -21, 37, RED)
        draw.rectangle([p(-55, -24), p(49, 16)], RED)
    elif kind == "chip":
        for k in (-36, -12, 12, 36):
            line(INK, 11, (k, -77), (k, 77))
            line(INK, 11, (-77, k), (77, k))
        for r, fill in [(63, IVORY), (56, RED)]:
            draw.rounded_rectangle([p(-r, -r), p(r, r)], 14*S, fill)
        for x, y in [(-29, -25), (29, -25), (0, 32)]:
            line(IVORY, 9, (x, y), (0, -3))
            dot(x, y, 10, IVORY)
        dot(0, -3, 15, IVORY)
        dot(0, -3, 6, OXIDE)
    elif kind == "compass":
        draw.arc([p(-87, -3), p(87, 80)], 10, 170, INK, 8*S)
        line(INK, 10, (-54, 13), (54, 13))
        for sign, fill in [(-1, RED), (1, OXIDE)]:
            poly(fill, (0, -59), (sign*17, -45), (sign*65, 61), (sign*42, 47), (0, -26))
        line(INK, 16, (0, -81), (0, -57))
        dot(0, -50, 23, INK)
        dot(0, -50, 9, IVORY)
    elif kind == "structure":
        for sign, fill, inside in [(-1, OXIDE, INK), (1, INK, OXIDE)]:
            poly(inside, (sign*60, -24), (sign*42, -24), (sign*42, 42), (sign*60, 51))
            poly(fill, (sign*80, -41), (0, 0), (0, 82), (sign*20, 72), (sign*20, 11),
                 (sign*60, -9), (sign*60, 51), (sign*80, 41))
        poly(RED, (0, -82), (80, -41), (0, 0), (-80, -41))
        poly(IVORY, (0, -60), (37, -41), (0, -22), (-37, -41))
    elif kind == "tower":
        poly(RED, (-37, -63), (37, -79), (37, 72), (-37, 72))
        line(IVORY, 7, (0, -39), (0, 72))
        dot(0, -39, 9, IVORY)
        for sign in (-1, 1):
            a, b = sign*46, sign*81
            poly(INK, (a, -33), (b, -19), (b, 72), (a, 72))
            for y in (3, 24, 45):
                line(IVORY, 8, (a+sign*10, y), (b-sign*10, y))
            line(IVORY, 7, (sign*20, -6), (sign*20, 12), (0, 32))
            dot(sign*20, -6, 8, IVORY)
    elif kind == "lens":
        line(INK, 24, (23, 23), (68, 68))
        dot(68, 68, 12, INK)
        dot(-14, -14, 66, RED)
        dot(-14, -14, 51, IVORY)
        for x, y in [(-37, -11), (-14, -28), (9, -45)]:
            line(INK, 14, (x, y), (x, 12))


def _letters(draw, text, center, size, colour=IVORY, tracking=0, font="segoeuib.ttf"):
    face = ImageFont.truetype(font, size*S)
    x, y = (v*S for v in center)
    l, t, r, b = face.getbbox(text)
    y -= (t+b)/2
    if not tracking:
        draw.text((x-(l+r)/2, y), text, colour, face)
        return
    x -= (sum(face.getlength(ch) for ch in text) + tracking*S*(len(text)-1))/2
    for ch in text:
        draw.text((x, y), ch, colour, face)
        x += face.getlength(ch) + tracking*S


def render(identifier, original):
    title, level, kind = FACES[identifier]
    research = identifier == "oracle-oci-data-science-professional"
    face = _enamel(level)
    draw = ImageDraw.Draw(face)
    divider = 185 if research else 207
    _letters(draw, "OCI", (divider-68, 62), 54)
    draw.line([(divider*S, 43*S), (divider*S, 81*S)], "#f6b1a2", 2*S)
    _letters(draw, "RESEARCH" if research else "STUDY",
             (291, 62), 32 if research else 34, tracking=2, font="seguisb.ttf")
    mark = Image.new("RGBA", SIZE)
    _emblem(ImageDraw.Draw(mark), kind)
    shadow = ImageChops.offset(mark.getchannel("A"), 0, 2*S).filter(ImageFilter.GaussianBlur(1.5*S))
    face.paste(INK, (0, 0, *SIZE), shadow.point(lambda x: x//5))
    face.paste(mark, mask=mark)
    _letters(draw, title, (W//2, 318), 48 if kind == "chip" else 52, INK)
    _letters(draw, level, (W//2, H-62), 31, tracking=3, font="seguisb.ttf")
    face.putalpha(_die(5))
    return face.resize((W, H), Image.Resampling.BICUBIC)
