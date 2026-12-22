from pathlib import Path
import subprocess, shutil

def make_audio(text_file, output_mp3):
    exe = shutil.which("espeak-ng") or shutil.which("espeak")
    if not exe:
        raise RuntimeError("espeak-ng not installed. Install with: apt-get install espeak-ng")
    text = Path(text_file).read_text(encoding="utf-8")
    # Generate WAV first; FFmpeg converts it to MP3.
    wav = str(Path(output_mp3).with_suffix(".wav"))
    subprocess.run([exe, "-v", "en-us", "-s", "138", "-p", "48", "-f", text_file, "-w", wav], check=True)
    subprocess.run(["ffmpeg", "-y", "-i", wav, "-codec:a", "libmp3lame", "-q:a", "4", output_mp3],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_mp3
