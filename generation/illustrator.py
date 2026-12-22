from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random

W, H = 1920, 1080
BG = [(170, 220, 245), (255, 224, 175), (183, 225, 190), (211, 199, 245)]

def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"]:
        try: return ImageFont.truetype(p, size)
        except: pass
    return ImageFont.load_default()

def draw_child(d, x, y, shirt, trousers, mood="happy", scale=1.0):
    # Friendly, simple original vector character.
    r = int(95*scale)
    d.ellipse((x-r, y-r, x+r, y+r), fill=(244, 194, 151), outline=(80, 65, 60), width=5)
    d.arc((x-r+15, y-r-15, x+r-15, y-r+90), 180, 350, fill=(65, 48, 40), width=22)
    d.ellipse((x-35*scale, y-15*scale, x-18*scale, y+5*scale), fill=(35,35,45))
    d.ellipse((x+18*scale, y-15*scale, x+35*scale, y+5*scale), fill=(35,35,45))
    if mood in ("sad", "uncertain"):
        d.arc((x-35*scale, y+25*scale, x+35*scale, y+65*scale), 200, 340, fill=(120,50,50), width=7)
    else:
        d.arc((x-35*scale, y+15*scale, x+35*scale, y+65*scale), 15, 165, fill=(120,50,50), width=7)
    d.rounded_rectangle((x-105*scale, y+90*scale, x+105*scale, y+350*scale),
                        radius=int(45*scale), fill=shirt, outline=(65,65,65), width=5)
    d.line((x-55*scale, y+350*scale, x-65*scale, y+520*scale), fill=trousers, width=int(42*scale))
    d.line((x+55*scale, y+350*scale, x+65*scale, y+520*scale), fill=trousers, width=int(42*scale))
    d.line((x-100*scale, y+150*scale, x-190*scale, y+270*scale), fill=(244,194,151), width=int(34*scale))
    d.line((x+100*scale, y+150*scale, x+190*scale, y+270*scale), fill=(244,194,151), width=int(34*scale))

def render_scene(scene, story, out_path):
    idx = scene["scene"]
    im = Image.new("RGB", (W,H), BG[(idx-1) % len(BG)])
    d = ImageDraw.Draw(im)
    # Ground and simple environment.
    d.rectangle((0,760,W,H), fill=(117,190,126))
    d.ellipse((120,600,520,980), fill=(98,175,111))
    d.ellipse((1450,590,1830,990), fill=(98,175,111))
    d.rounded_rectangle((130,160,1790,820), radius=65, outline=(255,255,255), width=12)
    # Scene-specific visual cues.
    label = scene["visual"].replace("_"," ").title()
    d.rounded_rectangle((70,50,600,145), radius=25, fill=(255,255,255))
    d.text((100,72), label, font=font(48), fill=(40,65,80))
    mood = scene["emotion"]
    draw_child(d, 760, 420, (39,160,170), (42,62,115), mood, 0.85)
    draw_child(d, 1160, 420, (235,126,112), (190,145,54), "happy" if mood=="happy" else "curious", 0.85)
    # Bottom story caption, legible and safe.
    caption = scene["narration"]
    words, lines, line = caption.split(), [], ""
    for word in words:
        test = (line + " " + word).strip()
        if d.textbbox((0,0), test, font=font(35))[2] > 1660:
            lines.append(line); line = word
        else: line = test
    if line: lines.append(line)
    d.rounded_rectangle((80,865,1840,1040), radius=35, fill=(255,255,255))
    for j, txt in enumerate(lines[:2]):
        d.text((120,885+j*62), txt, font=font(35), fill=(35,48,60))
    im.save(out_path, quality=92)

def create_all(story, out_dir):
    p = Path(out_dir) / "scenes"
    p.mkdir(parents=True, exist_ok=True)
    for s in story["scenes"]:
        render_scene(s, story, p / f"scene_{s['scene']:02d}.jpg")
    return p
