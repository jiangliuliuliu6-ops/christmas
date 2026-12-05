"""Generate sitemap.xml and llms.txt for christmasgames.lol.

Only indexable pages are listed. The embedded game builds and the redirect
stubs are excluded because they must not compete with the page above them.

Run:  py tools\build_sitemap.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
SITE = "https://christmasgames.lol"
TODAY = "2026-12-05"

# (path, priority, changefreq, lastmod)
PAGES = [
    ("/", "1.0", "daily", TODAY),
    ("/games/christmas-wordle/", "0.9", "daily", TODAY),
    ("/games/christmas-gift-merge/", "0.9", "weekly", TODAY),
    ("/games/christmas-match/", "0.9", "weekly", TODAY),
    ("/games/frost-serpent/", "0.9", "weekly", TODAY),
    ("/tools/christmas-countdown/", "0.9", "daily", TODAY),
    ("/about/", "0.5", "monthly", TODAY),
    ("/contact/", "0.4", "monthly", TODAY),
    ("/privacy/", "0.3", "yearly", TODAY),
    ("/terms/", "0.3", "yearly", TODAY),
]

GAMES = [
    ("/games/christmas-wordle/", "Christmas Wordle",
     "Guess the five-letter Christmas word in six tries. A new festive word every day."),
    ("/games/christmas-gift-merge/", "Christmas Gift Merge",
     "Merge presents and build the perfect gift tower, up to the Royal Present."),
    ("/games/christmas-match/", "Christmas Match",
     "Flip festive cards and match all eight Christmas pairs in as few moves as possible."),
    ("/games/frost-serpent/", "Frost Serpent",
     "Steer the winter serpent through the snow, collect ornaments and grow longer."),
]


def build_sitemap() -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml"',
        '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">',
        "",
    ]
    for path, pri, freq, lastmod in PAGES:
        lines += [
            "  <url>",
            f"    <loc>{SITE}{path}</loc>",
            f"    <lastmod>{lastmod}</lastmod>",
            f"    <changefreq>{freq}</changefreq>",
            f"    <priority>{pri}</priority>",
        ]
        if path in [g[0] for g in GAMES]:
            slug = path.strip("/").split("/")[-1]
            img = {
                "christmas-wordle": 1,
                "christmas-gift-merge": 2,
                "christmas-match": 3,
                "frost-serpent": 4,
            }.get(slug, 1)
            lines += [
                "    <image:image>",
                f"      <image:loc>{SITE}/assets/related-{img}.webp</image:loc>",
                f"      <image:title>{GAMES[[g[0] for g in GAMES].index(path)][1]}</image:title>",
                "    </image:image>",
            ]
        lines += [
            "    <xhtml:link rel=\"alternate\" hreflang=\"en\" href=\"" + SITE + path + "\"/>",
            "    <xhtml:link rel=\"alternate\" hreflang=\"x-default\" href=\"" + SITE + path + "\"/>",
            "  </url>",
            "",
        ]
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def build_llms() -> str:
    out = [
        "# Christmas Games",
        "",
        "> Free festive browser games. No download, no signup, works on phone, tablet and desktop.",
        "",
        "Christmas Games is a small collection of Christmas-themed HTML5 games plus a live",
        "countdown to December 25. Every game runs entirely in the browser and is free to play.",
        "",
        "## Games",
        "",
    ]
    for path, title, desc in GAMES:
        out += [f"- [{title}]({SITE}{path}): {desc}"]
    out += [
        "",
        "## Tools",
        "",
        f"- [How Many Days Until Christmas]({SITE}/tools/christmas-countdown/): "
        "Live countdown showing days, hours, minutes and seconds until Christmas Day, "
        "December 25, in the visitor's own time zone. Also lists sleeps, weeks, weekends "
        "and working days remaining, and the weekday Christmas falls on for coming years.",
        "",
        "## About",
        "",
        f"- [About]({SITE}/about/): what the site is and how it works.",
        f"- [Contact]({SITE}/contact/): report a bug or suggest a game.",
        f"- [Privacy]({SITE}/privacy/): analytics, advertising and local storage.",
        f"- [Terms]({SITE}/terms/): terms of use.",
        "",
    ]
    return "\n".join(out)


def main() -> None:
    (ROOT / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    print("wrote sitemap.xml")
    (ROOT / "llms.txt").write_text(build_llms(), encoding="utf-8")
    print("wrote llms.txt")


if __name__ == "__main__":
    main()
