"""Rewrite the legacy top-level game files as redirect stubs.

The playable builds now live at /games/<slug>/game.html with the page at
/games/<slug>/index.html. These old flat paths would otherwise duplicate the
same content and split ranking signals, so each one becomes a small
canonical redirect stub.

Run:  py tools\build_redirect_stubs.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
SITE = "https://christmasgames.lol"

STUBS = {
    "christmas-wordle.html": ("christmas-wordle", "Christmas Wordle"),
    "christmas-gift-merge.html": ("christmas-gift-merge", "Christmas Gift Merge"),
    "christmas-match.html": ("christmas-match", "Christmas Match"),
    "frost-serpent.html": ("frost-serpent", "Frost Serpent"),
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Christmas Games</title>
<link rel="canonical" href="{url}/games/{slug}/">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={url}/games/{slug}/">
<script>location.replace("{url}/games/{slug}/");</script>
</head>
<body>
<p>This page has moved. <a href="{url}/games/{slug}/">Play {title}</a>.</p>
</body>
</html>
"""


def main() -> None:
    for filename, (slug, title) in STUBS.items():
        path = ROOT / "games" / filename
        path.write_text(
            TEMPLATE.format(title=title, slug=slug, url=SITE),
            encoding="utf-8",
        )
        print("wrote stub", path)


if __name__ == "__main__":
    main()
