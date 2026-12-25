#!/usr/bin/env python3
import json, datetime, os
from PIL import Image, ImageDraw, ImageFont
EXAM = datetime.date(2027, 5, 2)
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
today = datetime.datetime.now(IST).date()
days = max(0, (EXAM - today).days)
name = f"{days} days to NEET" if days != 1 else "1 day to NEET"
short = f"{days}d to NEET"
manifest = {"name": name, "short_name": short, "description": "neet2027tracker - syllabus, revision, tests, voice targets and 9-PYQ chapter tests for NEET UG students. Exam date expected 2 May 2027, not yet announced by NTA.", "id": "/", "start_url": "/", "scope": "/", "display": "standalone", "background_color": "#0f172a", "theme_color": "#0f172a", "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}, {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
with open("manifest.webmanifest", "w") as f:
    json.dump(manifest, f, indent=2)
def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()
for size in (192, 512):
    img = Image.new("RGB", (size, size), (15, 23, 42))
    d = ImageDraw.Draw(img)
    pad = size // 16
    d.ellipse([pad, pad, size - pad, size - pad], outline=(245, 197, 66), width=max(4, size // 64))
    f1 = font(int(size * 0.42)); f2 = font(int(size * 0.13))
    d.text((size/2, size*0.40), str(days), font=f1, fill=(255,255,255), anchor="mm")
    d.text((size/2, size*0.70), "DAYS TO", font=f2, fill=(245,197,66), anchor="mm")
    d.text((size/2, size*0.84), "NEET", font=f2, fill=(245,197,66), anchor="mm")
    img.save(f"icon-{size}.png")
print(name)
