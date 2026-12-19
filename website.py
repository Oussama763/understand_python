import shutil
from importlib import import_module
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

PUBLIC = Path("public")
templates = Environment(loader=FileSystemLoader("templates"), autoescape=True)


def load_crew():
    """Every .py file in the crew folder is one person."""
    crew = []
    for file in sorted(Path("crew").glob("*.py")):
        pirate = import_module(f"crew.{file.stem}")
        pirate.ID = file.stem
        crew.append(pirate)
    return crew


def save_page(filename, template, **values):
    """Fill the blanks in an HTML template and save the result."""
    page = templates.get_template(template).render(**values)
    PUBLIC.mkdir(exist_ok=True)
    (PUBLIC / filename).write_text(page, encoding="utf-8")


def build_page(pirate, nickname, bounty):
    """Build one person's portfolio."""
    save_page(f"{pirate.ID}.html", "portfolio.html", pirate=pirate, nickname=nickname, bounty=bounty)


def build_home(crew):
    """One person: their portfolio is the home page. More: a wall of posters."""
    if len(crew) == 1:
        shutil.copy(PUBLIC / f"{crew[0].ID}.html", PUBLIC / "index.html")
    else:
        save_page("index.html", "crew.html", crew=crew)
    shutil.copy("style.css", PUBLIC / "style.css")
