#!/usr/bin/env python3
"""Regenerate manifest.webmanifest + icons with days left to NEET (expected 2 May 2027, IST)."""
import json, datetime, os
from PIL import Image, ImageDraw, ImageFont

EXAM = datetime.date(2027, 5, 2)  # expected, not yet announced by NTA
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
today = datetime.datetime.now(IST).date()
days = max(0, (EXAM - today).days)
name = f"{days} days to NEET" if days != 1 else "1 day to NEET"
short = f"{days}d to NEET"

manifest = {
    "name": name,
    "short_name": short,
    "description": "Neet 2027 Tracker - syllabus, revision, tests, voice targets and 9-PYQ chapter tests for NEET UG students. Exam date expected 2 May 2027, not yet announced by NTA.",
    "id": "/",
    "start_url": "/",
    "scope": "/",
    "display": "standalone",
    "background_color": "#0f172a",
    "theme_color": "#0f172a",
    "icons": [
        {"src": "icon-192-premium.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icon-512-premium.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icon-512-premium.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
with open("manifest.webmanifest", "w") as f:
    json.dump(manifest, f, indent=2)

def font(size, serif=False):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"] if serif else \
            ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

for size in (192, 512):
    # Premium deep-navy vertical gradient
    img = Image.new("RGB", (size, size))
    px = img.load()
    top, bot = (16, 32, 58), (6, 12, 24)
    for y in range(size):
        t = y / max(1, size - 1)
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        for x in range(size):
            px[x, y] = c
    d = ImageDraw.Draw(img, "RGBA")
    # soft emerald glow bottom, gold double ring
    pad = int(size * 0.075)
    d.ellipse([pad, pad, size-pad, size-pad], outline=(212, 175, 55, 255), width=max(3, size//72))
    pad2 = int(size * 0.105)
    d.ellipse([pad2, pad2, size-pad2, size-pad2], outline=(212, 175, 55, 90), width=max(1, size//256))
    # small gold diamond at top of ring
    cx, cy, r = size/2, pad, max(4, size//42)
    d.polygon([(cx, cy-r), (cx+r, cy), (cx, cy+r), (cx-r, cy)], fill=(245, 197, 66, 255))
    num = str(days)
    d.text((size/2, size*0.42), num, font=font(int(size*0.32), serif=True), fill=(248,250,252,255), anchor="mm")
    d.line([size*0.36, size*0.625, size*0.64, size*0.625], fill=(212,175,55,200), width=max(2, size//170))
    d.text((size/2, size*0.705), "DAYS TO NEET", font=font(int(size*0.072)), fill=(245,197,66,255), anchor="mm")
    d.text((size/2, size*0.805), "2027", font=font(int(size*0.075)), fill=(147,161,184,255), anchor="mm")
    img.save(f"icon-{size}-premium.png")
    img.save(f"icon-{size}.png")
print(name)
