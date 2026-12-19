from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def write(draw, text, y, size, ink):
    """Write centred text, shrinking it until it fits the poster."""
    font = ImageFont.load_default(size)
    while draw.textlength(text, font=font) > 520:
        size = size - 2
        font = ImageFont.load_default(size)
    draw.text((300, y), text, font=font, fill=ink, anchor="mm", stroke_width=1, stroke_fill=ink)


def make_poster(photo_path, name, nickname, bounty,
                paper="#e9d5aa", ink="#482c16", title="WANTED", save_as="wanted.png"):
    photo = ImageOps.exif_transpose(Image.open(photo_path)).convert("RGB")
    photo = ImageOps.fit(photo, (480, 400))

    poster = Image.new("RGB", (600, 850), paper)
    draw = ImageDraw.Draw(poster)
    draw.rectangle((15, 15, 585, 835), outline=ink, width=6)
    write(draw, title, 90, 110, ink)
    poster.paste(photo, (60, 165))
    draw.rectangle((60, 165, 540, 565), outline=ink, width=5)
    write(draw, "DEAD OR ALIVE", 605, 36, ink)
    write(draw, name.upper(), 665, 70, ink)
    write(draw, nickname, 720, 28, ink)
    write(draw, f"$ {bounty:,}", 780, 56, ink)

    Path(save_as).parent.mkdir(exist_ok=True)
    poster.save(save_as)
