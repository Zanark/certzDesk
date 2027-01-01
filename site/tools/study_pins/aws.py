"""AWS study faces with the supplied cloud and a separate navy title plate."""

from PIL import Image, ImageDraw, ImageFont, ImageOps


TITLES = {
    "aws-ai-practitioner": "AI PRACTITIONER",
    "aws-cloud-ops-engineer-associate": "CLOUDOPS",
    "aws-data-engineer-associate": "DATA ENGINEER",
    "aws-dev-ops-engineer-professional": "DEVOPS",
    "aws-generative-ai-developer-professional": "GENAI DEVELOPER",
    "aws-machine-learning-engineer-associate": "ML ENGINEER",
    "aws-security-specialty": "SECURITY",
    "aws-solutions-architect-professional": "ARCHITECT PRO",
}
WIDTH, HEIGHT, MARGIN = 468, 406, 4
LEFT, TOP, SCALE = 26, 232, 4
PLATE = ((WIDTH - 2 * LEFT) * SCALE, (HEIGHT - TOP - MARGIN) * SCALE)


def _plate():
    panel = Image.new("RGBA", PLATE)
    ramp = Image.linear_gradient("L")
    ramp = Image.blend(ramp, ramp.transpose(Image.Transpose.TRANSPOSE), 0.55)
    silver = ImageOps.colorize(ramp, "#728da2", "#617589", "#f4fbff").resize(PLATE)
    navy = ImageOps.colorize(ramp, "#2b465f", "#0a192c").resize(PLATE)
    for inset, color in ((0, "#172b3d"), (1.5, silver), (5, "#102338"),
                         (7, "#ff9900"), (9, navy)):
        n = round(inset * SCALE)
        mask = Image.new("L", PLATE)
        box = n, n, panel.width - 1 - n, panel.height - 1 - n
        ImageDraw.Draw(mask).rounded_rectangle(box, 40 * SCALE - n, 255)
        panel.paste(color, (0, 0, *PLATE), mask)
    return panel


def _type(text, face, size, tracking=0):
    font = ImageFont.truetype(face, size * SCALE)
    mask = Image.new("L", (2 * PLATE[0], 2 * font.size))
    draw = ImageDraw.Draw(mask)
    x = 0
    for run in text if tracking else (text,):
        draw.text((x, 0), run, font=font, fill=255)
        x += font.getlength(run) + tracking * SCALE
    return mask.crop(mask.getbbox())


def render(identifier, original, mark):
    title = TITLES[identifier]
    if original.mode != "RGBA" or mark.mode != "RGBA":
        raise ValueError("Expected RGBA study and supplied AWS reference images")
    cloud = mark.crop(mark.getchannel("A").getbbox())
    if cloud.size != (3428, 2079):
        raise ValueError("Expected the full-resolution supplied AWS cloud")

    panel = _plate()
    for size in range(44, 35, -1):
        name = _type(title, "segoeuib.ttf", size)
        if name.width <= 346 * SCALE:
            break
    else:
        raise ValueError(f"Title exceeds the safe plate width: {title}")
    study = _type("STUDY", "seguisb.ttf", 27, tracking=6)
    for line, center, color in ((name, 318, "#ffffff"), (study, 364, "#e1edfc")):
        x = (panel.width - line.width) // 2
        y = (center - TOP) * SCALE - line.height // 2
        panel.paste(color, (x, y, x + line.width, y + line.height), line)
    end = (panel.width - study.width) // 2 - 16 * SCALE
    for x in (end - 40 * SCALE, panel.width - end):
        y = (364 - TOP) * SCALE
        ImageDraw.Draw(panel).line((x, y, x + 40 * SCALE, y), "#ff9900", 2 * SCALE)

    face = Image.new("RGBA", (WIDTH, HEIGHT))
    plate_size = (panel.width // SCALE, panel.height // SCALE)
    face.alpha_composite(panel.resize(plate_size, Image.Resampling.BICUBIC), (LEFT, TOP))
    # Keep even the bottom orange stroke above the plate. Cubic avoids detached alpha specks.
    width = WIDTH - 2 * MARGIN
    height = round(width * cloud.height / cloud.width)
    face.alpha_composite(cloud.resize((width, height), Image.Resampling.BICUBIC), (MARGIN, MARGIN))
    return face
