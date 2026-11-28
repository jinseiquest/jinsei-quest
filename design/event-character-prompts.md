# イベント用キャラクター 制作リスト

超レアイベントなどで、いまは立ち絵なしのナレーションだけで話している人物の一覧です。
上から順に作ると効果が大きいです。

## 共通ルール（既存素材と同じ）

- ファイル名：`<キャラID>_<年代>_<表情>.png`（例：`gentleman_elder_happy.png`）
- 年代：`child` / `teen` / `adult` / `middle` / `elder`
- 背景は透過、胸から上（バストアップ）。既存キャラと同じ絵柄・線の太さ・塗り
- 表情名は既存のものを使う：`normal` `happy` `sad` `angry` `surprised` `worried` `embarrassed` `excited` `thinking` `smug` `determined` `inspired`
- 全身（full）は不要（ゲームで使うのは主人公の全身だけ）

## A：超レアイベントの人物（優先）

| ID | 人物 | 登場イベント | 年代 | 表情 |
|---|---|---|---|---|
| `gentleman` | 相場師の老紳士。白髪・口ひげ・ツイードのジャケット・新聞 | 謎の投資家（rare_investor） | elder | normal / happy / thinking / smug / surprised |
| `master` | 伝説の師匠。年齢不詳の達人、作務衣か道着、鋭い目 | 伝説の師匠（rare_master） | elder | normal / angry（厳しい） / happy（豪快に笑う） / surprised |
| `angel` | エンジェル投資家。40代、ノーネクタイのジャケット、自信家 | 3億円の出資（rare_angel） | middle | normal / happy / smug / sad（がっかり） |
| `scout` | 世界的企業の人事担当。30代、スーツ、社員証 | 世界的企業のスカウト（rare_scout） | adult | normal / happy / thinking |
| `doctor` | 主治医。50代、白衣、眼鏡、落ち着いた雰囲気 | 再生医療（rare_regen）・病気や健康診断 | middle | normal / worried / happy / thinking |

計 20 枚。

## B：よく出てくる人物（余裕があれば）

| ID | 人物 | 登場場面 | 年代 | 表情 |
|---|---|---|---|---|
| `kid` | 主人公の子ども（男女どちらにも見える子、または男女2種） | 出産・子育て・独立・孫 | child / teen / adult | normal / happy / sad / angry / excited |
| `scammer` | うまい話を持ちかける人。笑顔だが目が笑っていない | ストレスで引っかかる罠・詐欺 | adult | happy / smug / surprised（バレたとき） |
| `dad` | 主人公の父 | 家族のイベント | middle / elder | normal / happy / sad / worried |

`kid` は 3年代 × 5表情 = 15 枚、`scammer` 3 枚、`dad` 8 枚。

## 届いたあとの作業（こちらで行うこと）

- Drive の「じんせいクエスト_キャラ素材」に入れてもらえれば、既存と同じ手順で取り込みます
- ナレーションで話していたセリフを、そのキャラのセリフに書き換えて立ち絵を表示します
