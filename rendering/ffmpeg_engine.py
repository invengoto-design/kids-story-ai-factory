from pathlib import Path
import subprocess, shutil

def run(cmd):
    subprocess.run(cmd, check=True)

def render_episode(scene_dir, audio_path, output_path, width=1920, height=1080, fps=24):
    if not shutil.which("ffmpeg"):
        raise RuntimeError("FFmpeg not found. Install ffmpeg first.")
    scene_dir = Path(scene_dir)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # 25 still scenes x 12 seconds = 300 seconds, then narration is mixed/looped safely.
    inputs = sorted(scene_dir.glob("scene_*.jpg"))
    if not inputs: raise RuntimeError("No scene images found")
    concat = output_path.parent / "scenes.txt"
    with concat.open("w") as f:
        for img in inputs:
            f.write(f"file '{img.resolve()}'\n")
            f.write("duration 12\n")
        f.write(f"file '{inputs[-1].resolve()}'\n")
    silent = output_path.with_name("silent.mp4")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat),
         "-vf",f"scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,format=yuv420p",
         "-r",str(fps),"-t","300","-c:v","libx264","-preset","veryfast","-crf","25",str(silent)])
    # Narration is looped only if shorter than five minutes; silence is padded if longer audio.
    run(["ffmpeg","-y","-i",str(silent),"-i",str(audio_path),
         "-filter_complex","[1:a]apad,atrim=0:300[a]","-map","0:v:0","-map","[a]",
         "-c:v","copy","-c:a","aac","-b:a","128k","-shortest","-t","300",str(output_path)])
    silent.unlink(missing_ok=True)
    return str(output_path)

def render_vertical(source, output):
    # Reframe center crop to 9:16. This starter uses a center crop; review framing.
    run(["ffmpeg","-y","-i",str(source),"-vf",
         "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
         "-c:v","libx264","-preset","veryfast","-crf","25","-c:a","aac","-b:a","128k",
         "-t","60",str(output)])
    return str(output)
