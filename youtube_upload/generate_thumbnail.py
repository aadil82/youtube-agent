#!/usr/bin/env python3
"""
Generate YouTube thumbnail images using Pillow.
Creates 3 concepts from the thumbnail design document.
YouTube thumbnail: 1280x720 pixels
"""

from PIL import Image, ImageDraw, ImageFont
import os
from pathlib import Path


# YouTube thumbnail dimensions
WIDTH = 1280
HEIGHT = 720

# Colors
BLACK = (10, 10, 10)
NEON_GREEN = (0, 255, 136)
ELECTRIC_BLUE = (0, 212, 255)
RED = (255, 68, 68)
WHITE = (255, 255, 255)
DARK_GRAY = (30, 30, 30)
MEDIUM_GRAY = (120, 120, 120)
GREEN_DIM = (0, 180, 100)


def get_font(size, bold=False):
    """Get a font, falling back to default if needed."""
    font_paths = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeui.ttf",
    ]
    for path in font_paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def create_concept_1_stat(output_path):
    """
    Concept 1: "The Stat"
    Giant "80%" in neon green on black, "WHO?" in red.
    Terminal aesthetic, minimal, high contrast.
    """
    img = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
    draw = ImageDraw.Draw(img)

    # Subtle grid/scanline effect for terminal feel
    for y in range(0, HEIGHT, 4):
        draw.line([(0, y), (WIDTH, y)], fill=(15, 15, 15), width=1)

    # Giant "80%" in center — neon green
    font_huge = get_font(280, bold=True)
    text = "80%"
    bbox = draw.textbbox((0, 0), text, font=font_huge)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (WIDTH - tw) // 2
    y = (HEIGHT - th) // 2 - 40

    # Glow effect (draw multiple times with offset)
    for offset in range(8, 0, -1):
        glow_color = (0, 100 + (offset * 15), 60 + (offset * 8))
        draw.text((x - offset, y), text, font=font_huge, fill=glow_color)
        draw.text((x + offset, y), text, font=font_huge, fill=glow_color)
        draw.text((x, y - offset), text, font=font_huge, fill=glow_color)
        draw.text((x, y + offset), text, font=font_huge, fill=glow_color)

    # Main text
    draw.text((x, y), text, font=font_huge, fill=NEON_GREEN)

    # "WHO?" in red, top right
    font_question = get_font(72, bold=True)
    q_text = "WHO?"
    q_bbox = draw.textbbox((0, 0), q_text, font=font_question)
    qw = q_bbox[2] - q_bbox[0]
    qx = WIDTH - qw - 80
    qy = 60

    # Red glow
    for offset in range(5, 0, -1):
        draw.text((qx - offset, qy), q_text, font=font_question, fill=(150, 20, 20))
        draw.text((qx + offset, qy), q_text, font=font_question, fill=(150, 20, 20))
    draw.text((qx, qy), q_text, font=font_question, fill=RED)

    # Bottom subtitle
    font_sub = get_font(36, bold=False)
    sub_text = "THE HARDEST AI CODING TEST"
    sub_bbox = draw.textbbox((0, 0), sub_text, font=font_sub)
    sw = sub_bbox[2] - sub_bbox[0]
    sx = (WIDTH - sw) // 2
    sy = HEIGHT - 80
    draw.text((sx, sy), sub_text, font=font_sub, fill=MEDIUM_GRAY)

    # Thin green line under "80%"
    line_y = y + th + 30
    line_x1 = x + tw // 4
    line_x2 = x + tw * 3 // 4
    draw.line([(line_x1, line_y), (line_x2, line_y)], fill=NEON_GREEN, width=3)

    # Corner brackets for terminal feel
    bracket_len = 40
    bracket_w = 3
    # Top-left
    draw.line([(30, 30), (30 + bracket_len, 30)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(30, 30), (30, 30 + bracket_len)], fill=ELECTRIC_BLUE, width=bracket_w)
    # Top-right
    draw.line([(WIDTH - 30, 30), (WIDTH - 30 - bracket_len, 30)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(WIDTH - 30, 30), (WIDTH - 30, 30 + bracket_len)], fill=ELECTRIC_BLUE, width=bracket_w)
    # Bottom-left
    draw.line([(30, HEIGHT - 30), (30 + bracket_len, HEIGHT - 30)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(30, HEIGHT - 30), (30, HEIGHT - 30 - bracket_len)], fill=ELECTRIC_BLUE, width=bracket_w)
    # Bottom-right
    draw.line([(WIDTH - 30, HEIGHT - 30), (WIDTH - 30 - bracket_len, HEIGHT - 30)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(WIDTH - 30, HEIGHT - 30), (WIDTH - 30, HEIGHT - 30 - bracket_len)], fill=ELECTRIC_BLUE, width=bracket_w)

    img.save(output_path, "JPEG", quality=95)
    print(f"[OK] Concept 1 (The Stat) saved: {output_path}")


def create_concept_2_comparison(output_path):
    """
    Concept 2: "The Comparison"
    Benchmark bar chart: OX Alpha towering over GPT-5.6 and Claude.
    """
    img = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
    draw = ImageDraw.Draw(img)

    # Title
    font_title = get_font(48, bold=True)
    title = "DEEPSWE BENCHMARK"
    t_bbox = draw.textbbox((0, 0), title, font=font_title)
    tw = t_bbox[2] - t_bbox[0]
    draw.text(((WIDTH - tw) // 2, 40), title, font=font_title, fill=WHITE)

    # Bar chart data
    models = [
        ("OX Alpha", 80, NEON_GREEN),
        ("Claude Fable 5", 65, (255, 200, 0)),
        ("GPT-5.6 Sol", 52, RED),
        ("GLM-5.3", 62, ELECTRIC_BLUE),
        ("Grok 4.6", 62, (200, 100, 255)),
    ]

    # Chart dimensions
    chart_left = 120
    chart_right = WIDTH - 120
    chart_top = 140
    bar_height = 80
    bar_gap = 30
    max_width = chart_right - chart_left - 200

    font_bar = get_font(36, bold=True)
    font_score = get_font(40, bold=True)

    for i, (name, score, color) in enumerate(models):
        y = chart_top + i * (bar_height + bar_gap)
        bar_width = int(max_width * (score / 100))

        # Bar background (dim)
        draw.rectangle(
            [(chart_left, y), (chart_right, y + bar_height)],
            fill=(25, 25, 25),
            outline=(40, 40, 40),
        )

        # Bar fill with glow
        for offset in range(3, 0, -1):
            glow = tuple(max(0, c - 50 * offset) for c in color)
            draw.rectangle(
                [(chart_left, y - offset), (chart_left + bar_width, y + bar_height + offset)],
                fill=glow,
            )
        draw.rectangle(
            [(chart_left, y), (chart_left + bar_width, y + bar_height)],
            fill=color,
        )

        # Model name
        draw.text((chart_left + 15, y + 18), name, font=font_bar, fill=BLACK)

        # Score
        score_text = f"{score}%"
        s_bbox = draw.textbbox((0, 0), score_text, font=font_score)
        sw = s_bbox[2] - s_bbox[0]
        draw.text((chart_left + bar_width + 20, y + 15), score_text, font=font_score, fill=color)

    # Bottom text
    font_bottom = get_font(32, bold=False)
    bottom = "ANONYMOUS MODEL BEATS EVERYTHING"
    b_bbox = draw.textbbox((0, 0), bottom, font=font_bottom)
    bw = b_bbox[2] - b_bbox[0]
    draw.text(((WIDTH - bw) // 2, HEIGHT - 70), bottom, font=font_bottom, fill=MEDIUM_GRAY)

    # Mystery silhouette indicator — question mark next to OX Alpha
    font_q = get_font(60, bold=True)
    draw.text((WIDTH - 100, chart_top - 10), "?", font=font_q, fill=RED)

    img.save(output_path, "JPEG", quality=95)
    print(f"[OK] Concept 2 (The Comparison) saved: {output_path}")


def create_concept_3_mystery(output_path):
    """
    Concept 3: "The Mystery"
    Terminal screen with "stealth/ox-alpha" typed out, "$0" price tag.
    """
    img = Image.new("RGB", (WIDTH, HEIGHT), BLACK)
    draw = ImageDraw.Draw(img)

    # Scanline effect
    for y in range(0, HEIGHT, 3):
        draw.line([(0, y), (WIDTH, y)], fill=(12, 12, 12), width=1)

    # Terminal header bar
    draw.rectangle([(0, 0), (WIDTH, 50)], fill=(20, 20, 20))
    font_header = get_font(20, bold=False)
    draw.text((20, 14), "openrouter.ai/models", font=font_header, fill=MEDIUM_GRAY)

    # Terminal dots (macOS style)
    draw.ellipse([(WIDTH - 100, 15), (WIDTH - 80, 35)], fill=(255, 95, 86))
    draw.ellipse([(WIDTH - 70, 15), (WIDTH - 50, 35)], fill=(255, 189, 46))
    draw.ellipse([(WIDTH - 40, 15), (WIDTH - 20, 35)], fill=(39, 201, 63))

    # Prompt line
    font_mono = get_font(32, bold=True)
    prompt = "$ stealth/ox-alpha"
    draw.text((60, 100), prompt, font=font_mono, fill=NEON_GREEN)

    # Blinking cursor
    draw.rectangle([(570, 100), (590, 135)], fill=NEON_GREEN)

    # Specs output
    font_spec = get_font(26, bold=False)
    specs = [
        ("context_window:", "1,048,576 tokens"),
        ("max_output:", "131,072 tokens"),
        ("modalities:", "text, image, video"),
        ("function_calling:", "enabled"),
        ("reasoning:", "mandatory (max)"),
        ("price:", "$0.00 / $0.00"),
    ]

    for i, (key, val) in enumerate(specs):
        y = 180 + i * 45
        draw.text((80, y), key, font=font_spec, fill=ELECTRIC_BLUE)
        draw.text((380, y), val, font=font_spec, fill=WHITE)

    # Large "$0" price tag in bottom left
    font_price = get_font(140, bold=True)
    price_text = "$0"
    p_bbox = draw.textbbox((0, 0), price_text, font=font_price)
    pw = p_bbox[2] - p_bbox[0]
    px = 60
    py = HEIGHT - 220

    # Green glow
    for offset in range(6, 0, -1):
        draw.text((px - offset, py), price_text, font=font_price, fill=(0, 80 + offset * 15, 40 + offset * 8))
    draw.text((px, py), price_text, font=font_price, fill=NEON_GREEN)

    # "FREE" label
    font_free = get_font(36, bold=True)
    draw.text((px + 20, py + 145), "FREE", font=font_free, fill=NEON_GREEN)

    # Mystery box on right
    font_mystery = get_font(28, bold=True)
    mystery_lines = [
        "CREATOR: UNKNOWN",
        "ATTRIBUTION: UNCONFIRMED",
        "STATUS: FREE PREVIEW",
        "ENDS: ~AUG 27",
    ]

    box_x = WIDTH - 420
    box_y = HEIGHT - 260
    draw.rectangle(
        [(box_x - 20, box_y - 20), (WIDTH - 40, HEIGHT - 40)],
        outline=RED,
        width=2,
    )

    for i, line in enumerate(mystery_lines):
        y = box_y + i * 45
        draw.text((box_x, y), line, font=font_mystery, fill=RED if i == 0 else WHITE)

    # Question mark watermark
    font_watermark = get_font(300, bold=True)
    draw.text((WIDTH - 380, -40), "?", font=font_watermark, fill=(25, 25, 25))

    # Corner brackets
    bracket_len = 30
    bracket_w = 2
    draw.line([(15, 15), (15 + bracket_len, 15)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(15, 15), (15, 15 + bracket_len)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(WIDTH - 15, 15), (WIDTH - 15 - bracket_len, 15)], fill=ELECTRIC_BLUE, width=bracket_w)
    draw.line([(WIDTH - 15, 15), (WIDTH - 15, 15 + bracket_len)], fill=ELECTRIC_BLUE, width=bracket_w)

    img.save(output_path, "JPEG", quality=95)
    print(f"[OK] Concept 3 (The Mystery) saved: {output_path}")


def main():
    output_dir = Path(__file__).parent.parent / "video_output" / "thumbnails"
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("AI CONTENT FACTORY — Thumbnail Generator")
    print("=" * 60)
    print(f"Output directory: {output_dir}")
    print(f"Dimensions: {WIDTH}x{HEIGHT} (YouTube thumbnail)")
    print("=" * 60)
    print()

    # Generate all 3 concepts
    create_concept_1_stat(str(output_dir / "thumbnail_concept_1_stat.jpg"))
    create_concept_2_comparison(str(output_dir / "thumbnail_concept_2_comparison.jpg"))
    create_concept_3_mystery(str(output_dir / "thumbnail_concept_3_mystery.jpg"))

    print()
    print("=" * 60)
    print("ALL THUMBNAILS GENERATED!")
    print()
    print("Files:")
    for f in sorted(output_dir.glob("*.jpg")):
        size_kb = f.stat().st_size / 1024
        print(f"  - {f.name} ({size_kb:.0f} KB)")
    print()
    print("Recommended: thumbnail_concept_1_stat.jpg")
    print("  - Giant '80%' stat is the most eye-catching")
    print("  - Works at all sizes on mobile")
    print("  - Maximum curiosity click-through")
    print("=" * 60)


if __name__ == "__main__":
    main()
