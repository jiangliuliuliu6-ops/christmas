"""Inject the self-hosted analytics snippet into every page that lacks it.

The snippet is the Plausible CE v1 tracker with the hostname swapped to the
self-hosted endpoint. It is byte-compatible with the original tracker apart
from the host, so no other change is needed on the page.

Run:  py tools/inject_analytics.py
"""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
import sys
sys.path.insert(0, str(Path(__file__).parent))
from site_config import DOMAIN, ANALYTICS_API, ANALYTICS_JS

SNIPPET = (
    '<!-- Privacy-friendly analytics (self-hosted) -->\n'
    f'<script defer data-domain="{DOMAIN}" '
    f'data-api="{ANALYTICS_API}" '
    f'src="{ANALYTICS_JS}"></script>'
)


def main() -> None:
    changed = 0
    for page in sorted(ROOT.rglob("*.html")):
        if "assets" in page.parts:
            continue
        # The playable builds run inside an iframe on the page above them.
        # Counting them separately would double-count a single play.
        if page.name == "game.html":
            print("skip (iframe build)", page.relative_to(ROOT))
            continue
        html = page.read_text(encoding="utf-8")
        if "analytics.over-dose.org/js/app.js" in html:
            print("skip (already present)", page.relative_to(ROOT))
            continue
        if "</body>" not in html:
            print("WARN no </body>:", page.relative_to(ROOT))
            continue
        html = html.replace("</body>", SNIPPET + "\n</body>", 1)
        page.write_text(html, encoding="utf-8")
        changed += 1
        print("injected", page.relative_to(ROOT))
    print(f"\n{changed} pages updated")


if __name__ == "__main__":
    main()
