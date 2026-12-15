"""
SoundHack Lab — Automated Interactive Explainer Video Generator
Features:
- Opening brand intro with synthesized Cmaj9 arpeggio jingle
- Natural Japanese neural TTS (edge-tts)
- Warm ambient BGM with automatic ducking during musical demos
- Interactive-style piano keyboard strip with per-note synchronized key lighting
"""

import argparse
import asyncio
import base64
import json
import math
import os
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

# Reading overrides so TTS never misreads 「分音符 / 分休符」 as 「ふん (minutes)」
PRONUNCIATION_MAP = [
    ("三十二分音符", "さんじゅうにぶんおんぷ"),
    ("三十二分休符", "さんじゅうにぶんきゅうふ"),
    ("十六分音符", "じゅうろくぶんおんぷ"),
    ("十六分休符", "じゅうろくぶんきゅうふ"),
    ("八分音符", "はちぶんおんぷ"),
    ("八分休符", "はちぶんきゅうふ"),
    ("四分音符", "しぶんおんぷ"),
    ("四分休符", "しぶんきゅうふ"),
    ("二分音符", "にぶんおんぷ"),
    ("二分休符", "にぶんきゅうふ"),
    ("一分音符", "いちぶんおんぷ"),
    ("一分休符", "いちぶんきゅうふ"),
]


def normalize_narration_for_tts(text: str) -> str:
    """Apply musical pronunciation rules before sending text to TTS."""
    for src, reading in PRONUNCIATION_MAP:
        text = text.replace(src, reading)
    return text

NOTE_FREQS = {
    "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00, "A3": 220.00, "B3": 246.94,
    "C4": 261.63, "C#4": 277.18, "Db4": 277.18, "D4": 293.66, "D#4": 311.13, "Eb4": 311.13,
    "E4": 329.63, "F4": 349.23, "F#4": 369.99, "Gb4": 369.99, "G4": 392.00, "G#4": 415.30,
    "Ab4": 415.30, "A4": 440.00, "A#4": 466.16, "Bb4": 466.16, "B4": 493.88,
    "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99,
}

WHITE_KEYS = [
    ("C4", "ド"), ("D4", "レ"), ("E4", "ミ"), ("F4", "ファ"),
    ("G4", "ソ"), ("A4", "ラ"), ("B4", "シ"), ("C5", "ド"),
]
BLACK_KEYS = [
    ("C#4", 0.68), ("D#4", 1.68), ("F#4", 3.68), ("G#4", 4.68), ("A#4", 5.68),
]


def synth_piano_tone(freq: float, dur_sec: float, gain: float = 0.35) -> np.ndarray:
    """Synthesize a warm piano-like tone with harmonics and exponential decay."""
    n = int(SAMPLE_RATE * dur_sec)
    t = np.arange(n, dtype=np.float64) / SAMPLE_RATE
    env = np.minimum(1.0, t / 0.015) * np.exp(-3.0 * t / max(dur_sec, 0.2))
    wave_sig = (
        1.00 * np.sin(2 * math.pi * freq * t)
        + 0.42 * np.sin(2 * math.pi * freq * 2 * t) * np.exp(-1.5 * t)
        + 0.18 * np.sin(2 * math.pi * freq * 3 * t) * np.exp(-2.8 * t)
        + 0.08 * np.sin(2 * math.pi * freq * 4 * t) * np.exp(-4.0 * t)
    )
    return (wave_sig / 1.68) * env * gain


def synth_intro_jingle() -> np.ndarray:
    """Synthesize a bright, welcoming Cmaj9 arpeggio jingle (~2.4s)."""
    notes = ["C4", "E4", "G4", "B4", "D5"]
    step_sec = 0.14
    total_sec = 2.45
    buf = np.zeros(int(SAMPLE_RATE * total_sec), dtype=np.float64)
    for idx, nname in enumerate(notes):
        tone = synth_piano_tone(NOTE_FREQS[nname], 1.8 - idx * 0.1, gain=0.22)
        start = int(idx * step_sec * SAMPLE_RATE)
        end = min(len(buf), start + len(tone))
        buf[start:end] += tone[: end - start]
    return np.clip(buf, -0.9, 0.9)


def synth_ending_jingle() -> np.ndarray:
    """Synthesize a warm resolving ending cadence (G9sus4 -> Cmaj9, ~3.0s)."""
    total_sec = 3.0
    buf = np.zeros(int(SAMPLE_RATE * total_sec), dtype=np.float64)
    for nname in ["G3", "C4", "D4", "F4", "A4"]:
        tone = synth_piano_tone(NOTE_FREQS[nname], 1.1, gain=0.14)
        buf[: len(tone)] += tone
    start = int(0.85 * SAMPLE_RATE)
    for idx, nname in enumerate(["C3", "E4", "G4", "B4", "D5"]):
        tone = synth_piano_tone(NOTE_FREQS[nname], 2.1, gain=0.16)
        s = start + int(idx * 0.05 * SAMPLE_RATE)
        end = min(len(buf), s + len(tone))
        buf[s:end] += tone[: end - s]
    return np.clip(buf, -0.9, 0.9)


def synth_ambient_bgm(total_sec: float, gain: float = 0.13) -> np.ndarray:
    """Synthesize a soft, warm electric-piano chord loop (Cmaj7 -> Am7 -> Fmaj7 -> G6)."""
    prog = [
        ["C3", "E4", "G4", "B4"],
        ["A3", "E4", "G4", "C5"],
        ["F3", "E4", "A4", "C5"],
        ["G3", "D4", "E4", "B4"],
    ]
    bar_sec = 2.4
    loop_sec = bar_sec * len(prog)
    loop_n = int(SAMPLE_RATE * loop_sec)
    loop_buf = np.zeros(loop_n, dtype=np.float64)

    for idx, chord in enumerate(prog):
        start = int(idx * bar_sec * SAMPLE_RATE)
        t = np.arange(int(SAMPLE_RATE * bar_sec), dtype=np.float64) / SAMPLE_RATE
        env = np.minimum(1.0, t / 0.18) * np.exp(-0.55 * t)
        chord_sig = np.zeros_like(t)
        for nname in chord:
            freq = NOTE_FREQS[nname]
            chord_sig += np.sin(2 * math.pi * freq * t) + 0.18 * np.sin(2 * math.pi * freq * 2 * t)
        chord_sig = (chord_sig / len(chord)) * env * gain
        end = min(loop_n, start + len(chord_sig))
        loop_buf[start:end] += chord_sig[: end - start]

    total_n = int(SAMPLE_RATE * total_sec)
    reps = math.ceil(total_n / loop_n)
    full = np.tile(loop_buf, reps)[:total_n]
    fade_n = min(int(SAMPLE_RATE * 1.2), total_n // 4)
    if fade_n > 0:
        full[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)
    return full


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
            tone = synth_piano_tone(freq, dur_sec, gain=0.38)
            start = int(idx * step_sec * SAMPLE_RATE)
            end = min(len(buf), start + len(tone))
            buf[start:end] += tone[: end - start]
        return np.clip(buf, -0.95, 0.95)
    if dtype == "chord":
        notes = demo.get("notes", [])
        dur_sec = demo.get("dur_ms", 1400) / 1000.0
        buf = np.zeros(int(SAMPLE_RATE * (dur_sec + 0.15)), dtype=np.float64)
        per_gain = 0.58 / max(1, len(notes))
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


async def _edge_tts_save(text: str, mp3_path: Path, voice: str, rate: str = "-4%", pitch: str = "-2Hz") -> None:
    communicate = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch)
    await communicate.save(str(mp3_path))


def _get_env_or_winreg(name: str) -> str | None:
    val = os.environ.get(name)
    if val:
        return val
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment") as k:
            v, _ = winreg.QueryValueEx(k, name)
            return v
    except Exception:
        return None


def tts_to_wav(
    text: str,
    out_wav: Path,
    ffmpeg_exe: str,
    voice: str = DEFAULT_VOICE,
    engine: str = "edge",
    speaker_id: int = 0,
    openai_voice: str = "coral",
    gemini_voice: str = "Kore",
) -> np.ndarray:
    """Generate Japanese narration WAV via edge-tts, Gemini TTS, OpenAI TTS, or local VOICEVOX/AivisSpeech."""
    text = normalize_narration_for_tts(text)
    if engine == "gemini":
        import urllib.request

        api_key = _get_env_or_winreg("GEMINI_API_KEY") or _get_env_or_winreg("GOOGLE_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY が環境変数に設定されていません。")
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"gemini-2.5-flash-preview-tts:generateContent?key={api_key}"
        )
        payload = json.dumps({
            "contents": [{"parts": [{"text": f"Say warmly and clearly like a friendly music theory teacher in Japanese: {text}"}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": gemini_voice}}},
            },
        }).encode("utf-8")
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=120) as resp:
            res = json.loads(resp.read().decode("utf-8"))
        pcm_b64 = res["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
        raw_wav = out_wav.with_suffix(".raw24k.wav")
        with wave.open(str(raw_wav), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(24000)
            wf.writeframes(base64.b64decode(pcm_b64))
        subprocess.run(
            [ffmpeg_exe, "-y", "-i", str(raw_wav), "-ar", str(SAMPLE_RATE), "-ac", "1", str(out_wav)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return read_wav_mono(out_wav)

    if engine == "openai":
        import urllib.request

        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY が環境変数に設定されていません。")
        payload = json.dumps({
            "model": "gpt-4o-mini-tts",
            "voice": openai_voice,
            "input": text,
            "instructions": "日本語の音楽理論チャンネルの講師として、温かく親しみやすい自然な口調で、聞き取りやすく明瞭に話してください。",
            "response_format": "mp3",
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://api.openai.com/v1/audio/speech",
            data=payload,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        raw_mp3 = out_wav.with_suffix(".mp3")
        with urllib.request.urlopen(req, timeout=45) as resp:
            raw_mp3.write_bytes(resp.read())
        subprocess.run(
            [ffmpeg_exe, "-y", "-i", str(raw_mp3), "-ar", str(SAMPLE_RATE), "-ac", "1", str(out_wav)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return read_wav_mono(out_wav)

    if engine in ("voicevox", "aivis"):
        import urllib.parse
        import urllib.request

        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        base_url = "http://localhost:10101" if engine == "aivis" else "http://localhost:50021"
        if engine == "aivis" and speaker_id == 0:
            with opener.open(f"{base_url}/speakers", timeout=5) as resp:
                speakers = json.loads(resp.read().decode("utf-8"))
                if speakers and speakers[0].get("styles"):
                    speaker_id = speakers[0]["styles"][0]["id"]
        q_url = f"{base_url}/audio_query?text={urllib.parse.quote(text)}&speaker={speaker_id}"
        req = urllib.request.Request(q_url, data=b"", method="POST")
        with opener.open(req, timeout=30) as resp:
            query_json = resp.read()
        s_url = f"{base_url}/synthesis?speaker={speaker_id}"
        s_req = urllib.request.Request(
            s_url, data=query_json, headers={"Content-Type": "application/json"}, method="POST"
        )
        raw_wav = out_wav.with_suffix(".raw.wav")
        with opener.open(s_req, timeout=60) as resp:
            raw_wav.write_bytes(resp.read())
        subprocess.run(
            [ffmpeg_exe, "-y", "-i", str(raw_wav), "-ar", str(SAMPLE_RATE), "-ac", "1", str(out_wav)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return read_wav_mono(out_wav)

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


def build_piano_svg(active_notes: list[str], label: str = "Experiment Keyboard") -> str:
    """Render an interactive-style 1-octave+ SVG keyboard with lit active notes."""
    active_set = set(active_notes or [])
    key_w = 72
    total_w = key_w * len(WHITE_KEYS)
    whites = []
    for i, (note, jp) in enumerate(WHITE_KEYS):
        x = i * key_w
        is_on = note in active_set
        fill = "#fef3c7" if is_on else "#ffffff"
        stroke = "#b45309" if is_on else "#cbd5e1"
        sw = "3" if is_on else "1.5"
        text_fill = "#b45309" if is_on else "#64748b"
        whites.append(
            f'<rect x="{x}" y="0" width="{key_w - 4}" height="128" rx="6" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<text x="{x + (key_w - 4)/2}" y="112" font-size="16" font-weight="700" '
            f'text-anchor="middle" fill="{text_fill}">{jp}</text>'
        )
    blacks = []
    for note, pos in BLACK_KEYS:
        x = pos * key_w
        is_on = note in active_set
        fill = "#b45309" if is_on else "#1e293b"
        blacks.append(
            f'<rect x="{x}" y="0" width="40" height="76" rx="5" fill="{fill}"/>'
        )
    return (
        f'<div class="piano-strip">'
        f'<div class="piano-strip-label">{label}</div>'
        f'<svg viewBox="0 0 {total_w} 132" width="{total_w}" height="132" xmlns="http://www.w3.org/2000/svg">'
        f'{"".join(whites)}{"".join(blacks)}</svg></div>'
    )


def build_intro_html(title: str) -> str:
    """Build 1920x1080 opening intro card."""
    keyboard_svg = build_piano_svg(["C4", "E4", "G4", "B4", "C5"], "INTERACTIVE MUSIC THEORY")
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1920px; height: 1080px;
    font-family: "Yu Gothic UI", "Meiryo", sans-serif;
    background: radial-gradient(circle at 25% 20%, #1e293b 0%, #0f172a 75%);
    color: #f8fafc;
    display: flex; flex-direction: column; justify-content: center; align-items: center;
    gap: 34px; padding: 80px; text-align: center;
  }}
  .pill {{
    font-size: 20px; font-weight: 700; letter-spacing: 0.18em;
    color: #fbbf24; border: 1.5px solid rgba(251, 191, 36, 0.45);
    padding: 10px 26px; border-radius: 999px; background: rgba(251, 191, 36, 0.08);
  }}
  .brand {{ font-size: 84px; font-weight: 800; letter-spacing: 0.03em; }}
  .brand span {{ color: #f59e0b; }}
  .title {{ font-size: 38px; font-weight: 600; color: #cbd5e1; max-width: 1300px; line-height: 1.4; }}
  .piano-strip {{
    margin-top: 12px; background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.14); border-radius: 16px; padding: 18px 28px;
  }}
  .piano-strip-label {{
    font-size: 14px; letter-spacing: 0.16em; color: #94a3b8; font-weight: 700; margin-bottom: 10px;
  }}
</style>
</head>
<body>
  <div class="pill">INTERACTIVE SOUND &amp; THEORY</div>
  <div class="brand">Sound<span>Hack</span> Lab</div>
  <div class="title">{title}</div>
  {keyboard_svg}
</body>
</html>"""


def build_ending_html() -> str:
    """Build 1920x1080 closing ending card."""
    keyboard_svg = build_piano_svg(["C4", "E4", "G4", "B4", "C5"], "TRY IT ON THE SITE")
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1920px; height: 1080px;
    font-family: "Yu Gothic UI", "Meiryo", sans-serif;
    background: radial-gradient(circle at 75% 80%, #1e293b 0%, #0f172a 75%);
    color: #f8fafc;
    display: flex; flex-direction: column; justify-content: center; align-items: center;
    gap: 36px; padding: 64px; text-align: center;
  }}
  .cta-badge {{
    font-size: 26px; font-weight: 700; letter-spacing: 0.14em;
    color: #fbbf24; border: 2px solid rgba(251, 191, 36, 0.5);
    padding: 12px 32px; border-radius: 999px; background: rgba(251, 191, 36, 0.1);
  }}
  .headline {{ font-size: 72px; font-weight: 800; line-height: 1.3; }}
  .sub {{ font-size: 36px; color: #cbd5e1; font-weight: 500; }}
  .brand {{ font-size: 42px; font-weight: 800; color: #94a3b8; margin-top: 8px; }}
  .brand span {{ color: #f59e0b; }}
  .piano-strip {{
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.16); border-radius: 18px; padding: 20px 32px;
  }}
  .piano-strip-label {{
    font-size: 16px; letter-spacing: 0.16em; color: #94a3b8; font-weight: 700; margin-bottom: 12px;
  }}
</style>
</head>
<body>
  <div class="cta-badge">PRACTICE ON SOUNDHACK LAB</div>
  <div class="headline">記事内の実験キーボードで<br>音を確かめてみよう！</div>
  <div class="sub">基礎と仕組みがつながると、音楽はもっと自由になる</div>
  {keyboard_svg}
  <div class="brand">Sound<span>Hack</span> Lab</div>
</body>
</html>"""


def build_slide_html(
    scene: dict, project_root: Path, index: int, total: int, active_notes: list[str] | None = None
) -> str:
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

    notes_to_show = active_notes if active_notes is not None else scene.get("piano_highlight")
    piano_block = ""
    if notes_to_show is not None:
        piano_block = build_piano_svg(notes_to_show, "Experiment Keyboard（鳴っている音）")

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
    padding: 30px 56px 26px;
  }}
  .top-bar {{
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 2px solid #e2e8f0; padding-bottom: 12px;
  }}
  .brand {{ font-size: 32px; font-weight: 800; letter-spacing: 0.04em; color: #0f172a; }}
  .brand span {{ color: #b45309; }}
  .kicker {{ font-size: 24px; font-weight: 700; letter-spacing: 0.08em; color: #64748b; }}
  .main {{
    flex: 1; display: flex; flex-direction: column; justify-content: space-evenly; gap: 18px;
    padding: 10px 0;
  }}
  h1 {{ font-size: 68px; line-height: 1.2; font-weight: 800; color: #0f172a; }}
  .body-text {{ font-size: 40px; line-height: 1.5; color: #1e293b; width: 100%; }}
  .body-text strong {{ color: #b45309; }}
  .visual-row {{
    display: flex; align-items: stretch; justify-content: space-between; gap: 28px; width: 100%;
  }}
  .score-card {{
    flex: 1; background: #ffffff; border: 2px solid #cbd5e1; border-radius: 20px;
    padding: 24px 32px; display: flex; justify-content: center; align-items: center;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
  }}
  .score-card img {{ width: 100%; max-height: 360px; object-fit: contain; }}
  .piano-strip {{
    background: #ffffff; border: 2px solid #cbd5e1; border-radius: 20px;
    padding: 20px 26px; display: flex; flex-direction: column; justify-content: center; align-items: center;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
  }}
  .piano-strip-label {{
    font-size: 18px; font-weight: 700; color: #64748b; letter-spacing: 0.06em; margin-bottom: 12px;
  }}
  .subtitle-bar {{
    background: rgba(15, 23, 42, 0.94); color: #f8fafc;
    border-radius: 16px; padding: 20px 34px;
    display: flex; justify-content: space-between; align-items: center; gap: 24px;
  }}
  .subtitle-text {{ font-size: 34px; font-weight: 700; line-height: 1.38; }}
  .page-num {{ font-size: 24px; color: #94a3b8; font-weight: 700; white-space: nowrap; }}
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
    <div class="visual-row">
      {img_block}
      {piano_block}
    </div>
  </div>
  <div class="subtitle-bar">
    <div class="subtitle-text">{subtitle}</div>
    <div class="page-num">{index} / {total}</div>
  </div>
</body>
</html>"""


def make_still_clip(ffmpeg_exe: str, png_path: Path, dur_sec: float, out_mp4: Path) -> None:
    """Create a silent video clip from a still PNG."""
    subprocess.run(
        [
            ffmpeg_exe, "-y",
            "-loop", "1", "-t", f"{dur_sec:.3f}", "-i", str(png_path),
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "30",
            str(out_mp4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def generate_video(
    script_path: Path,
    output_path: Path,
    project_root: Path,
    voice: str = DEFAULT_VOICE,
    tts_engine: str = "edge",
    speaker_id: int = 0,
    openai_voice: str = "coral",
    gemini_voice: str = "Kore",
    bgm_gain: float = 0.13,
) -> None:
    data = json.loads(script_path.read_text(encoding="utf-8"))
    scenes = data.get("scenes", [])
    if not scenes:
        raise ValueError("No scenes found in script JSON.")

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        video_clips = []
        audio_segments = []
        duck_ranges = []
        cursor_sec = 0.0

        # 1. Generate all narration tracks before starting Playwright
        narration_tracks = []
        for idx, scene in enumerate(scenes, start=1):
            narration_wav = tmp_dir / f"narration_{idx:02d}.wav"
            narration_tracks.append(
                tts_to_wav(
                    scene.get("narration", ""),
                    narration_wav,
                    ffmpeg_exe,
                    voice=voice,
                    engine=tts_engine,
                    speaker_id=speaker_id,
                    openai_voice=openai_voice,
                    gemini_voice=gemini_voice,
                )
            )

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1920, "height": 1080})

            # 2. Opening Intro with Cmaj9 jingle
            intro_png = tmp_dir / "intro.png"
            page.set_content(build_intro_html(data.get("title", "")), wait_until="load")
            page.screenshot(path=str(intro_png))
            intro_audio = synth_intro_jingle()
            intro_dur = len(intro_audio) / SAMPLE_RATE
            intro_mp4 = tmp_dir / "intro.mp4"
            make_still_clip(ffmpeg_exe, intro_png, intro_dur, intro_mp4)
            video_clips.append(intro_mp4)
            audio_segments.append(intro_audio)
            duck_ranges.append((cursor_sec, cursor_sec + intro_dur))
            cursor_sec += intro_dur

            # 3. Main Scenes with synchronized piano key animations
            for idx, scene in enumerate(scenes, start=1):
                narration_samples = narration_tracks[idx - 1]
                lead_sil = np.zeros(int(SAMPLE_RATE * 0.25), dtype=np.float64)
                nar_dur = (len(lead_sil) + len(narration_samples)) / SAMPLE_RATE

                base_png = tmp_dir / f"scene_{idx:02d}_base.png"
                page.set_content(build_slide_html(scene, project_root, idx, len(scenes)), wait_until="load")
                page.screenshot(path=str(base_png))

                demo = scene.get("audio_demo")
                if not demo:
                    tail_sil = np.zeros(int(SAMPLE_RATE * 0.45), dtype=np.float64)
                    seg_audio = np.concatenate([lead_sil, narration_samples, tail_sil])
                    seg_dur = len(seg_audio) / SAMPLE_RATE
                    seg_mp4 = tmp_dir / f"scene_{idx:02d}.mp4"
                    make_still_clip(ffmpeg_exe, base_png, seg_dur, seg_mp4)
                    video_clips.append(seg_mp4)
                    audio_segments.append(seg_audio)
                    cursor_sec += seg_dur
                    continue

                # Narration part (before demo)
                gap_sil = np.zeros(int(SAMPLE_RATE * 0.30), dtype=np.float64)
                pre_audio = np.concatenate([lead_sil, narration_samples, gap_sil])
                pre_dur = len(pre_audio) / SAMPLE_RATE
                pre_mp4 = tmp_dir / f"scene_{idx:02d}_pre.mp4"
                make_still_clip(ffmpeg_exe, base_png, pre_dur, pre_mp4)
                video_clips.append(pre_mp4)
                audio_segments.append(pre_audio)
                cursor_sec += pre_dur

                # Musical demo part (duck BGM + animate piano keys!)
                demo_audio = synth_demo_audio(demo)
                tail_sil = np.zeros(int(SAMPLE_RATE * 0.45), dtype=np.float64)
                demo_full_audio = np.concatenate([demo_audio, tail_sil])
                demo_total_dur = len(demo_full_audio) / SAMPLE_RATE
                duck_ranges.append((cursor_sec, cursor_sec + demo_total_dur))

                if demo.get("type") == "sequence":
                    notes = demo.get("notes", [])
                    step_sec = demo.get("step_ms", 480) / 1000.0
                    for n_idx, note in enumerate(notes):
                        step_dur = step_sec if n_idx < len(notes) - 1 else max(0.2, demo_total_dur - step_sec * (len(notes) - 1))
                        note_png = tmp_dir / f"scene_{idx:02d}_n{n_idx}.png"
                        page.set_content(
                            build_slide_html(scene, project_root, idx, len(scenes), active_notes=[note]),
                            wait_until="load",
                        )
                        page.screenshot(path=str(note_png))
                        note_mp4 = tmp_dir / f"scene_{idx:02d}_n{n_idx}.mp4"
                        make_still_clip(ffmpeg_exe, note_png, step_dur, note_mp4)
                        video_clips.append(note_mp4)
                else:
                    chord_png = tmp_dir / f"scene_{idx:02d}_chord.png"
                    page.set_content(
                        build_slide_html(scene, project_root, idx, len(scenes), active_notes=demo.get("notes", [])),
                        wait_until="load",
                    )
                    page.screenshot(path=str(chord_png))
                    chord_mp4 = tmp_dir / f"scene_{idx:02d}_chord.mp4"
                    make_still_clip(ffmpeg_exe, chord_png, demo_total_dur, chord_mp4)
                    video_clips.append(chord_mp4)

                audio_segments.append(demo_full_audio)
                cursor_sec += demo_total_dur

            # 4. Closing Ending Card with resolving cadence
            ending_png = tmp_dir / "ending.png"
            page.set_content(build_ending_html(), wait_until="load")
            page.screenshot(path=str(ending_png))
            ending_audio = synth_ending_jingle()
            ending_dur = len(ending_audio) / SAMPLE_RATE
            ending_mp4 = tmp_dir / "ending.mp4"
            make_still_clip(ffmpeg_exe, ending_png, ending_dur, ending_mp4)
            video_clips.append(ending_mp4)
            audio_segments.append(ending_audio)
            duck_ranges.append((cursor_sec, cursor_sec + ending_dur))
            cursor_sec += ending_dur

            browser.close()

        # 4. Mix foreground audio + ducked ambient BGM
        fg_audio = np.concatenate(audio_segments)
        bgm = synth_ambient_bgm(len(fg_audio) / SAMPLE_RATE, gain=bgm_gain)
        if len(bgm) < len(fg_audio):
            bgm = np.pad(bgm, (0, len(fg_audio) - len(bgm)))
        elif len(bgm) > len(fg_audio):
            bgm = bgm[: len(fg_audio)]
        for s_sec, e_sec in duck_ranges:
            s_i = max(0, int(s_sec * SAMPLE_RATE))
            e_i = min(len(bgm), int(e_sec * SAMPLE_RATE))
            bgm[s_i:e_i] *= 0.12
        mixed_wav = tmp_dir / "mixed.wav"
        write_wav_mono(mixed_wav, np.clip(fg_audio + bgm, -0.95, 0.95))

        # 5. Concat silent video clips and mux with mixed audio
        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text(
            "\n".join(f"file '{str(c).replace(chr(92), '/')}'" for c in video_clips),
            encoding="utf-8",
        )
        silent_mp4 = tmp_dir / "silent.mp4"
        subprocess.run(
            [ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(silent_mp4)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            [
                ffmpeg_exe, "-y",
                "-i", str(silent_mp4), "-i", str(mixed_wav),
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                str(output_path),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("script", type=Path, help="Path to scene JSON script")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output MP4 path")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help="edge-tts voice (e.g. ja-JP-NanamiNeural, ja-JP-KeitaNeural)")
    parser.add_argument("--tts-engine", default="edge", choices=["edge", "gemini", "openai", "voicevox", "aivis"], help="TTS engine")
    parser.add_argument("--speaker-id", type=int, default=0, help="Speaker ID for voicevox/aivis")
    parser.add_argument("--openai-voice", default="coral", help="OpenAI TTS voice (e.g. coral, sage, nova, alloy)")
    parser.add_argument("--gemini-voice", default="Kore", help="Gemini TTS voice (e.g. Kore, Aoede, Puck, Charon)")
    parser.add_argument("--bgm-gain", type=float, default=0.13, help="Ambient BGM volume (default: 0.13)")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    generate_video(
        args.script,
        args.output,
        root,
        voice=args.voice,
        tts_engine=args.tts_engine,
        speaker_id=args.speaker_id,
        openai_voice=args.openai_voice,
        gemini_voice=args.gemini_voice,
        bgm_gain=args.bgm_gain,
    )
    print(f"Generated: {args.output}")
