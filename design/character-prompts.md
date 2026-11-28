# リアル人生ゲーム キャラクターデザイン用プロンプト集

画像生成ツール(Midjourney / niji・journey、Stable Diffusion、ChatGPT の画像生成、Canva など)にそのまま貼り付けて使うためのプロンプトです。
英語のほうが意図どおりに出やすいので、プロンプト本体は英語、説明は日本語で書いています。

---

## 0. 使い方のコツ

1. **共通スタイル**(1章)を、キャラごとのプロンプト(3章)の頭に必ず付けてください。全員の絵柄がそろいます。
2. まず**主人公を1枚**作り、気に入ったらその画像を「参照画像」として、ほかのキャラにも使ってください(Midjourney なら `--cref` や `--sref`、ChatGPT なら画像を添付して「この絵柄で」と指示)。
3. 既存の作品名(パワプロ、ポケモンなど)や作家名はプロンプトに**入れないでください**。似すぎて権利的に使えない絵が出るおそれがあるうえ、ツールによっては生成を拒否します。
4. 表情差分は、1キャラずつ「キャラクターシート」(4章)で作ると、顔がブレにくくなります。

---

## 1. 共通スタイル(全キャラの先頭に付ける)

```
cute chibi game character, super-deformed 2-heads-tall proportions, very large round head, small rounded body, short stubby arms and legs attached to the body, big glossy eyes with white highlights, rosy cheeks, small simple mouth, thick dark brown outline, flat cel shading with a single shadow tone, bright cheerful saturated colors, clean vector illustration, full body, standing facing forward, plain white background, Japanese mobile game character art
```

日本語版(日本語が使えるツール向け):

```
かわいい2頭身のデフォルメゲームキャラクター、大きな丸い頭、小さく丸い体、胴体とつながった短い手足、白いハイライトの入った大きなつやのある目、赤いほっぺ、小さな口、こげ茶の太い輪郭線、影1段のアニメ塗り、明るく鮮やかな配色、すっきりしたベクターイラスト、全身、正面向きの立ちポーズ、白背景、日本のスマホゲーム風
```

## 2. ネガティブプロンプト(Stable Diffusion など、除外指定ができるツール向け)

```
realistic, photorealistic, tall proportions, long legs, detailed anatomy, muscular, floating hands, detached limbs, missing arms, extra fingers, blurry, sketch, painterly, gradient background, scenery, text, watermark, logo, signature, multiple characters, cropped, cut off feet
```

---

## 3. キャラクター別プロンプト

各プロンプトの前に、1章の共通スタイルを付けてください。

### 主人公(男の子・プレイヤー)

年代ごとに5枚作ります。顔(焦げ茶の髪・茶色の目)は全部同じにしてください。

| 年代 | プロンプト |
|---|---|
| 子ども(6〜12歳) | `young boy, short messy dark brown hair, brown eyes, light blue t-shirt, navy blue shorts, red sneakers, cheerful smile` |
| 中高生 | `teenage boy, short messy dark brown hair, brown eyes, black Japanese gakuran school uniform with gold buttons, black trousers, dark brown shoes, confident smile` |
| 大学生 | `young man, short messy dark brown hair, brown eyes, green hoodie, blue jeans, white sneakers, relaxed smile` |
| 社会人 | `adult man, short neat dark brown hair, brown eyes, navy business suit, white shirt, red necktie, dark shoes, friendly smile` |
| 老後 | `elderly man, short gray hair, gentle closed-eye smile, brown cardigan over a cream shirt, brown trousers, warm and kind` |

### 母さん

```
kind young mother, dark brown hair in a neat bun, gentle closed-eye smile, orange blouse, cream apron, long purple skirt, brown shoes, warm and caring
```

### ひなた(幼なじみ・元気でまっすぐ)

子ども時代と、中学生以降の2枚です。

```
energetic girl, short orange hair, amber eyes, yellow star-shaped hair clip, yellow t-shirt, blue shorts, red sneakers, big open-mouth grin, tomboyish and lively
```

```
energetic teenage girl, orange hair in a side ponytail, amber eyes, yellow star-shaped hair clip, yellow t-shirt, denim jeans, red sneakers, big grin, sporty and bright
```

### 大森先生(担任の先生・穏やか)

```
gentle middle-aged male teacher, slicked-back dark brown hair, round glasses, small mustache, kind closed-eye smile, green sweater over a white collared shirt, brown trousers, calm and warm
```

### 蓮(ライバル・素直じゃない秀才)

学生時代と大人の2枚です。

```
proud teenage boy, spiky blue hair, sharp narrow blue eyes, black gakuran school uniform with gold buttons, black trousers, confident smirk, arms crossed, rival character
```

```
young man, spiky blue hair, sharp blue eyes, dark charcoal business suit, red necktie, cool smirk
```

### 千尋(気になる人・おっとり)

学生時代と大人の2枚です。

```
gentle teenage girl, long straight black hair, pink ribbon on one side, purple eyes, white sailor-style school uniform with a red neckerchief, navy pleated skirt, brown loafers, shy soft smile, slight blush
```

```
gentle young woman, long straight black hair, pink ribbon, purple eyes, light pink blouse, pink flared skirt, brown shoes, soft smile, slight blush
```

### 桐生さん(職場の先輩・ぶっきらぼうで面倒見がいい)

```
laid-back office worker in his thirties, slicked-back black hair, light stubble, sharp eyes, gray business suit, loosened red necktie, half smile, reliable senior coworker
```

### 葵(趣味仲間・明るいアート好き)

```
cheerful artistic young woman, purple bob haircut, dark navy beret, purple eyes, red t-shirt, dark purple skirt, dark shoes, bright smile, rosy cheeks
```

### 七瀬さん(お金の先生・ファイナンシャルプランナー)

```
smart friendly young woman, brown hair in a high ponytail, round glasses, teal eyes, teal blazer over a white blouse, navy skirt, black shoes, confident friendly smile, holding a small notebook
```

### 源さん(近所の名人・老人)

```
cheerful old man, bald head with white hair on the sides, thick bushy white eyebrows, closed-eye smile, blue jinbei Japanese summer clothes, wooden geta sandals, holding a small bonsai pot
```

### 鴨川(怪しい儲け話を持ってくる男)

```
shady but comical man, slicked-back black hair, black sunglasses, sly grin, red shirt, gold chain necklace, white trousers, white shoes, suspicious salesman vibe
```

---

## 4. 表情差分(キャラクターシート)

キャラのプロンプトのあとにこれを付けると、表情差分をまとめて作れます。

```
character expression sheet, same character shown 5 times in a row, head and shoulders only: neutral, happy laughing with closed eyes, sad with a teardrop, angry with an anger mark, surprised with a sweat drop, consistent design, white background
```

ゲームで使っている表情は、通常・笑顔・悲しみ・怒り・驚きの5種類です。

---

## 5. ツール別のメモ

| ツール | ポイント |
|---|---|
| Midjourney | 末尾に `--ar 3:4 --niji 6` を付けると、アニメ寄りの絵柄で出やすいです。2枚目以降は、1枚目の画像URLを付けて `--cref 画像URL --sref 画像URL` で顔と絵柄をそろえられます。 |
| Stable Diffusion | 2章のネガティブプロンプトを指定してください。気に入った絵が出たら seed を固定し、服の部分だけ書き換えると、同じキャラの年代差分が作りやすくなります。 |
| ChatGPT(画像生成) | 英語のプロンプトをそのまま貼るか、「このプロンプトで描いて」と頼んでください。2枚目以降は、1枚目を添付して「同じ絵柄・同じ頭身で、次のキャラを描いて」と伝えるとそろいます。 |
| Canva など | 日本語版の共通スタイル(1章)とキャラの説明を、日本語でつなげて入力してください。 |

---

## 6. ゲームに入れるときの仕様

- **立ち絵**: 全身、正面向き、背景は透過PNG。縦横比は 3:4 前後(例: 600×800px)。
- **顔アイコン**: 立ち絵の頭部分を正方形に切り抜いたもの(例: 256×256px)。
- **必要な枚数**: キャラ数 × 年代差分 × 表情5種類。
- **注意**: AIで生成した画像をSteamで販売するゲームに使う場合は、Steamの規約に従ってAI使用の申告が必要です。各ツールの商用利用条件も事前に確認してください。

---

## 7. 婚活などで出会う相手（モブ女性4人）

ゲーム内では今、2頭身の簡易イラストで代わりに表示しています。共通スタイル(1章)の後ろに付けて、表情シート(4章)で5表情ずつ作ってください。既存キャラと同じ頭身・顔の大きさで、胸から上の透過PNG・縦1024px以上が理想です。

| ID | 名前 | プロンプト |
|---|---|---|
| mob1 | 美咲 | `gentle young woman, brown bob haircut, brown eyes, light pink blouse, soft smile, rosy cheeks` |
| mob2 | 由衣 | `bright young woman, long light-brown hair, brown eyes, light blue shirt with white collar, cheerful smile` |
| mob3 | 彩花 | `sporty young woman, black hair in a high ponytail, dark eyes, yellow t-shirt, energetic grin` |
| mob4 | 真央 | `calm young woman, long auburn hair with a small pink ribbon, purple eyes, lavender cardigan, kind smile` |
