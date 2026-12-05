"""Generate the Christmas portal brand assets.

Outputs into D:\\yy\\christmas\\assets:
  favicon.ico, favicon-16x16.png, favicon-32x32.png, apple-touch-icon.png
  safari-pinned-tab.svg, site.webmanifest
  logo.png, og-image.jpg, cover.jpg, thumbnail.jpg
  hero.jpg
  related-1..N.webp sidecards

Palette: pine green, holly red, gold, frost white, night blue.
"""
import math
import os
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"D:\yy\christmas")
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

# ---- palette -----------------------------------------------------------
PINE_DEEP = (16, 46, 32)
PINE = (30, 77, 43)
PINE_LIGHT = (40, 105, 59)
HOLLY = (179, 19, 43)
HOLLY_BRIGHT = (226, 46, 74)
GOLD = (212, 160, 23)
GOLD_LIGHT = (255, 215, 0)
FROST = (240, 244, 238)
CREAM = (245, 230, 200)
NIGHT = (8, 14, 20)
NIGHT_2 = (14, 26, 34)

random.seed(1225)


def font(size: int, bold: bool = False) -> ImageFont.FreeFreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/verdanab.ttf" if bold else "C:/Windows/Fonts/verdana.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


def night_bg(w: int, h: int) -> Image.Image:
    """Dark winter night with a radial glow and falling snow."""
    img = Image.new("RGB", (w, h), NIGHT)
    glow = Image.new("RGB", (w, h), NIGHT_2)
    gd = ImageDraw.Draw(glow)
    gd.ellipse(
        [-w * 0.25, -h * 0.55, w * 0.75, h * 0.62],
        fill=(38, 70, 58),
    )
    glow = glow.filter(ImageFilter.GaussianBlur(radius=max(w, h) // 9))
    img = Image.blend(img, glow, 0.85)

    d = ImageDraw.Draw(img)
    # stars
    for _ in range(int(w * h / 5200)):
        x = random.randint(0, w - 1)
        y = random.randint(0, int(h * 0.62))
        r = random.choice([1, 1, 1, 2])
        shade = random.randint(150, 235)
        d.ellipse([x, y, x + r, y + r], fill=(shade, shade, min(255, shade + 12)))
    # snow
    for _ in range(int(w * h / 3000)):
        x = random.randint(0, w - 1)
        y = random.randint(0, h - 1)
        r = random.choice([1, 1, 2, 2, 3])
        shade = random.randint(150, 225)
        d.ellipse([x, y, x + r, y + r], fill=(shade, shade + 6, shade + 12))
    return img


def draw_tree(d: ImageDraw.ImageDraw, cx: int, base: int, scale: float) -> None:
    """Stylised Christmas tree centred on cx."""
    tiers = [
        (0.62, 0.30),
        (0.50, 0.22),
        (0.38, 0.15),
    ]
    y = base
    for width_f, height_f in tiers:
        w = int(200 * scale * width_f)
        h = int(200 * scale * height_f)
        top = y - h
        d.polygon(
            [(cx, top), (cx - w // 2, y), (cx + w // 2, y)],
            fill=PINE,
        )
        y = top + int(h * 0.62)

    # trunk
    d.rectangle(
        [cx - int(7 * scale), base - int(6 * scale),
         cx + int(7 * scale), base + int(26 * scale)],
        fill=(74, 48, 30),
    )
    # star
    sy = y - int(10 * scale)
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = (18 if i % 2 == 0 else 8) * scale
        pts.append((cx + rad * math.cos(ang), sy + rad * math.sin(ang)))
    d.polygon(pts, fill=GOLD_LIGHT)

    # baubles
    palette = [HOLLY_BRIGHT, GOLD_LIGHT, FROST, (255, 140, 60)]
    for i in range(18):
        ang = random.uniform(0, math.pi * 2)
        rad = random.uniform(0.15, 1.0)
        rx = cx + int(math.sin(ang) * rad * 95 * scale)
        ry = base - int(random.uniform(0.15, 0.9) * 150 * scale)
        r = max(2, int(5 * scale))
        d.ellipse([rx - r, ry - r, rx + r, ry + r], fill=random.choice(palette))


def banner(img: Image.Image, title: str, sub: str) -> Image.Image:
    """Draw the branded bottom banner used on cover / og images."""
    w, h = img.size
    d = ImageDraw.Draw(img)
    band_h = int(h * 0.30)
    y0 = h - band_h
    d.rectangle([0, y0, w, h], fill=(10, 18, 14))
    d.rectangle([0, y0, w, y0 + max(2, h // 180)], fill=HOLLY)

    tf = font(max(22, int(h * 0.105)), bold=True)
    sf = font(max(13, int(h * 0.052)))

    def centered(text: str, fnt, y: int, fill) -> None:
        bbox = d.textbbox((0, 0), text, font=fnt)
        d.text(((w - (bbox[2] - bbox[0])) / 2, y), text, font=fnt, fill=fill)

    centered(title, tf, y0 + int(band_h * 0.14), FROST)
    centered(sub, sf, y0 + int(band_h * 0.62), GOLD_LIGHT)
    return img


def save_ico(img: Image.Image, path: Path) -> None:
    img.save(path, format="ICO", sizes=[(16, 16), (32, 32), (48, 48)])


def main() -> None:
    # ---------- favicon set ----------
    size = 512
    icon = night_bg(size, size)
    d = ImageDraw.Draw(icon)
    draw_tree(d, size // 2, int(size * 0.80), scale=size / 260)
    icon.save(ASSETS / "favicon-512x512.png")
    save_ico(icon, ASSETS / "favicon.ico")

    for px in (16, 32, 180):
        im = icon.resize((px, px), Image.LANCZOS)
        im.save(ASSETS / f"favicon-{px}x{px}.png")
    icon.resize((180, 180), Image.LANCZOS).save(ASSETS / "apple-touch-icon.png")

    # ---------- logo (square) ----------
    logo = night_bg(512, 512)
    d = ImageDraw.Draw(logo)
    draw_tree(d, 256, int(512 * 0.78), scale=512 / 300)
    logo.save(ASSETS / "logo.png")
    logo.save(ASSETS / "thumbnail.jpg", quality=90)
    logo.resize((512, 512), Image.LANCZOS).save(ASSETS / "cover.jpg", quality=90)

    # ---------- OG image ----------
    og = night_bg(1200, 630)
    d = ImageDraw.Draw(og)
    # Banner occupies the bottom 30%; the tree must sit fully above it.
    draw_tree(d, 250, 420, scale=1.05)
    d = ImageDraw.Draw(og)
    banner(og, "Christmas Games", "Free browser games to play this holiday")
    og.save(ASSETS / "og-image.jpg", quality=88)
    og.save(ASSETS / "hero.jpg", quality=88)

    # ---------- safari pinned tab ----------
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        '<rect width="64" height="64" fill="#0e1e17"/>'
        '<path d="M32 12 L50 40 H14 Z" fill="#1e4d2b"/>'
        '<path d="M32 22 L45 44 H19 Z" fill="#28693b"/>'
        '<circle cx="32" cy="8" r="4" fill="#ffd700"/>'
        '<rect x="29" y="44" width="6" height="10" fill="#4a301e"/>'
        "</svg>"
    )
    (ASSETS / "safari-pinned-tab.svg").write_text(svg, encoding="utf-8")

    # ---------- webmanifest ----------
    manifest = {
        "name": "Christmas Games",
        "short_name": "Christmas Games",
        "description": "Free Christmas-themed browser games. Play instantly, no download.",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "orientation": "portrait",
        "background_color": "#080e14",
        "theme_color": "#1e4d2b",
        "icons": [
            {"src": "/favicon-192x192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/favicon-512x512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "/favicon-512x512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    icon.resize((192, 192), Image.LANCZOS).save(ASSETS / "favicon-192x192.png")
    import json

    (ASSETS / "site.webmanifest").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # ---------- related sidecards ----------
    # Titles must match the real game names, because these images are used as
    # the game cards on the homepage and as og:image on the game pages.
    titles = [
        "Christmas\nWordle",
        "Christmas\nGift Merge",
        "Christmas\nMatch",
        "Frost\nSerpent",
    ]
    for i, title in enumerate(titles, start=1):
        card = night_bg(480, 300)
        cd = ImageDraw.Draw(card)
        draw_tree(cd, 78, 262, scale=0.66)
        cd = ImageDraw.Draw(card)
        lines = title.split("\n")
        tf = font(28, bold=True)
        y = 96 if len(lines) > 1 else 120
        for line in lines:
            cd.text((140, y), line, font=tf, fill=FROST)
            bbox = cd.textbbox((140, y), line, font=tf)
            if line is lines[-1]:
                cd.rectangle([140, y + 38, bbox[2], y + 43], fill=HOLLY)
            y += 44
        card.save(ASSETS / f"related-{i}.webp", "WEBP", quality=85)

    print("assets written to", ASSETS)
    for p in sorted(ASSETS.iterdir()):
        print("  ", p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
