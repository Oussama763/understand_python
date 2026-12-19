# The Crew: WANTED portfolios

A website built with Python by the students of our IT club. Everyone gets a portfolio page and a WANTED poster with a random bounty and a QR code to scan.

With one person in the `crew` folder, their portfolio is the home page. With more, the home page is a wall of posters.

## Run it

You need Python 3. Open a terminal in this folder.

**1. Create and activate a virtual environment**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**2. Install the packages and start**

```bash
python -m pip install pillow jinja2 qrcode
python main.py
```

The website opens in your browser. It is saved in the `public` folder.

## Add yourself

1. Copy `crew/amina.py` to `crew/yourname.py`. Use lowercase letters and no spaces.
2. Put a `.jpg` or `.png` picture in `photos`.
3. Edit your file:

| Name | What it is |
|---|---|
| `NAME`, `JOB`, `ABOUT` | Who you are |
| `PHOTO` | Your picture, for example `"photos/yourname.jpg"` |
| `SKILLS` | Each skill with a level from 0 to 100 |
| `PROJECTS`, `LINKS` | What you made, and where to find you |
| `SCAN_ME` | The link your QR code opens |
| `PAPER`, `INK` | Your background and text colours |
| `TITLE` | The big word on your poster |

4. Run `python main.py` and check your page.

**This website is public.** Only use a picture you are happy to share (an avatar is fine), and never add a phone number or an address.

## Share your work

```bash
git switch main
git pull
git switch -c add-yourname
git add crew/yourname.py photos/yourname.jpg
git commit -m "Add yourname to the crew"
git push -u origin add-yourname
```

Then open a pull request on GitHub.

## What each file does

| File | Job |
|---|---|
| `main.py` | Starts everything |
| `bounty.py` | Picks a random bounty and nickname |
| `poster.py` | Draws the poster |
| `qr.py` | Adds the QR code |
| `website.py` | Builds the pages |
| `templates/`, `style.css` | How the pages look |
| `crew/` | One file per person |
| `photos/` | Everyone's pictures |

## Something is red?

Read the last line of the error first.

| Message | Try this |
|---|---|
| `No module named ...` | Is `(.venv)` active? Did you install the packages? |
| `can't open file` or `TemplateNotFound` | Go to the project folder with `cd`, then run again |
| `I can't find 'photos/...'` | Check the file name in `PHOTO` |
