import argparse, os, time
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

def youtube_client():
    creds = None
    token_file = Path("youtube_token.json")
    if token_file.exists():
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
        creds = flow.run_console()
    token_file.write_text(creds.to_json())
    return build("youtube", "v3", credentials=creds)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--made-for-kids", action="store_true")
    p.add_argument("--privacy", choices=["private","unlisted","public"], default="private")
    a = p.parse_args()
    yt = youtube_client()
    body = {
        "snippet": {"title": a.title[:100], "description": a.description,
                    "categoryId": "1", "tags": ["kids stories","kindness","storytelling"]},
        "status": {"privacyStatus": a.privacy,
                   "selfDeclaredMadeForKids": bool(a.made_for_kids)}
    }
    media = MediaFileUpload(a.video, chunksize=-1, resumable=True, mimetype="video/mp4")
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        status, response = req.next_chunk()
        if status: print(f"Upload progress: {int(status.progress()*100)}%")
    print("Uploaded video ID:", response["id"])

if __name__ == "__main__":
    main()
