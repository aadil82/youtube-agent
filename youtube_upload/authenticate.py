#!/usr/bin/env python3
"""
First-time YouTube API authentication.
Run this once to generate token.json from client_secret.json.
"""

import os
import sys
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow


SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]


def main():
    script_dir = Path(__file__).parent
    client_secret = script_dir / "client_secret.json"
    token_file = script_dir / "token.json"

    print("=" * 60)
    print("YouTube API Authentication")
    print("=" * 60)
    print()

    # Check for client_secret.json
    if not client_secret.exists():
        print("ERROR: client_secret.json not found!")
        print()
        print("Steps to fix:")
        print("1. Go to https://console.cloud.google.com/")
        print("2. Create a project and enable YouTube Data API v3")
        print("3. Create OAuth 2.0 credentials (Desktop app)")
        print("4. Download the JSON file")
        print("5. Rename it to 'client_secret.json'")
        print("6. Place it in:", script_dir)
        print()
        print("See SETUP_GUIDE.md for detailed instructions.")
        sys.exit(1)

    # Check for existing token
    if token_file.exists():
        print("Token file already exists:", token_file)
        overwrite = input("Overwrite? (y/N): ").strip().lower()
        if overwrite != "y":
            print("Keeping existing token.")
            return

    print("Starting OAuth2 flow...")
    print("A browser window will open for you to log in.")
    print()

    flow = InstalledAppFlow.from_client_secrets_file(
        str(client_secret), SCOPES
    )
    creds = flow.run_local_server(port=8080)

    # Save token
    with open(token_file, "w") as f:
        f.write(creds.to_json())

    print()
    print("=" * 60)
    print("SUCCESS!")
    print(f"Token saved to: {token_file}")
    print()
    print("You can now upload videos:")
    print("  python upload_video.py --video_path video.mp4 --title 'My Video'")
    print("=" * 60)


if __name__ == "__main__":
    main()
