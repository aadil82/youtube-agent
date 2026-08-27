#!/usr/bin/env python3
"""
Refined Thumbnail Generator - Concept 1: The Stat
More dramatic, bolder colors, more elements.
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path

WIDTH = 1280
HEIGHT = 720

# Enhanced color palette
BLACK = (5, 5, 5)
DARK_BG = (12, 12, 18)
NEON_GREEN = (0, 255, 136)
BRIGHT_GREEN = (50, 255, 150)
RED = (255, 50, 50)
BRIGHT_RED = (255, 80, 80)
ORANGE = (255, 160, 0)
ELECTRIC_BLUE = (0, 212, 255)
WHITE = (255, 255, 255)
DARK_GRAY = (40, 40, 50)
MEDIUM_GRAY = (150, 150, 160)
GOLD = (255, 215, 0)


def get_font(size, bold=False):
    font_paths = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_glow_text(draw, x, y, text, font, color, glow_radius=10, glow_color=None):
    """Draw text with glow effect."""
    if glow_color is None:
        glow_color = tuple(max(0, c - 100) for c in color)

    # Outer glow layers
    for r in range(glow_radius, 0, -1):
        alpha = int(80 * (1 - r / glow_radius))
        gc = tuple(min(255, c + alpha) for c in glow_color)
        for dx in range(-r, r+1, max(1, r//3)):
            for dy in range(-r, r+1, max(1, r//3)):
                draw.text((x + dx, y + dy), text, font=font, fill=gc)

    # Main text
    draw.text((x, y), text, font=font, fill=color)


def draw_terminal_border(draw, margin=25, color=ELECTRIC_BLUE):
    """Draw terminal-style corner brackets."""
    bracket_len = 50
    bracket_w = 3
    # Top-left
    draw.line([(margin, margin), (margin + bracket_len, margin)], fill=color, width=bracket_w)
    draw.line([(margin, margin), (margin, margin + bracket_len)], fill=color, width=bracket_w)
    # Top-right
    draw.line([(WIDTH - margin, margin), (WIDTH - margin - bracket_len, margin)], fill=color, width=bracket_w)
    draw.line([(WIDTH - margin, margin), (WIDTH - margin, margin + bracket_len)], fill=color, width=bracket_w)
    # Bottom-left
    draw.line([(margin, HEIGHT - margin), (margin + bracket_len, HEIGHT - margin)], fill=color, width=bracket_w)
    draw.line([(margin, HEIGHT - margin), (margin, HEIGHT - margin - bracket_len)], fill=color, width=bracket_w)
    # Bottom-right
    draw.line([(WIDTH - margin, HEIGHT - margin), (WIDTH - margin - bracket_len, HEIGHT - margin)], fill=color, width=bracket_w)
    draw.line([(WIDTH - margin, HEIGHT - margin), (WIDTH - margin, HEIGHT - margin - bracket_len)], fill=color, width=bracket_w)


def create_refined_thumbnail(output_path):
    """
    Refined Concept 1: More dramatic, bolder, more elements.
    """
    img = Image.new("RGB", (WIDTH, HEIGHT), DARK_BG)
    draw = ImageDraw.Draw(img)

    # === BACKGROUND EFFECTS ===

    # Subtle grid pattern
    for y in range(0, HEIGHT, 6):
        draw.line([(0, y), (WIDTH, y)], fill=(18, 18, 25), width=1)
    for x in range(0, WIDTH, 6):
        draw.line([(x, 0), (x, HEIGHT)], fill=(18, 18, 25), width=1)

    # Radial glow behind center
    for r in range(300, 0, -5):
        alpha = int(25 * (1 - r / 300))
        color = (0, 10 + alpha, 5 + alpha // 2)
        cx, cy = WIDTH // 2, HEIGHT // 2 - 30
        draw.ellipse([(cx - r, cy - r), (cx + r, cy + r)], fill=color)

    # === MAIN ELEMENT: 80% ===

    font_huge = get_font(320, bold=True)
    text = "80%"
    bbox = draw.textbbox((0, 0), text, font=font_huge)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (WIDTH - tw) // 2
    y = (HEIGHT - th) // 2 - 50

    # Intense glow effect - multiple layers
    for r in range(20, 0, -1):
        intensity = int(40 * (1 - r / 20))
        gc = (0, 150 + intensity, 80 + intensity // 2)
        offsets = [(-r, 0), (r, 0), (0, -r), (0, r),
                   (-r//2, -r//2), (r//2, r//2), (-r//2, r//2), (r//2, -r//2)]
        for dx, dy in offsets:
            draw.text((x + dx, y + dy), text, font=font_huge, fill=gc)

    # Shadow
    draw.text((x + 6, y + 6), text, font=font_huge, fill=(0, 30, 15))

    # Main 80% text
    draw.text((x, y), text, font=font_huge, fill=NEON_GREEN)

    # === PERCENT SIGN HIGHLIGHT ===

    # Small "%" symbol accent
    font_pct = get_font(48, bold=True)
    draw.text((x + tw + 10, y + 20), "%", font=font_pct, fill=BRIGHT_GREEN)

    # === "WHO?" TEXT - TOP RIGHT ===

    font_question = get_font(90, bold=True)
    q_text = "WHO?"
    q_bbox = draw.textbbox((0, 0), q_text, font=font_question)
    qw = q_bbox[2] - q_bbox[0]
    qx = WIDTH - qw - 100
    qy = 70

    # Red glow
    for r in range(15, 0, -1):
        intensity = int(30 * (1 - r / 15))
        gc = (200 + intensity, 30, 30)
        draw.text((qx - r, qy), q_text, font=font_question, fill=gc)
        draw.text((qx + r, qy), q_text, font=font_question, fill=gc)
        draw.text((qx, qy - r), q_text, font=font_question, fill=gc)
        draw.text((qx, qy + r), q_text, font=font_question, fill=gc)

    # Main "WHO?"
    draw.text((qx, qy), q_text, font=font_question, fill=RED)

    # Question mark underline
    draw.line([(qx, qy + 100), (qx + qw, qy + 100)], fill=RED, width=3)

    # === "THE HARDEST AI CODING TEST" - BOTTOM CENTER ===

    font_sub = get_font(34, bold=True)
    sub_text = "THE HARDEST AI CODING TEST"
    s_bbox = draw.textbbox((0, 0), sub_text, font=font_sub)
    sw = s_bbox[2] - s_bbox[0]
    sx = (WIDTH - sw) // 2
    sy = HEIGHT - 75
    draw.text((sx, sy), sub_text, font=font_sub, fill=MEDIUM_GRAY)

    # === COMPARISON STATS - LEFT SIDE ===

    font_small = get_font(22, bold=False)
    font_stat = get_font(28, bold=True)

    stats_left = [
        ("GPT-5.6", "52%", RED),
        ("Claude Fable", "65%", ORANGE),
    ]

    for i, (name, score, color) in enumerate(stats_left):
        sy = 180 + i * 55
        draw.text((60, sy), name, font=font_small, fill=MEDIUM_GRAY)
        draw.text((60, sy + 22), score, font=font_stat, fill=color)

    # Arrow pointing to OX Alpha
    draw.text((60, 320), "vs", font=font_small, fill=DARK_GRAY)
    draw.line([(100, 340), (140, 360)], fill=DARK_GRAY, width=2)
    draw.line([(140, 360), (100, 380)], fill=DARK_GRAY, width=2)

    # === "FREE" TAG - TOP LEFT ===

    font_free = get_font(28, bold=True)
    # Green box
    box_x, box_y = 60, 60
    draw.rectangle([(box_x - 10, box_y - 5), (box_x + 100, box_y + 35)],
                   fill=NEON_GREEN, outline=None)
    draw.text((box_x, box_y), "FREE", font=font_free, fill=BLACK)

    # === "ANONYMOUS" TAG - TOP CENTER ===

    font_anon = get_font(24, bold=True)
    anon_text = "ANONYMOUS MODEL"
    a_bbox = draw.textbbox((0, 0), anon_text, font=font_anon)
    aw = a_bbox[2] - a_bbox[0]
    ax = (WIDTH - aw) // 2
    ay = 45
    draw.text((ax, ay), anon_text, font=font_anon, fill=ORANGE)

    # === MODEL NAME - BOTTOM RIGHT ===

    font_model = get_font(20, bold=True)
    model_text = "stealth/ox-alpha"
    m_bbox = draw.textbbox((0, 0), model_text, font=font_model)
    mw = m_bbox[2] - m_bbox[0]
    mx = WIDTH - mw - 80
    my = HEIGHT - 75
    draw.text((mx, my), model_text, font=font_model, fill=ELECTRIC_BLUE)

    # === "BEATS" ARROW - RIGHT SIDE ===

    font_beats = get_font(36, bold=True)
    beats_text = "BEATS"
    b_bbox = draw.textbbox((0, 0), beats_text, font=font_beats)
    bw = b_bbox[2] - b_bbox[0]
    bx = WIDTH - bw - 100
    by = HEIGHT // 2 + 80
    draw.text((bx, by), beats_text, font=font_beats, fill=GOLD)

    # Down arrow
    draw.line([(bx + bw // 2, by + 45), (bx + bw // 2, by + 80)], fill=GOLD, width=3)
    draw.line([(bx + bw // 2 - 10, by + 70), (bx + bw // 2, by + 85)], fill=GOLD, width=3)
    draw.line([(bx + bw // 2 + 10, by + 70), (bx + bw // 2, by + 85)], fill=GOLD, width=3)

    # === TERMINAL BORDER ===

    draw_terminal_border(draw, color=ELECTRIC_BLUE)

    # === SCANLINE OVERLAY ===

    for y in range(0, HEIGHT, 4):
        draw.line([(0, y), (WIDTH, y)], fill=(0, 0, 0), width=1)

    # === FINAL OUTPUT ===

    img.save(output_path, "JPEG", quality=95)
    print(f"[OK] Refined thumbnail saved: {output_path}")


def main():
    out_dir = Path(__file__).parent.parent / "video_output" / "thumbnails"
    out_dir.mkdir(parents=True, exist_ok=True)

    output = out_dir / "thumbnail_concept_1_refined.jpg"

    print("=" * 60)
    print("Refined Thumbnail Generator - Concept 1")
    print("=" * 60)

    create_refined_thumbnail(str(output))

    size_kb = output.stat().st_size / 1024
    print(f"  Size: {size_kb:.0f} KB")
    print(f"  Dimensions: {WIDTH}x{HEIGHT}")
    print()
    print("Improvements:")
    print("  - Intensified glow effects on '80%'")
    print("  - Added comparison stats (GPT-5.6: 52%, Claude: 65%)")
    print("  - Added 'FREE' tag")
    print("  - Added 'ANONYMOUS MODEL' label")
    print("  - Added model name 'stealth/ox-alpha'")
    print("  - Added 'BEATS' arrow element")
    print("  - Enhanced color contrast and drama")
    print("  - Added grid background pattern")
    print("=" * 60)


if __name__ == "__main__":
    main()
