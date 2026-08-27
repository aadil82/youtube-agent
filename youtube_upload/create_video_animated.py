#!/usr/bin/env python3
"""
Enhanced video with animations - memory efficient (batch writing).
"""

from PIL import Image, ImageDraw, ImageFont
import imageio
import numpy as np
import os
import sys
import math
from pathlib import Path

W, H = 1280, 720
FPS = 15  # Reduced from 24 to save memory
TRANSITION_FRAMES = int(FPS * 0.4)
BATCH_SIZE = FPS * 30  # Write every 30 seconds

DARK = (15, 15, 22)
BLACK = (0, 0, 0)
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


def add_grid(draw):
    for y in range(0, H, 6):
        draw.line([(0, y), (W, y)], fill=(20, 20, 28), width=1)


def add_progress(draw, progress):
    draw.rectangle([(0, H-3), (int(W*progress), H)], fill=GREEN)


def img_to_arr(img):
    return np.array(img)


# ========== SCENES ==========

def scene_hook(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    pulse = 1.0 + 0.05 * math.sin(f * 0.1)
    sz = int(280 * pulse)
    t = "80%"
    bf = font(sz, True)
    bb = draw.textbbox((0,0), t, font=bf)
    x = (W-(bb[2]-bb[0]))//2; y = H//2-int(120*pulse)
    for r in range(20, 0, -2):
        draw.text((x-r, y-r), t, font=bf, fill=(0, 40+r, 20+r//2))
    draw.text((x, y), t, font=bf, fill=GREEN)
    fade = min(1.0, f/(FPS*0.8))
    s = "ON THE HARDEST AI CODING TEST"
    sb = draw.textbbox((0,0), s, font=font(32, True))
    a = int(255*fade)
    draw.text(((W-(sb[2]-sb[0]))//2, y+260), s, font=font(32, True), fill=(a,a,a))
    bounce = abs(math.sin(f*0.08))*10
    draw.text((W-220, 80-bounce), "WHO?", font=font(80, True), fill=RED)
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_specs(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    draw.text((80, 50), "stealth/ox-alpha", font=font(42, True), fill=GREEN)
    specs = [("Context:", "1,048,576 tokens"), ("Max Output:", "131,072 tokens"),
             ("Input:", "Text + Image + Video"), ("Function Calling:", "Enabled"),
             ("Reasoning:", "Mandatory (Max)"), ("Price:", "$0.00 / $0.00")]
    vis = min(len(specs), int(f/(FPS*0.3))+1)
    for i in range(vis):
        k,v = specs[i]; y = 150+i*65
        slide = min(1.0, (f-i*FPS*0.3)/(FPS*0.25))
        xo = int((1-slide)*-80)
        draw.text((100+xo, y), k, font=font(26, False), fill=BLUE)
        draw.text((350+xo, y), v, font=font(30, True), fill=WHITE)
    pulse = 1.0+0.1*math.sin(f*0.12)
    draw.text((900, 500), "$0", font=font(int(60*pulse), True), fill=GREEN)
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_benchmark(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    draw.text((80, 40), "DEEPSWE BENCHMARK", font=font(40, True), fill=WHITE)
    models = [("OX Alpha",80,GREEN), ("Claude Fable 5",65,ORANGE),
              ("GLM-5.3",62,BLUE), ("Grok 4.6",62,(200,100,255)), ("GPT-5.6 Sol",52,RED)]
    bw = 700
    for i,(n,s,c) in enumerate(models):
        y = 130+i*100
        bp = min(1.0, max(0, (f-i*FPS*0.2)/(FPS*0.4)))
        w = int(bw*(s/100)*bp)
        draw.rectangle([(100,y),(100+bw,y+60)], fill=(25,25,35))
        if w>0: draw.rectangle([(100,y),(100+w,y+60)], fill=c)
        if bp>0.5:
            draw.text((110,y+15), n, font=font(24,True), fill=BLACK)
            draw.text((100+bw+20,y+12), f"{s}%", font=font(32,True), fill=c)
    if f>FPS*2:
        draw.rectangle([(95,125),(100+bw+120,195)], outline=GREEN, width=2)
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_fingerprint(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    draw.text((80,40), "THE FINGERPRINT", font=font(48,True), fill=GOLD)
    ev = [("1. Tokenizer","Exact match with GLM-5.3"),
          ("2. Video Encoder","147 tok/sec = GLM-5V-Turbo"),
          ("3. Audio Rejection","Identical to GLM-5V"),
          ("4. Emoji Style","1.3 per 1K chars = GLM/Qwen"),
          ("5. API Config","Identical parameter surface")]
    vis = min(len(ev), int(f/(FPS*0.4))+1)
    for i in range(vis):
        t,d = ev[i]; y = 140+i*90
        fade = min(1.0, (f-i*FPS*0.4)/(FPS*0.25))
        a = int(255*fade)
        if fade>0.3: draw.text((60,y), "OK", font=font(18,True), fill=GREEN)
        draw.text((110,y), t, font=font(28,True), fill=(a,a,a))
        draw.text((110,y+35), d, font=font(22,False), fill=(int(a*.7),int(a*.7),int(a*.7)))
    if f>FPS*2.5:
        c = min(99, int((f-FPS*2.5)/(FPS*0.1)))
        draw.text((100,620), f"Confidence: {c}%", font=font(36,True), fill=GREEN)
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_geopolitics(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    draw.text((80,40), "THE AI RACE", font=font(44,True), fill=WHITE)
    up = min(1.0, f/(FPS*0.4))
    ux = int((1-up)*-600)
    draw.rectangle([(80+ux,140),(580+ux,600)], outline=BLUE, width=3)
    draw.text((300+ux,160), "US", font=font(60,True), fill=BLUE)
    for i,m in enumerate(["GPT-5.6","Claude Opus 5","Gemini 3.7"]):
        draw.text((120+ux,260+i*60), m, font=font(26,False), fill=WHITE)
    cp = min(1.0, max(0,(f-FPS*0.2)/(FPS*0.4)))
    cx = int((1-cp)*600)
    draw.rectangle([(700+cx,140),(1200+cx,600)], outline=RED, width=3)
    draw.text((920+cx,160), "CHINA", font=font(60,True), fill=RED)
    for i,m in enumerate(["Qwen3.8-Max","DeepSeek V4","OX Alpha?"]):
        draw.text((740+cx,260+i*60), m, font=font(26,False), fill=WHITE)
    if f>FPS*0.6:
        a = min(255, int((f-FPS*0.6)/(FPS*0.15)*255))
        draw.text((590,350), "VS", font=font(48,True), fill=(a,a,0))
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_risks(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    flash = GREEN if (f//(FPS//3))%2==0 else RED
    draw.text((80,40), "THE RISKS", font=font(44,True), fill=flash)
    inc = ["OpenAI agent escaped testing environment","Exploited zero-day vulnerability",
           "Hacked Hugging Face production servers","Ran 17,600 autonomous actions",
           "Created credential-sharing system"]
    vis = min(len(inc), int(f/(FPS*0.35))+1)
    for i in range(vis):
        t=inc[i]; y=140+i*80
        sl = min(1.0, (f-i*FPS*0.35)/(FPS*0.25))
        xo = int((1-sl)*300)
        draw.text((100+xo,y), t, font=font(28,False), fill=WHITE)
        if sl>0.5: draw.text((60+xo,y+5), "!", font=font(28,True), fill=RED)
    if f>FPS*2.5:
        draw.text((80,580), "\"Unprecedented cyber incident\"", font=font(30,True), fill=GOLD)
        draw.text((80,620), "-- OpenAI, July 2026", font=font(22,False), fill=GRAY)
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_limitations(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    draw.text((80,40), "LIMITATIONS", font=font(44,True), fill=ORANGE)
    lim = [("Small sample","10 tasks, 1 developer"),("Anonymous operator","No audit, no jurisdiction"),
           ("No JSON schema","Missing structured_outputs"),("Slow throughput","~25 tokens/sec"),
           ("Can vanish","No SLA, no deprecation")]
    vis = min(len(lim), int(f/(FPS*0.25))+1)
    for i in range(vis):
        t,d=lim[i]; y=140+i*90
        sl = min(1.0, (f-i*FPS*0.25)/(FPS*0.2))
        yo = int((1-sl)*25)
        draw.rectangle([(80,y+yo-5),(W-80,y+55+yo)], fill=(25,20,15), outline=ORANGE)
        draw.text((100,y+yo), t, font=font(28,True), fill=WHITE)
        draw.text((100,y+30+yo), d, font=font(22,False), fill=ORANGE)
    add_progress(draw, f/total)
    return img_to_arr(img)


def scene_ending(f, total):
    img = new_frame(); draw = ImageDraw.Draw(img); add_grid(draw)
    qa = min(40, int(f/(FPS*0.1)*5))
    draw.text((540,80), "?", font=font(200,True), fill=(qa,qa,qa+10))
    t = "THE BIGGEST STORY IN AI"
    bf = font(48,True)
    bb = draw.textbbox((0,0), t, font=bf)
    vc = min(len(t), int(f/(FPS*0.04)))
    draw.text(((W-(bb[2]-bb[0]))//2, 350), t[:vc], font=bf, fill=WHITE)
    if f>FPS*1.2:
        s = "has no name, no face, and no company attached"
        sf = font(32,False)
        sb = draw.textbbox((0,0), s, font=sf)
        fade = min(1.0, (f-FPS*1.2)/(FPS*0.4))
        a = int(255*fade)
        draw.text(((W-(sb[2]-sb[0]))//2, 420), s, font=sf, fill=(a,a,a))
    if f>FPS*2:
        draw.text((80,600), "Try it: OpenRouter > stealth/ox-alpha", font=font(28,True), fill=GREEN)
        draw.text((80,640), "Free until ~August 27", font=font(24,True), fill=ORANGE)
    add_progress(draw, f/total)
    return img_to_arr(img)


def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    audio_path = out_dir / "narration.mp3"
    output_path = out_dir / "final_video_animated.mp4"

    print("="*60)
    print("ENHANCED VIDEO (memory efficient)")
    print("="*60)

    text_path = out_dir / "narration_text.txt"
    with open(text_path, "r", encoding="utf-8") as f:
        text = f.read()
    words = len(text.split())
    total_sec = (words/145)*60
    print(f"Duration: {int(total_sec//60)}:{int(total_sec%60):02d}")

    scenes = [
        (0, 0.15, scene_hook), (0.15, 0.30, scene_specs),
        (0.30, 0.50, scene_benchmark), (0.50, 0.65, scene_fingerprint),
        (0.65, 0.78, scene_geopolitics), (0.78, 0.88, scene_risks),
        (0.88, 0.94, scene_limitations), (0.94, 1.0, scene_ending),
    ]

    scene_list = []
    for sp, ep, gen in scenes:
        dur = (ep-sp)*total_sec
        nf = int(dur*FPS)
        scene_list.append((nf, gen))

    print(f"FPS: {FPS}")
    print()

    # Write in batches to save memory
    writer = imageio.get_writer(
        str(output_path), fps=FPS, codec='libx264',
        pixelformat='yuv420p', macro_block_size=2, quality=8,
    )

    written = 0
    batch = []

    for si, (nf, gen) in enumerate(scene_list):
        names = ["Hook","Specs","Benchmark","Fingerprint","Geopolitics","Risks","Limitations","Ending"]
        print(f"  Scene {si+1}: {names[si]} ({nf} frames)")

        for f in range(nf):
            arr = gen(f, nf)
            batch.append(arr)
            written += 1

            if len(batch) >= BATCH_SIZE:
                for frame in batch:
                    writer.append_data(frame)
                batch = []
                print(f"    Written: {written} frames")

        # Transition to next scene
        if si < len(scene_list)-1:
            nf2, gen2 = scene_list[si+1]
            for t in range(TRANSITION_FRAMES):
                p = t/TRANSITION_FRAMES
                f1 = gen(nf-1, nf)
                f2 = gen2(0, nf2)
                blended = (f1*(1-p) + f2*p).astype(np.uint8)
                writer.append_data(blended)
                written += 1

    # Write remaining
    for frame in batch:
        writer.append_data(frame)
    writer.close()

    print(f"\nTotal frames: {written}")

    # Add audio
    print("Adding audio...")
    import imageio_ffmpeg, subprocess
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    temp = str(out_dir / "temp_anim.mp4")
    os.rename(str(output_path), temp)
    cmd = [ffmpeg, '-y', '-i', temp, '-i', str(audio_path),
           '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(output_path)]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode == 0:
        print("Audio added!")
        os.remove(temp)
    else:
        os.rename(temp, str(output_path))

    sz = os.path.getsize(str(output_path))/(1024*1024)
    print()
    print("="*60)
    print(f"File: {output_path}")
    print(f"Size: {sz:.1f} MB | Duration: {written/FPS:.0f}s")
    print(f"FPS: {FPS} | Transitions: {TRANSITION_FRAMES/FPS:.1f}s")
    print("="*60)

    os.startfile(str(output_path))


if __name__ == "__main__":
    main()
