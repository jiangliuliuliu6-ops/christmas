"""Rewrite the public origin everywhere it is hardcoded.

The site was built against christmasgames.lol, which is not registered. It now
serves from a subdomain of a zone already in this Cloudflare account, so the
canonical tags, hreflang, og:url, sitemap, llms.txt, robots.txt, the
analytics data-domain and the in-page SITE constant all have to point at the
live origin instead.

The generated files (game pages, static pages, sitemap, llms.txt) are rebuilt
from templates that import site_config, so this script only has to handle the
hand-written files: index.html, the countdown tool page, robots.txt, _headers,
assets/app.js and assets/ad-banner.js.

Run:  py tools/sync_origin.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
sys.path.insert(0, str(Path(__file__).parent))
from site_config import SITE, DOMAIN  # noqa: E402

OLD_SITE = "https://christmasgames.lol"
OLD_DOMAIN = "christmasgames.lol"

# Files written by hand rather than by a generator.
HANDWRITTEN = [
    ROOT / "index.html",
    ROOT / "contact" / "index.html",
    ROOT / "tools" / "christmas-countdown" / "index.html",
    ROOT / "robots.txt",
    ROOT / "_headers",
    ROOT / "assets" / "app.js",
    ROOT / "assets" / "ad-banner.js",
]


def main() -> None:
    changed = 0
    for path in HANDWRITTEN:
        if not path.is_file():
            print("skip (missing)", path)
            continue
        text = path.read_text(encoding="utf-8")
        original = text
        text = text.replace(OLD_SITE, SITE)
        text = text.replace(OLD_DOMAIN, DOMAIN)
        if text != original:
            path.write_text(text, encoding="utf-8")
            changed += 1
            print("rewrote", path.relative_to(ROOT))
    print(f"\n{changed} files updated -> {SITE}")


if __name__ == "__main__":
    main()
