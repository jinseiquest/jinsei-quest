# じんせいクエスト 年齢差分キャラクター 追加制作リスト

主人公は年齢で見た目が変わるのに、まわりのキャラが変わらない違和感をなくすための追加分です。
ゲーム側は対応済みなので、下の表のフォルダ名（ID）どおりに画像を置けば、自動で年代ごとに切り替わります（まだない年代は、いちばん近い年代の絵で代用されます）。

## 共通ルール（これまでと同じ）

- 絵柄：`character-prompts.md` の「1. 共通スタイル」を先頭に付ける。**今の同キャラの画像を添付して「同じキャラ・同じ絵柄・同じ頭身で、年齢だけ変えて」と頼む**と顔がブレにくい。
- 年をとらせるときに変えるのは「髪型・髪色（白髪）・しわ・服装」まで。**目の色、髪の基本色、トレードマークの小物（ひなたの星のヘアピン、千尋のピンクのリボン、葵のベレー帽、七瀬さんの丸メガネ）は残す**。
- 頭身は今と同じ2頭身。大人になっても体を大きくしすぎない。
- 表情シート：胸から上（バスト）＋全身（通常1枚）。透過PNG。
- **大事：キャラの左右に余白をたっぷり取る**（髪や手が画像の端で切れないように）。今回、子どものひなたと葵の一部で、髪が端で切れていたのが「見切れ」の原因でした。
- 表情は最低5種類：通常 / 笑顔（目を閉じて笑う）/ 悲しみ（涙）/ 怒り（怒りマーク）/ 驚き。恋愛・結婚相手になるキャラは、余力があれば **照れ（embarrassed）・心配（worried）** も。

---

## 優先度A：一生そばにいる可能性がある人（結婚相手・母さん）

| ID（フォルダ名） | 使う時期（主人公の年齢） | 見た目の指定（英語プロンプトに追加） |
|---|---|---|
| hinata_adult | 23〜44歳 | `energetic young woman in her late twenties, orange hair in a side ponytail, amber eyes, yellow star-shaped hair clip, orange hoodie over a white t-shirt, denim jeans, red sneakers, big grin` |
| hinata_middle | 45〜64歳 | `cheerful woman in her fifties, shoulder-length orange hair with a few gray strands, amber eyes, yellow star-shaped hair clip, light smile lines, mustard cardigan, beige trousers, warm energetic grin` |
| hinata_elder | 65歳〜 | `lively elderly woman, short gray hair with faint orange tint, amber eyes, yellow star-shaped hair clip, gentle wrinkles, orange knit vest over a cream blouse, brown slacks, bright grin` |
| chihiro_middle | 45〜64歳 | `gentle woman in her fifties, long black hair in a low side braid, pink ribbon, purple eyes, soft smile lines, lavender blouse, long beige skirt, calm warm smile` |
| chihiro_elder | 65歳〜 | `graceful elderly woman, silver hair in a neat bun, pink ribbon, purple eyes, gentle wrinkles, pale pink cardigan, long gray skirt, soft kind smile` |
| aoi_middle | 45〜64歳 | `artistic woman in her fifties, purple bob haircut with gray streaks, dark navy beret, purple eyes, paint-splattered apron over a red shirt, dark skirt, playful smile` |
| aoi_elder | 65歳〜 | `cheerful elderly artist woman, short silver-lavender hair, dark navy beret, purple eyes, round reading glasses on her head, red cardigan, dark purple skirt, mischievous grin` |
| mob1_middle / mob1_elder | 45〜64 / 65〜 | 美咲：`brown bob haircut`→中年は`with a few gray strands, beige cardigan`、老後は`short gray hair, light pink cardigan, gentle wrinkles` |
| mob2_middle / mob2_elder | 同上 | 由衣：`long light-brown hair`→中年は`tied back, light blue blouse`、老後は`silver hair in a low ponytail, white cardigan` |
| mob3_middle / mob3_elder | 同上 | 彩花：`black high ponytail`→中年は`shorter ponytail, yellow polo shirt`、老後は`short gray hair, yellow track jacket, energetic` |
| mob4_middle / mob4_elder | 同上 | 真央：`long auburn hair, pink ribbon`→中年は`auburn hair in a loose bun, lavender cardigan`、老後は`silver hair with pink ribbon, lavender shawl` |
| mom_middle | 18〜39歳 | `kind mother in her fifties, dark brown hair with gray strands in a neat bun, gentle smile lines, orange blouse, cream apron, long purple skirt` |
| mom_elder | 40歳〜 | `kind elderly mother in her seventies, gray hair in a small bun, gentle wrinkles, closed-eye smile, orange cardigan, long purple skirt, warm and caring` |

## 優先度B：長く付き合う人

| ID | 使う時期 | 見た目の指定 |
|---|---|---|
| nanase_middle | 35〜59歳 | `smart friendly woman in her forties, brown hair in a low ponytail, round glasses, teal eyes, dark teal blazer over a white blouse, navy skirt, confident smile, holding a tablet` |
| nanase_elder | 60歳〜 | `smart elderly woman, gray hair in a neat bun, round glasses, teal eyes, gentle wrinkles, teal cardigan, navy skirt, wise friendly smile` |
| kiryu_senior | 40〜52歳 | `senior office manager in his fifties, slicked-back black hair graying at the temples, light gray stubble, sharp but kind eyes, dark gray suit with a neatly tied red necktie, reliable half smile` |

## 優先度C：あると自然

| ID | 使う時期 | 見た目の指定 |
|---|---|---|
| ren_child | 10〜12歳 | `proud young boy, spiky blue hair, sharp narrow blue eyes, white polo shirt, navy shorts, randoseru school backpack, confident smirk, arms crossed` |

（大森先生・源さん・鴨川は、主人公が会う期間が短い・もともと高齢なので、追加は不要です）

---

## 枚数の目安

- 優先度A：17キャラ分 × 表情5〜7種（バスト）＋全身1枚
- 優先度B：3キャラ分、優先度C：1キャラ分
- まずは **hinata_adult / chihiro_middle / mom_middle / mom_elder** から作ると、違和感がいちばん減ります（多くのプレイで画面に長く出るため）。

## 納品のしかた

これまでと同じく、ドライブのフォルダに **IDごとに** 置いてください（表情シート1枚でも、表情ごとのPNGでもOK）。ファイル名に表情名（normal / happy / sad / angry / surprised / embarrassed / worried）が入っていると取り込みが確実です。
