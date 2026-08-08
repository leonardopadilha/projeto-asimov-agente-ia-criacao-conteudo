import json
import subprocess
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq()
ffmpeg = "ffmpeg.exe"

for creator_dir in Path("videos").iterdir():
    if not creator_dir.is_dir():
        continue

    print(f"Processando {creator_dir.name}...")
    transcriptions = {}
    for video in creator_dir.glob("*.mp4"):
        audio = video.with_suffix(".mp3")
        subprocess.run(
            [ffmpeg, "-y", "-loglevel", "error", "-i", str(video), "-vn", str(audio)],
            check=True,
        )

        with open(audio, "rb") as f:
            transcriptions[video.name] = client.audio.transcriptions.create(
                file=f, model="whisper-large-v3"
            ).text

        audio.unlink()

    Path(f"{creator_dir.name}.json").write_text(
        json.dumps(transcriptions, ensure_ascii=False, indent=2), encoding="utf-8"
    )
