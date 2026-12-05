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
  - Every page of every site is covered, not just the home page. These sites
    have roughly 1,800 pages between them and the inner pages carry most of
    the organic traffic, so a home-page-only link would leave most of that
    traffic on the table.

Run:  py tools/add_christmas_links.py [--dry-run] [--home-only]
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
SITES = [
    "helpingyourboyfriend",
    "zelisracing",
    "pufferparty",
    "everylastgrain",
    "noillirk",
    "throwfoodforanimals",
    "adatewithdeath",
    "crowdict",
    "pokemonarena2d",
    "pokebonk1",
    "dummywar",
    "youarehamster",
    "udontgetit",
    "thebigwalk",
    "suzysays",
    "streetleaguefootball",
    "radiantoptimizer",
    "prisonersvn",
    "pokesurvivor",
    "pokemonsurvivor",
    "packchoicer",
    "noomiclone",
    "noillirk2",
    "chibichu",
    "extremedemongacha",
    "unrpa\\cloudfare-kingdomofmarionettes",
]

# Directories that hold no published pages. The .tmp* and profile directories
# are browser-profile leftovers and build scratch space; touching them would
# add noise to the repository for pages nobody ever sees.
SKIP_DIRS = {
    ".git", "node_modules", "dist", "_site", "out", "build", "_build",
    ".next", ".min", ".openai", "guide-content", "tools", ".wrangler",
    "__pycache__", ".deploy-staging", ".github", "public", "src",
    "_scratch", "_build", "site",
}

ROOT = Path(r"D:\yy")


def site_pages(rel_dir: str, home_only: bool) -> list[Path]:
    """Every publishable HTML page of a site, home page first."""
    base = ROOT / rel_dir
    if not base.is_dir():
        return []

    if home_only:
        home = base / "index.html"
        return [home] if home.is_file() else []

    pages: list[Path] = []
    for path in base.rglob("*.html"):
        rel_parts = path.relative_to(base).parts
        # Any dot-prefixed directory is scratch space or a tool profile, never
        # a published page.
        if any(part.startswith(".") or part in SKIP_DIRS for part in rel_parts):
            continue
        # A .bak file is a leftover copy, not a published page.
        if path.name.endswith(".bak"):
            continue
        pages.append(path)

    home = base / "index.html"
    pages = [p for p in pages if p != home]
    if home.is_file():
        pages.insert(0, home)
    return pages


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument(
        "--home-only",
        action="store_true",
        help="Only touch the home page of each site.",
    )
    args = ap.parse_args()

    changed: list[str] = []
    skipped: list[str] = []

    for rel_dir in SITES:
        pages = site_pages(rel_dir, args.home_only)
        if not pages:
            skipped.append(f"{rel_dir}: no pages found")
            continue

        for path in pages:
            rel = path.relative_to(ROOT).as_posix()

            try:
                html = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                skipped.append(f"{rel}: not utf-8")
                continue

            if MARKER in html:
                continue

            m = re.search(r"</footer>", html)
            if not m:
                skipped.append(f"{rel}: no </footer> to anchor to")
                continue

            # Insert just before the closing footer tag.
            new_html = html[: m.start()] + SNIPPET + html[m.start() :]

            if args.dry_run:
                changed.append(rel)
            else:
                path.write_text(new_html, encoding="utf-8")
                changed.append(rel)

    print(f"=== CHANGED: {len(changed)} ===")
    for c in changed[:40]:
        print("  ", c)
    if len(changed) > 40:
        print(f"   ... and {len(changed) - 40} more")

    print(f"\n=== SKIPPED: {len(skipped)} ===")
    for s in skipped[:20]:
        print("  ", s)
    if len(skipped) > 20:
        print(f"   ... and {len(skipped) - 20} more")

    print(f"\n{len(changed)} changed, {len(skipped)} skipped")
    sys.exit(0)


if __name__ == "__main__":
    main()
