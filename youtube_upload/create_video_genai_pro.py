#!/usr/bin/env python3
"""
Pro-quality GenAI Interview video.
Features: text shadows, gradient boxes, animated callouts, section nav, pulsing highlights.
"""

from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio
import numpy as np
import os
import math
from pathlib import Path
import sys

sys_path = Path(__file__).parent
sys.path.insert(0, str(sys_path))
from compute_chapter_timings import mp3_duration

W, H = 1280, 720
FPS = 15
TRANSITION_FRAMES = int(FPS * 0.6)
BATCH_SIZE = FPS * 30

# Color palette per section
THEME = {
    "hook":      {"accent": (59, 130, 246),  "glow": (100, 160, 255)},
    "transformer": {"accent": (6, 182, 212),  "glow": (40, 210, 230)},
    "base":      {"accent": (168, 85, 247),  "glow": (190, 120, 255)},
    "rag":       {"accent": (16, 185, 129),  "glow": (50, 210, 150)},
    "ragvs":     {"accent": (245, 158, 11),  "glow": (255, 190, 50)},
    "lora":      {"accent": (236, 72, 153),  "glow": (250, 110, 180)},
    "agents":    {"accent": (59, 130, 246),  "glow": (100, 160, 255)},
    "prompts":   {"accent": (16, 185, 129),  "glow": (50, 210, 150)},
    "eval":      {"accent": (245, 158, 11),  "glow": (255, 190, 50)},
    "sysdesign": {"accent": (6, 182, 212),   "glow": (40, 210, 230)},
    "alignment": {"accent": (239, 68, 68),   "glow": (255, 100, 100)},
    "conclusion":{"accent": (59, 130, 246),  "glow": (100, 160, 255)},
}

# Base colors
BG = (12, 17, 32)
CARD = (22, 30, 50)
CARD_LIGHT = (30, 40, 65)
WHITE = (248, 250, 252)
GRAY = (140, 155, 175)
DARK = (8, 12, 24)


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
    return Image.new("RGB", (W, H), BG)


def add_grid(draw):
    for y in range(0, H, 100):
        draw.line([(0, y), (W, y)], fill=(20, 28, 45), width=1)
    for x in range(0, W, 100):
        draw.line([(x, 0), (x, H)], fill=(20, 28, 45), width=1)


def add_progress(draw, progress):
    w = int(W * progress)
    for i in range(4):
        a = int(60 - i * 15)
        draw.rectangle([(0, H - 4 - i), (w, H - 4 - i)], fill=(59, 130, 246))
    draw.rectangle([(0, H - 4), (w, H)], fill=(100, 180, 255))


def img_to_arr(img):
    return np.array(img)


def shadow_text(draw, x, y, text, f, fill, shadow_color=(0, 0, 0), shadow_offset=2):
    """Draw text with shadow for depth."""
    draw.text((x + shadow_offset, y + shadow_offset), text, font=f, fill=shadow_color)
    draw.text((x, y), text, font=f, fill=fill)


def shadow_text_center(draw, y, text, f, fill, shadow_offset=2):
    bb = draw.textbbox((0, 0), text, font=f)
    x = (W - (bb[2] - bb[0])) // 2
    shadow_text(draw, x, y, text, f, fill, shadow_offset=shadow_offset)


def draw_gradient_box(draw, x, y, w, h, color_top, color_bot, radius=12, outline=None):
    """Draw a box with gradient fill (optimized - 4px steps)."""
    for row in range(0, h, 4):
        ratio = row / max(h - 1, 1)
        r = int(color_top[0] + (color_bot[0] - color_top[0]) * ratio)
        g = int(color_top[1] + (color_bot[1] - color_top[1]) * ratio)
        b = int(color_top[2] + (color_bot[2] - color_top[2]) * ratio)
        draw.line([(x + radius, y + row), (x + w - radius, y + min(row + 3, h - 1))], fill=(r, g, b))
    if outline:
        draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=radius, outline=outline, width=2)
    else:
        draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=radius, outline=(60, 70, 90), width=1)


def draw_card(draw, x, y, w, h, accent, text="", tfont=None, tfill=WHITE, radius=12, glow_phase=0):
    """Draw a professional card with gradient and optional pulsing glow."""
    # Gradient fill
    c1 = (accent[0] // 4, accent[1] // 4, accent[2] // 4)
    c2 = (accent[0] // 6, accent[1] // 6, accent[2] // 6)
    draw_gradient_box(draw, x, y, w, h, c1, c2, radius, outline=accent)

    # Pulsing glow
    if glow_phase > 0:
        pulse = 0.5 + 0.5 * math.sin(glow_phase * 0.1)
        a = int(80 * pulse)
        gc = (min(255, accent[0] + a), min(255, accent[1] + a), min(255, accent[2] + a))
        draw.rounded_rectangle([(x - 2, y - 2), (x + w + 2, y + h + 2)],
                               radius=radius + 2, outline=gc, width=1)

    # Text
    if text and tfont:
        bb = draw.textbbox((0, 0), text, font=tfont)
        tx = x + (w - (bb[2] - bb[0])) // 2
        ty = y + (h - (bb[3] - bb[1])) // 2
        shadow_text(draw, tx, ty, text, tfont, tfill)


def draw_arrow(draw, x1, y1, x2, y2, color=(59, 130, 246), width=3):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    angle = math.atan2(y2 - y1, x2 - x1)
    ax = x2 - 14 * math.cos(angle - 0.4)
    ay = y2 - 14 * math.sin(angle - 0.4)
    bx = x2 - 14 * math.cos(angle + 0.4)
    by = y2 - 14 * math.sin(angle + 0.4)
    draw.polygon([(x2, y2), (int(ax), int(ay)), (int(bx), int(by))], fill=color)


def nav_bar(draw, title, section_num, total_sections, accent):
    """Persistent navigation bar at top."""
    # Background
    draw.rectangle([(0, 0), (W, 55)], fill=(8, 12, 24))
    draw.line([(0, 55), (W, 55)], fill=accent, width=2)

    # Section indicator
    draw.text((30, 15), f"{section_num}/{total_sections}", font=font(18, True), fill=GRAY)

    # Title
    shadow_text(draw, 100, 12, title, font(22, True), WHITE, shadow_offset=1)

    # Accent dot
    draw.ellipse([(W - 50, 18), (W - 30, 38)], fill=accent)


def callout_box(draw, x, y, w, h, text, icon, color, fade=1.0):
    """Animated callout box (Pro Tip, Key Insight, etc.)."""
    a = int(255 * fade)
    c = (int(color[0] * a / 255), int(color[1] * a / 255), int(color[2] * a / 255))

    # Background
    draw_gradient_box(draw, x, y, w, h,
                      (color[0] // 5, color[1] // 5, color[2] // 5),
                      (color[0] // 8, color[1] // 8, color[2] // 8),
                      radius=10, outline=c)

    # Icon and text
    shadow_text(draw, x + 15, y + 8, f"{icon}  {text}", font(18, True), c, shadow_offset=1)


def section_title(draw, y, text, color=WHITE):
    """Section title with underline accent."""
    bb = draw.textbbox((0, 0), text, font=font(20, True))
    tx = (W - (bb[2] - bb[0])) // 2
    shadow_text(draw, tx, y, text, font(20, True), color, shadow_offset=1)
    uw = bb[2] - bb[0] + 30
    ux = (W - uw) // 2
    draw.line([(ux, y + 30), (ux + uw, y + 30)], fill=color, width=2)


# ==================== SCENES ====================

def scene_hook(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "TOP 10 GenAI INTERVIEW QUESTIONS", 1, 12, (59, 130, 246))

    pulse = 1.0 + 0.02 * math.sin(f * 0.08)
    shadow_text_center(draw, 100, "TOP 10 GenAI INTERVIEW", font(int(52 * pulse), True), (100, 160, 255))
    shadow_text_center(draw, 170, "QUESTIONS", font(int(52 * pulse), True), (100, 160, 255))
    shadow_text_center(draw, 240, "Explained with Architecture Diagrams", font(28, False), GRAY)

    stat_pulse = 1.0 + 0.04 * math.sin(f * 0.12)
    shadow_text_center(draw, 330, f"{int(90)}%", font(int(100 * stat_pulse), True), WHITE)
    shadow_text_center(draw, 460, "of questions come from 8 topics", font(32, False), GRAY)

    topics = ["Transformers", "RAG", "Fine-Tuning", "Agents", "Evaluation",
              "Prompts", "System Design", "Safety"]
    topic_colors = [(59,130,246), (16,185,129), (236,72,153), (245,158,11),
                    (6,182,212), (168,85,247), (100,160,255), (239,68,68)]

    for i, (topic, tc) in enumerate(zip(topics, topic_colors)):
        row = i // 4
        col = i % 4
        x = 130 + col * 420
        y = 560 + row * 130
        ef = min(1.0, max(0, (f - i * FPS * 0.08) / (FPS * 0.2)))
        a = int(255 * ef)
        gp = f if ef > 0.9 else 0
        draw_card(draw, x, y, 380, 100, tc, topic, font(26, True), (a, a, a), glow_phase=gp)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_transformer(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q1: TRANSFORMER ARCHITECTURE", 2, 12, (6, 182, 212))

    accent = (6, 182, 212)

    # Pipeline boxes
    boxes = [
        ("Input Tokens", "Tokenized text input", (59, 130, 246)),
        ("Token Embed + Position", "Learned embeddings + sinusoidal positions", (6, 182, 212)),
        ("Multi-Head Self-Attention", "Q, K, V matrices — the core innovation", (16, 185, 129)),
        ("Add & Layer Norm", "Residual connection + normalization", (140, 155, 175)),
        ("Feed-Forward Network", "Two linear layers with GELU activation", (168, 85, 247)),
        ("Add & Layer Norm", "Second residual + normalization", (140, 155, 175)),
        ("Output Logits → Softmax", "Next token probability distribution", (245, 158, 11)),
    ]

    visible = min(len(boxes), int(f / (FPS * 0.35)) + 1)
    for i in range(visible):
        label, sub, color = boxes[i]
        y = 90 + i * 78
        ef = min(1.0, max(0, (f - i * FPS * 0.35) / (FPS * 0.2)))
        a = int(255 * ef)
        gp = f if ef > 0.9 else 0
        c = (int(color[0]*a/255), int(color[1]*a/255), int(color[2]*a/255))
        draw_card(draw, 80, y, 580, 65, c, "", font(1), WHITE, glow_phase=gp)
        shadow_text(draw, 100, y + 8, label, font(22, True), (a, a, a), shadow_offset=1)
        shadow_text(draw, 100, y + 35, sub, font(14, False), (int(a*.6), int(a*.6), int(a*.6)), shadow_offset=1)
        if i < visible - 1 and ef > 0.5:
            draw_arrow(draw, 370, y + 65, 370, y + 78, c)

    # Attention detail
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.4))
        a = int(255 * fade)
        rx = 720
        draw_gradient_box(draw, rx, 90, 600, 340,
                          (10, 25, 40), (15, 30, 50), radius=14, outline=(int(a*.3), int(a*.5), int(a*.7)))
        shadow_text(draw, rx + 20, 105, "Self-Attention Mechanism", font(26, True), (a, a, a))

        items = [
            ("Query (Q) = X × Wq", "What am I looking for?", (16, 185, 129)),
            ("Key   (K) = X × Wk", "What do I contain?", (6, 182, 212)),
            ("Value (V) = X × Wv", "What info do I pass?", (245, 158, 11)),
        ]
        for i, (formula, desc, c) in enumerate(items):
            yy = 160 + i * 55
            shadow_text(draw, rx + 30, yy, formula, font(20, True), c, shadow_offset=1)
            shadow_text(draw, rx + 350, yy + 3, desc, font(16, False), GRAY, shadow_offset=1)

        draw.line([(rx + 20, 330), (rx + 580, 330)], fill=(60, 70, 90))
        shadow_text(draw, rx + 30, 345, "Attention(Q,K,V) =", font(18, False), WHITE)
        shadow_text(draw, rx + 30, 375, "softmax(QKᵀ / √dₖ) × V", font(22, True), (100, 180, 255))

    if f > FPS * 4.5:
        fade = min(1.0, (f - FPS * 4.5) / (FPS * 0.3))
        a = int(255 * fade)
        rx = 720
        draw_gradient_box(draw, rx, 470, 600, 200,
                          (15, 20, 35), (20, 25, 40), radius=12, outline=(int(a*.2), int(a*.3), int(a*.5)))
        shadow_text(draw, rx + 20, 485, "Decoder-Only (GPT, Claude, LLaMA)", font(22, True), (a, a, a))
        for i, line in enumerate([
            "• Causal masking: can't attend to future tokens",
            "• Generates text sequentially (left → right)",
            "• KV cache reduces redundant computation",
        ]):
            shadow_text(draw, rx + 30, 525 + i * 35, line, font(16, False), GRAY, shadow_offset=1)

    # Callout
    if f > FPS * 6.0:
        fade = min(1.0, (f - FPS * 6.0) / (FPS * 0.3))
        callout_box(draw, 720, 700, 600, 55,
                    "Interview Tip: Label Q, K, V and explain sqrt(d_k) scaling",
                    "💡", accent, fade)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_base_vs_tuned(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q2: BASE MODEL vs INSTRUCTION-TUNED", 3, 12, (168, 85, 247))

    accent = (168, 85, 247)

    # Left card: Base Model
    fade_l = min(1.0, f / (FPS * 0.4))
    a = int(255 * fade_l)
    draw_gradient_box(draw, 60, 80, 860, 460, (15, 20, 35), (20, 25, 40), radius=16, outline=GRAY)
    shadow_text(draw, 90, 100, "Base Model", font(36, True), (a, a, a))
    draw.line([(90, 150), (890, 150)], fill=(60, 70, 90))

    left_items = [
        ("Training:", "Next-token prediction on massive corpora", WHITE),
        ("Capability:", "Completes text, predicts continuations", (16, 185, 129)),
        ("Limitation:", "Won't follow instructions reliably", (239, 68, 68)),
        ("Examples:", "LLaMA, Mistral, Qwen base, DeepSeek", (6, 182, 212)),
        ("Best for:", "Classification, pre-training, embeddings", (245, 158, 11)),
    ]
    for i, (k, v, c) in enumerate(left_items):
        yy = 175 + i * 65
        shadow_text(draw, 90, yy, k, font(20, True), c, shadow_offset=1)
        shadow_text(draw, 250, yy, v, font(18, False), GRAY, shadow_offset=1)

    # Right card: Instruction-Tuned
    if f > FPS * 0.6:
        fade_r = min(1.0, (f - FPS * 0.6) / (FPS * 0.4))
        a = int(255 * fade_r)
        draw_gradient_box(draw, 1000, 80, 860, 460, (15, 25, 20), (20, 30, 25), radius=16, outline=(16, 185, 129))
        shadow_text(draw, 1030, 100, "Instruction-Tuned", font(36, True), (a, a, a))
        draw.line([(1030, 150), (1830, 150)], fill=(16, 185, 129))

        right_items = [
            ("Training:", "Base + SFT + RLHF/DPO alignment", WHITE),
            ("Capability:", "Follows instructions, understands intent", (16, 185, 129)),
            ("Advantage:", "Reliable, predictable behavior", (16, 185, 129)),
            ("Examples:", "GPT-4, Claude, Gemini, GLM-5.3", (6, 182, 212)),
            ("Best for:", "Chat, agents, tasks, reasoning", (245, 158, 11)),
        ]
        for i, (k, v, c) in enumerate(right_items):
            yy = 175 + i * 65
            shadow_text(draw, 1030, yy, k, font(20, True), c, shadow_offset=1)
            shadow_text(draw, 1190, yy, v, font(18, False), GRAY, shadow_offset=1)

    # VS badge
    if f > FPS * 0.5:
        vs_pulse = 1.0 + 0.1 * math.sin(f * 0.15)
        shadow_text(draw, 920, 280, "VS", font(int(40 * vs_pulse), True), (245, 158, 11))

    # Pipeline
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 580, "TRAINING PIPELINE", (a, a, a))
        steps = ["Base Model", "SFT", "RLHF", "Instruction\nTuned"]
        colors = [GRAY, (6, 182, 212), (16, 185, 129), (59, 130, 246)]
        for i, (step, c) in enumerate(zip(steps, colors)):
            x = 200 + i * 420
            draw_card(draw, x, 630, 320, 90, c, step, font(20, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 320, 675, x + 420, 675, c)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_rag(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q3: RAG PIPELINE", 4, 12, (16, 185, 129))

    accent = (16, 185, 129)

    shadow_text_center(draw, 70, "RETRIEVAL-AUGMENTED GENERATION", font(32, True), (100, 200, 150))

    # Ingestion column
    steps = [
        ("Documents", "PDFs, DBs, Web pages", GRAY),
        ("Chunking", "Fixed / Semantic / Recursive", (6, 182, 212)),
        ("Embedding", "text-embedding-3, Cohere, BGE", (16, 185, 129)),
        ("Vector DB", "Pinecone, Weaviate, Milvus, pgvector", (168, 85, 247)),
    ]

    visible = min(len(steps), int(f / (FPS * 0.4)) + 1)
    for i in range(visible):
        label, sub, color = steps[i]
        y = 120 + i * 110
        ef = min(1.0, max(0, (f - i * FPS * 0.4) / (FPS * 0.25)))
        gp = f if ef > 0.9 else 0
        draw_card(draw, 60, y, 420, 90, color, "", font(1), WHITE, glow_phase=gp)
        shadow_text(draw, 80, y + 10, label, font(24, True), color, shadow_offset=1)
        shadow_text(draw, 80, y + 45, sub, font(15, False), GRAY, shadow_offset=1)
        if i < visible - 1 and ef > 0.5:
            draw_arrow(draw, 270, y + 90, 270, y + 110, color)

    # Query flow
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_card(draw, 560, 120, 400, 70, (245, 158, 11), "User Query", font(24, True), (a, a, a))
        draw_arrow(draw, 760, 190, 760, 240, (245, 158, 11))
        draw_card(draw, 560, 240, 400, 70, (245, 158, 11), "Query Embedding", font(22, True), (a, a, a))
        draw_arrow(draw, 560, 275, 480, 275, (245, 158, 11))

    # Retrieval
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_card(draw, 560, 370, 400, 70, accent, "Retrieve Top-K Chunks", font(22, True), (a, a, a))
        draw_arrow(draw, 760, 440, 760, 490, accent)
        draw_card(draw, 560, 490, 400, 70, (6, 182, 212), "Rerank by Relevance", font(22, True), (a, a, a))

    # Generation
    if f > FPS * 4.0:
        fade = min(1.0, (f - FPS * 4.0) / (FPS * 0.3))
        a = int(255 * fade)
        gp = f
        draw_card(draw, 1080, 180, 480, 110, (59, 130, 246), "LLM + Retrieved Context", font(26, True), (a, a, a), glow_phase=gp)
        shadow_text(draw, 1100, 250, "Generate grounded answer", font(16, False), GRAY)
        draw_arrow(draw, 960, 525, 1080, 250, (59, 130, 246))
        draw_arrow(draw, 1320, 290, 1320, 350, (59, 130, 246))
        draw_card(draw, 1080, 350, 480, 80, accent, "✓ Grounded Response", font(26, True), (a, a, a))

    # Hybrid search callout
    if f > FPS * 5.5:
        fade = min(1.0, (f - FPS * 5.5) / (FPS * 0.3))
        callout_box(draw, 560, 620, 1000, 55,
                    "Hybrid Search: Dense (vector) + Sparse (BM25) = Production best practice",
                    "💡", (245, 158, 11), fade)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_rag_vs_finetune(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q4: RAG vs FINE-TUNING", 5, 12, (245, 158, 11))

    # Decision node
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_card(draw, 560, 90, 800, 65, WHITE, "What needs to change?", font(28, True), (a, a, a))

    # Left: RAG
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_arrow(draw, 700, 155, 350, 220, (6, 182, 212))
        draw_card(draw, 80, 220, 540, 50, (6, 182, 212), "Knowledge (facts, data, documents)", font(22, True), (a, a, a))

        draw_arrow(draw, 350, 270, 350, 330, (16, 185, 129))
        draw_gradient_box(draw, 80, 330, 540, 310, (10, 25, 20), (15, 30, 25), radius=14, outline=(16, 185, 129))
        shadow_text(draw, 100, 345, "✓ Use RAG", font(30, True), (16, 185, 129))
        rag = ["Knowledge changes frequently", "Need auditability & citations",
               "Large structured data", "Reduce hallucination", "Updatable sources"]
        for i, item in enumerate(rag):
            shadow_text(draw, 100, 395 + i * 40, f"+ {item}", font(18, False), GRAY, shadow_offset=1)

    # Right: Fine-tuning
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_arrow(draw, 1220, 155, 1570, 220, (245, 158, 11))
        draw_card(draw, 1300, 220, 540, 50, (245, 158, 11), "Behavior (style, reasoning, format)", font(22, True), (a, a, a))

        draw_arrow(draw, 1570, 270, 1570, 330, (168, 85, 247))
        draw_gradient_box(draw, 1300, 330, 540, 310, (20, 15, 30), (25, 20, 35), radius=14, outline=(168, 85, 247))
        shadow_text(draw, 1320, 345, "✓ Use Fine-Tuning", font(30, True), (168, 85, 247))
        ft = ["Change output format/style", "Domain-specific reasoning",
              "Behavioral consistency", "Lower latency needed", "Custom constraints"]
        for i, item in enumerate(ft):
            shadow_text(draw, 1320, 395 + i * 40, f"+ {item}", font(18, False), GRAY, shadow_offset=1)

    # Best practice
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        gp = f
        draw_card(draw, 340, 700, 1240, 90, (59, 130, 246), "",
                  font(1), WHITE, glow_phase=gp)
        shadow_text_center(draw, 715, "💡 Best Practice: Use BOTH", font(28, True), (100, 180, 255))
        shadow_text_center(draw, 755, "Fine-tune for style & reasoning + RAG for up-to-date knowledge",
                          font(18, False), GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_lora(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q5: LoRA — Low-Rank Adaptation", 6, 12, (236, 72, 153))

    accent = (236, 72, 153)

    shadow_text_center(draw, 70, "Fine-tune <1% of parameters", font(26, False), GRAY)

    # Input
    draw_card(draw, 60, 220, 220, 70, WHITE, "Input x", font(24, True), WHITE)
    draw_arrow(draw, 280, 255, 380, 255, WHITE)

    # Frozen W
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_gradient_box(draw, 380, 150, 520, 220, (20, 25, 35), (25, 30, 40), radius=14, outline=GRAY)
    shadow_text(draw, 400, 170, "Frozen Base Model", font(28, True), (a, a, a))
    shadow_text(draw, 400, 215, "W: d × d matrix", font(22, False), GRAY)
    shadow_text(draw, 400, 250, "Original weights — NOT trained", font(18, False), (239, 68, 68))
    shadow_text(draw, 400, 285, "Contains all model knowledge", font(16, False), GRAY)

    # Output
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        gp = f
        draw_card(draw, 1020, 200, 420, 120, (59, 130, 246), "", font(1), WHITE, glow_phase=gp)
        shadow_text(draw, 1040, 215, "Output = Wx + BAx", font(28, True), (a, a, a))
        shadow_text(draw, 1040, 260, "Same quality as full fine-tuning", font(18, False), GRAY)
        draw_arrow(draw, 900, 255, 1020, 255, (59, 130, 246))

    # LoRA adapters
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        gp = f if fade > 0.9 else 0
        draw_card(draw, 400, 420, 240, 100, accent, "A: d × r", font(28, True), WHITE, glow_phase=gp)
        shadow_text(draw, 420, 475, "trainable ✓", font(16, False), accent)

        draw_card(draw, 680, 420, 240, 100, accent, "B: r × d", font(28, True), WHITE, glow_phase=gp)
        shadow_text(draw, 700, 475, "trainable ✓", font(16, False), accent)

        shadow_text(draw, 450, 545, "r = 8, 16, or 64 (rank)", font(20, False), (245, 158, 11))
        shadow_text(draw, 450, 580, "< 1% of total parameters trained", font(22, True), accent)

    # QLoRA
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        callout_box(draw, 80, 650, 1360, 60,
                    "QLoRA: Quantize base to 4-bit + LoRA = fine-tune 65B on a single 48GB GPU",
                    "⚡", (6, 182, 212), fade)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_agents(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q6: AI AGENT ARCHITECTURE", 7, 12, (59, 130, 246))

    shadow_text_center(draw, 70, "ReAct: Reasoning + Acting in a Loop", font(26, False), GRAY)

    # LLM
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    gp = f if fade > 0.9 else 0
    draw_card(draw, 700, 110, 520, 90, (59, 130, 246), "LLM — Reasoning Engine", font(28, True), (a, a, a), glow_phase=gp)
    shadow_text(draw, 720, 155, "Thinks, plans, decides", font(16, False), GRAY)

    # User
    draw_card(draw, 80, 110, 380, 90, WHITE, "User Input", font(26, True), WHITE)
    shadow_text(draw, 100, 155, "Question or task", font(16, False), GRAY)
    draw_arrow(draw, 460, 155, 700, 155, WHITE)

    # Decision
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_card(draw, 810, 260, 300, 60, (245, 158, 11), "Use a tool?", font(24, True), (a, a, a))
        draw_arrow(draw, 960, 200, 960, 260, (245, 158, 11))

    # Tools
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_card(draw, 1350, 230, 420, 100, (16, 185, 129), "Execute Tool", font(26, True), (a, a, a))
        shadow_text(draw, 1370, 285, "Search | Code | API | DB", font(18, False), GRAY)
        draw_arrow(draw, 1110, 290, 1350, 280, (16, 185, 129))
        # Loop
        draw_arrow(draw, 1560, 330, 1560, 180, (16, 185, 129))
        draw_arrow(draw, 1560, 180, 1220, 155, (16, 185, 129))

    # Observe
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_card(draw, 1350, 400, 420, 80, (6, 182, 212), "Observe Result", font(24, True), (a, a, a))

    # Answer
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_card(draw, 700, 400, 420, 80, (16, 185, 129), "Generate Answer", font(24, True), (a, a, a))
        draw_arrow(draw, 910, 320, 910, 400, (16, 185, 129))
        draw_card(draw, 700, 530, 420, 80, WHITE, "Response → User", font(24, True), (a, a, a))
        draw_arrow(draw, 910, 480, 910, 530, WHITE)

    # Multi-agent
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 650, "MULTI-AGENT SYSTEMS", (a, a, a))
        agents = [("Researcher", (16, 185, 129)), ("Coder", (59, 130, 246)),
                  ("Reviewer", (168, 85, 247)), ("Orchestrator", (245, 158, 11))]
        for i, (ag, c) in enumerate(agents):
            x = 160 + i * 420
            draw_card(draw, x, 700, 340, 70, c, ag, font(24, True), (a, a, a))
            if i < len(agents) - 1:
                draw_arrow(draw, x + 340, 735, x + 420, 735, GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_prompts(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q7: PROMPT ENGINEERING", 8, 12, (16, 185, 129))

    accent = (16, 185, 129)
    techniques = [
        ("Chain-of-Thought", "Show reasoning step by step", "+20-40% accuracy", (16, 185, 129), "1"),
        ("Few-Shot Learning", "2-5 examples in prompt", "Reliable format", (6, 182, 212), "2"),
        ("System Prompts", "Set behavior at conversation start", "Persistent context", (245, 158, 11), "3"),
        ("Structured Output", "JSON schemas / function calling", "Zero parse errors", (168, 85, 247), "4"),
        ("Prompt Chaining", "Pipeline of simpler prompts", "More reliable", (59, 130, 246), "5"),
    ]

    for i, (name, desc, benefit, color, num) in enumerate(techniques):
        y = 90 + i * 100
        ef = min(1.0, max(0, (f - i * FPS * 0.2) / (FPS * 0.2)))
        a = int(255 * ef)
        gp = f if ef > 0.9 else 0

        if ef > 0.1:
            # Number circle
            draw.ellipse([(70, y + 5), (130, y + 65)], fill=color)
            shadow_text(draw, 88, y + 15, num, font(30, True), WHITE)

            # Card
            draw_gradient_box(draw, 150, y, 1050, 75, (color[0]//5, color[1]//5, color[2]//5),
                              (color[0]//8, color[1]//8, color[2]//8), radius=10, outline=color)
            shadow_text(draw, 180, y + 8, name, font(26, True), (a, a, a))
            shadow_text(draw, 180, y + 42, desc, font(16, False), GRAY)

            # Benefit
            draw_card(draw, 1250, y + 15, 350, 42, color, benefit, font(16, True), (a, a, a))

    # Pipeline
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 615, "PROMPT CHAIN PIPELINE", (a, a, a))
        steps = ["Extract", "Process", "Validate", "Output"]
        for i, step in enumerate(steps):
            x = 220 + i * 400
            draw_card(draw, x, 660, 300, 70, accent, step, font(24, True), (a, a, a))
            if i < len(steps) - 1:
                draw_arrow(draw, x + 300, 695, x + 400, 695, accent)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_evaluation(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q8: EVALUATION & GUARDRAILS", 9, 12, (245, 158, 11))

    # Pyramid
    layers = [
        ("Automated Metrics", "BLEU, ROUGE, accuracy — fast but shallow", (16, 185, 129), 550),
        ("LLM-as-Judge", "Stronger model evaluates — scales well", (245, 158, 11), 450),
        ("Human Evaluation", "Gold standard — doesn't scale", (239, 68, 68), 350),
    ]

    for i, (name, desc, color, w) in enumerate(layers):
        ef = min(1.0, max(0, (f - i * FPS * 0.35) / (FPS * 0.3)))
        a = int(255 * ef)
        gp = f if ef > 0.9 else 0
        x = (W - w) // 2
        y = 90 + i * 120
        draw_card(draw, x, y, w, 90, color, "", font(1), WHITE, glow_phase=gp)
        shadow_text_center(draw, y + 8, name, font(24, True), (a, a, a))
        shadow_text_center(draw, y + 42, desc, font(15, False), GRAY)

    # Guardrails
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 480, "PRODUCTION GUARDRAILS", (a, a, a))

        steps = [("Input\nGuardrails", (239, 68, 68)), ("LLM", (59, 130, 246)),
                 ("Output\nGuardrails", (16, 185, 129)), ("Safe\nOutput", WHITE)]
        for i, (label, c) in enumerate(steps):
            x = 100 + i * 440
            draw_card(draw, x, 530, 340, 85, c, label, font(22, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 340, 572, x + 440, 572, c)

        shadow_text(draw, 100, 660, "Input: prompt injection, PII, policy violations",
                    font(16, False), GRAY, shadow_offset=1)
        shadow_text(draw, 100, 690, "Output: hallucination, format compliance, harmful content",
                    font(16, False), GRAY, shadow_offset=1)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_systemdesign(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q9: SYSTEM DESIGN — AI CHATBOT", 10, 12, (6, 182, 212))

    # Frontend
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_card(draw, 60, 70, 1800, 75, WHITE, "Frontend → Chat UI → API Gateway → Load Balancer", font(22, True), (a, a, a))

    # Services
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        services = [("Session\nManager", (6, 182, 212), "State"),
                    ("RAG\nService", (16, 185, 129), "Retrieval"),
                    ("Agent\nService", (168, 85, 247), "Tools"),
                    ("Response\nGenerator", (59, 130, 246), "Output")]
        for i, (name, c, desc) in enumerate(services):
            x = 60 + i * 460
            draw_card(draw, x, 180, 420, 110, c, name, font(24, True), (a, a, a))
            shadow_text(draw, x + 20, 260, desc, font(14, False), GRAY)
            draw_arrow(draw, x + 210, 145, x + 210, 180, c)

    # Data
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        data = [("Vector DB", (16, 185, 129)), ("Conv. Store", (6, 182, 212)),
                ("Analytics", (245, 158, 11)), ("Cache", (168, 85, 247))]
        for i, (name, c) in enumerate(data):
            x = 100 + i * 460
            draw_card(draw, x, 350, 380, 70, c, name, font(20, True), (a, a, a))

    # Decisions
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 470, "KEY DESIGN DECISIONS", (a, a, a))
        for i, (title, desc) in enumerate([
            ("Streaming responses", "Better UX, perceived speed"),
            ("Query caching", "Reduce latency & cost"),
            ("Human fallback", "Low confidence → human agent"),
            ("A/B testing", "Compare models & prompts"),
            ("Monitoring", "Hallucination rate, latency, satisfaction"),
        ]):
            y = 520 + i * 45
            shadow_text(draw, 150, y, f"→ {title}", font(20, True), (a, a, a))
            shadow_text(draw, 600, y, desc, font(18, False), GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_alignment(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "Q10: ALIGNMENT & SAFETY", 11, 12, (239, 68, 68))

    techniques = [
        ("RLHF", "Reinforcement Learning\nfrom Human Feedback",
         "Train reward model on\nhuman preferences,\nthen optimize LLM", (16, 185, 129)),
        ("Constitutional AI", "Principles guide\nmodel behavior",
         "Model self-critiques\nand revises outputs\nbased on constitution", (6, 182, 212)),
        ("Red Teaming", "Adversarial testing",
         "Prompt injection,\njailbreak attempts,\nedge case discovery", (239, 68, 68)),
    ]

    for i, (name, desc, detail, color) in enumerate(techniques):
        x = 50 + i * 620
        ef = min(1.0, max(0, (f - i * FPS * 0.35) / (FPS * 0.3)))
        a = int(255 * ef)
        gp = f if ef > 0.9 else 0
        c = (int(color[0]*a/255), int(color[1]*a/255), int(color[2]*a/255))
        draw_gradient_box(draw, x, 80, 580, 320, (color[0]//5, color[1]//5, color[2]//5),
                          (color[0]//8, color[1]//8, color[2]//8), radius=14, outline=c)
        shadow_text(draw, x + 25, 100, name, font(30, True), (a, a, a))
        draw.line([(x + 25, 145), (x + 555, 145)], fill=c)
        shadow_text(draw, x + 25, 165, desc, font(18, False), GRAY)
        shadow_text(draw, x + 25, 250, detail, font(16, False), GRAY)

    # Pipeline
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 430, "ALIGNMENT PIPELINE", (a, a, a))
        steps = ["Base Model", "RLHF", "Constitutional", "Red Team", "Deploy"]
        colors = [GRAY, (16, 185, 129), (6, 182, 212), (239, 68, 68), (59, 130, 246)]
        for i, (step, c) in enumerate(zip(steps, colors)):
            x = 60 + i * 370
            draw_card(draw, x, 480, 310, 80, c, step, font(20, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 310, 520, x + 370, 520, c)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_conclusion(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    nav_bar(draw, "CONCLUSION", 12, 12, (59, 130, 246))

    pulse = 1.0 + 0.015 * math.sin(f * 0.08)
    shadow_text_center(draw, 100, "10 QUESTIONS", font(int(64 * pulse), True), (100, 180, 255))
    shadow_text_center(draw, 190, "90% of GenAI Interviews", font(36, False), WHITE)

    topics = ["Transformers", "RAG", "Fine-Tuning", "Agents", "Evaluation",
              "Prompts", "System Design", "Safety"]
    tcolors = [(59,130,246), (16,185,129), (236,72,153), (245,158,11),
               (6,182,212), (168,85,247), (100,160,255), (239,68,68)]
    for i, (t, c) in enumerate(zip(topics, tcolors)):
        x = 100 + (i % 4) * 450
        y = 300 + (i // 4) * 90
        ef = min(1.0, max(0, (f - i * FPS * 0.08) / (FPS * 0.12)))
        a = int(255 * ef)
        gp = f if ef > 0.9 else 0
        draw_card(draw, x, y, 400, 65, c, f"✓ {t}", font(24, True), (a, a, a), glow_phase=gp)

    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        gp = f
        draw_card(draw, 180, 510, 1560, 150, (16, 185, 129), "", font(1), WHITE, glow_phase=gp)
        shadow_text_center(draw, 530, "KEY INSIGHT", font(30, True), (16, 185, 129))
        shadow_text_center(draw, 575, "Don't memorize definitions — understand the architecture.",
                          font(26, False), (a, a, a))
        shadow_text_center(draw, 620, "Draw the diagrams. Explain the flow. Show you've built things.",
                          font(22, False), GRAY)

    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        shadow_text_center(draw, 720, "Subscribe for: Multi-Agent Systems & Production Deployment",
                          font(24, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


GENAI_KEYWORDS = [
    "HOOK", "TRANSFORMER", "BASE MODEL", "RAG PIPELINE",
    "RAG VS", "LORA", "AI AGENT", "PROMPT", "EVALUATION",
    "SYSTEM DESIGN", "ALIGNMENT", "CONCLUSION"
]


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    audio_path = out_dir / "narration_neural_genai.mp3"
    output_path = out_dir / "final_video_genai_pro.mp4"
    script_path = out_dir / "stage6_script_genai.md"

    print("=" * 60)
    print("VIDEO RENDER PRO - GenAI Interview (1080p, enhanced)")
    print("=" * 60)

    total_sec = mp3_duration(audio_path)
    print(f"Audio: {audio_path.name}")
    print(f"Duration: {int(total_sec // 60)}:{int(round(total_sec % 60)):02d}")

    import re
    lines = script_path.read_text(encoding="utf-8").splitlines()
    sections = []
    current = None
    in_section = False
    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not s.startswith("## STAGE"):
            header = s[3:].strip().upper()
            if any(k in header for k in GENAI_KEYWORDS):
                sections.append((s[3:].strip(), 0))
                current = sections[-1][0]
                in_section = True
                continue
            elif in_section:
                in_section = False
                current = None
        if not in_section or current is None:
            continue
        if not s or s.startswith(("|", "```", "---", "#")):
            continue
        clean = re.sub(r'\*\*([^*]+)\*\*', r'\1', s).replace("*", "").replace("`", "").replace(">", "")
        if clean and len(clean) > 2:
            sections[-1] = (sections[-1][0], sections[-1][1] + len(clean.split()))

    words_total = sum(w for _, w in sections)
    starts = [0.0]
    acc = 0.0
    for _, w in sections[:-1]:
        acc += w
        starts.append(total_sec * acc / words_total)

    scene_funcs = [
        scene_hook, scene_transformer, scene_base_vs_tuned, scene_rag,
        scene_rag_vs_finetune, scene_lora, scene_agents, scene_prompts,
        scene_evaluation, scene_systemdesign, scene_alignment, scene_conclusion
    ]

    scenes = []
    for i in range(len(sections)):
        sp = starts[i]
        ep = starts[i + 1] if i + 1 < len(starts) else total_sec
        func = scene_funcs[i] if i < len(scene_funcs) else scene_conclusion
        scenes.append((sp, ep, func))

    scene_list = [(max(1, int((ep - sp) * FPS)), gen) for sp, ep, gen in scenes]
    names = [s[0][:20] for s in sections]
    print(f"FPS: {FPS} | Scenes: {len(scene_list)} | {W}x{H}")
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
    temp = str(out_dir / "temp_genai_pro.mp4")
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
    print(f"Size: {sz:.1f} MB | Duration: {written / FPS:.1f}s")
    print("=" * 60, flush=True)


if __name__ == "__main__":
    main()
