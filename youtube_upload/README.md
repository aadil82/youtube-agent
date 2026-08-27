# YouTube Upload Tool

Automated YouTube upload script for the AI Content Factory pipeline.

## Setup

### 1. Google Cloud Console Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or select existing)
3. Enable the **YouTube Data API v3**:
   - Go to APIs & Services → Library
   - Search for "YouTube Data API v3"
   - Click Enable
4. Create OAuth 2.0 credentials:
   - Go to APIs & Services → Credentials
   - Click Create Credentials → OAuth client ID
   - Application type: Desktop app
   - Download the JSON file
5. Rename the downloaded file to `client_secret.json` and place in this directory

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. First Run (Authentication)

On first run, the script will open a browser for Google OAuth login.
After authorizing, a `token.json` file will be saved for future runs.

```bash
python upload_video.py --video_path /path/to/video.mp4
```

### 4. Environment Variables (Optional)

Create a `.env` file:

```env
YOUTUBE_VIDEO_PATH=path/to/video.mp4
YOUTUBE_TITLE=Your Video Title
YOUTUBE_DESCRIPTION=Your description
YOUTUBE_TAGS=tag1,tag2,tag3
YOUTUBE_CATEGORY_ID=28
YOUTUBE_PRIVACY_STATUS=private
```

## Usage

```bash
# Basic upload (starts as private)
python upload_video.py --video_path video.mp4 --title "My Video" --description "Description here"

# Upload with all options
python upload_video.py \
  --video_path video.mp4 \
  --title "Title" \
  --description "Description" \
  --tags "tag1,tag2" \
  --category_id 28 \
  --privacy_status private

# Make public after upload
python upload_video.py --video_path video.mp4 --title "Title" --publish

# Upload with thumbnail
python upload_video.py --video_path video.mp4 --title "Title" --thumbnail thumbnail.jpg
```

## Workflow Integration

After the video is rendered:

1. Set privacy to `private` (default)
2. Upload and verify
3. Add thumbnail
4. Change visibility to `public` only after human confirmation

## Safety

- Default privacy is ALWAYS `private`
- Requires explicit `--publish` flag to set public
- Never uploads without explicit command
- Logs all upload actions
