#!/usr/bin/env python3
"""
High-Accuracy MIDI to MusicXML 4.0 Leadsheet Converter (v2)
- Automatic key signature detection (24 major/minor keys + Japanese scales)
  so scores use proper key signatures instead of excessive accidentals.
- Functional harmony reharmonization via Viterbi DP (diatonic + secondary
  dominants + smooth voice-leading / standard cadences, zero missing chords).
- Clean 16th-note quantization, pickup/lead-in alignment, 1-chorus trimming.
"""

import json
import os
import struct
import xml.etree.ElementTree as ET
from xml.dom import minidom

DIVISIONS = 24  # quarter note = 24 divisions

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

# Map pitch-class tonic -> fifths (prefer simpler key signatures: -5..+5, Gb=-6)
MAJOR_ROOT_TO_FIFTHS = {
    0: 0, 7: 1, 2: 2, 9: 3, 4: 4, 11: 5,
    5: -1, 10: -2, 3: -3, 8: -4, 1: -5, 6: -6,
}
MINOR_ROOT_TO_FIFTHS = {
    9: 0, 4: 1, 11: 2, 6: 3, 1: 4, 8: 5,
    2: -1, 7: -2, 0: -3, 5: -4, 10: -5, 3: -6,
}

KEY_NAMES_MAJOR = {
    -6: "Gb", -5: "Db", -4: "Ab", -3: "Eb", -2: "Bb", -1: "F",
    0: "C", 1: "G", 2: "D", 3: "A", 4: "E", 5: "B", 6: "F#",
}
KEY_NAMES_MINOR = {
    -6: "Ebm", -5: "Bbm", -4: "Fm", -3: "Cm", -2: "Gm", -1: "Dm",
    0: "Am", 1: "Em", 2: "Bm", 3: "F#m", 4: "C#m", 5: "G#m", 6: "D#m",
}

VALID_DURS = [
    (96, "whole", False),
    (72, "half", True),
    (48, "half", False),
    (36, "quarter", True),
    (24, "quarter", False),
    (18, "eighth", True),
    (12, "eighth", False),
    (6, "16th", False),
]
VALID_DUR_MAP = {d[0]: d for d in VALID_DURS}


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
    exact = ticks * DIVISIONS / tpq
    return round(exact / 6) * 6


def extract_monophonic_melody(notes: list[tuple[int, int, int]], tpq: int) -> list[tuple[int, int, int]]:
    if not notes:
        return []
    by_start: dict[int, tuple[int, int]] = {}
    for st, dur, pitch in sorted(notes):
        qs = quantize_time(st, tpq)
        qe = quantize_time(st + dur, tpq)
        if qe <= qs:
            qe = qs + 6
        if qs not in by_start or pitch > by_start[qs][1]:
            by_start[qs] = (qe, pitch)

    seq = [(qs, qe, p) for qs, (qe, p) in sorted(by_start.items())]

    avg_p = sum(p for _, _, p in seq) / len(seq)
    shift = 0
    while avg_p + shift > 76:
        shift -= 12
    while avg_p + shift < 57:
        shift += 12
    if shift != 0:
        seq = [(s, e, p + shift) for s, e, p in seq]

    cleaned = []
    for i, (s, e, p) in enumerate(seq):
        if i + 1 < len(seq):
            next_s = seq[i + 1][0]
            if e > next_s:
                e = next_s
            elif 0 < next_s - e <= 6:
                e = next_s
        if e > s:
            cleaned.append((s, e, p))
    return cleaned


def detect_chorus_bounds(melody: list[tuple[int, int, int]], bar_div: int) -> tuple[int, int]:
    if not melody:
        return 0, 1
    first_bar = melody[0][0] // bar_div
    last_bar = (melody[-1][1] - 1) // bar_div + 1

    bar_sigs: list[tuple] = []
    for b in range(first_bar, last_bar):
        b_start = b * bar_div
        b_end = b_start + bar_div
        items = [(s - b_start, p) for s, e, p in melody if b_start <= s < b_end]
        bar_sigs.append(tuple(items))

    n_bars = len(bar_sigs)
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
            end_b = first_bar + L
            while end_b > first_bar + 4 and not bar_sigs[end_b - first_bar - 1]:
                end_b -= 1
            return first_bar, end_b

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

    end_b = last_bar
    while end_b > first_bar + 1 and not bar_sigs[end_b - first_bar - 1]:
        end_b -= 1
    return first_bar, end_b


def detect_key_signature(
    chorus_mel: list[tuple[int, int, int]],
    chorus_acc: list[tuple[int, int, int]],
) -> tuple[int, str, int]:
    """
    Detect true (tonic_pc, mode, fifths) from melody & accompaniment pitch-class
    distributions and final cadence, supporting Western major/minor and Japanese
    pentatonic (Yonanuki / Miyakobushi) scales.
    """
    mel_hist = [0.0] * 12
    acc_hist = [0.0] * 12
    bass_hist = [0.0] * 12

    for s, e, p in chorus_mel:
        mel_hist[p % 12] += (e - s) / DIVISIONS
    for s, e, p in chorus_acc:
        w = (e - s) / DIVISIONS
        acc_hist[p % 12] += w
        if p < 55:
            bass_hist[p % 12] += w

    total_mel = sum(mel_hist) or 1.0
    total_acc = sum(acc_hist) or 1.0
    total_bass = sum(bass_hist) or 1.0

    # Last melody pitch and last bass pitch (cadence anchor)
    last_mel_pc = chorus_mel[-1][2] % 12 if chorus_mel else 0
    last_bass_notes = [p for s, e, p in chorus_acc if p < 55 and e >= (chorus_mel[-1][0] if chorus_mel else 0)]
    last_bass_pc = last_bass_notes[-1] % 12 if last_bass_notes else None

    # Profiles (intervals from tonic)
    major_diatonic = {0: 2.2, 2: 1.2, 4: 1.8, 5: 1.0, 7: 2.0, 9: 1.3, 11: 0.9}
    minor_diatonic = {0: 2.2, 2: 1.1, 3: 1.8, 5: 1.3, 7: 2.0, 8: 1.2, 10: 1.0, 11: 0.9}
    # Miyakobushi / In-sen scale also uses b2 (interval 1) in minor context
    minor_insen_b2 = 0.6

    best_score = -1e9
    best_key = (0, "major", 0)

    for tonic in range(12):
        # Major score
        m_score = 0.0
        for pc in range(12):
            iv = (pc - tonic) % 12
            mw = mel_hist[pc] / total_mel
            aw = acc_hist[pc] / total_acc
            bw = bass_hist[pc] / total_bass
            if iv in major_diatonic:
                m_score += (mw * 2.2 + aw * 1.2 + bw * 0.8) * major_diatonic[iv]
            else:
                m_score -= (mw * 3.8 + aw * 1.8)
        if last_mel_pc == tonic:
            m_score += 2.2
        if last_bass_pc == tonic:
            m_score += 2.0
        # Penalize major if minor 3rd is stronger than major 3rd in melody
        if mel_hist[(tonic + 3) % 12] > mel_hist[(tonic + 4) % 12] * 1.2:
            m_score -= 1.8
        # Slight preference for simpler key signatures
        fifths_maj = MAJOR_ROOT_TO_FIFTHS[tonic]
        m_score -= abs(fifths_maj) * 0.04
        if m_score > best_score:
            best_score = m_score
            best_key = (tonic, "major", fifths_maj)

        # Minor score
        n_score = 0.0
        for pc in range(12):
            iv = (pc - tonic) % 12
            mw = mel_hist[pc] / total_mel
            aw = acc_hist[pc] / total_acc
            bw = bass_hist[pc] / total_bass
            if iv in minor_diatonic:
                n_score += (mw * 2.2 + aw * 1.2 + bw * 0.8) * minor_diatonic[iv]
            elif iv == 1:
                # Japanese In-sen / Miyakobushi (e.g. Sakura, Kojo no Tsuki, Edo Komoriuta)
                n_score += (mw * 1.0 + aw * 0.4) * minor_insen_b2
            else:
                n_score -= (mw * 3.8 + aw * 1.8)
        if last_mel_pc == tonic:
            n_score += 2.2
        if last_bass_pc == tonic:
            n_score += 2.0
        # Penalize minor if major 3rd is clearly present in melody
        if mel_hist[(tonic + 4) % 12] > mel_hist[(tonic + 3) % 12] * 1.2 and mel_hist[(tonic + 4) % 12] / total_mel > 0.06:
            n_score -= 2.2
        fifths_min = MINOR_ROOT_TO_FIFTHS[tonic]
        n_score -= abs(fifths_min) * 0.04
        if n_score > best_score:
            best_score = n_score
            best_key = (tonic, "minor", fifths_min)

    return best_key


def build_chord_palette(tonic: int, mode: str, fifths: int) -> list[dict]:
    """
    Build standard functional harmony chord vocabulary for the detected key.
    Each entry: {label, root_pc, intervals, kind_val, kind_text, role, prior}
    """
    spelling = SHARP_SPELLING if fifths >= 0 else FLAT_SPELLING

    def mk(label: str, offset: int, intervals: tuple[int, ...], kind_val: str, kind_text: str, prior: float):
        rpc = (tonic + offset) % 12
        r_step, r_alter = spelling[rpc]
        return {
            "label": label,
            "root_pc": rpc,
            "root_step": r_step,
            "root_alter": r_alter,
            "intervals": intervals,
            "pcs": {(rpc + iv) % 12 for iv in intervals},
            "kind_val": kind_val,
            "kind_text": kind_text,
            "prior": prior,
        }

    if mode == "major":
        return [
            mk("I", 0, (0, 4, 7), "major", "", 0.8),
            mk("ii", 2, (0, 3, 7), "minor", "m", 0.2),
            mk("iim7", 2, (0, 3, 7, 10), "minor-seventh", "m7", 0.25),
            mk("iii", 4, (0, 3, 7), "minor", "m", 0.1),
            mk("IV", 5, (0, 4, 7), "major", "", 0.65),
            mk("V", 7, (0, 4, 7), "major", "", 0.45),
            mk("V7", 7, (0, 4, 7, 10), "dominant", "7", 0.65),
            mk("vi", 9, (0, 3, 7), "minor", "m", 0.4),
            mk("V7/V", 2, (0, 4, 7, 10), "dominant", "7", -0.35),
            mk("V7/vi", 4, (0, 4, 7, 10), "dominant", "7", -0.4),
            mk("V7/ii", 9, (0, 4, 7, 10), "dominant", "7", -0.45),
            mk("V7/IV", 0, (0, 4, 7, 10), "dominant", "7", -0.45),
            mk("iv", 5, (0, 3, 7), "minor", "m", -0.5),
        ]
    else:
        return [
            mk("i", 0, (0, 3, 7), "minor", "m", 0.85),
            mk("iv", 5, (0, 3, 7), "minor", "m", 0.65),
            mk("V", 7, (0, 4, 7), "major", "", 0.45),
            mk("V7", 7, (0, 4, 7, 10), "dominant", "7", 0.65),
            mk("III", 3, (0, 4, 7), "major", "", 0.4),
            mk("VI", 8, (0, 4, 7), "major", "", 0.45),
            mk("VII", 10, (0, 4, 7), "major", "", 0.35),
            mk("VII7", 10, (0, 4, 7, 10), "dominant", "7", 0.25),
            mk("v", 7, (0, 3, 7), "minor", "m", 0.15),
            mk("V7/iv", 0, (0, 4, 7, 10), "dominant", "7", -0.4),
            mk("V7/V", 2, (0, 4, 7, 10), "dominant", "7", -0.4),
        ]


def transition_score(prev_lbl: str, curr_lbl: str, same_bar: bool) -> float:
    """Functional harmony progression transition weights."""
    if prev_lbl == curr_lbl:
        return 1.35 if same_bar else 0.45

    # Strong functional progressions
    strong = {
        ("V7", "I"): 2.4, ("V", "I"): 2.2,
        ("IV", "I"): 1.4, ("iv", "I"): 1.8,
        ("ii", "V7"): 2.1, ("iim7", "V7"): 2.3, ("ii", "V"): 1.8, ("iim7", "V"): 1.8,
        ("IV", "V7"): 2.0, ("IV", "V"): 1.8,
        ("vi", "ii"): 1.7, ("vi", "iim7"): 1.8, ("vi", "IV"): 1.5, ("vi", "V7"): 1.1,
        ("iii", "vi"): 1.8, ("iii", "IV"): 1.4,
        ("I", "IV"): 1.4, ("I", "vi"): 1.2, ("I", "V7"): 1.2, ("I", "V"): 1.1,
        ("I", "ii"): 1.0, ("I", "iim7"): 1.1, ("I", "iii"): 0.8,
        ("IV", "iv"): 1.2,
        # Secondary dominants MUST resolve cleanly
        ("V7/V", "V7"): 2.6, ("V7/V", "V"): 2.4, ("V7/V", "I"): 0.5,
        ("V7/vi", "vi"): 2.6,
        ("V7/ii", "ii"): 2.5, ("V7/ii", "iim7"): 2.6,
        ("V7/IV", "IV"): 2.6,
        # Minor key progressions
        ("V7", "i"): 2.5, ("V", "i"): 2.2, ("v", "i"): 1.2,
        ("iv", "V7"): 2.1, ("iv", "V"): 1.9, ("iv", "i"): 1.5,
        ("VI", "V7"): 1.9, ("VI", "V"): 1.7, ("VI", "iv"): 1.4, ("VI", "III"): 1.3,
        ("i", "iv"): 1.6, ("i", "VI"): 1.4, ("i", "V7"): 1.3, ("i", "III"): 1.1, ("i", "VII"): 1.2,
        ("VII", "III"): 2.0, ("VII7", "III"): 2.2, ("VII", "i"): 1.2,
        ("III", "VI"): 1.6, ("III", "iv"): 1.3, ("III", "V7"): 1.2,
        ("V7/iv", "iv"): 2.6,
    }
    if (prev_lbl, curr_lbl) in strong:
        return strong[(prev_lbl, curr_lbl)]

    # Penalize unresolved secondary dominants
    if prev_lbl.startswith("V7/"):
        return -3.2

    # Discourage weak retrogressions (V -> IV, etc.)
    weak = {
        ("V7", "IV"): -1.6, ("V", "IV"): -1.2,
        ("V7", "ii"): -1.4, ("V7", "iim7"): -1.4,
        ("V7", "iv"): -1.6, ("V", "iv"): -1.4,
    }
    if (prev_lbl, curr_lbl) in weak:
        return weak[(prev_lbl, curr_lbl)]

    return -0.2


def reharmonize_viterbi(
    chorus_mel: list[tuple[int, int, int]],
    chorus_acc: list[tuple[int, int, int]],
    n_bars: int,
    bar_div: int,
    chord_step: int,
    tonic: int,
    mode: str,
    fifths: int,
) -> list[dict]:
    """
    Compute a clean, musical functional chord progression for every slot across the song
    using Viterbi DP combining melody chord-tone fit, accompaniment support, and standard
    functional transitions.
    """
    palette = build_chord_palette(tonic, mode, fifths)
    slots_per_bar = bar_div // chord_step
    n_slots = n_bars * slots_per_bar
    if n_slots == 0:
        return []

    # Precompute emission score [slot][chord_idx]
    em = [[0.0] * len(palette) for _ in range(n_slots)]
    slot_has_mel = [False] * n_slots

    for sl in range(n_slots):
        w_s = sl * chord_step
        w_e = w_s + chord_step

        # Gather melody notes in this slot with beat-strength weights
        mel_pcs = [0.0] * 12
        for s, e, p in chorus_mel:
            ov = min(e, w_e) - max(s, w_s)
            if ov <= 0:
                continue
            slot_has_mel[sl] = True
            # On-beat notes weigh more than off-beat passing tones
            pos_in_bar = max(s, w_s) % bar_div
            beat_w = 2.0 if (pos_in_bar % 48 == 0) else (1.4 if (pos_in_bar % 24 == 0) else 0.75)
            mel_pcs[p % 12] += (ov / DIVISIONS) * beat_w

        # Gather accompaniment notes (especially bass) as secondary evidence
        acc_pcs = [0.0] * 12
        bass_pcs = [0.0] * 12
        for s, e, p in chorus_acc:
            ov = min(e, w_e) - max(s, w_s)
            if ov <= 0:
                continue
            w = ov / DIVISIONS
            acc_pcs[p % 12] += w
            if p < 55:
                bass_pcs[p % 12] += w

        m_tot = sum(mel_pcs)
        a_tot = sum(acc_pcs)
        b_tot = sum(bass_pcs)

        for ci, ch in enumerate(palette):
            score = ch["prior"]
            rpc = ch["root_pc"]
            pcs = ch["pcs"]
            is_maj = ch["kind_val"] in ("major", "dominant")

            if m_tot > 0:
                for pc in range(12):
                    if mel_pcs[pc] <= 0:
                        continue
                    w = mel_pcs[pc] / m_tot
                    iv = (pc - rpc) % 12
                    if pc in pcs:
                        # 1, 3, 5 strong; 7th solid
                        score += w * (3.6 if iv in (0, 3, 4, 7) else 2.6)
                    elif iv == 2:
                        # 9th tension: pleasant passing/color tone
                        score += w * 0.6
                    elif iv == 9 and is_maj:
                        # 6th/13th on major chord (very common in Japanese pentatonic)
                        score += w * 0.9
                    elif (iv == 5 and is_maj) or iv == 1 or (iv == 6 and ch["kind_val"] != "diminished"):
                        # Avoid note / harsh half-step clash (e.g. F over C major)
                        score -= w * 3.8
                    else:
                        score -= w * 1.2

            if a_tot > 0:
                in_acc = sum(acc_pcs[pc] for pc in pcs) / a_tot
                score += (in_acc - 0.5) * 1.6
            if b_tot > 0:
                root_bass = bass_pcs[rpc] / b_tot
                score += root_bass * 1.6

            em[sl][ci] = score

    # Find first and last melody-active slots for tonic/cadence anchors
    active_slots = [i for i, has in enumerate(slot_has_mel) if has]
    first_act = active_slots[0] if active_slots else 0
    last_act = active_slots[-1] if active_slots else n_slots - 1

    tonic_lbl = "I" if mode == "major" else "i"
    dom_lbls = {"V7", "V"}

    for ci, ch in enumerate(palette):
        if ch["label"] == tonic_lbl:
            em[first_act][ci] += 2.4
            em[last_act][ci] += 4.5
            if last_act < n_slots - 1:
                em[n_slots - 1][ci] += 4.5
        if last_act > first_act and ch["label"] in dom_lbls:
            em[last_act - 1][ci] += 1.2

    # Viterbi DP
    dp = [[-1e9] * len(palette) for _ in range(n_slots)]
    back = [[0] * len(palette) for _ in range(n_slots)]

    for ci in range(len(palette)):
        dp[0][ci] = em[0][ci]

    for sl in range(1, n_slots):
        same_bar = (sl % slots_per_bar) != 0
        for ci, curr_ch in enumerate(palette):
            best_v = -1e9
            best_p = 0
            for pi, prev_ch in enumerate(palette):
                # If no melody in this slot, strongly prefer holding the previous chord
                if not slot_has_mel[sl]:
                    t_sc = 3.5 if pi == ci else -2.0
                else:
                    t_sc = transition_score(prev_ch["label"], curr_ch["label"], same_bar)
                v = dp[sl - 1][pi] + t_sc + em[sl][ci]
                if v > best_v:
                    best_v = v
                    best_p = pi
            dp[sl][ci] = best_v
            back[sl][ci] = best_p

    # Backtrack
    best_last = max(range(len(palette)), key=lambda ci: dp[n_slots - 1][ci])
    path = [0] * n_slots
    path[n_slots - 1] = best_last
    for sl in range(n_slots - 2, -1, -1):
        path[sl] = back[sl + 1][path[sl + 1]]

    return [palette[ci] for ci in path]


def split_duration(dur: int, offset_in_bar: int) -> list[int]:
    res = []
    rem = dur
    pos = offset_in_bar
    while rem > 0:
        chosen = None
        for d_val, _, _ in VALID_DURS:
            if d_val <= rem:
                if d_val >= 48 and (pos % 24 != 0):
                    continue
                if d_val == 36 and (pos % 12 != 0):
                    continue
                if d_val == 24 and (pos % 12 != 0):
                    continue
                chosen = d_val
                break
        if chosen is None:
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


def build_harmony_elem(ch: dict) -> ET.Element:
    harm = ET.Element("harmony", {"print-frame": "no"})
    root = ET.SubElement(harm, "root")
    ET.SubElement(root, "root-step").text = ch["root_step"]
    if ch["root_alter"] != 0:
        ET.SubElement(root, "root-alter").text = str(ch["root_alter"])
    kind = ET.SubElement(harm, "kind", {"text": ch["kind_text"]})
    kind.text = ch["kind_val"]
    return harm


def convert_song_to_musicxml(meta: dict) -> tuple[str, dict]:
    tpq, (beats, beat_type), _midi_ks, tempo, ch_notes = parse_midi(meta["midi_path"])

    mel_ch = select_melody_channel(ch_notes, tpq)
    melody = extract_monophonic_melody(ch_notes[mel_ch], tpq)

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

    # Detect 1-beat MIDI lead-in shift
    if melody:
        first_mel_s = melody[0][0]
        first_acc_s = min((s for s, _, _ in acc_raw), default=first_mel_s)
        if (first_mel_s % bar_div == 24) and (first_acc_s >= first_mel_s - 6):
            melody = [(s - 24, e - 24, p) for s, e, p in melody]
            acc_raw = [(max(0, s - 24), max(6, e - 24), p) for s, e, p in acc_raw]

    start_bar, end_bar = detect_chorus_bounds(melody, bar_div)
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

    chorus_acc = []
    for s, e, p in acc_raw:
        if e <= t0 or s >= t1:
            continue
        cs = max(s, t0) - t0
        ce = min(e, t1) - t0
        if ce > cs:
            chorus_acc.append((cs, ce, p))

    # Automatic accurate key signature detection
    tonic_pc, mode, fifths = detect_key_signature(chorus_mel, chorus_acc)
    key_name = (KEY_NAMES_MINOR if mode == "minor" else KEY_NAMES_MAJOR).get(fifths, "C")

    n_bars = end_bar - start_bar
    # Chord harmonic rhythm: half-bar for 4/4 (every 2 beats), full bar for 2/4 or 3/4, half-bar for 6/8
    if (beats == 4 and beat_type == 4) or (beats == 6 and beat_type == 8):
        chord_step = bar_div // 2
    else:
        chord_step = bar_div
    slots_per_bar = bar_div // chord_step

    chord_seq = reharmonize_viterbi(
        chorus_mel, chorus_acc, n_bars, bar_div, chord_step, tonic_pc, mode, fifths
    )

    # Build MusicXML 4.0
    root = ET.Element("score-partwise", {"version": "4.0"})

    work = ET.SubElement(root, "work")
    ET.SubElement(work, "work-title").text = meta["title"]

    ident = ET.SubElement(root, "identification")
    ET.SubElement(ident, "creator", {"type": "composer"}).text = meta["composer"]
    ET.SubElement(ident, "creator", {"type": "lyricist"}).text = meta["lyricist"]
    ET.SubElement(ident, "rights").text = "Public Domain (PD)"
    enc = ET.SubElement(ident, "encoding")
    ET.SubElement(enc, "software").text = "MusicXML Leadsheet"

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

    # Songbook / Real Book style lyrics block below the staff
    lyric_lines = meta.get("lyrics", [])
    if lyric_lines:
        # Clean and cap to a readable 2-column songbook block (up to 24 lines)
        clean_lines = [ln.strip() for ln in lyric_lines if ln.strip()][:24]
        n_systems = (n_bars + 3) // 4
        # Determine target page and Y coordinate so lyrics never overlap staves
        if n_systems <= 4:
            lyr_page = "1"
            lyr_y = "470"
            fsize = "9.5"
        elif n_systems == 5:
            lyr_page = "1"
            lyr_y = "320"
            fsize = "8.5"
            clean_lines = clean_lines[:16]
        else:
            # 6+ systems span onto page 2 in MuseScore 4 A4 Jazz Lead Sheet style
            lyr_page = "2"
            lyr_y = "470"
            fsize = "9.5"

        if len(clean_lines) <= 8:
            cr_l1 = ET.SubElement(root, "credit", {"page": lyr_page})
            ET.SubElement(cr_l1, "credit-words", {
                "default-x": "85", "default-y": lyr_y, "justify": "left",
                "valign": "top", "font-size": fsize,
            }).text = "\n".join(clean_lines)
        else:
            mid = (len(clean_lines) + 1) // 2
            left_txt = "\n".join(clean_lines[:mid])
            right_txt = "\n".join(clean_lines[mid:])
            cr_l1 = ET.SubElement(root, "credit", {"page": lyr_page})
            ET.SubElement(cr_l1, "credit-words", {
                "default-x": "85", "default-y": lyr_y, "justify": "left",
                "valign": "top", "font-size": fsize,
            }).text = left_txt
            cr_l2 = ET.SubElement(root, "credit", {"page": lyr_page})
            ET.SubElement(cr_l2, "credit-words", {
                "default-x": "620", "default-y": lyr_y, "justify": "left",
                "valign": "top", "font-size": fsize,
            }).text = right_txt

    part_list = ET.SubElement(root, "part-list")
    sp = ET.SubElement(part_list, "score-part", {"id": "P1"})
    ET.SubElement(sp, "part-name").text = "Melody"

    part = ET.SubElement(root, "part", {"id": "P1"})
    base_key_alters = get_key_alter_map(fifths)

    last_chord_sig = None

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

        # Chords scheduled in this measure (always print chord at new system or when changed)
        chords_at: dict[int, dict] = {}
        for sub in range(slots_per_bar):
            sl_idx = b_idx * slots_per_bar + sub
            ch = chord_seq[sl_idx]
            sig = (ch["root_step"], ch["root_alter"], ch["kind_val"])
            off = sub * chord_step
            is_new_sys = (b_idx % 4 == 0 and sub == 0)
            if sig != last_chord_sig or is_new_sys:
                chords_at[off] = ch
                last_chord_sig = sig

        # Build melody events for [b_start, b_end)
        bar_events = []
        cursor = b_start
        for s, e, p in chorus_mel:
            if e <= b_start or s >= b_end:
                continue
            cs = max(s, b_start)
            ce = min(e, b_end)
            if cs > cursor:
                bar_events.append((cursor, cs, None, False, False))
            bar_events.append((cs, ce, p, s < b_start, e > b_end))
            cursor = ce
        if cursor < b_end:
            bar_events.append((cursor, b_end, None, False, False))

        measure_alters = dict(base_key_alters)
        emitted_chords = set()
        measure_div_sum = 0

        for ev_s, ev_e, pitch, tie_prev, tie_next in bar_events:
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

                for c_off in sorted(chords_at):
                    if c_off not in emitted_chords and c_off <= seg_off:
                        m_elem.append(build_harmony_elem(chords_at[c_off]))
                        emitted_chords.add(c_off)

                parts = split_duration(seg_e - seg_s, seg_off)
                for p_i, d_val in enumerate(parts):
                    measure_div_sum += d_val
                    is_first = (seg_i == 0 and p_i == 0)
                    is_last = (seg_i == len(sub_points) - 2 and p_i == len(parts) - 1)
                    t_stop = (pitch is not None) and (tie_prev if is_first else True)
                    t_start = (pitch is not None) and (tie_next if is_last else True)

                    _, n_type, has_dot = VALID_DUR_MAP.get(d_val, (d_val, "16th", False))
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
        "fifths": fifths,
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

    for fn in os.listdir(out_dir):
        if fn.endswith(".musicxml"):
            os.remove(os.path.join(out_dir, fn))

    manifest_path = r"C:\Users\keiji\.gemini\antigravity\brain\93505bb4-e0d5-43b2-a625-4c6911a458b5\scratch\midis\manifest.json"
    lyrics_path = r"C:\Users\keiji\.gemini\antigravity\brain\93505bb4-e0d5-43b2-a625-4c6911a458b5\scratch\midis\lyrics.json"
    with open(manifest_path, encoding="utf-8") as f:
        songs = json.load(f)
    lyrics_map = {}
    if os.path.exists(lyrics_path):
        with open(lyrics_path, encoding="utf-8") as f:
            lyrics_map = json.load(f)

    catalog = []
    for meta in songs:
        meta["lyrics"] = lyrics_map.get(meta["id"], [])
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
        "日本の著作権法に基づき保護期間が満了しているパブリックドメイン楽曲（明治〜昭和初期の文部省唱歌、1967年以前没の作詞・作曲者作品、日本古謡・伝統民謡・わらべうた）100曲について、公開MIDIデータから正確なメロディ・調号・拍子を抽出し、機能和声に基づきリハモナイズした MusicXML 4.0 リードシート集です。PDFは MuseScore 4 の Jazz Font (`MuseJazz` / `MuseJazz Text`) で清書しています。",
        "",
        "## ファイル構成",
        "- `scores/leadsheets/*.musicxml`: 全100曲の MusicXML 4.0 リードシート（適切な調号＋機能和声リハモナイズ済み）",
        "- `scores/leadsheets/pdf/*.pdf`: MuseScore 4 + Jazz Font (`MuseJazz`) による清書済み PDF",
        "- `scores/leadsheets/catalog.json`: 100曲メタデータ（JSON）",
        "- `scripts/midi_to_leadsheet.py`: MIDI → 調性推定・機能和声リハモナイズ・MusicXML 4.0 変換スクリプト",
        "- `scripts/export_leadsheets_pdf.ps1`: MuseScore 4 (Jazz Font) 一括 PDF 清書スクリプト",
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

    print(f"Successfully converted {len(catalog)} songs with key detection & functional reharmonization!")


if __name__ == "__main__":
    main()
