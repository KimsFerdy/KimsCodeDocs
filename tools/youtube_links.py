# Copyright kims ferdy 2026 All Rights Reserved.

import argparse
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(HERE), "docs")
SECRET = os.path.join(HERE, "client_secret.json")
TOKEN = os.path.join(HERE, ".youtube_token.json")
SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]
MARKER = re.compile(r"(<!-- video: (?P<name>[A-Za-z0-9_\-]+) -->\n)(?P<body>.*?)(<!-- /video -->)", re.S)
EXTENSION = re.compile(r"\.(mp4|mov|mkv|webm|avi)$", re.I)


def youtube():
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError:
        sys.exit("Missing packages: python -m pip install -r tools/requirements.txt")
    creds = Credentials.from_authorized_user_file(TOKEN, SCOPES) if os.path.exists(TOKEN) else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(SECRET):
                sys.exit(f"Put the OAuth desktop client file at {SECRET} (see README.md).")
            creds = InstalledAppFlow.from_client_secrets_file(SECRET, SCOPES).run_local_server(port=0)
        with open(TOKEN, "w", encoding="utf-8") as f:
            f.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)


def channel_videos(api):
    uploads = api.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    videos = {}
    page = None
    while True:
        result = api.playlistItems().list(part="snippet", playlistId=uploads, maxResults=50, pageToken=page).execute()
        for item in result["items"]:
            title = EXTENSION.sub("", item["snippet"]["title"].strip())
            videos.setdefault(title, item["snippet"]["resourceId"]["videoId"])
        page = result.get("nextPageToken")
        if not page:
            break
    ids = list(videos.values())
    status = {}
    for start in range(0, len(ids), 50):
        for item in api.videos().list(part="status", id=",".join(ids[start:start + 50])).execute()["items"]:
            status[item["id"]] = item["status"]["privacyStatus"]
    return videos, status


def embed(video_id, title):
    return (f'<div class="kc-video"><iframe src="https://www.youtube-nocookie.com/embed/{video_id}" '
            f'title="{html.escape(title)}" loading="lazy" '
            f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>\n')


def markdown_files():
    for root, _, files in os.walk(DOCS):
        for name in files:
            if name.endswith(".md"):
                yield os.path.join(root, name)


def main():
    parser = argparse.ArgumentParser(description="Fill <!-- video: Name --> markers in the docs with embeds of the channel's videos, matched by title.")
    parser.add_argument("--dry-run", action="store_true", help="show what would change without writing")
    parser.add_argument("--list", action="store_true", help="list the channel's videos and their privacy, then stop")
    args = parser.parse_args()

    videos, status = channel_videos(youtube())
    if args.list:
        for title, video_id in sorted(videos.items()):
            print(f"{status.get(video_id, '?'):9} {title}  https://youtu.be/{video_id}")
        return

    filled, missing, private = [], [], []
    for path in markdown_files():
        text = open(path, encoding="utf-8").read()

        def replace(match):
            name = match.group("name")
            video_id = videos.get(name)
            if not video_id:
                missing.append(f"{name}  ({os.path.relpath(path, DOCS)})")
                return match.group(0)
            if status.get(video_id) == "private":
                private.append(name)
            filled.append(name)
            return match.group(1) + embed(video_id, name) + match.group(4)

        new_text = MARKER.sub(replace, text)
        if new_text != text and not args.dry_run:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new_text)

    print(f"{'Would fill' if args.dry_run else 'Filled'} {len(filled)} marker(s).")
    for name in missing:
        print(f"  no video titled  {name}")
    for name in private:
        print(f"  PRIVATE, viewers can't watch it: {name}  (set it to Unlisted in YouTube Studio)")


if __name__ == "__main__":
    main()
