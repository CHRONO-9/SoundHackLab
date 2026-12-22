# パブリックドメイン 日本唱歌・童謡・民謡 リードシート集（全100曲）

日本の著作権法に基づき保護期間が満了しているパブリックドメイン楽曲（明治〜昭和初期の文部省唱歌、1967年以前没の作詞・作曲者作品、日本古謡・伝統民謡・わらべうた）100曲について、公開MIDIデータから正確なメロディ・調号・拍子を抽出し、機能和声に基づきリハモナイズした MusicXML 4.0 リードシート集です。PDFは MuseScore 4 の Jazz Font (`MuseJazz` / `MuseJazz Text`) で清書しています。

## ファイル構成
- `scores/leadsheets/*.musicxml`: 全100曲の MusicXML 4.0 リードシート（適切な調号＋機能和声リハモナイズ済み）
- `scores/leadsheets/pdf/*.pdf`: MuseScore 4 + Jazz Font (`MuseJazz`) による清書済み PDF
- `scores/leadsheets/catalog.json`: 100曲メタデータ（JSON）
- `scripts/midi_to_leadsheet.py`: MIDI → 調性推定・機能和声リハモナイズ・MusicXML 4.0 変換スクリプト
- `scripts/export_leadsheets_pdf.ps1`: MuseScore 4 (Jazz Font) 一括 PDF 清書スクリプト

## 収録曲一覧（100曲）

| No. | 曲名 | カテゴリ | 作曲 | 作詞 | PD根拠 | 調 | 拍子 | 小節数 | ファイル |
|---:|---|---|---|---|---|---|---|---:|---|
| 001 | 春が来た | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | C | 4/4 | 8 | [001_haru_ga_kita.musicxml](./001_haru_ga_kita.musicxml) |
| 002 | 春の小川 | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | C | 4/4 | 16 | [002_haru_no_ogawa.musicxml](./002_haru_no_ogawa.musicxml) |
| 003 | 朧月夜 | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | D | 3/4 | 16 | [003_oborozukiyo.musicxml](./003_oborozukiyo.musicxml) |
| 004 | 鯉のぼり（甍の波） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | F | 4/4 | 16 | [004_koinobori.musicxml](./004_koinobori.musicxml) |
| 005 | 茶摘 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | G | 4/4 | 16 | [005_chatsumi.musicxml](./005_chatsumi.musicxml) |
| 006 | 夏は来ぬ | 明治唱歌 | 小山作之助 (1864-1927) | 佐佐木信綱 (1872-1963) | 作詞1963没・作曲1927没（PD確定） | C | 4/4 | 8 | [006_natsu_wa_kinu.musicxml](./006_natsu_wa_kinu.musicxml) |
| 007 | 海（松原遠く） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | F | 4/4 | 33 | [007_umi_matsubara.musicxml](./007_umi_matsubara.musicxml) |
| 008 | 我は海の子 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1910年文部省公表（PD確定） | Eb | 4/4 | 16 | [008_ware_wa_umi_no_ko.musicxml](./008_ware_wa_umi_no_ko.musicxml) |
| 009 | ふじの山 | 文部省唱歌 | 文部省唱歌 | 巌谷小波 (1870-1933) | 作詞1933没・1910年公表（PD確定） | D | 4/4 | 16 | [009_fuji_no_yama.musicxml](./009_fuji_no_yama.musicxml) |
| 010 | 紅葉（もみじ） | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | F | 4/4 | 16 | [010_momiji.musicxml](./010_momiji.musicxml) |
| 011 | 虫のこゑ | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1910年文部省公表（PD確定） | C | 4/4 | 10 | [011_mushi_no_koe.musicxml](./011_mushi_no_koe.musicxml) |
| 012 | 村祭 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | D | 4/4 | 8 | [012_muramatsuri.musicxml](./012_muramatsuri.musicxml) |
| 013 | 案山子 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | 16 | [013_kakashi.musicxml](./013_kakashi.musicxml) |
| 014 | 村の鍛冶屋 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | F | 4/4 | 8 | [014_mura_no_kajiya.musicxml](./014_mura_no_kajiya.musicxml) |
| 015 | 牧場の朝 | 文部省唱歌 | 船橋栄吉 (1889-1932) | 杉村楚人冠 (1872-1945) | 作詞1945没・作曲1932没（PD確定） | C | 4/4 | 20 | [015_makiba_no_asa.musicxml](./015_makiba_no_asa.musicxml) |
| 016 | 冬景色 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | G | 3/4 | 16 | [016_fuyugeshiki.musicxml](./016_fuyugeshiki.musicxml) |
| 017 | 冬の夜 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | G | 4/4 | 8 | [017_fuyu_no_yoru.musicxml](./017_fuyu_no_yoru.musicxml) |
| 018 | 故郷（ふるさと） | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | G | 3/4 | 16 | [018_furusato.musicxml](./018_furusato.musicxml) |
| 019 | 桃太郎 | 文部省唱歌 | 岡野貞一 (1878-1941) | 文部省唱歌 | 作曲1941没・1911年公表（PD確定） | D | 4/4 | 12 | [019_momotaro.musicxml](./019_momotaro.musicxml) |
| 020 | 浦島太郎 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | 8 | [020_urashima_taro.musicxml](./020_urashima_taro.musicxml) |
| 021 | 牛若丸 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 4/4 | 8 | [021_ushiwakamaru.musicxml](./021_ushiwakamaru.musicxml) |
| 022 | 花咲爺 | 文部省唱歌 | 田村虎蔵 (1873-1943) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1943没（PD確定） | G | 4/4 | 8 | [022_hanasaka_jijii.musicxml](./022_hanasaka_jijii.musicxml) |
| 023 | かたつむり | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | D | 4/4 | 6 | [023_katatsumuri.musicxml](./023_katatsumuri.musicxml) |
| 024 | 日の丸の旗 | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | F | 4/4 | 8 | [024_hinomaru.musicxml](./024_hinomaru.musicxml) |
| 025 | 池の鯉 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 4/4 | 12 | [025_ike_no_koi.musicxml](./025_ike_no_koi.musicxml) |
| 026 | あさがお | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | 6 | [026_asagao.musicxml](./026_asagao.musicxml) |
| 027 | 田植 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 4/4 | 20 | [027_taue.musicxml](./027_taue.musicxml) |
| 028 | 青葉 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | D | 4/4 | 16 | [028_aoba.musicxml](./028_aoba.musicxml) |
| 029 | 月（でたでた月が） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | 6 | [029_tsuki.musicxml](./029_tsuki.musicxml) |
| 030 | お江戸日本橋 | 日本伝統民謡 | 東京都民謡 | 東京都民謡 | 江戸時代伝承民謡（PD確定） | Gm | 4/4 | 16 | [030_oedo_nihonbashi.musicxml](./030_oedo_nihonbashi.musicxml) |
| 031 | 紙鳶の歌（たこのうた） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | 8 | [031_tako_no_uta.musicxml](./031_tako_no_uta.musicxml) |
| 032 | 鎌倉 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1910年文部省公表（PD確定） | Em | 4/4 | 12 | [032_kamakura.musicxml](./032_kamakura.musicxml) |
| 033 | 電車ごっこ | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 4/4 | 12 | [033_densha_gokko.musicxml](./033_densha_gokko.musicxml) |
| 034 | おきあがりこぼし | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | 8 | [034_okiagari_koboshi.musicxml](./034_okiagari_koboshi.musicxml) |
| 035 | いなかの四季 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | F | 4/4 | 12 | [035_inaka_no_shiki.musicxml](./035_inaka_no_shiki.musicxml) |
| 036 | 四季の雨 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | G | 4/4 | 13 | [036_shiki_no_ame.musicxml](./036_shiki_no_ame.musicxml) |
| 037 | 風鈴 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | F | 4/4 | 12 | [037_fuurin.musicxml](./037_fuurin.musicxml) |
| 038 | 青葉の笛 | 明治唱歌 | 田村虎蔵 (1873-1943) | 大和田建樹 (1857-1910) | 作詞1910没・作曲1943没（PD確定） | Dm | 3/4 | 16 | [038_aoba_no_fue.musicxml](./038_aoba_no_fue.musicxml) |
| 039 | 鉄道唱歌 | 明治唱歌 | 多梅稚 (1869-1920) | 大和田建樹 (1857-1910) | 作詞1910没・作曲1920没（PD確定） | G | 4/4 | 8 | [039_tetsudo_shoka.musicxml](./039_tetsudo_shoka.musicxml) |
| 040 | 仰げば尊し | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1884年文部省公表（PD確定） | E | 3/4 | 16 | [040_aogeba_toutoshi.musicxml](./040_aogeba_toutoshi.musicxml) |
| 041 | 花 | 明治歌曲・唱歌 | 滝廉太郎 (1879-1903) | 武島羽衣 (1872-1967) | 作詞1967没・作曲1903没（PD確定） | G | 4/4 | 16 | [041_hana.musicxml](./041_hana.musicxml) |
| 042 | 荒城の月 | 明治歌曲・唱歌 | 滝廉太郎 (1879-1903) | 土井晩翠 (1871-1952) | 作詞1952没・作曲1903没（PD確定） | Bm | 4/4 | 16 | [042_kojo_no_tsuki.musicxml](./042_kojo_no_tsuki.musicxml) |
| 043 | 箱根八里 | 明治歌曲・唱歌 | 滝廉太郎 (1879-1903) | 鳥居忱 (1853-1917) | 作詞1917没・作曲1903没（PD確定） | C | 4/4 | 32 | [043_hakone_hachiri.musicxml](./043_hakone_hachiri.musicxml) |
| 044 | 金太郎 | 明治童謡・唱歌 | 田村虎蔵 (1873-1943) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1943没（PD確定） | F | 4/4 | 6 | [044_kintaro.musicxml](./044_kintaro.musicxml) |
| 045 | 一寸法師 | 明治童謡・唱歌 | 田村虎蔵 (1873-1943) | 巌谷小波 (1870-1933) | 作詞1933没・作曲1943没（PD確定） | F | 4/4 | 8 | [045_issun_boshi.musicxml](./045_issun_boshi.musicxml) |
| 046 | うさぎとかめ | 明治童謡・唱歌 | 納所弁次郎 (1865-1936) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1936没（PD確定） | D | 4/4 | 8 | [046_usagi_to_kame.musicxml](./046_usagi_to_kame.musicxml) |
| 047 | さるかに | 明治童謡・唱歌 | 納所弁次郎 (1865-1936) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1936没（PD確定） | D | 4/4 | 8 | [047_sarukani.musicxml](./047_sarukani.musicxml) |
| 048 | 赤とんぼ | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 三木露風 (1889-1964) | 作詞1964没・作曲1965没（PD確定） | Eb | 3/4 | 8 | [048_akatombo.musicxml](./048_akatombo.musicxml) |
| 049 | この道 | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | G#m | 3/4 | 8 | [049_kono_michi.musicxml](./049_kono_michi.musicxml) |
| 050 | ペチカ | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | D | 4/4 | 6 | [050_pechika.musicxml](./050_pechika.musicxml) |
| 051 | 待ちぼうけ | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | D | 4/4 | 8 | [051_machibouke.musicxml](./051_machibouke.musicxml) |
| 052 | あわて床屋 | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | C | 4/4 | 14 | [052_awate_tokoya.musicxml](./052_awate_tokoya.musicxml) |
| 053 | シャボン玉 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | D | 4/4 | 6 | [053_shabondama.musicxml](./053_shabondama.musicxml) |
| 054 | 雨降りお月さん | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | C | 3/4 | 24 | [054_amefuri_otsukisan.musicxml](./054_amefuri_otsukisan.musicxml) |
| 055 | 證城寺の狸囃子 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | C | 4/4 | 8 | [055_shojoji_no_tanukibayashi.musicxml](./055_shojoji_no_tanukibayashi.musicxml) |
| 056 | 黄金虫 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | Dm | 4/4 | 8 | [056_koganemushi.musicxml](./056_koganemushi.musicxml) |
| 057 | あの町この町 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | Dm | 4/4 | 8 | [057_ano_machi_kono_machi.musicxml](./057_ano_machi_kono_machi.musicxml) |
| 058 | 砂山 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 北原白秋 (1885-1942) | 作詞1942没・作曲1952没（PD確定） | Em | 4/4 | 12 | [058_sunayama.musicxml](./058_sunayama.musicxml) |
| 059 | 船頭小唄 | 大正抒情歌 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | Cm | 4/4 | 20 | [059_sendou_kouta.musicxml](./059_sendou_kouta.musicxml) |
| 060 | ゴンドラの唄 | 大正抒情歌 | 中山晋平 (1887-1952) | 吉井勇 (1886-1960) | 作詞1960没・作曲1952没（PD確定） | C | 4/4 | 9 | [060_gondola_no_uta.musicxml](./060_gondola_no_uta.musicxml) |
| 061 | カチューシャの唄 | 大正抒情歌 | 中山晋平 (1887-1952) | 島村抱月・相馬御風 | 作詞1918/1950没・作曲1952没（PD確定） | F | 4/4 | 10 | [061_katyusha_no_uta.musicxml](./061_katyusha_no_uta.musicxml) |
| 062 | 背くらべ | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 海野厚 (1896-1925) | 作詞1925没・作曲1952没（PD確定） | D | 4/4 | 18 | [062_sekurabe.musicxml](./062_sekurabe.musicxml) |
| 063 | あめふり | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 北原白秋 (1885-1942) | 作詞1942没・作曲1952没（PD確定） | C | 4/4 | 12 | [063_amefuri.musicxml](./063_amefuri.musicxml) |
| 064 | 七つの子 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | Em | 4/4 | 12 | [064_nanatsu_no_ko.musicxml](./064_nanatsu_no_ko.musicxml) |
| 065 | 赤い靴 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | Cm | 4/4 | 8 | [065_akai_kutsu.musicxml](./065_akai_kutsu.musicxml) |
| 066 | 青い眼の人形 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | Em | 4/4 | 20 | [066_aoi_me_no_ningyo.musicxml](./066_aoi_me_no_ningyo.musicxml) |
| 067 | 十五夜お月さん | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | Em | 4/4 | 8 | [067_jugoya_otsukisan.musicxml](./067_jugoya_otsukisan.musicxml) |
| 068 | 浜辺の歌 | 大正抒情歌 | 成田為三 (1893-1945) | 林古渓 (1875-1947) | 作詞1947没・作曲1945没（PD確定） | A | 3/4 | 16 | [068_hamabe_no_uta.musicxml](./068_hamabe_no_uta.musicxml) |
| 069 | 赤い鳥小鳥 | 大正・昭和初期童謡 | 成田為三 (1893-1945) | 北原白秋 (1885-1942) | 作詞1942没・作曲1945没（PD確定） | F | 4/4 | 9 | [069_akai_tori_kotori.musicxml](./069_akai_tori_kotori.musicxml) |
| 070 | 靴が鳴る | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 清水かつら (1898-1951) | 作詞1951没・作曲1952没（PD確定） | C | 4/4 | 16 | [070_kutsu_ga_naru.musicxml](./070_kutsu_ga_naru.musicxml) |
| 071 | 叱られて | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 清水かつら (1898-1951) | 作詞1951没・作曲1952没（PD確定） | Fm | 4/4 | 22 | [071_shikararete.musicxml](./071_shikararete.musicxml) |
| 072 | 浜千鳥 | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 鹿島鳴秋 (1891-1954) | 作詞1954没・作曲1952没（PD確定） | C | 3/4 | 31 | [072_hamachidori.musicxml](./072_hamachidori.musicxml) |
| 073 | 雀の学校 | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 清水かつら (1898-1951) | 作詞1951没・作曲1952没（PD確定） | D | 4/4 | 16 | [073_suzume_no_gakkou.musicxml](./073_suzume_no_gakkou.musicxml) |
| 074 | 春よ来い | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 相馬御風 (1883-1950) | 作詞1950没・作曲1952没（PD確定） | A | 4/4 | 8 | [074_haru_yo_koi.musicxml](./074_haru_yo_koi.musicxml) |
| 075 | 雨（あめがふります） | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 北原白秋 (1885-1942) | 作詞1942没・作曲1952没（PD確定） | Cm | 4/4 | 12 | [075_ame_furimasu.musicxml](./075_ame_furimasu.musicxml) |
| 076 | ゆりかごのうた | 大正・昭和初期童謡 | 草川信 (1893-1948) | 北原白秋 (1885-1942) | 作詞1942没・作曲1948没（PD確定） | F | 4/4 | 8 | [076_yurikago_no_uta.musicxml](./076_yurikago_no_uta.musicxml) |
| 077 | どこかで春が | 大正・昭和初期童謡 | 草川信 (1893-1948) | 百田宗治 (1893-1955) | 作詞1955没・作曲1948没（PD確定） | G | 4/4 | 14 | [077_dokokade_haru_ga.musicxml](./077_dokokade_haru_ga.musicxml) |
| 078 | みどりのそよ風 | 大正・昭和初期童謡 | 草川信 (1893-1948) | 清水かつら (1898-1951) | 作詞1951没・作曲1948没（PD確定） | G | 4/4 | 16 | [078_midori_no_soyokaze.musicxml](./078_midori_no_soyokaze.musicxml) |
| 079 | どんぐりころころ | 大正・昭和初期童謡 | 梁田貞 (1885-1959) | 青木存義 (1879-1935) | 作詞1935没・作曲1959没（PD確定） | C | 4/4 | 8 | [079_donguri_korokoro.musicxml](./079_donguri_korokoro.musicxml) |
| 080 | 早春賦 | 大正唱歌・抒情歌 | 中田章 (1886-1931) | 吉丸一昌 (1873-1916) | 作詞1916没・作曲1931没（PD確定） | F | 4/4 | 13 | [080_soshunfu.musicxml](./080_soshunfu.musicxml) |
| 081 | かもめの水兵さん | 昭和初期童謡 | 河村光陽 (1897-1946) | 武内俊子 (1905-1945) | 作詞1945没・作曲1946没（PD確定） | C | 4/4 | 8 | [081_kamome_no_suiheisan.musicxml](./081_kamome_no_suiheisan.musicxml) |
| 082 | おもちゃのマーチ | 大正・昭和初期童謡 | 小田島樹人 (1885-1959) | 海野厚 (1896-1925) | 作詞1925没・作曲1959没（PD確定） | F | 4/4 | 8 | [082_omocha_no_march.musicxml](./082_omocha_no_march.musicxml) |
| 083 | 蛍の光 | 訳詞唱歌・文部省唱歌 | スコットランド民謡 | 稲垣千穎 (1845-1913) | 作詞1913没・民謡（PD確定） | G | 4/4 | 16 | [083_hotaru_no_hikari.musicxml](./083_hotaru_no_hikari.musicxml) |
| 084 | 埴生の宿 | 訳詞唱歌・文部省唱歌 | ヘンリー・ビショップ (1786-1855) | 里見義 (1824-1886) | 作詞1886没・作曲1855没（PD確定） | C | 4/4 | 24 | [084_hanyu_no_yado.musicxml](./084_hanyu_no_yado.musicxml) |
| 085 | 旅愁 | 訳詞唱歌・明治唱歌 | ジョン・P・オードウェイ (1824-1880) | 犬童球渓 (1879-1943) | 作詞1943没・作曲1880没（PD確定） | Bb | 4/4 | 12 | [085_ryoshu.musicxml](./085_ryoshu.musicxml) |
| 086 | さくらさくら | 日本古謡 | 日本古謡 | 日本古謡 | 江戸時代伝承曲（PD確定） | Am | 4/4 | 14 | [086_sakura_sakura.musicxml](./086_sakura_sakura.musicxml) |
| 087 | うさぎ | 日本古謡 | 日本古謡 | 日本古謡 | 伝承曲（PD確定） | Am | 4/4 | 5 | [087_usagi.musicxml](./087_usagi.musicxml) |
| 088 | 江戸子守唄 | 日本古謡 | 日本古謡 | 日本古謡 | 江戸時代伝承曲（PD確定） | Dm | 4/4 | 8 | [088_edo_komoriuta.musicxml](./088_edo_komoriuta.musicxml) |
| 089 | ずいずいずっころばし | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Dm | 4/4 | 16 | [089_zuizuizukkorobashi.musicxml](./089_zuizuizukkorobashi.musicxml) |
| 090 | かごめかごめ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Cm | 4/4 | 6 | [090_kagome_kagome.musicxml](./090_kagome_kagome.musicxml) |
| 091 | 通りゃんせ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Dm | 4/4 | 19 | [091_toryanse.musicxml](./091_toryanse.musicxml) |
| 092 | あんたがたどこさ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Gm | 4/4 | 12 | [092_antagata_dokosa.musicxml](./092_antagata_dokosa.musicxml) |
| 093 | 花いちもんめ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Dm | 4/4 | 12 | [093_hana_ichimonme.musicxml](./093_hana_ichimonme.musicxml) |
| 094 | ソーラン節 | 日本伝統民謡 | 北海道民謡 | 北海道民謡 | 伝統民謡（PD確定） | Am | 4/4 | 12 | [094_soran_bushi.musicxml](./094_soran_bushi.musicxml) |
| 095 | 会津磐梯山 | 日本伝統民謡 | 福島県民謡 | 福島県民謡 | 伝統民謡（PD確定） | Am | 4/4 | 8 | [095_aizu_bandaisan.musicxml](./095_aizu_bandaisan.musicxml) |
| 096 | 花笠音頭 | 日本伝統民謡 | 山形県民謡 | 山形県民謡 | 伝統民謡（PD確定） | Em | 4/4 | 12 | [096_hanagasa_ondo.musicxml](./096_hanagasa_ondo.musicxml) |
| 097 | 木曾節 | 日本伝統民謡 | 長野県民謡 | 長野県民謡 | 伝統民謡（PD確定） | Dm | 4/4 | 6 | [097_kiso_bushi.musicxml](./097_kiso_bushi.musicxml) |
| 098 | 佐渡おけさ | 日本伝統民謡 | 新潟県民謡 | 新潟県民謡 | 伝統民謡（PD確定） | Am | 4/4 | 12 | [098_sado_okesa.musicxml](./098_sado_okesa.musicxml) |
| 099 | 黒田節 | 日本伝統民謡 | 福岡県民謡 | 福岡県民謡 | 伝統民謡（PD確定） | Gm | 4/4 | 16 | [099_kuroda_bushi.musicxml](./099_kuroda_bushi.musicxml) |
| 100 | 五木の子守唄 | 日本伝統民謡 | 熊本県民謡 | 熊本県民謡 | 伝統民謡（PD確定） | Am | 3/4 | 9 | [100_itsuki_no_komoriuta.musicxml](./100_itsuki_no_komoriuta.musicxml) |
