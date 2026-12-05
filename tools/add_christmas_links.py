"""Add a low-key Christmas Games link to the existing site network.

Why a plain text link instead of a card or a partner strip:
  A visible "partner" or "recommended games" block on a horror fan portal
  screams "this is a network of sites", which is exactly what the operator
  does not want a competitor to find by reading the source. A small text link
  in the footer reads like ordinary site furniture.

Implementation notes:
  - The link goes inside the existing <footer>, before the closing tag, so it
    inherits the page's own footer styling and needs no new CSS file.
  - The anchor carries rel="noopener" and target="_blank", matching the
    convention already used by the sibling links on these sites.
  - The href is a full absolute URL, which is what makes it a real dofollow
    link. Obfuscating it with a redirector would throw away the equity the
    link is supposed to pass, so the URL stays literal in the source.
  - The wording is neutral ("More browser games") rather than promotional, so
    it does not read as an ad slot.

Run:  py tools\add_christmas_links.py [--dry-run]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TARGET_URL = "https://christmas.puzzleflash.com/"
TARGET_TEXT = "More browser games"

# The marker makes the block idempotent: running the script twice must not
# append a second link.
MARKER = "christmas.puzzleflash.com"

SNIPPET = (
    '<p class="related-sites-note" style="margin-top:14px;font-size:13px;'
    'opacity:0.65;line-height:1.6">'
    f'<a href="{TARGET_URL}" target="_blank" rel="noopener" '
    'style="color:inherit;text-decoration:underline">'
    f"{TARGET_TEXT}</a></p>"
)

# Every site in the network, mapped to the local checkout that builds it.
# Each entry is (path relative to D:\yy, the page the link goes on).
SITES = [
    ("helpingyourboyfriend", "index.html"),
    ("zelisracing", "index.html"),
    ("pufferparty", "index.html"),
    ("everylastgrain", "index.html"),
    ("noillirk", "index.html"),
    ("throwfoodforanimals", "index.html"),
    ("adatewithdeath", "index.html"),
    ("crowdict", "index.html"),
    ("pokemonarena2d", "index.html"),
    ("pokebonk1", "index.html"),
    ("dummywar", "index.html"),
    ("youarehamster", "index.html"),
    ("udontgetit", "index.html"),
    ("thebigwalk", "index.html"),
    ("suzysays", "index.html"),
    ("streetleaguefootball", "index.html"),
    ("radiantoptimizer", "index.html"),
    ("prisonersvn", "index.html"),
    ("pokesurvivor", "index.html"),
    ("pokemonsurvivor", "index.html"),
    ("packchoicer", "index.html"),
    ("noomiclone", "index.html"),
    ("noillirk2", "index.html"),
    ("chibichu", "index.html"),
    ("extremedemongacha", "index.html"),
    ("unrpa\\cloudfare-kingdomofmarionettes", "index.html"),
]

ROOT = Path(r"D:\yy")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    changed: list[str] = []
    skipped: list[str] = []

    for rel_dir, page_name in SITES:
        path = ROOT / rel_dir / page_name
        if not path.is_file():
            skipped.append(f"{rel_dir}: no {page_name}")
            continue

        html = path.read_text(encoding="utf-8")

        if MARKER in html:
            skipped.append(f"{rel_dir}: link already present")
            continue

        m = re.search(r"</footer>", html)
        if not m:
            skipped.append(f"{rel_dir}: no </footer> to anchor to")
            continue

        # Insert just before the closing footer tag.
        new_html = html[: m.start()] + SNIPPET + html[m.start() :]

        if args.dry_run:
            changed.append(f"{rel_dir}/{page_name} (would change)")
        else:
            path.write_text(new_html, encoding="utf-8")
            changed.append(f"{rel_dir}/{page_name}")

    print("=== CHANGED ===" if changed else "=== CHANGED: none ===")
    for c in changed:
        print("  ", c)

    print("\n=== SKIPPED ===" if skipped else "\n=== SKIPPED: none ===")
    for s in skipped:
        print("  ", s)

    print(f"\n{len(changed)} changed, {len(skipped)} skipped")
    sys.exit(0)


if __name__ == "__main__":
    main()
