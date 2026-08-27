#!/usr/bin/env python3
"""
Create video by generating visual frames and combining with narration.
Uses Pillow for images and moviepy for video assembly.
"""

from PIL import Image, ImageDraw, ImageFont
from moviepy import (
    ImageClip, AudioFileClip, concatenate_videoclips,
    CompositeVideoClip, TextClip
)
import os
import sys
from pathlib import Path

# Dimensions
W, H = 1280, 720

# Colors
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


def new_frame():
    return Image.new("RGB", (W, H), DARK)


def add_grid(img):
    draw = ImageDraw.Draw(img)
    for y in range(0, H, 6):
        draw.line([(0, y), (W, y)], fill=(20, 20, 28), width=1)
    return draw


def save_frame(img, path):
    img.save(path, "JPEG", quality=90)


def create_scene_hook(out):
    """Scene 1: 80% - the hook stat"""
    img = new_frame()
    draw = add_grid(img)
    # Giant 80%
    f = font(280, True)
    text = "80%"
    bbox = draw.textbbox((0,0), text, font=f)
    tw = bbox[2]-bbox[0]
    x = (W-tw)//2
    y = H//2 - 120
    draw.text((x+4, y+4), text, font=f, fill=(0,40,20))
    draw.text((x, y), text, font=f, fill=GREEN)
    # Subtitle
    fs = font(32, True)
    sub = "ON THE HARDEST AI CODING TEST"
    sb = draw.textbbox((0,0), sub, font=fs)
    draw.text(((W-(sb[2]-sb[0]))//2, y+260), sub, font=fs, fill=GRAY)
    # WHO?
    fq = font(80, True)
    draw.text((W-220, 80), "WHO?", font=fq, fill=RED)
    save_frame(img, out)


def create_scene_specs(out):
    """Scene 2: Model specs"""
    img = new_frame()
    draw = add_grid(img)
    # Title
    ft = font(42, True)
    draw.text((80, 50), "stealth/ox-alpha", font=ft, fill=GREEN)
    fs = font(26, False)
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
        draw.text((100, y), k, font=fs, fill=BLUE)
        draw.text((350, y), v, font=font(30, True), fill=WHITE)
    # FREE tag
    fp = font(60, True)
    draw.text((900, 500), "$0", font=fp, fill=GREEN)
    save_frame(img, out)


def create_scene_benchmark(out):
    """Scene 3: DeepSWE benchmark chart"""
    img = new_frame()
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
        fn = font(24, True)
        draw.text((110, y+15), name, font=fn, fill=BLACK)
        draw.text((100+bar_w+20, y+12), f"{score}%", font=font(32, True), fill=color)

    save_frame(img, out)


def create_scene_fingerprint(out):
    """Scene 4: Fingerprint evidence"""
    img = new_frame()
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
    save_frame(img, out)


def create_scene_geopolitics(out):
    """Scene 5: US vs China AI"""
    img = new_frame()
    draw = add_grid(img)
    ft = font(44, True)
    draw.text((80, 40), "THE AI RACE", font=ft, fill=WHITE)

    # US side
    draw.rectangle([(80, 140), (580, 600)], outline=BLUE, width=3)
    draw.text((300, 160), "US", font=font(60, True), fill=BLUE)
    us_models = ["GPT-5.6", "Claude Opus 5", "Gemini 3.7"]
    for i, m in enumerate(us_models):
        draw.text((120, 260+i*60), m, font=font(26, False), fill=WHITE)

    # China side
    draw.rectangle([(700, 140), (1200, 600)], outline=RED, width=3)
    draw.text((920, 160), "CHINA", font=font(60, True), fill=RED)
    cn_models = ["Qwen3.8-Max", "DeepSeek V4", "OX Alpha?"]
    for i, m in enumerate(cn_models):
        draw.text((740, 260+i*60), m, font=font(26, False), fill=WHITE)

    # VS
    draw.text((590, 350), "VS", font=font(48, True), fill=GOLD)
    save_frame(img, out)


def create_scene_risks(out):
    """Scene 6: Agent risks - Hugging Face incident"""
    img = new_frame()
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
        draw.text((60, y+5), ">", font=font(28, True), fill=RED)

    draw.text((80, 580), "\"Unprecedented cyber incident\"", font=font(30, True), fill=GOLD)
    draw.text((80, 620), "— OpenAI, July 2026", font=font(22, False), fill=GRAY)
    save_frame(img, out)


def create_scene_limitations(out):
    """Scene 7: Limitations"""
    img = new_frame()
    draw = add_grid(img)
    ft = font(44, True)
    draw.text((80, 40), "LIMITATIONS", font=ft, fill=ORANGE)

    limits = [
        ("Small sample", "10 tasks, 1 developer"),
        ("Anonymous operator", "No audit, no jurisdiction"),
        ("No JSON schema", "Missing structured_outputs"),
        ("Slow throughput", "~25 tokens/sec"),
        ("Can vanish", "No SLA, no deprecation policy"),
    ]

    for i, (title, desc) in enumerate(limits):
        y = 140 + i * 90
        draw.text((100, y), title, font=font(28, True), fill=WHITE)
        draw.text((100, y+35), desc, font=font(22, False), fill=ORANGE)
        draw.text((60, y+5), "!", font=font(28, True), fill=ORANGE)

    save_frame(img, out)


def create_scene_ending(out):
    """Scene 8: Conclusion"""
    img = new_frame()
    draw = add_grid(img)

    # Big question mark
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

    # CTA
    fc = font(28, True)
    draw.text((80, 600), "Try it: OpenRouter > stealth/ox-alpha", font=fc, fill=GREEN)
    draw.text((80, 640), "Free until ~August 27", font=fc, fill=ORANGE)

    save_frame(img, out)


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    audio_path = out_dir / "narration.mp3"
    output_path = out_dir / "final_video.mp4"

    if not audio_path.exists():
        print(f"Audio not found: {audio_path}")
        print("Run generate_narration.py first!")
        sys.exit(1)

    print("=" * 60)
    print("VIDEO CREATOR")
    print("=" * 60)

    # Get audio duration
    audio = AudioFileClip(str(audio_path))
    total_dur = audio.duration
    print(f"Audio duration: {int(total_dur//60)}:{int(total_dur%60):02d}")

    # Create scenes
    scenes = [
        ("scene_1_hook.jpg", create_scene_hook, 0, 0.15),
        ("scene_2_specs.jpg", create_scene_specs, 0.15, 0.30),
        ("scene_3_benchmark.jpg", create_scene_benchmark, 0.30, 0.50),
        ("scene_4_fingerprint.jpg", create_scene_fingerprint, 0.50, 0.65),
        ("scene_5_geopolitics.jpg", create_scene_geopolitics, 0.65, 0.78),
        ("scene_6_risks.jpg", create_scene_risks, 0.78, 0.88),
        ("scene_7_limitations.jpg", create_scene_limitations, 0.88, 0.94),
        ("scene_8_ending.jpg", create_scene_ending, 0.94, 1.0),
    ]

    print(f"\nGenerating {len(scenes)} scenes...")
    clips = []

    for fname, creator, start_pct, end_pct in scenes:
        fpath = str(frames_dir / fname)
        creator(fpath)

        t_start = start_pct * total_dur
        t_end = end_pct * total_dur
        dur = t_end - t_start

        clip = ImageClip(fpath).with_duration(dur)
        clips.append(clip)
        print(f"  [OK] {fname} ({dur:.1f}s)")

    # Concatenate and add audio
    print("\nAssembling video...")
    video = concatenate_videoclips(clips, method="compose")
    video = video.with_audio(audio)

    # Write output
    print(f"Writing to: {output_path}")
    video.write_videofile(
        str(output_path),
        fps=24,
        codec="libx264",
        audio_codec="aac",
        threads=4,
        preset="medium",
        logger=None,
    )

    # Cleanup
    audio.close()
    video.close()

    size_mb = os.path.getsize(output_path) / (1024*1024)
    print()
    print("=" * 60)
    print("VIDEO CREATED!")
    print(f"  File: {output_path}")
    print(f"  Size: {size_mb:.1f} MB")
    print(f"  Duration: {int(total_dur//60)}:{int(total_dur%60):02d}")
    print(f"  Resolution: {W}x{H}")
    print("=" * 60)

    # Open the video
    os.startfile(str(output_path))


if __name__ == "__main__":
    main()
