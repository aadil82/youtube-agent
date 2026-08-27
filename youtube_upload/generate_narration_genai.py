#!/usr/bin/env python3
"""
Generate narration for GenAI Interview Questions video.
"""

import asyncio
import re
import sys
import os
from pathlib import Path

VOICE = "en-US-AndrewMultilingualNeural"
RATE = "+35%"
PITCH = "-1Hz"


async def generate_chunk(text, output_path):
    import edge_tts
    c = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
    await c.save(output_path)


async def main():
    out_dir = Path(__file__).parent.parent / "video_output"
    text_file = out_dir / "narration_text_genai.txt"
    final_audio = out_dir / "narration_neural_genai.mp3"
    temp_dir = out_dir / "temp_audio_genai"
    temp_dir.mkdir(exist_ok=True)

    print("=" * 60)
    print("NEURAL TTS - GenAI Interview Questions")
    print(f"Voice: {VOICE}")
    print("=" * 60)

    text = text_file.read_text(encoding="utf-8").strip()
    print(f"Text: {len(text)} chars, ~{len(text.split())} words")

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

    print(f"Chunks: {len(chunks)}")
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

    print(f"\nCombining {len(chunk_files)} chunks...")
    with open(str(final_audio), "wb") as outf:
        for i, cf in enumerate(chunk_files):
            with open(cf, "rb") as inf:
                outf.write(inf.read())
            if i < len(chunk_files) - 1:
                outf.write(bytes([0xFF, 0xFB, 0x90, 0x00] + [0x00]*13) * 8)

    import shutil
    shutil.rmtree(temp_dir, ignore_errors=True)

    sz = os.path.getsize(str(final_audio)) / (1024*1024)
    print()
    print("=" * 60)
    print(f"SUCCESS! Narration generated.")
    print(f"  File: {final_audio}")
    print(f"  Size: {sz:.1f} MB")
    print(f"  Voice: {VOICE}")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
