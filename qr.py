import qrcode
from PIL import Image


def add_qr(poster_path, link):
    """Put a QR code in the corner of the photo. Scanning it opens the link."""
    code = qrcode.QRCode(border=2)
    code.add_data(link)
    square = code.make_image().convert("RGB").resize((120, 120), Image.Resampling.NEAREST)

    poster = Image.open(poster_path)
    poster.paste(square, (415, 440))
    poster.save(poster_path)
