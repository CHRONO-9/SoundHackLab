# NEUTRINO / Sinsy 投入用 移動ド MusicXML（全100曲）

AI歌声合成ソフト **NEUTRINO** および **Sinsy** で自然な移動ド歌唱音源を生成するための、単旋律・ひらがな階名付き MusicXML 3.1 ファイルです。

## 方法1：NEUTRINO で一括生成（おすすめ）
1. NEUTRINO 公式サイトから Windows 版をダウンロード・解凍します（例：`C:\NEUTRINO`）。
2. PowerShell で以下のコマンドを実行します。

```powershell
# まずは先頭3曲だけテスト生成
powershell -ExecutionPolicy Bypass -File .\scripts\run_neutrino_solfege.ps1 -NeutrinoDir "C:\NEUTRINO" -ModelDir "MERROW" -Limit 3

# 全100曲を一括生成
powershell -ExecutionPolicy Bypass -File .\scripts\run_neutrino_solfege.ps1 -NeutrinoDir "C:\NEUTRINO" -ModelDir "MERROW"
```

3. 生成された WAV は自動で `audio/solfege/<曲ID>.wav` に保存され、`scores.html` の「▶ 移動ド歌唱」で**自動優先再生**されます（未生成の曲は内蔵フォルマント歌声シンセで再生）。

## 方法2：Sinsy（Web）で生成
1. https://www.sinsy.jp/ を開きます。
2. 言語を **「日本語」**、お好みの話者モデルを選択します。
3. 本フォルダ内の `*.musicxml` をアップロードして合成し、ダウンロードした音声を `audio/solfege/<同じファイル名>.wav`（または `.mp3`）に配置します。

## 変換ルール（do基準・全調共通）
- `do`→ど / `re`→れ / `me`→め / `mi`→み / `fa`→ふぁ / `sol`→そ / `le`→れ / `la`→ら / `te`→て / `ti`→てぃ
- コード記号・余計なレイアウト要素を除去し、歌唱合成エンジンが安定して読み取れる単旋律構成に整えています。
- 公開・配布の際は、各エンジン（NEUTRINO / Sinsy）および使用ライブラリ（モデル）の利用規約に従いクレジット表記を行ってください。
