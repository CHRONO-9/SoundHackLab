#!/usr/bin/env python3
"""
Public Domain Japanese Songs Leadsheet MusicXML 4.0 Builder
Generates clean, MuseScore-ready MusicXML 4.0 leadsheets with chord symbols,
melody, lyrics, and strict measure-duration validation.
"""

import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from xml.dom import minidom

DIVISIONS = 24  # quarter note = 24 divisions

KEY_SIGNATURES = {
    "C": (0, "major"),
    "G": (1, "major"),
    "D": (2, "major"),
    "A": (3, "major"),
    "E": (4, "major"),
    "B": (5, "major"),
    "F#": (6, "major"),
    "F": (-1, "major"),
    "Bb": (-2, "major"),
    "Eb": (-3, "major"),
    "Ab": (-4, "major"),
    "Db": (-5, "major"),
    "Gb": (-6, "major"),
    "Am": (0, "minor"),
    "Em": (1, "minor"),
    "Bm": (2, "minor"),
    "F#m": (3, "minor"),
    "C#m": (4, "minor"),
    "G#m": (5, "minor"),
    "Dm": (-1, "minor"),
    "Gm": (-2, "minor"),
    "Cm": (-3, "minor"),
    "Fm": (-4, "minor"),
    "Bbm": (-5, "minor"),
    "Ebm": (-6, "minor"),
}

SHARP_ORDER = ["F", "C", "G", "D", "A", "E", "B"]
FLAT_ORDER = ["B", "E", "A", "D", "G", "C", "F"]

DURATION_MAP = {
    "1": (96, "whole", False, False),
    "2.": (72, "half", True, False),
    "2": (48, "half", False, False),
    "4.": (36, "quarter", True, False),
    "4": (24, "quarter", False, False),
    "8.": (18, "eighth", True, False),
    "8": (12, "eighth", False, False),
    "16.": (9, "16th", True, False),
    "16": (6, "16th", False, False),
    "32": (3, "32nd", False, False),
    "4t": (16, "quarter", False, True),
    "8t": (8, "eighth", False, True),
    "16t": (4, "16th", False, True),
}

CHORD_KIND_MAP = [
    ("maj7", "major-seventh", "maj7"),
    ("M7", "major-seventh", "maj7"),
    ("m7-5", "half-diminished", "m7(b5)"),
    ("m7b5", "half-diminished", "m7(b5)"),
    ("dim7", "diminished-seventh", "dim7"),
    ("dim", "diminished", "dim"),
    ("aug", "augmented", "aug"),
    ("+", "augmented", "+"),
    ("7sus4", "suspended-fourth", "7sus4"),
    ("sus4", "suspended-fourth", "sus4"),
    ("sus2", "suspended-second", "sus2"),
    ("mM7", "major-minor", "m(maj7)"),
    ("m7", "minor-seventh", "m7"),
    ("m6", "minor-sixth", "m6"),
    ("m9", "minor-ninth", "m9"),
    ("m", "minor", "m"),
    ("9", "dominant-ninth", "9"),
    ("7", "dominant", "7"),
    ("6", "major-sixth", "6"),
    ("add9", "major", "add9"),
    ("", "major", ""),
]


def get_key_alter_map(fifths: int) -> dict[str, int]:
    alters = {step: 0 for step in "ABCDEFG"}
    if fifths > 0:
        for s in SHARP_ORDER[:fifths]:
            alters[s] = 1
    elif fifths < 0:
        for s in FLAT_ORDER[:-fifths]:
            alters[s] = -1
    return alters


def parse_pitch(pitch_str: str) -> tuple[str, int, int]:
    m = re.fullmatch(r"([A-Ga-g])([#b]?)(-?\d)", pitch_str)
    if not m:
        raise ValueError(f"Invalid pitch: {pitch_str!r}")
    step = m.group(1).upper()
    acc = m.group(2)
    octave = int(m.group(3))
    alter = 1 if acc == "#" else (-1 if acc == "b" else 0)
    return step, alter, octave


def parse_chord(chord_str: str):
    """Parse chord like 'G7/B' or 'Dm7' or 'F#m7-5'."""
    bass = None
    main = chord_str
    if "/" in chord_str:
        main, bass_str = chord_str.split("/", 1)
        bm = re.fullmatch(r"([A-Ga-g])([#b]?)", bass_str)
        if not bm:
            raise ValueError(f"Invalid bass note in chord: {chord_str!r}")
        b_step = bm.group(1).upper()
        b_acc = bm.group(2)
        b_alter = 1 if b_acc == "#" else (-1 if b_acc == "b" else 0)
        bass = (b_step, b_alter)

    rm = re.match(r"^([A-Ga-g])([#b]?)(.*)$", main)
    if not rm:
        raise ValueError(f"Invalid chord: {chord_str!r}")
    root_step = rm.group(1).upper()
    root_acc = rm.group(2)
    root_alter = 1 if root_acc == "#" else (-1 if root_acc == "b" else 0)
    suffix = rm.group(3)

    kind_val = None
    kind_text = suffix
    for sfx, k_val, k_txt in CHORD_KIND_MAP:
        if suffix == sfx:
            kind_val = k_val
            kind_text = k_txt
            break
    if kind_val is None:
        raise ValueError(f"Unsupported chord suffix {suffix!r} in {chord_str!r}")

    return root_step, root_alter, kind_val, kind_text, bass


def build_harmony_elem(chord_str: str) -> ET.Element:
    root_step, root_alter, kind_val, kind_text, bass = parse_chord(chord_str)
    harm = ET.Element("harmony", {"print-frame": "no"})
    root = ET.SubElement(harm, "root")
    ET.SubElement(root, "root-step").text = root_step
    if root_alter != 0:
        ET.SubElement(root, "root-alter").text = str(root_alter)
    kind = ET.SubElement(harm, "kind", {"text": kind_text})
    kind.text = kind_val
    if kind_text == "add9":
        deg = ET.SubElement(harm, "degree")
        ET.SubElement(deg, "degree-value").text = "9"
        ET.SubElement(deg, "degree-alter").text = "0"
        ET.SubElement(deg, "degree-type").text = "add"
    if bass:
        b_elem = ET.SubElement(harm, "bass")
        ET.SubElement(b_elem, "bass-step").text = bass[0]
        if bass[1] != 0:
            ET.SubElement(b_elem, "bass-alter").text = str(bass[1])
    return harm


def tokenize_measure(measure_str: str) -> list[str]:
    return [t for t in measure_str.strip().split() if t]


def expected_measure_divisions(time_sig: str) -> int:
    beats_s, beat_type_s = time_sig.split("/")
    beats = int(beats_s)
    beat_type = int(beat_type_s)
    return int(beats * (DIVISIONS * 4 / beat_type))


def generate_musicxml(song: dict) -> str:
    title = song["title"]
    subtitle = song.get("subtitle", "")
    composer = song["composer"]
    lyricist = song["lyricist"]
    key_str = song["key"]
    time_str = song["time"]
    tempo = song.get("tempo", 100)
    pickup = song.get("pickup", False)
    measures_raw = song["measures"]

    if key_str not in KEY_SIGNATURES:
        raise ValueError(f"{song['id']}: Unknown key {key_str!r}")
    fifths, mode = KEY_SIGNATURES[key_str]
    beats_str, beat_type_str = time_str.split("/")
    expected_div = expected_measure_divisions(time_str)

    root = ET.Element("score-partwise", {"version": "4.0"})

    work = ET.SubElement(root, "work")
    ET.SubElement(work, "work-title").text = title

    ident = ET.SubElement(root, "identification")
    c_comp = ET.SubElement(ident, "creator", {"type": "composer"})
    c_comp.text = composer
    c_lyr = ET.SubElement(ident, "creator", {"type": "lyricist"})
    c_lyr.text = lyricist
    ET.SubElement(ident, "rights").text = "Public Domain (PD)"
    enc = ET.SubElement(ident, "encoding")
    ET.SubElement(enc, "software").text = "SoundHackLab Leadsheet Builder"

    defaults = ET.SubElement(root, "defaults")
    scaling = ET.SubElement(defaults, "scaling")
    ET.SubElement(scaling, "millimeters").text = "7.05556"
    ET.SubElement(scaling, "tenths").text = "40"
    pl = ET.SubElement(defaults, "page-layout")
    ET.SubElement(pl, "page-height").text = "1683.36"
    ET.SubElement(pl, "page-width").text = "1190.88"
    pm = ET.SubElement(pl, "page-margins", {"type": "both"})
    ET.SubElement(pm, "left-margin").text = "70"
    ET.SubElement(pm, "right-margin").text = "70"
    ET.SubElement(pm, "top-margin").text = "70"
    ET.SubElement(pm, "bottom-margin").text = "70"

    # Title & credits
    cr_title = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(
        cr_title,
        "credit-words",
        {
            "default-x": "595",
            "default-y": "1610",
            "justify": "center",
            "valign": "top",
            "font-size": "22",
            "font-weight": "bold",
        },
    ).text = title

    if subtitle:
        cr_sub = ET.SubElement(root, "credit", {"page": "1"})
        ET.SubElement(
            cr_sub,
            "credit-words",
            {
                "default-x": "595",
                "default-y": "1565",
                "justify": "center",
                "valign": "top",
                "font-size": "11",
            },
        ).text = subtitle

    cr_comp = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(
        cr_comp,
        "credit-words",
        {
            "default-x": "1120",
            "default-y": "1535",
            "justify": "right",
            "valign": "top",
            "font-size": "10",
        },
    ).text = f"作曲: {composer}"

    cr_lyr = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(
        cr_lyr,
        "credit-words",
        {
            "default-x": "70",
            "default-y": "1535",
            "justify": "left",
            "valign": "top",
            "font-size": "10",
        },
    ).text = f"作詞: {lyricist}"

    cr_rights = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(
        cr_rights,
        "credit-words",
        {
            "default-x": "595",
            "default-y": "50",
            "justify": "center",
            "valign": "bottom",
            "font-size": "9",
        },
    ).text = "Public Domain / 音トキ (SoundHackLab)"

    part_list = ET.SubElement(root, "part-list")
    sp = ET.SubElement(part_list, "score-part", {"id": "P1"})
    ET.SubElement(sp, "part-name").text = "Melody"

    part = ET.SubElement(root, "part", {"id": "P1"})

    base_key_alters = get_key_alter_map(fifths)
    tie_open = False
    pending_tie_stop = False

    total_measures = len(measures_raw)
    musical_bar_idx = 0

    for idx, m_str in enumerate(measures_raw):
        m_num = idx + 1
        is_pickup = pickup and idx == 0
        m_attrs = {"number": str(m_num)}
        if is_pickup:
            m_attrs["implicit"] = "yes"
        m_elem = ET.SubElement(part, "measure", m_attrs)

        # System breaks: every 4 full measures
        if not is_pickup:
            if musical_bar_idx > 0 and musical_bar_idx % 4 == 0:
                ET.SubElement(m_elem, "print", {"new-system": "yes"})
            musical_bar_idx += 1

        if idx == 0:
            attrs = ET.SubElement(m_elem, "attributes")
            ET.SubElement(attrs, "divisions").text = str(DIVISIONS)
            key_el = ET.SubElement(attrs, "key")
            ET.SubElement(key_el, "fifths").text = str(fifths)
            ET.SubElement(key_el, "mode").text = mode
            time_el = ET.SubElement(attrs, "time")
            ET.SubElement(time_el, "beats").text = beats_str
            ET.SubElement(time_el, "beat-type").text = beat_type_str
            clef_el = ET.SubElement(attrs, "clef")
            ET.SubElement(clef_el, "sign").text = "G"
            ET.SubElement(clef_el, "line").text = "2"

            direction = ET.SubElement(m_elem, "direction", {"placement": "above"})
            dt = ET.SubElement(direction, "direction-type")
            met = ET.SubElement(dt, "metronome")
            ET.SubElement(met, "beat-unit").text = "quarter"
            ET.SubElement(met, "per-minute").text = str(tempo)
            ET.SubElement(direction, "sound", {"tempo": str(tempo)})

        tokens = tokenize_measure(m_str)
        measure_alters = dict(base_key_alters)
        measure_div = 0
        pending_repeat_start = False
        pending_repeat_end = False

        for tok in tokens:
            if tok == "|:":
                bl = ET.SubElement(m_elem, "barline", {"location": "left"})
                ET.SubElement(bl, "bar-style").text = "heavy-light"
                ET.SubElement(bl, "repeat", {"direction": "forward"})
                continue
            if tok == ":|":
                pending_repeat_end = True
                continue
            if tok.startswith("[") and tok.endswith("]") and ":" not in tok:
                rehearsal = tok[1:-1]
                d_el = ET.SubElement(m_elem, "direction", {"placement": "above"})
                dt_el = ET.SubElement(d_el, "direction-type")
                ET.SubElement(dt_el, "rehearsal").text = rehearsal
                continue
            if tok.startswith("@"):
                chord_name = tok[1:]
                m_elem.append(build_harmony_elem(chord_name))
                continue

            # Note or rest token: e.g. C4:4[う]~ or r:8
            # Extract lyric [...]
            lyric_text = None
            lm = re.search(r"\[([^\]]*)\]", tok)
            if lm:
                lyric_text = lm.group(1)
                tok_clean = tok[: lm.start()] + tok[lm.end() :]
            else:
                tok_clean = tok

            tie_start = tok_clean.endswith("~")
            if tie_start:
                tok_clean = tok_clean[:-1]

            if ":" not in tok_clean:
                raise ValueError(f"{song['id']} m.{m_num}: Missing ':' in token {tok!r}")
            pitch_part, dur_part = tok_clean.split(":", 1)

            if dur_part not in DURATION_MAP:
                raise ValueError(f"{song['id']} m.{m_num}: Unknown duration {dur_part!r} in {tok!r}")
            div_val, note_type, has_dot, is_triplet = DURATION_MAP[dur_part]
            measure_div += div_val

            note_el = ET.SubElement(m_elem, "note")
            if pitch_part.lower() == "r":
                ET.SubElement(note_el, "rest")
                if pending_tie_stop:
                    raise ValueError(f"{song['id']} m.{m_num}: Tie into rest is invalid")
            else:
                step, alter, octave = parse_pitch(pitch_part)
                pitch_el = ET.SubElement(note_el, "pitch")
                ET.SubElement(pitch_el, "step").text = step
                if alter != 0:
                    ET.SubElement(pitch_el, "alter").text = str(alter)
                ET.SubElement(pitch_el, "octave").text = str(octave)

            ET.SubElement(note_el, "duration").text = str(div_val)

            # Ties
            if pitch_part.lower() != "r":
                if pending_tie_stop:
                    ET.SubElement(note_el, "tie", {"type": "stop"})
                if tie_start:
                    ET.SubElement(note_el, "tie", {"type": "start"})

            ET.SubElement(note_el, "type").text = note_type
            if has_dot:
                ET.SubElement(note_el, "dot")

            # Accidental tracking
            if pitch_part.lower() != "r":
                step, alter, _ = parse_pitch(pitch_part)
                if measure_alters[step] != alter:
                    acc_name = {1: "sharp", -1: "flat", 0: "natural"}[alter]
                    ET.SubElement(note_el, "accidental").text = acc_name
                    measure_alters[step] = alter

            if is_triplet:
                tm = ET.SubElement(note_el, "time-modification")
                ET.SubElement(tm, "actual-notes").text = "3"
                ET.SubElement(tm, "normal-notes").text = "2"

            if pitch_part.lower() != "r" and (pending_tie_stop or tie_start):
                notations = ET.SubElement(note_el, "notations")
                if pending_tie_stop:
                    ET.SubElement(notations, "tied", {"type": "stop"})
                if tie_start:
                    ET.SubElement(notations, "tied", {"type": "start"})

            if pitch_part.lower() != "r":
                pending_tie_stop = tie_start

            if lyric_text is not None and lyric_text != "":
                lyr = ET.SubElement(note_el, "lyric", {"number": "1"})
                ET.SubElement(lyr, "syllabic").text = "single"
                ET.SubElement(lyr, "text").text = lyric_text

        # Validate measure duration
        if is_pickup:
            if measure_div <= 0 or measure_div >= expected_div:
                raise ValueError(
                    f"{song['id']} m.{m_num} (pickup): duration {measure_div} must be between 1 and {expected_div - 1}"
                )
        else:
            # Allow final measure to be shortened if pickup exists
            is_last_short = pickup and idx == total_measures - 1
            if is_last_short:
                if measure_div <= 0 or measure_div > expected_div:
                    raise ValueError(
                        f"{song['id']} m.{m_num} (final): duration {measure_div} invalid (expected <= {expected_div})"
                    )
            elif measure_div != expected_div:
                raise ValueError(
                    f"{song['id']} m.{m_num}: duration mismatch! got {measure_div}, expected {expected_div} ({time_str})"
                )

        if pending_repeat_end:
            bl = ET.SubElement(m_elem, "barline", {"location": "right"})
            ET.SubElement(bl, "bar-style").text = "light-heavy"
            ET.SubElement(bl, "repeat", {"direction": "backward"})
        elif idx == total_measures - 1:
            bl = ET.SubElement(m_elem, "barline", {"location": "right"})
            ET.SubElement(bl, "bar-style").text = "light-heavy"

    if pending_tie_stop:
        raise ValueError(f"{song['id']}: Unclosed tie at end of song")

    rough = ET.tostring(root, encoding="utf-8")
    parsed = minidom.parseString(rough)
    pretty = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
    # Insert DOCTYPE after XML declaration
    lines = pretty.splitlines()
    doctype = '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtd/partwise.dtd">'
    if lines and lines[0].startswith("<?xml"):
        lines.insert(1, doctype)
    return "\n".join(lines) + "\n"


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "scripts", "leadsheets_data")
    out_dir = os.path.join(base_dir, "scores", "leadsheets")
    os.makedirs(out_dir, exist_ok=True)

    sys.path.insert(0, data_dir)
    all_songs = []
    for fname in sorted(os.listdir(data_dir)):
        if fname.startswith("songs_") and fname.endswith(".py"):
            mod_name = fname[:-3]
            mod = __import__(mod_name)
            all_songs.extend(mod.SONGS)

    seen_ids = set()
    catalog = []
    for song in all_songs:
        sid = song["id"]
        if sid in seen_ids:
            raise ValueError(f"Duplicate song id: {sid}")
        seen_ids.add(sid)

        xml_content = generate_musicxml(song)
        out_path = os.path.join(out_dir, f"{sid}.musicxml")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(xml_content)

        catalog.append(
            {
                "id": sid,
                "number": song["number"],
                "title": song["title"],
                "category": song["category"],
                "composer": song["composer"],
                "lyricist": song["lyricist"],
                "pd_basis": song["pd_basis"],
                "key": song["key"],
                "time": song["time"],
                "tempo": song.get("tempo", 100),
                "measures": len(song["measures"]),
                "file": f"scores/leadsheets/{sid}.musicxml",
            }
        )

    catalog_path = os.path.join(out_dir, "catalog.json")
    with open(catalog_path, "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)

    readme_lines = [
        "# パブリックドメイン 日本唱歌・童謡・民謡 リードシート集（全100曲）",
        "",
        "日本の著作権法に基づき保護期間が満了しているパブリックドメイン楽曲（明治〜昭和初期の文部省唱歌、1967年以前没の作詞・作曲者作品、日本古謡・伝統民謡・わらべうた）のリードシート（メロディ＋コード記号＋歌詞）100曲の MusicXML 4.0 データ集です。",
        "",
        "## ファイル構成",
        "- `scores/leadsheets/*.musicxml`: 全100曲の MusicXML 4.0 リードシート",
        "- `scores/leadsheets/pdf/*.pdf`: MuseScore 4 による清書済み PDF",
        "- `scores/leadsheets/catalog.json`: 100曲メタデータ（JSON）",
        "- `scripts/build_leadsheets.py`: MusicXML 一括生成・拍子バリデーションスクリプト",
        "- `scripts/export_leadsheets_pdf.ps1`: MuseScore 4 一括 PDF 清書スクリプト",
        "",
        "## 収録曲一覧（100曲）",
        "",
        "| No. | 曲名 | カテゴリ | 作曲 | 作詞 | PD根拠 | 調 | 拍子 | ファイル |",
        "|---:|---|---|---|---|---|---|---|---|",
    ]
    for c in catalog:
        fn = f"{c['id']}.musicxml"
        readme_lines.append(
            f"| {c['number']:03d} | {c['title']} | {c['category']} | {c['composer']} | {c['lyricist']} | {c['pd_basis']} | {c['key']} | {c['time']} | [{fn}](./{fn}) |"
        )
    readme_path = os.path.join(out_dir, "README.md")
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    print(f"Successfully generated {len(catalog)} MusicXML leadsheets in {out_dir}")


if __name__ == "__main__":
    main()
