#!/usr/bin/env python3
"""
Extract compact melody + chord + movable-Do playback data from
scores/leadsheets_solfege/*.musicxml into js/leadsheets-playback.js
for real-time Web Audio playback and live solfege highlighting.
"""

import json
import os
import xml.etree.ElementTree as ET

STEP_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
CHORD_INTERVALS = {
    "major": [0, 4, 7],
    "minor": [0, 3, 7],
    "dominant": [0, 4, 7, 10],
    "minor-seventh": [0, 3, 7, 10],
    "major-seventh": [0, 4, 7, 11],
    "diminished": [0, 3, 6],
    "suspended-fourth": [0, 5, 7],
}


def extract_song_playback(xml_path: str) -> dict:
    tree = ET.parse(xml_path)
    root = tree.getroot()
    divisions = int(root.findtext(".//attributes/divisions") or 24)
    tempo = int(float(root.findtext(".//sound[@tempo]") or 100))
    if root.find(".//sound") is not None and "tempo" in root.find(".//sound").attrib:
        tempo = int(float(root.find(".//sound").attrib["tempo"]))
    beats = int(root.findtext(".//time/beats") or 4)
    beat_type = int(root.findtext(".//time/beat-type") or 4)

    notes = []  # [onset_beat, dur_beat, midi, solfege]
    chords = []  # [onset_beat, chord_name, root_pc, intervals]

    cur_div = 0
    for measure in root.findall(".//measure"):
        for child in measure:
            if child.tag == "harmony":
                rs = child.findtext("root/root-step")
                ra = int(child.findtext("root/root-alter") or 0)
                kind_el = child.find("kind")
                kind_val = kind_el.text if kind_el is not None else "major"
                kind_txt = kind_el.attrib.get("text", "") if kind_el is not None else ""
                acc = "#" if ra == 1 else ("b" if ra == -1 else "")
                cname = f"{rs}{acc}{kind_txt}"
                rpc = (STEP_PC.get(rs, 0) + ra) % 12
                ivs = CHORD_INTERVALS.get(kind_val, [0, 4, 7])
                onset = round(cur_div / divisions, 3)
                if not chords or chords[-1][0] != onset:
                    chords.append([onset, cname, rpc, ivs])
                else:
                    chords[-1] = [onset, cname, rpc, ivs]
            elif child.tag == "note":
                dur = int(child.findtext("duration") or 0)
                if child.find("rest") is None:
                    step = child.findtext("pitch/step")
                    alter = int(child.findtext("pitch/alter") or 0)
                    octave = int(child.findtext("pitch/octave") or 4)
                    midi = (octave + 1) * 12 + STEP_PC.get(step, 0) + alter
                    has_stop = any(t.attrib.get("type") == "stop" for t in child.findall("tie"))
                    solf = child.findtext("lyric/text") or ""
                    if has_stop and notes and notes[-1][2] == midi:
                        # Merge tied continuation smoothly into previous note
                        notes[-1][1] = round(notes[-1][1] + dur / divisions, 3)
                    else:
                        notes.append([round(cur_div / divisions, 3), round(dur / divisions, 3), midi, solf])
                cur_div += dur

    total_beats = round(cur_div / divisions, 3)
    return {
        "t": tempo,
        "b": beats,
        "bt": beat_type,
        "len": total_beats,
        "n": notes,
        "c": chords,
    }


def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    in_dir = os.path.join(root_dir, "scores", "leadsheets_solfege")
    out_js = os.path.join(root_dir, "js", "leadsheets-playback.js")

    data = {}
    for fn in sorted(os.listdir(in_dir)):
        if not fn.endswith(".musicxml"):
            continue
        sid = fn[:-9]
        data[sid] = extract_song_playback(os.path.join(in_dir, fn))

    with open(out_js, "w", encoding="utf-8") as f:
        f.write("// Compact playback data (melody, chords, movable-Do labels) for 100 PD leadsheets\n")
        f.write("window.OTOTOKI_PLAYBACK = ")
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    size_kb = os.path.getsize(out_js) / 1024
    print(f"Generated {out_js}: {len(data)} songs, {size_kb:.1f} KB")


if __name__ == "__main__":
    main()
