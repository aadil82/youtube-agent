#!/usr/bin/env python3
"""
YouTube Video Uploader for AI Content Factory
Uploads videos to YouTube with full metadata support.
Default privacy: PRIVATE (never auto-publishes).
"""

import argparse
import os
import sys
import time
import json
import logging
from pathlib import Path
from datetime import datetime

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

# If modifying these scopes, delete token.json
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

# Maximum number of retries for resumable uploads
MAX_RETRIES = 10
RETRIABLE_STATUS_CODES = [500, 502, 503, 504]

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("upload_log.txt"),
    ],
)
logger = logging.getLogger(__name__)


def get_authenticated_service():
    """Authenticate with YouTube API using OAuth2."""
    creds = None
    token_path = Path(__file__).parent / "token.json"
    client_secret_path = Path(__file__).parent / "client_secret.json"

    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            logger.info("Refreshing expired credentials...")
            creds.refresh(Request())
        else:
            if not client_secret_path.exists():
                logger.error(
                    "client_secret.json not found. "
                    "Please download it from Google Cloud Console."
                )
                sys.exit(1)
            logger.info("Starting OAuth2 flow...")
            flow = InstalledAppFlow.from_client_secrets_file(
                str(client_secret_path), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save credentials for next run
        with open(token_path, "w") as token:
            token.write(creds.to_json())
        logger.info("Credentials saved to token.json")

    return build("youtube", "v3", credentials=creds)


def upload_video(
    youtube,
    video_path,
    title,
    description="",
    tags=None,
    category_id="28",
    privacy_status="private",
    thumbnail_path=None,
):
    """
    Upload a video to YouTube.

    Args:
        youtube: YouTube API service object
        video_path: Path to the video file
        title: Video title
        description: Video description
        tags: Comma-separated string of tags
        category_id: YouTube category ID (28 = Science & Technology)
        privacy_status: private, unlisted, or public
        thumbnail_path: Optional path to thumbnail image

    Returns:
        dict with video_id and status
    """
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")

    file_size = os.path.getsize(video_path)
    logger.info(f"Video file: {video_path} ({file_size / (1024*1024):.1f} MB)")

    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags.split(",") if tags else [],
            "categoryId": category_id,
        },
        "status": {
            "privacyStatus": privacy_status,
            "selfDeclaredMadeForKids": False,
        },
    }

    logger.info(f"Uploading: {title}")
    logger.info(f"Privacy: {privacy_status}")

    media = MediaFileUpload(
        video_path,
        mimetype="video/mp4",
        resumable=True,
        chunksize=10 * 1024 * 1024,  # 10MB chunks
    )

    insert_request = youtube.videos().insert(
        part=",".join(body.keys()),
        body=body,
        media_body=media,
    )

    response = None
    retry = 0

    while response is None:
        try:
            status, response = insert_request.next_chunk()
            if status:
                progress = int(status.progress() * 100)
                logger.info(f"Upload progress: {progress}%")
        except HttpError as e:
            if e.resp.status in RETRIABLE_STATUS_CODES:
                retry += 1
                if retry > MAX_RETRIES:
                    logger.error("Max retries exceeded")
                    raise
                wait_time = 2**retry
                logger.warning(
                    f"HTTP error {e.resp.status}, retrying in {wait_time}s..."
                )
                time.sleep(wait_time)
            else:
                raise

    video_id = response["id"]
    logger.info(f"Upload complete! Video ID: {video_id}")

    # Upload thumbnail if provided
    if thumbnail_path and os.path.exists(thumbnail_path):
        try:
            youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(
                    thumbnail_path, mimetype="image/jpeg"
                ),
            ).execute()
            logger.info(f"Thumbnail uploaded: {thumbnail_path}")
        except HttpError as e:
            logger.warning(f"Thumbnail upload failed: {e}")

    return {
        "video_id": video_id,
        "url": f"https://www.youtube.com/watch?v={video_id}",
        "status": privacy_status,
        "title": title,
    }


def set_visibility(youtube, video_id, visibility):
    """Change video visibility after upload."""
    logger.info(f"Setting visibility to: {visibility}")
    youtube.videos().update(
        part="status",
        body={
            "id": video_id,
            "status": {"privacyStatus": visibility},
        },
    ).execute()
    logger.info(f"Video {video_id} is now {visibility}")


def get_video_status(youtube, video_id):
    """Check video processing status."""
    response = (
        youtube.videos()
        .list(part="status,processingDetails", id=video_id)
        .execute()
    )
    if response["items"]:
        status = response["items"][0]["status"]
        processing = response["items"][0].get("processingDetails", {})
        return {
            "upload_status": status.get("uploadStatus"),
            "privacy_status": status.get("privacyStatus"),
            "processing_status": processing.get("processingStatus"),
        }
    return None


def main():
    parser = argparse.ArgumentParser(
        description="Upload video to YouTube (AI Content Factory)"
    )
    parser.add_argument("--video_path", required=True, help="Path to video file")
    parser.add_argument("--title", required=True, help="Video title")
    parser.add_argument("--description", default="", help="Video description")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    parser.add_argument("--category_id", default="28", help="Category ID (28=Science)")
    parser.add_argument(
        "--privacy_status",
        default="private",
        choices=["private", "unlisted", "public"],
        help="Privacy status (default: private)",
    )
    parser.add_argument("--thumbnail", default=None, help="Path to thumbnail image")
    parser.add_argument(
        "--publish",
        action="store_true",
        help="Set visibility to PUBLIC after upload (requires confirmation)",
    )
    parser.add_argument(
        "--check", default=None, help="Check status of video by ID"
    )

    args = parser.parse_args()

    # Check status mode
    if args.check:
        youtube = get_authenticated_service()
        status = get_video_status(youtube, args.check)
        print(json.dumps(status, indent=2))
        return

    # Safety check: warn about public publishing
    if args.publish or args.privacy_status == "public":
        print("\n⚠️  WARNING: You are about to publish a video PUBLICLY on YouTube.")
        print("This action is irreversible once viewers see it.")
        confirm = input("Type 'CONFIRM PUBLISH' to proceed: ")
        if confirm.strip() != "CONFIRM PUBLISH":
            print("Aborted. Video not uploaded.")
            sys.exit(0)

    # Authenticate
    youtube = get_authenticated_service()

    # Upload
    result = upload_video(
        youtube=youtube,
        video_path=args.video_path,
        title=args.title,
        description=args.description,
        tags=args.tags,
        category_id=args.category_id,
        privacy_status=args.privacy_status,
        thumbnail_path=args.thumbnail,
    )

    print(f"\n✅ Upload successful!")
    print(f"   Video ID: {result['video_id']}")
    print(f"   URL: {result['url']}")
    print(f"   Status: {result['status']}")

    # Wait for processing and optionally publish
    if args.publish:
        print("\nWaiting for processing...")
        for _ in range(60):  # Max 5 minutes
            status = get_video_status(youtube, result["video_id"])
            if status and status.get("processing_status") == "succeeded":
                set_visibility(youtube, result["video_id"], "public")
                print("🎬 Video is now PUBLIC!")
                break
            elif status and status.get("processing_status") == "failed":
                print("❌ Processing failed!")
                break
            time.sleep(5)
        else:
            print("⏰ Timeout waiting for processing. Check manually.")

    # Save upload record
    record = {
        **result,
        "uploaded_at": datetime.now().isoformat(),
        "file": args.video_path,
    }
    record_path = Path(__file__).parent / "upload_history.json"
    history = []
    if record_path.exists():
        with open(record_path) as f:
            history = json.load(f)
    history.append(record)
    with open(record_path, "w") as f:
        json.dump(history, f, indent=2)

    print(f"\nUpload record saved to {record_path}")


if __name__ == "__main__":
    main()
