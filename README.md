# 🎬 YouTube Agent — AI Video Production Pipeline

An end-to-end AI-powered pipeline for researching, scripting, narrating, rendering, and uploading YouTube videos. From topic research to published video — fully automated with human approval gates.

## 🎯 What It Does

```
Research → Fact Check → Script → Visual Plan → TTS Narration → Render → QC → Upload
```

1. **Research** — Web search for latest news, gather sources
2. **Fact Check** — Verify all claims against primary sources
3. **Script** — Write narration script with timestamps
4. **Visual Plan** — Design scene-by-scene with architecture diagrams
5. **TTS Narration** — Generate natural voice with Microsoft Neural TTS
6. **Render** — Produce video with animated diagrams and transitions
7. **QC Review** — Automated decode, stream, audio, and frame analysis
8. **Upload** — Push to YouTube with thumbnail and metadata

## 📁 Project Structure

```
youtube-agent/
├── youtube_upload/              # All Python scripts
│   ├── create_video_*.py        # Video renderers (v1-v4, genai, HQ, pro, final)
│   ├── generate_narration*.py   # TTS narration generators
│   ├── generate_thumbnail*.py   # Thumbnail generators
│   ├── qc_review_*.py           # Quality control scripts
│   ├── compute_chapter_timings.py  # Chapter timestamp calculator
│   ├── upload_video.py          # YouTube upload with OAuth2
│   ├── authenticate.py          # First-time YouTube auth
│   ├── check_setup.py           # Environment checker
│   ├── requirements.txt         # Python dependencies
│   └── SETUP_GUIDE.md           # YouTube API setup instructions
├── video_output/                # Generated content & documentation
│   ├── stage3_fact_check_*.md   # Fact-check reports
│   ├── stage5_titles_*.md       # Title candidates
│   ├── stage6_script_*.md       # Narration scripts
│   ├── stage7_visual_plan_*.md  # Scene-by-scene visual plans
│   ├── stage9_description_*.md  # YouTube descriptions
│   ├── stage10_chapters_*.md    # Video chapters
│   ├── stage12_qc_report_*.md   # QC reports
│   └── stage13_approval_package_*.md  # Final approval packages
├── .gitignore                   # Protects credentials & large files
└── README.md                    # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- ffmpeg (installed with imageio-ffmpeg)
- Microsoft Edge TTS (for neural narration)

### Installation

```bash
git clone https://github.com/aadil82/youtube-agent.git
cd youtube-agent
pip install -r youtube_upload/requirements.txt
```

### Generate a Video

```bash
# 1. Generate TTS narration
cd youtube_upload
python generate_narration_genai.py

# 2. Render video
python create_video_genai_final.py

# 3. Review QC
python qc_review_v4.py

# 4. Upload to YouTube (requires setup)
python upload_video.py --video_path ../video_output/final_video_genai_final.mp4 --title "My Video"
```

## 🎥 Videos Produced

### 1. OX Alpha Mystery Solved — GLM-5.3-Flash Revealed
- **Topic:** Anonymous AI model identified as Zhipu's GLM-5.3-Flash
- **Duration:** 9:35 | **Resolution:** 1080p
- **Fact Score:** 92/100 | **Sources:** 12

### 2. Top 10 GenAI Interview Questions
- **Topic:** Interview prep with architecture diagrams
- **Duration:** 9:37 | **Resolution:** 1080p
- **Fact Score:** 95/100 | **Sources:** 8
- **Features:** Animated diagrams, gradient cards, text shadows

## 🛠️ Key Scripts

| Script | Purpose |
|--------|---------|
| `create_video_genai_final.py` | **Final 1080p renderer** — gradient boxes, text shadows, nav bar |
| `create_video_genai_pro.py` | Pro renderer with pulsing glow and callout cards |
| `create_video_v4.py` | OX Alpha / GLM-5.3-Flash video renderer |
| `generate_narration_genai.py` | Neural TTS with Microsoft AndrewMultilingualNeural |
| `compute_chapter_timings.py` | Calculate chapter timestamps from narration audio |
| `upload_video.py` | YouTube upload with OAuth2, resumable chunks |
| `generate_thumbnail_genai.py` | 1280×720 YouTube thumbnail generator |

## 📊 Video Production Pipeline

Each video goes through a structured pipeline:

| Stage | File | Description |
|-------|------|-------------|
| 3 | `stage3_fact_check.md` | All claims verified against sources |
| 4 | `stage4_angle.md` | Video angle and hook |
| 5 | `stage5_titles.md` | Title candidates with A/B variants |
| 6 | `stage6_script.md` | Full narration script with timestamps |
| 7 | `stage7_visual_plan.md` | Scene-by-scene with diagrams |
| 8 | `stage8_thumbnails.md` | Thumbnail concepts |
| 9 | `stage9_description.md` | YouTube description with chapters |
| 10 | `stage10_chapters.md` | Computed chapter timestamps |
| 12 | `stage12_qc_report.md` | Quality control results |
| 13 | `stage13_approval_package.md` | Final package for human approval |

## 🔧 Video Renderers

Multiple renderer versions for different quality levels:

| Renderer | Resolution | FPS | Features |
|----------|-----------|-----|----------|
| `create_video_v3.py` | 1280×720 | 15 | Basic terminal aesthetic |
| `create_video_v4.py` | 1280×720 | 15 | GLM-5.3-Flash topic |
| `create_video_genai_hq.py` | 1920×1080 | 15 | Gradient boxes, glow effects |
| `create_video_genai_pro.py` | 1280×720 | 15 | Pulsing glow, callout cards |
| `create_video_genai_final.py` | **1920×1080** | 10 | **Final: large text, clean layouts** |

## 🎙️ TTS Narration

Uses Microsoft Edge TTS with neural voices:

- **Voice:** `en-US-AndrewMultilingualNeural`
- **Rate:** +35-40% (faster pace for engagement)
- **Quality:** Natural, human-like, conversational
- **Chunking:** 500-char max for reliability

## 📤 YouTube Upload

### Setup (one-time)

1. Create a [Google Cloud project](https://console.cloud.google.com/)
2. Enable **YouTube Data API v3**
3. Create **OAuth 2.0 credentials** (Desktop app)
4. Download JSON → rename to `client_secret.json`
5. Place in `youtube_upload/`
6. Run: `python upload_video.py --video_path test.mp4 --title "test"`

### Upload Commands

```bash
# Upload as private (default)
python upload_video.py \
  --video_path ../video_output/final_video.mp4 \
  --title "My Video Title" \
  --description "Video description" \
  --tags "tag1,tag2,tag3" \
  --thumbnail ../video_output/thumbnail.png

# Publish after review
python upload_video.py --video_path video.mp4 --title "Title" --publish
```

### Safety Features
- Default privacy: **PRIVATE** (never auto-publishes)
- Requires explicit `--publish` flag for public
- All uploads logged to `upload_history.json`

## 🔍 QC Automation

Automated quality checks include:

- ✅ Full video decode integrity (ffmpeg -xerror)
- ✅ Video/audio stream verification (h264, aac)
- ✅ Audio loudness analysis (volumedetect)
- ✅ Frame samples at each scene midpoint
- ✅ Brightness/colorfulness analysis
- ✅ Scene change detection (diff scores)

## 📝 Dependencies

```
edge-tts          # Microsoft Neural TTS
imageio[ffmpeg]    # Video writing + ffmpeg
imageio-ffmpeg     # ffmpeg binary
Pillow            # Image processing
numpy             # Array operations
google-api-python-client  # YouTube API
google-auth-oauthlib      # OAuth2
google-auth-httplib2      # HTTP auth
```

## 📄 License

MIT

## 🤖 Generated with Codebuff

Built with [Codebuff](https://codebuff.com) — AI-powered coding assistant.

---

**Status:** Active development | **Last updated:** August 2026
