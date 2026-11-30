# Googleドライブ「じんせいクエスト＿キャラ素材」ファイル名の整理（対応表）

作成：2026-11-30。対象フォルダのファイルは 346 件（すべて PNG、サブフォルダなし）。

## 命名規則

`<キャラ>_<年代>_<表情>.png`

- 年代：`child` / `teen` / `adult` / `middle` / `elder`
- 表情：ゲーム側（`src/assets/chara/manifest.json`）で使っている語に合わせる。`default` は使わず `normal` に統一
  - 使える表情：`normal` / `happy` / `sad` / `angry` / `surprised` / `worried` / `embarrassed` / `excited` / `determined` / `relieved` / `smug` / `thinking` / `confident` / `confused` / `inspired` / `exhausted`
- キャラ名はドライブ上の名前（`misaki` / `yui` / `ayaka` / `mao` など）を使う。ゲーム内部の名前（`mob1` など）との対応は表の「ゲームの取り込み先」列を参照
- 全身画像は `<キャラ>_<年代>_full.png`（表情の位置に `full`）を全身用の決まった書き方として扱う

## 集計

| 区分 | 件数 | 扱い |
|---|---|---|
| 規則どおり | 234 | そのまま |
| 規則外 a：ゲーム素材の単体画像 | 45 | 規則名へリネーム |
| 規則外 b：全身画像 | 24 | そのまま（`kiryu_veteran_full` だけ年代を直す案） |
| 規則外 b：表情シート・ステッカー集 | 27 | そのまま（任意で `ref_` 名へ） |
| 規則外 b：番号だけのファイル | 16 | `ref_me_…` への名前変更を提案（任意） |

ファイルIDはリネームしても変わらないので、追跡は ID で行う。

## a. リネームする（ゲーム素材の単体画像）

| 旧名 | 新名 | 理由 | ゲームの取り込み先 | ファイルID |
|---|---|---|---|---|
| oomori_worried.png | oomori_middle_worried.png | 年代が抜けている（担任のころ＝middle） | `oomori` | `11Y2EoXzI-GDxkc3FnGLDUtON18l_7CYp` |
| oomori_excited.png | oomori_middle_excited.png | 年代が抜けている（担任のころ＝middle） | `oomori` | `1DMhiaYQcPmVbD0FMlNIwPsPFpwsJLkxg` |
| oomori_determined.png | oomori_middle_determined.png | 年代が抜けている（担任のころ＝middle） | `oomori` | `1RPz-zFW76fT894mQ0OlfZ6ydV7CTzZcW` |
| mao_excited.png | mao_adult_excited.png | 年代が抜けている（今の年代＝adult） | `mob4` | `1xmgguvNsQ8L581csmMU_vy2de4cw-Xsx` |
| mao_determined.png | mao_adult_determined.png | 年代が抜けている（今の年代＝adult） | `mob4` | `13I6HRAf499efQjxSbWTZI4YU9OdTA7CJ` |
| yui_worried.png | yui_adult_worried.png | 年代が抜けている（今の年代＝adult） | `mob2` | `1U2LvMHRswF64UJNMimCGt7xQIAmdpn1p` |
| yui_determined.png | yui_adult_determined.png | 年代が抜けている（今の年代＝adult） | `mob2` | `1YNk_jwmY-CKoG1dNlva50-GcF-N_pwBo` |
| ayaka_embarrassed.png | ayaka_adult_embarrassed.png | 年代が抜けている（今の年代＝adult） | `mob3` | `15HozTrPXbIsP8ybSjCfeo5NrQPmwHQeQ` |
| misaki_worried.png | misaki_adult_worried.png | 年代が抜けている（今の年代＝adult） | `mob1` | `10zXsUSyoyi0YfafHoMzGQyjiA1FVh9ji` |
| chihiro_adult_default.png | chihiro_adult_normal.png | default → normal（ゲーム側は normal） | `chihiro_adult` | `1gxW0iYpZupe1XAC0RkPMiPauJ_FXlJIY` |
| kiryu_veteran_worried.png | kiryu_middle_worried.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `1v9yFnVYx8B5P1XyOiNdWWzxAsxjmlL7l` |
| kiryu_veteran_embarrassed.png | kiryu_middle_embarrassed.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `11JbVfuM1b84tCJEVTxqDLV-ZOuaQGtwl` |
| kiryu_veteran_surprised.png | kiryu_middle_surprised.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `19YgQ9mGR2RynnQc1QiuPC4-aYYMz53YO` |
| kiryu_veteran_angry.png | kiryu_middle_angry.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `1z8NS4tIvSZNMhBtxA4RxDoERHsCIrohl` |
| kiryu_veteran_sad.png | kiryu_middle_sad.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `17MUMP9wpQuj3G303XyBei4R4nmvhT3Si` |
| kiryu_veteran_happy.png | kiryu_middle_happy.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `1kpzaatNWiu3SOd2sFyKfo6ACXTrf-T9-` |
| kiryu_veteran_normal.png | kiryu_middle_normal.png | 年代 veteran → middle（40〜54歳ごろの桐生さん） | `kiryu_veteran` | `1ijcV5HzteYWbFqd7k0XoQVaUrON3GJLd` |
| chihiro_student_excited.png | chihiro_teen_excited.png | 年代 student → teen | `chihiro_teen` | `1Aq0ELterBryOd2DQuwiTKBYXst4y2UFD` |
| chihiro_student_determined.png | chihiro_teen_determined.png | 年代 student → teen | `chihiro_teen` | `1LYtBukQN5MqU3kWW5hUA5YmIPQNrEj-c` |
| chihiro_student_relieved.png | chihiro_teen_relieved.png | 年代 student → teen | `chihiro_teen` | `1HlJu0UTwljjR2zN88X3eDUTpyNLYsa8b` |
| chihiro_student_worried.png | chihiro_teen_worried.png | 年代 student → teen | `chihiro_teen` | `1b5bDEbsE674FgpmtI9eBKRE5rGY-I7I5` |
| chihiro_student_embarrassed.png | chihiro_teen_embarrassed.png | 年代 student → teen | `chihiro_teen` | `1bsD6cbjt45ipjpN5LwRRlR19MFjmnYlR` |
| chihiro_student_surprised.png | chihiro_teen_surprised.png | 年代 student → teen | `chihiro_teen` | `14gLtNbU1FOV-ZvQaOiWIlj40-AMnKyl1` |
| chihiro_student_angry.png | chihiro_teen_angry.png | 年代 student → teen | `chihiro_teen` | `13DOsgVhDTpMJncIrNuETdpxdGKdsbPa3` |
| chihiro_student_sad.png | chihiro_teen_sad.png | 年代 student → teen | `chihiro_teen` | `19hFYuJ_7OQwTGtgNeDpa_iY5mmjGdJN5` |
| chihiro_student_happy.png | chihiro_teen_happy.png | 年代 student → teen | `chihiro_teen` | `1SXcEjk868qIFEf08nVOcON_8y8gojwVu` |
| chihiro_student_default.png | chihiro_teen_normal.png | 年代 student → teen、default → normal | `chihiro_teen` | `1xBuUYkRMuaZ3e7t8KVfKUPJR3pnuR428` |
| mao_default.png | mao_adult_normal.png | 年代が抜けている（今の年代＝adult）、default → normal | `mob4` | `1nJIlv6f12L33n9h_f5XSaxXjBl-nOePD` |
| ayaka_default.png | ayaka_adult_normal.png | 年代が抜けている（今の年代＝adult）、default → normal | `mob3` | `1B7TIceTuKg66F_JuJP_IAIq5J0Z9yx2r` |
| yui_default.png | yui_adult_normal.png | 年代が抜けている（今の年代＝adult）、default → normal | `mob2` | `1RKnTLJM0jAMmlvjOHnsXa-G__kFG-K1R` |
| misaki_default.png | misaki_adult_normal.png | 年代が抜けている（今の年代＝adult）、default → normal | `mob1` | `1doc15KPgskasKNqLbQ_kAiU7A9qYH8eC` |
| misaki_relieved.png | misaki_adult_relieved.png | 年代が抜けている（今の年代＝adult） | `mob1` | `1uri5XwSvwYpFHds35ziOkNG8HQ4qe4tB` |
| misaki_embarrassed.png | misaki_adult_embarrassed.png | 年代が抜けている（今の年代＝adult） | `mob1` | `1fJckU-VUhsuhtSTFXbQ_wSU50gb6stsf` |
| misaki_excited.png | misaki_adult_excited.png | 年代が抜けている（今の年代＝adult） | `mob1` | `1SUord5YK4jpGxnvPjaJEhemc6tU0sO9g` |
| yui_embarrassed.png | yui_adult_embarrassed.png | 年代が抜けている（今の年代＝adult） | `mob2` | `1w3zEehoWMp50rNK2IZLD8szBVphGu64r` |
| misaki_determined.png | misaki_adult_determined.png | 年代が抜けている（今の年代＝adult） | `mob1` | `1DlEAvN08jhtV_XJEYXXJMZbN5vumu1h_` |
| mao_embarrassed.png | mao_adult_embarrassed.png | 年代が抜けている（今の年代＝adult） | `mob4` | `1qte1qRlIR90PgxQQ_N1fBRmkA6jUjigP` |
| yui_excited.png | yui_adult_excited.png | 年代が抜けている（今の年代＝adult） | `mob2` | `19coWx6P82d_c3ls-DCzOQz_osAEbUjVV` |
| yui_relieved.png | yui_adult_relieved.png | 年代が抜けている（今の年代＝adult） | `mob2` | `11aipzmUYR2-qcJoEm3UwsHvIweAOBapT` |
| ayaka_relieved.png | ayaka_adult_relieved.png | 年代が抜けている（今の年代＝adult） | `mob3` | `1mkSZdghnFNrjU6ENYS3wurKfN9AyCr8o` |
| ayaka_excited.png | ayaka_adult_excited.png | 年代が抜けている（今の年代＝adult） | `mob3` | `1f7Og9M2n7f1oYLVFEbrXVqry8hho82pP` |
| ayaka_determined.png | ayaka_adult_determined.png | 年代が抜けている（今の年代＝adult） | `mob3` | `1gn-I1II3GuboANp5ZXxetd26zaOr5kPq` |
| ayaka_worried.png | ayaka_adult_worried.png | 年代が抜けている（今の年代＝adult） | `mob3` | `1mkJutEZb3kCXCKykBXShp9az3HtuwGPp` |
| mao_worried.png | mao_adult_worried.png | 年代が抜けている（今の年代＝adult） | `mob4` | `1gU9VRlt9IMq4Lsu9A0Ch9JC5_qURUsjK` |
| mao_relieved.png | mao_adult_relieved.png | 年代が抜けている（今の年代＝adult） | `mob4` | `1pr_f_Dg9_ekgO2z8FAg6xawhcP8ELpe9` |

## b. 参考・素材類（規則名にはしない）

### 全身画像

| 現在の名前 | 提案 | 理由 | ファイルID |
|---|---|---|---|
| ren_child_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1qVtkEk8lDaRHBExxFq1kDpmsmkD-7CaJ` |
| kiryu_veteran_full.png | kiryu_middle_full.png | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案。年代 veteran だけ middle に直す | `1yKV9xPWPTXbxCZHwnI8CESlr0FNkRKRl` |
| nanase_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1uKB5YTmygRcisYYAVQrDnyEf12C_F5CI` |
| nanase_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1_Sjxp3yH1T_TM3GDXfFGXA3mXDfdZ77-` |
| mao_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1Cx9oUouzWaTYSXOIJ8EYYomCUkfO3pRn` |
| mao_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1sssgeM_XSjiZlgz-KBJ8E7WDBzhMzurA` |
| ayaka_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1c16_8BhBjB_yMaffGXvHDCyBRgnsjfvu` |
| ayaka_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1JkL4ugS7BFVbMfWiOnbQVmlQfj4Uo8BX` |
| yui_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1nJ--6yA_hyooDozDvUWiHzIFan1A3x7i` |
| yui_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1D7rNQDD5cL8a0nr9VhdDUdpu4nKpCsnn` |
| misaki_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `11meq2y-0-KnrzX5dmvB8wLwSUewNVrnR` |
| misaki_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `16O2ZsOSrzDj0WqpWZWU2qimpfr5ENom4` |
| aoi_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1f5aHShDUCpF0U2YatEM2Fv78ZzXotcJn` |
| aoi_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1Ihebm9IDrDQwTeJJ0GxMOusMR_gi_Jr6` |
| chihiro_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1LTRfdbbXydkB-ZDBJWPVEJOvsfuldiSW` |
| hinata_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1cVXlIywE7c-EQZNR8jJRWVLVtj8h3ICq` |
| hinata_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1xJX-AdLgKNK3SBJqg_ypod_cVwfdFBU6` |
| mom_elder_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `19Cvm2Wew58dL4Mgvdi7ldXuCWnwqj0BM` |
| mom_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1Zc7MP5-YrNRejkXRIRPLN7J1zINxK85o` |
| chihiro_middle_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1vf4uVRXlsKMVuc4PnHYEuNzna4rBmKYT` |
| hinata_adult_full.png | そのまま | 全身画像（ゲームは主人公以外の全身を使っていない）。「表情」の位置が full なので、全身用の決まった書き方としてそのまま残す案 | `1GdR-qUlbubZiCqloxeHCoDLkzzPKDbq6` |
| hinata_child_angry_full.png | そのまま | 全身画像（表情ちがい3枚）。ゲームでは使っていない | `1H95ECL1QT8arwv23BhmNz-n1tzCigqGx` |
| hinata_child_happy_full.png | そのまま | 全身画像（表情ちがい3枚）。ゲームでは使っていない | `1lDlPTwmWagCOzbtj757pQoKp-r-siBO4` |
| hinata_child_normal_full.png | そのまま | 全身画像（表情ちがい3枚）。ゲームでは使っていない | `1sid9_uKIgFLgnFkrDExORV8PqXBXZPxD` |

### 表情シート・ステッカー集

1枚に複数のキャラ・表情が並んでいて、ゲームでは使っていない。ChatGPT に「絵柄の参考」として渡すときは、ファイル名ではなく中身で選ぶことが多いので、そのまま残す案。整理したい場合は `ref_sheet_<内容>.png` にする。

| 現在の名前 | 提案 | ファイルID |
|---|---|---|
| ギャング風キャラクター表情スタンプシート-5.png | そのまま | `1zjiXl-o55iXP0wu2m-JUjhBxii-Sfv9e` |
| 元さんの表情豊かなちびキャラシート-4.png | そのまま | `1S6GCy2mvZpZK0d0vwiFR4HPgaunp2xfc` |
| 七瀬先生の表情スタンプシート-3.png | そのまま | `19Vrm0Soa1byawl71mAgB-pEin-TvXFcv` |
| 紫髪 chibi少女の表情スプライト集-2.png | そのまま | `19NoquG_u1dbW5Zv58jOdxTYrV7g4o1Jx` |
| ちびオフィス先輩の表情スタンプシート-1.png | そのまま | `1GZnc5075-YlnAkXSrOGpItwHnXj0tddl` |
| 千尋（大人）の表情シート-9.png | そのまま | `1_Pr9mYapwTGSwGDloOcHqoLK3yKQQx_C` |
| レンの表情豊かなちびキャラシート-8.png | そのまま | `1ayBOQrKFLT7ZN97x4xM-3zYRw-aZC4CZ` |
| オレンジ髪のちびキャラ表情シート-7.png | そのまま | `1AWY55c76auSv9NrgE_ZBixTlhH5mdTnb` |
| 表情豊かなちびおじいさんシート-6.png | そのまま | `1FZI9qmfquB9R5jkQqdBY8SPz1yyy6pCk` |
| ちびサラリーマン表情ポーズ集-5.png | そのまま | `10GDC5-eqetHB_JhCaL3gXJe9dpfaKFGe` |
| カラフルなちびキャラ表情集-4.png | そのまま | `14QIAO1IPisrHV90y1V6D8R5RdRcTYYvh` |
| ちびキャラ表情シート大全-3.png | そのまま | `1zbxeWt5ZJbmxB6Cunp0SZ21B8NU-MOeh` |
| キャラクター人生ステッカー図鑑-2.png | そのまま | `12FRcF78aI7_ORvzF5a8okr_TDNJdmmDW` |
| 学ラン少年の表情シート-1.png | そのまま | `13c-x41qaa9WgomGIhX_sz98-XWnqjpM1` |
| 千尋（大人）の表情シート-7.png | そのまま | `1uptnw1BFcD9es_kUhbNxqisfLy-GkNRe` |
| レンの表情豊かなちびキャラシート-6.png | そのまま | `1NW2cqvGq7SSE4brpEpobLkpfO789FcuK` |
| オレンジ髪のちびキャラ表情シート-5.png | そのまま | `1OOVTygP6ANXblJWkzuDFKUi7G7-spaj1` |
| 表情豊かなちびおじいさんシート-4.png | そのまま | `1gB2Q1n95JIhz_93C_BygELj-3GBFkEDN` |
| ちびサラリーマン表情ポーズ集-3.png | そのまま | `1qmnZOX5GjcoFOQjXMR5wQt-A_P7sXY11` |
| ちび紳士の五つの表情集-8.png | そのまま | `1FCN9jXjwSL75d9RWWwxMnqSGuD-vlC4q` |
| 母さんの五つの表情アニメシート-7.png | そのまま | `1ch1nEEnyXkZvV-T5QCY-S01jC_eptcSD` |
| ちひろ風少女の表情ちび絵文字シート-6.png | そのまま | `1WxMVgYD78wFGuQIDTQtLwza2DiTilyuB` |
| レンの表情コレクション-5.png | そのまま | `1hihV7E28dppDFPBeT1x60N6lSlbbPQgw` |
| 五つの表情のちびキャラ少女-4.png | そのまま | `1fa8unx60qVRjMMOhfwv7HGg45brA9A87` |
| カラフルなアニメ表情シート絵巻-3.png | そのまま | `1qmGbo4F7DtIib75dzvlcXZKz2AWS9XYb` |
| 五つの表情、ちびっこ少年ポートレート-2.png | そのまま | `16xVyQivDd7z1MXF2-kigNykmxC773PVZ` |
| 10人の表情チャート・ちびキャラ版-1.png | そのまま | `1sigunr8ELOCjHXXr7TG7JH9Kh6rPeaIH` |

### 番号だけのファイル

`1.png` は主人公（子ども）の全身、`11.png` は主人公の表情シートだった（ほかは未確認）。中身が分かる名前にする案。

| 現在の名前 | 提案 | 理由 | ファイルID |
|---|---|---|---|
| 16.png | ref_me_sheet_16.png | 主人公の初期素材（表情シート）。11.png で確認。中身はすべては確認していない | `1y_u5zOB0ddEFzdI2c0y3bU-6ATxDtMen` |
| 15.png | ref_me_sheet_15.png | 主人公の初期素材（表情シート）。11.png で確認。中身はすべては確認していない | `1uidKVr0suUrmAze2rGhm0DbJMQpKWOTB` |
| 14.png | ref_me_sheet_14.png | 主人公の初期素材（表情シート）。11.png で確認。中身はすべては確認していない | `1ITFlCn7qnUjoqO_uiKrOJRc3U74G-Uj4` |
| 13.png | ref_me_sheet_13.png | 主人公の初期素材（表情シート）。11.png で確認。中身はすべては確認していない | `1NlILRVCMqD8yAtDpDko5pFf64GJyv6ZJ` |
| 12.png | ref_me_sheet_12.png | 主人公の初期素材（表情シート）。11.png で確認。中身はすべては確認していない | `12AfuM-7D6vk6SgdZbBUfZva4G0PE7v5S` |
| 11.png | ref_me_sheet_11.png | 主人公の初期素材（表情シート）。11.png で確認。中身はすべては確認していない | `1cFOBrsC_08Q2mIlZH-zChVysWyHqd3U5` |
| 10.png | ref_me_full_10.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1aX7HezQeh80A4KejL-OfiHdCf_BUmkSO` |
| 9.png | ref_me_full_09.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1S0PreJh0f5UsEKMz9UZrts7VB533NXxA` |
| 8.png | ref_me_full_08.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1rF1PoffDZNa9Xk3Y8uccyKFbBIX4SNp2` |
| 7.png | ref_me_full_07.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1IUKGgQMds5E6yIFh88ddmZFjRHmYZP57` |
| 6.png | ref_me_full_06.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1dJinc2u-YRlHIywU1YpVJS3fJeRktrJt` |
| 5.png | ref_me_full_05.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1G9q1cknYOmrAHCmkFG0tCUIh2Dn5kG9Y` |
| 4.png | ref_me_full_04.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `19TakRZ5ozrK_6O8siSzau1aHIYbFK4rH` |
| 3.png | ref_me_full_03.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1-r1_-HZTXorF8-1VKCEekhptiGGU-xYZ` |
| 2.png | ref_me_full_02.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1z3nO4tpYiXHZJbgcrNjoDtIlYTDhfTKT` |
| 1.png | ref_me_full_01.png | 主人公の初期素材（全身）。1.png で確認。中身はすべては確認していない | `1WdKqEMV96va4XiyRDoyfHhDVNZBpUJ4G` |

## 規則どおりのファイル（参考）

| ファイル名 | ゲームの取り込み先 | ファイルID |
|---|---|---|
| dad_elder_worried.png | `dad_elder` | `16EmWH7vEr19igK69apw4pXTN0VwKyY2g` |
| dad_elder_sad.png | `dad_elder` | `1-vEVcIHmtm_POWWmJpt_at3mibR-V0_v` |
| dad_elder_happy.png | `dad_elder` | `1Z5C9kEcgZicXWU1Sv28i8143_CSyn7P-` |
| dad_elder_normal.png | `dad_elder` | `1ULtGULVLcg1knbZ6i9DCururQA1fpb8x` |
| dad_middle_worried.png | `dad_middle` | `1jUG0cQB0vp3028c6MLGMR1s93UemIcg_` |
| dad_middle_sad.png | `dad_middle` | `1yw_qpIqRb_CpRTGumtGZ4mZ7eukhYJrj` |
| dad_middle_happy.png | `dad_middle` | `1nlEqTKp4aUxVi7zKL1jfE_173kBz8Yhk` |
| dad_middle_normal.png | `dad_middle` | `1xN5zB6vTZdB72Myj4xpCnp9xZLSJb32B` |
| scammer_adult_surprised.png | `scammer` | `16dnS3i7zBnyw4O7A6WzKQbgWqu_UW2uU` |
| scammer_adult_smug.png | `scammer` | `1WupmxIyeCBNwno55n6FFBNgH-UI8BCoR` |
| scammer_adult_happy.png | `scammer` | `1ZYzl39Ts0C2H2tJFP8S7FAd94T6eS7gn` |
| kid_adult_excited.png | `kid_adult` | `1APRooA6mjGaZ_vgyT9xAVoka8PSiW8z9` |
| kid_adult_angry.png | `kid_adult` | `1O8tX80LoR5bL6AtahmB8cVI1gkm7Uyd3` |
| kid_adult_sad.png | `kid_adult` | `19zeA3cuh3sNjS09vo9Zct6Wp6t6yKHYj` |
| kid_adult_happy.png | `kid_adult` | `1CXSPcFfULkr7FzJL17x251NRdwkUZjGX` |
| kid_adult_normal.png | `kid_adult` | `1eIX8fU_9xBf9clo1bNPHpm6Q9RIEvL_z` |
| kid_teen_excited.png | `kid_teen` | `1reLsbknN_vuEGyMYOrVFgjrcSJI6tCew` |
| kid_teen_angry.png | `kid_teen` | `11yXSfsLCysLpepXqHqrBMqr4CB5BzXpD` |
| kid_teen_sad.png | `kid_teen` | `1x75Rco_uzAqEH_ziaQlKzDI66PS7cSQp` |
| kid_teen_happy.png | `kid_teen` | `1wrZ7UaPtHyN4dhZHgplOtYwrSPSyOShh` |
| kid_teen_normal.png | `kid_teen` | `1Ee8Vld3H_WxKVgnGbBdSAOFvoGU8N54w` |
| kid_child_excited.png | `kid_child` | `11mqRy_PQXsUdvgjIRXLgSqMaMtYm7Egk` |
| kid_child_angry.png | `kid_child` | `1WbJnvvi1YW_liKseXSF-5UFEvUr3SBn3` |
| kid_child_sad.png | `kid_child` | `1x4U4ddR3p3Qj7CScyKnuhnzpEWievodJ` |
| kid_child_happy.png | `kid_child` | `1ob89VGPA7LrQibvDyGzgzZHfxhG7eq65` |
| kid_child_normal.png | `kid_child` | `17ULLwXBJ5lBXIw-8RsujUIibInE6Yz1w` |
| doctor_middle_thinking.png | `doctor` | `1WGkdQLNc0uqP2Gh2Onzwc6Cork2Bic2P` |
| doctor_middle_happy.png | `doctor` | `1_uOQMVS-1rHA1H7dAgOM5_zH1iMAzWHb` |
| doctor_middle_worried.png | `doctor` | `19gab5NEhHBFLVpQcJDSByFuzEkvdszqs` |
| doctor_middle_normal.png | `doctor` | `1Iby4D3czwYP1RWbFJ96DnbYNP1LDJnJY` |
| scout_adult_thinking.png | `scout` | `1bYtpu7WFBi3qLPuuRSJ-OmpEt7RnhArR` |
| scout_adult_happy.png | `scout` | `1ussaPN_Q8Rntu7SiwoU5tZevPZ5Yb91k` |
| scout_adult_normal.png | `scout` | `1-F0SAKu4iCfdmf8qkq1VOcgmVeCLxNzI` |
| angel_middle_sad.png | `angel` | `1XLKzbz2o8-c5BeDOan4pk43KyaNs8Fpq` |
| angel_middle_smug.png | `angel` | `1CRopDkdPnmnKgkl-_611DWkA7iStC06Z` |
| angel_middle_happy.png | `angel` | `1zBRmkj4_EzICbD53xBFT9gftdmhFyKOy` |
| angel_middle_normal.png | `angel` | `10gafG5KF89bHhtShs0o8Al1OHQniJgh1` |
| master_elder_surprised.png | `master` | `1R9akCrYPp5uPtbORvXmaQyJYgVSpYMvZ` |
| master_elder_happy.png | `master` | `1XljuWNnF1GL4mkfNwF0QprUJn9SG0eUg` |
| master_elder_angry.png | `master` | `1WwY9IPPgIOHc0BzKJziMu53R3gIUiJyO` |
| master_elder_normal.png | `master` | `16ERinjA3j081TOhMEMsqiXX6WyMAlcbe` |
| gentleman_elder_surprised.png | `gentleman` | `1rUjCo0wBxqD2WXuxeXRR1BP0Z6r-HBZj` |
| gentleman_elder_smug.png | `gentleman` | `1YmWiabya-w0D3Z0oLBKGEyiR1RnRms4t` |
| gentleman_elder_thinking.png | `gentleman` | `1zo2RvCUCpOWm80vtxOBvU2mEMUMW8dqq` |
| gentleman_elder_happy.png | `gentleman` | `1Jq5Tumzz3VzgVwVKzGFKDxVoAgfYb9N7` |
| gentleman_elder_normal.png | `gentleman` | `1gWZZjyPguQ6ubV_nFn2phALgTCNeSBwy` |
| oomori_elder_surprised.png | `oomori_elder` | `1mglqnc4e5UZvVircmYTqlMhzaB6Pcu69` |
| oomori_elder_sad.png | `oomori_elder` | `1CbHdxasNEnguu3HYuvSlllZDzd1uByvI` |
| oomori_elder_happy.png | `oomori_elder` | `1h0N5UmNb_tGptQEtbfYai-_AzkqpLuxs` |
| oomori_elder_normal.png | `oomori_elder` | `1r0M5wFgEGoeUbKPv6FS96_2rjbyD4XjG` |
| kiryu_elder_worried.png | `kiryu_elder` | `1WL4OXeALuNUNzLyly0oTSvFM35YIb_qo` |
| kiryu_elder_surprised.png | `kiryu_elder` | `1EiDj2FsgS1EJZAgQ69FwYdgjFVgxjkWE` |
| kiryu_elder_sad.png | `kiryu_elder` | `1JN8iOnFMHQhWzne6QB2-OtSQhwe7tbJC` |
| kiryu_elder_happy.png | `kiryu_elder` | `1a1DEuxay_4nwk-NBqEII-NisVQA6utoB` |
| kiryu_elder_normal.png | `kiryu_elder` | `1ZKvI286vhX4ug0BkCZurfBk0gQ9M2mnN` |
| ren_elder_worried.png | `ren_elder` | `1yv1nRj7x-qjhNWbzQlX8hVtF7LNI-QD-` |
| ren_elder_surprised.png | `ren_elder` | `1MNWX_mh4526C72l4dBxNORTFNSWmc38v` |
| ren_elder_sad.png | `ren_elder` | `14ejmkHgmgFQ0T4l7DYWCOA6xcwt62uzt` |
| ren_elder_happy.png | `ren_elder` | `1RvOmhK60Mp0xyeok-eq-osQfJd24qDd8` |
| ren_elder_normal.png | `ren_elder` | `1qcIij0bcgvEY1hqfBptnqDUbpAVl6tdA` |
| ren_middle_smug.png | `ren_middle` | `1NOEEeqZA2dwlWyg2gjqagR1Q-z04nyPZ` |
| ren_middle_determined.png | `ren_middle` | `1vCqKEU-vUG66H3tAykQn2dEStpevx2lR` |
| ren_middle_worried.png | `ren_middle` | `1Xl8omnkFhYe-LwWfm-p5ppm4gfuSnk6m` |
| ren_middle_angry.png | `ren_middle` | `1y6-yXBUcgC2qAyp4kwVJ9pINqboFiKg6` |
| ren_middle_surprised.png | `ren_middle` | `1w8KSU2a7E4uJuiRWLiTg-6sETtm-dhi-` |
| ren_middle_sad.png | `ren_middle` | `142mdggTntNO-sauOc84ZXBOhdnwxWaK-` |
| ren_middle_happy.png | `ren_middle` | `177jljnl9BkPHpLy4-r2wJxnJSY0D4Cvq` |
| ren_middle_normal.png | `ren_middle` | `1czhFx2DbLHFUzlppsMjeBff4nwbBrGbh` |
| ren_adult_worried.png | `ren_adult` | `1r3B7OCbjfetAlg057lqX5vFvmFw1_PuP` |
| ren_adult_smug.png | `ren_adult` | `1c-bqyTEmRIXL0qGiIHCKnsCxUI8hNyB8` |
| ren_adult_determined.png | `ren_adult` | `1ijKKihRQqA9VHPD6ZrIPEXw_J0lIv5C4` |
| ren_teen_worried.png | `ren_teen` | `13X9KMrNl45RI3nrIvytGldJ8UCl6bLfL` |
| ren_teen_smug.png | `ren_teen` | `1Peq5Orjkt1ed51qoiVJj-79qabF8_klp` |
| ren_teen_determined.png | `ren_teen` | `1p0KGpR3HX8yEgtHYttQJin2oYErU5l_G` |
| hinata_teen_excited.png | `hinata_teen` | `1grwkkCgx92N7LMYp-vlNNiwZJz3Vo7Un` |
| hinata_teen_determined.png | `hinata_teen` | `1T1YV59BN68byUe1ODNeEqLNq-w6JxkSm` |
| hinata_teen_worried.png | `hinata_teen` | `1-9dkyYsn1lt25fmaghvfyC9PkYYuVN3y` |
| hinata_teen_embarrassed.png | `hinata_teen` | `12zN039HUU-sNyesZJ0M5gTb6km9zi0oO` |
| hinata_child_excited.png | `hinata_child` | `1K1wcZGcPx8O1z_32zHYeBLWv7Rc6Oj5C` |
| hinata_child_determined.png | `hinata_child` | `1ID5pgocY-Xfe1O3f5mk92wyqR99xYH-2` |
| hinata_child_worried.png | `hinata_child` | `1kuhaEnPbmtzCP0eNS8ZWZFd_b7oRXV_O` |
| hinata_child_embarrassed.png | `hinata_child` | `1oQH_CTjDCBWcWbIqHdZjL8_Kj991yDIQ` |
| chihiro_adult_sad.png | `chihiro_adult` | `13JzQmNfDEHJoapyVwpEWx15vxKbVdne2` |
| chihiro_adult_angry.png | `chihiro_adult` | `1MXWKkU8CRjzrVwTjlCIKTrr1UrffRDlT` |
| chihiro_adult_surprised.png | `chihiro_adult` | `1T15P5Wh_7r7zmeAPfJ2ZeoOxNuMwp9vC` |
| chihiro_adult_embarrassed.png | `chihiro_adult` | `1U3cN49HNySLz8ryZOipQn1vRC-r8kV7n` |
| chihiro_adult_determined.png | `chihiro_adult` | `1ICMqzskY7MERLrVyofErUSHM4oEdbLOm` |
| chihiro_adult_excited.png | `chihiro_adult` | `1K7wiHLBDvdzmnAKz0SKXBnFEO5XajE47` |
| ren_child_worried.png | `ren_child` | `1PzWq8-Uo8isD0FTQunKyWcriGcmrRTdh` |
| ren_child_embarrassed.png | `ren_child` | `1vaEWYe9DJ-x-u1kt9EeDZLDGvSjkFBwh` |
| ren_child_surprised.png | `ren_child` | `1s4E_s3S0q9C0lYS2yo8bu77RuAkNsDZd` |
| ren_child_angry.png | `ren_child` | `1P894Kw44vvyQkH0CQMygeb2LrLCK2_Z9` |
| ren_child_sad.png | `ren_child` | `1haMcLL7W7ZQKj2Pgr4To-gcy39EqWKGq` |
| ren_child_happy.png | `ren_child` | `14cM9aWm9DBfBU5P_0e93S_gOwaFkEjpR` |
| ren_child_normal.png | `ren_child` | `1BSPbPdvZnU-4awOtM4WE5ihLM-HvVypi` |
| nanase_elder_worried.png | `nanase_elder` | `183Ghz2EchjgDu_kqtG2-MFwjhL2tz9EU` |
| nanase_elder_embarrassed.png | `nanase_elder` | `1QEcGxqGskwU_ea7LDs5WJ_ottIaHboiv` |
| nanase_elder_surprised.png | `nanase_elder` | `1nrI1DNJuMUSRdzt0kaL1LE-2A5z5YSao` |
| nanase_elder_angry.png | `nanase_elder` | `1hSZ6Xv4CLsuJpYv0rTg0N19D7j6dWrB2` |
| nanase_elder_sad.png | `nanase_elder` | `1-abi8KVqRb24BPBoP3p-kAA2KS8agMNb` |
| nanase_elder_happy.png | `nanase_elder` | `1qn-hgXzcgUnP4zSImqhc6TwFbazFgMpI` |
| nanase_elder_normal.png | `nanase_elder` | `1rW8ryqS3_brQG3lxnc8PV1c7YszvedSe` |
| mom_elder_worried.png | `mom_elder` | `1k7CUwsR1cUYlI4KQKs_wSdEl-Nga_2tG` |
| mom_elder_embarrassed.png | `mom_elder` | `1OwWFnHDFFiwnqCL4A5sSvE-w1Y5NQ8yp` |
| mom_middle_worried.png | `mom_middle` | `1zSEO8BdNGb8fmqOgMx-mWMSr-Y4JIvkX` |
| mom_middle_embarrassed.png | `mom_middle` | `16c-KF0tOxs2kjBf1HR58bWM5GPuPg7sK` |
| nanase_middle_worried.png | `nanase_middle` | `1Fk0Ox_Zn5L5ArnF7QpLtReAPlQZ7npl5` |
| nanase_middle_embarrassed.png | `nanase_middle` | `1_5Lvwnpev5Bd5HGmLY9eviRpBXuuHODR` |
| nanase_middle_surprised.png | `nanase_middle` | `1M15cgltK5itCNv0BX4ZDOPwRpbnWZ2QJ` |
| nanase_middle_angry.png | `nanase_middle` | `1CdmbRS9EAPqidHvzHF-keLcD-Zg_IEdO` |
| nanase_middle_sad.png | `nanase_middle` | `1g11tkLBCo0_7rkn9gq2l45USP4kMnDVn` |
| nanase_middle_happy.png | `nanase_middle` | `1-qHnzHbdQsvUAlntfHD6JRaJkUIoL0iz` |
| nanase_middle_normal.png | `nanase_middle` | `1UAuyVEj2HGz_rACCvaQiCT42uR4TVe7l` |
| mao_elder_worried.png | `mob4_elder` | `1IX19hxQAbffgOCTjyNdfxBRM_PdhsoAJ` |
| mao_elder_embarrassed.png | `mob4_elder` | `1p4l1tT8X4kS5TGPR-xVZAjV7lkcgfjkT` |
| mao_elder_surprised.png | `mob4_elder` | `1fKhDVSanve2_RToQS7ED2v8V90ie2jQw` |
| mao_elder_angry.png | `mob4_elder` | `1mV8RClnl_XA-hzWwdLqolGQRaUoE4F1s` |
| mao_elder_sad.png | `mob4_elder` | `1_P4ku1jH16G8zINeEZsg1yEy-qbw8lbg` |
| mao_elder_happy.png | `mob4_elder` | `1ByNe_on3jfXuYryLjLPx_4mYpCTNMIS1` |
| mao_elder_normal.png | `mob4_elder` | `1O-OZE9Wyj73eYikkZWKU1mhUfBsIe8iy` |
| mao_middle_worried.png | `mob4_middle` | `1qEYsNQqtGu5JefCg3Txae96q6DSPKWXS` |
| mao_middle_embarrassed.png | `mob4_middle` | `1d-UNN2L9WI_xBZs8rTHsZNYpQnJIlqJM` |
| mao_middle_surprised.png | `mob4_middle` | `1gIvi04p7jSUcDXWdfhtTZ2oEIzTtIMXj` |
| mao_middle_angry.png | `mob4_middle` | `1dti2XaUHOeMq2GFFdWLigk72-r-tMnrX` |
| mao_middle_sad.png | `mob4_middle` | `1kIFh9LLIvtoxhmlsfOhJdrulIdNEclb4` |
| mao_middle_happy.png | `mob4_middle` | `15CzuOAbmTZY9s_wHVWsKD6b0ZcPFTvJP` |
| mao_middle_normal.png | `mob4_middle` | `1tnT6lKRAxAa43328i2WRL-bh6JQ3A4p5` |
| ayaka_elder_worried.png | `mob3_elder` | `1JEfwnN9ec525MHwxE7_7PJycNOuR5NVJ` |
| ayaka_elder_embarrassed.png | `mob3_elder` | `1S8ELgTMw7Mn2-F7DZRUQzsfoRIfongZ0` |
| ayaka_elder_surprised.png | `mob3_elder` | `1h3I5PHR5bXzaya8clAxQWBASn6BAaUH6` |
| ayaka_elder_angry.png | `mob3_elder` | `1nUMSC7FiSpLWkDpyGchMkdEGfk6L9t7x` |
| ayaka_elder_sad.png | `mob3_elder` | `1S1XrS8zPfLR4PW-i5grJDDSGgX0JCfBE` |
| ayaka_elder_happy.png | `mob3_elder` | `1pCeeTZXY4gClVZZiFvpp9N4RA02hgS2I` |
| ayaka_elder_normal.png | `mob3_elder` | `1qJrqVN9IGZCwhSZnp2b-TtWPua4WYdVy` |
| ayaka_middle_worried.png | `mob3_middle` | `1UgYohM16dC9sYvgMZdymVlwJsaqM8MJE` |
| ayaka_middle_embarrassed.png | `mob3_middle` | `1aVitoRg0dcBj84auzSYeqqlRHsqgizd6` |
| ayaka_middle_surprised.png | `mob3_middle` | `1hIjJQ5t7Su6EWryFDbq2cTUatcl0uy4t` |
| ayaka_middle_angry.png | `mob3_middle` | `1xOBjAJCsO4swUDjr78Hv3AlFw-wLQP9L` |
| ayaka_middle_sad.png | `mob3_middle` | `13WoPPIXFL1YW94zrPCRZwwKJIkBWu3Ad` |
| ayaka_middle_happy.png | `mob3_middle` | `1WECxD2xLvW0UnGBoKJ1HBQvV3sxKKCO7` |
| ayaka_middle_normal.png | `mob3_middle` | `1L-p5eexCYvQzMJwlQwxVnodyB8Mn1X5u` |
| yui_elder_worried.png | `mob2_elder` | `1tajhg9cQF84BXRP8aU6BYTuWAsqkaHmI` |
| yui_elder_embarrassed.png | `mob2_elder` | `1iQQ0l8tNg_c7g-12_H6Jp282s4wL6QJs` |
| yui_elder_surprised.png | `mob2_elder` | `1AEK6UV3YAY0chMtvhYlAbOzKcUAa0-UU` |
| yui_elder_angry.png | `mob2_elder` | `1gYqzDue0zfGAim8Kwh6XovcCiEl9aL-5` |
| yui_elder_sad.png | `mob2_elder` | `1Hu7z7L-KfNIP5_CrHdUxTJS9vZj8t1ko` |
| yui_elder_happy.png | `mob2_elder` | `1IViVk_t_5Ho_LR9S23JPgFHU4TNYeBz5` |
| yui_elder_normal.png | `mob2_elder` | `1JAxt-fXqVHlBGFoCzCyRsM8svxAPLf6C` |
| yui_middle_worried.png | `mob2_middle` | `1GGNHIExRkUCgXa4TDJWzTMRi8ePVBYH0` |
| yui_middle_embarrassed.png | `mob2_middle` | `1seftV4ow3yhHAdC4GO1Pqcn8BXS1-kYH` |
| yui_middle_surprised.png | `mob2_middle` | `1P6icV_fqu72w9pP1iGWUIgVQaPDHV9xG` |
| yui_middle_angry.png | `mob2_middle` | `16ZegksnXDSz9EExDuge8ZxNgD0nQM6Ty` |
| yui_middle_sad.png | `mob2_middle` | `1Nv7GnLcQByCKj0Wb11GkPNxphP5r_C6p` |
| yui_middle_happy.png | `mob2_middle` | `1MayU6dGIqE3dVPtAVO7kvGVPEt3YX_fg` |
| yui_middle_normal.png | `mob2_middle` | `1yxBLyoBQ_1R8xCuSOjbjEJklqwUEaUav` |
| misaki_elder_worried.png | `mob1_elder` | `1PyzJDcEUd6FQjAEz8CPJhP5LNs_n4y2m` |
| misaki_elder_embarrassed.png | `mob1_elder` | `1kL8lfHy337RpXX2zjW7rQ2AhZRjD4Frg` |
| misaki_elder_surprised.png | `mob1_elder` | `1-QyiIXS39M0oPheYLizNOrLNEHcOtr7C` |
| misaki_elder_angry.png | `mob1_elder` | `1PsUEifj_fTf9JHHpxDudQ0W8fKmes0y1` |
| misaki_elder_sad.png | `mob1_elder` | `1TW_AFCyKQpocD6j0WNB8H07vukxUQlk1` |
| misaki_elder_happy.png | `mob1_elder` | `1LCSfiaEXLFJFL9qhVqVbha0CxcB-j8vn` |
| misaki_elder_normal.png | `mob1_elder` | `1aRFvYhqHNoBRQdgOOo6z9FFalEJgCnbo` |
| misaki_middle_worried.png | `mob1_middle` | `1QmDzcDmwSOFBCfRxQNS-IAn4s6cKZrYG` |
| misaki_middle_embarrassed.png | `mob1_middle` | `19HvOOJsiihcU13gIYZq2ucGztHkb2KHf` |
| misaki_middle_surprised.png | `mob1_middle` | `1-iF5PIB3CHVQckjV3uZqNKuY0ES0LNc4` |
| misaki_middle_angry.png | `mob1_middle` | `1s2B-qO9RAHunz5uq5Q6-Xlz4wqBl-sLk` |
| misaki_middle_sad.png | `mob1_middle` | `1lvsv6uEqXVqjAd4coEL0XRDBiO6JBZZ8` |
| misaki_middle_happy.png | `mob1_middle` | `1CgbHUEFxi5albDjc2ywhhGMaiRiOtvir` |
| misaki_middle_normal.png | `mob1_middle` | `1YWrYQuJZLpmZp4GEpsyzqeN14l6XYOec` |
| aoi_elder_worried.png | `aoi_elder` | `10Ayg_Jh1R2wmklMJh7Ig3AkGIt9hPPjw` |
| aoi_elder_embarrassed.png | `aoi_elder` | `1hpbjqNzrPZlHwWv-BqgWASx03P8_pPMe` |
| aoi_elder_surprised.png | `aoi_elder` | `1QWIQjN7b98zOYYaokz5YCpqNznbobnPL` |
| aoi_elder_angry.png | `aoi_elder` | `1nLVXAEkMsizp1GxLbZRKmgZ6YzAazgFX` |
| aoi_elder_sad.png | `aoi_elder` | `1m_jIDUW5QRanlBBWg8gW7dyMs4iY7dWG` |
| aoi_elder_happy.png | `aoi_elder` | `1SaHh6UnKLT1hOHfTgUqkovoSBdgQmOQp` |
| aoi_elder_normal.png | `aoi_elder` | `1e3CCCkSqQZ3dkdjTqfFfm_WXvu848DMs` |
| aoi_middle_worried.png | `aoi_middle` | `1vaLhOqgIvV8hwoGoDh_jgCfssWIKc1qb` |
| aoi_middle_embarrassed.png | `aoi_middle` | `1-seeBW9s_BM2OkQzgojMJsaJsG8DCNNx` |
| aoi_middle_surprised.png | `aoi_middle` | `1nShQKmelbXRD7ckWCsl1rXZIoojgRjiJ` |
| aoi_middle_angry.png | `aoi_middle` | `13OSsEiVUPZEZtcqWumnMbfdE6d5DaLJu` |
| aoi_middle_sad.png | `aoi_middle` | `1vV1rSbb5zb_QOeontO6Xv_B6nSBWJRRQ` |
| aoi_middle_happy.png | `aoi_middle` | `1WLmA8eRFhK_dEeXzV0uI119P0222Umax` |
| aoi_middle_normal.png | `aoi_middle` | `1hEHqzugEbxKg68Ixr2-ED-QmjUvh20LK` |
| chihiro_elder_worried.png | `chihiro_elder` | `1SAOx1aDeYoIumGdtxkzqS92P6ndGGE8K` |
| chihiro_elder_embarrassed.png | `chihiro_elder` | `1575IJ4WfbgUgDj-aJ1aJm-laKus2bYf7` |
| chihiro_elder_surprised.png | `chihiro_elder` | `19cdRRNRjElQnMYY0LhLenh-jUVVxZ7-B` |
| chihiro_elder_angry.png | `chihiro_elder` | `14mTR8fnbfU0sfa25qQAbfackBBecCMdr` |
| chihiro_elder_sad.png | `chihiro_elder` | `15pav6pILjYRYiYwzKirFJN2ituJMVYRD` |
| chihiro_elder_happy.png | `chihiro_elder` | `1ZOqM_Yb9ybQ2tKupz_9bevYbNuoxwV49` |
| chihiro_elder_normal.png | `chihiro_elder` | `1e4_L4xo_vhUGCDakFHqPgqXexdGbiUJb` |
| hinata_elder_worried.png | `hinata_elder` | `1mleEmiSnivF3o4y5m-6vzMf77_hNh1ru` |
| hinata_elder_embarrassed.png | `hinata_elder` | `1PAHNjoNba87aTTBXGiYSbyQdzkBCRUVa` |
| hinata_elder_surprised.png | `hinata_elder` | `16E8IJ8j8u_R6Rpg3ej2yRMz6U2CzFShy` |
| hinata_elder_angry.png | `hinata_elder` | `1RNmwywjOwbToSGCh6IF2juDOKVJGtgz5` |
| hinata_elder_sad.png | `hinata_elder` | `1gnYwieZrnqJMiJozjOiyxTxwx7cnrXGt` |
| hinata_elder_happy.png | `hinata_elder` | `1ikzS12EU3wfIEvzRF8db2Tg1M895HIq7` |
| hinata_elder_normal.png | `hinata_elder` | `1iygM6JK1jfpX1wBZWN8z6QRl3yD5Ellc` |
| hinata_middle_worried.png | `hinata_middle` | `1RyVgLPQFXJZwbb6Tt4uRbMkNHygXnadI` |
| hinata_middle_embarrassed.png | `hinata_middle` | `1idpvwbkkV0QZXfeORmI3gOarUdZzigQj` |
| hinata_middle_surprised.png | `hinata_middle` | `1pBMkQEx9O-AlGnXYL1EUbGUztfLhuy63` |
| hinata_middle_angry.png | `hinata_middle` | `1qoB45cdKHDrpVzsj2HKm3S2dIZvky4Cx` |
| hinata_middle_sad.png | `hinata_middle` | `1p5ELBol6_eQOp2GX2gTkRLTo_2khIQ0_` |
| hinata_middle_happy.png | `hinata_middle` | `1GQmJbbX4NnQ4RiUFhvjG36VlbSSDM0N7` |
| hinata_middle_normal.png | `hinata_middle` | `12-AKf8Mrk7E69ASYVTtCyNfjX24mfZLF` |
| mom_elder_surprised.png | `mom_elder` | `1-fpKTUM6Mr0ZtLwWAneV3wdKcIKEk_ML` |
| mom_elder_angry.png | `mom_elder` | `1A9ZeB2L7LNXv6wczZjcTstfwvB8KOIn8` |
| mom_elder_sad.png | `mom_elder` | `1XcAgLK1v64jJXrFQhc14ANzI1AcgfKNa` |
| mom_elder_happy.png | `mom_elder` | `1wHDL_LYNd-EnvMwak06TnUkivTyfuKWD` |
| mom_elder_normal.png | `mom_elder` | `1EReFX0ZOPxRk_3KDDWS_-Ibqr7fxf6ZC` |
| mom_middle_surprised.png | `mom_middle` | `1PCwBhT2lo5YI_rnyuSDJjqbtlsJ208ji` |
| mom_middle_angry.png | `mom_middle` | `1s__Q5u5NVTq7voViQ0wmlvOszPJpHj65` |
| mom_middle_sad.png | `mom_middle` | `1yeZADQRfRCMoU2-_d1VRu2oUGWq4QIIF` |
| mom_middle_happy.png | `mom_middle` | `1Lsnbt_D3TLmAgEN2FsZ_qzxX5Sf_2E44` |
| mom_middle_normal.png | `mom_middle` | `1bvrjhQXhBKtVYR8oF4R_ranilbg6IF_y` |
| chihiro_middle_worried.png | `chihiro_middle` | `1fiEGr-NJ7dTQtSB1U8kc9qGERbu4mEXU` |
| chihiro_middle_embarrassed.png | `chihiro_middle` | `1TzCbfIQNYbbSWfHSs9osACDQEdPAQi70` |
| chihiro_middle_surprised.png | `chihiro_middle` | `1Ljx3QvxW3zGNXYb9CpcRFxe0UCZG_NJf` |
| chihiro_middle_angry.png | `chihiro_middle` | `1GFfPwLiDAw8ZyhD7MMd4kZ_13thpEZqc` |
| chihiro_middle_sad.png | `chihiro_middle` | `1niGobwZ81-TUXIFcCFA2cy14UL43qNqX` |
| chihiro_middle_happy.png | `chihiro_middle` | `1tu9EfJCbOArafC3bfu9XBKFdElERrajW` |
| chihiro_middle_normal.png | `chihiro_middle` | `1Y4LsBvx_N825Uyynn_yTSH3PR44Z2KAK` |
| hinata_adult_worried.png | `hinata_adult` | `1KhnrrDWW664p03aMlW-bY9quwQulw4wa` |
| hinata_adult_embarrassed.png | `hinata_adult` | `1sfTHoY5nc-b9xdrKrV_e6Y_zJ0lAhgzv` |
| hinata_adult_surprised.png | `hinata_adult` | `1OvsUjoztzWvifSLACBuEBeWaTeg-zMsB` |
| hinata_adult_angry.png | `hinata_adult` | `1PLcY4ab3rt8LVW2PV6mkJZpLmXSNSKGE` |
| hinata_adult_sad.png | `hinata_adult` | `1Z6wwEpQX11U3U_dqw2wQPoLU7kLmmVbj` |
| hinata_adult_happy.png | `hinata_adult` | `1T0BdQqDPhp8VjuvNNxoxPFVR08BpStGq` |
| hinata_adult_normal.png | `hinata_adult` | `1kg4Wue8pmIyWIn6ObWxXe3wvw4TDoX5P` |
| hinata_child_angry.png | `hinata_child` | `1mIqcOnM8ZUn0PIzvTiRZr6pjKFxjSTuE` |
| hinata_child_happy.png | `hinata_child` | `1DAZCnqujMI89Xkbk71q6SBaallSMDay_` |
| hinata_child_normal.png | `hinata_child` | `1Wogb9M7cLLwdrlJmR5rQGAvwYY0yWB0w` |
| chihiro_adult_relieved.png | `chihiro_adult` | `1sF6jxS2KEpqhnTRHNpGvI4IN_r23u1wx` |
| chihiro_adult_worried.png | `chihiro_adult` | `1XdAvjtdxgL-jYy3Of1XnP9MFZ5F6bTLS` |
| chihiro_adult_happy.png | `chihiro_adult` | `1NPYjYEMSpeZ6uXSaFQeO_dIrt_WYNuKW` |

## 実行記録

### 2026-11-30：`renameAll` 実行（オーナーが Google Apps Script で実行）

実行後にフォルダの一覧（347件）を取り直し、ファイルIDで対応表と照合した。

| 項目 | 結果 |
|---|---|
| a 区分（45件） | 45件すべて新名になっている。旧名のまま 0件、想定外の名前 0件 |
| a 以外（301件） | すべて元の名前のまま（名前が変わったものはなし） |
| 削除・消えたファイル | 0件（実行前の346件のIDはすべて残っている） |
| 同名ファイル（重複） | 0件 |
| 新しく増えたファイル | 1件：`hinata_teen_happy.png`（実行後に追加された新規ファイル。規則どおり） |

**最終一覧（347件）**

| 区分 | 件数 |
|---|---|
| 規則に統一できたファイル | 280（もとから規則どおり 234 ＋ リネーム 45 ＋ 新規 1） |
| 対象外：全身画像 | 24（ゲームで使っていない。`<キャラ>_<年代>_full` の形のまま。`kiryu_veteran_full.png` は任意の `renameOptional` 未実行のため元の名前） |
| 対象外：表情シート・ステッカー集 | 27（1枚に複数の表情。参考素材としてそのまま） |
| 対象外：番号だけのファイル | 16（主人公の初期素材。`ref_me_…` への変更は任意の `renameOptional` 未実行のため元の名前） |

メモ：ドライブ上の日本語ファイル名は、濁点が分解された形（NFD）で保存されている。名前を文字列で比べるときは正規化してから比べること。
