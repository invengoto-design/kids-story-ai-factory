import argparse, os, time, requests

GRAPH_VERSION = os.getenv("META_GRAPH_VERSION", "v23.0")
BASE = f"https://graph.facebook.com/{GRAPH_VERSION}"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--video-url", required=True)
    p.add_argument("--caption", default="")
    a = p.parse_args()
    user_id = os.environ["IG_USER_ID"]
    token = os.environ["IG_ACCESS_TOKEN"]
    # Create Reels media container. URL must be publicly fetchable by Meta.
    r = requests.post(f"{BASE}/{user_id}/media", data={
        "media_type": "REELS",
        "video_url": a.video_url,
        "caption": a.caption,
        "access_token": token
    }, timeout=60)
    r.raise_for_status()
    creation_id = r.json()["id"]
    # Poll processing status.
    for _ in range(30):
        s = requests.get(f"{BASE}/{creation_id}", params={
            "fields": "status_code,status",
            "access_token": token
        }, timeout=30)
        s.raise_for_status()
        state = s.json().get("status_code")
        print("Instagram processing:", state)
        if state == "FINISHED":
            break
        if state == "ERROR":
            raise RuntimeError(s.text)
        time.sleep(10)
    else:
        raise TimeoutError("Instagram media processing did not finish in time.")
    pub = requests.post(f"{BASE}/{user_id}/media_publish", data={
        "creation_id": creation_id,
        "access_token": token
    }, timeout=60)
    pub.raise_for_status()
    print("Published Instagram media ID:", pub.json().get("id"))

if __name__ == "__main__":
    main()
