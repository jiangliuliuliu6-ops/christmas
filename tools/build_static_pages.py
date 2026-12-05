"""Generate the static legal / about pages.

Run:  py tools/build_static_pages.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
from site_config import SITE, DOMAIN, ANALYTICS_API, ANALYTICS_JS

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Christmas Games</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}/{slug}/">
<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css?v=r1">
</head>
<body>
<nav class="nav"><div class="nav-in">
  <a class="brand" href="/"><img src="/assets/logo.png" alt="Christmas Games"><span>Christmas Games</span></a>
  <div class="nav-links"><a href="/">All games</a></div>
</div></nav>
<div class="wrap narrow">
  <div class="crumb"><a href="/">Home</a> / {title}</div>
  <h1 class="page-title">{title}</h1>
{body}
</div>
<footer class="footer">
  <nav>
    <a href="/">All games</a>
    <a href="/tools/christmas-countdown/">Christmas countdown</a>
    <a href="/about/">About</a>
    <a href="/privacy/">Privacy</a>
    <a href="/terms/">Terms</a>
  </nav>
  <p>&copy; 2026 Christmas Games</p>
</footer>
<script src="/assets/ad-config.js"></script>
<script src="/assets/ad-banner.js"></script>
<script src="/assets/app.js?v=r1" defer></script>

<!-- Privacy-friendly analytics (self-hosted) -->
<script defer data-domain="{DOMAIN}" data-api="{ANALYTICS_API}" src="{ANALYTICS_JS}"></script>
</body>
</html>
"""

PAGES = {
    "about": {
        "title": "About Christmas Games",
        "desc": "What Christmas Games is, which games it hosts, and how the site is built.",
        "body": """
  <div class="panel">
    <p><strong>Christmas Games</strong> is a small collection of festive browser games built for the holiday season. Every game is free, runs entirely in your browser, and needs no download, no account and no install.</p>
    <h2>What is on the site</h2>
    <ul>
      <li><a href="/games/christmas-wordle/" style="color:#ffd700">Christmas Wordle</a> &mdash; guess the five-letter holiday word, a new one each day</li>
      <li><a href="/games/christmas-gift-merge/" style="color:#ffd700">Christmas Gift Merge</a> &mdash; merge presents and build the perfect gift tower</li>
      <li><a href="/games/christmas-match/" style="color:#ffd700">Christmas Match</a> &mdash; a calm festive memory game</li>
      <li><a href="/games/frost-serpent/" style="color:#ffd700">Frost Serpent</a> &mdash; a winter snake arcade game</li>
      <li><a href="/tools/christmas-countdown/" style="color:#ffd700">Christmas countdown</a> &mdash; a live countdown to December 25 in your own time zone</li>
    </ul>
    <h2>How it works</h2>
    <p>Each game is a single self-contained HTML5 page that runs locally in your browser. There is no account system, no server that stores your progress and nothing for you to install. Your best scores stay in your own browser and are never uploaded.</p>
    <h2>Who it is for</h2>
    <p>Anyone looking for something festive to play during the holidays &mdash; on a phone during a long family dinner, on a laptop while the gifts wrap up, or on a tablet handed round the room. Nothing here needs more than a minute to learn.</p>
    <h2>Contact</h2>
    <p>Questions or a bug to report? Use the form on the <a href="/contact/" style="color:#ffd700">contact page</a>.</p>
  </div>
""",
    },
    "privacy": {
        "title": "Privacy Policy",
        "desc": "How Christmas Games handles data, cookies and analytics.",
        "body": """
  <div class="panel">
    <h2>Summary</h2>
    <p>This site does not ask you to create an account, does not ask for your name or email, and does not sell or share your personal information. It is built to be played without giving anything away.</p>

    <h2>Game progress</h2>
    <p>Best scores and puzzle progress are stored using your browser's local storage. That data stays on your device. It is never uploaded to us, and clearing your browser data removes it.</p>

    <h2>Analytics</h2>
    <p>We use a privacy-friendly analytics service to count visits and understand which pages are useful. It records aggregated page views and does not build a profile of you across other websites. You can opt out of these measurements in your browser or by using the Do Not Track setting.</p>

    <h2>Advertising</h2>
    <p>This site displays advertising supplied by an ad network. Third-party vendors, including Google, may use cookies to serve ads based on your prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this and/or other sites on the internet.</p>
    <p>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener nofollow" style="color:#ffd700">Google Ads Settings</a>, or opt out of a third-party vendor's cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener nofollow" style="color:#ffd700">aboutads.info/choices</a>.</p>

    <h2>Third-party content</h2>
    <p>Games are embedded from our own servers. Advertising is served by third parties whose own privacy policies govern the data they collect.</p>

    <h2>Children</h2>
    <p>This site is suitable for all ages and does not knowingly collect personal information from children under 13. If you believe a child has provided personal information, contact us and we will remove it.</p>

    <h2>Contact</h2>
    <p>For any privacy question, use the <a href="/contact/" style="color:#ffd700">contact page</a>.</p>
  </div>
""",
    },
    "terms": {
        "title": "Terms of Use",
        "desc": "The terms that apply when you use Christmas Games.",
        "body": """
  <div class="panel">
    <h2>Using the site</h2>
    <p>Christmas Games is provided for personal, non-commercial use. You may play the games, share links to them and quote short excerpts from the pages. You may not republish the games as your own, resell them, or use automated systems to scrape the site.</p>

    <h2>The games</h2>
    <p>All games on this site are original works built for this site. They are provided &ldquo;as is&rdquo;, without warranty of any kind. We do our best to keep them working, but we do not guarantee that they will be free of errors, that they will always be available, or that a particular device or browser is supported.</p>

    <h2>Advertising</h2>
    <p>The site is supported by advertising. Advertisements are served by third parties and we do not endorse the products or services shown in them. We are not responsible for the content of third-party advertisements or for any interaction you have with an advertiser.</p>

    <h2>Your content</h2>
    <p>Scores and puzzle progress you create remain yours. Because they are stored only in your own browser, we never receive them and cannot recover them for you if you clear your browser data.</p>

    <h2>Intellectual property</h2>
    <p>Unless stated otherwise, the games, text, artwork and code on this site belong to Christmas Games. Icons used in the games are standard emoji characters. You are welcome to link to any page here.</p>

    <h2>Limitation of liability</h2>
    <p>To the fullest extent permitted by law, Christmas Games is not liable for any loss arising from your use of the site or your reliance on its content.</p>

    <h2>Changes</h2>
    <p>These terms may be updated from time to time. Continued use of the site after a change means you accept the updated terms.</p>

    <h2>Contact</h2>
    <p>Questions about these terms? Use the <a href="/contact/" style="color:#ffd700">contact page</a>.</p>
  </div>
""",
    },
}


def main() -> None:
    for slug, p in PAGES.items():
        out_dir = ROOT / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        html = HEAD.format(
            title=p["title"],
            desc=p["desc"],
            slug=slug,
            url=SITE,
            DOMAIN=DOMAIN,
            ANALYTICS_API=ANALYTICS_API,
            ANALYTICS_JS=ANALYTICS_JS,
            body=p["body"],
        )
        (out_dir / "index.html").write_text(html, encoding="utf-8")
        print("wrote", out_dir / "index.html")

    # Cloudflare Pages serves 404.html for any path it cannot resolve. Without
    # it, unknown paths fall back to the homepage with a 200 status, which
    # search engines read as a soft 404 and a page that exists at two URLs.
    not_found = HEAD.format(
        title="Page not found",
        desc="The page you are looking for is not here. Browse the festive games instead.",
        slug="404",
        url=SITE,
        DOMAIN=DOMAIN,
        ANALYTICS_API=ANALYTICS_API,
        ANALYTICS_JS=ANALYTICS_JS,
        body="""
  <div class="panel">
    <h2>That page is not here</h2>
    <p>The link may be old or mistyped. Here is everything on the site:</p>
    <ul>
      <li><a href="/games/christmas-wordle/" style="color:#ffd700">Christmas Wordle</a> &mdash; guess the five-letter holiday word</li>
      <li><a href="/games/christmas-gift-merge/" style="color:#ffd700">Christmas Gift Merge</a> &mdash; merge presents into a gift tower</li>
      <li><a href="/games/christmas-match/" style="color:#ffd700">Christmas Match</a> &mdash; a calm festive memory game</li>
      <li><a href="/games/frost-serpent/" style="color:#ffd700">Frost Serpent</a> &mdash; steer the winter serpent through the snow</li>
      <li><a href="/tools/christmas-countdown/" style="color:#ffd700">How many days until Christmas</a> &mdash; a live countdown</li>
    </ul>
    <p><a href="/">Back to all games</a></p>
  </div>
""",
    )
    not_found = not_found.replace(
        '<meta name="robots" content="index, follow">',
        '<meta name="robots" content="noindex, follow">',
    )
    # The 404 page is served for every unresolvable path, so it has no address
    # of its own and must not advertise one as canonical.
    not_found = not_found.replace(
        '<link rel="canonical" href="' + SITE + '/404/">',
        "",
    )
    (ROOT / "404.html").write_text(not_found, encoding="utf-8")
    print("wrote", ROOT / "404.html")


if __name__ == "__main__":
    main()
