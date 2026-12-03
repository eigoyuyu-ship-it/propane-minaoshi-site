#!/usr/bin/env python3
"""Generate original eyecatch / OGP / icon images (abstract flame motif).

No official logos or photos: warm gradient, translucent circles and a
simple flame polygon drawn with PIL, plus the article's short label.
"""
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SITE = "プロパンガス料金の見直し台帳"

TOP = (146, 64, 14)      # deep amber-brown
BOTTOM = (217, 119, 6)   # amber
FLAME = (251, 191, 36)
FLAME_IN = (253, 224, 130)


def gradient(w, h):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        r = int(TOP[0] + (BOTTOM[0] - TOP[0]) * t)
        g = int(TOP[1] + (BOTTOM[1] - TOP[1]) * t)
        b = int(TOP[2] + (BOTTOM[2] - TOP[2]) * t)
        for x in range(w):
            px[x, y] = (r, g, b)
    return img


def flame(draw, cx, cy, s, color):
    """Simple teardrop flame polygon."""
    pts = [
        (cx, cy - 1.00 * s),
        (cx + 0.34 * s, cy - 0.30 * s),
        (cx + 0.42 * s, cy + 0.18 * s),
        (cx + 0.30 * s, cy + 0.52 * s),
        (cx, cy + 0.66 * s),
        (cx - 0.30 * s, cy + 0.52 * s),
        (cx - 0.42 * s, cy + 0.18 * s),
        (cx - 0.30 * s, cy - 0.38 * s),
        (cx - 0.10 * s, cy - 0.55 * s),
    ]
    draw.polygon(pts, fill=color)


def eyecatch(label, path):
    w, h = 1200, 630
    img = gradient(w, h)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # translucent decorative circles
    for (x, y, r, a) in [(1050, 80, 190, 40), (120, 560, 150, 34), (980, 540, 90, 48), (240, 90, 60, 30)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 235, 200, a))
    img = Image.alpha_composite(img.convert("RGBA"), ov)
    d = ImageDraw.Draw(img)
    flame(d, 150, 300, 150, FLAME)
    flame(d, 150, 330, 82, FLAME_IN)
    f_title = ImageFont.truetype(FONT, 92)
    f_site = ImageFont.truetype(FONT, 36)
    d.text((270, 240), label, font=f_title, fill=(255, 255, 255))
    d.text((272, 380), SITE, font=f_site, fill=(255, 243, 224))
    img.convert("RGB").save(path, "PNG")
    print("wrote", path)


def og_default(path):
    w, h = 1200, 630
    img = gradient(w, h)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for (x, y, r, a) in [(1080, 60, 220, 40), (90, 580, 170, 34)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 235, 200, a))
    img = Image.alpha_composite(img.convert("RGBA"), ov)
    d = ImageDraw.Draw(img)
    flame(d, 600, 210, 130, FLAME)
    flame(d, 600, 235, 72, FLAME_IN)
    f1 = ImageFont.truetype(FONT, 84)
    f2 = ImageFont.truetype(FONT, 40)
    t1 = "プロパンガス料金の見直し台帳"
    bbox = d.textbbox((0, 0), t1, font=f1)
    d.text(((w - (bbox[2] - bbox[0])) / 2, 330), t1, font=f1, fill=(255, 255, 255))
    t2 = "検針票の読み方と料金の確認手順"
    bbox = d.textbbox((0, 0), t2, font=f2)
    d.text(((w - (bbox[2] - bbox[0])) / 2, 460), t2, font=f2, fill=(255, 243, 224))
    img.convert("RGB").save(path, "PNG")
    print("wrote", path)


def apple_icon(path):
    s = 180
    img = gradient(s, s)
    d = ImageDraw.Draw(img)
    flame(d, 90, 82, 62, FLAME)
    flame(d, 90, 95, 34, FLAME_IN)
    img.save(path, "PNG")
    print("wrote", path)


EYECATCH = {
    "kenshinhyo-yomikata": "検針票の読み方",
    "ryokin-kimarukata": "料金の決まり方",
    "musho-taio-keiyaku": "無償貸与契約とは",
    "chiiki-kokai-ryokin": "公表料金の調べ方",
    "tekisei-kakaku-keisan": "自分で計算する手順",
    "gas-kaisha-kaekata": "会社を変える手順",
    "mochiie-chintai-chigai": "持ち家と賃貸の違い",
    "toshigas-hikaku": "都市ガスと総額比較",
    "neage-tsuchi": "値上げ通知が来たら",
    "jikka-checklist": "実家のガス代チェック",
}

if __name__ == "__main__":
    import os
    base = os.path.join(os.path.dirname(__file__), "..", "public")
    for slug, label in EYECATCH.items():
        eyecatch(label, os.path.join(base, "eyecatch", f"{slug}.png"))
    og_default(os.path.join(base, "og-default.png"))
    apple_icon(os.path.join(base, "apple-touch-icon.png"))
