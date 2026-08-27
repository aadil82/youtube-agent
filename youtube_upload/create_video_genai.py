#!/usr/bin/env python3
"""
Video renderer for GenAI Interview Questions.
Features animated architecture diagrams for each concept.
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
from compute_chapter_timings import mp3_duration

W, H = 1280, 720
FPS = 15
TRANSITION_FRAMES = int(FPS * 0.4)
BATCH_SIZE = FPS * 30

# Colors
BG = (15, 23, 42)       # dark navy
BLUE = (59, 130, 246)    # primary blue
GREEN = (16, 185, 129)   # emerald
AMBER = (245, 158, 11)   # amber
RED = (239, 68, 68)      # red
WHITE = (248, 250, 252)  # white
GRAY = (148, 163, 184)   # muted
DARK_CARD = (30, 41, 59) # card background
CYAN = (6, 182, 212)     # cyan
PURPLE = (168, 85, 247)  # purple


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
    for y in range(0, H, 8):
        draw.line([(0, y), (W, y)], fill=(20, 30, 50), width=1)


def add_progress(draw, progress):
    draw.rectangle([(0, H-3), (int(W*progress), H)], fill=BLUE)


def img_to_arr(img):
    return np.array(img)


def text_center(draw, y, text, f, fill):
    bb = draw.textbbox((0, 0), text, font=f)
    x = (W - (bb[2] - bb[0])) // 2
    draw.text((x, y), text, font=f, fill=fill)


def draw_box(draw, x, y, w, h, fill=DARK_CARD, outline=BLUE, text="", tfont=None, tfill=WHITE):
    draw.rectangle([(x, y), (x+w, y+h)], fill=fill, outline=outline, width=2)
    if text and tfont:
        bb = draw.textbbox((0, 0), text, font=tfont)
        tx = x + (w - (bb[2]-bb[0])) // 2
        ty = y + (h - (bb[3]-bb[1])) // 2
        draw.text((tx, ty), text, font=tfont, fill=tfill)


def draw_arrow(draw, x1, y1, x2, y2, color=BLUE, width=2):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=width)
    # arrowhead
    angle = math.atan2(y2-y1, x2-x1)
    ax = x2 - 10*math.cos(angle-0.4)
    ay = y2 - 10*math.sin(angle-0.4)
    bx = x2 - 10*math.cos(angle+0.4)
    by = y2 - 10*math.sin(angle+0.4)
    draw.polygon([(x2, y2), (int(ax), int(ay)), (int(bx), int(by))], fill=color)


# ========== SCENES ==========

def scene_hook(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    # Title
    text_center(draw, 80, "TOP 10 GenAI INTERVIEW QUESTIONS", font(42, True), WHITE)

    # Pain point stat
    pulse = 1.0 + 0.03 * math.sin(f * 0.1)
    text_center(draw, 180, f"{int(90)}%", font(int(72*pulse), True), BLUE)
    text_center(draw, 280, "of questions come from 8 topics", font(28, False), GRAY)

    # Topic icons
    topics = ["Transformers", "RAG", "Fine-Tuning", "Agents", "Evaluation",
              "Prompts", "System Design", "Safety"]
    icons = ["⚙", "🔍", "🔧", "🤖", "📊", "💡", "🏗", "🛡"]

    for i, (topic, icon) in enumerate(zip(topics, icons)):
        row = i // 4
        col = i % 4
        x = 120 + col * 280
        y = 380 + row * 100
        ef = min(1.0, max(0, (f - i * FPS * 0.1) / (FPS * 0.2)))
        a = int(255 * ef)
        draw.rectangle([(x, y), (x+250, y+80)], fill=DARK_CARD, outline=(int(a*.3), int(a*.5), int(a*.7)))
        draw.text((x+15, y+20), topic, font=font(22, True), fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_transformer(f, total):
    """Q1: Transformer Architecture diagram"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 30, "Q1: TRANSFORMER ARCHITECTURE", font(36, True), BLUE)

    # Diagram boxes with animated build
    boxes = [
        ("Input Tokens", 100, BLUE),
        ("Token Embed + Position", 200, CYAN),
        ("Multi-Head Self-Attention", 300, GREEN),
        ("Add & Norm", 400, GRAY),
        ("Feed-Forward Network", 500, PURPLE),
        ("Add & Norm", 600, GRAY),
        ("Output Logits", 680, AMBER),
    ]

    visible = min(len(boxes), int(f / (FPS * 0.4)) + 1)
    for i in range(visible):
        label, y_pos, color = boxes[i]
        bw = 400
        bx = (W - bw) // 2
        fade = min(1.0, max(0, (f - i * FPS * 0.4) / (FPS * 0.2)))
        a = int(255 * fade)

        draw_box(draw, bx, y_pos, bw, 55, DARK_CARD, color, label, font(22, True), (a, a, a))

        # Arrow to next
        if i < visible - 1 and fade > 0.5:
            next_y = boxes[i+1][1]
            draw_arrow(draw, W//2, y_pos + 55, W//2, next_y, color)

    # QKV detail on right side
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw.text((750, 100), "Self-Attention:", font=font(24, True), fill=(a, a, a))
        draw.text((750, 140), "Q = X * Wq", font=font(22, False), fill=GREEN)
        draw.text((750, 170), "K = X * Wk", font=font(22, False), fill=CYAN)
        draw.text((750, 200), "V = X * Wv", font=font(22, False), fill=AMBER)
        draw.text((750, 250), "Attn = softmax(QK^T/", font=font(20, False), fill=WHITE)
        draw.text((750, 275), "       sqrt(d_k)) * V", font=font(20, False), fill=WHITE)

    if f > FPS * 4.0:
        fade = min(1.0, (f - FPS * 4.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw.text((750, 350), "Decoder-Only:", font=font(22, True), fill=(a, a, a))
        draw.text((750, 380), "GPT, Claude, LLaMA", font=font(20, False), fill=GRAY)
        draw.text((750, 410), "Causal masking:", font=font(20, False), fill=GRAY)
        draw.text((750, 435), "Can't see future tokens", font=font(20, False), fill=GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_base_vs_tuned(f, total):
    """Q2: Base Model vs Instruction-Tuned"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 30, "Q2: BASE MODEL vs INSTRUCTION-TUNED", font(34, True), BLUE)

    # Left: Base Model
    fade_l = min(1.0, f / (FPS * 0.4))
    a = int(255 * fade_l)
    draw_box(draw, 40, 100, 560, 280, DARK_CARD, GRAY, "", None)
    draw.text((60, 115), "Base Model", font=font(30, True), fill=(a, a, a))
    draw.text((60, 160), "Trained on: Next-token prediction", font=font(20, False), fill=GRAY)
    draw.text((60, 190), "Can complete text", font=font(20, False), fill=GREEN)
    draw.text((60, 220), "Won't follow instructions", font=font(20, False), fill=RED)
    draw.text((60, 260), "Examples:", font=font(20, True), fill=WHITE)
    draw.text((60, 290), "LLaMA, Mistral, Qwen base", font=font(18, False), fill=CYAN)
    draw.text((60, 320), "Good for: classification,", font=font(18, False), fill=GRAY)
    draw.text((60, 345), "continued pre-training", font=font(18, False), fill=GRAY)

    # Right: Instruction-Tuned
    if f > FPS * 0.5:
        fade_r = min(1.0, (f - FPS * 0.5) / (FPS * 0.4))
        a = int(255 * fade_r)
        draw_box(draw, 660, 100, 580, 280, DARK_CARD, GREEN, "", None)
        draw.text((680, 115), "Instruction-Tuned", font=font(30, True), fill=(a, a, a))
        draw.text((680, 160), "Base + SFT + RLHF/DPO", font=font(20, False), fill=GRAY)
        draw.text((680, 190), "Follows instructions", font=font(20, False), fill=GREEN)
        draw.text((680, 220), "Understands intent", font=font(20, False), fill=GREEN)
        draw.text((680, 260), "Examples:", font=font(20, True), fill=WHITE)
        draw.text((680, 290), "GPT-4, Claude, Gemini", font=font(18, False), fill=CYAN)
        draw.text((680, 320), "Good for: chat, tasks,", font=font(18, False), fill=GRAY)
        draw.text((680, 345), "reasoning, agents", font=font(18, False), fill=GRAY)

    # Pipeline diagram at bottom
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 420, "TRAINING PIPELINE", font(26, True), (a, a, a))

        steps = ["Base\nModel", "SFT\n(Instructions)", "RLHF\n(Human Feedback)", "Instruction\nTuned"]
        for i, step in enumerate(steps):
            x = 80 + i * 300
            draw_box(draw, x, 470, 220, 90, DARK_CARD, BLUE, step, font(16, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 220, 515, x + 300, 515, BLUE)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_rag(f, total):
    """Q3: RAG Pipeline"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 20, "Q3: RAG PIPELINE", font(36, True), BLUE)
    text_center(draw, 60, "Retrieval-Augmented Generation", font(22, False), GRAY)

    # Pipeline steps - build progressively
    steps = [
        ("Documents\n(PDFs, DBs, Web)", 50, 180, GRAY),
        ("Chunking\n(Fixed/Semantic)", 50, 310, CYAN),
        ("Embedding\n(text-embedding-3)", 50, 440, GREEN),
        ("Vector DB\n(Pinecone/Milvus)", 50, 570, PURPLE),
    ]

    # Build left column
    visible_left = min(len(steps), int(f / (FPS * 0.5)) + 1)
    for i in range(visible_left):
        label, x, y, color = steps[i]
        fade = min(1.0, max(0, (f - i * FPS * 0.5) / (FPS * 0.3)))
        a = int(255 * fade)
        draw_box(draw, x, y, 280, 80, DARK_CARD, color, label, font(18, True), (a, a, a))
        if i < visible_left - 1 and fade > 0.5:
            draw_arrow(draw, x + 140, y + 80, x + 140, steps[i+1][2], color)

    # Right side: Query flow
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 500, 180, 280, 70, DARK_CARD, AMBER, "User Query", font(22, True), (a, a, a))
        draw_arrow(draw, 640, 250, 640, 300, AMBER)
        draw_box(draw, 500, 300, 280, 70, DARK_CARD, AMBER, "Query Embedding", font(20, True), (a, a, a))
        draw_arrow(draw, 500, 335, 380, 335, AMBER)  # to Vector DB

    # Retrieval + Rerank + Generate
    if f > FPS * 3.5:
        fade = min(1.0, (f - FPS * 3.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 500, 400, 280, 70, DARK_CARD, GREEN, "Retriever", font(22, True), (a, a, a))
        draw_arrow(draw, 640, 470, 640, 510, GREEN)
        draw_box(draw, 500, 510, 280, 70, DARK_CARD, CYAN, "Reranker", font(22, True), (a, a, a))

    if f > FPS * 4.5:
        fade = min(1.0, (f - FPS * 4.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 850, 400, 350, 80, DARK_CARD, BLUE, "LLM + Context", font(24, True), (a, a, a))
        draw_arrow(draw, 780, 545, 850, 440, BLUE)
        draw_arrow(draw, 1025, 480, 1025, 530, BLUE)
        draw_box(draw, 880, 530, 290, 70, DARK_CARD, GREEN, "Grounded Answer", font(22, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_rag_vs_finetune(f, total):
    """Q4: RAG vs Fine-Tuning decision"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 30, "Q4: RAG vs FINE-TUNING", font(36, True), BLUE)

    # Decision tree
    # Top node
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_box(draw, 380, 90, 520, 60, DARK_CARD, WHITE, "What needs to change?", font(24, True), (a, a, a))

    # Left branch: Knowledge
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_arrow(draw, 500, 150, 280, 220, CYAN)
        draw_box(draw, 80, 220, 400, 60, DARK_CARD, CYAN, "Knowledge (facts, data)", font(22, True), (a, a, a))

        # RAG
        draw_arrow(draw, 280, 280, 280, 340, GREEN)
        draw_box(draw, 100, 340, 360, 200, DARK_CARD, GREEN, "", None)
        draw.text((120, 355), "Use RAG", font=font(28, True), fill=GREEN)
        rag_items = ["Knowledge changes frequently", "Need auditability", "Large structured data",
                     "Reduce hallucination", "Updatable sources"]
        for i, item in enumerate(rag_items):
            draw.text((120, 400 + i * 28), f"+ {item}", font=font(16, False), fill=GRAY)

    # Right branch: Behavior
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_arrow(draw, 780, 150, 1000, 220, AMBER)
        draw_box(draw, 800, 220, 400, 60, DARK_CARD, AMBER, "Behavior (style, reasoning)", font(22, True), (a, a, a))

        # Fine-tuning
        draw_arrow(draw, 1000, 280, 1000, 340, PURPLE)
        draw_box(draw, 820, 340, 360, 200, DARK_CARD, PURPLE, "", None)
        draw.text((840, 355), "Use Fine-Tuning", font=font(28, True), fill=PURPLE)
        ft_items = ["Change output format", "Domain-specific reasoning", "Style consistency",
                    "Lower latency needed", "Behavior constraints"]
        for i, item in enumerate(ft_items):
            draw.text((840, 400 + i * 28), f"+ {item}", font=font(16, False), fill=GRAY)

    # Best practice
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 280, 580, 720, 80, DARK_CARD, BLUE, "", None)
        text_center(draw, 595, "Best Practice: Use BOTH — Fine-tune for style + RAG for knowledge",
                    font(20, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_lora(f, total):
    """Q5: LoRA Architecture"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 30, "Q5: LoRA — Low-Rank Adaptation", font(36, True), BLUE)

    # Main diagram
    # Input
    draw_box(draw, 50, 200, 150, 60, DARK_CARD, WHITE, "Input x", font(22, True), WHITE)

    # Frozen W (large box)
    fade = min(1.0, f / (FPS * 0.4))
    a = int(255 * fade)
    draw_box(draw, 280, 140, 400, 180, DARK_CARD, GRAY, "", None)
    draw.text((300, 155), "Frozen Base Model", font=font(24, True), fill=(a, a, a))
    draw.text((300, 195), "W: d × d matrix", font=font(20, False), fill=GRAY)
    draw.text((300, 225), "NOT trained", font=font(20, False), fill=RED)

    # LoRA adapters (highlighted)
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 300, 380, 180, 70, DARK_CARD, GREEN, "", None)
        draw.text((310, 390), "A: d × r", font=font(22, True), fill=GREEN)
        draw.text((310, 418), "trainable", font=font(16, False), fill=GREEN)

        draw_box(draw, 520, 380, 180, 70, DARK_CARD, GREEN, "", None)
        draw.text((530, 390), "B: r × d", font=font(22, True), fill=GREEN)
        draw.text((530, 418), "trainable", font=font(16, False), fill=GREEN)

        # r value
        draw.text((420, 460), "r = 8, 16, or 64", font=font(18, False), fill=AMBER)
        draw.text((340, 485), "< 1% of total params", font=font(18, True), fill=GREEN)

    # Arrows
    draw_arrow(draw, 200, 230, 280, 230, WHITE)
    draw_arrow(draw, 680, 230, 780, 230, WHITE)

    # Output
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 780, 170, 350, 120, DARK_CARD, BLUE, "", None)
        draw.text((800, 185), "Output = Wx + BAx", font=font(22, True), fill=(a, a, a))
        draw.text((800, 220), "Same performance as", font=font(18, False), fill=GRAY)
        draw.text((800, 245), "full fine-tuning", font=font(18, False), fill=GRAY)

    # QLoRA note
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 80, 560, 1120, 100, DARK_CARD, CYAN, "", None)
        draw.text((100, 575), "QLoRA:", font=font(22, True), fill=CYAN)
        draw.text((100, 610), "Quantize base to 4-bit + LoRA adapters = fine-tune 65B model on single 48GB GPU",
                  font=font(18, False), fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_agents(f, total):
    """Q6: AI Agent Loop"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 20, "Q6: AI AGENT ARCHITECTURE", font(36, True), BLUE)

    # Central LLM
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_box(draw, 480, 120, 320, 80, DARK_CARD, BLUE, "LLM (Reasoning Engine)", font(22, True), (a, a, a))

    # User input
    draw_box(draw, 80, 120, 280, 80, DARK_CARD, WHITE, "User Input", font(22, True), WHITE)
    draw_arrow(draw, 360, 160, 480, 160, WHITE)

    # Decision
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 520, 260, 240, 60, DARK_CARD, AMBER, "Use Tool?", font(22, True), (a, a, a))
        draw_arrow(draw, 640, 200, 640, 260, AMBER)

    # Tools
    if f > FPS * 1.0:
        fade = min(1.0, (f - FPS * 1.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 850, 250, 280, 80, DARK_CARD, GREEN, "Execute Tool", font(22, True), (a, a, a))
        draw_arrow(draw, 760, 290, 850, 290, GREEN)
        draw.text((870, 340), "Search, Code, API", font=font(18, False), fill=GRAY)

        # Loop back
        draw_arrow(draw, 990, 330, 990, 200, GREEN)
        draw_arrow(draw, 990, 200, 800, 160, GREEN)

    # Observe
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 850, 400, 280, 70, DARK_CARD, CYAN, "Observe Result", font(22, True), (a, a, a))

    # Response
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 480, 400, 240, 70, DARK_CARD, GREEN, "Generate Answer", font(20, True), (a, a, a))
        draw_box(draw, 480, 520, 240, 70, DARK_CARD, WHITE, "Response → User", font(20, True), (a, a, a))
        draw_arrow(draw, 600, 470, 600, 520, WHITE)

    # ReAct label
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 620, "ReAct: Reasoning + Acting loop", font(26, True), (a, a, a))

    # Multi-agent preview
    if f > FPS * 3.5:
        fade = min(1.0, (f - FPS * 3.5) / (FPS * 0.3))
        a = int(255 * fade)
        agents = ["Researcher", "Coder", "Reviewer"]
        for i, ag in enumerate(agents):
            x = 200 + i * 300
            draw_box(draw, x, 660, 200, 50, DARK_CARD, PURPLE, ag, font(18, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_prompts(f, total):
    """Q7: Prompt Engineering Techniques"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 30, "Q7: PROMPT ENGINEERING TECHNIQUES", font(34, True), BLUE)

    techniques = [
        ("Chain-of-Thought", "Show reasoning step by step", "+20-40% accuracy", GREEN),
        ("Few-Shot Learning", "2-5 examples in prompt", "Reliable format", CYAN),
        ("System Prompts", "Set behavior at start", "Persistent context", AMBER),
        ("Structured Output", "JSON schemas / function calling", "Zero parse errors", PURPLE),
        ("Prompt Chaining", "Pipeline of simpler prompts", "More reliable", BLUE),
    ]

    for i, (name, desc, benefit, color) in enumerate(techniques):
        y = 100 + i * 115
        ef = min(1.0, max(0, (f - i * FPS * 0.25) / (FPS * 0.25)))
        a = int(255 * ef)

        if ef > 0.1:
            # Number
            draw.ellipse([(60, y), (110, y + 50)], fill=color)
            draw.text((75, y + 8), str(i + 1), font=font(26, True), fill=BG)

            # Name
            draw.text((130, y + 2), name, font=font(26, True), fill=(a, a, a))
            draw.text((130, y + 35), desc, font=font(18, False), fill=GRAY)

            # Benefit badge
            draw_box(draw, 900, y + 5, 300, 40, DARK_CARD, color, benefit, font(16, True), color)

    # Pipeline diagram
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 670, "Prompt Chain: Extract → Process → Validate → Output",
                    font(22, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_evaluation(f, total):
    """Q8: Evaluation and Guardrails"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 20, "Q8: EVALUATION & GUARDRAILS", font(36, True), BLUE)

    # 3-layer pyramid
    layers = [
        ("Human Evaluation", "Gold standard, doesn't scale", 200, 500, RED),
        ("LLM-as-Judge", "Scales better, calibrate with human", 300, 400, AMBER),
        ("Automated Metrics", "BLEU, ROUGE, task metrics — fast but shallow", 400, 300, GREEN),
    ]

    for i, (name, desc, y, w, color) in enumerate(layers):
        ef = min(1.0, max(0, (f - i * FPS * 0.4) / (FPS * 0.3)))
        a = int(255 * ef)
        x = (W - w) // 2
        draw_box(draw, x, y, w, 80, DARK_CARD, color, "", None)
        text_center(draw, y + 10, name, font(22, True), (a, a, a))
        text_center(draw, y + 45, desc, font(14, False), GRAY)

    # Guardrails diagram
    if f > FPS * 2.5:
        fade = min(1.0, (f - FPS * 2.5) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 330, "PRODUCTION GUARDRAILS", font(24, True), (a, a, a))

        steps_g = [
            ("Input\nGuardrails", 80, RED),
            ("LLM", 300, BLUE),
            ("Output\nGuardrails", 520, GREEN),
            ("Safe\nOutput", 740, WHITE),
        ]
        for i, (label, x, color) in enumerate(steps_g):
            draw_box(draw, x, 380, 180, 70, DARK_CARD, color, label, font(18, True), WHITE)
            if i < len(steps_g) - 1:
                draw_arrow(draw, x + 180, 415, steps_g[i+1][1], 415, color)

        # Guardrail details
        draw.text((80, 480), "Input: prompt injection, PII, policy", font=font(16, False), fill=GRAY)
        draw.text((80, 505), "Output: hallucination, format, harmful", font=font(16, False), fill=GRAY)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_systemdesign(f, total):
    """Q9: System Design - Chatbot Architecture"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 15, "Q9: SYSTEM DESIGN — CHATBOT", font(34, True), BLUE)

    # Architecture layers
    # Frontend
    fade = min(1.0, f / (FPS * 0.3))
    a = int(255 * fade)
    draw_box(draw, 50, 60, 1180, 70, DARK_CARD, WHITE, "Frontend: Chat UI → API Gateway → Load Balancer",
             font(20, True), (a, a, a))

    # Backend services
    if f > FPS * 0.5:
        fade = min(1.0, (f - FPS * 0.5) / (FPS * 0.3))
        a = int(255 * fade)
        services = ["Session\nManager", "RAG\nService", "Agent\nService", "Response\nGenerator"]
        for i, svc in enumerate(services):
            x = 80 + i * 300
            draw_box(draw, x, 170, 250, 70, DARK_CARD, BLUE, svc, font(18, True), (a, a, a))

    # Data layer
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        data = [("Vector DB", GREEN), ("Conversation\nStore", CYAN), ("Analytics", AMBER)]
        for i, (name, color) in enumerate(data):
            x = 150 + i * 350
            draw_box(draw, x, 310, 280, 70, DARK_CARD, color, name, font(18, True), (a, a, a))

    # Flow arrows
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        # Down arrows from services to data
        for i in range(4):
            x = 80 + i * 300 + 125
            draw_arrow(draw, x, 240, x, 310, BLUE)

    # Design decisions
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        decisions = [
            "Streaming responses for UX",
            "Cache frequent queries",
            "Fallback to human agent",
            "A/B test models & prompts",
            "Monitor hallucination rate",
        ]
        for i, d in enumerate(decisions):
            y = 420 + i * 30
            draw.text((100, y), f"→ {d}", font=font(18, False), fill=(a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_alignment(f, total):
    """Q10: Alignment and Safety"""
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    text_center(draw, 30, "Q10: ALIGNMENT & SAFETY", font(36, True), BLUE)

    # Three techniques as cards
    techniques = [
        ("RLHF", "Reinforcement Learning\nfrom Human Feedback",
         "Train reward model on\nhuman preferences", GREEN),
        ("Constitutional AI", "Principles guide\nmodel behavior",
         "Model self-critiques\nand revises outputs", CYAN),
        ("Red Teaming", "Adversarial testing",
         "Prompt injection,\njailbreak, edge cases", RED),
    ]

    for i, (name, desc, detail, color) in enumerate(techniques):
        x = 60 + i * 410
        ef = min(1.0, max(0, (f - i * FPS * 0.4) / (FPS * 0.3)))
        a = int(255 * ef)

        draw_box(draw, x, 100, 380, 250, DARK_CARD, color, "", None)
        draw.text((x + 20, 115), name, font=font(28, True), fill=(a, a, a))
        draw.text((x + 20, 160), desc, font=font(18, False), fill=GRAY)
        draw.text((x + 20, 220), detail, font=font(16, False), fill=GRAY)

    # Pipeline
    if f > FPS * 2.0:
        fade = min(1.0, (f - FPS * 2.0) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 400, "ALIGNMENT PIPELINE", font(24, True), (a, a, a))

        steps = ["Base\nModel", "RLHF\nTraining", "Constitutional\nRefinement", "Red Team\nTesting", "Deploy with\nGuardrails"]
        for i, step in enumerate(steps):
            x = 40 + i * 250
            draw_box(draw, x, 450, 210, 80, DARK_CARD, BLUE, step, font(14, True), WHITE)
            if i < len(steps) - 1:
                draw_arrow(draw, x + 210, 490, x + 250, 490, BLUE)

    add_progress(draw, f / total)
    return img_to_arr(img)


def scene_conclusion(f, total):
    img = new_frame()
    draw = ImageDraw.Draw(img)
    add_grid(draw)

    # Summary
    pulse = 1.0 + 0.02 * math.sin(f * 0.08)
    text_center(draw, 80, "10 QUESTIONS", font(int(56*pulse), True), BLUE)
    text_center(draw, 160, "90% of GenAI Interviews", font(32, False), WHITE)

    topics = ["Transformers", "RAG", "Fine-Tuning", "Agents", "Evaluation",
              "System Design", "Safety"]
    for i, t in enumerate(topics):
        x = 80 + (i % 4) * 300
        y = 260 + (i // 4) * 70
        ef = min(1.0, max(0, (f - i * FPS * 0.1) / (FPS * 0.15)))
        a = int(255 * ef)
        draw.text((x, y), f"✓ {t}", font=font(22, True), fill=(a, a, a))

    # Key takeaway
    if f > FPS * 1.5:
        fade = min(1.0, (f - FPS * 1.5) / (FPS * 0.3))
        a = int(255 * fade)
        draw_box(draw, 140, 430, 1000, 120, DARK_CARD, GREEN, "", None)
        text_center(draw, 445, "KEY INSIGHT", font(28, True), GREEN)
        text_center(draw, 490, "Don't memorize definitions — understand the architecture.",
                    font(24, False), (a, a, a))
        text_center(draw, 525, "Draw the diagrams. Explain the flow.",
                    font(22, False), GRAY)

    # CTA
    if f > FPS * 3.0:
        fade = min(1.0, (f - FPS * 3.0) / (FPS * 0.3))
        a = int(255 * fade)
        text_center(draw, 610, "Subscribe for more: Multi-Agent Systems & Production Deployment",
                    font(20, True), (a, a, a))

    add_progress(draw, f / total)
    return img_to_arr(img)


# Section keywords for v4 script
GENAI_KEYWORDS = [
    "HOOK", "TRANSFORMER", "BASE MODEL", "RAG PIPELINE",
    "RAG VS", "LORA", "AI AGENT", "PROMPT", "EVALUATION",
    "SYSTEM DESIGN", "ALIGNMENT", "CONCLUSION"
]


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    audio_path = out_dir / "narration_neural_genai.mp3"
    output_path = out_dir / "final_video_genai.mp4"
    script_path = out_dir / "stage6_script_genai.md"

    print("=" * 60)
    print("VIDEO RENDER - GenAI Interview Questions")
    print("=" * 60)

    total_sec = mp3_duration(audio_path)
    print(f"Audio: {audio_path.name}")
    print(f"Exact duration: {int(total_sec // 60)}:{int(round(total_sec % 60)):02d}")

    # Parse script sections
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
        clean = re.sub(r'\*\*([^*]+)\*\*', r'\1', s).replace("*", "").replace("`", "").replace(">", "")
        if clean and len(clean) > 2:
            sections[-1] = (sections[-1][0], sections[-1][1] + len(clean.split()))

    words_total = sum(w for _, w in sections)
    starts = [0.0]
    acc = 0.0
    for _, w in sections[:-1]:
        acc += w
        starts.append(total_sec * acc / words_total)

    print(f"Sections: {len(sections)}, total words: {words_total}")

    # Scene functions map to sections
    scene_funcs = [
        scene_hook, scene_transformer, scene_base_vs_tuned, scene_rag,
        scene_rag_vs_finetune, scene_lora, scene_agents, scene_prompts,
        scene_evaluation, scene_systemdesign, scene_alignment, scene_conclusion
    ]

    # Match sections to scenes
    scenes = []
    for i in range(len(sections)):
        sp = starts[i]
        ep = starts[i + 1] if i + 1 < len(starts) else total_sec
        func = scene_funcs[i] if i < len(scene_funcs) else scene_conclusion
        scenes.append((sp, ep, func))

    scene_list = []
    for sp, ep, gen in scenes:
        nf = max(1, int((ep - sp) * FPS))
        scene_list.append((nf, gen))

    names = [s[0][:15] for s in sections]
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
    temp = str(out_dir / "temp_genai.mp4")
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
