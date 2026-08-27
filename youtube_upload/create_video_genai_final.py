#!/usr/bin/env python3
"""
Final GenAI Interview video - 1080p, large readable text, clean layouts.
All text is big enough to read on mobile. No content cutoff.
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

W, H = 1920, 1080
FPS = 10
TRANSITION_FRAMES = int(FPS * 0.5)
BATCH_SIZE = FPS * 30

# Colors
BG = (12, 17, 32)
CARD = (22, 30, 50)
WHITE = (248, 250, 252)
GRAY = (150, 165, 185)
BLUE = (59, 130, 246)
GREEN = (16, 185, 129)
CYAN = (6, 182, 212)
AMBER = (245, 158, 11)
RED = (239, 68, 68)
PURPLE = (168, 85, 247)
PINK = (236, 72, 153)


def F(size, bold=False):
    """Get font - all sizes are LARGE for 1080p."""
    paths = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def new_frame():
    return Image.new("RGB", (W, H), BG)


def img_to_arr(img):
    return np.array(img)


def progress(draw, pct):
    w = int(W * pct)
    draw.rectangle([(0, H-4), (w, H)], fill=BLUE)


def t(draw, x, y, text, f, fill):
    """Draw text with shadow."""
    draw.text((x+2, y+2), text, font=f, fill=(0, 0, 0))
    draw.text((x, y), text, font=f, fill=fill)


def tc(draw, y, text, f, fill):
    """Centered text with shadow."""
    bb = draw.textbbox((0, 0), text, font=f)
    x = (W - (bb[2] - bb[0])) // 2
    t(draw, x, y, text, f, fill)


def box(draw, x, y, w, h, color=BLUE):
    """Simple rounded card."""
    draw.rounded_rectangle([(x, y), (x+w, y+h)], radius=12,
                           fill=CARD, outline=color, width=2)


def arrow(draw, x1, y1, x2, y2, color=BLUE, w=3):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=w)
    a = math.atan2(y2-y1, x2-x1)
    for d in [-0.35, 0.35]:
        ax = x2 - 12*math.cos(a+d)
        ay = y2 - 12*math.sin(a+d)
        draw.line([(x2, y2), (int(ax), int(ay))], fill=color, width=w)


def nav(draw, title, num, total, color=BLUE):
    draw.rectangle([(0, 0), (W, 60)], fill=(8, 12, 24))
    draw.line([(0, 60), (W, 60)], fill=color, width=2)
    t(draw, 30, 16, f"{num}/{total}", F(22, True), GRAY)
    t(draw, 90, 14, title, F(26, True), WHITE)
    draw.ellipse([(W-50, 18), (W-28, 40)], fill=color)


# ========== SCENES ==========

def scene_hook(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "TOP 10 GenAI INTERVIEW QUESTIONS", 1, 12, BLUE)
    pulse = 1.0 + 0.02*math.sin(f*0.08)
    tc(d, 100, "TOP 10 GenAI INTERVIEW", F(int(60*pulse), True), BLUE)
    tc(d, 180, "QUESTIONS", F(int(60*pulse), True), BLUE)
    tc(d, 270, "Explained with Architecture Diagrams", F(32, False), GRAY)
    sp = 1.0 + 0.04*math.sin(f*0.12)
    tc(d, 370, "90%", F(int(120*sp), True), WHITE)
    tc(d, 520, "of questions come from 8 topics", F(36, False), GRAY)

    topics = ["Transformers","RAG","Fine-Tuning","Agents",
              "Evaluation","Prompts","System Design","Safety"]
    tcols = [BLUE,GREEN,PINK,AMBER,CYAN,PURPLE,BLUE,RED]
    for i,(tp,tc_) in enumerate(zip(topics,tcols)):
        r,c = i//4, i%4
        x, y = 150+c*420, 620+r*130
        ef = min(1.0, max(0, (f-i*FPS*0.08)/(FPS*0.2)))
        a = int(255*ef)
        box(d, x, y, 380, 100, tc_)
        t(d, x+30, y+30, tp, F(28, True), (a,a,a))
    progress(d, f/tot); return img_to_arr(img)


def scene_transformer(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q1: TRANSFORMER ARCHITECTURE", 2, 12, CYAN)

    boxes = [
        ("Input Tokens", "Tokenized text", BLUE),
        ("Token Embed + Position", "Learned embeddings + positions", CYAN),
        ("Multi-Head Self-Attention", "Q, K, V — core innovation", GREEN),
        ("Add & Layer Norm", "Residual + normalization", GRAY),
        ("Feed-Forward Network", "Two linear + GELU", PURPLE),
        ("Add & Layer Norm", "Second residual + norm", GRAY),
        ("Output → Softmax", "Next token probabilities", AMBER),
    ]
    vis = min(len(boxes), int(f/(FPS*0.35))+1)
    for i in range(vis):
        lbl, sub, c = boxes[i]
        y = 90 + i*85
        ef = min(1.0, max(0,(f-i*FPS*0.35)/(FPS*0.2)))
        a = int(255*ef)
        box(d, 80, y, 600, 70, c)
        t(d, 100, y+8, lbl, F(26, True), (a,a,a))
        t(d, 100, y+40, sub, F(18, False), GRAY)
        if i < vis-1 and ef > 0.5:
            arrow(d, 380, y+70, 380, y+85, c)

    if f > FPS*2.5:
        fade = min(1.0, (f-FPS*2.5)/(FPS*0.4))
        a = int(255*fade)
        rx = 730
        box(d, rx, 90, 600, 350, CYAN)
        t(d, rx+20, 105, "Self-Attention", F(30, True), (a,a,a))
        items = [("Q = X × Wq","What am I looking for?",GREEN),
                 ("K = X × Wk","What do I contain?",CYAN),
                 ("V = X × Wv","What info do I pass?",AMBER)]
        for i,(fm,ds,c) in enumerate(items):
            yy = 160+i*60
            t(d, rx+30, yy, fm, F(24, True), c)
            t(d, rx+300, yy+5, ds, F(18, False), GRAY)
        d.line([(rx+20,340),(rx+580,340)], fill=(50,60,80))
        t(d, rx+30, 360, "Attention(Q,K,V) =", F(22, False), WHITE)
        t(d, rx+30, 395, "softmax(QKᵀ/√dₖ) × V", F(26, True), BLUE)

    if f > FPS*5.0:
        fade = min(1.0, (f-FPS*5.0)/(FPS*0.3))
        a = int(255*fade)
        rx = 730
        box(d, rx, 480, 600, 180, BLUE)
        t(d, rx+20, 495, "Decoder-Only (GPT, Claude)", F(26, True), (a,a,a))
        for i,l in enumerate(["• Causal masking: no future tokens",
                               "• Generates left → right",
                               "• KV cache reduces computation"]):
            t(d, rx+30, 540+i*36, l, F(20, False), GRAY)

    progress(d, f/tot); return img_to_arr(img)


def scene_base_vs_tuned(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q2: BASE vs INSTRUCTION-TUNED", 3, 12, PURPLE)

    fade_l = min(1.0, f/(FPS*0.4))
    a = int(255*fade_l)
    box(d, 50, 80, 880, 480, GRAY)
    t(d, 80, 100, "Base Model", F(40, True), (a,a,a))
    d.line([(80,155),(910,155)], fill=(50,60,80))
    left = [("Training:","Next-token prediction on corpora",WHITE),
            ("Capability:","Completes text, predictions",GREEN),
            ("Limitation:","Won't follow instructions",RED),
            ("Examples:","LLaMA, Mistral, Qwen base",CYAN),
            ("Best for:","Classification, pre-training",AMBER)]
    for i,(k,v,c) in enumerate(left):
        t(d, 80, 180+i*65, k, F(24, True), c)
        t(d, 280, 180+i*65, v, F(22, False), GRAY)

    if f > FPS*0.6:
        fade_r = min(1.0, (f-FPS*0.6)/(FPS*0.4))
        a = int(255*fade_r)
        box(d, 990, 80, 880, 480, GREEN)
        t(d, 1020, 100, "Instruction-Tuned", F(40, True), (a,a,a))
        d.line([(1020,155),(1850,155)], fill=GREEN)
        right = [("Training:","Base + SFT + RLHF/DPO",WHITE),
                 ("Capability:","Follows instructions",GREEN),
                 ("Advantage:","Reliable, predictable",GREEN),
                 ("Examples:","GPT-4, Claude, Gemini",CYAN),
                 ("Best for:","Chat, agents, reasoning",AMBER)]
        for i,(k,v,c) in enumerate(right):
            t(d, 1020, 180+i*65, k, F(24, True), c)
            t(d, 1220, 180+i*65, v, F(22, False), GRAY)

    if f > FPS*0.5:
        vp = 1.0+0.1*math.sin(f*0.15)
        tc(d, 300, "VS", F(int(50*vp), True), AMBER)

    if f > FPS*2.5:
        fade = min(1.0, (f-FPS*2.5)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 600, "TRAINING PIPELINE", F(30, True), (a,a,a))
        steps = ["Base Model","SFT","RLHF","Instruction Tuned"]
        scols = [GRAY,CYAN,GREEN,BLUE]
        for i,(s,c) in enumerate(zip(steps,scols)):
            x = 180+i*430
            box(d, x, 660, 350, 90, c)
            tc(d, 675, s, F(24, True), WHITE)
            if i < len(steps)-1:
                arrow(d, x+350, 705, x+430, 705, c)

    progress(d, f/tot); return img_to_arr(img)


def scene_rag(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q3: RAG PIPELINE", 4, 12, GREEN)

    tc(d, 75, "RETRIEVAL-AUGMENTED GENERATION", F(34, True), GREEN)

    steps = [("Documents","PDFs, DBs, Web",GRAY),
             ("Chunking","Fixed / Semantic",CYAN),
             ("Embedding","text-embedding-3",GREEN),
             ("Vector DB","Pinecone, Milvus",PURPLE)]
    vis = min(len(steps), int(f/(FPS*0.4))+1)
    for i in range(vis):
        lbl,sub,c = steps[i]
        y = 140+i*115
        ef = min(1.0, max(0,(f-i*FPS*0.4)/(FPS*0.25)))
        a = int(255*ef)
        box(d, 60, y, 440, 95, c)
        t(d, 80, y+12, lbl, F(28, True), (a,a,a))
        t(d, 80, y+50, sub, F(20, False), GRAY)
        if i < vis-1 and ef > 0.5:
            arrow(d, 280, y+95, 280, y+115, c)

    if f > FPS*2.0:
        fade = min(1.0,(f-FPS*2.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 570, 140, 420, 75, AMBER)
        t(d, 590, 155, "User Query", F(28, True), (a,a,a))
        arrow(d, 780, 215, 780, 270, AMBER)
        box(d, 570, 270, 420, 75, AMBER)
        t(d, 590, 285, "Query Embedding", F(26, True), (a,a,a))
        arrow(d, 570, 307, 500, 307, AMBER)

    if f > FPS*3.0:
        fade = min(1.0,(f-FPS*3.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 570, 400, 420, 75, GREEN)
        t(d, 590, 415, "Retrieve Top-K", F(26, True), (a,a,a))
        arrow(d, 780, 475, 780, 530, GREEN)
        box(d, 570, 530, 420, 75, CYAN)
        t(d, 590, 545, "Rerank Results", F(26, True), (a,a,a))

    if f > FPS*4.0:
        fade = min(1.0,(f-FPS*4.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 1100, 200, 500, 110, BLUE)
        t(d, 1120, 215, "LLM + Context", F(30, True), (a,a,a))
        t(d, 1120, 260, "Generate grounded answer", F(20, False), GRAY)
        arrow(d, 990, 568, 1100, 260, BLUE)
        arrow(d, 1350, 310, 1350, 380, BLUE)
        box(d, 1100, 380, 500, 80, GREEN)
        t(d, 1120, 398, "✓ Grounded Response", F(28, True), (a,a,a))

    if f > FPS*5.5:
        fade = min(1.0,(f-FPS*5.5)/(FPS*0.3))
        a = int(255*fade)
        box(d, 570, 660, 1030, 60, AMBER)
        t(d, 590, 672, "💡 Hybrid Search: Dense (vector) + Sparse (BM25) = best practice",
          F(22, True), (a,a,a))

    progress(d, f/tot); return img_to_arr(img)


def scene_rag_vs_finetune(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q4: RAG vs FINE-TUNING", 5, 12, AMBER)

    fade = min(1.0,f/(FPS*0.3))
    a = int(255*fade)
    box(d, 540, 80, 840, 70, WHITE)
    tc(d, 92, "What needs to change?", F(30, True), (a,a,a))

    if f > FPS*0.5:
        fade = min(1.0,(f-FPS*0.5)/(FPS*0.3))
        a = int(255*fade)
        arrow(d, 700, 150, 340, 230, CYAN)
        box(d, 60, 230, 560, 55, CYAN)
        t(d, 80, 240, "Knowledge (facts, data)", F(26, True), (a,a,a))
        arrow(d, 340, 285, 340, 340, GREEN)
        box(d, 60, 340, 560, 300, GREEN)
        t(d, 80, 358, "✓ Use RAG", F(32, True), GREEN)
        for i,l in enumerate(["Knowledge changes frequently",
                               "Need auditability & citations",
                               "Large structured data",
                               "Reduce hallucination",
                               "Updatable sources"]):
            t(d, 80, 405+i*42, f"+ {l}", F(20, False), GRAY)

    if f > FPS*1.0:
        fade = min(1.0,(f-FPS*1.0)/(FPS*0.3))
        a = int(255*fade)
        arrow(d, 1220, 150, 1580, 230, AMBER)
        box(d, 1300, 230, 560, 55, AMBER)
        t(d, 1320, 240, "Behavior (style, reasoning)", F(26, True), (a,a,a))
        arrow(d, 1580, 285, 1580, 340, PURPLE)
        box(d, 1300, 340, 560, 300, PURPLE)
        t(d, 1320, 358, "✓ Use Fine-Tuning", F(32, True), PURPLE)
        for i,l in enumerate(["Change output format/style",
                               "Domain-specific reasoning",
                               "Behavioral consistency",
                               "Lower latency needed",
                               "Custom constraints"]):
            t(d, 1320, 405+i*42, f"+ {l}", F(20, False), GRAY)

    if f > FPS*3.0:
        fade = min(1.0,(f-FPS*3.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 300, 700, 1320, 100, BLUE)
        tc(d, 715, "💡 Best Practice: Use BOTH", F(30, True), BLUE)
        tc(d, 760, "Fine-tune for style + RAG for knowledge", F(22, False), GRAY)

    progress(d, f/tot); return img_to_arr(img)


def scene_lora(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q5: LoRA — Low-Rank Adaptation", 6, 12, PINK)

    tc(d, 80, "Fine-tune <1% of parameters", F(28, False), GRAY)

    box(d, 50, 230, 240, 80, WHITE)
    t(d, 80, 252, "Input x", F(28, True), WHITE)
    arrow(d, 290, 270, 400, 270, WHITE)

    fade = min(1.0,f/(FPS*0.3))
    a = int(255*fade)
    box(d, 400, 160, 540, 220, GRAY)
    t(d, 420, 180, "Frozen Base Model", F(30, True), (a,a,a))
    t(d, 420, 225, "W: d × d matrix", F(24, False), GRAY)
    t(d, 420, 265, "NOT trained", F(22, False), RED)
    t(d, 420, 305, "All model knowledge", F(18, False), GRAY)

    if f > FPS*0.5:
        fade = min(1.0,(f-FPS*0.5)/(FPS*0.3))
        a = int(255*fade)
        box(d, 1050, 210, 440, 120, BLUE)
        t(d, 1070, 225, "Output = Wx + BAx", F(30, True), (a,a,a))
        t(d, 1070, 270, "Same quality as full fine-tuning", F(20, False), GRAY)
        arrow(d, 940, 270, 1050, 270, BLUE)

    if f > FPS*1.0:
        fade = min(1.0,(f-FPS*1.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 420, 430, 250, 100, PINK)
        t(d, 440, 448, "A: d × r", F(30, True), WHITE)
        t(d, 440, 492, "trainable ✓", F(18, False), PINK)
        box(d, 710, 430, 250, 100, PINK)
        t(d, 730, 448, "B: r × d", F(30, True), WHITE)
        t(d, 730, 492, "trainable ✓", F(18, False), PINK)
        t(d, 470, 555, "r = 8, 16, or 64 (rank)", F(22, False), AMBER)
        t(d, 470, 595, "< 1% of total parameters", F(26, True), PINK)

    if f > FPS*3.0:
        fade = min(1.0,(f-FPS*3.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 60, 670, 1380, 70, CYAN)
        t(d, 80, 682, "QLoRA: 4-bit quantize + LoRA = fine-tune 65B on single 48GB GPU",
          F(24, True), (a,a,a))

    progress(d, f/tot); return img_to_arr(img)


def scene_agents(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q6: AI AGENT ARCHITECTURE", 7, 12, BLUE)

    tc(d, 75, "ReAct: Reasoning + Acting in a Loop", F(28, False), GRAY)

    fade = min(1.0,f/(FPS*0.3))
    a = int(255*fade)
    box(d, 700, 120, 520, 100, BLUE)
    t(d, 720, 138, "LLM — Reasoning Engine", F(30, True), (a,a,a))
    t(d, 720, 180, "Thinks, plans, decides", F(20, False), GRAY)
    box(d, 80, 120, 400, 100, WHITE)
    t(d, 100, 138, "User Input", F(30, True), WHITE)
    t(d, 100, 180, "Question or task", F(20, False), GRAY)
    arrow(d, 480, 170, 700, 170, WHITE)

    if f > FPS*0.5:
        fade = min(1.0,(f-FPS*0.5)/(FPS*0.3))
        a = int(255*fade)
        box(d, 810, 280, 300, 65, AMBER)
        t(d, 840, 292, "Use a tool?", F(26, True), (a,a,a))
        arrow(d, 960, 220, 960, 280, AMBER)

    if f > FPS*1.0:
        fade = min(1.0,(f-FPS*1.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 1350, 250, 430, 110, GREEN)
        t(d, 1370, 268, "Execute Tool", F(28, True), (a,a,a))
        t(d, 1370, 308, "Search | Code | API | DB", F(20, False), GRAY)
        arrow(d, 1110, 312, 1350, 300, GREEN)
        arrow(d, 1565, 360, 1565, 190, GREEN)
        arrow(d, 1565, 190, 1220, 170, GREEN)

    if f > FPS*1.5:
        fade = min(1.0,(f-FPS*1.5)/(FPS*0.3))
        a = int(255*fade)
        box(d, 1350, 430, 430, 85, CYAN)
        t(d, 1370, 448, "Observe Result", F(26, True), (a,a,a))

    if f > FPS*2.0:
        fade = min(1.0,(f-FPS*2.0)/(FPS*0.3))
        a = int(255*fade)
        box(d, 700, 430, 420, 85, GREEN)
        t(d, 720, 448, "Generate Answer", F(26, True), (a,a,a))
        arrow(d, 910, 345, 910, 430, GREEN)
        box(d, 700, 570, 420, 85, WHITE)
        t(d, 720, 588, "Response → User", F(26, True), (a,a,a))
        arrow(d, 910, 515, 910, 570, WHITE)

    if f > FPS*3.0:
        fade = min(1.0,(f-FPS*3.0)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 680, "MULTI-AGENT SYSTEMS", F(28, True), (a,a,a))
        agents = [("Researcher",GREEN),("Coder",BLUE),("Reviewer",PURPLE),("Orchestrator",AMBER)]
        for i,(ag,c) in enumerate(agents):
            x = 120+i*440
            box(d, x, 730, 380, 75, c)
            t(d, x+20, 748, ag, F(26, True), (a,a,a))
            if i < len(agents)-1:
                arrow(d, x+380, 767, x+440, 767, GRAY)

    progress(d, f/tot); return img_to_arr(img)


def scene_prompts(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q7: PROMPT ENGINEERING", 8, 12, GREEN)

    techs = [
        ("Chain-of-Thought","Show reasoning step by step","+20-40% accuracy",GREEN),
        ("Few-Shot Learning","2-5 examples in prompt","Reliable format",CYAN),
        ("System Prompts","Set behavior at start","Persistent context",AMBER),
        ("Structured Output","JSON schemas / function calling","Zero parse errors",PURPLE),
        ("Prompt Chaining","Pipeline of simpler prompts","More reliable",BLUE),
    ]
    for i,(nm,ds,bf,c) in enumerate(techs):
        y = 90+i*105
        ef = min(1.0,max(0,(f-i*FPS*0.2)/(FPS*0.2)))
        a = int(255*ef)
        if ef > 0.1:
            draw = ImageDraw.Draw(img)
            draw.ellipse([(70,y+8),(140,y+78)], fill=c)
            t(d, 88, y+20, str(i+1), F(32, True), WHITE)
            box(d, 160, y, 1060, 85, c)
            t(d, 190, y+10, nm, F(30, True), (a,a,a))
            t(d, 190, y+48, ds, F(20, False), GRAY)
            box(d, 1260, y+20, 360, 45, c)
            t(d, 1280, y+28, bf, F(20, True), (a,a,a))

    if f > FPS*2.0:
        fade = min(1.0,(f-FPS*2.0)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 640, "PROMPT CHAIN: Extract → Process → Validate → Output", F(24, True), (a,a,a))

    progress(d, f/tot); return img_to_arr(img)


def scene_evaluation(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q8: EVALUATION & GUARDRAILS", 9, 12, AMBER)

    layers = [
        ("Automated Metrics","BLEU, ROUGE, accuracy — fast, shallow",GREEN,600),
        ("LLM-as-Judge","Stronger model evaluates — scales well",AMBER,500),
        ("Human Evaluation","Gold standard — doesn't scale",RED,400),
    ]
    for i,(nm,ds,c,w) in enumerate(layers):
        ef = min(1.0,max(0,(f-i*FPS*0.35)/(FPS*0.3)))
        a = int(255*ef)
        x = (W-w)//2
        y = 90+i*130
        box(d, x, y, w, 100, c)
        tc(d, y+12, nm, F(28, True), (a,a,a))
        tc(d, y+55, ds, F(18, False), GRAY)

    if f > FPS*2.0:
        fade = min(1.0,(f-FPS*2.0)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 510, "PRODUCTION GUARDRAILS", F(30, True), (a,a,a))
        gs = [("Input\nGuardrails",RED),("LLM",BLUE),("Output\nGuardrails",GREEN),("Safe\nOutput",WHITE)]
        for i,(lb,c) in enumerate(gs):
            x = 100+i*450
            box(d, x, 560, 360, 90, c)
            tc(d, 575, lb, F(24, True), WHITE)
            if i < len(gs)-1:
                arrow(d, x+360, 605, x+450, 605, c)
        t(d, 100, 690, "Input: prompt injection, PII  |  Output: hallucination, format, harmful",
          F(20, False), GRAY)

    progress(d, f/tot); return img_to_arr(img)


def scene_systemdesign(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q9: SYSTEM DESIGN — AI CHATBOT", 10, 12, CYAN)

    fade = min(1.0,f/(FPS*0.3))
    a = int(255*fade)
    box(d, 60, 80, 1800, 80, WHITE)
    t(d, 80, 98, "Frontend → Chat UI → API Gateway → Load Balancer", F(24, True), (a,a,a))

    if f > FPS*0.5:
        fade = min(1.0,(f-FPS*0.5)/(FPS*0.3))
        a = int(255*fade)
        svcs = [("Session\nManager",CYAN),("RAG\nService",GREEN),
                ("Agent\nService",PURPLE),("Response\nGenerator",BLUE)]
        for i,(nm,c) in enumerate(svcs):
            x = 60+i*470
            box(d, x, 200, 430, 120, c)
            t(d, x+20, 220, nm, F(26, True), (a,a,a))
            arrow(d, x+215, 160, x+215, 200, c)

    if f > FPS*1.5:
        fade = min(1.0,(f-FPS*1.5)/(FPS*0.3))
        a = int(255*fade)
        data = [("Vector DB",GREEN),("Conv. Store",CYAN),("Analytics",AMBER),("Cache",PURPLE)]
        for i,(nm,c) in enumerate(data):
            x = 100+i*460
            box(d, x, 380, 400, 80, c)
            t(d, x+20, 400, nm, F(24, True), (a,a,a))

    if f > FPS*3.0:
        fade = min(1.0,(f-FPS*3.0)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 510, "KEY DESIGN DECISIONS", F(28, True), (a,a,a))
        for i,(ti,ds) in enumerate([
            ("Streaming responses","Better UX, perceived speed"),
            ("Query caching","Reduce latency & cost"),
            ("Human fallback","Low confidence → human agent"),
            ("A/B testing","Compare models & prompts"),
            ("Monitoring","Hallucination rate, latency, satisfaction"),
        ]):
            y = 560+i*48
            t(d, 150, y, f"→ {ti}", F(22, True), (a,a,a))
            t(d, 600, y, ds, F(20, False), GRAY)

    progress(d, f/tot); return img_to_arr(img)


def scene_alignment(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "Q10: ALIGNMENT & SAFETY", 11, 12, RED)

    techs = [
        ("RLHF","Reinforcement Learning\nfrom Human Feedback",
         "Train reward model on\nhuman preferences",GREEN),
        ("Constitutional AI","Principles guide\nmodel behavior",
         "Model self-critiques\nand revises outputs",CYAN),
        ("Red Teaming","Adversarial testing",
         "Prompt injection,\njailbreak, edge cases",RED),
    ]
    for i,(nm,ds,dt,c) in enumerate(techs):
        x = 40+i*630
        ef = min(1.0,max(0,(f-i*FPS*0.35)/(FPS*0.3)))
        a = int(255*ef)
        box(d, x, 90, 590, 330, c)
        t(d, x+25, 110, nm, F(32, True), (a,a,a))
        d.line([(x+25,155),(x+565,155)], fill=c)
        t(d, x+25, 175, ds, F(20, False), GRAY)
        t(d, x+25, 270, dt, F(18, False), GRAY)

    if f > FPS*2.0:
        fade = min(1.0,(f-FPS*2.0)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 460, "ALIGNMENT PIPELINE", F(28, True), (a,a,a))
        steps = ["Base Model","RLHF","Constitutional","Red Team","Deploy"]
        scols = [GRAY,GREEN,CYAN,RED,BLUE]
        for i,(s,c) in enumerate(zip(steps,scols)):
            x = 50+i*375
            box(d, x, 510, 320, 85, c)
            tc(d, 528, s, F(22, True), WHITE)
            if i < len(steps)-1:
                arrow(d, x+320, 552, x+375, 552, c)

    progress(d, f/tot); return img_to_arr(img)


def scene_conclusion(f, tot):
    img = new_frame(); d = ImageDraw.Draw(img)
    nav(d, "CONCLUSION", 12, 12, BLUE)

    pulse = 1.0+0.015*math.sin(f*0.08)
    tc(d, 100, "10 QUESTIONS", F(int(70*pulse), True), BLUE)
    tc(d, 200, "90% of GenAI Interviews", F(40, False), WHITE)

    topics = ["Transformers","RAG","Fine-Tuning","Agents",
              "Evaluation","Prompts","System Design","Safety"]
    tcols = [BLUE,GREEN,PINK,AMBER,CYAN,PURPLE,BLUE,RED]
    for i,(tp,c) in enumerate(zip(topics,tcols)):
        x = 80+(i%4)*460
        y = 310+(i//4)*100
        ef = min(1.0,max(0,(f-i*FPS*0.08)/(FPS*0.12)))
        a = int(255*ef)
        box(d, x, y, 420, 75, c)
        t(d, x+20, y+18, f"✓ {tp}", F(28, True), (a,a,a))

    if f > FPS*1.5:
        fade = min(1.0,(f-FPS*1.5)/(FPS*0.3))
        a = int(255*fade)
        box(d, 160, 540, 1600, 170, GREEN)
        tc(d, 560, "KEY INSIGHT", F(32, True), GREEN)
        tc(d, 610, "Don't memorize — understand the architecture.", F(30, False), (a,a,a))
        tc(d, 660, "Draw diagrams. Explain the flow. Show you've built things.", F(24, False), GRAY)

    if f > FPS*3.0:
        fade = min(1.0,(f-FPS*3.0)/(FPS*0.3))
        a = int(255*fade)
        tc(d, 770, "Subscribe for more: Multi-Agent Systems & Production Deployment",
          F(26, True), (a,a,a))

    progress(d, f/tot); return img_to_arr(img)


KEYWORDS = ["HOOK","TRANSFORMER","BASE MODEL","RAG PIPELINE","RAG VS",
            "LORA","AI AGENT","PROMPT","EVALUATION","SYSTEM DESIGN","ALIGNMENT","CONCLUSION"]


def main():
    out = Path(__file__).parent.parent / "video_output"
    audio = out / "narration_neural_genai.mp3"
    output = out / "final_video_genai_final.mp4"
    script = out / "stage6_script_genai.md"

    print("="*60)
    print("FINAL VIDEO - GenAI Interview (1920x1080)")
    print("="*60)

    total_sec = mp3_duration(audio)
    print(f"Duration: {int(total_sec//60)}:{int(round(total_sec%60)):02d}")

    import re
    lines = script.read_text(encoding="utf-8").splitlines()
    sections = []
    current = None
    in_sec = False
    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not s.startswith("## STAGE"):
            h = s[3:].strip().upper()
            if any(k in h for k in KEYWORDS):
                sections.append((s[3:].strip(), 0))
                current = sections[-1][0]
                in_sec = True
                continue
            elif in_sec:
                in_sec = False; current = None
        if not in_sec or current is None: continue
        if not s or s.startswith(("|","```","---","#")): continue
        cl = re.sub(r'\*\*([^*]+)\*\*', r'\1', s).replace("*","").replace("`","").replace(">","")
        if cl and len(cl) > 2:
            sections[-1] = (sections[-1][0], sections[-1][1]+len(cl.split()))

    wt = sum(w for _,w in sections)
    starts = [0.0]
    acc = 0.0
    for _,w in sections[:-1]:
        acc += w
        starts.append(total_sec*acc/wt)

    funcs = [scene_hook,scene_transformer,scene_base_vs_tuned,scene_rag,
             scene_rag_vs_finetune,scene_lora,scene_agents,scene_prompts,
             scene_evaluation,scene_systemdesign,scene_alignment,scene_conclusion]

    scenes = []
    for i in range(len(sections)):
        sp = starts[i]
        ep = starts[i+1] if i+1 < len(starts) else total_sec
        scenes.append((sp, ep, funcs[i] if i < len(funcs) else scene_conclusion))

    sl = [(max(1,int((ep-sp)*FPS)), g) for sp,ep,g in scenes]
    names = [s[0][:20] for s in sections]
    print(f"FPS:{FPS} Scenes:{len(sl)} {W}x{H}")
    print()

    writer = imageio.get_writer(str(output), fps=FPS, codec='libx264',
                                pixelformat='yuv420p', macro_block_size=2, quality=8)
    written = 0; batch = []
    for si,(nf,gen) in enumerate(sl):
        print(f"  Scene {si+1}: {names[si]} ({nf}f)", flush=True)
        for f in range(nf):
            batch.append(gen(f,nf)); written += 1
            if len(batch) >= BATCH_SIZE:
                for fr in batch: writer.append_data(fr)
                batch = []; print(f"    {written}", flush=True)
        if si < len(sl)-1:
            nf2,gen2 = sl[si+1]
            for tx in range(TRANSITION_FRAMES):
                p = tx/TRANSITION_FRAMES
                b = (gen(nf-1,nf)*(1-p) + gen2(0,nf2)*p).astype(np.uint8)
                writer.append_data(b); written += 1
    for fr in batch: writer.append_data(fr)
    writer.close()
    print(f"\nFrames: {written}")

    print("Muxing audio...")
    import imageio_ffmpeg, subprocess
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    tmp = str(out/"tmp_final.mp4")
    os.rename(str(output), tmp)
    r = subprocess.run([ff,'-y','-i',tmp,'-i',str(audio),
                        '-c:v','copy','-c:a','aac','-b:a','192k',str(output)],
                       capture_output=True, text=True, timeout=300)
    if r.returncode == 0:
        print("Done!"); os.remove(tmp)
    else:
        print(f"FFmpeg err: {r.stderr[-300:]}"); os.rename(tmp, str(output))

    sz = os.path.getsize(str(output))/(1024*1024)
    print(f"\n{'='*60}")
    print(f"File: {output}")
    print(f"Size: {sz:.1f} MB | {written/FPS:.1f}s | {W}x{H}")
    print("="*60)


if __name__ == "__main__":
    main()
