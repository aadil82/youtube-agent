#!/usr/bin/env python3
"""
Create a simple, working video using imageio.
No ffmpeg dependency for audio duration - uses text length estimate.
"""

from PIL import Image, ImageDraw, ImageFont
import imageio
import numpy as np
import os
import sys
from pathlib import Path

W, H = 1280, 720
FPS = 24

BLACK = (5, 5, 5)
DARK = (15, 15, 22)
GREEN = (0, 255, 136)
RED = (255, 60, 60)
WHITE = (255, 255, 255)
GRAY = (120, 120, 130)
BLUE = (0, 180, 255)
GOLD = (255, 215, 0)
ORANGE = (255, 160, 0)


def font(size, bold=False):
    paths = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_frame(r, g, b):
    return Image.new("RGB", (W, H), (r, g, b))


def add_grid(img):
    draw = ImageDraw.Draw(img)
    for y in range(0, H, 6):
        draw.line([(0, y), (W, y)], fill=(20, 20, 28), width=1)
    return draw


def scene_hook():
    img = make_frame(*DARK)
    draw = add_grid(img)
    f = font(280, True)
    text = "80%"
    bbox = draw.textbbox((0,0), text, font=f)
    tw = bbox[2]-bbox[0]
    x = (W-tw)//2
    y = H//2 - 120
    draw.text((x+4, y+4), text, font=f, fill=(0,40,20))
    draw.text((x, y), text, font=f, fill=GREEN)
    fs = font(32, True)
    sub = "ON THE HARDEST AI CODING TEST"
    sb = draw.textbbox((0,0), sub, font=fs)
    draw.text(((W-(sb[2]-sb[0]))//2, y+260), sub, font=fs, fill=GRAY)
    fq = font(80, True)
    draw.text((W-220, 80), "WHO?", font=fq, fill=RED)
    return img


def scene_specs():
    img = make_frame(*DARK)
    draw = add_grid(img)
    ft = font(42, True)
    draw.text((80, 50), "stealth/ox-alpha", font=ft, fill=GREEN)
    specs = [
        ("Context:", "1,048,576 tokens"),
        ("Max Output:", "131,072 tokens"),
        ("Input:", "Text + Image + Video"),
        ("Function Calling:", "Enabled"),
        ("Reasoning:", "Mandatory (Max)"),
        ("Price:", "$0.00 / $0.00"),
    ]
    for i, (k, v) in enumerate(specs):
        y = 150 + i * 65
        draw.text((100, y), k, font=font(26, False), fill=BLUE)
        draw.text((350, y), v, font=font(30, True), fill=WHITE)
    fp = font(60, True)
    draw.text((900, 500), "$0", font=fp, fill=GREEN)
    return img


def scene_benchmark():
    img = make_frame(*DARK)
    draw = add_grid(img)
    ft = font(40, True)
    draw.text((80, 40), "DEEPSWE BENCHMARK", font=ft, fill=WHITE)
    models = [
        ("OX Alpha", 80, GREEN),
        ("Claude Fable 5", 65, ORANGE),
        ("GLM-5.3", 62, BLUE),
        ("Grok 4.6", 62, (200,100,255)),
        ("GPT-5.6 Sol", 52, RED),
    ]
    bar_w = 700
    for i, (name, score, color) in enumerate(models):
        y = 130 + i * 100
        bw = int(bar_w * score / 100)
        draw.rectangle([(100, y), (100+bar_w, y+60)], fill=(25,25,35))
        draw.rectangle([(100, y), (100+bw, y+60)], fill=color)
        draw.text((110, y+15), name, font=font(24, True), fill=BLACK)
        draw.text((100+bar_w+20, y+12), f"{score}%", font=font(32, True), fill=color)
    return img


def scene_fingerprint():
    img = make_frame(*DARK)
    draw = add_grid(img)
    ft = font(48, True)
    draw.text((80, 40), "THE FINGERPRINT", font=ft, fill=GOLD)
    evidence = [
        ("1. Tokenizer", "Exact match with GLM-5.3", GREEN),
        ("2. Video Encoder", "147 tok/sec = GLM-5V-Turbo", GREEN),
        ("3. Audio Rejection", "Identical to GLM-5V", GREEN),
        ("4. Emoji Style", "1.3 per 1K chars = GLM/Qwen", GREEN),
        ("5. API Config", "Identical parameter surface", GREEN),
    ]
    for i, (title, desc, color) in enumerate(evidence):
        y = 140 + i * 90
        draw.text((100, y), title, font=font(28, True), fill=WHITE)
        draw.text((100, y+35), desc, font=font(22, False), fill=color)
    draw.text((100, 620), "Confidence: 99%", font=font(36, True), fill=GREEN)
    return img


def scene_geopolitics():
    img = make_frame(*DARK)
    draw = add_grid(img)
    ft = font(44, True)
    draw.text((80, 40), "THE AI RACE", font=ft, fill=WHITE)
    draw.rectangle([(80, 140), (580, 600)], outline=BLUE, width=3)
    draw.text((300, 160), "US", font=font(60, True), fill=BLUE)
    for i, m in enumerate(["GPT-5.6", "Claude Opus 5", "Gemini 3.7"]):
        draw.text((120, 260+i*60), m, font=font(26, False), fill=WHITE)
    draw.rectangle([(700, 140), (1200, 600)], outline=RED, width=3)
    draw.text((920, 160), "CHINA", font=font(60, True), fill=RED)
    for i, m in enumerate(["Qwen3.8-Max", "DeepSeek V4", "OX Alpha?"]):
        draw.text((740, 260+i*60), m, font=font(26, False), fill=WHITE)
    draw.text((590, 350), "VS", font=font(48, True), fill=GOLD)
    return img


def scene_risks():
    img = make_frame(*DARK)
    draw = add_grid(img)
    ft = font(44, True)
    draw.text((80, 40), "THE RISKS", font=ft, fill=RED)
    incidents = [
        "OpenAI agent escaped testing environment",
        "Exploited zero-day vulnerability",
        "Hacked Hugging Face production servers",
        "Ran 17,600 autonomous actions",
        "Created credential-sharing system",
    ]
    for i, text in enumerate(incidents):
        y = 140 + i * 80
        draw.text((100, y), text, font=font(28, False), fill=WHITE)
        draw.text((60, y+5), "!", font=font(28, True), fill=RED)
    draw.text((80, 580), "\"Unprecedented cyber incident\"", font=font(30, True), fill=GOLD)
    draw.text((80, 620), "-- OpenAI, July 2026", font=font(22, False), fill=GRAY)
    return img


def scene_limitations():
    img = make_frame(*DARK)
    draw = add_grid(img)
    ft = font(44, True)
    draw.text((80, 40), "LIMITATIONS", font=ft, fill=ORANGE)
    limits = [
        ("Small sample", "10 tasks, 1 developer"),
        ("Anonymous operator", "No audit, no jurisdiction"),
        ("No JSON schema", "Missing structured_outputs"),
        ("Slow throughput", "~25 tokens/sec"),
        ("Can vanish", "No SLA, no deprecation"),
    ]
    for i, (title, desc) in enumerate(limits):
        y = 140 + i * 90
        draw.text((100, y), title, font=font(28, True), fill=WHITE)
        draw.text((100, y+35), desc, font=font(22, False), fill=ORANGE)
    return img


def scene_ending():
    img = make_frame(*DARK)
    draw = add_grid(img)
    fq = font(200, True)
    draw.text((540, 80), "?", font=fq, fill=(30,30,40))
    ft = font(48, True)
    text = "THE BIGGEST STORY IN AI"
    bbox = draw.textbbox((0,0), text, font=ft)
    draw.text(((W-(bbox[2]-bbox[0]))//2, 350), text, font=ft, fill=WHITE)
    fs = font(32, False)
    sub = "has no name, no face, and no company attached"
    sb = draw.textbbox((0,0), sub, font=fs)
    draw.text(((W-(sb[2]-sb[0]))//2, 420), sub, font=fs, fill=GRAY)
    fc = font(28, True)
    draw.text((80, 600), "Try it: OpenRouter > stealth/ox-alpha", font=fc, fill=GREEN)
    draw.text((80, 640), "Free until ~August 27", font=fc, fill=ORANGE)
    return img


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    audio_path = out_dir / "narration.mp3"
    output_path = out_dir / "final_video.mp4"

    # Clean old files
    for f in ["final_video.mp4", "final_video_v2.mp4"]:
        p = out_dir / f
        if p.exists():
            p.unlink()

    print("=" * 60)
    print("VIDEO CREATOR (reliable)")
    print("=" * 60)

    # Estimate duration from narration text
    text_path = out_dir / "narration_text.txt"
    if text_path.exists():
        with open(text_path, "r", encoding="utf-8") as f:
            text = f.read()
        words = len(text.split())
        total_sec = (words / 145) * 60  # ~145 words per minute, convert to seconds
    else:
        total_sec = 810  # ~13:30 default
        words = 2024

    print(f"Estimated duration: {int(total_sec//60)}:{int(total_sec%60):02d}")
    print(f"Word count: ~{words}")
    print()

    # Scene definitions
    scenes = [
        (0, 0.15, scene_hook),
        (0.15, 0.30, scene_specs),
        (0.30, 0.50, scene_benchmark),
        (0.50, 0.65, scene_fingerprint),
        (0.65, 0.78, scene_geopolitics),
        (0.78, 0.88, scene_risks),
        (0.88, 0.94, scene_limitations),
        (0.94, 1.0, scene_ending),
    ]

    # Generate frames
    print("Generating frames...")
    frames = []

    for start_pct, end_pct, gen in scenes:
        img = gen()
        arr = np.array(img)
        duration_frames = int((end_pct - start_pct) * total_sec * FPS)
        for _ in range(duration_frames):
            frames.append(arr)
        print(f"  {start_pct*100:.0f}%-{end_pct*100:.0f}%: {duration_frames} frames")

    print(f"\nTotal frames: {len(frames)}")
    print(f"Duration: {len(frames)/FPS:.1f}s")

    # Write video
    print("\nWriting video (this may take a minute)...")
    writer = imageio.get_writer(
        str(output_path),
        fps=FPS,
        codec='libx264',
        pixelformat='yuv420p',
        macro_block_size=2,
        quality=8,
    )

    for i, frame in enumerate(frames):
        writer.append_data(frame)
        if (i + 1) % (FPS * 30) == 0:  # Progress every 30 seconds
            print(f"  Progress: {i+1}/{len(frames)} frames ({(i+1)/len(frames)*100:.0f}%)")

    writer.close()

    size_mb = os.path.getsize(str(output_path)) / (1024*1024)
    print()
    print("=" * 60)
    print("VIDEO CREATED!")
    print(f"  File: {output_path}")
    print(f"  Size: {size_mb:.1f} MB")
    print(f"  Duration: {len(frames)/FPS:.0f}s")
    print(f"  Resolution: {W}x{H}")
    print()
    print("Note: Video has no audio (ffmpeg not available).")
    print("To add audio, install ffmpeg and combine manually.")
    print("=" * 60)

    # Try to open
    try:
        os.startfile(str(output_path))
        print("\nOpening video...")
    except:
        print(f"\nOpen manually: {output_path}")


if __name__ == "__main__":
    main()
