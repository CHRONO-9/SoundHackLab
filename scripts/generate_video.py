"""
SoundHack Lab — Automated Explainer Video Generator
Renders 1920x1080 slides via Playwright, synthesizes musical demos via NumPy,
generates Japanese narration via Windows SAPI, and assembles MP4 via FFmpeg.
"""

import argparse
import asyncio
import base64
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import numpy as np
from playwright.sync_api import sync_playwright

SAMPLE_RATE = 44100
DEFAULT_VOICE = "ja-JP-NanamiNeural"

NOTE_FREQS = {
    "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00, "A3": 220.00, "B3": 246.94,
    "C4": 261.63, "C#4": 277.18, "Db4": 277.18, "D4": 293.66, "D#4": 311.13, "Eb4": 311.13,
    "E4": 329.63, "F4": 349.23, "F#4": 369.99, "Gb4": 369.99, "G4": 392.00, "G#4": 415.30,
    "Ab4": 415.30, "A4": 440.00, "A#4": 466.16, "Bb4": 466.16, "B4": 493.88,
    "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99,
}


def synth_piano_tone(freq: float, dur_sec: float, gain: float = 0.35) -> np.ndarray:
    """Synthesize a warm piano-like tone with harmonics and exponential decay."""
    n = int(SAMPLE_RATE * dur_sec)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.015) * np.exp(-3.2 * t / max(dur_sec, 0.2))
    wave_sig = (
        1.00 * np.sin(2 * math.pi * freq * t)
        + 0.42 * np.sin(2 * math.pi * freq * 2 * t) * np.exp(-1.5 * t)
        + 0.18 * np.sin(2 * math.pi * freq * 3 * t) * np.exp(-2.8 * t)
        + 0.08 * np.sin(2 * math.pi * freq * 4 * t) * np.exp(-4.0 * t)
    )
    return (wave_sig / 1.68) * env * gain


def synth_demo_audio(demo: dict) -> np.ndarray:
    """Render a musical demo dict ('sequence' or 'chord') to float64 mono audio."""
    dtype = demo.get("type")
    if dtype == "sequence":
        notes = demo.get("notes", [])
        step_sec = demo.get("step_ms", 480) / 1000.0
        dur_sec = demo.get("dur_ms", 650) / 1000.0
        total_sec = max(0.2, (len(notes) - 1) * step_sec + dur_sec + 0.15)
        buf = np.zeros(int(SAMPLE_RATE * total_sec), dtype=np.float64)
        for idx, note in enumerate(notes):
            freq = NOTE_FREQS.get(note)
            if not freq:
                continue
            tone = synth_piano_tone(freq, dur_sec, gain=0.35)
            start = int(idx * step_sec * SAMPLE_RATE)
            end = min(len(buf), start + len(tone))
            buf[start:end] += tone[: end - start]
        return np.clip(buf, -0.95, 0.95)
    if dtype == "chord":
        notes = demo.get("notes", [])
        dur_sec = demo.get("dur_ms", 1400) / 1000.0
        buf = np.zeros(int(SAMPLE_RATE * (dur_sec + 0.15)), dtype=np.float64)
        per_gain = 0.55 / max(1, len(notes))
        for note in notes:
            freq = NOTE_FREQS.get(note)
            if not freq:
                continue
            tone = synth_piano_tone(freq, dur_sec, gain=per_gain)
            buf[: len(tone)] += tone
        return np.clip(buf, -0.95, 0.95)
    return np.zeros(0, dtype=np.float64)


def write_wav_mono(path: Path, samples: np.ndarray) -> None:
    """Write float64 [-1, 1] mono samples to 44.1kHz 16-bit WAV."""
    pcm = (np.clip(samples, -1.0, 1.0) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def read_wav_mono(path: Path) -> np.ndarray:
    """Read a 16-bit PCM WAV file into float64 [-1, 1] mono."""
    with wave.open(str(path), "rb") as wf:
        raw = wf.readframes(wf.getnframes())
        arr = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
        if wf.getnchannels() == 2:
            arr = arr.reshape(-1, 2).mean(axis=1)
        return arr


async def _edge_tts_save(text: str, mp3_path: Path, voice: str, rate: str = "+0%") -> None:
    communicate = edge_tts.Communicate(text, voice=voice, rate=rate)
    await communicate.save(str(mp3_path))


def tts_to_wav(text: str, out_wav: Path, ffmpeg_exe: str, voice: str = DEFAULT_VOICE) -> np.ndarray:
    """Generate natural Japanese narration WAV via edge-tts neural voice."""
    raw_mp3 = out_wav.with_suffix(".mp3")
    asyncio.run(_edge_tts_save(text, raw_mp3, voice=voice))
    subprocess.run(
        [ffmpeg_exe, "-y", "-i", str(raw_mp3), "-ar", str(SAMPLE_RATE), "-ac", "1", str(out_wav)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return read_wav_mono(out_wav)


def image_to_data_uri(img_path: Path) -> str:
    """Encode an image file as a base64 data URI for self-contained HTML rendering."""
    ext = img_path.suffix.lower().lstrip(".") or "png"
    b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:image/{ext};base64,{b64}"


def build_slide_html(scene: dict, project_root: Path, index: int, total: int) -> str:
    """Build 1920x1080 HTML for a single video scene."""
    kicker = scene.get("kicker", "SOUNDHACK LAB")
    heading = scene.get("heading", "")
    body_html = scene.get("body_html", "")
    subtitle = scene.get("subtitle", "")
    img_rel = scene.get("image")
    img_block = ""
    if img_rel:
        img_path = project_root / img_rel
        if img_path.exists():
            uri = image_to_data_uri(img_path)
            img_block = f'<div class="score-card"><img src="{uri}" alt=""></div>'

    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1920px; height: 1080px;
    font-family: "Yu Gothic UI", "Meiryo", sans-serif;
    background: linear-gradient(135deg, #f8fafc 0%, #eef2f6 100%);
    color: #18181b;
    display: flex; flex-direction: column; justify-content: space-between;
    padding: 56px 84px 48px;
  }}
  .top-bar {{
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 2px solid #e2e8f0; padding-bottom: 18px;
  }}
  .brand {{ font-size: 30px; font-weight: 800; letter-spacing: 0.04em; color: #0f172a; }}
  .brand span {{ color: #b45309; }}
  .kicker {{ font-size: 22px; font-weight: 700; letter-spacing: 0.1em; color: #64748b; }}
  .main {{
    flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 32px;
    padding: 24px 0;
  }}
  h1 {{ font-size: 56px; line-height: 1.28; font-weight: 800; color: #0f172a; }}
  .body-text {{ font-size: 32px; line-height: 1.65; color: #334155; max-width: 1620px; }}
  .body-text strong {{ color: #b45309; }}
  .score-card {{
    background: #ffffff; border: 2px solid #cbd5e1; border-radius: 18px;
    padding: 28px 36px; display: flex; justify-content: center; align-items: center;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
  }}
  .score-card img {{ max-width: 100%; max-height: 360px; height: auto; }}
  .subtitle-bar {{
    background: rgba(15, 23, 42, 0.9); color: #f8fafc;
    border-radius: 14px; padding: 20px 32px;
    display: flex; justify-content: space-between; align-items: center; gap: 24px;
  }}
  .subtitle-text {{ font-size: 28px; font-weight: 600; line-height: 1.45; }}
  .page-num {{ font-size: 20px; color: #94a3b8; font-weight: 700; white-space: nowrap; }}
</style>
</head>
<body>
  <div class="top-bar">
    <div class="brand">Sound<span>Hack</span> Lab</div>
    <div class="kicker">{kicker}</div>
  </div>
  <div class="main">
    <h1>{heading}</h1>
    {f'<div class="body-text">{body_html}</div>' if body_html else ''}
    {img_block}
  </div>
  <div class="subtitle-bar">
    <div class="subtitle-text">{subtitle}</div>
    <div class="page-num">{index} / {total}</div>
  </div>
</body>
</html>"""


def generate_video(script_path: Path, output_path: Path, project_root: Path, voice: str = DEFAULT_VOICE) -> None:
    data = json.loads(script_path.read_text(encoding="utf-8"))
    scenes = data.get("scenes", [])
    if not scenes:
        raise ValueError("No scenes found in script JSON.")

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        clip_paths = []

        # Generate all neural TTS narration tracks before starting Playwright's event loop
        narration_tracks = []
        for idx, scene in enumerate(scenes, start=1):
            narration_wav = tmp_dir / f"narration_{idx:02d}.wav"
            narration_tracks.append(
                tts_to_wav(scene.get("narration", ""), narration_wav, ffmpeg_exe, voice=voice)
            )

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1920, "height": 1080})

            for idx, scene in enumerate(scenes, start=1):
                slide_png = tmp_dir / f"scene_{idx:02d}.png"
                html = build_slide_html(scene, project_root, idx, len(scenes))
                page.set_content(html, wait_until="load")
                page.screenshot(path=str(slide_png))

                narration_samples = narration_tracks[idx - 1]

                chunks = [np.zeros(int(SAMPLE_RATE * 0.25), dtype=np.float64), narration_samples]
                if scene.get("audio_demo"):
                    demo_samples = synth_demo_audio(scene["audio_demo"])
                    if len(demo_samples) > 0:
                        chunks.append(np.zeros(int(SAMPLE_RATE * 0.35), dtype=np.float64))
                        chunks.append(demo_samples)
                chunks.append(np.zeros(int(SAMPLE_RATE * 0.45), dtype=np.float64))

                scene_wav = tmp_dir / f"scene_{idx:02d}.wav"
                write_wav_mono(scene_wav, np.concatenate(chunks))

                scene_mp4 = tmp_dir / f"scene_{idx:02d}.mp4"
                subprocess.run(
                    [
                        ffmpeg_exe, "-y",
                        "-loop", "1", "-i", str(slide_png),
                        "-i", str(scene_wav),
                        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-shortest",
                        str(scene_mp4),
                    ],
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                clip_paths.append(scene_mp4)

            browser.close()

        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text(
            "\n".join(f"file '{str(c).replace(chr(92), '/')}'" for c in clip_paths),
            encoding="utf-8",
        )
        subprocess.run(
            [
                ffmpeg_exe, "-y",
                "-f", "concat", "-safe", "0", "-i", str(concat_txt),
                "-c", "copy", str(output_path),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("script", type=Path, help="Path to scene JSON script")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output MP4 path")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="edge-tts voice (e.g. ja-JP-NanamiNeural, ja-JP-KeitaNeural)")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    generate_video(args.script, args.output, root, voice=args.voice)
    print(f"Generated: {args.output}")
