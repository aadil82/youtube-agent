#!/usr/bin/env python3
"""
QC review of final_video_v3.mp4:
1. Full decode integrity check (ffmpeg -f null, reports errors)
2. Stream/duration inspection
3. Audio loudness (volumedetect)
4. Frame samples at each scene midpoint -> analyzed with PIL
   (brightness, colorfulness, difference vs previous scene = scene change sanity)
"""

import subprocess
import sys
from pathlib import Path
from PIL import Image
import imageio_ffmpeg

ROOT = Path(__file__).parent.parent
VIDEO = ROOT / "video_output" / "final_video_v3.mp4"
FRAMES_DIR = ROOT / "video_output" / "frames" / "v3_review"

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

# Scene midpoints in seconds (from render log: starts [0, 27.4, 120.5, 222.0,
# 390.2, 516.2, 581.8, 634.4], end 690.2; midpoint between consecutive bounds)
SCENES = [
    ("Hook",         14.0),
    ("Specs",        74.0),
    ("Benchmark",   171.0),
    ("Fingerprint", 306.0),
    ("Geopolitics", 453.0),
    ("Risks",       549.0),
    ("Limitations", 608.0),
    ("WhatsNext",   661.0),
    ("Ending",      680.0),
]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=180)


def main():
    if not VIDEO.exists():
        print(f"[!] Missing: {VIDEO}"); sys.exit(1)
    FRAMES_DIR.mkdir(parents=True, exist_ok=True)
    failures = []

    # --- 1. Decode integrity ---
    print("=" * 60)
    print("QC REVIEW:", VIDEO.name)
    print("=" * 60)
    r = run([FFMPEG, "-v", "error", "-xerror", "-i", str(VIDEO), "-f", "null", "-"])
    if r.returncode == 0 and not r.stderr.strip():
        print("[OK] Full decode: no errors")
    else:
        print("[FAIL] Decode errors:")
        print(r.stderr[:1500])
        failures.append("decode")

    # --- 2. Streams ---
    r = run([FFMPEG, "-i", str(VIDEO), "-hide_banner", "-f", "null", "-"])
    info = r.stderr
    has_video = "Video: h264" in info
    has_audio = "Audio: aac" in info
    dur_line = [l for l in info.splitlines() if "Duration:" in l]
    print(f"[{'OK' if has_video else 'FAIL'}] Video stream: h264")
    print(f"[{'OK' if has_audio else 'FAIL'}] Audio stream: aac")
    if dur_line: print(f"     {dur_line[0].split(',')[0].strip()}")
    if not has_video: failures.append("video stream")
    if not has_audio: failures.append("audio stream")

    # --- 3. Audio loudness ---
    r = run([FFMPEG, "-i", str(VIDEO), "-map", "0:a", "-af", "volumedetect", "-f", "null", "-"])
    mean_v = max_v = None
    for line in r.stderr.splitlines():
        if "mean_volume" in line: mean_v = line.split(":")[1].strip()
        if "max_volume" in line: max_v = line.split(":")[1].strip()
    print(f"[{'OK' if mean_v else 'FAIL'}] Audio loudness: mean {mean_v}, max {max_v}")
    if not mean_v: failures.append("loudness")

    # --- 4. Frame samples per scene ---
    print("\nScene frame samples:")
    prev_arr = None
    for name, t in SCENES:
        out = FRAMES_DIR / f"{name}.jpg"
        r = run([FFMPEG, "-y", "-ss", str(t), "-i", str(VIDEO), "-frames:v", "1",
                 "-q:v", "3", str(out)])
        if r.returncode != 0 or not out.exists():
            print(f"  [FAIL] {name}: extraction failed"); failures.append(f"frame {name}")
            continue
        img = Image.open(out).convert("RGB").resize((160, 90))
        px = list(img.getdata())
        brightness = sum(sum(p) for p in px) / (len(px) * 3)
        colorfulness = sum(max(p) - min(p) for p in px) / len(px)
        diff = ""
        if prev_arr is not None:
            d = sum(abs(a - b) for p, q in zip(px, prev_arr) for a, b in zip(p, q)) / len(px)
            diff = f" | diff vs prev: {d:.1f}" + (" (LOW!)" if d < 8 else "")
        verdict = []
        if brightness < 5: verdict.append("near-black")
        if brightness > 250: verdict.append("washed out")
        status = "[OK]" if not verdict else f"[!] {','.join(verdict)}"
        if verdict: failures.append(name)
        print(f"  {status} {name} @ {t:.0f}s: brightness={brightness:.1f}, "
              f"colorfulness={colorfulness:.1f}{diff}")
        prev_arr = px

    print()
    print("=" * 60)
    if failures:
        print(f"RESULT: {len(failures)} issue(s): {failures}")
    else:
        print("RESULT: All checks passed.")
    print("=" * 60)


if __name__ == "__main__":
    main()
