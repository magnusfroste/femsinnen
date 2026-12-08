#!/usr/bin/env python3
"""gor_ikon.py – ikoner, favicon och kortbild för Fem sinnen.
Motivet är ett öga ur spelet – ingen bokstav."""
import os
from PIL import Image, ImageDraw

BL = (63, 111, 143, 255)
MORK = (47, 86, 110, 255)
CREME = (253, 248, 236, 255)
VIT = (255, 255, 255, 255)
HÄR = os.path.dirname(os.path.abspath(__file__))
UT = os.path.join(HÄR, "public")


def icon(size, full_bleed=False, safe=1.0):
    S = size * 4
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if full_bleed:
        d.rectangle([0, 0, S, S], fill=BL)
    else:
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=BL)
    k = S * safe
    m = (S - k) / 2
    cx, cy = m + k * 0.5, m + k * 0.5
    w, h = k * 0.62, k * 0.38
    d.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=CREME)
    r = k * 0.145
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=MORK)
    r2 = k * 0.055
    d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(20, 24, 30, 255))
    d.ellipse([cx + r * 0.25, cy - r * 0.6, cx + r * 0.75, cy - r * 0.1], fill=VIT)
    return im.resize((size, size), Image.LANCZOS)


def main():
    icon(512).save(os.path.join(UT, "icon-512.png"))
    icon(192).save(os.path.join(UT, "icon-192.png"))
    icon(180, full_bleed=True).save(os.path.join(UT, "apple-touch-icon.png"))
    icon(512, full_bleed=True, safe=0.72).save(os.path.join(UT, "icon-maskable-512.png"))
    icon(192, full_bleed=True, safe=0.72).save(os.path.join(UT, "icon-maskable-192.png"))
    icon(48).save(os.path.join(UT, "favicon-48.png"))
    icon(64).save(os.path.join(UT, "favicon.png"))

    W, H = 1200, 900
    im = Image.new("RGB", (W, H), (247, 242, 230))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([70, 60, W - 70, 520], radius=40, fill=(255, 253, 247), outline=(226, 218, 198), width=8)
    for i, c in enumerate([(192, 57, 43), (224, 123, 57), (232, 181, 58), (111, 154, 95), (74, 127, 165), (91, 75, 138)]):
        r = 330 - i * 34
        d.arc([600 - r, 300 - r, 600 + r, 300 + r], 180, 360, fill=c, width=30)
    d.ellipse([880, 90, 970, 180], fill=(232, 181, 58))
    labels = ["Ögat", "Örat", "Näsan", "Tungan", "Handen"]
    x0, y0, cw, ch, gap = 70, 590, 196, 230, 25
    for i, lab in enumerate(labels):
        x = x0 + i * (cw + gap)
        d.rounded_rectangle([x, y0, x + cw, y0 + ch], radius=28, fill=(255, 253, 247), outline=(221, 212, 192), width=8)
        cx, cy = x + cw // 2, y0 + 92
        if lab == "Ögat":
            d.ellipse([cx - 62, cy - 38, cx + 62, cy + 38], fill=(255, 255, 255), outline=(47, 42, 36), width=7)
            d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(74, 127, 165))
            d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(20, 24, 30))
        elif lab == "Örat":
            d.arc([cx - 46, cy - 62, cx + 46, cy + 62], 40, 320, fill=(47, 42, 36), width=9)
            d.arc([cx - 26, cy - 34, cx + 22, cy + 34], 40, 300, fill=(47, 42, 36), width=8)
        elif lab == "Näsan":
            d.polygon([(cx, cy - 70), (cx - 34, cy + 30), (cx + 34, cy + 30)], fill=(232, 180, 140), outline=(47, 42, 36))
        elif lab == "Tungan":
            d.rounded_rectangle([cx - 34, cy - 62, cx + 34, cy + 50], radius=30, fill=(232, 143, 154), outline=(47, 42, 36), width=7)
        else:
            d.rounded_rectangle([cx - 44, cy - 56, cx + 44, cy + 56], radius=26, fill=(232, 180, 140), outline=(47, 42, 36), width=7)
        d.text((cx, y0 + 190), lab, fill=(47, 42, 36), anchor="mm")
    im.save(os.path.join(UT, "kort.png"))
    print("ikoner + kort.png skrivna")


if __name__ == "__main__":
    main()
