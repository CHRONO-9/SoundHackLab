#!/usr/bin/env python3
"""
Generate movable-Do (移動ド) learning editions from scores/leadsheets/*.musicxml.
Notation follows standard international Do-based movable-Do (Tissimo guide):
- Major keys: do, re, mi, fa, sol, la, ti, do
  (raised: di, ri, fi, si, li / lowered: ra, me, se, le, te)
- Minor keys (Do-based minor): do, re, me, fa, sol, le, te, do
  (chromatic alterations: ra=b2, mi=n3, fi=#4, la=n6, ti=n7)
- Tied continuation notes (<tie type="stop"/>) omit duplicate syllables.
- Preserves songbook lyrics below the staff, key signatures, chords, and no SoundHackLab branding.
"""

import json
import os
import re
import xml.etree.ElementTree as ET
from xml.dom import minidom

STEP_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
FIFTHS_TO_MAJOR_TONIC = {
    0: 0, 1: 7, 2: 2, 3: 9, 4: 4, 5: 11, 6: 6,
    -1: 5, -2: 10, -3: 3, -4: 8, -5: 1, -6: 6,
}

SOLFEGE_MAJOR = [
    "do", "di", "re", "ri", "mi", "fa",
    "fi", "sol", "si", "la", "li", "ti",
]
SOLFEGE_MAJOR_FLAT = [
    "do", "ra", "re", "me", "mi", "fa",
    "se", "sol", "le", "la", "te", "ti",
]
SOLFEGE_MINOR_DO = [
    "do", "ra", "re", "me", "mi", "fa",
    "fi", "sol", "le", "la", "te", "ti",
]


def add_solfege_to_xml(in_path: str, out_path: str) -> dict:
    tree = ET.parse(in_path)
    root = tree.getroot()

    fifths = int(root.findtext(".//key/fifths") or 0)
    mode = (root.findtext(".//key/mode") or "major").lower()
    maj_tonic = FIFTHS_TO_MAJOR_TONIC.get(fifths, 0)

    # Always Do-based (tonic = do for both major and minor)
    if mode == "minor":
        do_pc = (maj_tonic - 3) % 12
        table = SOLFEGE_MINOR_DO
    else:
        do_pc = maj_tonic
        table = SOLFEGE_MAJOR

    # Update subtitle credit to indicate movable-Do edition
    credits = root.findall("credit")
    if len(credits) >= 2:
        cw = credits[1].find("credit-words")
        if cw is not None and cw.text:
            base = cw.text.replace(" / 移動ド付き", "")
            cw.text = f"{base} / 移動ド付き"

    # Update rights line (keep strictly PD, no branding)
    enc_sw = root.find(".//encoding/software")
    if enc_sw is not None:
        enc_sw.text = "MusicXML Leadsheet (Movable-Do)"

    labeled_count = 0
    for note in root.findall(".//note"):
        if note.find("rest") is not None:
            continue
        # Skip tied continuation notes
        has_stop = any(t.attrib.get("type") == "stop" for t in note.findall("tie"))
        if has_stop:
            continue
        pitch = note.find("pitch")
        if pitch is None:
            continue
        step = pitch.findtext("step")
        alter = int(pitch.findtext("alter") or 0)
        if step not in STEP_PC:
            continue
        pc = (STEP_PC[step] + alter) % 12
        rel_pc = (pc - do_pc) % 12
        if mode == "major" and alter < 0:
            syllable = SOLFEGE_MAJOR_FLAT[rel_pc]
        else:
            syllable = table[rel_pc]

        # Remove existing lyric element if any
        for old_l in list(note.findall("lyric")):
            note.remove(old_l)

        lyr = ET.SubElement(note, "lyric", {"number": "1", "placement": "below"})
        ET.SubElement(lyr, "syllabic").text = "single"
        ET.SubElement(lyr, "text").text = syllable
        labeled_count += 1

    # Also ensure MusicXML outputs clean pretty-printed XML with DOCTYPE
    rough = ET.tostring(root, encoding="utf-8")
    parsed = minidom.parseString(rough)
    pretty = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
    # Remove extra blank lines produced by minidom on existing whitespace
    cleaned_lines = [ln for ln in pretty.splitlines() if ln.strip() != ""]
    doctype = '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtd/partwise.dtd">'
    if cleaned_lines and cleaned_lines[0].startswith("<?xml"):
        cleaned_lines.insert(1, doctype)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(cleaned_lines) + "\n")

    return {"mode": mode, "fifths": fifths, "labeled": labeled_count}


def update_leadsheets_data_js(root_dir: str):
    js_path = os.path.join(root_dir, "js", "leadsheets-data.js")
    with open(js_path, "r", encoding="utf-8") as f:
        text = f.read()

    m = re.search(r"window\.OTOTOKI_LEADSHEETS\s*=\s*(\[.*\]);", text, re.S)
    if not m:
        raise ValueError("Could not parse window.OTOTOKI_LEADSHEETS in js/leadsheets-data.js")
    items = json.loads(m.group(1))
    for item in items:
        sid = item["id"]
        item["solfege_xml"] = f"scores/leadsheets_solfege/{sid}.musicxml"
        item["solfege_pdf"] = f"scores/leadsheets_solfege/pdf/{sid}.pdf"

    with open(js_path, "w", encoding="utf-8") as f:
        f.write("// Public Domain Japanese Songs Leadsheet Catalog & Music Theory Commentary (100 songs)\n")
        f.write("window.OTOTOKI_LEADSHEETS = ")
        json.dump(items, f, ensure_ascii=False, indent=2)
        f.write(";\n")
    print(f"Updated {js_path} with solfege_xml / solfege_pdf links ({len(items)} items)")


def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    in_dir = os.path.join(root_dir, "scores", "leadsheets")
    out_dir = os.path.join(root_dir, "scores", "leadsheets_solfege")
    os.makedirs(out_dir, exist_ok=True)

    # Clear stale xml files
    for fn in os.listdir(out_dir):
        if fn.endswith(".musicxml"):
            os.remove(os.path.join(out_dir, fn))

    files = sorted(f for f in os.listdir(in_dir) if f.endswith(".musicxml"))
    total_notes = 0
    for fn in files:
        info = add_solfege_to_xml(os.path.join(in_dir, fn), os.path.join(out_dir, fn))
        total_notes += info["labeled"]

    print(f"Generated {len(files)} movable-Do MusicXML files in {out_dir} ({total_notes} solfege labels)")
    update_leadsheets_data_js(root_dir)


if __name__ == "__main__":
    main()
