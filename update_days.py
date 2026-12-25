#!/usr/bin/env python3
"""Regenerate manifest.webmanifest + icons with days left to NEET (expected 2 May 2027, IST)."""
import json, datetime, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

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
        {"src": "icon-192-ring.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icon-512-ring.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icon-512-ring.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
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

# Icon picture is static premium ring; only manifest name updates daily.
print(name)
