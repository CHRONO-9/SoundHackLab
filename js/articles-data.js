/**
 * オトトキ — Levels, Articles & Columns Master Data
 */
window.SOUNDHACK_LEVELS = [
  {
    id: "lv1",
    title: "基礎知識",
    subtitle: "FOUNDATION",
    url: "level-1.html",
    description: "フルート入門（構え・音出し）から譜面の読み方・鍵盤の位置・リズム道場・表現記号まで、音楽の土台を身につけます。",
    bridgeColumnId: "column-1",
    categories: [
      {
        id: "lv1-flute",
        title: "フルート入門・音出しと構え",
        description: "楽器の構造と構え方、腹式呼吸、最初の1音を鳴らすアンブシュアとロングトーンの基本を学びます。"
      },
      {
        id: "lv1-pitch",
        title: "音の高さと鍵盤・譜読みの基本",
        description: "五線譜・加線の読み方、鍵盤の位置、音名の呼び方、半音・全音、フルートの運指ルールを掴みます。"
      },
      {
        id: "lv1-rhythm",
        title: "リズムの基礎と実践道場",
        description: "音符・休符の長さの仕組みと、メトロノームに合わせた実践トレーニング（道場①〜④）です。"
      },
      {
        id: "lv1-notation",
        title: "大譜表・表現記号・アーティキュレーション",
        description: "両手で楽譜を見る視点、強弱や反復記号、タンギング・スラーなどの表現と演奏フォームを学びます。"
      }
    ]
  },
  {
    id: "lv2",
    title: "音の仕組み",
    subtitle: "MECHANISM",
    url: "level-2.html",
    description: "倍音・音律・度数・スケール・五度圏・トライアドなど、「なぜそう響くのか」の仕組みを解き明かします。",
    bridgeColumnId: "column-2",
    categories: [
      {
        id: "lv2-acoustics",
        title: "音響と音律の仕組み",
        description: "音の協和の理由（2:3の比率）、倍音、純正律と平均律、ピタゴラス音律の成り立ちを探ります。"
      },
      {
        id: "lv2-interval",
        title: "度数と響きの関係",
        description: "音と音の距離を「度数」で捉え、メジャー・マイナーの明暗や響きの性格を理解します。"
      },
      {
        id: "lv2-scale",
        title: "スケール・調・五度圏",
        description: "音階の組み立て方、調号の法則、五度圏、マイナースケールや転調の仕組みを整理します。"
      },
      {
        id: "lv2-chord",
        title: "和音（トライアド）の基礎",
        description: "3和音の4つの性格と、転回形・声部連結による滑らかな和音のつなぎ方を学びます。"
      }
    ]
  },
  {
    id: "lv3",
    title: "コード・スケール",
    subtitle: "CHORD & SCALE",
    url: "level-3.html",
    description: "ダイアトニックコード、コード進行の機能、セブンスコードや単旋律からの和音の聴き方を学びます。",
    bridgeColumnId: "column-3",
    categories: [
      {
        id: "lv3-chord",
        title: "コードと機能和声の仕組み",
        description: "セブンスコード、ダイアトニックコード、機能和声（緊張と解決）など楽曲の骨格を理解します。"
      },
      {
        id: "lv3-melody",
        title: "単旋律とハーモニーの接点",
        description: "和音の中の自分の役割（1・3・5・7度）、純正律のハモり方、非和声音の歌わせ方を学びます。"
      }
    ]
  },
  {
    id: "lv4",
    title: "アンサンブル",
    subtitle: "ENSEMBLE",
    url: "level-4.html",
    description: "チューニング、指揮と呼吸の共有、セクションブレンドなど、吹奏楽や合奏で演奏するための実践を学びます。",
    bridgeColumnId: null,
    categories: [
      {
        id: "lv4-tuning",
        title: "ピッチ・呼吸・指揮の共有",
        description: "耳でのチューニング、音域別の音程補正、指揮のアインザッツとブレスの合わせ方を身につけます。"
      },
      {
        id: "lv4-rhythm-ensemble",
        title: "セクション・合奏実践",
        description: "木管・金管・打楽器との距離感や役割切り替え、基礎合奏から曲合奏へのつなぎ方を実践します。"
      }
    ]
  },
  {
    id: "lv5",
    title: "アレンジ",
    subtitle: "ARRANGEMENT",
    url: "level-5.html",
    description: "ドラムビート、ベースライン、耳コピとコード付け、白玉から刻み・アルペジオへの伴奏展開など、曲を彩る編曲技法を身につけます。",
    bridgeColumnId: null,
    categories: [
      {
        id: "lv5-rhythm-bass",
        title: "ドラム・ベースのリズムアレンジ",
        description: "8ビート・16ビート・4つ打ちのビート設計と、曲を支えるベースラインの作り方を学びます。"
      },
      {
        id: "lv5-earcopy",
        title: "耳コピとコード付け",
        description: "曲のキー（主音）とベース音を耳で探し、メロディに主要コードを当てはめる手順を学びます。"
      },
      {
        id: "lv5-backing",
        title: "コード伴奏とアレンジパターン",
        description: "白玉コードから刻み・アルペジオ、歌を引き立てる引き算の伴奏アレンジを身につけます。"
      }
    ]
  },
  {
    id: "goal",
    title: "アドリブ・作曲",
    subtitle: "IMPROVISATION & COMPOSITION",
    url: "level-goal.html",
    description: "知識ゼロ・楽器ゼロからの作曲入門、メロディ構築、1曲の仕上げ、さらにアドリブ・即興実践までを学びます。",
    bridgeColumnId: null,
    categories: [
      {
        id: "goal-compose-start",
        title: "ゼロからの作曲入門",
        description: "楽器が弾けなくても鼻歌とピアノロールで作曲を始めるための基本アプローチを学びます。"
      },
      {
        id: "goal-melody",
        title: "コード進行とメロディ構築",
        description: "モチーフの反復と変化、音域のクライマックス設計で「歌うメロディ」を作ります。"
      },
      {
        id: "goal-song-finish",
        title: "1曲の構成と仕上げ",
        description: "イントロ・Aメロ・Bメロ・サビの全体設計と、ミックス基礎・書き出しまでを完成させます。"
      },
      {
        id: "goal-adlib",
        title: "アドリブ・即興実践",
        description: "1コードでの即興遊びからガイドトーンでの着地、コール＆レスポンスまでを実践します。"
      }
    ]
  }
];

window.SOUNDHACK_ARTICLES = [
  {
    id: "article-2",
    url: "article-2.html",
    date: "2026-01-07",
    level: "lv1",
    difficulty: 1,
    category: "lv1-pitch",
    levelLabel: "基礎知識 / 音の高さと鍵盤・譜読みの基本",
    title: "初心者のための譜面の読み方 — まずは覚える最小限の基礎",
    practice: "練習：ド・レ・ミ・ファ・ソを1音ずつゆっくり弾いてみる",
    related: ["article-3", "article-7", "article-12"]
  },
  {
    id: "article-3",
    url: "article-3.html",
    date: "2026-01-11",
    level: "lv1",
    difficulty: 1,
    category: "lv1-pitch",
    levelLabel: "基礎知識 / 音の高さと鍵盤・譜読みの基本",
    title: "鍵盤の並びとリズムの基本 — 「ド」の位置と一定の拍子をつかむ",
    practice: "練習：4拍子メトロノームに合わせて1拍に1音ずつ弾く",
    related: ["article-7", "article-9", "article-10"]
  },
  {
    id: "article-7",
    url: "article-7.html",
    date: "2026-01-27",
    level: "lv1",
    difficulty: 1,
    category: "lv1-pitch",
    levelLabel: "基礎知識 / 音の高さと鍵盤・譜読みの基本",
    title: "音の呼び方の地図 — ドレミ・CDEFG・ツェーデー・ハニホを整理する",
    practice: "練習：まずは「ド＝C」「ソ＝G」「ラ＝A」を英語で言えるようにする",
    related: ["article-9", "article-4"]
  },
  {
    id: "article-9",
    url: "article-9.html",
    date: "2026-02-06",
    level: "lv1",
    difficulty: 1,
    category: "lv1-pitch",
    levelLabel: "基礎知識 / 音の高さと鍵盤・譜読みの基本",
    title: "音と音の最小距離「半音・全音」と臨時記号（♯・♭・♮）",
    practice: "練習：ファ♯とシ♭を見つけ、黒鍵なしの半音（ミ-ファ）を確かめる",
    related: ["article-8", "article-21", "article-22"]
  },
  {
    id: "article-10",
    url: "article-10.html",
    date: "2026-02-10",
    level: "lv1",
    difficulty: 1,
    category: "lv1-rhythm",
    levelLabel: "基礎知識 / リズムの基礎と実践道場",
    title: "リズム道場①【Lv1〜5】：四分・八分音符と四分休符の土台",
    practice: "練習：リズム道場 Lv1〜Lv5 を叩いて休符と八分音符に慣れる",
    related: ["article-16", "article-11"]
  },
  {
    id: "article-11",
    url: "article-11.html",
    date: "2026-02-14",
    level: "lv1",
    difficulty: 1,
    category: "lv1-rhythm",
    levelLabel: "基礎知識 / リズムの基礎と実践道場",
    title: "音の長さを操る記号「付点・タイ・スラー」と「3拍子」の世界",
    practice: "練習：3拍子の1拍目でドを押し、3拍伸ばし切る感覚を掴む",
    related: ["article-16", "article-13"]
  },
  {
    id: "article-16",
    url: "article-16.html",
    date: "2026-03-03",
    level: "lv1",
    difficulty: 2,
    category: "lv1-rhythm",
    levelLabel: "基礎知識 / リズムの基礎と実践道場",
    title: "リズム道場②【Lv6〜10】：3/4・6/8拍子と八分休符（裏拍）のノリ",
    practice: "練習：Lv6（3/4ワルツ）と Lv9（6/8拍子）を精度80%以上で叩く",
    related: ["article-17", "article-6"]
  },
  {
    id: "article-17",
    url: "article-17.html",
    date: "2026-03-07",
    level: "lv1",
    difficulty: 2,
    category: "lv1-rhythm",
    levelLabel: "基礎知識 / リズムの基礎と実践道場",
    title: "リズム道場③【Lv11〜15】：タイ（シンコペーション）と十六分音符",
    practice: "練習：Lv11（タイ）と Lv13（十六分音符）をノーミスで繋ぐ",
    related: ["article-18", "article-6"]
  },
  {
    id: "article-18",
    url: "article-18.html",
    date: "2026-03-11",
    level: "lv1",
    difficulty: 3,
    category: "lv1-rhythm",
    levelLabel: "基礎知識 / リズムの基礎と実践道場",
    title: "リズム道場④【Lv16〜20＋修了試験】：変拍子と全要素マスター",
    practice: "練習：🏆 修了試験（8小節チャレンジ）で精度80%以上を達成する",
    related: ["article-6", "column-1"]
  },
  {
    id: "article-12",
    url: "article-12.html",
    date: "2026-02-18",
    level: "lv1",
    difficulty: 1,
    category: "lv1-notation",
    levelLabel: "基礎知識 / 大譜表・表現記号・アーティキュレーション",
    title: "低音を支える「ヘ音記号」と「大譜表」— 両手で音楽を見る視点",
    practice: "練習：中央のド（C4）を基準に音域の上下をイメージする",
    related: ["article-14", "article-28"]
  },
  {
    id: "article-13",
    url: "article-13.html",
    date: "2026-02-22",
    level: "lv1",
    difficulty: 1,
    category: "lv1-notation",
    levelLabel: "基礎知識 / 大譜表・表現記号・アーティキュレーション",
    title: "楽譜を「感情の地図」として読む（強弱・テンポ・反復記号）",
    practice: "練習：p（弱く）と f（強く）のニュアンスを意識して弾き分ける",
    related: ["article-14", "column-1"]
  },
  {
    id: "article-14",
    url: "article-14.html",
    date: "2026-02-26",
    level: "lv1",
    difficulty: 1,
    category: "lv1-notation",
    levelLabel: "基礎知識 / 大譜表・表現記号・アーティキュレーション",
    title: "指を自在に動かす基礎フォームと運指（指番号1〜5・親指くぐり）",
    practice: "練習：1・2・3 → 1・2・3・4・5 の親指くぐりを滑らかに動かす",
    related: ["article-8", "column-1"]
  },
  {
    id: "article-1",
    url: "article-1.html",
    date: "2026-01-03",
    level: "lv2",
    difficulty: 2,
    category: "lv2-acoustics",
    levelLabel: "音の仕組み / 音響と音律の仕組み",
    title: "なぜ「ドとソ」は美しいのか？ピタゴラスが見つけた『2：3』の魔法",
    practice: "練習：どの音からでも1度と5度（完全5度）を押さえる",
    related: ["article-29", "article-19", "article-20"]
  },
  {
    id: "article-4",
    url: "article-4.html",
    date: "2026-01-15",
    level: "lv2",
    difficulty: 2,
    category: "lv2-interval",
    levelLabel: "音の仕組み / 度数と響きの関係",
    title: "固定ド・移動ド・度数 — 「響きの関係」を数字で捉える",
    practice: "練習：キーを変えても1・3・5度の明るい響きを見つけられる",
    related: ["article-5", "article-21", "article-8"]
  },
  {
    id: "article-5",
    url: "article-5.html",
    date: "2026-01-19",
    level: "lv2",
    difficulty: 2,
    category: "lv2-interval",
    levelLabel: "音の仕組み / 度数と響きの関係",
    title: "明るい音と暗い音 — たった1音（3度）の違いで表情が変わる仕組み",
    practice: "練習：3度の音を半音上下させてメジャーとマイナーを弾き分ける",
    related: ["article-27", "article-24", "article-8"]
  },
  {
    id: "article-8",
    url: "article-8.html",
    date: "2026-02-02",
    level: "lv2",
    difficulty: 2,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "スケールの組み立て方 — 「全・全・半・全・全・全・半」の法則",
    practice: "練習：レ（D）から同じ歩幅でDメジャースケールを組み立てて弾く",
    related: ["article-22", "article-24", "article-26"]
  },
  {
    id: "article-19",
    url: "article-19.html",
    date: "2026-03-15",
    level: "lv2",
    difficulty: 2,
    category: "lv2-acoustics",
    levelLabel: "音の仕組み / 音響と音律の仕組み",
    title: "倍音と音色の正体 — 1つの音の中に隠れた「見えないオーケストラ」",
    practice: "練習：ド（A）を鳴らし、上のド（K）とソ（G5）が倍音として隠れているのを確かめる",
    related: ["article-20", "article-27"]
  },
  {
    id: "article-20",
    url: "article-20.html",
    date: "2026-03-19",
    level: "lv2",
    difficulty: 3,
    category: "lv2-acoustics",
    levelLabel: "音の仕組み / 音響と音律の仕組み",
    title: "純正律と12平均律 — なぜピアノは「ほんの少し濁らせて」調律するのか",
    practice: "練習：Cメジャー（A+D+G）の3度の揺れと、5度（A+G）の澄み方を聴き比べる",
    related: ["article-22", "article-23"]
  },
  {
    id: "article-21",
    url: "article-21.html",
    date: "2026-03-23",
    level: "lv2",
    difficulty: 2,
    category: "lv2-interval",
    levelLabel: "音の仕組み / 度数と響きの関係",
    title: "度数の完全マップ — 「完全・長・短・増・減」を半音の数で整理する",
    practice: "練習：ド（A）に対しファ（F）・ファ♯（T）・ソ（G）を鳴らしトライトーンの緊張を掴む",
    related: ["article-27", "article-23", "article-5"]
  },
  {
    id: "article-22",
    url: "article-22.html",
    date: "2026-03-27",
    level: "lv2",
    difficulty: 2,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "キー（調）と調号の法則 — なぜ♯と♭は決まった順番で増えるのか",
    practice: "練習：ファ（F）から白鍵で登り、シをシ♭（U）に変えてFメジャースケールを作る",
    related: ["article-23", "article-25"]
  },
  {
    id: "article-23",
    url: "article-23.html",
    date: "2026-04-02",
    level: "lv2",
    difficulty: 3,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "五度圏（Circle of Fifths）の地図 — 12のキーをつなぐ魔法の時計",
    practice: "練習：C（A・D・G）→ F（F・H・K）→ G（G・J・L）→ C の滑らかなつながりを弾く",
    related: ["article-25", "article-28"]
  },
  {
    id: "article-24",
    url: "article-24.html",
    date: "2026-04-06",
    level: "lv2",
    difficulty: 3,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "マイナースケールの3つの顔 — ナチュラル・ハーモニック・メロディックの正体",
    practice: "練習：ソ→ラ♭→シ♭→ドから、シ♮・ラ♮へ1音ずつ変えて表情の違いを味わう",
    related: ["article-25", "article-27"]
  },
  {
    id: "article-25",
    url: "article-25.html",
    date: "2026-04-10",
    level: "lv2",
    difficulty: 3,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "平行調と同主調、そして転調 — 同じ材料で「景色」を切り替える魔法",
    practice: "練習：CとAmをそれぞれ鳴らしたあと同じ「ミ→レ→ド」を弾き、感情の切り替わりを確かめる",
    related: ["article-23", "column-2"]
  },
  {
    id: "article-26",
    url: "article-26.html",
    date: "2026-04-14",
    level: "lv2",
    difficulty: 2,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "ペンタトニックスケール（ヨナ抜き）— なぜ「5音」にするとアドリブで外れないのか",
    practice: "練習：ファとシを封印し、ド・レ・ミ・ソ・ラだけで外れない即興メロディを30秒弾く",
    related: ["article-29", "article-24", "column-2"]
  },
  {
    id: "article-27",
    url: "article-27.html",
    date: "2026-04-18",
    level: "lv2",
    difficulty: 2,
    category: "lv2-chord",
    levelLabel: "音の仕組み / 和音（トライアド）の基礎",
    title: "トライアド（3和音）の4つの性格 — 音階から和音が生まれる仕組み",
    practice: "練習：白鍵1つ飛ばし（A+D+G）を右へずらし、明暗とBdimの緊張感を耳で見つける",
    related: ["article-28", "column-2"]
  },
  {
    id: "article-29",
    url: "article-29.html",
    date: "2026-04-26",
    level: "lv2",
    difficulty: 3,
    category: "lv2-acoustics",
    levelLabel: "音の仕組み / 音響と音律の仕組み",
    title: "完全5度で音階を「生成」する — ピタゴラス音律と5音・7音・12音の誕生",
    practice: "練習：ド→ソ→レ→ラ→ミと5度で積み上げ、並べ替えると5音階（ペンタ）になることを弾いて確かめる",
    related: ["article-20", "article-23", "article-26"]
  },
  {
    id: "article-28",
    url: "article-28.html",
    date: "2026-04-22",
    level: "lv2",
    difficulty: 3,
    category: "lv2-chord",
    levelLabel: "音の仕組み / 和音（トライアド）の基礎",
    title: "転回形と声部連結（ヴォイスリーディング）— 「音の引っ越し」を最小にしてプロの音にする",
    practice: "練習：C第1転回（D・G・K）→ F（F・H・K）→ G第2転回（S・G・J）→ C を最小の動きで弾く",
    related: ["article-23", "column-2"]
  },
  {
    id: "article-6",
    url: "article-6.html",
    date: "2026-01-23",
    level: "lv4",
    difficulty: 3,
    category: "lv4-rhythm-ensemble",
    levelLabel: "アンサンブル / セクション・合奏実践",
    title: "ドラムの「合いの手」入門 — 会話の相槌のように音楽を色付ける仕組み",
    practice: "練習：合いの手ありのビートを聴きながら2〜3音でリズムの隙間を弾く",
    related: ["article-18", "article-26"]
  },
  {
    id: "article-30",
    url: "article-30.html",
    date: "2026-05-03",
    level: "lv1",
    difficulty: 1,
    category: "lv1-flute",
    levelLabel: "基礎知識 / フルート入門・音出しと構え",
    title: "フルートの構造と構え方・腹式呼吸 — 無理なく息を届ける体の準備",
    practice: "練習：肩の力を抜いてお腹を膨らませ、細く長い息を8秒間まっすぐ吐き切る",
    related: ["article-31", "article-36"]
  },
  {
    id: "article-31",
    url: "article-31.html",
    date: "2026-05-07",
    level: "lv1",
    difficulty: 1,
    category: "lv1-flute",
    levelLabel: "基礎知識 / フルート入門・音出しと構え",
    title: "最初の1音を鳴らす — 頭部管と息の角度（アンブシュア）の仕組み",
    practice: "練習：頭部管だけで澄んだ1音を鳴らし、息の角度を上下に変えて音色の変化を聴く",
    related: ["article-30", "article-36", "article-37"]
  },
  {
    id: "article-32",
    url: "article-32.html",
    date: "2026-05-11",
    level: "lv1",
    difficulty: 1,
    category: "lv1-pitch",
    levelLabel: "基礎知識 / 音の高さと鍵盤・譜読みの基本",
    title: "五線の上の「加線」を一目で読む — フルート中高音域の譜読みトレーニング",
    practice: "練習：第5線の「ファ」を基準に、上の「ラ」「ド」「ミ」を瞬時に見分ける",
    related: ["article-2", "article-33"]
  },
  {
    id: "article-33",
    url: "article-33.html",
    date: "2026-05-15",
    level: "lv1",
    difficulty: 1,
    category: "lv1-pitch",
    levelLabel: "基礎知識 / 音の高さと鍵盤・譜読みの基本",
    title: "フルートの運指と指使いの基本 — 左右のルールと「替え指」の仕組み",
    practice: "練習：左手中心の「ソ・ラ・シ・ド」から右手を使う「ファ・ミ・レ」へ滑らかに繋ぐ",
    related: ["article-32", "article-34"]
  },
  {
    id: "article-34",
    url: "article-34.html",
    date: "2026-05-19",
    level: "lv1",
    difficulty: 1,
    category: "lv1-notation",
    levelLabel: "基礎知識 / 大譜表・表現記号・アーティキュレーション",
    title: "タンギング入門 — 舌のコントロールで音を「切る・つなぐ」仕組み",
    practice: "練習：「トゥ・トゥ・トゥ」と息の流れを止めずに舌先だけで音を区切る",
    related: ["article-35", "article-10"]
  },
  {
    id: "article-35",
    url: "article-35.html",
    date: "2026-05-23",
    level: "lv1",
    difficulty: 1,
    category: "lv1-notation",
    levelLabel: "基礎知識 / 大譜表・表現記号・アーティキュレーション",
    title: "アーティキュレーション入門 — スラー・スタッカート・テヌート・アクセントの吹き分け",
    practice: "練習：同じド・レ・ミをスラーとスタッカートで吹き分けてニュアンスの違いを確かめる",
    related: ["article-34", "article-13"]
  },
  {
    id: "article-36",
    url: "article-36.html",
    date: "2026-05-27",
    level: "lv1",
    difficulty: 1,
    category: "lv1-flute",
    levelLabel: "基礎知識 / フルート入門・音出しと構え",
    title: "ロングトーンと個人練習の組み立て方 — 音を安定させ、楽器をケアする",
    practice: "練習：1音8拍のロングトーンを1日5分から始め、練習後の水分拭き取りまで習慣化する",
    related: ["article-31", "article-47"]
  },
  {
    id: "article-37",
    url: "article-37.html",
    date: "2026-06-02",
    level: "lv2",
    difficulty: 2,
    category: "lv2-acoustics",
    levelLabel: "音の仕組み / 音響と音律の仕組み",
    title: "フルートの倍音とオクターブ吹き分け — 同じ指で高い音が出る音響の仕組み",
    practice: "練習：実験ボタンで倍音の立ち上がりを聴き、息のスピードで第2倍音へ切り替える感覚を掴む",
    related: ["article-19", "article-31"]
  },
  {
    id: "article-38",
    url: "article-38.html",
    date: "2026-06-06",
    level: "lv2",
    difficulty: 3,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "なぜ吹奏楽は「B♭（ベー）」と「E♭（エス）」が基準なのか？ — 移調楽器の仕組み",
    practice: "練習：C管（フルート）のドとB♭管（クラリネット・トランペット）のドの響きの違いを確かめる",
    related: ["article-7", "article-39"]
  },
  {
    id: "article-39",
    url: "article-39.html",
    date: "2026-06-10",
    level: "lv2",
    difficulty: 2,
    category: "lv2-scale",
    levelLabel: "音の仕組み / スケール・調・五度圏",
    title: "吹奏楽の定番キー「B♭・E♭・F・A♭」を攻略する — ♭系スケール実践",
    practice: "練習：B♭メジャースケール（シ♭とミ♭）をゆっくり上行・下行で鳴らしてみる",
    related: ["article-22", "article-23", "article-38"]
  },
  {
    id: "article-40",
    url: "article-40.html",
    date: "2026-06-14",
    level: "lv2",
    difficulty: 2,
    category: "lv2-interval",
    levelLabel: "音の仕組み / 度数と響きの関係",
    title: "アウフタクト（弱起）とフレーズの拍感 — 小節線をまたいで音楽を運ぶ仕組み",
    practice: "練習：4拍目から1拍目へ向かって息を送り、小節の頭に着地するフレーズを歌う",
    related: ["article-11", "article-16", "article-49"]
  },
  {
    id: "article-41",
    url: "article-41.html",
    date: "2026-06-18",
    level: "lv3",
    difficulty: 3,
    category: "lv3-chord",
    levelLabel: "コード・スケール / コードと機能和声の仕組み",
    title: "セブンスコード（4和音）の仕組み — 3和音に「7度」を加えて彩りを生む",
    practice: "練習：Cメジャー（3和音）にシ（長7度）やシ♭（短7度）を足して響きの変化を聴き比べる",
    related: ["article-27", "article-42"]
  },
  {
    id: "article-42",
    url: "article-42.html",
    date: "2026-06-22",
    level: "lv3",
    difficulty: 3,
    category: "lv3-chord",
    levelLabel: "コード・スケール / コードと機能和声の仕組み",
    title: "ダイアトニックコードの地図 — 7つの音階から生まれる「曲の骨格」",
    practice: "練習：Cメジャースケール上の7つのコード（C, Dm, Em, F, G, Am, Bm7♭5）を順に鳴らす",
    related: ["article-41", "article-43"]
  },
  {
    id: "article-43",
    url: "article-43.html",
    date: "2026-06-26",
    level: "lv3",
    difficulty: 3,
    category: "lv3-chord",
    levelLabel: "コード・スケール / コードと機能和声の仕組み",
    title: "機能和声（T・SD・D）— 安定・出発・緊張と解決の物語",
    practice: "練習：C（安定）→ F（出発）→ G7（緊張）→ C（解決）の流れを耳で追う",
    related: ["article-42", "article-44"]
  },
  {
    id: "article-44",
    url: "article-44.html",
    date: "2026-07-03",
    level: "lv3",
    difficulty: 3,
    category: "lv3-melody",
    levelLabel: "コード・スケール / 単旋律とハーモニーの接点",
    title: "単旋律しか吹かなくてもコードを知る理由 — 和音の中の「自分の役割（1・3・5・7度）」",
    practice: "練習：伴奏コードに対して自分の「ミ（3度）」がどれだけ表情を決めるか聴き比べる",
    related: ["article-43", "article-45"]
  },
  {
    id: "article-45",
    url: "article-45.html",
    date: "2026-07-07",
    level: "lv3",
    difficulty: 4,
    category: "lv3-melody",
    levelLabel: "コード・スケール / 単旋律とハーモニーの接点",
    title: "3度・5度・7度の純正律ハモり方 — 耳で音程を微調整する仕組み",
    practice: "練習：長3度を少し低めに調整したとき、波の「うなり」が消えて溶け合う瞬間を聴く",
    related: ["article-20", "article-44", "article-47"]
  },
  {
    id: "article-46",
    url: "article-46.html",
    date: "2026-07-11",
    level: "lv3",
    difficulty: 4,
    category: "lv3-melody",
    levelLabel: "コード・スケール / 単旋律とハーモニーの接点",
    title: "非和声音（経過音・刺繍音）の魔法 — メロディがコードの上で歌う仕組み",
    practice: "練習：コードの構成音「ド→ミ」の間に「レ（経過音）」を挟んで滑らかな歌い方を作る",
    related: ["article-44", "article-52"]
  },
  {
    id: "article-47",
    url: "article-47.html",
    date: "2026-07-15",
    level: "lv4",
    difficulty: 4,
    category: "lv4-tuning",
    levelLabel: "アンサンブル / ピッチ・呼吸・指揮の共有",
    title: "チューナー卒業：基準音（B♭）への耳のチューニングと「うなり」の聴き方",
    practice: "練習：基準音B♭を鳴らしながら音程の「うなり」が止まるポイントを耳で探す",
    related: ["article-20", "article-45", "article-48"]
  },
  {
    id: "article-48",
    url: "article-48.html",
    date: "2026-07-19",
    level: "lv4",
    difficulty: 4,
    category: "lv4-tuning",
    levelLabel: "アンサンブル / ピッチ・呼吸・指揮の共有",
    title: "フルートの音域別・音程のクセと息による補正法（低音・中音・高音）",
    practice: "練習：高音域で上ずりやすい音・低音域で下がりやすい音を息の角度で補正するイメージを掴む",
    related: ["article-47", "article-31"]
  },
  {
    id: "article-49",
    url: "article-49.html",
    date: "2026-07-23",
    level: "lv4",
    difficulty: 4,
    category: "lv4-tuning",
    levelLabel: "アンサンブル / ピッチ・呼吸・指揮の共有",
    title: "指揮の読み方と「アインザッツ（出だし）」— 呼吸でタイミングを共有する",
    practice: "練習：予備拍（アインザッツ）の1拍前で全員と同時に息を吸い、出だしを揃える",
    related: ["article-40", "article-53"]
  },
  {
    id: "article-50",
    url: "article-50.html",
    date: "2026-07-27",
    level: "lv4",
    difficulty: 4,
    category: "lv4-rhythm-ensemble",
    levelLabel: "アンサンブル / セクション・合奏実践",
    title: "木管セクションのブレンド術 — クラリネット・オーボエと溶け合う音色とバランス",
    practice: "練習：音色の異なる複数楽器が重なったとき、音量と倍音の角を揃えて溶け合う感覚を聴く",
    related: ["article-19", "article-51"]
  },
  {
    id: "article-51",
    url: "article-51.html",
    date: "2026-08-04",
    level: "lv4",
    difficulty: 4,
    category: "lv4-rhythm-ensemble",
    levelLabel: "アンサンブル / セクション・合奏実践",
    title: "金管・打楽器との距離感 — 響きの中で「通る音」と「溶ける音」を使い分ける",
    practice: "練習：厚い響きの中でも無理に力まず、芯のある息のスピードで遠くへ音を届ける",
    related: ["article-50", "article-52"]
  },
  {
    id: "article-52",
    url: "article-52.html",
    date: "2026-08-09",
    level: "lv4",
    difficulty: 4,
    category: "lv4-rhythm-ensemble",
    levelLabel: "アンサンブル / セクション・合奏実践",
    title: "メロディ・対旋律・伴奏（オブリガート）の切り替え — 合奏での役割分担",
    practice: "練習：自分が主役の小節と、他パートを引き立てる小節を楽譜に色分けして吹き分ける",
    related: ["article-44", "article-53"]
  },
  {
    id: "article-53",
    url: "article-53.html",
    date: "2026-08-14",
    level: "lv4",
    difficulty: 4,
    category: "lv4-rhythm-ensemble",
    levelLabel: "アンサンブル / セクション・合奏実践",
    title: "初めての吹奏楽合奏・実践ガイド — 基礎合奏から曲合奏への橋渡し",
    practice: "練習：ロングトーン・B♭スケール・コラール（和音練習）の3ステップを合奏の地図として確認する",
    related: ["article-47", "article-49", "article-52"]
  },
  {
    id: "article-54",
    url: "article-54.html",
    date: "2026-08-19",
    level: "goal",
    difficulty: 1,
    category: "goal-compose-start",
    levelLabel: "アドリブ・作曲 / ゼロからの作曲入門",
    title: "楽器が弾けなくても作曲できる理由 — 鼻歌と「ピアノロール（鍵盤）」で作る3要素",
    practice: "練習：実験ボタンで「リズム＋コード＋メロディ」が1つずつ重なって曲になる流れを聴き分ける",
    related: ["article-55", "article-3"]
  },
  {
    id: "article-55",
    url: "article-55.html",
    date: "2026-08-24",
    level: "goal",
    difficulty: 2,
    category: "goal-compose-start",
    levelLabel: "アドリブ・作曲 / ゼロからの作曲入門",
    title: "無料ツールで音を並べてみよう — 打ち込み（MIDI）とリズム・音程の作り方",
    practice: "練習：画面上のミニ・ピアノロールでマス目をクリックし、4拍のメロディを並べて再生する",
    related: ["article-54", "article-2", "article-10"]
  },
  {
    id: "article-56",
    url: "article-56.html",
    date: "2026-08-29",
    level: "lv3",
    difficulty: 3,
    category: "lv3-chord",
    levelLabel: "コード・スケール / コードと機能和声の仕組み",
    title: "王道コード進行パターン集 — カノン・小室・王道（4536）が愛される仕組み",
    practice: "練習：カノン進行・小室進行・王道進行（4536）を聴き比べ、ベースの動きの違いを掴む",
    related: ["article-43", "article-57"]
  },
  {
    id: "article-57",
    url: "article-57.html",
    date: "2026-09-03",
    level: "goal",
    difficulty: 2,
    category: "goal-melody",
    levelLabel: "アドリブ・作曲 / コード進行とメロディ構築",
    title: "コード先 vs メロディ先 — ゼロから曲を生み出す2つのアプローチ",
    practice: "練習：同じC→G→Am→Fのコードの上で、異なる2パターンのメロディを聴き比べる",
    related: ["article-56", "article-58"]
  },
  {
    id: "article-58",
    url: "article-58.html",
    date: "2026-09-08",
    level: "goal",
    difficulty: 3,
    category: "goal-melody",
    levelLabel: "アドリブ・作曲 / コード進行とメロディ構築",
    title: "最初の4小節を作る — 「モチーフ（音のタネ）」の反復と変化の法則",
    practice: "練習：最初の1小節（タネ）を「そのまま反復」「少しずらして反復」「着地」の4小節で聴く",
    related: ["article-57", "article-59", "article-26"]
  },
  {
    id: "article-59",
    url: "article-59.html",
    date: "2026-09-13",
    level: "goal",
    difficulty: 3,
    category: "goal-melody",
    levelLabel: "アドリブ・作曲 / コード進行とメロディ構築",
    title: "メロディの「山（クライマックス）」と呼吸 — 音域と休符で歌わせる設計術",
    practice: "練習：休符あり／なしのメロディを比較し、息継ぎの「間」と最高音の位置を確かめる",
    related: ["article-58", "article-46", "article-63"]
  },
  {
    id: "article-60",
    url: "article-60.html",
    date: "2026-09-18",
    level: "lv5",
    difficulty: 3,
    category: "lv5-rhythm-bass",
    levelLabel: "アレンジ / ドラム・ベースのリズムアレンジ",
    title: "ドラムビートの基本（8ビート・16ビート・4つ打ち）— ジャンルとノリを決める仕組み",
    practice: "練習：同じコード進行の上で「8ビート」「16ビート」「4つ打ち」を切り替え、曲の印象の変化を聴く",
    related: ["article-6", "article-61"]
  },
  {
    id: "article-61",
    url: "article-61.html",
    date: "2026-09-23",
    level: "lv5",
    difficulty: 4,
    category: "lv5-rhythm-bass",
    levelLabel: "アレンジ / ドラム・ベースのリズムアレンジ",
    title: "ベースラインの作り方 — ルート弾きから「動きのあるベース」へのステップ",
    practice: "練習：全音符ルート弾き→8分刻み→経過音入りベースの3段階を聴き比べる",
    related: ["article-60", "article-62"]
  },
  {
    id: "article-62",
    url: "article-62.html",
    date: "2026-09-28",
    level: "lv5",
    difficulty: 4,
    category: "lv5-backing",
    levelLabel: "アレンジ / コード伴奏とアレンジパターン",
    title: "伴奏パターンの引き出し — 白玉コードから「刻み」と「アルペジオ」へ",
    practice: "練習：白玉・8分刻み・アルペジオの3パターンを聴き比べ、サビとAメロでの使い分けをイメージする",
    related: ["article-28", "article-61", "article-63"]
  },
  {
    id: "article-63",
    url: "article-63.html",
    date: "2026-10-04",
    level: "goal",
    difficulty: 3,
    category: "goal-song-finish",
    levelLabel: "アドリブ・作曲 / 1曲の構成と仕上げ",
    title: "1曲の設計図（Song Form）— イントロ・Aメロ・Bメロ・サビ・アウトロの組み立て",
    practice: "練習：セクションごとの音量と楽器数の変化（Aメロ小→Bメロ中→サビ大）を確認する",
    related: ["article-59", "article-62", "article-64"]
  },
  {
    id: "article-64",
    url: "article-64.html",
    date: "2026-10-09",
    level: "goal",
    difficulty: 4,
    category: "goal-song-finish",
    levelLabel: "アドリブ・作曲 / 1曲の構成と仕上げ",
    title: "イントロとエンディングの作り方 — 曲の始まりと終わりを印象づける仕掛け",
    practice: "練習：サビ先取りイントロ・コード循環イントロと、王道エンディングの響きを聴き比べる",
    related: ["article-63", "article-65"]
  },
  {
    id: "article-65",
    url: "article-65.html",
    date: "2026-10-14",
    level: "goal",
    difficulty: 4,
    category: "goal-song-finish",
    levelLabel: "アドリブ・作曲 / 1曲の構成と仕上げ",
    title: "初めてのオリジナル曲・完成ガイド — 音量バランス調整（ミックス基礎）と書き出し",
    practice: "練習：バランス調整前／調整後のミックスを聴き比べ、自分の曲を書き出すまでの手順を確認する",
    related: ["article-63", "article-64"]
  },
  {
    id: "article-66",
    url: "article-66.html",
    date: "2026-10-19",
    level: "lv1",
    difficulty: 2,
    category: "lv1-rhythm",
    levelLabel: "基礎知識 / リズムの基礎と実践道場",
    title: "シャッフル（スウィング）と3連符のノリ — 跳ねるリズムが生まれる仕組み",
    practice: "練習：均等な8分音符（イーブン）と跳ねるシャッフル（2:1）を聴き分け、口で「タ・タ・タ」と歌ってみる",
    related: ["article-16", "article-60", "article-67"]
  },
  {
    id: "article-67",
    url: "article-67.html",
    date: "2026-10-24",
    level: "lv4",
    difficulty: 3,
    category: "lv4-rhythm-ensemble",
    levelLabel: "アンサンブル / セクション・合奏実践",
    title: "メトロノームと「仲良くなる」練習法 — 裏拍で感じて縦のラインを揃える",
    practice: "練習：メトロノームを「2・4拍目（裏）」に見立てて手拍子や音を合わせる実験を試す",
    related: ["article-16", "article-40", "article-66"]
  },
  {
    id: "article-68",
    url: "article-68.html",
    date: "2026-10-29",
    level: "goal",
    difficulty: 3,
    category: "goal-adlib",
    levelLabel: "アドリブ・作曲 / アドリブ・即興実践",
    title: "1コードで始める即興遊び — ペンタトニックと「リズムの歌」だけで外れない",
    practice: "練習：C伴奏では「ド・レ・ミ・ソ・ラ」、Cm7伴奏では「ド・ミ♭・ファ・ソ・シ♭」の2〜3音だけで即興する",
    related: ["article-26", "article-58", "article-69"]
  },
  {
    id: "article-69",
    url: "article-69.html",
    date: "2026-11-03",
    level: "goal",
    difficulty: 5,
    category: "goal-adlib",
    levelLabel: "アドリブ・作曲 / アドリブ・即興実践",
    title: "コードの変わり目を捉える — 3度と7度（ガイドトーン）で「着地」を決める",
    practice: "練習：G7からCへ変わるとき、シ→ド／ファ→ミの半音着地を実験ボタンで聴き分ける",
    related: ["article-43", "article-44", "article-68", "article-70"]
  },
  {
    id: "article-70",
    url: "article-70.html",
    date: "2026-11-08",
    level: "goal",
    difficulty: 4,
    category: "goal-adlib",
    levelLabel: "アドリブ・作曲 / アドリブ・即興実践",
    title: "コール＆レスポンス — 2小節の「会話」でつなぐセッション即興術",
    practice: "練習：実験ボタンの「問いかけ（2小節）」を聴いたあと、鍵盤で自分なりの「返事（2小節）」を鳴らす",
    related: ["article-68", "article-69", "article-6"]
  },
  {
    id: "article-71",
    url: "article-71.html",
    date: "2026-11-13",
    level: "lv5",
    difficulty: 3,
    category: "lv5-earcopy",
    levelLabel: "アレンジ / 耳コピとコード付け",
    title: "耳コピの第一歩 — 曲のキー（主音）とベース音を耳で探す手順",
    practice: "練習：実験のメロディにぴったり着地する「主音（ド）」とベース音を下の鍵盤で探し当てる",
    related: ["article-23", "article-61", "article-72"]
  },
  {
    id: "article-72",
    url: "article-72.html",
    date: "2026-11-18",
    level: "lv5",
    difficulty: 4,
    category: "lv5-earcopy",
    levelLabel: "アレンジ / 耳コピとコード付け",
    title: "メロディにコードを当てはめる — 3つの主要コード（I・IV・V）でハモらせる",
    practice: "練習：同じメロディに「合うコード（C）」と「ぶつかるコード（G）」を当てた違いを聴き比べる",
    related: ["article-42", "article-43", "article-71", "article-73"]
  },
  {
    id: "article-73",
    url: "article-73.html",
    date: "2026-11-23",
    level: "lv5",
    difficulty: 4,
    category: "lv5-backing",
    levelLabel: "アレンジ / コード伴奏とアレンジパターン",
    title: "弾き語り・伴奏アレンジの実践 — 歌を引き立てるコードとリズムの引き算",
    practice: "練習：歌が動くときは白玉で支え、歌が休む隙間にだけ伴奏を動かす実験を聴き比べる",
    related: ["article-28", "article-62", "article-72"]
  }
];

/**
 * オトトキ — Bridge & Feature Columns Master Data
 */
window.SOUNDHACK_COLUMNS = [
  {
    id: "column-1",
    badge: "COL 01",
    url: "column-1.html",
    date: "2026-11-28",
    levelLabel: "BRIDGE COLUMN 01 / 基礎知識 → 音の仕組み",
    title: "「音を追う耳」から「響きを味わう耳」へ",
    summary: "音の仕組みへ進む前のひと休み：1音ずつ追う体験から、重なりを味わう耳へ",
    status: "published",
    related: ["article-1", "article-19", "article-5"]
  },
  {
    id: "column-2",
    badge: "COL 02",
    url: "column-2.html",
    date: "2026-12-02",
    levelLabel: "BRIDGE COLUMN 02 / 音の仕組み → コード・スケール",
    title: "「音の設計図」から「物語を語るコード・スケール」へ",
    summary: "コード・スケールへ進む前のひと休み：1つの響きから、時間軸で動く感情の物語へ",
    status: "published",
    related: ["article-25", "article-26", "article-6"]
  },
  {
    id: "column-3",
    badge: "COL 03",
    url: "column-3.html",
    date: "2026-12-05",
    levelLabel: "BRIDGE COLUMN 03 / コード・スケール → アンサンブル",
    title: "フルートから学ぶ「息と歌心」— 倍音の体感と単旋律の表情づけ",
    summary: "呼吸と間（ま）が1つの旋律に命を吹き込む仕組みを、実験とともに味わうコラム",
    status: "published",
    related: ["article-31", "article-37", "article-44", "article-50"]
  },
  {
    id: "column-4",
    badge: "COL 04",
    url: "column-4.html",
    date: "2026-12-09",
    levelLabel: "CROSS-TOPIC COLUMN 01 / 演奏 × 作曲",
    title: "「吹く人」と「作る人」は同じ地図を見ている — 単旋律と全体像をつなぐ耳の視点",
    summary: "演奏者と作曲家が共通して見ている「和音の役割と着地点」の視点を横断するコラム",
    status: "published",
    related: ["article-44", "article-54", "article-57", "article-52"]
  },
  {
    id: "column-5",
    badge: "COL 05",
    url: "column-5.html",
    date: "2026-12-13",
    levelLabel: "CROSS-TOPIC COLUMN 02 / アンサンブル × アレンジ",
    title: "「引き算と余白」の美学 — 演奏でも作曲でも、音楽を輝かせるのは「鳴らさない時間」",
    summary: "呼吸・休符・アレンジの引き算が主役を輝かせる共通の美学を体験するコラム",
    status: "published",
    related: ["article-59", "article-63", "article-65", "article-35"]
  },
  {
    id: "column-6",
    badge: "COL 06",
    url: "column-6.html",
    date: "2026-12-17",
    levelLabel: "CROSS-TOPIC COLUMN 03 / すべての学習者へ",
    title: "「5分だけ音と遊ぶ」処方箋 — 大人の音楽が長く続く、がんばらない付き合い方",
    summary: "忙しい毎日でも音楽と心地よく付き合い続けるための、心のハードルを下げるエッセイ",
    status: "published",
    related: ["article-30", "article-36", "article-54", "article-55"]
  },
  {
    id: "column-7",
    badge: "COL 07",
    url: "column-7.html",
    date: "2026-12-20",
    levelLabel: "CROSS-TOPIC COLUMN 04 / 音響 × 音楽の哲学",
    title: "なぜ時代もジャンルも超えて「同じ仕組み」で心が動くのか — 音の物理と感情の会話",
    summary: "自然倍音や2:3の法則から現代音楽まで貫かれる「感情の会話」の本質を辿るコラム",
    status: "published",
    related: ["article-1", "article-19", "article-20", "article-43"]
  }
];

/**
 * オトトキ — Goal-Oriented Model Courses
 */
window.SOUNDHACK_COURSES = [
  {
    "id": "zero-basics",
    "badge": "COURSE 01",
    "difficulty": 1,
    "title": "完全ゼロからの「はじめての楽譜と鍵盤」入門コース",
    "url": "course-basics.html",
    "startUrl": "article-3.html",
    "startLabel": "第1回（鍵盤の並びとリズムの基本）から始める",
    "description": "楽譜が読めない・楽器経験ゼロの方へ。ドの位置・音の名前・リズムの基本・強弱や反復記号まで、★1の記事だけで無理なく最初の土台をつかむ超入門コースです。",
    "phases": [
      {
        "id": "basics-phase-1",
        "title": "Phase 1：鍵盤・音名・譜面の最小限ルール",
        "description": "鍵盤での「ド」の位置、五線譜とヘ音記号、音の呼び方や臨時記号（♯・♭・♮）の基本を押さえます。",
        "articleIds": [
          "article-3",
          "article-2",
          "article-7",
          "article-9",
          "article-12"
        ]
      },
      {
        "id": "basics-phase-2",
        "title": "Phase 2：リズム・表情記号と指の基本",
        "description": "四分・八分音符や3拍子のリズム、強弱・テンポなどの表情記号、指を動かす基本フォームを学びます。",
        "articleIds": [
          "article-10",
          "article-11",
          "article-13",
          "article-14"
        ]
      }
    ]
  },
  {
    "id": "flute-intro",
    "badge": "COURSE 02",
    "difficulty": 1,
    "title": "フルート超入門「最初の1音から吹く」コース",
    "url": "course-flute-intro.html",
    "startUrl": "article-30.html",
    "startLabel": "第1回（構え方と呼吸）から始める",
    "description": "フルートを始めたばかりの方へ。吹奏楽コースに入る前のミニ最短ルートとして、構え・呼吸・最初の1音・運指・タンギング・加線の譜読みを★1の9記事に絞りました。",
    "phases": [
      {
        "id": "flute-intro-phase-1",
        "title": "Phase 1：構え・呼吸・最初の1音を鳴らす",
        "description": "楽器の組み立てと腹式呼吸、アンブシュア、安定したロングトーンと個人練習の進め方を身につけます。",
        "articleIds": [
          "article-30",
          "article-31",
          "article-36"
        ]
      },
      {
        "id": "flute-intro-phase-2",
        "title": "Phase 2：運指・譜読み・表情をつけて吹く",
        "description": "五線の上の加線や運指の基本、タンギング・アーティキュレーション・強弱記号までを押さえます。",
        "articleIds": [
          "article-2",
          "article-32",
          "article-33",
          "article-34",
          "article-35",
          "article-13"
        ]
      }
    ]
  },
  {
    "id": "rhythm-groove",
    "badge": "COURSE 03",
    "difficulty": 2,
    "title": "リズム感・グルーヴ徹底克服コース",
    "url": "course-rhythm.html",
    "startUrl": "article-10.html",
    "startLabel": "第1回（リズム道場①）から始める",
    "description": "「裏拍・シンコペーションが苦手」「演奏や打ち込みがノらない」を短期集中で解消。リズム道場からシャッフル、裏拍メトロノーム、ビート実践までを一気に身につけます。",
    "phases": [
      {
        "id": "rhythm-phase-1",
        "title": "Phase 1：拍子と基本リズムの土台",
        "description": "四分・八分・十六分音符や休符、3/4・6/8・変拍子まで、リズム道場①〜④で体に刻みます。",
        "articleIds": [
          "article-10",
          "article-11",
          "article-16",
          "article-17",
          "article-18"
        ]
      },
      {
        "id": "rhythm-phase-2",
        "title": "Phase 2：跳ね感・推進力・裏拍の体感",
        "description": "シャッフル（スウィング）の跳ね方、小節線をまたぐアウフタクト、裏拍で感じるメトロノーム練習を学びます。",
        "articleIds": [
          "article-66",
          "article-40",
          "article-67"
        ]
      },
      {
        "id": "rhythm-phase-3",
        "title": "Phase 3：ビートとアンサンブルのグルーヴ",
        "description": "ドラムの合いの手や8/16ビート、ベースライン・伴奏刻みと噛み合う実践的なノリを掴みます。",
        "articleIds": [
          "article-6",
          "article-60",
          "article-61",
          "article-62"
        ]
      }
    ]
  },
  {
    "id": "adult-restart",
    "badge": "COURSE 04",
    "difficulty": 2,
    "title": "「丸暗記から卒業」大人の音楽やり直しコース",
    "url": "course-restart.html",
    "startUrl": "article-2.html",
    "startLabel": "第1回（最小限の譜面基礎）から始める",
    "description": "昔習っていたけれど丸暗記で挫折した大人の方へ。音律（2:3）・倍音・度数・五度圏・転回形・機能和声を「なぜそうなるのか」の仕組みでつなぎ直します。",
    "phases": [
      {
        "id": "restart-phase-1",
        "title": "Phase 1：基礎を「納得できる地図」として見直す",
        "description": "五線譜・ヘ音記号・音名の呼び方・半音と全音・表現記号を最小限のルールで整理します。",
        "articleIds": [
          "article-2",
          "article-7",
          "article-9",
          "article-12",
          "article-13"
        ]
      },
      {
        "id": "restart-phase-2",
        "title": "Phase 2：丸暗記ゼロの音律・度数・スケール",
        "description": "なぜドとソは澄むのか、長調と短調の仕組み、調号や五度圏の法則を物理と耳で腑に落とします。",
        "articleIds": [
          "article-1",
          "article-19",
          "article-20",
          "article-4",
          "article-5",
          "article-21",
          "article-8",
          "article-22",
          "article-23"
        ]
      },
      {
        "id": "restart-phase-3",
        "title": "Phase 3：和音のつながりとコード進行",
        "description": "3和音・セブンス・転回形（声部連結）からダイアトニックコードと機能和声までを一本の線でつなぎます。",
        "articleIds": [
          "article-27",
          "article-28",
          "article-41",
          "article-42",
          "article-43"
        ]
      }
    ]
  },
  {
    "id": "zero-compose",
    "badge": "COURSE 05",
    "difficulty": 3,
    "title": "音楽知識ゼロ・楽器経験ゼロから作曲コース",
    "url": "course-compose.html",
    "startUrl": "article-54.html",
    "startLabel": "第1回（楽器なしで曲が作れる理由）から始める",
    "description": "楽譜が読めなくても、楽器が弾けなくても大丈夫。ピアノロール（鍵盤画面）とコード進行・メロディ・伴奏の型を使ってオリジナル1曲を完成させるコースです。",
    "phases": [
      {
        "id": "compose-phase-1",
        "title": "Phase 1：ゼロからの準備と音・リズムの基礎",
        "description": "作曲の3要素と打ち込みの基本を知り、最小限の譜読み・鍵盤の並び・リズム感を身につけます。",
        "articleIds": [
          "article-54",
          "article-55",
          "article-2",
          "article-3",
          "article-7",
          "article-9",
          "article-10",
          "article-11",
          "article-16",
          "article-17"
        ]
      },
      {
        "id": "compose-phase-2",
        "title": "Phase 2：響きの仕組みとスケールの道具箱",
        "description": "明るい・暗い響きの法則、外れない5音（ペンタトニック）、3和音と滑らかなつなぎ方を理解します。",
        "articleIds": [
          "article-1",
          "article-4",
          "article-5",
          "article-8",
          "article-22",
          "article-23",
          "article-24",
          "article-25",
          "article-26",
          "article-27",
          "article-28"
        ]
      },
      {
        "id": "compose-phase-3",
        "title": "Phase 3：コード進行とメロディを作る",
        "description": "王道コード進行と機能和声を使い、モチーフの反復とクライマックス設計でメロディを組み立てます。",
        "articleIds": [
          "article-41",
          "article-42",
          "article-43",
          "article-56",
          "article-57",
          "article-44",
          "article-46",
          "article-58",
          "article-59"
        ]
      },
      {
        "id": "compose-phase-4",
        "title": "Phase 4：伴奏・アレンジと1曲の完成",
        "description": "ドラム・ベース・伴奏パターンを重ね、Aメロ〜サビの全体構成と音量バランスを整えて1曲を完成させます。",
        "articleIds": [
          "article-60",
          "article-6",
          "article-61",
          "article-62",
          "article-40",
          "article-63",
          "article-64",
          "article-65"
        ]
      }
    ]
  },
  {
    "id": "earcopy-chords",
    "badge": "COURSE 06",
    "difficulty": 3,
    "title": "耳コピ＆コード伴奏（弾き語り・アレンジ）コース",
    "url": "course-earcopy.html",
    "startUrl": "article-3.html",
    "startLabel": "第1回（鍵盤と音名）から始める",
    "description": "好きな曲を耳コピして自分でコードを当て、弾き語りやピアノ・ギター風伴奏を作れるようになるコースです。",
    "phases": [
      {
        "id": "earcopy-phase-1",
        "title": "Phase 1：耳コピの土台（キーとベース音）",
        "description": "鍵盤と音名、スケールと五度圏を武器に、曲のキー（主音）と一番低いベース音を耳で拾います。",
        "articleIds": [
          "article-3",
          "article-7",
          "article-8",
          "article-23",
          "article-71"
        ]
      },
      {
        "id": "earcopy-phase-2",
        "title": "Phase 2：コードの性格と王道進行を知る",
        "description": "トライアド・セブンス・ダイアトニック・機能和声・王道進行を知ることで「次に来るコード」が予測できるようになります。",
        "articleIds": [
          "article-27",
          "article-41",
          "article-42",
          "article-43",
          "article-56"
        ]
      },
      {
        "id": "earcopy-phase-3",
        "title": "Phase 3：コード付けと引き算の伴奏アレンジ",
        "description": "メロディにI・IV・Vを当てはめ、転回形とアルペジオ・刻み・引き算のテクニックで歌を引き立てます。",
        "articleIds": [
          "article-72",
          "article-28",
          "article-62",
          "article-73"
        ]
      }
    ]
  },
  {
    "id": "flute-band",
    "badge": "COURSE 07",
    "difficulty": 4,
    "title": "大人からのフルート × 吹奏楽デビュー",
    "url": "course-flute.html",
    "startUrl": "article-30.html",
    "startLabel": "第1回（構え方と呼吸）から始める",
    "description": "楽器の構え・最初の1音から、加線の譜読み・♭系スケール・純正律のハモり・合奏実践まで、吹奏楽団で演奏するための最短ルートです。",
    "phases": [
      {
        "id": "flute-phase-1",
        "title": "Phase 1：最初の1音と譜読み・リズムの基礎",
        "description": "楽器の組み立て・呼吸・アンブシュアから、加線の読み方・運指・タンギング・リズムの基本までを身につけます。",
        "articleIds": [
          "article-30",
          "article-31",
          "article-36",
          "article-2",
          "article-32",
          "article-33",
          "article-7",
          "article-9",
          "article-10",
          "article-11",
          "article-16",
          "article-17",
          "article-18",
          "article-34",
          "article-35",
          "article-13"
        ]
      },
      {
        "id": "flute-phase-2",
        "title": "Phase 2：倍音・調号・吹奏楽の音の仕組み",
        "description": "オクターブ吹き分けの倍音原理、純正律と平均律、移調楽器（B♭管・E♭管）と吹奏楽で頻出する♭系スケールを理解します。",
        "articleIds": [
          "article-37",
          "article-1",
          "article-19",
          "article-20",
          "article-8",
          "article-22",
          "article-38",
          "article-39",
          "article-23",
          "article-24",
          "article-25",
          "article-40"
        ]
      },
      {
        "id": "flute-phase-3",
        "title": "Phase 3：単旋律から和音・ハモりを知る",
        "description": "セブンスコードや機能和声の骨格を知り、和音の中での自分の役割（1・3・5・7度）と純正律のハモり方を掴みます。",
        "articleIds": [
          "article-27",
          "article-41",
          "article-42",
          "article-43",
          "article-44",
          "article-45",
          "article-46"
        ]
      },
      {
        "id": "flute-phase-4",
        "title": "Phase 4：吹奏楽団で合奏する",
        "description": "耳でのチューニング、音域別の音程補正、指揮のアインザッツ、木管・金管とのバランス調整など合奏の実践へ進みます。",
        "articleIds": [
          "article-47",
          "article-48",
          "article-49",
          "article-50",
          "article-51",
          "article-52",
          "article-53"
        ]
      }
    ]
  },
  {
    "id": "adlib-improv",
    "badge": "COURSE 08",
    "difficulty": 4,
    "title": "アドリブ・即興演奏デビューコース",
    "url": "course-adlib.html",
    "startUrl": "article-26.html",
    "startLabel": "第1回（外れない5音・ペンタトニック）から始める",
    "description": "楽譜なしでも自由にフレーズを紡ぎたい人向け。外れない5音（ペンタ）からスタートし、コードトーン・ガイドトーン・コール＆レスポンスまで会話のように即興します。",
    "phases": [
      {
        "id": "adlib-phase-1",
        "title": "Phase 1：外れない音の地図とリズムの推進力",
        "description": "まずは5音だけで外れない安心感を手に入れ、度数・明暗・アウフタクトの歌い方を掴みます。",
        "articleIds": [
          "article-26",
          "article-4",
          "article-5",
          "article-40"
        ]
      },
      {
        "id": "adlib-phase-2",
        "title": "Phase 2：コードの上で「歌うフレーズ」を作る",
        "description": "コード構成音（1・3・5・7度）と非和声音の使い分け、モチーフの反復で即興にまとまりを出します。",
        "articleIds": [
          "article-44",
          "article-46",
          "article-58",
          "article-59"
        ]
      },
      {
        "id": "adlib-phase-3",
        "title": "Phase 3：実践・会話するアドリブへ",
        "description": "1コードでの即興遊びからコードチェンジの着地（ガイドトーン）、2小節のコール＆レスポンスを実践します。",
        "articleIds": [
          "article-68",
          "article-69",
          "article-70",
          "article-6"
        ]
      }
    ]
  }
];
