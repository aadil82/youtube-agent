#!/usr/bin/env python3
"""
One-off: compute real MP3 duration + per-section chapter timings.
Parses MP3 frame headers directly (no external deps).
Allocates runtime proportionally to spoken word count per script section.
"""

import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
MP3 = ROOT / "video_output" / "narration_neural.mp3"
SCRIPT = ROOT / "video_output" / "stage6_script_v3.md"

# Bitrate/samplerate tables (MPEG-1 Layer III uses 'V1 L3' row; MPEG-2/2.5 use V2 L3)
BITRATES = {
    "V1L3": [0,32,40,48,56,64,80,96,112,128,160,192,224,256,320],
    "V2L3": [0,8,16,24,32,40,48,56,64,80,96,112,128,144,160],
}
SAMPLERATES = {
    "MPEG1": [44100,48000,32000],
    "MPEG2": [22050,24000,16000],
    "MPEG2.5": [11025,12000,8000],
}


def mp3_duration(path):
    data = path.read_bytes()
    i = 0
    # skip ID3v2
    if data[:3] == b"ID3":
        size = (data[6]<<21)|(data[7]<<14)|(data[8]<<7)|data[9]
        i = 10 + size
    total = 0.0
    n = len(data)
    while i < n - 4:
        if data[i] == 0xFF and (data[i+1] & 0xE0) == 0xE0:
            b1, b2 = data[i+1], data[i+2]
            version = (b1 >> 3) & 0x03   # 0=2.5, 2=2, 3=1
            layer = (b1 >> 1) & 0x03     # 1 = Layer III
            bitrate_idx = (b2 >> 4) & 0x0F
            srate_idx = (b2 >> 2) & 0x03
            padding = (b2 >> 1) & 0x01
            if version in (0,2,3) and layer == 1 and bitrate_idx not in (0,15) and srate_idx != 3:
                vkey = "MPEG1" if version == 3 else ("MPEG2" if version == 2 else "MPEG2.5")
                samplerate = SAMPLERATES[vkey][srate_idx]
                if version == 3:
                    kbps = BITRATES["V1L3"][bitrate_idx]
                    samples = 1152
                else:
                    kbps = BITRATES["V2L3"][bitrate_idx]
                    samples = 576
                frame_len = int(samples / 8 * kbps * 1000 / samplerate) + padding
                total += samples / samplerate
                i += frame_len
                continue
        i += 1
    return total


def section_narration_words(script_path):
    """Mirror generate_narration_neural.extract_narration but track words per section."""
    lines = script_path.read_text(encoding="utf-8").splitlines()
    sections = []          # list of (section_name, word_count)
    current = None
    in_section = False

    def add(word_str):
        if current is not None and word_str.strip():
            sections[-1] = (sections[-1][0], sections[-1][1] + len(word_str.split()))

    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not s.startswith("## STAGE"):
            header = s[3:].strip().upper()
            kw = ["HOOK","THE BREAKING","THE BENCHMARK","THE FINGERPRINT",
                  "WHY THIS","LIMITATIONS","WHAT HAPPENS","CONCLUSION","CONTEXT","EXPLANATION"]
            if any(k in header for k in kw):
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
        if any(k in low for k in ["word count","estimated","target duration","tone:","hook style"]):
            continue
        clean = re.sub(r"\*\*([^*]+)\*\*", r"\1", s).replace("*","").replace("`","").replace(">","")
        if any(k in clean.lower() for k in ["status:","do not proceed","to approve","to request","to reject","generated with","co-authored"]):
            continue
        # skip the bullet-list items that the TTS extraction also skips? No — TTS includes them.
        add(clean)
    return sections


def fmt(sec):
    m = int(sec // 60)
    s = int(round(sec % 60))
    if s == 60:
        m, s = m + 1, 0
    return f"{m:02d}:{s:02d}"


def main():
    dur = mp3_duration(MP3)
    print(f"Exact narration duration: {dur:.1f}s = {fmt(dur)}")

    sections = section_narration_words(SCRIPT)
    total_words = sum(w for _, w in sections)
    print(f"Sections: {len(sections)}, total narration words: {total_words}")
    print()

    chapters = [
        "80% — The Number That Broke the Internet",
        "What Is OX Alpha and Why Does It Matter",
        "The Benchmark Results (DeepSWE Deep Dive)",
        "The Fingerprint: How Researchers Identified Its Creator",
        "Why This Changes the AI Race",
        "The Limitations You Need to Know",
        "What Happens Next (And When the Free Window Closes)",
        "Try It Yourself",
    ]
    if len(sections) != len(chapters):
        print(f"[!] Section count {len(sections)} != chapter count {len(chapters)}")
        print("Sections found:")
        for name, w in sections:
            print(f"   {name}: {w} words")
        return

    print("Chapter block (paste into description):")
    print()
    ts = 0.0
    lines_out = []
    for (name, w), title in zip(sections, chapters):
        stamp = fmt(ts)
        print(f"{stamp}  {title}   ({w} words)")
        lines_out.append(f"{stamp} {title}")
        ts += dur * w / total_words

    out = ROOT / "video_output" / "chapters_computed.txt"
    out.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
    print(f"\nSaved: {out}")


if __name__ == "__main__":
    main()
