#!/usr/bin/env python3
"""
HQ Video renderer for GenAI Interview Questions.
1080p, glow effects, gradient backgrounds, professional diagrams.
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

W, H = 1920, 1080
FPS = 15
TRANSITION_FRAMES = int(FPS * 0.5)
BATCH_SIZE = FPS * 30

# Enhanced color palette
BG_TOP = (10, 15, 30)
BG_BOT = (20, 25, 45)
BLUE = (59, 130, 246)
BLUE_GLOW = (80, 150, 255)
GREEN = (16, 185, 129)
GREEN_GLOW = (40, 210, 150)
AMBER = (245, 158, 11)
RED = (239, 68, 68)
WHITE = (248, 250, 252)
GRAY = (148, 163, 184)
DARK_CARD = (25, 35, 55)
CARD_BORDER = (40, 55, 80)
CYAN = (6, 182, 212)
PURPLE = (168, 85, 247)
PINK = (236, 72, 153)


def font(size, bold=False):
    paths = [
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def gradient_bg():
    """Create gradient background."""
    img = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        r = int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * y / H)
        g = int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * y / H)
        b = int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * y / H)
        draw.line([(0, y), (W, y)], fill=(r, g, b))
    return img


BG_IMAGE = gradient_bg()


def new_frame():
    return BG_IMAGE.copy()


def add_grid(draw, alpha=0.15):
    """Subtle grid pattern - sparse lines only."""
    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=(30, 40, 60), width=1)
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=(30, 40, 60), width=1)


def add_progress(draw, progress):
    """Progress bar at bottom."""
    w = int(W * progress)
    # Glow
    for i in range(6):
        a = int(80 - i * 12)
        draw.rectangle([(0, H - 3 - i), (w, H - 3 - i)], fill=(BLUE[0], BLUE[1], BLUE[2]))
    draw.rectangle([(0, H - 3), (w, H)], fill=BLUE_GLOW)


def add_scene_number(draw, num, total, title=""):
    """Scene indicator at top-right."""
    text = f"{num}/{total}"
    bb = draw.textbbox((0, 0), text, font=font(20, True))
    draw.text((W - 100, 20), text, font=font(20, True), fill=GRAY)
    if title:
        bb2 = draw.textbbox((0, 0), title, font=font(18, False))
        draw.text((W - 100 - bb2[2] - 20, 22), title, font=font(18, False), fill=GRAY)


def img_to_arr(img):
    return np.array(img)


def text_center(draw, y, text, f, fill):
    bb = draw.textbbox((0, 0), text, font=f)
    x = (W - (bb[2] - bb[0])) // 2
    draw.text((x, y), text, font=f, fill=fill)


def draw_glow_box(draw, x, y, w, h, color, glow_size=4):
    """Draw a box with glow effect."""
    for i in range(glow_size, 0, -1):
        a = int(50 * (1 - i / glow_size))
        c = (min(255, color[0] + a), min(255, color[1] + a), min(255, color[2] + a))
        draw.rectangle([(x - i, y - i), (x + w + i, y + h + i)], outline=c, width=1)
    draw.rectangle([(x, y), (x + w, y + h)], fill=DARK_CARD, outline=color, width=2)


def draw_box(draw, x, y, w, h, fill=DARK_CARD, outline=BLUE, text="", tfont=None, tfill=WHITE, glow=False):
    if glow:
        draw_glow_box(draw, x, y, w, h, outline)
    else:
        draw.rectangle([(x, y), (x + w, y + h)], fill=fill, outline=outline, width=2)
    if text and tfont:
        bb = draw.textbbox((0, 0), text, font=tfont)
        tx = x + (w - (bb[2] - bb[0])) // 2
        ty = y + (h - (bb[3] - bb[1])) // 2
        draw.text((tx, ty), text, font=tfont, fill=tfill)


def draw_arrow(draw, x1, y1, x2, y2, color=BLUE, width=2):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    angle = math.atan2(y2 - y1, x2 - x1)
    ax = x2 - 12 * math.cos(angle - 0.4)
    ay = y2 - 12 * math.sin(angle - 0.4)
    bx = x2 - 12 * math.cos(angle + 0.4)
    by = y2 - 12 * math.sin(angle + 0.4)
    draw.polygon([(x2, y2), (int(ax), int(ay)), (int(bx), int(by))], fill=color)


def draw_rounded_rect(draw, x, y, w, h, radius=10, fill=DARK_CARD, outline=BLUE, width=2, glow=False):
    """Draw a rounded rectangle."""
    if glow:
        for i in range(4, 0, -1):
            a = int(40 * (1 - i / 4))
            c = (min(255, outline[0] + a), min(255, outline[1] + a), min(255, outline[2] + a))
            draw.rounded_rectangle([(x - i, y - i), (x + w + i, y + h + i)], radius=radius + i, outline=c, width=1)
    draw.rounded_rectangle([(x, y), (x + w, y + h)], radius=radius, fill=fill, outline=outline, width=width)


def section_title(draw, y, text, color=BLUE):
    """Draw a section title with underline."""
    bb = draw.textbbox((0, 0), text, font=font(18, True))
    tx = (W - (bb[2] - bb[0])) // 2
    draw.text((tx, y), text, font=font(18, True), fill=color)
    underline_w = bb[2] - bb[0] + 20
    ux = (W - underline_w) // 2
    draw.line([(ux, y + 28), (ux + underline_w, y + 28)], fill=color, width=1)


# ========== SCENES ==========

def scene_hook(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 1, 12, "INTRO")

    # Title with glow
    pulse = 1.0 + 0.02 * math.sin(f * 0.08)
    sz = int(56 * pulse)
    text_center(draw, 120, "TOP 10 GenAI INTERVIEW QUESTIONS", font(sz, True), BLUE_GLOW)
    text_center(draw, 200, "Explained with Architecture Diagrams", font(28, False), GRAY)

    # Big stat
    stat_pulse = 1.0 + 0.04 * math.sin(f * 0.12)
    text_center(draw, 320, f"{int(90)}%", font(int(96 * stat_pulse), True), WHITE)
    text_center(draw, 450, "of questions come from 8 topics", font(32, False), GRAY)

    # Topic cards
    topics = ["Transformers", "RAG", "Fine-Tuning", "Agents", "Evaluation",
              "Prompts", "System Design", "Safety"]
    for i, topic in enumerate(topics):
        row = i // 4
        col = i % 4
        x = 160 + col * 400
        y = 560 + row * 120
        ef = min(1.0, max(0, (f - i * FPS * 0.08) / (FPS * 0.2)))
        a = int(255 * ef)
        colors = [BLUE, GREEN, AMBER, PURPLE, CYAN, PINK, BLUE_GLOW, RED]
        c = colors[i]
        draw_rounded_rect(draw, x, y, 350, 90, radius=12, fill=DARK_CARD,
                          outline=(int(c[0] * a / 255), int(c[1] * a / 255), int(c[2] * a / 255)))
        draw.text((x + 30, y + 28), topic, font=font(26, True),
                  fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_transformer(f, total):
    """Q1: Transformer Architecture — animated build"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 2, 12, "TRANSFORMER")

    text_center(draw, 40, "Q1: TRANSFORMER ARCHITECTURE", font(42, True), BLUE_GLOW)
    section_title(draw, 95, "The Foundation of Modern LLMs")

    # Left column: Pipeline (builds progressively)
    boxes = [
        ("Input Tokens", BLUE),
        ("Token Embed + Positional Encoding", CYAN),
        ("Multi-Head Self-Attention", GREEN),
        ("Add & Layer Norm", GRAY),
        ("Feed-Forward Network", PURPLE),
        ("Add & Layer Norm", GRAY),
        ("Output → Next Token", AMBER),
    ]

    box_w = 500
    box_h = 55
    start_x = 80
    visible = min(len(boxes), int(f / (FPS * 0.35)) + 1)

    for i in range(visible):
        label, color = boxes[i]
        y = 150 + i * 75
        fade = min(1.0, max(0, (f - i * FPS * 0.35) / (FPS * 0.2)))
        a = int(255 * fade)
        c = (int(color[0] * a / 255), int(color[1] * a / 255), int(color[2] * a / 255))
        draw_rounded_rect(draw, start_x, y, box_w, box_h, radius=8,
                          fill=DARK_CARD, outline=c)
        draw.text((start_x + 20, y + 12), label, font=font(22, True), fill=(a, a, a))

        # Arrow
        if i < visible - 1 and fade > 0.5:
            draw_arrow(draw, start_x + box_w // 2, y + box_h,
                       start_x + box_w // 2, y + 75, c)

    # Right side: Attention detail
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.4))
        a = int(255 * fade)
        rx = 680

        draw_rounded_rect(draw, rx, 140, 580, 320, radius=12,
                          fill=DARK_CARD, outline=(int(a * .3), int(a * .4), int(a * .6)))
        draw.text((rx + 20, 155), "Self-Attention Mechanism", font=font(26, True), fill=(a, a, a))

        # QKV
        draw.text((rx + 30, 210), "Query (Q) = X × Wq", font=font(20, False), fill=GREEN)
        draw.text((rx + 30, 245), "Key   (K) = X × Wk", font=font(20, False), fill=CYAN)
        draw.text((rx + 30, 280), "Value (V) = X × Wv", font=font(20, False), fill=AMBER)

        # Formula
        draw.line([(rx + 20, 320), (rx + 560, 320)], fill=GRAY)
        draw.text((rx + 30, 340), "Attention(Q,K,V) =", font=font(18, False), fill=WHITE)
        draw.text((rx + 30, 370), "  softmax(QKᵀ / √dₖ) × V", font=font(20, True), fill=BLUE_GLOW)

    if f > FPS * 4.5:
        fade = min(1.0, (f - FPS * 4.5) / (FPS * 0.3))
        a = int(255 * fade)
        rx = 680
        draw_rounded_rect(draw, rx, 490, 580, 180, radius=12,
                          fill=DARK_CARD, outline=(int(a * .3), int(a * .3), int(a * .4)))
        draw.text((rx + 20, 505), "Decoder-Only (GPT, Claude, LLaMA)", font=font(22, True), fill=(a, a, a))
        draw.text((rx + 30, 550), "• Causal masking: can't see future tokens", font=font(18, False), fill=GRAY)
        draw.text((rx + 30, 580), "• Generates text sequentially (left → right)", font=font(18, False), fill=GRAY)
        draw.text((rx + 30, 610), "• KV cache reduces redundant computation", font=font(18, False), fill=GRAY)
        draw.text((rx + 30, 640), "• Most modern LLMs use this variant", font=font(18, False), fill=GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_base_vs_tuned(f, total):
    """Q2: Base vs Instruction-Tuned"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 3, 12, "BASE vs TUNED")

    text_center(draw, 40, "Q2: BASE MODEL vs INSTRUCTION-TUNED", font(42, True), BLUE_GLOW)

    # Two side-by-side cards
    # Left: Base Model
    fade_l = min(1.0, f / (FPS * 0.4))
    a = int(255 * fade_l)
    draw_rounded_rect(draw, 60, 120, 840, 420, radius=16,
                      fill=DARK_CARD, outline=GRAY)
    draw.text((90, 140), "Base Model", font=font(36, True), fill=(a, a, a))
    draw.line([(90, 190), (870, 190)], fill=GRAY)
    items = [
        ("Training:", "Next-token prediction on massive corpora", WHITE),
        ("Capability:", "Can complete text, predict continuations", GREEN),
        ("Limitation:", "Won't follow instructions reliably", RED),
        ("Examples:", "LLaMA, Mistral, Qwen base, DeepSeek", CYAN),
        ("Best for:", "Classification, pre-training, embeddings", AMBER),
    ]
    for i, (k, v, c) in enumerate(items):
        draw.text((90, 210 + i * 60), k, font=font(20, True), fill=c)
        draw.text((250, 210 + i * 60), v, font=font(20, False), fill=GRAY)

    # Right: Instruction-Tuned
    if f > FPS * 0.6:
        fade_r = min(1.0, (f - FPS * 0.6) / (FPS * 0.4))
        a = int(255 * fade_r)
        draw_rounded_rect(draw, 1020, 120, 840, 420, radius=16,
                          fill=DARK_CARD, outline=GREEN)
        draw.text((1050, 140), "Instruction-Tuned", font=font(36, True), fill=(a, a, a))
        draw.line([(1050, 190), (1830, 190)], fill=GREEN)
        items_r = [
            ("Training:", "Base + SFT + RLHF/DPO alignment", WHITE),
            ("Capability:", "Follows instructions, understands intent", GREEN),
            ("Advantage:", "Reliable, predictable behavior", GREEN),
            ("Examples:", "GPT-4, Claude, Gemini, GLM-5.3", CYAN),
            ("Best for:", "Chat, agents, tasks, reasoning", AMBER),
        ]
        for i, (k, v, c) in enumerate(items_r):
            draw.text((1050, 210 + i * 60), k, font=font(20, True), fill=c)
            draw.text((1210, 210 + i * 60), v, font=font(20, False), fill=GRAY)

    # Pipeline at bottom
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 580, "TRAINING PIPELINE", (a, a, a))

        steps = ["Base\nModel", "SFT\n(Instructions)", "RLHF\n(Human Feedback)", "Instruction\nTuned"]
        colors = [GRAY, CYAN, GREEN, BLUE_GLOW]
        for i, (step, c) in enumerate(zip(steps, colors)):
            x = 180 + i * 420
            draw_rounded_rect(draw, x, 630, 320, 100, radius=10,
                              fill=DARK_CARD, outline=c)
            text_center(draw, 645, step, font(20, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 320, 680, x + 420, 680, c)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_rag(f, total):
    """Q3: RAG Pipeline — full architecture"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 4, 12, "RAG PIPELINE")

    text_center(draw, 30, "Q3: RAG PIPELINE", font(42, True), BLUE_GLOW)
    section_title(draw, 85, "Retrieval-Augmented Generation")

    # Ingestion pipeline (left)
    steps_left = [
        ("Documents", "PDFs, DBs, Web", GRAY),
        ("Chunking", "Fixed / Semantic / Recursive", CYAN),
        ("Embedding", "text-embedding-3, Cohere", GREEN),
        ("Vector DB", "Pinecone, Weaviate, Milvus", PURPLE),
    ]

    visible_l = min(len(steps_left), int(f / (FPS * 0.4)) + 1)
    for i in range(visible_l):
        label, sub, color = steps_left[i]
        y = 140 + i * 100
        fade = min(1.0, max(0, (f - i * FPS * 0.4) / (FPS * 0.25)))
        a = int(255 * fade)
        c = (int(color[0] * a / 255), int(color[1] * a / 255), int(color[2] * a / 255))
        draw_rounded_rect(draw, 80, y, 380, 80, radius=10,
                          fill=DARK_CARD, outline=c)
        draw.text((100, y + 12), label, font=font(24, True), fill=(a, a, a))
        draw.text((100, y + 45), sub, font=font(16, False), fill=GRAY)
        if i < visible_l - 1 and fade > 0.5:
            draw_arrow(draw, 270, y + 80, 270, y + 100, c)

    # Query flow (right)
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 550, 140, 380, 70, radius=10,
                          fill=DARK_CARD, outline=AMBER)
        draw.text((570, 155), "User Query", font=font(24, True), fill=(a, a, a))
        draw_arrow(draw, 740, 210, 740, 260, AMBER)
        draw_rounded_rect(draw, 550, 260, 380, 70, radius=10,
                          fill=DARK_CARD, outline=AMBER)
        draw.text((570, 275), "Query Embedding", font=font(22, True), fill=(a, a, a))
        draw_arrow(draw, 550, 295, 460, 295, AMBER)  # to vector DB

    # Retrieval flow
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 550, 380, 380, 70, radius=10,
                          fill=DARK_CARD, outline=GREEN)
        draw.text((570, 395), "Retrieve Top-K", font=font(22, True), fill=(a, a, a))
        draw_arrow(draw, 740, 450, 740, 500, GREEN)
        draw_rounded_rect(draw, 550, 500, 380, 70, radius=10,
                          fill=DARK_CARD, outline=CYAN)
        draw.text((570, 515), "Rerank Results", font=font(22, True), fill=(a, a, a))

    # Generation
    if f > FPS * 4.0:
        fade = min(1.0, (f - FPS * 4.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 1050, 200, 450, 100, radius=12,
                          fill=DARK_CARD, outline=BLUE_GLOW, glow=True)
        draw.text((1070, 215), "LLM + Context", font=font(28, True), fill=(a, a, a))
        draw.text((1070, 255), "Generate grounded answer", font=font(18, False), fill=GRAY)
        draw_arrow(draw, 930, 535, 1050, 280, BLUE_GLOW)

        draw_rounded_rect(draw, 1050, 380, 450, 80, radius=12,
                          fill=DARK_CARD, outline=GREEN)
        draw.text((1070, 395), "Grounded Response", font=font(26, True), fill=GREEN)
        draw_arrow(draw, 1275, 300, 1275, 380, GREEN)

    # Hybrid search note
    if f > FPS * 5.0:
        fade = min(1.0, (f - FPS * 5.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 550, 620, 950, 60, radius=10,
                          fill=DARK_CARD, outline=AMBER)
        draw.text((570, 632), "💡 Hybrid Search: Dense (vector) + Sparse (BM25) = Best practice",
                  font=font(18, True), fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_rag_vs_finetune(f, total):
    """Q4: Decision tree"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 5, 12, "RAG vs FINETUNE")

    text_center(draw, 40, "Q4: RAG vs FINE-TUNING", font(42, True), BLUE_GLOW)

    # Decision node
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_rounded_rect(draw, 560, 110, 800, 70, radius=12,
                      fill=DARK_CARD, outline=WHITE)
    text_center(draw, 125, "What needs to change?", font(28, True), (a, a, a))

    # Left: Knowledge → RAG
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_arrow(draw, 700, 180, 350, 250, CYAN)
        draw_rounded_rect(draw, 80, 250, 540, 50, radius=10,
                          fill=DARK_CARD, outline=CYAN)
        draw.text((100, 260), "Knowledge (facts, data, documents)", font=font(22, True), fill=(a, a, a))

        draw_arrow(draw, 350, 300, 350, 360, GREEN)
        draw_rounded_rect(draw, 80, 360, 540, 280, radius=12,
                          fill=DARK_CARD, outline=GREEN)
        draw.text((100, 375), "Use RAG", font=font(30, True), fill=GREEN)
        rag = ["✓ Knowledge changes frequently", "✓ Need auditability & citations",
               "✓ Large structured data", "✓ Reduce hallucination", "✓ Updatable sources"]
        for i, item in enumerate(rag):
            draw.text((100, 425 + i * 38), item, font=font(18, False), fill=GRAY)

    # Right: Behavior → Fine-tuning
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_arrow(draw, 1220, 180, 1570, 250, AMBER)
        draw_rounded_rect(draw, 1300, 250, 540, 50, radius=10,
                          fill=DARK_CARD, outline=AMBER)
        draw.text((1320, 260), "Behavior (style, reasoning, format)", font=font(22, True), fill=(a, a, a))

        draw_arrow(draw, 1570, 300, 1570, 360, PURPLE)
        draw_rounded_rect(draw, 1300, 360, 540, 280, radius=12,
                          fill=DARK_CARD, outline=PURPLE)
        draw.text((1320, 375), "Use Fine-Tuning", font=font(30, True), fill=PURPLE)
        ft = ["✓ Change output format/style", "✓ Domain-specific reasoning",
              "✓ Behavioral consistency", "✓ Lower latency needed", "✓ Custom constraints"]
        for i, item in enumerate(ft):
            draw.text((1320, 425 + i * 38), item, font=font(18, False), fill=GRAY)

    # Best practice
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 340, 700, 1240, 90, radius=14,
                          fill=DARK_CARD, outline=BLUE_GLOW, glow=True)
        text_center(draw, 715, "💡 Best Practice: Use BOTH — Fine-tune for style + RAG for knowledge",
                    font(24, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_lora(f, total):
    """Q5: LoRA architecture diagram"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 6, 12, "LoRA")

    text_center(draw, 40, "Q5: LoRA — Low-Rank Adaptation", font(42, True), BLUE_GLOW)
    section_title(draw, 95, "Fine-tune <1% of parameters with comparable performance")

    # Input
    draw_rounded_rect(draw, 60, 250, 200, 70, radius=10,
                      fill=DARK_CARD, outline=WHITE)
    draw.text((90, 268), "Input x", font=font(24, True), fill=WHITE)
    draw_arrow(draw, 260, 285, 360, 285, WHITE)

    # Frozen W
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_rounded_rect(draw, 360, 180, 500, 200, radius=14,
                      fill=DARK_CARD, outline=GRAY)
    draw.text((380, 200), "Frozen Base Model", font=font(28, True), fill=(a, a, a))
    draw.text((380, 245), "W: d × d matrix", font=font(22, False), fill=GRAY)
    draw.text((380, 285), "Original weights — NOT trained", font=font(18, False), fill=RED)
    draw.text((380, 320), "Contains all model knowledge", font=font(18, False), fill=GRAY)

    # Output
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 1000, 230, 400, 100, radius=12,
                          fill=DARK_CARD, outline=BLUE_GLOW)
        draw.text((1020, 245), "Output = Wx + BAx", font=font(26, True), fill=(a, a, a))
        draw.text((1020, 285), "Same quality as full fine-tuning", font=font(18, False), fill=GRAY)
        draw_arrow(draw, 860, 285, 1000, 285, BLUE_GLOW)

    # LoRA adapters (highlighted, animated)
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        # Matrix A
        draw_rounded_rect(draw, 380, 440, 220, 90, radius=10,
                          fill=DARK_CARD, outline=GREEN, glow=True)
        draw.text((400, 455), "A: d × r", font=font(26, True), fill=GREEN)
        draw.text((400, 495), "trainable ✓", font=font(16, False), fill=GREEN)

        # Matrix B
        draw_rounded_rect(draw, 640, 440, 220, 90, radius=10,
                          fill=DARK_CARD, outline=GREEN, glow=True)
        draw.text((660, 455), "B: r × d", font=font(26, True), fill=GREEN)
        draw.text((660, 495), "trainable ✓", font=font(16, False), fill=GREEN)

        # r value
        draw.text((440, 550), "r = 8, 16, or 64  (rank)", font=font(20, False), fill=AMBER)
        draw.text((440, 585), "< 1% of total parameters trained", font=font(22, True), fill=GREEN)

    # QLoRA box
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 100, 660, 1300, 100, radius=12,
                          fill=DARK_CARD, outline=CYAN, glow=True)
        draw.text((130, 680), "QLoRA:", font=font(24, True), fill=CYAN)
        draw.text((130, 715), "Quantize base to 4-bit + LoRA adapters = fine-tune 65B model on a single 48GB GPU",
                  font=font(20, False), fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_agents(f, total):
    """Q6: AI Agent architecture"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 7, 12, "AI AGENTS")

    text_center(draw, 30, "Q6: AI AGENT ARCHITECTURE", font(42, True), BLUE_GLOW)
    section_title(draw, 85, "ReAct: Reasoning + Acting in a Loop")

    # Central LLM
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_rounded_rect(draw, 720, 130, 480, 90, radius=12,
                      fill=DARK_CARD, outline=BLUE_GLOW, glow=True)
    draw.text((740, 148), "LLM — Reasoning Engine", font=font(28, True), fill=(a, a, a))
    draw.text((740, 185), "Thinks, plans, decides", font=font(18, False), fill=GRAY)

    # User
    draw_rounded_rect(draw, 100, 130, 350, 90, radius=12,
                      fill=DARK_CARD, outline=WHITE)
    draw.text((120, 148), "User Input", font=font(26, True), fill=WHITE)
    draw.text((120, 185), "Question or task", font=font(18, False), fill=GRAY)
    draw_arrow(draw, 450, 175, 720, 175, WHITE)

    # Decision
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 820, 280, 280, 60, radius=10,
                          fill=DARK_CARD, outline=AMBER)
        draw.text((850, 293), "Use a tool?", font=font(22, True), fill=(a, a, a))
        draw_arrow(draw, 960, 220, 960, 280, AMBER)

    # Tools
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 1350, 250, 400, 100, radius=12,
                          fill=DARK_CARD, outline=GREEN)
        draw.text((1370, 265), "Execute Tool", font=font(26, True), fill=(a, a, a))
        draw.text((1370, 305), "Search | Code | API | DB", font=font(18, False), fill=GRAY)
        draw_arrow(draw, 1100, 310, 1350, 300, GREEN)

        # Loop back
        draw_arrow(draw, 1550, 350, 1550, 200, GREEN)
        draw_arrow(draw, 1550, 200, 1200, 175, GREEN)

    # Observe
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 1350, 420, 400, 80, radius=12,
                          fill=DARK_CARD, outline=CYAN)
        draw.text((1370, 438), "Observe Result", font=font(24, True), fill=(a, a, a))
        draw.text((1370, 470), "Process feedback", font=font(16, False), fill=GRAY)

    # Generate answer
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 720, 420, 400, 80, radius=12,
                          fill=DARK_CARD, outline=GREEN)
        draw.text((740, 438), "Generate Answer", font=font(24, True), fill=(a, a, a))
        draw_arrow(draw, 960, 340, 960, 420, GREEN)

        draw_rounded_rect(draw, 720, 550, 400, 80, radius=12,
                          fill=DARK_CARD, outline=WHITE)
        draw.text((740, 568), "Response → User", font=font(24, True), fill=(a, a, a))
        draw_arrow(draw, 920, 500, 920, 550, WHITE)

    # Multi-agent preview
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 670, "MULTI-AGENT SYSTEMS", (a, a, a))
        agents = [("Researcher", GREEN), ("Coder", BLUE_GLOW), ("Reviewer", PURPLE), ("Orchestrator", AMBER)]
        for i, (ag, c) in enumerate(agents):
            x = 200 + i * 400
            draw_rounded_rect(draw, x, 720, 300, 70, radius=10,
                              fill=DARK_CARD, outline=c)
            draw.text((x + 20, 738), ag, font=font(24, True), fill=(a, a, a))
            # Arrows between
            if i < len(agents) - 1:
                draw_arrow(draw, x + 300, 755, x + 400, 755, GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_prompts(f, total):
    """Q7: Prompt Engineering"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 8, 12, "PROMPTS")

    text_center(draw, 40, "Q7: PROMPT ENGINEERING TECHNIQUES", font(40, True), BLUE_GLOW)

    techniques = [
        ("Chain-of-Thought", "Show reasoning step by step", "+20-40% accuracy", GREEN, "1"),
        ("Few-Shot Learning", "2-5 examples in prompt", "Reliable format", CYAN, "2"),
        ("System Prompts", "Set behavior at conversation start", "Persistent context", AMBER, "3"),
        ("Structured Output", "JSON schemas / function calling", "Zero parse errors", PURPLE, "4"),
        ("Prompt Chaining", "Pipeline of simpler prompts", "More reliable", BLUE_GLOW, "5"),
    ]

    for i, (name, desc, benefit, color, num) in enumerate(techniques):
        y = 110 + i * 105
        ef = min(1.0, max(0, (f - i * FPS * 0.2) / (FPS * 0.2)))
        a = int(255 * ef)

        if ef > 0.1:
            # Number circle
            draw.ellipse([(80, y), (140, y + 60)], fill=color)
            draw.text((98, y + 12), num, font=font(30, True), fill=BG_TOP)

            # Card
            draw_rounded_rect(draw, 160, y, 1000, 80, radius=10,
                              fill=DARK_CARD, outline=(int(color[0]*a/255), int(color[1]*a/255), int(color[2]*a/255)))
            draw.text((190, y + 8), name, font=font(28, True), fill=(a, a, a))
            draw.text((190, y + 45), desc, font=font(18, False), fill=GRAY)

            # Benefit badge
            draw_rounded_rect(draw, 1200, y + 15, 320, 45, radius=8,
                              fill=DARK_CARD, outline=color)
            draw.text((1220, y + 25), benefit, font=font(18, True), fill=color)

    # Pipeline diagram
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 660, "PROMPT CHAIN PIPELINE", (a, a, a))
        steps = ["Extract", "Process", "Validate", "Output"]
        for i, step in enumerate(steps):
            x = 250 + i * 370
            draw_rounded_rect(draw, x, 700, 280, 70, radius=10,
                              fill=DARK_CARD, outline=BLUE_GLOW)
            draw.text((x + 20, 718), step, font=font(24, True), fill=(a, a, a))
            if i < len(steps) - 1:
                draw_arrow(draw, x + 280, 735, x + 370, 735, BLUE_GLOW)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_evaluation(f, total):
    """Q8: Evaluation & Guardrails"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 9, 12, "EVALUATION")

    text_center(draw, 30, "Q8: EVALUATION & GUARDRAILS", font(42, True), BLUE_GLOW)

    # 3-layer pyramid
    layers = [
        ("Automated Metrics", "BLEU, ROUGE, accuracy — fast but shallow", GREEN, 500),
        ("LLM-as-Judge", "Stronger model evaluates output — scales well", AMBER, 400),
        ("Human Evaluation", "Gold standard — doesn't scale", RED, 300),
    ]

    for i, (name, desc, color, w) in enumerate(layers):
        ef = min(1.0, max(0, (f - i * FPS * 0.35) / (FPS * 0.3)))
        a = int(255 * ef)
        x = (W - w) // 2
        y = 100 + i * 120
        draw_rounded_rect(draw, x, y, w, 90, radius=12,
                          fill=DARK_CARD, outline=color)
        text_center(draw, y + 10, name, font(24, True), (a, a, a))
        text_center(draw, y + 45, desc, font(16, False), GRAY)

    # Guardrails
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 490, "PRODUCTION GUARDRAILS", (a, a, a))

        steps_g = [
            ("Input\nGuardrails", 80, RED),
            ("LLM", 400, BLUE_GLOW),
            ("Output\nGuardrails", 720, GREEN),
            ("Safe\nOutput", 1040, WHITE),
        ]
        for i, (label, x, color) in enumerate(steps_g):
            draw_rounded_rect(draw, x, 540, 260, 80, radius=10,
                              fill=DARK_CARD, outline=color)
            text_center(draw, 555, label, font(22, True), WHITE)
            if i < len(steps_g) - 1:
                draw_arrow(draw, x + 260, 580, steps_g[i+1][1], 580, color)

        # Details
        draw.text((80, 660), "Input checks: prompt injection, PII, policy violations",
                  font=font(18, False), fill=GRAY)
        draw.text((80, 690), "Output checks: hallucination, format compliance, harmful content",
                  font=font(18, False), fill=GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_systemdesign(f, total):
    """Q9: System Design"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 10, 12, "SYSTEM DESIGN")

    text_center(draw, 25, "Q9: SYSTEM DESIGN — AI CHATBOT", font(40, True), BLUE_GLOW)

    # Frontend
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_rounded_rect(draw, 80, 80, 1760, 80, radius=12,
                      fill=DARK_CARD, outline=WHITE)
    draw.text((100, 95), "Frontend", font=font(22, True), fill=WHITE)
    draw.text((300, 95), "→", font=font(22, False), fill=GRAY)
    draw.text((350, 95), "Chat UI", font=font(20, False), fill=GRAY)
    draw.text((550, 95), "→", font=font(22, False), fill=GRAY)
    draw.text((600, 95), "API Gateway", font=font(20, False), fill=GRAY)
    draw.text((850, 95), "→", font=font(22, False), fill=GRAY)
    draw.text((900, 95), "Load Balancer", font=font(20, False), fill=GRAY)

    # Backend services
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        services = [
            ("Session\nManager", CYAN, "Conversation state"),
            ("RAG\nService", GREEN, "Knowledge retrieval"),
            ("Agent\nService", PURPLE, "Tool execution"),
            ("Response\nGenerator", BLUE_GLOW, "Answer production"),
        ]
        for i, (name, color, desc) in enumerate(services):
            x = 80 + i * 460
            draw_rounded_rect(draw, x, 200, 400, 110, radius=12,
                              fill=DARK_CARD, outline=color)
            draw.text((x + 20, 215), name, font=font(24, True), fill=(a, a, a))
            draw.text((x + 20, 270), desc, font=font(14, False), fill=GRAY)
            draw_arrow(draw, x + 200, 160, x + 200, 200, color)

    # Data layer
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        data = [
            ("Vector DB", GREEN, "Embeddings"),
            ("Conversation\nStore", CYAN, "Chat history"),
            ("Analytics", AMBER, "Metrics"),
            ("Cache", PURPLE, "Frequent queries"),
        ]
        for i, (name, color, desc) in enumerate(data):
            x = 120 + i * 440
            draw_rounded_rect(draw, x, 380, 360, 90, radius=10,
                              fill=DARK_CARD, outline=color)
            draw.text((x + 20, 395), name, font=font(20, True), fill=(a, a, a))
            draw.text((x + 20, 435), desc, font=font(14, False), fill=GRAY)

    # Design decisions
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 520, "KEY DESIGN DECISIONS", (a, a, a))
        decisions = [
            ("Streaming responses", "Better UX, perceived speed"),
            ("Query caching", "Reduce latency & cost"),
            ("Human fallback", "Low confidence → human agent"),
            ("A/B testing", "Compare models & prompts"),
            ("Monitoring", "Hallucination rate, latency, satisfaction"),
        ]
        for i, (title, desc) in enumerate(decisions):
            y = 570 + i * 48
            draw.text((150, y), f"→ {title}", font=font(20, True), fill=(a, a, a))
            draw.text((550, y), desc, font=font(18, False), fill=GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_alignment(f, total):
    """Q10: Alignment & Safety"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 11, 12, "ALIGNMENT")

    text_center(draw, 30, "Q10: ALIGNMENT & SAFETY", font(42, True), BLUE_GLOW)

    # Three technique cards
    techniques = [
        ("RLHF", "Reinforcement Learning\nfrom Human Feedback",
         "Train reward model on\nhuman preferences,\nthen optimize LLM", GREEN),
        ("Constitutional AI", "Principles guide\nmodel behavior",
         "Model self-critiques\nand revises outputs\nbased on constitution", CYAN),
        ("Red Teaming", "Adversarial testing",
         "Prompt injection,\njailbreak attempts,\nedge case discovery", RED),
    ]

    for i, (name, desc, detail, color) in enumerate(techniques):
        x = 60 + i * 610
        ef = min(1.0, max(0, (f - i * FPS * 0.35) / (FPS * 0.3)))
        a = int(255 * ef)
        c = (int(color[0] * a / 255), int(color[1] * a / 255), int(color[2] * a / 255))

        draw_rounded_rect(draw, x, 100, 560, 300, radius=14,
                          fill=DARK_CARD, outline=c, glow=True)
        draw.text((x + 30, 120), name, font=font(30, True), fill=(a, a, a))
        draw.line([(x + 30, 165), (x + 530, 165)], fill=c)
        draw.text((x + 30, 180), desc, font=font(18, False), fill=GRAY)
        draw.text((x + 30, 260), detail, font=font(16, False), fill=GRAY)

    # Pipeline
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        section_title(draw, 440, "ALIGNMENT PIPELINE", (a, a, a))

        steps = ["Base\nModel", "RLHF\nTraining", "Constitutional\nRefinement", "Red Team\nTesting", "Deploy\nw/ Guardrails"]
        for i, step in enumerate(steps):
            x = 60 + i * 360
            draw_rounded_rect(draw, x, 490, 300, 90, radius=10,
                              fill=DARK_CARD, outline=BLUE_GLOW)
            text_center(draw, 500, step, font(18, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 300, 535, x + 360, 535, BLUE_GLOW)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_conclusion(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)
    add_scene_number(draw, 12, 12, "CONCLUSION")

    pulse = 1.0 + 0.015 * math.sin(f * 0.08)
    text_center(draw, 100, "10 QUESTIONS", font(int(64 * pulse), True), BLUE_GLOW)
    text_center(draw, 190, "90% of GenAI Interviews", font(36, False), WHITE)

    topics = ["Transformers", "RAG", "Fine-Tuning", "Agents", "Evaluation",
              "Prompts", "System Design", "Safety"]
    colors = [BLUE, GREEN, PURPLE, AMBER, CYAN, PINK, BLUE_GLOW, RED]
    for i, (t, c) in enumerate(zip(topics, colors)):
        x = 120 + (i % 4) * 440
        y = 300 + (i // 4) * 80
        ef = min(1.0, max(0, (f - i * FPS * 0.08) / (FPS * 0.12)))
        a = int(255 * ef)
        draw_rounded_rect(draw, x, y, 400, 60, radius=10,
                          fill=DARK_CARD, outline=(int(c[0]*a/255), int(c[1]*a/255), int(c[2]*a/255)))
        draw.text((x + 20, y + 15), f"✓ {t}", font=font(24, True), fill=(a, a, a))

    # Key takeaway
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_rounded_rect(draw, 200, 500, 1520, 150, radius=16,
                          fill=DARK_CARD, outline=GREEN, glow=True)
        text_center(draw, 520, "KEY INSIGHT", font(30, True), GREEN)
        text_center(draw, 570, "Don't memorize definitions — understand the architecture.",
                    font(26, False), (a, a, a))
        text_center(draw, 615, "Draw the diagrams. Explain the flow. Show you've built things.",
                    font(22, False), GRAY)

    # CTA
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 720, "Subscribe for: Multi-Agent Systems & Production Deployment",
                    font(24, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


# Section keywords
GENAI_KEYWORDS = [
    "HOOK", "TRANSFORMER", "BASE MODEL", "RAG PIPELINE",
    "RAG VS", "LORA", "AI AGENT", "PROMPT", "EVALUATION",
    "SYSTEM DESIGN", "ALIGNMENT", "CONCLUSION"
]


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    audio_path = out_dir / "narration_neural_genai.mp3"
    output_path = out_dir / "final_video_genai_hq.mp4"
    script_path = out_dir / "stage6_script_genai.md"

    print("=" * 60)
    print("VIDEO RENDER HQ - GenAI Interview (1080p)")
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

    print(f"Sections: {len(sections)}, words: {words_total}")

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
    print(f"FPS: {FPS} | Scenes: {len(scene_list)} | Resolution: {W}x{H}")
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
    temp = str(out_dir / "temp_genai_hq.mp4")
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
