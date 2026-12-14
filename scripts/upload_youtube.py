"""
SoundHack Lab — YouTube Data API v3 Uploader
Uploads an explainer MP4 to YouTube and automatically writes `youtubeId` into js/articles-data.js.
"""

import argparse
import json
import re
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def get_youtube_service(client_secrets: Path, token_path: Path):
    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not client_secrets.exists():
                raise FileNotFoundError(
                    f"OAuth client secrets not found: {client_secrets}\n"
                    "Google Cloud Console からダウンロードした JSON をこのパスに配置してください。"
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(client_secrets), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def lookup_article_meta(articles_js: Path, article_id: str) -> dict:
    """Extract title and practice from js/articles-data.js for the given article ID."""
    text = articles_js.read_text(encoding="utf-8")
    pattern = rf'id:\s*"{re.escape(article_id)}"[\s\S]*?title:\s*"([^"]+)"[\s\S]*?practice:\s*"([^"]+)"'
    m = re.search(pattern, text)
    if not m:
        return {"title": article_id, "practice": ""}
    return {"title": m.group(1), "practice": m.group(2)}


def update_articles_data_youtube_id(articles_js: Path, article_id: str, video_id: str) -> bool:
    """Insert or update youtubeId in js/articles-data.js for the given article ID."""
    text = articles_js.read_text(encoding="utf-8")
    block_re = re.compile(rf'(id:\s*"{re.escape(article_id)}"[\s\S]*?)(\n\s*\}})', re.MULTILINE)
    m = block_re.search(text)
    if not m:
        return False
    block_body = m.group(1)
    if re.search(r'youtubeId:\s*"[^"]*"', block_body):
        new_body = re.sub(r'youtubeId:\s*"[^"]*"', f'youtubeId: "{video_id}"', block_body)
    else:
        new_body = block_body.rstrip() + f',\n    youtubeId: "{video_id}"'
    updated = text[: m.start(1)] + new_body + text[m.end(1) :]
    articles_js.write_text(updated, encoding="utf-8")
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Upload MP4 to YouTube and link it in articles-data.js")
    parser.add_argument("video", type=Path, help="Path to MP4 file")
    parser.add_argument("--article", required=True, help="Article ID (e.g. article-2)")
    parser.add_argument("--title", default=None, help="Override YouTube title")
    parser.add_argument("--description", default=None, help="Override YouTube description")
    parser.add_argument("--privacy", default="unlisted", choices=["private", "unlisted", "public"])
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    articles_js = root / "js" / "articles-data.js"
    client_secrets = root / "scripts" / "client_secrets.json"
    token_path = root / "scripts" / "youtube_token.json"

    meta = lookup_article_meta(articles_js, args.article)
    title = args.title or f"{meta['title']} | SoundHack Lab"
    description = args.description or (
        f"SoundHack Lab（音の「仕組み」を解き明かす実践音楽理論）\n"
        f"{meta['practice']}\n\n"
        f"記事ページ内の実験キーボードと一緒に体験してみてください。"
    )

    youtube = get_youtube_service(client_secrets, token_path)
    body = {
        "snippet": {
            "title": title[:100],
            "description": description,
            "tags": ["SoundHack Lab", "音楽理論", "DTM", "ピアノ"],
            "categoryId": "27",
        },
        "status": {"privacyStatus": args.privacy},
    }
    media = MediaFileUpload(str(args.video), chunksize=-1, resumable=True, mimetype="video/mp4")
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Uploading... {int(status.progress() * 100)}%")

    video_id = response["id"]
    print(f"Uploaded! Video URL: https://youtu.be/{video_id}")
    if update_articles_data_youtube_id(articles_js, args.article, video_id):
        print(f"Updated js/articles-data.js ({args.article} -> {video_id})")


if __name__ == "__main__":
    main()
