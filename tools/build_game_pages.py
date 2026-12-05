"""Generate the per-game pages for christmasgames.lol.

Every game page is produced from one data array so the layout, the JSON-LD
VideoGame block, the FAQ block and the sidebar stay identical across games.
The games themselves are self-contained HTML files under /games/ and are
embedded with an iframe.

Run:  py tools/build_game_pages.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(r"D:\yy\christmas")
from site_config import SITE, DOMAIN, ANALYTICS_API, ANALYTICS_JS

GAMES = [
    {
        "slug": "christmas-wordle",
        "title": "Christmas Wordle",
        "file": "christmas-wordle.html",
        "img": 1,
        "tag": "Word game",
        "genre": "Word puzzle",
        "desc": "Guess the five-letter Christmas word in six tries. A new festive word unlocks every day.",
        "lead": "Guess the five-letter holiday word in six tries. A new festive word unlocks every day of the season, and every missed day stays playable so you can catch up on the whole month.",
        "steps": [
            ("Type a five-letter word", "Use the on-screen keyboard or your own keyboard. Any word in the dictionary is accepted, not only Christmas words."),
            ("Read the tiles", "Green means the letter is in the right spot, gold means the letter is in the word but elsewhere, grey means it is not in the word at all."),
            ("Use the festive hint", "Stuck? Every word comes with a one-line seasonal clue to nudge you in the right direction."),
        ],
        "features": [
            ("A new word every day", "The puzzle follows the real calendar, from December 1 through New Year's Day."),
            ("Catch up any time", "Missed a few days? Every unlocked day stays open, so you can play the whole month."),
            ("Works on your phone", "The on-screen keyboard is touch-friendly, so it plays fine on a phone or tablet."),
        ],
        "faq": [
            ("Is there a Christmas Wordle?", "Yes. This is a festive word game with a new five-letter holiday word each day. Each word has a seasonal clue, and there is no daily limit on how many past days you can replay."),
            ("How many guesses do I get?", "Six, the same as the classic game. If you run out of guesses, the answer is revealed so you can learn the word and try it again tomorrow."),
            ("Can I play past days?", "Yes. Every day that has already unlocked stays available from the day strip below the board, so you can go back and play any earlier puzzle."),
            ("Do I need an account?", "No. There is no sign-up and no login. Your progress is stored only in your own browser."),
        ],
        "extra": "Every word in Christmas Wordle comes from a festive list — MERRY, CAROL, FROST, COCOA, HOLLY, TINSEL, SCROOGE and more. The clue for each day leans on the season rather than giving the answer away.",
    },
    {
        "slug": "christmas-gift-merge",
        "title": "Christmas Gift Merge",
        "file": "christmas-gift-merge.html",
        "img": 2,
        "tag": "Merge puzzle",
        "genre": "Puzzle",
        "desc": "Slide and merge presents together to build the perfect gift tower, all the way up to the Royal Present.",
        "lead": "Slide presents across the board and merge two of the same gift into a bigger one. Keep merging all the way up the ladder until you build the Royal Present and complete the tree.",
        "steps": [
            ("Slide the presents", "Swipe or use the arrow keys to push every present toward one side of the board."),
            ("Merge matching gifts", "Two identical gifts merge into the next size up — two candies become a cookie, two cookies become a candle."),
            ("Climb the ladder", "Work your way from a plain gift up to the bauble, the bell, the star, the tree and finally the Royal Present."),
        ],
        "features": [
            ("Twelve gift tiers", "Every tier has its own icon and colour, so the board reads clearly at a glance as it fills up."),
            ("Undo a mistake", "Made a move you did not mean? Undo steps back one move at a time."),
            ("Built for one hand", "Swipe controls make it comfortable to play on a phone while you wait for the turkey."),
        ],
        "faq": [
            ("How do I merge presents?", "Move two gifts of the same kind next to each other and slide them together. They combine into the next size up automatically."),
            ("What is the goal?", "Merge your way up the ladder to the Royal Present. When you reach it, the tree is complete and your score is what you built it with."),
            ("How do I score points?", "Each merge scores points, and bigger merges score considerably more. Your best score is kept in your browser between sessions."),
            ("What happens when the board fills up?", "If there is no free space and no possible merge left, the game ends and shows your final score. Starting a new game resets the board."),
        ],
        "extra": "The ladder runs from a plain wrapped gift through candy, cookie, candle, bauble, bell, star and snowflake, then sleigh, reindeer and the Christmas tree itself. Each merge doubles the value of what you merge, so a single Royal Present is worth a lot of points.",
    },
    {
        "slug": "christmas-match",
        "title": "Christmas Match",
        "file": "christmas-match.html",
        "img": 3,
        "tag": "Memory game",
        "genre": "Memory",
        "desc": "Flip the festive cards and match all eight Christmas pairs in as few moves as you can.",
        "lead": "A calm festive memory game. Flip two cards at a time and find all eight Christmas pairs — the gift, the tree, the snowman, the bell, the candle, the stocking, the reindeer and Santa.",
        "steps": [
            ("Flip two cards", "Tap any two cards to turn them over and see what is underneath."),
            ("Remember the positions", "The cards stay face up briefly if they match. If they do not, they turn back down."),
            ("Clear the board", "Match all eight pairs using as few moves as possible."),
        ],
        "features": [
            ("Eight festive pairs", "Christmas icons you actually recognise — no abstract shapes to memorise."),
            ("No timer, no pressure", "Take your time. Nothing is counting down while you think."),
            ("Plays on a phone", "Large tap targets make it easy to play one-handed."),
        ],
        "faq": [
            ("How do I play Christmas Match?", "Tap a card to flip it, then tap a second card. If the two images match they stay face up; if they do not, both turn back down. Match all eight pairs to clear the board."),
            ("How many pairs are there?", "Eight pairs, sixteen cards in total. The pairs are the gift, Christmas tree, snowman, bell, candle, stocking, reindeer and Santa."),
            ("Is there a time limit?", "No. The game is deliberately calm and un-timed, which makes it a good choice for younger players or a quiet half hour after dinner."),
            ("How is the move count worked?", "A move is counted every time you flip a second card. Matching a pair in as few moves as possible is the natural way to play, but the game does not penalise you for taking longer."),
        ],
        "extra": "Because the board is only sixteen cards, this is the quickest of the four games to finish — usually under two minutes. It is the one to reach for when you want something festive and low-effort between other holiday plans.",
    },
    {
        "slug": "frost-serpent",
        "title": "Frost Serpent",
        "file": "frost-serpent.html",
        "img": 4,
        "tag": "Arcade",
        "genre": "Arcade",
        "desc": "Steer the winter serpent through the snow, collect ornaments and grow longer without biting yourself.",
        "lead": "A festive twist on the classic snake game. Guide the frost serpent across the snow, collect baubles to grow longer, and try to reach a high score before you run into yourself.",
        "steps": [
            ("Steer the serpent", "Use the arrow keys or WASD on a keyboard, swipe on a phone, or tap the on-screen pad."),
            ("Collect the ornaments", "Every bauble you eat scores points and makes the serpent one segment longer."),
            ("Do not bite yourself", "Hitting a wall or your own tail ends the run. The serpent speeds up as you collect."),
        ],
        "features": [
            ("Grows as you play", "Every ornament collected adds a segment, so the board gets tighter as you score."),
            ("Four ways to steer", "Keyboard, swipe and an on-screen directional pad all work, on desktop and mobile alike."),
            ("Best score saved", "Your best run is kept in your browser so you always have something to beat."),
        ],
        "faq": [
            ("How do I control the serpent?", "Arrow keys or W A S D on a keyboard, swipe in any direction on a phone, or use the on-screen pad under the board."),
            ("What happens when I hit a wall?", "The run ends and your score is shown. Press Play again to start a fresh run immediately."),
            ("Does the game get faster?", "Yes. Each ornament you collect makes the serpent move slightly faster, so the pace builds up as your score climbs."),
            ("Is my score saved?", "Your best score is stored in your own browser only. Nothing is uploaded and there is no account to create."),
        ],
        "extra": "The ornaments you collect are the festive baubles — red, gold, blue, purple and orange — so the board fills with colour as your score climbs. Hit P mid-run if somebody needs your attention; the game pauses where you left it.",
    },
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} — Play Free Online | Christmas Games</title>
<meta name="description" content="{desc} Play free in your browser on phone, tablet and desktop. No download, no signup.">
<meta name="keywords" content="{slug}, {title}, christmas games, free christmas games, browser game, online game, holiday game">
<meta name="author" content="Christmas Games">
<meta name="theme-color" content="#1e4d2b">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="rating" content="General">
<meta name="language" content="English">

<link rel="canonical" href="{url}/games/{slug}/">
<link rel="alternate" hreflang="en" href="{url}/games/{slug}/">
<link rel="alternate" hreflang="x-default" href="{url}/games/{slug}/">

<meta property="og:type" content="video.game">
<meta property="og:site_name" content="Christmas Games">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{title} — Play Free Online | Christmas Games">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}/games/{slug}/">
<meta property="og:image" content="{url}/assets/related-{img}.webp">
<meta property="og:image:secure_url" content="{url}/assets/related-{img}.webp">
<meta property="og:image:type" content="image/webp">

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} — Play Free Online | Christmas Games">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{url}/assets/related-{img}.webp">

<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/assets/site.webmanifest">
<link rel="stylesheet" href="/assets/style.css?v=r1">

<script type="application/ld+json">
{video_game_json}
</script>
<script type="application/ld+json">
{faq_json}
</script>
</head>
<body>

<nav class="nav">
  <div class="nav-in">
    <a class="brand" href="/"><img src="/assets/logo.png" alt="Christmas Games"><span>Christmas Games</span></a>
    <div class="nav-links">
      <a href="/" class="hide-sm">All games</a>
      <a href="/tools/christmas-countdown/" class="hide-sm">Countdown</a>
      <select class="lang-select" id="langSelect" aria-label="Language">
        <option value="en">English</option>
        <option value="fr">Fran&#231;ais</option>
        <option value="de">Deutsch</option>
        <option value="ja">&#26085;&#26412;&#35486;</option>
        <option value="pt">Portugu&#234;s</option>
      </select>
    </div>
  </div>
</nav>

<div class="wrap">
  <div class="crumb"><a href="/">Home</a> / Games / {title}</div>

  <div class="game-layout">
    <div class="play-column">
      <section class="hero">
        <h1 class="page-title">{title}</h1>
        <p class="lead">{lead}</p>
      </section>

      <section class="player" id="player">
        <div class="cover" style="background-image:url('/assets/related-{img}.webp')">
          <div class="cover-in">
            <h2>{title}</h2>
            <button class="play" id="playGame" data-i18n="play">Play Now</button>
          </div>
        </div>
        <iframe id="gameFrame" src="about:blank" data-src="/games/{slug}/game.html"
                title="{title}" allow="autoplay; fullscreen; gamepad; pointer-lock" allowfullscreen></iframe>
        <button class="mobile-fullscreen-exit" id="fsExit" aria-label="Close fullscreen">&#215;</button>
      </section>

      <div class="toolbar">
        <strong>{title}</strong>
        <button class="toolbtn" id="share" data-i18n="share">Share</button>
        <button class="toolbtn" id="fsBtn" data-i18n="fullscreen">Fullscreen</button>
      </div>

      <div class="ad-slot">
        <div class="ad-label">Sponsored</div>
        <div data-ad-container></div>
      </div>

      <section class="panel">
        <h2>How to play {title}</h2>
        <p>{lead}</p>
        <div class="steps">
{steps}
        </div>

        <h3>Game features</h3>
        <ul>
{features}
        </ul>

        <h3>Extra tips</h3>
        <p>{extra}</p>
      </section>

      <section class="panel">
        <h2>Frequently asked questions</h2>
        <div class="faq">
{faq}
        </div>
      </section>

      <div class="ad-slot">
        <div class="ad-label">Sponsored</div>
        <div data-ad-container></div>
      </div>
    </div>

    <aside class="related-sidebar">
      <div class="related-heading">More to play</div>
      <div class="related-list">
{related}
      </div>
    </aside>
  </div>
</div>

<footer class="footer">
  <nav>
    <a href="/">All games</a>
    <a href="/tools/christmas-countdown/">Christmas countdown</a>
    <a href="/about/">About</a>
    <a href="/privacy/">Privacy</a>
    <a href="/terms/">Terms</a>
  </nav>
  <p>&copy; 2026 Christmas Games &middot; Free festive browser games, no download required.</p>
</footer>

<script src="/assets/ad-config.js"></script>
<script src="/assets/ad-banner.js"></script>
<script src="/assets/app.js?v=r1" defer></script>

<!-- Privacy-friendly analytics (self-hosted) -->
<script defer data-domain="{DOMAIN}" data-api="{ANALYTICS_API}" src="{ANALYTICS_JS}"></script>
</body>
</html>
"""


def build_video_game(g: dict) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "VideoGame",
        "name": g["title"],
        "url": f"{SITE}/games/{g['slug']}/",
        "image": f"{SITE}/assets/related-{g['img']}.webp",
        "description": g["desc"],
        "genre": [g["genre"], "Casual", "Christmas"],
        "gamePlatform": "Web Browser",
        "playMode": "SinglePlayer",
        "applicationCategory": "Game",
        "operatingSystem": "Any",
        "inLanguage": "en",
        "isAccessibleForFree": True,
        "publisher": {"@type": "Organization", "name": "Christmas Games"},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }
    return json.dumps(data, ensure_ascii=False, indent=2)


def build_faq(g: dict) -> str:
    entities = []
    for q, a in g["faq"]:
        entities.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    return json.dumps(
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": entities},
        ensure_ascii=False, indent=2,
    )


def main() -> None:
    # Copy each game file into the public /games/<slug>/ folder as game.html,
    # so the page itself lives at /games/<slug>/index.html and the playable
    # build sits next to it.
    for g in GAMES:
        src = ROOT / "assets" / "games" / g["file"]
        dst_dir = ROOT / "games" / g["slug"]
        dst_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst_dir / "game.html")

    for g in GAMES:
        steps = "\n".join(
            f'          <div class="step"><strong>{i}. {t}</strong><p>{d}</p></div>'
            for i, (t, d) in enumerate(g["steps"], start=1)
        )
        features = "\n".join(
            f'          <li><strong>{t}.</strong> {d}</li>' for t, d in g["features"]
        )
        faq = "\n".join(
            f'        <details><summary>{q}</summary><p>{a}</p></details>' for q, a in g["faq"]
        )
        related = "\n".join(
            f'        <a class="related-card" href="/games/{o["slug"]}/">'
            f'<img src="/assets/related-{o["img"]}.webp" alt="{o["title"]}" loading="lazy" width="480" height="300">'
            f'<b>{o["title"]}</b></a>'
            for o in GAMES if o["slug"] != g["slug"]
        )

        html = TEMPLATE.format(
            title=g["title"],
            slug=g["slug"],
            file=g["file"],
            img=g["img"],
            genre=g["genre"],
            desc=g["desc"],
            lead=g["lead"],
            extra=g["extra"],
            url=SITE,
            DOMAIN=DOMAIN,
            ANALYTICS_API=ANALYTICS_API,
            ANALYTICS_JS=ANALYTICS_JS,
            steps=steps,
            features=features,
            faq=faq,
            related=related,
            video_game_json=build_video_game(g),
            faq_json=build_faq(g),
        )
        out = ROOT / "games" / g["slug"] / "index.html"
        out.write_text(html, encoding="utf-8")
        print("wrote", out, len(html), "bytes")


if __name__ == "__main__":
    main()
