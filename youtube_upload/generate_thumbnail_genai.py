#!/usr/bin/env python3
"""
Generate YouTube thumbnail for GenAI Interview Questions video.
1280x720, bold text, eye-catching design.
"""

from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1280, 720
import os
OUTPUT = os.path.join(os.path.dirname(__file__), "..", "video_output", "thumbnail_genai_interview.png")


def font(size, bold=True):
    paths = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except:
            pass
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (W, H), (12, 17, 32))
    draw = ImageDraw.Draw(img)

    # Background gradient effect (diagonal)
    for y in range(H):
        for x in range(W):
            ratio = (x + y) / (W + H)
            r = int(12 + 15 * ratio)
            g = int(17 + 20 * ratio)
            b = int(32 + 30 * ratio)
            img.putpixel((x, y), (r, g, b))

    draw = ImageDraw.Draw(img)

    # Grid pattern (subtle)
    for y in range(0, H, 40):
        draw.line([(0, y), (W, y)], fill=(20, 28, 48), width=1)
    for x in range(0, W, 40):
        draw.line([(x, 0), (x, H)], fill=(20, 28, 48), width=1)

    # Left accent bar
    draw.rectangle([(0, 0), (8, H)], fill=(59, 130, 246))

    # Main number - BIG
    # "10" in giant text
    draw.text((60, 40), "10", font=font(200, True), fill=(59, 130, 246))
    # Shadow
    draw.text((64, 44), "10", font=font(200, True), fill=(30, 70, 150))

    # "TOP" above
    draw.text((60, 20), "TOP", font=font(48, True), fill=(255, 255, 255))

    # "QUESTIONS" below
    draw.text((60, 260), "QUESTIONS", font=font(72, True), fill=(255, 255, 255))

    # Accent line
    draw.rectangle([(60, 350), (500, 358)], fill=(59, 130, 246))

    # "GenAI Interview" subtitle
    draw.text((60, 380), "GenAI Interview", font=font(42, True), fill=(148, 163, 184))
    draw.text((60, 440), "with Diagrams", font=font(42, True), fill=(148, 163, 184))

    # Right side - topic pills
    topics = [
        ("Transformers", (6, 182, 212)),
        ("RAG", (16, 185, 129)),
        ("Fine-Tuning", (236, 72, 153)),
        ("Agents", (245, 158, 11)),
        ("System Design", (168, 85, 247)),
    ]

    for i, (topic, color) in enumerate(topics):
        y = 60 + i * 80
        # Pill shape
        draw.rounded_rectangle([(700, y), (1220, y + 60)], radius=30,
                               fill=(color[0]//4, color[1]//4, color[2]//4),
                               outline=color, width=3)
        # Text centered in pill
        bb = draw.textbbox((0, 0), topic, font=font(28, True))
        tx = 700 + (520 - (bb[2] - bb[0])) // 2
        ty = y + (60 - (bb[3] - bb[1])) // 2
        draw.text((tx, ty), topic, font=font(28, True), fill=color)

    # "90%" callout in corner
    draw.rounded_rectangle([(950, 500), (1220, 620)], radius=16,
                           fill=(239, 68, 68), outline=(255, 100, 100), width=3)
    draw.text((970, 510), "90%", font=font(56, True), fill=(255, 255, 255))
    draw.text((970, 575), "of interviews", font=font(20, False), fill=(255, 200, 200))

    # Bottom accent bar
    draw.rectangle([(0, H - 6), (W, H)], fill=(59, 130, 246))

    # Channel branding area (bottom left)
    draw.rounded_rectangle([(30, H - 80), (350, H - 20)], radius=10,
                           fill=(20, 28, 48), outline=(59, 130, 246), width=2)
    draw.text((50, H - 70), "GenAI Interview Prep", font=font(24, True), fill=(255, 255, 255))
    draw.text((50, H - 38), "Top 10 Questions & Answers", font=font(16, False), fill=(148, 163, 184))

    # Save
    img.save(OUTPUT, quality=95)
    print(f"Thumbnail saved: {OUTPUT}")
    print(f"Size: {W}x{H}")


if __name__ == "__main__":
    main()
