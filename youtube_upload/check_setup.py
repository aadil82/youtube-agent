#!/usr/bin/env python3
"""
Check if YouTube upload setup is complete.
Verifies credentials, dependencies, and connection.
"""

import os
import sys
from pathlib import Path


def check_file(path, name, required=True):
    """Check if a file exists."""
    exists = path.exists()
    status = "OK" if exists else ("MISSING" if required else "optional")
    symbol = "[+]" if exists else ("[!]" if required else "[ ]")
    print(f"  {symbol} {name}: {status}")
    if not exists and required:
        print(f"       -> Expected at: {path}")
    return exists


def main():
    print("=" * 60)
    print("YouTube Upload Setup Check")
    print("=" * 60)
    print()

    script_dir = Path(__file__).parent
    errors = 0

    # Check files
    print("Files:")
    if not check_file(script_dir / "client_secret.json", "client_secret.json", required=True):
        errors += 1
    check_file(script_dir / "token.json", "token.json", required=False)
    if not check_file(script_dir / "upload_video.py", "upload_video.py", required=True):
        errors += 1
    if not check_file(script_dir / "requirements.txt", "requirements.txt", required=True):
        errors += 1
    print()

    # Check Python packages
    print("Dependencies:")
    packages = {
        "google.oauth2": "google-auth",
        "google_auth_oauthlib": "google-auth-oauthlib",
        "googleapiclient": "google-api-python-client",
        "edge_tts": "edge-tts",
        "PIL": "Pillow",
    }
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"  [+] {package}: installed")
        except ImportError:
            print(f"  [!] {package}: NOT INSTALLED")
            print(f"       -> pip install {package}")
            errors += 1
    print()

    # Check credential validity
    token_path = script_dir / "token.json"
    if token_path.exists():
        print("Token Status:")
        try:
            from google.oauth2.credentials import Credentials
            creds = Credentials.from_authorized_user_file(str(token_path))
            if creds.valid:
                print("  [+] Token: VALID")
            elif creds.expired and creds.refresh_token:
                print("  [~] Token: EXPIRED (will auto-refresh)")
            else:
                print("  [!] Token: INVALID (re-run authenticate.py)")
                errors += 1
        except Exception as e:
            print(f"  [!] Token: ERROR - {e}")
            errors += 1
        print()

    # Summary
    print("=" * 60)
    if errors == 0:
        print("RESULT: Setup looks good! Ready to upload.")
        print()
        print("Next steps:")
        print("  1. Render your video")
        print("  2. Run: python upload_video.py --video_path video.mp4 --title 'Title'")
    else:
        print(f"RESULT: {errors} issue(s) found. Fix them before uploading.")
        print()
        print("See SETUP_GUIDE.md for help.")
    print("=" * 60)


if __name__ == "__main__":
    main()
