"""Remove the analytics snippet from the embedded game builds.

The playable build runs inside an iframe on the page above it. Leaving the
tracker in both would count one play twice.

Run:  py tools\strip_analytics_from_embeds.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")

SNIPPET_RE = re.compile(
    r'\n?<!-- Privacy-friendly analytics \(self-hosted\) -->\n'
    r'<script defer data-domain="christmasgames\.lol"[^>]*></script>\n?',
    re.S,
)


def main() -> None:
    for page in sorted(ROOT.rglob("game.html")):
        html = page.read_text(encoding="utf-8")
        new = SNIPPET_RE.sub("\n", html)
        if new != html:
            page.write_text(new, encoding="utf-8")
            print("stripped analytics from", page.relative_to(ROOT))
        else:
            print("already clean:", page.relative_to(ROOT))


if __name__ == "__main__":
    main()
