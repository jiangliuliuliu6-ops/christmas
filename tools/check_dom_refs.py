"""Check that every getElementById() call in a page's inline scripts points
at an element that actually exists in the markup.

A missing element makes getElementById return null, and the next property
access throws — which silently kills the whole script and leaves a blank
game. The browser only surfaces that inside an iframe, so it is checked here
before the site ships.

Run:  py tools/check_dom_refs.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")

SCRIPT_RE = re.compile(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", re.S)
JSONLD_RE = re.compile(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', re.S)

# getElementById('x') / querySelector('#x')
GET_BY_ID = re.compile(r"getElementById\(\s*['\"]([A-Za-z0-9_-]+)['\"]\s*\)")
QUERY_BY_ID = re.compile(r"querySelector\(\s*['\"]#([A-Za-z0-9_-]+)['\"]\s*\)")

# Elements that are created by the script itself, so they are not in the
# static markup and must not be flagged.
DYNAMIC = {
    "container-4920ca4b83685d6604ef22d426e3fbd3",  # Adsterra container
}


def main() -> None:
    problems = 0
    for page in sorted(ROOT.rglob("*.html")):
        if "assets" in page.parts:
            continue
        html = page.read_text(encoding="utf-8")
        html_wo_ld = JSONLD_RE.sub("", html)

        # Collect ids present in the static markup.
        present = set(re.findall(r'\bid="([^"]+)"', html_wo_ld))

        wanted = set()
        for block in SCRIPT_RE.findall(html_wo_ld):
            wanted |= set(GET_BY_ID.findall(block))
            wanted |= set(QUERY_BY_ID.findall(block))

        missing = sorted(w for w in wanted if w not in present and w not in DYNAMIC)
        if missing:
            problems += 1
            rel = page.relative_to(ROOT).as_posix()
            print(f"FAIL {rel}: script references ids that do not exist:")
            for mid in missing:
                print(f"      #{mid}")

    print(f"\n{problems} pages with missing element references")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
