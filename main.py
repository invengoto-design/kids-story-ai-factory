import argparse, json, os, shutil
from pathlib import Path
from agents.story_agent import build_story, save_story
from generation.illustrator import create_all
from generation.audio import make_audio
from rendering.ffmpeg_engine import render_episode, render_vertical
from storage.hf_store import upload_folder

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode-id", required=True)
    ap.add_argument("--theme", default="kindness")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--upload-hf", action="store_true")
    args = ap.parse_args()
    out = Path("output") / args.episode_id
    out.mkdir(parents=True, exist_ok=True)
    story = build_story(args.episode_id, args.theme)
    save_story(story, str(out))
    create_all(story, str(out))
    print("Story and illustrated scenes created:", out)
    if args.render:
        audio = make_audio(str(out / "narration.txt"), str(out / "narration.mp3"))
        video = render_episode(out / "scenes", audio, out / "episode.mp4")
        render_vertical(video, out / "instagram_reel.mp4")
        print("Rendered:", video)
    if args.upload_hf:
        print(upload_folder(str(out), f"episodes/{args.episode_id}"))

if __name__ == "__main__":
    main()
