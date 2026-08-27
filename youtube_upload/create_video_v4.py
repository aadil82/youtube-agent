#!/usr/bin/env python3
"""
Video renderer v4 - GLM-5.3-Flash / OX Alpha mystery solved video.
- Uses narration_neural_v4.mp3
- 8 scenes matching v4 script structure
- Terminal aesthetic with data-heavy visuals
"""

from PIL import Image, ImageDraw, ImageFont
import imageio
import numpy as np
import os
import math
from pathlib import Path
import sys

sys_path = Path(__file__).parent
sys.path.insert(0, str(sys_path))
from compute_chapter_timings import mp3_duration, section_narration_words

W, H = 1280, 720
FPS = 15
TRANSITION_FRAMES = int(FPS * 0.4)
BATCH_SIZE = FPS * 30

DARK = (15, 15, 22)
BLACK = (0, 0, 0)
GREEN = (0, 255, 136)
RED = (255, 60, 60)
WHITE = (255, 255, 255)
GRAY = (120, 120, 130)
BLUE = (0, 180, 255)
GOLD = (255, 215, 0)
ORANGE = (255, 160, 0)
CYAN = (0, 212, 255)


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


def add_grid(draw):
    for y in range(0, H, 6):
        draw.line([(0, y), (W, y)], fill=(20, 20, 28), width=1)


def add_progress(draw, progress):
    draw.rectangle([(0, H-3), (int(W*progress), H)], fill=GREEN)


def img_to_arr(img):
    return np.array(img)


def text_center(draw, y, text, f, fill):
    bb = draw.textbbox((0, 0), text, font=f)
    x = (W - (bb[2] - bb[0])) // 2
    draw.text((x, y), text, font=f, fill=fill)


# ========== SCENES ==========

def scene_hook(f, total):
    """Scene 1: The Mystery Is Solved - callback + reveal"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    # Split: left = old mystery, right = SOLVED
    pulse = 1.0 + 0.03 * math.sin(f * 0.1)
    sz = int(64 * pulse)

    # Left side: OX Alpha mystery (dim)
    fade = min(1.0, f / (FPS * 0.5))
    a = int(180 * fade)
    draw.rectangle([(40, 120), (600, 400)], fill=(20, 25, 30), outline=(a//4, a//4, a//3))
    draw.text((80, 140), "TWO WEEKS AGO", font=font(28, True), fill=(a, a, a))
    draw.text((80, 200), "OX Alpha appeared", font=font(36, True), fill=(int(a*.8), int(a*.8), int(a*.8)))
    draw.text((80, 260), "80% on DeepSWE", font=font(44, True), fill=(int(a*.6), a, int(a*.6)))
    draw.text((80, 340), "Nobody knew who built it", font=font(24, False), fill=(int(a*.5), int(a*.5), int(a*.5)))

    # Arrow
    if f > FPS * 0.4:
        arr_fade = min(255, int((f - FPS * 0.4) / (FPS * 0.3) * 255))
        draw.text((620, 250), ">>>", font=font(48, True), fill=(arr_fade, arr_fade, 0))

    # Right side: SOLVED
    if f > FPS * 0.6:
        sol_fade = min(1.0, (f - FPS * 0.6) / (FPS * 0.4))
        sa = int(255 * sol_fade)
        draw.rectangle([(660, 120), (1240, 400)], fill=(15, 30, 20), outline=(0, sa//2, int(sa*.3)))
        draw.text((700, 140), "TODAY", font=font(28, True), fill=(sa, sa, sa))
        draw.text((700, 200), "SOLVED", font=font(72, True), fill=(0, sa, int(sa*.5)))
        draw.text((700, 310), "GLM-5.3-Flash", font=font(36, True), fill=(0, int(sa*.8), int(sa*.6)))
        draw.text((700, 360), "= ox-alpha", font=font(28, False), fill=(int(sa*.6), int(sa*.6), int(sa*.6)))

    # Bottom: 5 evidence cards cascade
    if f > FPS * 1.0:
        ev = ["Tokenizer", "Video Encoder", "Audio", "Emoji", "API Config"]
        for i, e in enumerate(ev):
            ef = min(1.0, max(0, (f - FPS * 1.0 - i * FPS * 0.15) / (FPS * 0.2)))
            ea = int(255 * ef)
            x = 60 + i * 240
            draw.rectangle([(x, 460), (x + 220, 510)], fill=(20, 30, 25), outline=(0, ea//2, int(ea*.3)))
            draw.text((x + 10, 470), e, font=font(22, True), fill=(ea, ea, ea))

    # Confidence counter
    if f > FPS * 2.0:
        c = min(99, int((f - FPS * 2.0) / (FPS * 0.08)))
        draw.text((80, 580), f"Community confidence: {c}%", font=font(32, True), fill=GREEN)
        draw.text((80, 630), "Confirmed by Zhipu AI, August 26", font=font(24, False), fill=GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_reveal(f, total):
    """Scene 2: What Zhipu AI Actually Revealed"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    draw.text((80, 40), "THE OFFICIAL REVEAL", font=font(42, True), fill=WHITE)
    draw.text((80, 90), "August 26, 2026", font=font(24, False), fill=GRAY)

    # Z.ai announcement quote
    if f > FPS * 0.3:
        fade = min(1.0, (f - FPS * 0.3) / (FPS * 0.3))
        a = int(255 * fade)
        draw.rectangle([(60, 140), (1220, 280)], fill=(20, 25, 30), outline=(0, int(a*.5), int(a*.7)))
        draw.text((80, 155), '"Previously previewed as Ox Alpha,"', font=font(26, True), fill=(a, a, a))
        draw.text((80, 200), '"running entirely on Chinese AI chips"', font=font(26, True), fill=(a, a, a))
        draw.text((80, 245), "-- Z.ai Official Announcement", font=font(20, False), fill=(int(a*.5), int(a*.5), int(a*.5)))

    # Zixuan Li quote
    if f > FPS * 1.2:
        fade = min(1.0, (f - FPS * 1.2) / (FPS * 0.3))
        a = int(255 * fade)
        draw.rectangle([(60, 310), (1220, 420)], fill=(25, 20, 15), outline=(int(a*.7), int(a*.4), 0))
        draw.text((80, 325), '"Delivers stronger performance and', font=font(26, True), fill=(a, a, a))
        draw.text((80, 365), 'significantly better stability"', font=font(26, True), fill=(a, a, a))
        draw.text((80, 400), "-- Zixuan Li, GLM-5 Team", font=font(20, False), fill=(int(a*.5), int(a*.5), int(a*.5)))

    # Spec comparison: GLM-5.3 vs Flash
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)

        # Left: GLM-5.3
        draw.rectangle([(60, 460), (620, 670)], fill=(20, 20, 30), outline=(int(a*.3), int(a*.3), int(a*.5)))
        draw.text((80, 475), "GLM-5.3", font=font(30, True), fill=(int(a*.5), int(a*.5), int(a*.7)))
        draw.text((80, 520), "744B params", font=font(24, False), fill=(a, a, a))
        draw.text((80, 555), "Text only", font=font(24, False), fill=(a, a, a))
        draw.text((80, 590), "$1.40 / $4.40 per M", font=font(24, False), fill=(int(a*.7), int(a*.3), int(a*.3)))
        draw.text((80, 625), "NOT OPEN SOURCE", font=font(20, True), fill=(int(a*.6), int(a*.2), int(a*.2)))

        # Right: GLM-5.3-Flash
        draw.rectangle([(660, 460), (1220, 670)], fill=(15, 25, 20), outline=(0, int(a*.5), int(a*.4)))
        draw.text((680, 475), "GLM-5.3-Flash", font=font(30, True), fill=(0, int(a*.8), int(a*.6)))
        draw.text((680, 520), "320B params, 18B active", font=font(24, False), fill=(a, a, a))
        draw.text((680, 555), "Natively multimodal", font=font(24, False), fill=(a, a, a))
        draw.text((680, 590), "$0.15 / $0.50 per M", font=font(24, False), fill=(0, int(a*.7), int(a*.4)))
        draw.text((680, 625), "MIT LICENSE", font=font(20, True), fill=(0, int(a*.6), int(a*.3)))

        # VS
        draw.text((620, 540), "VS", font=font(36, True), fill=(a, a, 0))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_architecture(f, total):
    """Scene 3: The Architecture - hybrid attention deep dive"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    draw.text((80, 40), "HYBRID ARCHITECTURE", font=font(42, True), fill=CYAN)

    # Architecture layer diagram
    if f > FPS * 0.3:
        fade = min(1.0, (f - FPS * 0.3) / (FPS * 0.4))
        a = int(255 * fade)
        draw.text((80, 110), "45 LAYERS", font=font(28, True), fill=(a, a, a))

        # Draw layer blocks
        for i in range(45):
            x = 80 + i * 25
            if i < 34:  # linear attention
                color = (0, int(a * .3), int(a * .5))
            else:  # sparse attention
                color = (0, int(a * .7), int(a * .4))
            draw.rectangle([(x, 150), (x + 22, 200)], fill=color)

        # Legend
        draw.rectangle([(80, 220), (100, 240)], fill=(0, int(a * .3), int(a * .5)))
        draw.text((110, 220), f"Linear Attention (34 layers)", font=font(20, False), fill=(a, a, a))
        draw.rectangle([(500, 220), (520, 240)], fill=(0, int(a * .7), int(a * .4)))
        draw.text((530, 220), f"Sparse Attention (11 layers)", font=font(20, False), fill=(a, a, a))

    # Key metrics
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)

        metrics = [
            ("3.01x", "less attention compute"),
            ("4.44x", "smaller KV cache"),
            ("320B", "total parameters"),
            ("18B", "activated per token"),
        ]
        for i, (val, desc) in enumerate(metrics):
            x = 80 + i * 300
            draw.rectangle([(x, 300), (x + 280, 400)], fill=(20, 25, 30), outline=(0, int(a * .4), int(a * .5)))
            text_center(draw, 310, val, font(48, True), (0, a, int(a * .6)))
            draw.text((x + 20, 370), desc, font=font(20, False), fill=(int(a * .6), int(a * .6), int(a * .6)))

    # MoE routing
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw.text((80, 440), "MIXTURE OF EXPERTS", font=font(28, True), fill=(a, a, a))
        draw.text((80, 480), "8 of 288 experts per token", font=font(24, False), fill=(int(a * .7), int(a * .7), int(a * .7)))

        # Expert grid
        for i in range(min(288, int(f / (FPS * 0.01)))):
            row = i // 24
            col = i % 24
            x = 80 + col * 30
            y = 530 + row * 20
            active = i < 8 or (i % 36 == 0)
            color = (0, a, int(a * .4)) if active else (30, 30, 40)
            draw.rectangle([(x, y), (x + 26, y + 16)], fill=color)

    # mHC attribution
    if f > FPS * 4.5:
        fade = min(1.0, (f - FPS * 4.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw.text((80, 630), "mHC: DeepSeek 2025 -> Zhipu 2026  |  Open research in action",
                  font=font(20, False), fill=(int(a * .5), int(a * .5), int(a * .5)))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_benchmarks(f, total):
    """Scene 4: The Benchmarks - full comparison table"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    draw.text((80, 30), "BENCHMARK COMPARISON", font=font(40, True), fill=WHITE)
    draw.text((80, 75), "Source: Z.ai launch chart (except GDPval = Artificial Analysis)",
              font=font(18, False), fill=GRAY)

    # Table header
    headers = ["Benchmark", "GLM-5.3-Flash", "Claude 4.8", "GPT-5.6 Terra", "Gemini 3.7"]
    hx = [80, 340, 540, 740, 960]
    for i, h in enumerate(headers):
        draw.text((hx[i], 120), h, font=font(18, True), fill=CYAN)

    # Benchmark rows
    benchmarks = [
        ("DeepSWE v1.1", ["63.4%", "58.0%", "69.6%", "65.3%"], [GREEN, ORANGE, RED, BLUE]),
        ("Terminal Bench 2.1", ["84.3%", "85.0%", "87.4%", "85.8%"], [CYAN, ORANGE, RED, BLUE]),
        ("AutomationBench", ["48.8", "41.0", "37.2", "52.3"], [GREEN, ORANGE, RED, BLUE]),
        ("Agents' Last Exam", ["26.3", "27.0", "28.0", "--"], [CYAN, ORANGE, RED, GRAY]),
        ("GDPval-AA v2", ["1773", "1582", "1571", "1527"], [GOLD, ORANGE, RED, BLUE]),
    ]

    for bi, (name, vals, colors) in enumerate(benchmarks):
        y = 160 + bi * 80
        row_fade = min(1.0, max(0, (f - bi * FPS * 0.3) / (FPS * 0.3)))
        a = int(255 * row_fade)

        if row_fade > 0.1:
            draw.rectangle([(70, y - 5), (1210, y + 55)], fill=(20, 22, 28))
            draw.text((80, y + 5), name, font=font(22, True), fill=(a, a, a))
            for vi, (val, color) in enumerate(zip(vals, colors)):
                highlight = vi == 0  # highlight GLM column
                c = tuple(min(255, int(c * a / 255)) for c in color)
                if highlight:
                    draw.rectangle([(hx[vi + 1] - 5, y - 2), (hx[vi + 1] + 120, y + 52)],
                                   fill=(0, 30, 25))
                draw.text((hx[vi + 1], y + 5), val, font=font(24, True), fill=c)

    # Highlight best results
    if f > FPS * 2.0:
        # AutomationBench highlight
        draw.rectangle([(70, 160 + 2 * 80 - 5), (1210, 160 + 2 * 80 + 55)],
                       outline=GREEN, width=2)
        draw.text((80, 640), "AutomationBench: Leads Claude & GPT | Trails Gemini",
                  font=font(22, True), fill=GREEN)

    if f > FPS * 3.0:
        draw.text((80, 670), "GDPval: Independent evaluation — highest Elo on chart",
                  font=font(20, False), fill=GOLD)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_costwar(f, total):
    """Scene 5: The Cost War - pricing comparison"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    draw.text((80, 40), "THE COST WAR", font=font(44, True), fill=WHITE)

    # Price comparison bars
    models = [
        ("GLM-5.3-Flash (promo)", 0.075, GREEN),
        ("GLM-5.3-Flash", 0.15, CYAN),
        ("DeepSeek V4 Flash", 0.14, BLUE),
        ("DeepSeek V4 Pro", 1.32, ORANGE),
        ("GLM-5.3", 1.40, RED),
        ("Claude Opus 4.8", 2.34, (255, 100, 100)),
    ]

    max_price = 2.5
    bar_width = 800

    for i, (name, price, color) in enumerate(models):
        y = 120 + i * 85
        bar_f = min(1.0, max(0, (f - i * FPS * 0.15) / (FPS * 0.4)))
        w = int(bar_width * (price / max_price) * bar_f)

        draw.text((80, y + 5), name, font=font(20, True), fill=WHITE)
        draw.rectangle([(80, y + 32), (80 + bar_width, y + 62)], fill=(25, 25, 35))
        if w > 0:
            draw.rectangle([(80, y + 32), (80 + w, y + 62)], fill=color)
        if bar_f > 0.5:
            draw.text((80 + bar_width + 15, y + 30), f"${price:.3f}/M",
                      font=font(22, True), fill=color)

    # Key insight
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw.rectangle([(60, 640), (1220, 690)], fill=(20, 30, 20), outline=(0, int(a * .5), int(a * .4)))
        draw.text((80, 650), "9x cheaper than GLM-5.3 | 18x cheaper than DeepSeek V4 Pro",
                  font=font(22, True), fill=(0, a, int(a * .6)))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_biggerpicture(f, total):
    """Scene 6: The Bigger Picture - August 2026 landscape"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    draw.text((80, 40), "AUGUST 2026", font=font(44, True), fill=WHITE)
    draw.text((80, 90), "The most consequential month in AI history",
              font=font(24, False), fill=GRAY)

    events = [
        ("OpenAI Astra", "10 unsolved math problems\n$2,000 compute", ORANGE),
        ("EU Article 50", "Enforceable Aug 2\nFines up to €15M", BLUE),
        ("DeepSeek V4 Pro", "$1.32/M input tokens\n14x cheapest model", CYAN),
        ("Gemini 1B users", "Matching ChatGPT scale\nMainstream adoption", GREEN),
        ("Stealth models", "5 anonymous launches\nChinese labs' strategy", GOLD),
    ]

    for i, (title, desc, color) in enumerate(events):
        y = 140 + i * 100
        ef = min(1.0, max(0, (f - i * FPS * 0.25) / (FPS * 0.3)))
        a = int(255 * ef)

        if ef > 0.1:
            draw.rectangle([(70, y - 5), (1210, y + 80)], fill=(20, 22, 28), outline=(int(a * .2), int(a * .2), int(a * .3)))
            draw.text((90, y + 5), title, font=font(26, True), fill=color)
            lines = desc.split("\n")
            for li, line in enumerate(lines):
                draw.text((90, y + 38 + li * 22), line, font=font(18, False), fill=(int(a * .6), int(a * .6), int(a * .6)))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_changes(f, total):
    """Scene 7: What GLM-5.3-Flash Changes"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    draw.text((80, 40), "WHAT CHANGES", font=font(44, True), fill=WHITE)

    changes = [
        ("1", "Mystery solved", "Community fingerprinting confirmed", GREEN),
        ("2", "Architecture is new", "Hybrid attention + mHC + 30T tokens", CYAN),
        ("3", "Pricing sets a floor", "$0.075/M tokens with promo", GOLD),
        ("4", "GLM-5.3 weights still locked", "744B flagship: no download yet", RED),
    ]

    for i, (num, title, desc, color) in enumerate(changes):
        y = 120 + i * 130
        cf = min(1.0, max(0, (f - i * FPS * 0.4) / (FPS * 0.3)))
        a = int(255 * cf)

        if cf > 0.1:
            # Number circle
            draw.ellipse([(80, y), (130, y + 50)], fill=color)
            draw.text((95, y + 8), num, font=font(28, True), fill=BLACK)
            # Text
            draw.text((150, y + 2), title, font=font(30, True), fill=(a, a, a))
            draw.text((150, y + 40), desc, font=font(22, False), fill=(int(a * .6), int(a * .6), int(a * .6)))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_conclusion(f, total):
    """Scene 8: Conclusion"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    # Morph: OX Alpha -> GLM-5.3-Flash
    morph_f = min(1.0, f / (FPS * 1.0))
    a = int(255 * morph_f)

    if morph_f < 0.5:
        draw.text((W // 2 - 200, 100), "OX ALPHA", font=font(72, True), fill=(a, a, a))
    else:
        draw.text((W // 2 - 300, 100), "GLM-5.3-FLASH", font=font(72, True), fill=(0, a, int(a * .6)))

    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.5))
        a = int(255 * fade)
        text_center(draw, 220, "320B parameters | 18B active | Hybrid attention",
                    font(28, True), (a, a, a))
        text_center(draw, 270, "$0.075/M tokens | MIT License | Multimodal",
                    font(26, False), (int(a * .7), int(a * .7), int(a * .7)))

    # Key takeaway
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.4))
        a = int(255 * fade)
        draw.rectangle([(100, 330), (1180, 450)], fill=(15, 25, 20), outline=(0, int(a * .5), int(a * .4)))
        text_center(draw, 345, "THE BIGGEST STORY IN AI", font(40, True), (a, a, a))
        text_center(draw, 400, "has no name, no face, and no company attached",
                    font(26, False), (int(a * .6), int(a * .6), int(a * .6)))

    # CTA
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw.text((80, 500), "Try it: OpenRouter > z-ai/glm-5.3-flash",
                  font=font(28, True), fill=(0, a, int(a * .5)))
        draw.text((80, 545), "Promo ends Sept 9 — then $0.15/M input",
                  font=font(24, False), fill=ORANGE)
        draw.text((80, 590), "Subscribe for the next reveal",
                  font=font(26, True), fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


# v4 section keywords (matching the v4 script's ## headers)
V4_KEYWORDS = [
    "HOOK", "THE REVEAL", "THE ARCHITECTURE", "THE BENCHMARKS",
    "THE COST WAR", "THE BIGGER PICTURE", "WHAT GLM", "CONCLUSION"
]


def section_narration_words_v4(script_path):
    """Like section_narration_words but for v4 script headers."""
    lines = script_path.read_text(encoding="utf-8").splitlines()
    sections = []
    current = None
    in_section = False

    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not s.startswith("## STAGE"):
            header = s[3:].strip().upper()
            if any(k in header for k in V4_KEYWORDS):
                name = s[3:].strip()
                sections.append((name, 0))
                current = name
                in_section = True
                continue
            elif in_section:
                in_section = False
                current = None
        if not in_section or current is None:
            continue
        if not s or s.startswith(("|", "```", "---", "#")):
            continue
        low = s.lower()
        if any(k in low for k in ["word count", "estimated", "target duration", "tone:", "hook style"]):
            continue
        import re
        clean = re.sub(r'\*\*([^*]+)\*\*', r'\1', s).replace("*", "").replace("`", "").replace(">", "")
        if any(k in clean.lower() for k in ["status:", "do not proceed", "to approve", "to request", "to reject"]):
            continue
        if clean and len(clean) > 2:
            sections[-1] = (sections[-1][0], sections[-1][1] + len(clean.split()))
    return sections


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    audio_path = out_dir / "narration_neural_v4.mp3"
    output_path = out_dir / "final_video_v4.mp4"
    script_path = out_dir / "stage6_script_v4.md"

    print("=" * 60)
    print("VIDEO RENDER v4 - GLM-5.3-Flash / OX Alpha mystery solved")
    print("=" * 60)

    total_sec = mp3_duration(audio_path)
    print(f"Audio: {audio_path.name}")
    print(f"Exact duration: {int(total_sec // 60)}:{int(round(total_sec % 60)):02d}")

    sections = section_narration_words_v4(script_path)
    words_total = sum(w for _, w in sections)
    starts = [0.0]
    acc = 0.0
    for _, w in sections[:-1]:
        acc += w
        starts.append(total_sec * acc / words_total)
    print(f"Sections: {len(sections)}, total words: {words_total}")
    print(f"Section starts (s): {[round(s, 1) for s in starts]}")

    # Scene mapping: 8 sections -> 8 scenes
    scene_funcs = [
        scene_hook,         # Hook
        scene_reveal,       # The Reveal
        scene_architecture, # The Architecture
        scene_benchmarks,   # The Benchmarks
        scene_costwar,      # The Cost War
        scene_biggerpicture,# The Bigger Picture
        scene_changes,      # What Changes
        scene_conclusion,   # Conclusion
    ]

    scenes = []
    for i in range(len(sections)):
        sp = starts[i]
        ep = starts[i + 1] if i + 1 < len(starts) else total_sec
        scenes.append((sp, ep, scene_funcs[i]))

    scene_list = []
    for sp, ep, gen in scenes:
        nf = max(1, int((ep - sp) * FPS))
        scene_list.append((nf, gen))

    names = ["Hook", "Reveal", "Architecture", "Benchmarks", "CostWar", "BiggerPicture", "Changes", "Conclusion"]
    print(f"FPS: {FPS} | Scenes: {len(scene_list)}")
    print()

    writer = imageio.get_writer(
        str(output_path), fps=FPS, codec='libx264',
        pixelformat='yuv420p', macro_block_size=2, quality=8,
    )

    written = 0
    batch = []

    for si, (nf, gen) in enumerate(scene_list):
        print(f"  Scene {si + 1}: {names[si]} ({nf} frames)", flush=True)

        for f in range(nf):
            arr = gen(f, nf)
            batch.append(arr)
            written += 1
            if len(batch) >= BATCH_SIZE:
                for frame in batch:
                    writer.append_data(frame)
                batch = []
                print(f"    Written: {written} frames", flush=True)

        # Transition to next scene
        if si < len(scene_list) - 1:
            nf2, gen2 = scene_list[si + 1]
            for t in range(TRANSITION_FRAMES):
                p = t / TRANSITION_FRAMES
                f1 = gen(nf - 1, nf)
                f2 = gen2(0, nf2)
                blended = (f1 * (1 - p) + f2 * p).astype(np.uint8)
                writer.append_data(blended)
                written += 1

    for frame in batch:
        writer.append_data(frame)
    writer.close()
    print(f"\nTotal frames: {written}", flush=True)

    print("Adding audio...", flush=True)
    import imageio_ffmpeg, subprocess
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    temp = str(out_dir / "temp_v4.mp4")
    os.rename(str(output_path), temp)
    cmd = [ffmpeg, '-y', '-i', temp, '-i', str(audio_path),
           '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', str(output_path)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    if r.returncode == 0:
        print("Audio added!")
        os.remove(temp)
    else:
        print(f"[!] ffmpeg mux failed: {r.stderr[-400:]}")
        os.rename(temp, str(output_path))

    sz = os.path.getsize(str(output_path)) / (1024 * 1024)
    print()
    print("=" * 60)
    print(f"File: {output_path}")
    print(f"Size: {sz:.1f} MB | Video duration: {written / FPS:.1f}s | Audio duration: {total_sec:.1f}s")
    print("=" * 60, flush=True)


if __name__ == "__main__":
    main()
