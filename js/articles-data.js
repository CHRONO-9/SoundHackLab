/**
 * SoundHack Lab — Articles Master Data (Organized by Level & Topic Links)
 */
window.SOUNDHACK_ARTICLES = [
  {
    id: "article-2",
    url: "article-2.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "初心者のための譜面の読み方 — まずは覚える最小限の基礎",
    practice: "練習：ド・レ・ミ・ファ・ソを1音ずつゆっくり弾いてみる",
    prereq: [],
    related: ["article-3", "article-7", "article-12"],
    youtubeId: "bk57aJ4Zyec"
  },
  {
    id: "article-3",
    url: "article-3.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "鍵盤の並びとリズムの基本 — 「ド」の位置と一定の拍子をつかむ",
    practice: "練習：4拍子メトロノームに合わせて1拍に1音ずつ弾く",
    prereq: ["article-2"],
    related: ["article-7", "article-9", "article-10"]
  },
  {
    id: "article-7",
    url: "article-7.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "音の呼び方の地図 — ドレミ・CDEFG・ツェーデー・ハニホを整理する",
    practice: "練習：まずは「ド＝C」「ソ＝G」「ラ＝A」を英語で言えるようにする",
    prereq: ["article-2", "article-3"],
    related: ["article-9", "article-4"]
  },
  {
    id: "article-9",
    url: "article-9.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "音と音の最小距離「半音・全音」と臨時記号（♯・♭・♮）",
    practice: "練習：ファ♯とシ♭を見つけ、黒鍵なしの半音（ミ-ファ）を確かめる",
    prereq: ["article-3", "article-7"],
    related: ["article-8", "article-21", "article-22"]
  },
  {
    id: "article-10",
    url: "article-10.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / RHYTHM 01",
    title: "リズム道場①【Lv1〜5】：四分・八分音符と四分休符の土台",
    practice: "練習：リズム道場 Lv1〜Lv5 を叩いて休符と八分音符に慣れる",
    prereq: ["article-3"],
    related: ["article-16", "article-11"]
  },
  {
    id: "article-16",
    url: "article-16.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / RHYTHM 02",
    title: "リズム道場②【Lv6〜10】：3/4・6/8拍子と八分休符（裏拍）のノリ",
    practice: "練習：Lv6（3/4ワルツ）と Lv9（6/8拍子）を精度80%以上で叩く",
    prereq: ["article-10", "article-11"],
    related: ["article-17", "article-6"]
  },
  {
    id: "article-17",
    url: "article-17.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / RHYTHM 03",
    title: "リズム道場③【Lv11〜15】：タイ（シンコペーション）と十六分音符",
    practice: "練習：Lv11（タイ）と Lv13（十六分音符）をノーミスで繋ぐ",
    prereq: ["article-16"],
    related: ["article-18", "article-6"]
  },
  {
    id: "article-18",
    url: "article-18.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / RHYTHM FINAL",
    title: "リズム道場④【Lv16〜20＋修了試験】：変拍子と全要素マスター",
    practice: "練習：🏆 修了試験（8小節チャレンジ）で精度80%以上を達成する",
    prereq: ["article-17"],
    related: ["article-6", "column-1"]
  },
  {
    id: "article-11",
    url: "article-11.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "音の長さを操る記号「付点・タイ・スラー」と「3拍子」の世界",
    practice: "練習：3拍子の1拍目でドを押し、3拍伸ばし切る感覚を掴む",
    prereq: ["article-2", "article-10"],
    related: ["article-16", "article-13"]
  },
  {
    id: "article-12",
    url: "article-12.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "低音を支える「ヘ音記号」と「大譜表」— 両手で音楽を見る視点",
    practice: "練習：中央のド（C4）を基準に音域の上下をイメージする",
    prereq: ["article-2", "article-3"],
    related: ["article-14", "article-28"]
  },
  {
    id: "article-13",
    url: "article-13.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "楽譜を「感情の地図」として読む（強弱・テンポ・反復記号）",
    practice: "練習：p（弱く）と f（強く）のニュアンスを意識して弾き分ける",
    prereq: ["article-2", "article-11"],
    related: ["article-14", "column-1"]
  },
  {
    id: "article-14",
    url: "article-14.html",
    level: "lv1",
    levelLabel: "LEVEL 01 / FOUNDATION",
    title: "指を自在に動かす基礎フォームと運指（指番号1〜5・親指くぐり）",
    practice: "練習：1・2・3 → 1・2・3・4・5 の親指くぐりを滑らかに動かす",
    prereq: ["article-3", "article-12"],
    related: ["article-8", "column-1"]
  },
  {
    id: "article-1",
    url: "article-1.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "なぜ「ドとソ」は美しいのか？ピタゴラスが見つけた『2：3』の魔法",
    practice: "練習：どの音からでも1度と5度（完全5度）を押さえる",
    prereq: ["article-3", "article-9"],
    related: ["article-29", "article-19", "article-20"],
    youtubeId: "lnOth7cukoU"
  },
  {
    id: "article-4",
    url: "article-4.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "固定ド・移動ド・度数 — 「響きの関係」を数字で捉える",
    practice: "練習：キーを変えても1・3・5度の明るい響きを見つけられる",
    prereq: ["article-7", "article-9"],
    related: ["article-5", "article-21", "article-8"]
  },
  {
    id: "article-5",
    url: "article-5.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "明るい音と暗い音 — たった1音（3度）の違いで表情が変わる仕組み",
    practice: "練習：3度の音を半音上下させてメジャーとマイナーを弾き分ける",
    prereq: ["article-4", "article-9"],
    related: ["article-27", "article-24", "article-8"]
  },
  {
    id: "article-8",
    url: "article-8.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "スケールの組み立て方 — 「全・全・半・全・全・全・半」の法則",
    practice: "練習：レ（D）から同じ歩幅でDメジャースケールを組み立てて弾く",
    prereq: ["article-9", "article-4"],
    related: ["article-22", "article-24", "article-26"]
  },
  {
    id: "article-19",
    url: "article-19.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "倍音と音色の正体 — 1つの音の中に隠れた「見えないオーケストラ」",
    practice: "練習：ド（A）を鳴らし、上のド（K）とソ（G5）が倍音として隠れているのを確かめる",
    prereq: ["article-1"],
    related: ["article-20", "article-27"]
  },
  {
    id: "article-20",
    url: "article-20.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "純正律と12平均律 — なぜピアノは「ほんの少し濁らせて」調律するのか",
    practice: "練習：Cメジャー（A+D+G）の3度の揺れと、5度（A+G）の澄み方を聴き比べる",
    prereq: ["article-1", "article-19"],
    related: ["article-22", "article-23"]
  },
  {
    id: "article-21",
    url: "article-21.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "度数の完全マップ — 「完全・長・短・増・減」を半音の数で整理する",
    practice: "練習：ド（A）に対しファ（F）・ファ♯（T）・ソ（G）を鳴らしトライトーンの緊張を掴む",
    prereq: ["article-4", "article-9"],
    related: ["article-27", "article-23", "article-5"]
  },
  {
    id: "article-22",
    url: "article-22.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "キー（調）と調号の法則 — なぜ♯と♭は決まった順番で増えるのか",
    practice: "練習：ファ（F）から白鍵で登り、シをシ♭（U）に変えてFメジャースケールを作る",
    prereq: ["article-8", "article-9"],
    related: ["article-23", "article-25"]
  },
  {
    id: "article-23",
    url: "article-23.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "五度圏（Circle of Fifths）の地図 — 12のキーをつなぐ魔法の時計",
    practice: "練習：C（A・D・G）→ F（F・H・K）→ G（G・J・L）→ C の滑らかなつながりを弾く",
    prereq: ["article-1", "article-22"],
    related: ["article-25", "article-28"]
  },
  {
    id: "article-24",
    url: "article-24.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "マイナースケールの3つの顔 — ナチュラル・ハーモニック・メロディックの正体",
    practice: "練習：ソ→ラ♭→シ♭→ドから、シ♮・ラ♮へ1音ずつ変えて表情の違いを味わう",
    prereq: ["article-8", "article-5"],
    related: ["article-25", "article-27"]
  },
  {
    id: "article-25",
    url: "article-25.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "平行調と同主調、そして転調 — 同じ材料で「景色」を切り替える魔法",
    practice: "練習：CとAmをそれぞれ鳴らしたあと同じ「ミ→レ→ド」を弾き、感情の切り替わりを確かめる",
    prereq: ["article-22", "article-24"],
    related: ["article-23", "column-2"]
  },
  {
    id: "article-26",
    url: "article-26.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "ペンタトニックスケール（ヨナ抜き）— なぜ「5音」にするとアドリブで外れないのか",
    practice: "練習：ファとシを封印し、ド・レ・ミ・ソ・ラだけで外れない即興メロディを30秒弾く",
    prereq: ["article-8"],
    related: ["article-29", "article-24", "column-2"]
  },
  {
    id: "article-27",
    url: "article-27.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "トライアド（3和音）の4つの性格 — 音階から和音が生まれる仕組み",
    practice: "練習：白鍵1つ飛ばし（A+D+G）を右へずらし、明暗とBdimの緊張感を耳で見つける",
    prereq: ["article-5", "article-21"],
    related: ["article-28", "column-2"]
  },
  {
    id: "article-29",
    url: "article-29.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM",
    title: "完全5度で音階を「生成」する — ピタゴラス音律と5音・7音・12音の誕生",
    practice: "練習：ド→ソ→レ→ラ→ミと5度で積み上げ、並べ替えると5音階（ペンタ）になることを弾いて確かめる",
    prereq: ["article-1", "article-8"],
    related: ["article-20", "article-23", "article-26"],
    youtubeId: "DSGV7Llsw9M"
  },
  {
    id: "article-28",
    url: "article-28.html",
    level: "lv2",
    levelLabel: "LEVEL 02 / MECHANISM FINAL",
    title: "転回形と声部連結（ヴォイスリーディング）— 「音の引っ越し」を最小にしてプロの音にする",
    practice: "練習：C第1転回（D・G・K）→ F（F・H・K）→ G第2転回（S・G・J）→ C を最小の動きで弾く",
    prereq: ["article-27", "article-12"],
    related: ["article-23", "column-2"]
  },
  {
    id: "article-6",
    url: "article-6.html",
    level: "lv4",
    levelLabel: "LEVEL 04 / ENSEMBLE",
    title: "ドラムの「合いの手」入門 — 会話の相槌のように音楽を色付ける仕組み",
    practice: "練習：合いの手ありのビートを聴きながら2〜3音でリズムの隙間を弾く",
    prereq: ["article-16", "article-17"],
    related: ["article-18", "article-26"]
  }
];

/**
 * SoundHack Lab — Bridge & Feature Columns Master Data
 */
window.SOUNDHACK_COLUMNS = [
  {
    id: "column-1",
    badge: "COL 01",
    url: "column-1.html",
    levelLabel: "BRIDGE COLUMN 01 / LEVEL 01 → 02",
    title: "「音を追う耳」から「響きを味わう耳」へ",
    summary: "Level 2へ進む前のひと休み：1音ずつ追う体験から、重なりを味わう耳へ",
    status: "published",
    prereq: ["article-2", "article-14"],
    related: ["article-1", "article-19", "article-5"]
  },
  {
    id: "column-2",
    badge: "COL 02",
    url: "column-2.html",
    levelLabel: "BRIDGE COLUMN 02 / LEVEL 02 → 03",
    title: "「音の設計図」から「物語を語るコード・スケール」へ",
    summary: "Level 3へ進む前のひと休み：1つの響きから、時間軸で動く感情の物語へ",
    status: "published",
    prereq: ["article-27", "article-28"],
    related: ["article-25", "article-26", "article-6"]
  },
  {
    id: "column-flute",
    badge: "COL",
    url: null,
    levelLabel: "BRIDGE COLUMN / LEVEL 03 → 04（準備中）",
    title: "フルートから学ぶ「息と歌心」— 倍音の体感と単旋律の表情づけ",
    summary: "呼吸と間（ま）が音楽に命を吹き込む仕組みを読み解くコラム（順次公開予定）",
    status: "upcoming",
    prereq: [],
    related: []
  }
];
