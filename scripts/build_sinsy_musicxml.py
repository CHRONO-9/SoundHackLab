#!/usr/bin/env python3
"""
Generate Sinsy-ready single-voice MusicXML files (Japanese hiragana movable-Do)
from scores/leadsheets_solfege/*.musicxml into scores/leadsheets_sinsy/*.musicxml.
Cleanly removes extra credit/harmony clutter so Sinsy synthesizes smoothly.
"""

import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

# Map international Do-based solfege to Japanese pronunciation syllables for NEUTRINO/Sinsy
# (hiragana without "ー" long-vowel dash so NEUTRINO parses cleanly without errors)
SOLF_TO_HIRA = {
    "do": "どう",
    "di": "でぃ",
    "ra": "ら",
    "re": "れい",
    "ri": "り",
    "me": "めい",
    "mi": "み",
    "fa": "ふぁ",
    "fi": "ふぃ",
    "se": "せい",
    "sol": "そうる",
    "si": "し",
    "le": "れい",
    "la": "ら",
    "li": "り",
    "te": "てい",
    "ti": "てぃ",
}


def build_sinsy_xml(in_path: str, out_path: str) -> int:
    tree = ET.parse(in_path)
    root = tree.getroot()

    # Force MusicXML version 3.1 to match DOCTYPE (required by Sinsy/NEUTRINO parsers)
    root.attrib["version"] = "3.1"

    # Remove <credit> blocks and <harmony> tags (Sinsy/NEUTRINO only need notes + lyrics + tempo/key/time)
    for cr in list(root.findall("credit")):
        root.remove(cr)
    for measure in root.findall(".//measure"):
        for h in list(measure.findall("harmony")):
            measure.remove(h)
        for pr in list(measure.findall("print")):
            measure.remove(pr)

    # Set clean encoding software tag
    enc_sw = root.find(".//encoding/software")
    if enc_sw is not None:
        enc_sw.text = "Sinsy-ready MusicXML"

    # Set part name to Melody
    pn = root.find(".//score-part/part-name")
    if pn is not None:
        pn.text = "Melody"

    count = 0
    for note in root.findall(".//note"):
        # Ensure <voice>1</voice> exists right after <duration> (required by MusicXML 3.1 / NEUTRINO)
        if note.find("voice") is None:
            children = list(note)
            insert_idx = 0
            for idx, ch in enumerate(children):
                if ch.tag == "duration":
                    insert_idx = idx + 1
                    break
            voice_el = ET.Element("voice")
            voice_el.text = "1"
            note.insert(insert_idx, voice_el)

        if note.find("rest") is not None:
            continue
        lyr = note.find("lyric")
        if lyr is None:
            continue
        # Remove placement attribute for maximum parser compatibility
        lyr.attrib.pop("placement", None)
        t_el = lyr.find("text")
        if t_el is None or not t_el.text:
            continue
        solf = t_el.text.strip().lower()
        t_el.text = SOLF_TO_HIRA.get(solf, t_el.text)
        count += 1

    rough = ET.tostring(root, encoding="utf-8")
    parsed = minidom.parseString(rough)
    pretty = parsed.toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
    cleaned = [ln for ln in pretty.splitlines() if ln.strip() != ""]
    doctype = '<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtd/partwise.dtd">'
    if cleaned and cleaned[0].startswith("<?xml"):
        cleaned.insert(1, doctype)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(cleaned) + "\n")
    return count


def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    in_dir = os.path.join(root_dir, "scores", "leadsheets_solfege")
    out_dir = os.path.join(root_dir, "scores", "leadsheets_sinsy")
    audio_dir = os.path.join(root_dir, "audio", "solfege")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(audio_dir, exist_ok=True)

    for fn in os.listdir(out_dir):
        if fn.endswith(".musicxml"):
            os.remove(os.path.join(out_dir, fn))

    files = sorted(f for f in os.listdir(in_dir) if f.endswith(".musicxml"))
    total = 0
    for fn in files:
        total += build_sinsy_xml(os.path.join(in_dir, fn), os.path.join(out_dir, fn))

    readme = """# Sinsy 投入用 移動ド MusicXML（全100曲）

名古屋工業大学の歌声合成システム **Sinsy**（https://www.sinsy.jp/）で自然な移動ド歌唱音源を生成するための、単旋律・ひらがな階名付き MusicXML ファイルです。

## 使い方
1. https://www.sinsy.jp/ を開きます。
2. 言語を **「日本語」**、お好みの話者モデルを選択します。
3. 本フォルダ内の `*.musicxml` をアップロードして合成し、ダウンロードした音声（`.wav` または `.mp3`）を `audio/solfege/<同じファイル名>.wav`（または `.mp3`）として配置します。
4. `scores.html` で該当曲の「▶ 移動ド歌唱」を押すと、配置した Sinsy 音源が自動的に優先再生されます（未配置の曲は内蔵フォルマント歌声シンセで再生されます）。

## 変換ルール（do基準・全調共通／英語発音ベース）
- `do`→どう（ドウ） / `re`→れい（レイ） / `mi`→み（ミー） / `fa`→ふぁ（ファー） / `sol`→そうる（ソウル） / `la`→ら（ラー） / `ti`→てぃ（ティー）
- 上昇（♯）: `di`→でぃ / `ri`→り / `fi`→ふぃ / `si`→し / `li`→り
- 下降（♭）: `ra`→ら / `me`→めい / `se`→せい / `le`→れい / `te`→てい
- ※NEUTRINO のパーサーで長音記号「ー」による音切れ・エラーを防ぐため、ひらがな表記に正規化しています。
- コード記号・余計なレイアウト要素を除去し、Sinsy が安定して読み取れる単旋律構成に整えています。
- 公開・クレジット表記の際は Sinsy の利用規約に従い、開発元（Sinsy / 名古屋工業大学）を明記してください。
"""
    with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)

    print(f"Generated {len(files)} Sinsy-ready MusicXML files in {out_dir} ({total} syllables)")


if __name__ == "__main__":
    main()
