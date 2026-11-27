# -*- coding: utf-8 -*-
"""Maakt het eigen icoon van DraveBezorger (fietswiel + opgerolde krant + gouden vlaggetje), met Pillow."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "assets")
os.makedirs(A, exist_ok=True)
S = 512
im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.rounded_rectangle((16, 16, S - 16, S - 16), 96, fill=(36, 31, 51), outline=(181, 156, 255), width=14)
# fietswiel
cx, cy, r = 205, 330, 118
d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(25, 22, 30), width=30)
d.ellipse((cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6), outline=(70, 66, 80), width=6)
import math
for k in range(12):
    a = k * math.pi / 6
    d.line((cx, cy, cx + math.cos(a) * (r - 14), cy + math.sin(a) * (r - 14)), fill=(190, 190, 200), width=5)
d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=(200, 60, 70))
# opgerolde krant
d.rounded_rectangle((250, 120, 470, 210), 44, fill=(242, 240, 230), outline=(120, 120, 120), width=6)
for x in (300, 345, 390, 430):
    d.line((x, 132, x, 198), fill=(170, 170, 170), width=4)
d.rectangle((345, 120, 365, 210), fill=(200, 60, 60))
# brievenbus-vlaggetje
d.line((420, 470 - 210, 420, 470), fill=(70, 50, 30), width=12)
d.polygon([(420, 262), (488, 288), (420, 314)], fill=(224, 184, 90))
d.rounded_rectangle((350, 330, 470, 400), 24, fill=(60, 60, 72), outline=(20, 20, 26), width=6)
im.save(os.path.join(A, "icon.png"))
im.save(os.path.join(A, "icon.ico"), format="ICO", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("icoon gemaakt")
