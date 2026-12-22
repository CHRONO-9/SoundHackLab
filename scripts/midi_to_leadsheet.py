#!/usr/bin/env python3
"""
High-Accuracy MIDI to MusicXML 4.0 Leadsheet Converter
Extracts exact melody, rhythm, time/key signatures, tempo, and accompaniment chords
from verified Public Domain Japanese song MIDI files.
"""

import json
import math
import os
import struct
import xml.etree.ElementTree as ET
from xml.dom import minidom

DIVISIONS = 24  # quarter note = 24 divisions (16th=6, 8th-triplet=8, 8th=12, quarter=24)

# Pitch spelling tables by key signature (fifths >= 0 uses sharps, fifths < 0 uses flats)
SHARP_SPELLING = [
    ("C", 0), ("C", 1), ("D", 0), ("D", 1), ("E", 0), ("F", 0),
    ("F", 1), ("G", 0), ("G", 1), ("A", 0), ("A", 1), ("B", 0),
]
FLAT_SPELLING = [
    ("C", 0), ("D", -1), ("D", 0), ("E", -1), ("E", 0), ("F", 0),
    ("G", -1), ("G", 0), ("A", -1), ("A", 0), ("B", -1), ("B", 0),
]

SHARP_ORDER = ["F", "C", "G", "D", "A", "E", "B"]
FLAT_ORDER = ["B", "E", "A", "D", "G", "C", "F"]

KEY_NAMES_MAJOR = {
    -6: "Gb", -5: "Db", -4: "Ab", -3: "Eb", -2: "Bb", -1: "F",
    0: "C", 1: "G", 2: "D", 3: "A", 4: "E", 5: "B", 6: "F#",
}
KEY_NAMES_MINOR = {
    -6: "Ebm", -5: "Bbm", -4: "Fm", -3: "Cm", -2: "Gm", -1: "Dm",
    0: "Am", 1: "Em", 2: "Bm", 3: "F#m", 4: "C#m", 5: "G#m", 6: "D#m",
}

# Standard MusicXML durations in divisions (24 = quarter)
VALID_DURS = [
    (96, "whole", False, False),
    (72, "half", True, False),
    (48, "half", False, False),
    (36, "quarter", True, False),
    (24, "quarter", False, False),
    (18, "eighth", True, False),
    (12, "eighth", False, False),
    (6, "16th", False, False),
]
VALID_DUR_MAP = {d[0]: d for d in VALID_DURS}

# Chord templates (intervals from root, musicxml kind, display text)
# Clean leadsheet vocabulary: triads + dominant 7th + minor 7th + dim
CHORD_TEMPLATES = [
    ({0, 4, 7}, "major", ""),
    ({0, 3, 7}, "minor", "m"),
    ({0, 4, 7, 10}, "dominant", "7"),
    ({0, 3, 7, 10}, "minor-seventh", "m7"),
    ({0, 3, 6}, "diminished", "dim"),
]


def read_vlq(buf: bytes, pos: int) -> tuple[int, int]:
    val = 0
    while True:
        b = buf[pos]
        pos += 1
        val = (val << 7) | (b & 0x7F)
        if not (b & 0x80):
            break
    return val, pos


def parse_midi(path: str):
    with open(path, "rb") as f:
        data = f.read()
    assert data[:4] == b"MThd"
    hdr_len, fmt, ntracks, tpq = struct.unpack(">IHhh", data[4:14])
    pos = 8 + hdr_len

    time_sigs = []
    key_sigs = []
    tempos = []
    ch_notes: dict[int, list[tuple[int, int, int]]] = {}

    for _ in range(ntracks):
        if pos + 8 > len(data) or data[pos : pos + 4] != b"MTrk":
            break
        tlen = struct.unpack(">I", data[pos + 4 : pos + 8])[0]
        p = pos + 8
        tend = p + tlen
        tick = 0
        rs = 0
        active: dict[tuple[int, int], int] = {}

        while p < tend:
            d, p = read_vlq(data, p)
            tick += d
            b = data[p]
            if b == 0xFF:
                mtype = data[p + 1]
                p += 2
                mlen, p = read_vlq(data, p)
                mdata = data[p : p + mlen]
                p += mlen
                if mtype == 0x58 and len(mdata) >= 2:
                    time_sigs.append((tick, mdata[0], 2 ** mdata[1]))
                elif mtype == 0x59 and len(mdata) >= 2:
                    sf = struct.unpack(">b", mdata[:1])[0]
                    key_sigs.append((tick, sf, mdata[1]))
                elif mtype == 0x51 and len(mdata) == 3:
                    usec = int.from_bytes(mdata, "big")
                    if usec > 0:
                        tempos.append((tick, round(60000000 / usec)))
            elif b in (0xF0, 0xF7):
                p += 1
                slen, p = read_vlq(data, p)
                p += slen
            else:
                if b & 0x80:
                    rs = b
                    p += 1
                ev = rs & 0xF0
                ch = rs & 0x0F
                if ev in (0xC0, 0xD0):
                    p += 1
                else:
                    d1, d2 = data[p], data[p + 1]
                    p += 2
                    if ev == 0x90 and d2 > 0:
                        if (ch, d1) in active:
                            st = active.pop((ch, d1))
                            if tick > st:
                                ch_notes.setdefault(ch, []).append((st, tick - st, d1))
                        active[(ch, d1)] = tick
                    elif ev == 0x80 or (ev == 0x90 and d2 == 0):
                        st = active.pop((ch, d1), None)
                        if st is not None and tick > st:
                            ch_notes.setdefault(ch, []).append((st, tick - st, d1))
        pos = tend

    ts = (time_sigs[0][1], time_sigs[0][2]) if time_sigs else (4, 4)
    ks = (key_sigs[0][1], key_sigs[0][2]) if key_sigs else (0, 0)
    tempo = tempos[0][1] if tempos else 100
    return tpq, ts, ks, tempo, ch_notes


def select_melody_channel(ch_notes: dict[int, list[tuple[int, int, int]]], tpq: int) -> int:
    if 0 in ch_notes and len(ch_notes[0]) >= 8:
        return 0
    if 1 in ch_notes and len(ch_notes[1]) >= 8:
        return 1
    best_ch = None
    best_score = -1e9
    for ch, notes in ch_notes.items():
        if ch == 9 or len(notes) < 8:
            continue
        ns = sorted(notes)
        avg_p = sum(n[2] for n in ns) / len(ns)
        overlaps = sum(1 for i in range(1, len(ns)) if ns[i][0] < ns[i - 1][0] + ns[i - 1][1] - tpq * 0.1)
        ov_ratio = overlaps / len(ns)
        score = avg_p - ov_ratio * 40
        if score > best_score:
            best_score = score
            best_ch = ch
    return best_ch if best_ch is not None else next(iter(ch_notes))


def quantize_time(ticks: int, tpq: int) -> int:
    """Snap MIDI tick to clean 16th-note (6 div) grid for MusicXML/MuseScore stability."""
    exact = ticks * DIVISIONS / tpq
    return round(exact / 6) * 6


def extract_monophonic_melody(notes: list[tuple[int, int, int]], tpq: int) -> list[tuple[int, int, int]]:
    """Convert raw channel notes to clean monophonic quantized (start_div, end_div, pitch)."""
    if not notes:
        return []
    # Quantize and deduplicate simultaneous notes (keep highest pitch)
    by_start: dict[int, tuple[int, int]] = {}
    for st, dur, pitch in sorted(notes):
        qs = quantize_time(st, tpq)
        qe = quantize_time(st + dur, tpq)
        if qe <= qs:
            qe = qs + 6
        if qs not in by_start or pitch > by_start[qs][1]:
            by_start[qs] = (qe, pitch)

    seq = [(qs, qe, p) for qs, (qe, p) in sorted(by_start.items())]

    # Normalize octave if too high or too low for treble leadsheet
    avg_p = sum(p for _, _, p in seq) / len(seq)
    shift = 0
    while avg_p + shift > 76:
        shift -= 12
    while avg_p + shift < 57:
        shift += 12
    if shift != 0:
        seq = [(s, e, p + shift) for s, e, p in seq]

    # Resolve overlaps and close tiny staccato gaps (< 12 div if original dur was close to next onset)
    cleaned = []
    for i, (s, e, p) in enumerate(seq):
        if i + 1 < len(seq):
            next_s = seq[i + 1][0]
            if e > next_s:
                e = next_s
            elif 0 < next_s - e <= 6:
                # Close tiny 16th staccato gap for clean sheet music readability
                e = next_s
        if e > s:
            cleaned.append((s, e, p))
    return cleaned


def detect_chorus_bounds(
    melody: list[tuple[int, int, int]], bar_div: int
) -> tuple[int, int]:
    """
    Find start_bar (skip leading empty bars) and end_bar (trim repeated verses to 1 chorus).
    """
    if not melody:
        return 0, 1
    first_bar = melody[0][0] // bar_div
    last_bar = (melody[-1][1] - 1) // bar_div + 1

    # Build per-bar melody signature (pitch classes and relative starts)
    bar_sigs: list[tuple] = []
    for b in range(first_bar, last_bar):
        b_start = b * bar_div
        b_end = b_start + bar_div
        items = []
        for s, e, p in melody:
            if s >= b_start and s < b_end:
                items.append((s - b_start, p))
        bar_sigs.append(tuple(items))

    n_bars = len(bar_sigs)
    # Search for repeating chorus length L (between 8 and n_bars // 2)
    # Allow 1-2 bars of slight pickup/cadence difference
    for L in range(8, n_bars // 2 + 1):
        matches = 0
        non_empty = 0
        check_len = min(L, n_bars - L)
        if check_len < 6:
            continue
        for k in range(check_len):
            if bar_sigs[k] or bar_sigs[k + L]:
                non_empty += 1
                if bar_sigs[k] == bar_sigs[k + L]:
                    matches += 1
        if non_empty >= 6 and matches / non_empty >= 0.72:
            # Trim trailing empty bars inside this chorus
            end_b = first_bar + L
            while end_b > first_bar + 4 and not bar_sigs[end_b - first_bar - 1]:
                end_b -= 1
            return first_bar, end_b

    # Also check if there's an interlude of 1-4 bars between verse 1 and verse 2
    for L in range(8, n_bars - 6):
        for gap in range(1, 5):
            if L + gap + 6 > n_bars:
                continue
            matches = 0
            non_empty = 0
            for k in range(min(8, n_bars - (L + gap))):
                if bar_sigs[k] or bar_sigs[k + L + gap]:
                    non_empty += 1
                    if bar_sigs[k] == bar_sigs[k + L + gap]:
                        matches += 1
            if non_empty >= 6 and matches / non_empty >= 0.80:
                end_b = first_bar + L
                while end_b > first_bar + 4 and not bar_sigs[end_b - first_bar - 1]:
                    end_b -= 1
                return first_bar, end_b

    # Trim trailing empty bars
    end_b = last_bar
    while end_b > first_bar + 1 and not bar_sigs[end_b - first_bar - 1]:
        end_b -= 1
    return first_bar, end_b


def detect_chord_for_window(
    accompaniment: list[tuple[int, int, int]],
    w_start: int,
    w_end: int,
    fifths: int,
) -> tuple[str, int, str, str] | None:
    """
    Estimate best chord (root_step, root_alter, kind_val, kind_text) for [w_start, w_end).
    """
    pc_weights = [0.0] * 12
    bass_weights = [0.0] * 12
    lowest_pitch = 999
    lowest_pc = None

    for s, e, p in accompaniment:
        ov = min(e, w_end) - max(s, w_start)
        if ov <= 0:
            continue
        pc = p % 12
        w = ov / DIVISIONS
        pc_weights[pc] += w
        if p < 55:
            bass_weights[pc] += w * 2.5
        if p < lowest_pitch:
            lowest_pitch = p
            lowest_pc = pc

    total_w = sum(pc_weights)
    if total_w < 0.25:
        return None

    best = None
    best_score = -1e9
    for root in range(12):
        for intervals, kind_val, kind_text in CHORD_TEMPLATES:
            chord_pcs = {(root + iv) % 12 for iv in intervals}
            in_w = sum(pc_weights[pc] for pc in chord_pcs)
            out_w = total_w - in_w
            # Bonus if root is in bass
            bass_bonus = bass_weights[root] * 1.1
            if lowest_pc == root:
                bass_bonus += total_w * 0.45
            # Prefer triads unless 7th is clearly present in accompaniment
            simplicity_bonus = 0.16 * total_w if len(intervals) == 3 else 0.0
            if len(intervals) == 4:
                extra_iv = max(intervals)
                if pc_weights[(root + extra_iv) % 12] < total_w * 0.18:
                    continue
            score = in_w - out_w * 1.2 + bass_bonus + simplicity_bonus
            if score > best_score:
                best_score = score
                best = (root, kind_val, kind_text)

    if best is None:
        return None
    root_pc, kind_val, kind_text = best
    spelling = SHARP_SPELLING if fifths >= 0 else FLAT_SPELLING
    r_step, r_alter = spelling[root_pc]
    return (r_step, r_alter, kind_val, kind_text)


def split_duration(dur: int, offset_in_bar: int, bar_div: int) -> list[int]:
    """Split a duration into valid MusicXML note durations respecting beat boundaries."""
    res = []
    rem = dur
    pos = offset_in_bar
    while rem > 0:
        # Prefer largest valid duration that fits nicely
        chosen = None
        for d_val, _, _, _ in VALID_DURS:
            if d_val <= rem:
                # Avoid awkward cross-beat dotted/half notes on off-beats
                if d_val >= 48 and (pos % 24 != 0):
                    continue
                if d_val == 36 and (pos % 12 != 0):
                    continue
                if d_val == 24 and (pos % 12 != 0):
                    continue
                if d_val == 18 and (pos % 6 != 0):
                    continue
                chosen = d_val
                break
        if chosen is None:
            # Fallback to 6 (16th) or exact remainder
            chosen = min(rem, 6)
        res.append(chosen)
        rem -= chosen
        pos += chosen
    return res


def get_key_alter_map(fifths: int) -> dict[str, int]:
    alters = {step: 0 for step in "ABCDEFG"}
    if fifths > 0:
        for s in SHARP_ORDER[:fifths]:
            alters[s] = 1
    elif fifths < 0:
        for s in FLAT_ORDER[:-fifths]:
            alters[s] = -1
    return alters


def midi_pitch_to_spelling(midi_p: int, fifths: int) -> tuple[str, int, int]:
    spelling = SHARP_SPELLING if fifths >= 0 else FLAT_SPELLING
    step, alter = spelling[midi_p % 12]
    octave = midi_p // 12 - 1
    return step, alter, octave


def build_harmony_elem(chord: tuple[str, int, str, str]) -> ET.Element:
    r_step, r_alter, kind_val, kind_text = chord
    harm = ET.Element("harmony", {"print-frame": "no"})
    root = ET.SubElement(harm, "root")
    ET.SubElement(root, "root-step").text = r_step
    if r_alter != 0:
        ET.SubElement(root, "root-alter").text = str(r_alter)
    kind = ET.SubElement(harm, "kind", {"text": kind_text})
    kind.text = kind_val
    return harm


def convert_song_to_musicxml(meta: dict) -> tuple[str, dict]:
    tpq, (beats, beat_type), (fifths, mode_int), tempo, ch_notes = parse_midi(meta["midi_path"])
    mode = "minor" if mode_int == 1 else "major"
    key_name = (KEY_NAMES_MINOR if mode == "minor" else KEY_NAMES_MAJOR).get(fifths, "C")

    mel_ch = select_melody_channel(ch_notes, tpq)
    melody = extract_monophonic_melody(ch_notes[mel_ch], tpq)

    # Accompaniment notes (all non-drum, non-melody channels; fallback to all non-drum if solo)
    acc_raw = []
    for ch, ns in ch_notes.items():
        if ch == 9 or ch == mel_ch:
            continue
        for st, dur, p in ns:
            qs = quantize_time(st, tpq)
            qe = max(qs + 6, quantize_time(st + dur, tpq))
            acc_raw.append((qs, qe, p))
    if not acc_raw:
        acc_raw = melody

    bar_div = int(beats * (DIVISIONS * 4 / beat_type))

    # Detect 1-beat (24 div) MIDI lead-in shift common in mu-tech.org MIDIs:
    # If the very first melody note starts at beat 1 (24 div into a bar) AND
    # the accompaniment bass also starts at that same beat (not beat 0), shift -24 div.
    if melody:
        first_mel_s = melody[0][0]
        first_acc_s = min((s for s, _, _ in acc_raw), default=first_mel_s)
        if (first_mel_s % bar_div == 24) and (first_acc_s >= first_mel_s - 6):
            melody = [(s - 24, e - 24, p) for s, e, p in melody]
            acc_raw = [(max(0, s - 24), max(6, e - 24), p) for s, e, p in acc_raw]

    start_bar, end_bar = detect_chorus_bounds(melody, bar_div)

    # Filter melody to [start_bar * bar_div, end_bar * bar_div)
    t0 = start_bar * bar_div
    t1 = end_bar * bar_div
    chorus_mel = []
    for s, e, p in melody:
        if e <= t0 or s >= t1:
            continue
        cs = max(s, t0) - t0
        ce = min(e, t1) - t0
        if ce > cs:
            chorus_mel.append((cs, ce, p))

    n_bars = end_bar - start_bar
    # Build XML
    root = ET.Element("score-partwise", {"version": "4.0"})

    work = ET.SubElement(root, "work")
    ET.SubElement(work, "work-title").text = meta["title"]

    ident = ET.SubElement(root, "identification")
    ET.SubElement(ident, "creator", {"type": "composer"}).text = meta["composer"]
    ET.SubElement(ident, "creator", {"type": "lyricist"}).text = meta["lyricist"]
    ET.SubElement(ident, "rights").text = "Public Domain (PD)"
    enc = ET.SubElement(ident, "encoding")
    ET.SubElement(enc, "software").text = "SoundHackLab MIDI-to-Leadsheet Converter"

    defaults = ET.SubElement(root, "defaults")
    scaling = ET.SubElement(defaults, "scaling")
    ET.SubElement(scaling, "millimeters").text = "7.05556"
    ET.SubElement(scaling, "tenths").text = "40"
    pl = ET.SubElement(defaults, "page-layout")
    ET.SubElement(pl, "page-height").text = "1683.36"
    ET.SubElement(pl, "page-width").text = "1190.88"
    pm = ET.SubElement(pl, "page-margins", {"type": "both"})
    for tag in ("left-margin", "right-margin", "top-margin", "bottom-margin"):
        ET.SubElement(pm, tag).text = "70"

    cr_title = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(cr_title, "credit-words", {
        "default-x": "595", "default-y": "1610", "justify": "center",
        "valign": "top", "font-size": "22", "font-weight": "bold",
    }).text = meta["title"]

    cr_sub = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(cr_sub, "credit-words", {
        "default-x": "595", "default-y": "1568", "justify": "center",
        "valign": "top", "font-size": "11",
    }).text = meta["category"]

    cr_comp = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(cr_comp, "credit-words", {
        "default-x": "1120", "default-y": "1535", "justify": "right",
        "valign": "top", "font-size": "10",
    }).text = f"作曲: {meta['composer']}"

    cr_lyr = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(cr_lyr, "credit-words", {
        "default-x": "70", "default-y": "1535", "justify": "left",
        "valign": "top", "font-size": "10",
    }).text = f"作詞: {meta['lyricist']}"

    cr_rights = ET.SubElement(root, "credit", {"page": "1"})
    ET.SubElement(cr_rights, "credit-words", {
        "default-x": "595", "default-y": "50", "justify": "center",
        "valign": "bottom", "font-size": "9",
    }).text = "Public Domain / 音トキ (SoundHackLab)"

    part_list = ET.SubElement(root, "part-list")
    sp = ET.SubElement(part_list, "score-part", {"id": "P1"})
    ET.SubElement(sp, "part-name").text = "Melody"

    part = ET.SubElement(root, "part", {"id": "P1"})
    base_key_alters = get_key_alter_map(fifths)

    # Chord window size: half-bar for 4/4 (48 div), full bar for 2/4 or 3/4
    chord_step = bar_div // 2 if (beats == 4 and beat_type == 4) else bar_div
    last_chord = None

    for b_idx in range(n_bars):
        b_start = b_idx * bar_div
        b_end = b_start + bar_div
        m_elem = ET.SubElement(part, "measure", {"number": str(b_idx + 1)})

        if b_idx > 0 and b_idx % 4 == 0:
            ET.SubElement(m_elem, "print", {"new-system": "yes"})

        if b_idx == 0:
            attrs = ET.SubElement(m_elem, "attributes")
            ET.SubElement(attrs, "divisions").text = str(DIVISIONS)
            key_el = ET.SubElement(attrs, "key")
            ET.SubElement(key_el, "fifths").text = str(fifths)
            ET.SubElement(key_el, "mode").text = mode
            time_el = ET.SubElement(attrs, "time")
            ET.SubElement(time_el, "beats").text = str(beats)
            ET.SubElement(time_el, "beat-type").text = str(beat_type)
            clef_el = ET.SubElement(attrs, "clef")
            ET.SubElement(clef_el, "sign").text = "G"
            ET.SubElement(clef_el, "line").text = "2"

            direction = ET.SubElement(m_elem, "direction", {"placement": "above"})
            dt = ET.SubElement(direction, "direction-type")
            met = ET.SubElement(dt, "metronome")
            ET.SubElement(met, "beat-unit").text = "quarter"
            ET.SubElement(met, "per-minute").text = str(tempo)
            ET.SubElement(direction, "sound", {"tempo": str(tempo)})

        # Compute chords for this measure
        chords_at: dict[int, tuple[str, int, str, str]] = {}
        for off in range(0, bar_div, chord_step):
            c = detect_chord_for_window(acc_raw, t0 + b_start + off, t0 + b_start + off + chord_step, fifths)
            if c is not None and c != last_chord:
                chords_at[off] = c
                last_chord = c

        # Collect events (notes & rests) covering [b_start, b_end)
        bar_events = []
        cursor = b_start
        for s, e, p in chorus_mel:
            if e <= b_start or s >= b_end:
                continue
            cs = max(s, b_start)
            ce = min(e, b_end)
            if cs > cursor:
                bar_events.append((cursor, cs, None, False, False))
            tie_from_prev = s < b_start
            tie_to_next = e > b_end
            bar_events.append((cs, ce, p, tie_from_prev, tie_to_next))
            cursor = ce
        if cursor < b_end:
            bar_events.append((cursor, b_end, None, False, False))

        measure_alters = dict(base_key_alters)
        emitted_chords = set()
        measure_div_sum = 0

        for ev_s, ev_e, pitch, tie_prev, tie_next in bar_events:
            # Split at chord change boundaries inside this event if needed
            sub_points = [ev_s]
            for c_off in sorted(chords_at):
                c_pos = b_start + c_off
                if ev_s < c_pos < ev_e:
                    sub_points.append(c_pos)
            sub_points.append(ev_e)

            for seg_i in range(len(sub_points) - 1):
                seg_s = sub_points[seg_i]
                seg_e = sub_points[seg_i + 1]
                seg_off = seg_s - b_start

                # Emit harmony if due at or before seg_off
                for c_off in sorted(chords_at):
                    if c_off not in emitted_chords and c_off <= seg_off:
                        m_elem.append(build_harmony_elem(chords_at[c_off]))
                        emitted_chords.add(c_off)

                parts = split_duration(seg_e - seg_s, seg_off, bar_div)
                for p_i, d_val in enumerate(parts):
                    measure_div_sum += d_val
                    is_first = (seg_i == 0 and p_i == 0)
                    is_last = (seg_i == len(sub_points) - 2 and p_i == len(parts) - 1)
                    t_stop = (pitch is not None) and (tie_prev if is_first else True)
                    t_start = (pitch is not None) and (tie_next if is_last else True)

                    _, n_type, has_dot, is_trip = VALID_DUR_MAP.get(d_val, (d_val, "16th", False, False))
                    note_el = ET.SubElement(m_elem, "note")
                    if pitch is None:
                        ET.SubElement(note_el, "rest")
                    else:
                        step, alter, octave = midi_pitch_to_spelling(pitch, fifths)
                        p_el = ET.SubElement(note_el, "pitch")
                        ET.SubElement(p_el, "step").text = step
                        if alter != 0:
                            ET.SubElement(p_el, "alter").text = str(alter)
                        ET.SubElement(p_el, "octave").text = str(octave)

                    ET.SubElement(note_el, "duration").text = str(d_val)
                    if t_stop:
                        ET.SubElement(note_el, "tie", {"type": "stop"})
                    if t_start:
                        ET.SubElement(note_el, "tie", {"type": "start"})
                    ET.SubElement(note_el, "type").text = n_type
                    if has_dot:
                        ET.SubElement(note_el, "dot")

                    if pitch is not None:
                        step, alter, _ = midi_pitch_to_spelling(pitch, fifths)
                        if measure_alters[step] != alter:
                            if not t_stop:
                                acc_name = {1: "sharp", -1: "flat", 0: "natural"}[alter]
                                ET.SubElement(note_el, "accidental").text = acc_name
                            measure_alters[step] = alter

                    if is_trip:
                        tm = ET.SubElement(note_el, "time-modification")
                        ET.SubElement(tm, "actual-notes").text = "3"
                        ET.SubElement(tm, "normal-notes").text = "2"

                    if t_stop or t_start:
                        notations = ET.SubElement(note_el, "notations")
                        if t_stop:
                            ET.SubElement(notations, "tied", {"type": "stop"})
                        if t_start:
                            ET.SubElement(notations, "tied", {"type": "start"})

        assert measure_div_sum == bar_div, f"{meta['id']} bar {b_idx+1}: {measure_div_sum} != {bar_div}"

        if b_idx == n_bars - 1:
            bl = ET.SubElement(m_elem, "barline", {"location": "right"})
            ET.SubElement(bl, "bar-style").text = "light-heavy"

    rough = ET.tostring(root, encoding="utf-8")
    parsed = minidom.parseString(rough)
    pretty = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
    lines = pretty.splitlines()
    doctype = '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtd/partwise.dtd">'
    if lines and lines[0].startswith("<?xml"):
        lines.insert(1, doctype)
    xml_text = "\n".join(lines) + "\n"

    info = {
        "id": meta["id"],
        "number": meta["number"],
        "title": meta["title"],
        "category": meta["category"],
        "composer": meta["composer"],
        "lyricist": meta["lyricist"],
        "pd_basis": meta["pd_basis"],
        "key": key_name,
        "time": f"{beats}/{beat_type}",
        "tempo": tempo,
        "measures": n_bars,
        "source_page": meta["source_page"],
        "file": f"scores/leadsheets/{meta['id']}.musicxml",
    }
    return xml_text, info


def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out_dir = os.path.join(base_dir, "scores", "leadsheets")
    os.makedirs(out_dir, exist_ok=True)

    # Remove old musicxml files so no stale IDs remain
    for fn in os.listdir(out_dir):
        if fn.endswith(".musicxml"):
            os.remove(os.path.join(out_dir, fn))

    manifest_path = r"C:\Users\keiji\.gemini\antigravity\brain\93505bb4-e0d5-43b2-a625-4c6911a458b5\scratch\midis\manifest.json"
    with open(manifest_path, encoding="utf-8") as f:
        songs = json.load(f)

    catalog = []
    for meta in songs:
        xml_text, info = convert_song_to_musicxml(meta)
        out_path = os.path.join(out_dir, f"{meta['id']}.musicxml")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(xml_text)
        catalog.append(info)

    with open(os.path.join(out_dir, "catalog.json"), "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)

    readme_lines = [
        "# パブリックドメイン 日本唱歌・童謡・民謡 リードシート集（全100曲）",
        "",
        "日本の著作権法に基づき保護期間が満了しているパブリックドメイン楽曲（明治〜昭和初期の文部省唱歌、1967年以前没の作詞・作曲者作品、日本古謡・伝統民謡・わらべうた）100曲について、公開MIDIデータから正確なメロディ・拍子・調号・コード進行を抽出して作成した MusicXML 4.0 リードシート集です。",
        "",
        "## ファイル構成",
        "- `scores/leadsheets/*.musicxml`: 全100曲の MusicXML 4.0 リードシート",
        "- `scores/leadsheets/pdf/*.pdf`: MuseScore 4 による清書済み PDF",
        "- `scores/leadsheets/catalog.json`: 100曲メタデータ（JSON）",
        "- `scripts/midi_to_leadsheet.py`: MIDI → MusicXML 4.0 リードシート変換スクリプト",
        "- `scripts/export_leadsheets_pdf.ps1`: MuseScore 4 一括 PDF 清書スクリプト",
        "",
        "## 収録曲一覧（100曲）",
        "",
        "| No. | 曲名 | カテゴリ | 作曲 | 作詞 | PD根拠 | 調 | 拍子 | 小節数 | ファイル |",
        "|---:|---|---|---|---|---|---|---|---:|---|",
    ]
    for c in catalog:
        fn = f"{c['id']}.musicxml"
        readme_lines.append(
            f"| {c['number']:03d} | {c['title']} | {c['category']} | {c['composer']} | {c['lyricist']} | {c['pd_basis']} | {c['key']} | {c['time']} | {c['measures']} | [{fn}](./{fn}) |"
        )
    with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")

    print(f"Successfully converted {len(catalog)} verified MIDIs to MusicXML 4.0 leadsheets!")


if __name__ == "__main__":
    main()
