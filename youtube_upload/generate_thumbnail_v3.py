#!/usr/bin/env python3
"""
Thumbnail Generator v3 - "The Stat, Refined"
Design philosophy: ONE focal point. Mobile-readable. Zero clutter.
Elements: giant glowing "80%", red "WHO?", hooded silhouette, tiny model name.
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
from pathlib import Path

WIDTH = 1280
HEIGHT = 720

BLACK = (6, 6, 10)
NEON_GREEN = (0, 255, 136)
RED = (255, 45, 45)
WHITE = (245, 245, 250)
GRAY = (130, 130, 145)
ELECTRIC_BLUE = (0, 212, 255)


def get_font(size, bold=True):
    paths = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def glow_text(base_img, x, y, text, font, color, radius=18):
    """Draw text with a soft gaussian glow on its own layer."""
    layer = Image.new("RGBA", base_img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text((x, y), text, font=font, fill=color + (255,))
    glow = layer.filter(ImageFilter.GaussianBlur(radius))
    # boost the glow by pasting it a few times
    for _ in range(2):
        base_img.alpha_composite(glow)
    base_img.alpha_composite(layer)


def draw_silhouette(img, cx, base_y, height, color=(15, 15, 22), rim=ELECTRIC_BLUE):
    """Draw an anonymous hooded figure silhouette with a subtle rim light."""
    d = ImageDraw.Draw(img)
    w = height * 0.62
    top = base_y - height

    # Hood/head: teardrop shape
    head_r = height * 0.16
    head_cy = top + head_r
    d.ellipse([(cx - head_r, head_cy - head_r), (cx + head_r, head_cy + head_r)], fill=color)
    # Hood point
    d.polygon([(cx - head_r * 1.1, head_cy + head_r * 0.4),
               (cx, top - height * 0.06),
               (cx + head_r * 1.1, head_cy + head_r * 0.4)], fill=color)
    # Shoulders/body
    sh_w = w / 2
    sh_y = head_cy + head_r * 1.5
    d.polygon([(cx - sh_w, base_y), (cx - sh_w * 0.85, sh_y),
               (cx - head_r * 1.2, sh_y - head_r * 0.5),
               (cx + head_r * 1.2, sh_y - head_r * 0.5),
               (cx + sh_w * 0.85, sh_y), (cx + sh_w, base_y)], fill=color)

    # Question mark on the face area
    font_q = get_font(int(height * 0.16))
    q = "?"
    qb = d.textbbox((0, 0), q, font=font_q)
    qw, qh = qb[2] - qb[0], qb[3] - qb[1]
    d.text((cx - qw / 2 - qb[0], head_cy - qh / 2 - qb[1]), q, font=font_q, fill=(60, 60, 75))

    # Rim light on left edge of hood
    rim_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    rd = ImageDraw.Draw(rim_layer)
    rd.arc([(cx - head_r, head_cy - head_r), (cx + head_r, head_cy + head_r)],
           start=140, end=250, fill=rim + (180,), width=3)
    img.alpha_composite(rim_layer)


def create_thumbnail_v3(output_path):
    img = Image.new("RGBA", (WIDTH, HEIGHT), BLACK + (255,))

    # --- Background: soft green radial glow from center-left ---
    glow_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_layer)
    gx, gy = WIDTH // 2, HEIGHT // 2 - 20
    for r in range(420, 40, -12):
        alpha = int(26 * (1 - r / 420))
        gd.ellipse([(gx - r, gy - r), (gx + r, gy + r)],
                   fill=(0, int(alpha * 0.7), int(alpha * 0.4), alpha))
    img.alpha_composite(glow_layer)

    # Subtle scanlines
    d = ImageDraw.Draw(img)
    for y in range(0, HEIGHT, 5):
        d.line([(0, y), (WIDTH, y)], fill=(0, 0, 0, 60), width=1)

    # --- Silhouette (right side, behind text) ---
    draw_silhouette(img, cx=int(WIDTH * 0.82), base_y=HEIGHT + 30, height=520,
                    color=(14, 14, 21))

    # --- Giant 80% ---
    font_huge = get_font(330)
    text = "80%"
    tb = d.textbbox((0, 0), text, font=font_huge)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    x = (WIDTH - tw) // 2 - 90   # shift left to make room for silhouette
    y = (HEIGHT - th) // 2 - 60 - tb[1]

    # drop shadow
    d.text((x + 8, y + 10), text, font=font_huge, fill=(0, 25, 12, 255))
    glow_text(img, x, y, text, font_huge, NEON_GREEN, radius=22)
    d = ImageDraw.Draw(img)
    d.text((x, y), text, font=font_huge, fill=NEON_GREEN + (255,))

    # --- WHO? badge (top right, overlapping silhouette head) ---
    font_who = get_font(96)
    wt = "WHO?"
    wb = d.textbbox((0, 0), wt, font=font_who)
    ww, wh = wb[2] - wb[0], wb[3] - wb[1]
    wx, wy = WIDTH - ww - 70, 55
    glow_text(img, wx, wy, wt, font_who, RED, radius=14)
    d = ImageDraw.Draw(img)
    d.text((wx, wy), wt, font=font_who, fill=RED + (255,))

    # --- Bottom banner strip ---
    banner_top = HEIGHT - 92
    d.rectangle([(0, banner_top), (WIDTH, HEIGHT)], fill=(0, 0, 0, 215))

    font_sub = get_font(44)
    sub = "THE HARDEST AI CODING TEST"
    sb = d.textbbox((0, 0), sub, font=font_sub)
    sw = sb[2] - sb[0]
    d.text(((WIDTH - sw) // 2, banner_top + 12), sub, font=font_sub, fill=WHITE + (255,))

    font_tiny = get_font(24)
    model = "stealth/ox-alpha"
    mb = d.textbbox((0, 0), model, font=font_tiny)
    mw = mb[2] - mb[0]
    d.text(((WIDTH - mw) // 2, banner_top + 62), model, font=font_tiny, fill=ELECTRIC_BLUE + (220,))

    # Green accent line above banner
    d.rectangle([(0, banner_top - 4), (WIDTH, banner_top)], fill=NEON_GREEN + (255,))

    out = img.convert("RGB")
    out.save(output_path, "JPEG", quality=95)
    print(f"[OK] Thumbnail v3 saved: {output_path}")


def main():
    out_dir = Path(__file__).parent.parent / "video_output" / "thumbnails"
    out_dir.mkdir(parents=True, exist_ok=True)
    output = out_dir / "thumbnail_concept_1_v3.jpg"

    print("=" * 60)
    print("Thumbnail Generator v3 - 'The Stat, Refined'")
    print("=" * 60)
    create_thumbnail_v3(str(output))
    print(f"  Size: {output.stat().st_size / 1024:.0f} KB")
    print(f"  Dimensions: {WIDTH}x{HEIGHT}")
    print()
    print("v3 design changes vs refined:")
    print("  - Single focal point: giant glowing 80%")
    print("  - Added anonymous hooded silhouette with '?' face")
    print("  - Removed clutter (FREE tag, stats block, BEATS arrow)")
    print("  - Clean bottom banner: claim + model name")
    print("  - True gaussian glow via alpha compositing")
    print("=" * 60)


if __name__ == "__main__":
    main()
