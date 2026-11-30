# 次に生成する画像リスト（2026-11-30）

ChatGPT にそのまま渡せる指示です。

## 共通ルール（毎回はじめに伝える）

- 既存のキャラ画像を参考画像として添付し、「この絵柄・線の太さ・塗り・頭身をそのまま守って」と指示する
- 背景は透過 PNG、キャラ1人、胸から上（バストアップ）
- **胸から下は画像の下端まで続く構図にする（下を丸く切り抜かない・ふちどりで囲まない）**
- 顔は正面〜やや斜め、画像の中央。頭の上に少し余白
- 感情マーク（汗・怒りマークなど）は控えめに
- ファイル名：`<キャラ>_<年代>_<表情>.png`（例：`ren_middle_happy.png`）
  - 年代は必ず入れる（`child` / `teen` / `adult` / `middle` / `elder`）。ふつうの顔は `default` ではなく `normal`
  - ドライブの既存ファイルの名前と、ゲームの取り込み先の対応は `design/drive-rename-map.md`
- 保存先：Google ドライブ「じんせいクエスト＿キャラ素材」

表情名：`normal`（ふつう）`happy`（笑顔）`sad`（悲しい）`angry`（怒り）`surprised`（驚き）`worried`（困り・不安）`embarrassed`（照れ）`determined`（決意・負けず嫌い）`excited`（大喜び・わくわく）`smug`（得意げ・ニヤリ）

---

## A. 足りない表情を追加（17枚）いちばん優先

ゲーム中で使っているのに画像がなく、近い表情で代用している分です。

| ファイル名 | キャラ・年代 | 使う場面 |
|---|---|---|
| `hinata_child_embarrassed.png` | ひなた（子ども） | 照れる |
| `hinata_child_worried.png` | ひなた（子ども） | 心配する |
| `hinata_child_determined.png` | ひなた（子ども） | 「秘密基地いこう！」など |
| `hinata_child_excited.png` | ひなた（子ども） | 大はしゃぎ |
| `hinata_teen_embarrassed.png` | ひなた（中高生・制服） | 告白の場面 |
| `hinata_teen_worried.png` | ひなた（中高生・制服） | 二股がバレたときなど |
| `hinata_teen_determined.png` | ひなた（中高生・制服） | 告白の場面 |
| `hinata_teen_excited.png` | ひなた（中高生・制服） | 告白OKの場面 |
| `ren_teen_determined.png` | 蓮（中高生・制服） | 「勝負だ！」 |
| `ren_teen_smug.png` | 蓮（中高生・制服） | 勝ち誇る |
| `ren_teen_worried.png` | 蓮（中高生・制服） | 本音を話す |
| `ren_adult_determined.png` | 蓮（大人） | 社会人になっても勝負 |
| `ren_adult_smug.png` | 蓮（大人） | 勝ち誇る |
| `ren_adult_worried.png` | 蓮（大人） | 健康を気にする |
| `oomori_middle_determined.png` | 大森先生 | 特別授業 |
| `oomori_middle_excited.png` | 大森先生 | 教え子の成長を喜ぶ |
| `oomori_middle_worried.png` | 大森先生 | 生徒を心配する |

## B. 年をとった姿（22枚）

キャラが一生登場するようになったので、年齢に合った姿が必要になりました。顔立ち・髪型の特徴・服の色は今の画像を引き継ぎ、しわや白髪で年齢を出してください。

| ファイル名 | キャラ・年代 | 表情 |
|---|---|---|
| `ren_middle_<表情>.png` | 蓮（45〜64歳・スーツかジャケット） | normal / happy / sad / surprised / angry / worried / determined / smug（8枚） |
| `ren_elder_<表情>.png` | 蓮（65歳〜・白髪まじり） | normal / happy / sad / surprised / worried（5枚） |
| `kiryu_elder_<表情>.png` | 桐生さん（70代・退職後のラフな服） | normal / happy / sad / surprised / worried（5枚） |
| `oomori_elder_<表情>.png` | 大森先生（70代・退職した恩師） | normal / happy / sad / surprised（4枚） |

## C. 超レアイベントの人物（20枚）

今はナレーションだけで登場している人物です。

| ファイル名 | 人物 | 表情 |
|---|---|---|
| `gentleman_elder_<表情>.png` | 相場師の老紳士。白髪・口ひげ・ツイードのジャケット | normal / happy / thinking / smug / surprised |
| `master_elder_<表情>.png` | 伝説の師匠。年齢不詳の達人、作務衣、鋭い目 | normal / angry / happy / surprised |
| `angel_middle_<表情>.png` | エンジェル投資家。40代、ノーネクタイのジャケット、自信家 | normal / happy / smug / sad |
| `scout_adult_<表情>.png` | 世界的企業の人事担当。30代、スーツ、社員証 | normal / happy / thinking |
| `doctor_middle_<表情>.png` | 主治医。50代、白衣、眼鏡、落ち着いた雰囲気 | normal / worried / happy / thinking |

`thinking`＝考えこむ表情

## D. 余裕があれば（26枚）

| ファイル名 | 人物 | 年代 | 表情 |
|---|---|---|---|
| `kid_<年代>_<表情>.png` | 主人公の子ども | child / teen / adult | normal / happy / sad / angry / excited（15枚） |
| `scammer_adult_<表情>.png` | うまい話を持ちかける人。笑顔だが目が笑っていない | adult | happy / smug / surprised（3枚） |
| `dad_<年代>_<表情>.png` | 主人公の父 | middle / elder | normal / happy / sad / worried（8枚） |

---

合計：A 17枚＋B 22枚＋C 20枚（＋D 26枚）
