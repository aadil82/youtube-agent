#!/usr/bin/env python3
"""
Generate narration audio from the video script using gTTS.
Direct MP3 concatenation — no ffmpeg required.
"""

import re
import sys
import shutil
from pathlib import Path


def extract_narration(script_path: str) -> str:
    """Extract narration text from markdown script."""
    with open(script_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    narration = []
    in_section = False

    for line in lines:
        s = line.strip()

        if s.startswith("## ") and not s.startswith("## STAGE"):
            header = s[3:].strip().upper()
            section_names = [
                "HOOK", "THE BREAKING", "THE BENCHMARK", "THE FINGERPRINT",
                "WHY THIS", "LIMITATIONS", "WHAT HAPPENS", "CONCLUSION",
                "CONTEXT", "EXPLANATION"
            ]
            if any(kw in header for kw in section_names):
                in_section = True
                continue
            elif in_section:
                if any(kw in header for kw in ["STAGE", "TARGET", "TONE", "WORD", "DESIGN"]):
                    in_section = False
                    continue

        if not in_section:
            continue

        if not s:
            continue
        if s.startswith("|") or s.startswith("```") or s.startswith("---") or s.startswith("#"):
            continue
        if any(kw in s.lower() for kw in ["word count", "estimated duration", "target duration", "tone:", "hook style"]):
            continue

        s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
        s = s.replace("*", "").replace("`", "").replace(">", "")

        skip_words = ["status:", "do not proceed", "to approve", "to request", "to reject", "generated with", "co-authored"]
        if any(kw in s.lower() for kw in skip_words):
            continue

        if s and len(s) > 2:
            narration.append(s)

    return " ".join(narration)


def generate_audio(text: str, output_path: str):
    """Generate audio using gTTS with direct concatenation."""
    from gtts import gTTS
    import tempfile
    import os

    sentences = re.split(r'(?<=[.!?])\s+', text)
    chunks = []
    current = ""
    max_chunk = 4500

    for sent in sentences:
        if len(current) + len(sent) + 1 > max_chunk:
            if current:
                chunks.append(current.strip())
            current = sent
        else:
            current += " " + sent
    if current.strip():
        chunks.append(current.strip())

    print(f"Text length: {len(text)} chars")
    print(f"Chunks: {len(chunks)}")
    print()

    temp_dir = Path(tempfile.mkdtemp())
    chunk_files = []

    for i, chunk in enumerate(chunks):
        print(f"  Generating chunk {i+1}/{len(chunks)} ({len(chunk)} chars)...")
        chunk_path = temp_dir / f"chunk_{i:03d}.mp3"
        tts = gTTS(text=chunk, lang="en", slow=False)
        tts.save(str(chunk_path))
        chunk_files.append(chunk_path)
        print(f"    Saved: {chunk_path.name}")

    # Direct binary concatenation (MP3 supports this)
    print()
    print("  Concatenating audio...")
    with open(output_path, "wb") as outf:
        for i, cf in enumerate(chunk_files):
            with open(cf, "rb") as inf:
                shutil.copyfileobj(inf, outf)
            # Add small silence gap (300ms of MP3 silence)
            if i < len(chunk_files) - 1:
                # MP3 silence frame (minimal valid MP3 frame)
                silence = bytes([
                    0xFF, 0xFB, 0x90, 0x00, 0x00, 0x00, 0x00, 0x00,
                    0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
                ] * 19)  # ~300ms at 128kbps
                outf.write(silence)

    # Cleanup temp files
    for cf in chunk_files:
        os.remove(cf)
    os.rmdir(temp_dir)

    # Get file size
    file_size = os.path.getsize(output_path) / (1024 * 1024)
    print(f"  File size: {file_size:.1f} MB")

    return file_size


def main():
    script = Path(__file__).parent.parent / "video_output" / "stage6_script_v2.md"
    out_dir = Path(__file__).parent.parent / "video_output"
    out_file = out_dir / "narration.mp3"
    text_file = out_dir / "narration_text.txt"

    if not script.exists():
        print(f"Script not found: {script}")
        sys.exit(1)

    print("=" * 60)
    print("Narration Generator (gTTS)")
    print("=" * 60)

    text = extract_narration(str(script))

    with open(text_file, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Text saved: {text_file}")

    print(f"\nPreview:\n{text[:400]}...\n")

    size = generate_audio(text, str(out_file))

    # Word count and rough duration estimate
    words = len(text.split())
    est_minutes = words / 150  # ~150 words per minute speaking pace

    print()
    print("=" * 60)
    print("DONE!")
    print(f"  Audio:   {out_file}")
    print(f"  Size:    {size:.1f} MB")
    print(f"  Words:   ~{words}")
    print(f"  Est dur: ~{int(est_minutes)}:{int((est_minutes % 1) * 60):02d}")
    print("=" * 60)


if __name__ == "__main__":
    main()
