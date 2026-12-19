import webbrowser
from pathlib import Path

from bounty import make_bounty, make_nickname
from poster import make_poster
from website import build_home, build_page, load_crew
from qr import add_qr

crew = load_crew()

for pirate in crew:
    nickname = make_nickname()
    bounty = make_bounty()
    poster = f"public/{pirate.ID}.png"
    details = [pirate.NAME, nickname, bounty, pirate.PAPER, pirate.INK, pirate.TITLE, poster]
    try:
        make_poster(pirate.PHOTO, *details)
    except FileNotFoundError:
        print(f"I can't find '{pirate.PHOTO}'. Using the mystery photo.")
        make_poster("photos/mystery.png", *details)

    add_qr(poster, pirate.SCAN_ME)
    build_page(pirate, nickname, bounty)
    print(f"Done! {pirate.NAME} is worth ${bounty:,}")

build_home(crew)
webbrowser.open(Path("public/index.html").resolve().as_uri())
