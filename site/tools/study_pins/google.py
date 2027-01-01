"""Padding only: move existing lettering on the Google study faces."""

from PIL import Image, ImageChops, ImageFilter, ImageStat


# Native text windows, optical-centre offset, optional uniform scale (%).
# Each row refers to the original raster, never to a previous repair.
# Centre on the enamel disc, not the outer droplet with its projecting tip.
DROPLETS = {
    "google-career-advanced-data-analytics": [
        ((67, 96, 271, 233), -9, 0),
        ((123, 246, 221, 272), -9, 0),
    ],
    "google-career-business-intelligence": [
        ((55, 106, 288, 203), -10, 0),
        ((117, 217, 216, 243), -6, 0),
    ],
    "google-career-cybersecurity": [
        ((35, 134, 301, 182), -8, 0),
        ((115, 198, 215, 224), -5, 0),
    ],
    "google-career-data-analytics": [
        ((117, 108, 215, 149), -4, 0),
        ((78, 152, 269, 203), -11, 0),
        ((119, 218, 218, 244), -6, 0),
    ],
    "google-career-digital-marketing-ecommerce": [
        ((105, 89, 233, 136), -6, 0),
        ((56, 136, 288, 182), -9, 0),
        ((49, 182, 293, 220), -7, 0),
        ((121, 243, 220, 269), -7, 0),
    ],
}

PLACEMENTS = {
    **DROPLETS,
    "google-accelerate-job-search-ai": [
        ((14, 103, 310, 184), -2, 1, 91),
    ],
    "google-ai-healthcare-professionals": [
        ((23, 101, 305, 139), -3, 1),
        ((51, 145, 280, 185), -5, 1),
    ],
    "google-career-project-management": [
        ((33, 97, 290, 195), -3, -1),
    ],
    "google-developers-play-store-listing": [
        ((61, 99, 267, 197), -4, -2),
    ],
    "google-education-educator-level1": [
        ((75, 173, 197, 231), 0, -4),
        ((106, 235, 166, 253), 0, -4),
    ],
    "google-education-educator-level2": [
        ((76, 174, 197, 233), -1, -4),
        ((108, 236, 164, 253), -1, -4),
    ],
    "google-education-gemini-educator": [
        ((87, 173, 186, 203), 2, -2),
        ((81, 204, 203, 233), -2, -2),
        ((112, 235, 168, 253), 0, -2),
    ],
    "google-education-gemini-faculty": [
        ((84, 173, 182, 203), 1, -2),
        ((88, 204, 187, 237), -2, -3),
        ((108, 237, 163, 253), 0, -2),
    ],
    "google-education-gemini-student-k12": [
        ((88, 174, 181, 202), 0, -3),
        ((60, 204, 215, 232), -2, -3),
        ((107, 237, 165, 255), 0, -2),
    ],
    "google-education-gemini-university-student": [
        ((51, 169, 234, 224), -3, 1, 93),
        ((109, 232, 175, 252), -2, 0),
    ],
    "google-education-trainer-skills-assessment": [
        ((68, 174, 221, 231), -5, -2),
    ],
    "google-prompting-essentials": [
        ((61, 97, 268, 186), -7, 2),
    ],
    "google-skillshop-advanced-omnichannel-candidate": [
        ((87, 218, 175, 236), -1, -3),
    ],
    "google-skillshop-ai-performance-ads": [
        ((50, 165, 211, 212), -1, -2, 91),
    ],
}


def _place(source, surface, box, dx, dy, percent=100, *, on_blue):
    block = source.crop(box)
    if on_blue:
        # White type is the only red-rich material here; carry its blue fringe.
        red = block.getchannel("R")
        ink = red.point(lambda v: 255 if v > 32 else 0).filter(ImageFilter.MaxFilter(7))
        bare = ImageChops.invert(ink)
    else:
        # Exclude the coloured inlay at the corners of the two longest lines.
        red, green, blue = block.split()
        chroma = ImageChops.lighter(ImageChops.difference(red, green), ImageChops.difference(red, blue))
        neutral = chroma.point(lambda v: 255 if v < 62 else 0).filter(ImageFilter.MinFilter(5))
        light = block.convert("L")
        ink = ImageChops.multiply(neutral, light.point(lambda v: 255 if v < 231 else 0))
        ink = ink.filter(ImageFilter.MaxFilter(3))
        bare = light.point(lambda v: 255 if v >= 240 else 0)

    # Fill only vacated strokes, sampling the local enamel.
    paper = Image.new("RGB", block.size, tuple(ImageStat.Stat(block, bare).median))
    paper.paste(block, mask=bare)
    surface.paste(paper.filter(ImageFilter.GaussianBlur(2)), box, ink)

    block.putalpha(ink)
    w, h = block.size
    if percent != 100:
        size = round(w * percent / 100), round(h * percent / 100)
        block = block.resize(size, Image.Resampling.LANCZOS)
    x = box[0] + (w - block.width) // 2 + dx
    y = box[1] + (h - block.height) // 2 + dy
    surface.paste(block, (x, y), block)


def render(identifier, original):
    """Adjust only a reviewed set of text windows, preserving the print's alpha."""
    source = original.convert("RGB")
    surface = source.copy()
    for placement in PLACEMENTS[identifier]:
        _place(source, surface, *placement, on_blue=identifier in DROPLETS)
    surface.putalpha(original.getchannel("A"))
    return surface
