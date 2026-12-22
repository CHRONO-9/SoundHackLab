# パブリックドメイン 日本唱歌・童謡・民謡 リードシート集（全100曲）

日本の著作権法に基づき保護期間が満了しているパブリックドメイン楽曲（明治〜昭和初期の文部省唱歌、1967年以前没の作詞・作曲者作品、日本古謡・伝統民謡・わらべうた）のリードシート（メロディ＋コード記号＋歌詞）100曲の MusicXML 4.0 データ集です。

## ファイル構成
- `scores/leadsheets/*.musicxml`: 全100曲の MusicXML 4.0 リードシート
- `scores/leadsheets/pdf/*.pdf`: MuseScore 4 による清書済み PDF
- `scores/leadsheets/catalog.json`: 100曲メタデータ（JSON）
- `scripts/build_leadsheets.py`: MusicXML 一括生成・拍子バリデーションスクリプト
- `scripts/export_leadsheets_pdf.ps1`: MuseScore 4 一括 PDF 清書スクリプト

## 収録曲一覧（100曲）

| No. | 曲名 | カテゴリ | 作曲 | 作詞 | PD根拠 | 調 | 拍子 | ファイル |
|---:|---|---|---|---|---|---|---|---|
| 001 | 春が来た | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | C | 4/4 | [001_haru_ga_kita.musicxml](./001_haru_ga_kita.musicxml) |
| 002 | 春の小川 | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | C | 4/4 | [002_haru_no_ogawa.musicxml](./002_haru_no_ogawa.musicxml) |
| 003 | 朧月夜 | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | F | 3/4 | [003_oborozukiyo.musicxml](./003_oborozukiyo.musicxml) |
| 004 | 鯉のぼり（甍の波） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | C | 3/4 | [004_koinobori_mom.musicxml](./004_koinobori_mom.musicxml) |
| 005 | 茶摘 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | G | 2/4 | [005_chatsumi.musicxml](./005_chatsumi.musicxml) |
| 006 | 夏は来ぬ | 文部省唱歌・明治唱歌 | 小山作之助 (1864-1927) | 佐佐木信綱 (1872-1963) | 作詞1963没・作曲1927没（PD確定） | F | 4/4 | [006_natsu_wa_kinu.musicxml](./006_natsu_wa_kinu.musicxml) |
| 007 | 蛍（ほたるのひかり／尋常小学唱歌） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 4/4 | [007_hotaru.musicxml](./007_hotaru.musicxml) |
| 008 | 海（松原遠く） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | F | 3/4 | [008_umi_matsubara.musicxml](./008_umi_matsubara.musicxml) |
| 009 | 我は海の子 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1910年文部省公表（PD確定） | F | 4/4 | [009_ware_wa_umi_no_ko.musicxml](./009_ware_wa_umi_no_ko.musicxml) |
| 010 | ふじの山（あたまを雲の） | 文部省唱歌 | 文部省唱歌 | 巌谷小波 (1870-1933) | 作詞1933没・1910年文部省公表（PD確定） | F | 4/4 | [010_fuji_no_yama.musicxml](./010_fuji_no_yama.musicxml) |
| 011 | 桃太郎 | 文部省唱歌 | 岡野貞一 (1878-1941) | 文部省唱歌 | 作曲1941没・1911年文部省公表（PD確定） | C | 4/4 | [011_momotaro.musicxml](./011_momotaro.musicxml) |
| 012 | 浦島太郎 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 4/4 | [012_urashima_taro.musicxml](./012_urashima_taro.musicxml) |
| 013 | 牛若丸 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 2/4 | [013_ushiwakamaru.musicxml](./013_ushiwakamaru.musicxml) |
| 014 | 金太郎 | 明治童謡・唱歌 | 田村虎蔵 (1873-1943) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1943没（PD確定） | G | 2/4 | [014_kintaro.musicxml](./014_kintaro.musicxml) |
| 015 | 花咲爺 | 明治童謡・唱歌 | 田村虎蔵 (1873-1943) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1943没（PD確定） | C | 2/4 | [015_hanasaka_jijii.musicxml](./015_hanasaka_jijii.musicxml) |
| 016 | 一寸法師 | 明治童謡・唱歌 | 田村虎蔵 (1873-1943) | 巌谷小波 (1870-1933) | 作詞1933没・作曲1943没（PD確定） | C | 2/4 | [016_issun_boshi.musicxml](./016_issun_boshi.musicxml) |
| 017 | うさぎとかめ | 明治童謡・唱歌 | 納所弁次郎 (1865-1936) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1936没（PD確定） | F | 2/4 | [017_usagi_to_kame.musicxml](./017_usagi_to_kame.musicxml) |
| 018 | 大黒様 | 明治童謡・唱歌 | 田村虎蔵 (1873-1943) | 石原和三郎 (1865-1922) | 作詞1922没・作曲1943没（PD確定） | C | 2/4 | [018_daikokusama.musicxml](./018_daikokusama.musicxml) |
| 019 | かたつむり | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 2/4 | [019_katatsumuri.musicxml](./019_katatsumuri.musicxml) |
| 020 | 日の丸の旗 | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | C | 4/4 | [020_hinomaru.musicxml](./020_hinomaru.musicxml) |
| 021 | 池の鯉 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 2/4 | [021_ike_no_koi.musicxml](./021_ike_no_koi.musicxml) |
| 022 | 朝顔 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 4/4 | [022_asagao.musicxml](./022_asagao.musicxml) |
| 023 | 夕立 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 4/4 | [023_yuudachi.musicxml](./023_yuudachi.musicxml) |
| 024 | 田植 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 2/4 | [024_taue.musicxml](./024_taue.musicxml) |
| 025 | 青葉 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | F | 4/4 | [025_aoba.musicxml](./025_aoba.musicxml) |
| 026 | 紅葉（もみじ） | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | C | 4/4 | [026_momiji.musicxml](./026_momiji.musicxml) |
| 027 | 虫のこゑ | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1910年文部省公表（PD確定） | G | 4/4 | [027_mushi_no_koe.musicxml](./027_mushi_no_koe.musicxml) |
| 028 | 村祭 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | G | 4/4 | [028_muramatsuri.musicxml](./028_muramatsuri.musicxml) |
| 029 | 案山子（かかし） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 2/4 | [029_kakashi.musicxml](./029_kakashi.musicxml) |
| 030 | 雁（がん） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 4/4 | [030_kari.musicxml](./030_kari.musicxml) |
| 031 | 村の鍛冶屋 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | C | 4/4 | [031_mura_no_kajiya.musicxml](./031_mura_no_kajiya.musicxml) |
| 032 | 牧場の朝 | 文部省唱歌 | 船橋栄吉 (1889-1932) | 杉村楚人冠 (1872-1945) | 作詞1945没・作曲1932没（PD確定） | F | 3/4 | [032_makiba_no_asa.musicxml](./032_makiba_no_asa.musicxml) |
| 033 | 冬景色 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1913年文部省公表（PD確定） | F | 3/4 | [033_fuyugeshiki.musicxml](./033_fuyugeshiki.musicxml) |
| 034 | 冬の夜 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | G | 4/4 | [034_fuyu_no_yoru.musicxml](./034_fuyu_no_yoru.musicxml) |
| 035 | 故郷（ふるさと） | 文部省唱歌 | 岡野貞一 (1878-1941) | 高野辰之 (1876-1947) | 作詞1947没・作曲1941没（PD確定） | G | 3/4 | [035_furusato.musicxml](./035_furusato.musicxml) |
| 036 | 鉄道唱歌（東海道編） | 明治唱歌 | 多梅稚 (1869-1920) | 大和田建樹 (1857-1910) | 作詞1910没・作曲1920没（PD確定） | C | 2/4 | [036_tetsudo_shoka.musicxml](./036_tetsudo_shoka.musicxml) |
| 037 | 汽車（今は山中） | 文部省唱歌 | 大和田愛羅 (1886-1962) | 文部省唱歌 | 作曲1962没・1912年文部省公表（PD確定） | G | 2/4 | [037_kisha.musicxml](./037_kisha.musicxml) |
| 038 | 仰げば尊し | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1884年文部省公表（PD確定） | Eb | 6/8 | [038_aogeba_toutoshi.musicxml](./038_aogeba_toutoshi.musicxml) |
| 039 | 蛍の光 | 訳詞唱歌・文部省唱歌 | スコットランド民謡 | 稲垣千穎 (1845-1913) | 作詞1913没・民謡（PD確定） | F | 4/4 | [039_hotaru_no_hikari.musicxml](./039_hotaru_no_hikari.musicxml) |
| 040 | 埴生の宿 | 訳詞唱歌・文部省唱歌 | ヘンリー・ビショップ (1786-1855) | 里見義 (1824-1886) | 作詞1886没・作曲1855没（PD確定） | Eb | 4/4 | [040_hanyu_no_yado.musicxml](./040_hanyu_no_yado.musicxml) |
| 041 | 庭の千草 | 訳詞唱歌・文部省唱歌 | アイルランド民謡 | 里見義 (1824-1886) | 作詞1886没・民謡（PD確定） | F | 3/4 | [041_niwa_no_chigusa.musicxml](./041_niwa_no_chigusa.musicxml) |
| 042 | 故郷の空 | 訳詞唱歌・明治唱歌 | スコットランド民謡 | 大和田建樹 (1857-1910) | 作詞1910没・民謡（PD確定） | G | 4/4 | [042_furusato_no_sora.musicxml](./042_furusato_no_sora.musicxml) |
| 043 | 旅愁 | 訳詞唱歌・明治唱歌 | ジョン・P・オードウェイ (1824-1880) | 犬童球渓 (1879-1943) | 作詞1943没・作曲1880没（PD確定） | Eb | 4/4 | [043_ryoshu.musicxml](./043_ryoshu.musicxml) |
| 044 | 菊の花 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 2/4 | [044_kiku_no_hana.musicxml](./044_kiku_no_hana.musicxml) |
| 045 | 月（でたでた月が） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | G | 4/4 | [045_tsuki.musicxml](./045_tsuki.musicxml) |
| 046 | 兎（うさぎうさぎ） | 日本古謡・文部省唱歌 | 日本古謡 | 日本古謡 | 伝承曲・1911年文部省公表（PD確定） | Dm | 2/4 | [046_usagi.musicxml](./046_usagi.musicxml) |
| 047 | 雪達磨 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | F | 2/4 | [047_yukidaruma.musicxml](./047_yukidaruma.musicxml) |
| 048 | 紙鳶の歌（たこのうた） | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1911年文部省公表（PD確定） | C | 2/4 | [048_tako_no_uta.musicxml](./048_tako_no_uta.musicxml) |
| 049 | 餅つき | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1912年文部省公表（PD確定） | C | 2/4 | [049_mochitsuki.musicxml](./049_mochitsuki.musicxml) |
| 050 | 鎌倉 | 文部省唱歌 | 文部省唱歌 | 文部省唱歌 | 1910年文部省公表（PD確定） | F | 4/4 | [050_kamakura.musicxml](./050_kamakura.musicxml) |
| 051 | 花（春のうららの隅田川） | 明治歌曲・唱歌 | 滝廉太郎 (1879-1903) | 武島羽衣 (1872-1967) | 作詞1967没・作曲1903没（PD確定） | G | 2/4 | [051_hana.musicxml](./051_hana.musicxml) |
| 052 | 荒城の月 | 明治歌曲・唱歌 | 滝廉太郎 (1879-1903) | 土井晩翠 (1871-1952) | 作詞1952没・作曲1903没（PD確定） | Bm | 4/4 | [052_kojo_no_tsuki.musicxml](./052_kojo_no_tsuki.musicxml) |
| 053 | 箱根八里 | 明治歌曲・唱歌 | 滝廉太郎 (1879-1903) | 鳥居忱 (1853-1917) | 作詞1917没・作曲1903没（PD確定） | C | 4/4 | [053_hakone_hachiri.musicxml](./053_hakone_hachiri.musicxml) |
| 054 | 赤とんぼ | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 三木露風 (1889-1964) | 作詞1964没・作曲1965没（PD確定） | F | 3/4 | [054_akatombo.musicxml](./054_akatombo.musicxml) |
| 055 | この道 | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | F | 4/4 | [055_kono_michi.musicxml](./055_kono_michi.musicxml) |
| 056 | からたちの花 | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | G | 4/4 | [056_karatachi_no_hana.musicxml](./056_karatachi_no_hana.musicxml) |
| 057 | ペチカ | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | F | 4/4 | [057_pechika.musicxml](./057_pechika.musicxml) |
| 058 | 待ちぼうけ | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | C | 2/4 | [058_machibouke.musicxml](./058_machibouke.musicxml) |
| 059 | 砂山（山田耕筰曲） | 大正・昭和初期童謡 | 山田耕筰 (1886-1965) | 北原白秋 (1885-1942) | 作詞1942没・作曲1965没（PD確定） | Dm | 3/4 | [059_sunayama_yamada.musicxml](./059_sunayama_yamada.musicxml) |
| 060 | 砂山（中山晋平曲） | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 北原白秋 (1885-1942) | 作詞1942没・作曲1952没（PD確定） | Em | 4/4 | [060_sunayama_nakayama.musicxml](./060_sunayama_nakayama.musicxml) |
| 061 | シャボン玉 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | C | 4/4 | [061_shabondama.musicxml](./061_shabondama.musicxml) |
| 062 | 雨降りお月さん | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | G | 2/4 | [062_amefuri_otsukisan.musicxml](./062_amefuri_otsukisan.musicxml) |
| 063 | 証城寺の狸囃子 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | F | 2/4 | [063_shojoji_no_tanukibayashi.musicxml](./063_shojoji_no_tanukibayashi.musicxml) |
| 064 | 黄金虫 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | C | 2/4 | [064_koganemushi.musicxml](./064_koganemushi.musicxml) |
| 065 | あの町この町 | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | F | 2/4 | [065_ano_machi_kono_machi.musicxml](./065_ano_machi_kono_machi.musicxml) |
| 066 | 船頭小唄 | 大正抒情歌・新民謡 | 中山晋平 (1887-1952) | 野口雨情 (1882-1945) | 作詞1945没・作曲1952没（PD確定） | Am | 4/4 | [066_sendou_kouta.musicxml](./066_sendou_kouta.musicxml) |
| 067 | ゴンドラの唄 | 大正抒情歌 | 中山晋平 (1887-1952) | 吉井勇 (1886-1960) | 作詞1960没・作曲1952没（PD確定） | F | 3/4 | [067_gondola_no_uta.musicxml](./067_gondola_no_uta.musicxml) |
| 068 | カチューシャの唄 | 大正抒情歌 | 中山晋平 (1887-1952) | 島村抱月 (1871-1918) / 相馬御風 (1883-1950) | 作詞1918・1950没・作曲1952没（PD確定） | G | 2/4 | [068_katyusha_no_uta.musicxml](./068_katyusha_no_uta.musicxml) |
| 069 | 背くらべ | 大正・昭和初期童謡 | 中山晋平 (1887-1952) | 海野厚 (1896-1925) | 作詞1925没・作曲1952没（PD確定） | C | 2/4 | [069_sekurabe.musicxml](./069_sekurabe.musicxml) |
| 070 | 七つの子 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | C | 4/4 | [070_nanatsu_no_ko.musicxml](./070_nanatsu_no_ko.musicxml) |
| 071 | 赤い靴 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | Dm | 4/4 | [071_akai_kutsu.musicxml](./071_akai_kutsu.musicxml) |
| 072 | 青い眼の人形 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | G | 4/4 | [072_aoi_me_no_ningyo.musicxml](./072_aoi_me_no_ningyo.musicxml) |
| 073 | 十五夜お月さん | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 野口雨情 (1882-1945) | 作詞1945没・作曲1945没（PD確定） | F | 3/4 | [073_jugoya_otsukisan.musicxml](./073_jugoya_otsukisan.musicxml) |
| 074 | めえめえ児山羊 | 大正・昭和初期童謡 | 本居長世 (1885-1945) | 藤森秀夫 (1894-1962) | 作詞1962没・作曲1945没（PD確定） | G | 2/4 | [074_meemee_koyagi.musicxml](./074_meemee_koyagi.musicxml) |
| 075 | 浜辺の歌 | 大正抒情歌 | 成田為三 (1893-1945) | 林古渓 (1875-1947) | 作詞1947没・作曲1945没（PD確定） | Ab | 6/8 | [075_hamabe_no_uta.musicxml](./075_hamabe_no_uta.musicxml) |
| 076 | 赤い鳥小鳥 | 大正・昭和初期童謡 | 成田為三 (1893-1945) | 北原白秋 (1885-1942) | 作詞1942没・作曲1945没（PD確定） | F | 2/4 | [076_akai_tori_kotori.musicxml](./076_akai_tori_kotori.musicxml) |
| 077 | 靴が鳴る | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 清水かつら (1898-1951) | 作詞1951没・作曲1952没（PD確定） | C | 2/4 | [077_kutsu_ga_naru.musicxml](./077_kutsu_ga_naru.musicxml) |
| 078 | 叱られて | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 清水かつら (1898-1951) | 作詞1951没・作曲1952没（PD確定） | F | 3/4 | [078_shikararete.musicxml](./078_shikararete.musicxml) |
| 079 | 浜千鳥 | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 鹿島鳴秋 (1891-1954) | 作詞1954没・作曲1952没（PD確定） | Eb | 4/4 | [079_hamachidori.musicxml](./079_hamachidori.musicxml) |
| 080 | 雀の学校 | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 清水かつら (1898-1951) | 作詞1951没・作曲1952没（PD確定） | C | 2/4 | [080_suzume_no_gakkou.musicxml](./080_suzume_no_gakkou.musicxml) |
| 081 | 雨（あめがふります） | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 北原白秋 (1885-1942) | 作詞1942没・作曲1952没（PD確定） | F | 2/4 | [081_ame_furimasu.musicxml](./081_ame_furimasu.musicxml) |
| 082 | 春よ来い | 大正・昭和初期童謡 | 弘田龍太郎 (1892-1952) | 相馬御風 (1883-1950) | 作詞1950没・作曲1952没（PD確定） | C | 2/4 | [082_haru_yo_koi.musicxml](./082_haru_yo_koi.musicxml) |
| 083 | ゆりかごのうた | 大正・昭和初期童謡 | 草川信 (1893-1948) | 北原白秋 (1885-1942) | 作詞1942没・作曲1948没（PD確定） | F | 4/4 | [083_yurikago_no_uta.musicxml](./083_yurikago_no_uta.musicxml) |
| 084 | どこかで春が | 大正・昭和初期童謡 | 草川信 (1893-1948) | 百田宗治 (1893-1955) | 作詞1955没・作曲1948没（PD確定） | G | 3/4 | [084_dokokade_haru_ga.musicxml](./084_dokokade_haru_ga.musicxml) |
| 085 | どんぐりころころ | 大正・昭和初期童謡 | 梁田貞 (1885-1959) | 青木存義 (1879-1935) | 作詞1935没・作曲1959没（PD確定） | C | 2/4 | [085_donguri_korokoro.musicxml](./085_donguri_korokoro.musicxml) |
| 086 | 城ヶ島の雨 | 大正抒情歌 | 梁田貞 (1885-1959) | 北原白秋 (1885-1942) | 作詞1942没・作曲1959没（PD確定） | Em | 4/4 | [086_jogashima_no_ame.musicxml](./086_jogashima_no_ame.musicxml) |
| 087 | 出船 | 大正・昭和初期抒情歌 | 杉山長谷夫 (1889-1952) | 勝田香月 (1899-1966) | 作詞1966没・作曲1952没（PD確定） | Dm | 3/4 | [087_defune.musicxml](./087_defune.musicxml) |
| 088 | 宵待草 | 大正抒情歌 | 多忠亮 (1895-1929) | 竹久夢二 (1884-1934) | 作詞1934没・作曲1929没（PD確定） | Dm | 4/4 | [088_yoimachigusa.musicxml](./088_yoimachigusa.musicxml) |
| 089 | かもめの水兵さん | 昭和初期童謡 | 河村光陽 (1897-1946) | 武内俊子 (1905-1945) | 作詞1945没・作曲1946没（PD確定） | F | 4/4 | [089_kamome_no_suiheisan.musicxml](./089_kamome_no_suiheisan.musicxml) |
| 090 | おもちゃのマーチ | 大正・昭和初期童謡 | 小田島樹人 (1885-1959) | 海野厚 (1896-1925) | 作詞1925没・作曲1959没（PD確定） | C | 2/4 | [090_omocha_no_march.musicxml](./090_omocha_no_march.musicxml) |
| 091 | さくらさくら | 日本古謡・伝統曲 | 日本古謡 | 日本古謡 | 江戸時代伝承曲（PD確定） | Am | 4/4 | [091_sakura_sakura.musicxml](./091_sakura_sakura.musicxml) |
| 092 | ずいずいずっころばし | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | C | 2/4 | [092_zuizuizukkorobashi.musicxml](./092_zuizuizukkorobashi.musicxml) |
| 093 | かごめかごめ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Am | 2/4 | [093_kagome_kagome.musicxml](./093_kagome_kagome.musicxml) |
| 094 | 通りゃんせ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | Dm | 2/4 | [094_toryanse.musicxml](./094_toryanse.musicxml) |
| 095 | あんたがたどこさ | わらべうた | 日本伝承曲 | 日本伝承曲 | 伝統わらべうた（PD確定） | C | 2/4 | [095_antagata_dokosa.musicxml](./095_antagata_dokosa.musicxml) |
| 096 | ソーラン節 | 日本伝統民謡 | 北海道民謡 | 北海道民謡 | 伝統民謡（PD確定） | Em | 2/4 | [096_soran_bushi.musicxml](./096_soran_bushi.musicxml) |
| 097 | 炭坑節 | 日本伝統民謡 | 福岡県民謡 | 福岡県民謡 | 伝統民謡（PD確定） | Am | 2/4 | [097_tanko_bushi.musicxml](./097_tanko_bushi.musicxml) |
| 098 | 黒田節 | 日本伝統民謡 | 福岡県民謡 | 福岡県民謡 | 伝統民謡（PD確定） | Dm | 4/4 | [098_kuroda_bushi.musicxml](./098_kuroda_bushi.musicxml) |
| 099 | 木曽節 | 日本伝統民謡 | 長野県民謡 | 長野県民謡 | 伝統民謡（PD確定） | C | 2/4 | [099_kiso_bushi.musicxml](./099_kiso_bushi.musicxml) |
| 100 | 江戸子守唄（ねんねんころりよ） | 日本古謡・子守唄 | 日本古謡 | 日本古謡 | 江戸時代伝承曲（PD確定） | Dm | 4/4 | [100_edo_komoriuta.musicxml](./100_edo_komoriuta.musicxml) |
