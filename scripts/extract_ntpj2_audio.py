#!/usr/bin/env python3
"""
Extract NEUTRINO singing voice WAVs from .ntpj2 project files saved by
NEUTRINO調声支援ツール (v1.11+), align phrases using edit/score.xml,
normalize, and output browser-ready 16-bit PCM WAV files into audio/solfege/.
"""

import os
import struct
import sys
import wave
import zipfile
import xml.etree.ElementTree as ET
import numpy as np


def read_float32_wav(raw: bytes):
    pos = 12
    sr = 48000
    ch = 1
    bits = 32
    data_bytes = b""
    while pos + 8 <= len(raw):
        cid = raw[pos:pos+4]
        csz = struct.unpack("<I", raw[pos+4:pos+8])[0]
        chunk = raw[pos+8:pos+8+csz]
        if cid == b"fmt ":
            fmt_tag, ch, sr, _, _, bits = struct.unpack("<HHIIHH", chunk[:16])
            if fmt_tag == 3 and bits == 32:
                pass
            elif fmt_tag == 1 and bits == 16:
                arr = np.frombuffer(raw[pos+8:pos+8+csz], dtype=np.int16)
                return sr, (arr.astype(np.float32) / 32768.0)
        elif cid == b"data":
            data_bytes = chunk
        pos += 8 + csz + (csz & 1)
    samples = np.frombuffer(data_bytes, dtype=np.float32)
    if ch > 1:
        samples = samples.reshape(-1, ch).mean(axis=1)
    return sr, samples


def extract_ntpj2(ntpj_path: str, out_wav: str):
    with zipfile.ZipFile(ntpj_path) as z:
        root = ET.fromstring(z.read("edit/score.xml").decode("utf-8-sig"))
        res = int(root.attrib.get("resolution", 480))
        tempo = float(root.find(".//Tempos/Tempo").attrib["tempo"])
        sec_per_tick = 60.0 / (tempo * res)

        notes = [
            (int(n.attrib["position"]), int(n.attrib["position"]) + int(n.attrib["duration"]))
            for n in root.findall(".//Notes/Note")
        ]
        if not notes:
            raise ValueError("No notes in edit/score.xml")

        phrases = []
        cur = []
        for st, en in notes:
            if cur and st > cur[-1][1]:
                phrases.append(cur)
                cur = []
            cur.append((st, en))
        if cur:
            phrases.append(cur)

        ph_names = sorted(
            {n.split("/")[2] for n in z.namelist() if n.startswith("render/audio-cache/") and n.endswith("/audio.wav")},
            key=lambda s: int("".join(c for c in s if c.isdigit()) or 0),
        )
        if not ph_names:
            raise ValueError("No cached phrase audio.wav found inside .ntpj2")

        sr_main = 48000
        mix = np.zeros(int(np.ceil((notes[-1][1] * sec_per_tick + 1.0) * sr_main)), dtype=np.float32)
        for pn, ph in zip(ph_names, phrases):
            sr, arr = read_float32_wav(z.read(f"render/audio-cache/{pn}/audio.wav"))
            sr_main = sr
            idx0 = int(round(ph[0][0] * sec_per_tick * sr_main))
            if idx0 + len(arr) > len(mix):
                mix = np.pad(mix, (0, idx0 + len(arr) - len(mix)))
            mix[idx0:idx0 + len(arr)] += arr

        peak = float(np.max(np.abs(mix))) if len(mix) else 1.0
        if peak > 0:
            mix *= 0.89 / peak

        pcm16 = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
        with wave.open(out_wav, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(sr_main)
            w.writeframes(pcm16.tobytes())
        print(f"Extracted {out_wav} ({len(pcm16)/sr_main:.2f}s, {sr_main}Hz, {len(ph_names)} phrases)")


def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    solf_dir = os.path.join(root_dir, "audio", "solfege")
    targets = sys.argv[1:] or [
        os.path.join(solf_dir, f) for f in sorted(os.listdir(solf_dir)) if f.endswith(".ntpj2")
    ]
    for path in targets:
        base = os.path.splitext(os.path.basename(path))[0]
        extract_ntpj2(path, os.path.join(solf_dir, f"{base}.wav"))


if __name__ == "__main__":
    main()
