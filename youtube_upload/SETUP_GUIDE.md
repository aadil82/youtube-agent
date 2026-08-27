# YouTube Upload Setup Guide

## Step 1: Create Google Cloud Project

1. Go to **https://console.cloud.google.com/**
2. Click **Select a project** (top bar) → **New Project**
3. Name: `AI Content Factory`
4. Click **Create**
5. Make sure the new project is selected in the top bar

## Step 2: Enable YouTube Data API v3

1. Go to **APIs & Services** → **Library**
2. Search for `YouTube Data API v3`
3. Click **Enable**

## Step 3: Configure OAuth Consent Screen

1. Go to **APIs & Services** → **OAuth consent screen**
2. Select **External** user type → Click **Create**
3. Fill in:
   - App name: `AI Content Factory`
   - User support email: (your email)
   - Developer contact: (your email)
4. Click **Save and Continue**
5. **Scopes**: Click **Add or Remove Scopes** → Add:
   - `https://www.googleapis.com/auth/youtube.upload`
   - `https://www.googleapis.com/auth/youtube`
6. Click **Save and Continue**
7. **Test users**: Add your Google account email
8. Click **Save and Continue**

## Step 4: Create OAuth Credentials

1. Go to **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth client ID**
3. Application type: **Desktop app**
4. Name: `AI Content Factory Upload`
5. Click **Create**
6. Click **Download JSON** — saves as `client_secret_XXXXX.json`

## Step 5: Place Credentials File

1. Rename downloaded file to `client_secret.json`
2. Place it in: `youtube_upload/client_secret.json`

## Step 6: First Authentication Run

```bash
cd youtube_upload
pip install -r requirements.txt
python upload_video.py --video_path test.txt --title "test" --privacy_status private
```

This will open a browser window for Google OAuth login.
After authorizing, `token.json` will be saved automatically.

## Step 7: Test Upload (Private)

```bash
python upload_video.py \
  --video_path /path/to/your_video.mp4 \
  --title "Test Upload" \
  --description "Testing YouTube upload" \
  --privacy_status private
```

## Security Notes

- `client_secret.json` — NEVER commit to git
- `token.json` — NEVER commit to git
- Add both to `.gitignore`
- Default privacy is ALWAYS `private`
- Requires explicit `--publish` flag to set public
