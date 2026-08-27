#!/usr/bin/env python3
"""
Generate natural narration using edge-tts in small chunks to avoid timeouts.
v4 — reads from stage6_script_v4.md, outputs narration_neural_v4.mp3
"""

import asyncio
import re
import sys
import os
from pathlib import Path


VOICE = "en-US-AndrewMultilingualNeural"
RATE = "+40%"   # faster pace -> ~11-12 min runtime
PITCH = "-1Hz"


def extract_narration(script_path):
    with open(script_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    narration = []
    in_section = False
    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not s.startswith("## STAGE"):
            header = s[3:].strip().upper()
            kw = ["HOOK","THE REVEAL","THE ARCHITECTURE","THE BENCHMARKS",
                  "THE COST WAR","THE BIGGER PICTURE","WHAT GLM","CONCLUSION",
                  "THE BREAKING","THE FINGERPRINT","WHY THIS","LIMITATIONS",
                  "WHAT HAPPENS","CONTEXT","EXPLANATION"]
            if any(k in header for k in kw): in_section = True; continue
            elif in_section and any(k in header for k in ["STAGE","TARGET","TONE","WORD","DESIGN"]):
                in_section = False; continue
        if not in_section: continue
        if not s or s.startswith("|") or s.startswith("```") or s.startswith("---") or s.startswith("#"): continue
        if any(k in s.lower() for k in ["word count","estimated","target duration","tone:","hook style"]): continue
        s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s).replace("*","").replace("`","").replace(">","")
        if any(k in s.lower() for k in ["status:","do not proceed","to approve","to request","to reject","generated with","co-authored"]): continue
        if s and len(s) > 2: narration.append(s)
    return " ".join(narration)


async def generate_chunk(text, output_path):
    import edge_tts
    c = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
    await c.save(output_path)


async def main():
    script = Path(__file__).parent.parent / "video_output" / "stage6_script_v4.md"
    out_dir = Path(__file__).parent.parent / "video_output"
    final_audio = out_dir / "narration_neural_v4.mp3"
    text_out = out_dir / "narration_text_v4_extracted.txt"
    temp_dir = out_dir / "temp_audio_v4"
    temp_dir.mkdir(exist_ok=True)

    print("=" * 60)
    print("NEURAL TTS v4 - Natural Voice Generation")
    print(f"Voice: {VOICE}")
    print("=" * 60)

    text = extract_narration(str(script))
    with open(text_out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Text: {len(text)} chars, ~{len(text.split())} words")
    print(f"Saved narration text: {text_out}")

    # Split into very small chunks (500 chars max for reliability)
    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    current = ""
    for sent in sentences:
        if len(current) + len(sent) + 1 > 500:
            if current: chunks.append(current.strip())
            current = sent
        else:
            current += " " + sent
    if current.strip(): chunks.append(current.strip())

    print(f"Chunks: {len(chunks)} (max 500 chars each)")
    print()

    chunk_files = []
    for i, chunk in enumerate(chunks):
        print(f"  [{i+1}/{len(chunks)}] {len(chunk)} chars...", end=" ")
        chunk_path = temp_dir / f"c{i:03d}.mp3"
        retries = 3
        for attempt in range(retries):
            try:
                await generate_chunk(chunk, str(chunk_path))
                chunk_files.append(str(chunk_path))
                print("OK")
                break
            except Exception as e:
                if attempt < retries - 1:
                    await asyncio.sleep(1)
                else:
                    print(f"FAIL: {e}")

    if not chunk_files:
        print("No audio generated!"); sys.exit(1)

    # Concatenate
    print(f"\nCombining {len(chunk_files)} chunks...")
    with open(str(final_audio), "wb") as outf:
        for i, cf in enumerate(chunk_files):
            with open(cf, "rb") as inf:
                outf.write(inf.read())
            if i < len(chunk_files) - 1:
                outf.write(bytes([0xFF, 0xFB, 0x90, 0x00] + [0x00]*13) * 8)

    # Cleanup
    import shutil
    shutil.rmtree(temp_dir, ignore_errors=True)

    sz = os.path.getsize(str(final_audio)) / (1024*1024)
    print()
    print("=" * 60)
    print(f"SUCCESS! Neural voice narration generated.")
    print(f"  File: {final_audio}")
    print(f"  Size: {sz:.1f} MB")
    print(f"  Voice: {VOICE} (Microsoft Neural)")
    print(f"  Quality: Natural, human-like, conversational")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
