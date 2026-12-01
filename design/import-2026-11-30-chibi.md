# ちびシート基準の作り直し画像 取り込み記録（2026-11-30）

`remake-list-v2.md` の×判定・△判定・シートなし推奨分のうち、ドライブに保存された作り直し画像 **212枚** を取り込みました。

- ゲーム内のファイル：`assets/chara/<フォルダ>/bust_<表情>.webp`（立ち絵）と `icon_<表情>.webp`（アイコン、立ち絵から自動作成）
- 同じ名前のファイルを上書きしています（新しい表情の追加はありません）。取り込み前の全画像は作業用の控えに保存済み。
- ドライブの `kiryu_middle_*` は、ゲームでは桐生さんのベテラン期 `kiryu_veteran` です。
- me_child の2枚と mob1〜mob4 はドライブの新規ファイルです。

## そろえ方

- 512×512 の中で、画像の下端をそろえ、顔の中心を左右の真ん中に置きました。
- 同じフォルダ（同じキャラ・同じ年代）の中では、頭の幅を同じにしています。
- 一部の表情だけ差し替えたフォルダ（hinata_child・me_child・ren_teen）は、残したシートどおりの表情に頭の幅を合わせています。
- 頭のてっぺんが上の基準線（大人 60px・子ども 80px）より上に出るものは、胴体の下を切って下げています。
- hinata_adult と mom_middle は、前後の年代と並べると顔が小さく見えたため、少し大きくしています。

## 取り込んだファイル

### ×判定（117枚）

| フォルダ | 枚数 | 表情 |
|---|---|---|
| `hinata_child` | 7 | angry / determined / embarrassed / excited / happy / normal / worried |
| `hinata_teen` | 9 | angry / determined / embarrassed / excited / happy / normal / sad / surprised / worried |
| `hinata_adult` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `hinata_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `hinata_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `ren_adult` | 3 | determined / smug / worried |
| `ren_middle` | 8 | angry / determined / happy / normal / sad / smug / surprised / worried |
| `ren_elder` | 5 | happy / normal / sad / surprised / worried |
| `chihiro_adult` | 10 | angry / determined / embarrassed / excited / happy / normal / relieved / sad / surprised / worried |
| `chihiro_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mom_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `kiryu_veteran` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `kiryu_elder` | 5 | happy / normal / sad / surprised / worried |
| `aoi_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `aoi_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `nanase_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `nanase_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |

### △判定（11枚）

| フォルダ | 枚数 | 表情 |
|---|---|---|
| `me_child` | 2 | exhausted / worried |
| `ren_teen` | 2 | smug / worried |
| `chihiro_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |

### シートなし・推奨分（84枚）

| フォルダ | 枚数 | 表情 |
|---|---|---|
| `dad_middle` | 4 | happy / normal / sad / worried |
| `dad_elder` | 4 | happy / normal / sad / worried |
| `kid_child` | 5 | angry / excited / happy / normal / sad |
| `kid_teen` | 5 | angry / excited / happy / normal / sad |
| `kid_adult` | 5 | angry / excited / happy / normal / sad |
| `mob1` | 6 | determined / embarrassed / excited / normal / relieved / worried |
| `mob1_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mob1_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mob2` | 6 | determined / embarrassed / excited / normal / relieved / worried |
| `mob2_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mob2_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mob3` | 6 | determined / embarrassed / excited / normal / relieved / worried |
| `mob3_middle` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mob3_elder` | 7 | angry / embarrassed / happy / normal / sad / surprised / worried |
| `mob4` | 1 | determined |

## 取り込まなかったもの（ご指示どおり）

- `ren_univ_*`、`ren_adult` の normal / happy / sad / angry / surprised（ドライブの新版）、`hinata_child` の sad / surprised
- scammer / doctor / master / angel / scout / gentleman の各ファイル

## 残っているもの

- `mob4`（真央）：determined 以外の19枚は旧い絵柄のまま（後日取り込み予定）
- ~~`mob1`〜`mob3` の若い年代の happy / sad / angry / surprised：今回の対象外のため旧版のまま~~
  - **訂正（2026-12-01）：** この記述は誤りでした。`mob1`〜`mob4` の若い年代には、happy / sad / angry / surprised の画像は**もともと存在しませんでした**。`manifest.json`（と `index.html` の `CHARA_ASSETS`）で、happy→excited、sad→worried、surprised→worried、angry→determined の絵を代わりに表示していました。2026-12-01 に4人×4表情＝16枚を新しく作って取り込み、代用をやめました（`import-2026-12-01.md`）。

## ドライブのファイルID

<details><summary>212件</summary>

| ドライブのファイル名 | ID |
|---|---|
| hinata_child_angry.png | `1mIqcOnM8ZUn0PIzvTiRZr6pjKFxjSTuE` |
| hinata_child_determined.png | `1ID5pgocY-Xfe1O3f5mk92wyqR99xYH-2` |
| hinata_child_embarrassed.png | `1oQH_CTjDCBWcWbIqHdZjL8_Kj991yDIQ` |
| hinata_child_excited.png | `1K1wcZGcPx8O1z_32zHYeBLWv7Rc6Oj5C` |
| hinata_child_happy.png | `1DAZCnqujMI89Xkbk71q6SBaallSMDay_` |
| hinata_child_normal.png | `1Wogb9M7cLLwdrlJmR5rQGAvwYY0yWB0w` |
| hinata_child_worried.png | `1kuhaEnPbmtzCP0eNS8ZWZFd_b7oRXV_O` |
| hinata_teen_angry.png | `1UjSHzmn40ZLBSlPua8d3VU2aGU_UA5v8` |
| hinata_teen_determined.png | `1T1YV59BN68byUe1ODNeEqLNq-w6JxkSm` |
| hinata_teen_embarrassed.png | `12zN039HUU-sNyesZJ0M5gTb6km9zi0oO` |
| hinata_teen_excited.png | `1grwkkCgx92N7LMYp-vlNNiwZJz3Vo7Un` |
| hinata_teen_happy.png | `1oxBNMrDMt-Qj-ZutVmw5rOjCTXShtOZ0` |
| hinata_teen_normal.png | `1ExcqfeSdFJ7bxOixid-pRHTHo7hBj4Be` |
| hinata_teen_sad.png | `1i2_LI4kqSQ6kUrccxHRE0-RR6CjUWmCz` |
| hinata_teen_surprised.png | `1NLKi6dv78doyV7iG4P6cjskcnLOenkvj` |
| hinata_teen_worried.png | `1-9dkyYsn1lt25fmaghvfyC9PkYYuVN3y` |
| hinata_adult_angry.png | `1PLcY4ab3rt8LVW2PV6mkJZpLmXSNSKGE` |
| hinata_adult_embarrassed.png | `1sfTHoY5nc-b9xdrKrV_e6Y_zJ0lAhgzv` |
| hinata_adult_happy.png | `1T0BdQqDPhp8VjuvNNxoxPFVR08BpStGq` |
| hinata_adult_normal.png | `1kg4Wue8pmIyWIn6ObWxXe3wvw4TDoX5P` |
| hinata_adult_sad.png | `1Z6wwEpQX11U3U_dqw2wQPoLU7kLmmVbj` |
| hinata_adult_surprised.png | `1OvsUjoztzWvifSLACBuEBeWaTeg-zMsB` |
| hinata_adult_worried.png | `1KhnrrDWW664p03aMlW-bY9quwQulw4wa` |
| hinata_middle_angry.png | `1qoB45cdKHDrpVzsj2HKm3S2dIZvky4Cx` |
| hinata_middle_embarrassed.png | `1idpvwbkkV0QZXfeORmI3gOarUdZzigQj` |
| hinata_middle_happy.png | `1GQmJbbX4NnQ4RiUFhvjG36VlbSSDM0N7` |
| hinata_middle_normal.png | `12-AKf8Mrk7E69ASYVTtCyNfjX24mfZLF` |
| hinata_middle_sad.png | `1p5ELBol6_eQOp2GX2gTkRLTo_2khIQ0_` |
| hinata_middle_surprised.png | `1pBMkQEx9O-AlGnXYL1EUbGUztfLhuy63` |
| hinata_middle_worried.png | `1RyVgLPQFXJZwbb6Tt4uRbMkNHygXnadI` |
| hinata_elder_angry.png | `1RNmwywjOwbToSGCh6IF2juDOKVJGtgz5` |
| hinata_elder_embarrassed.png | `1PAHNjoNba87aTTBXGiYSbyQdzkBCRUVa` |
| hinata_elder_happy.png | `1ikzS12EU3wfIEvzRF8db2Tg1M895HIq7` |
| hinata_elder_normal.png | `1iygM6JK1jfpX1wBZWN8z6QRl3yD5Ellc` |
| hinata_elder_sad.png | `1gnYwieZrnqJMiJozjOiyxTxwx7cnrXGt` |
| hinata_elder_surprised.png | `16E8IJ8j8u_R6Rpg3ej2yRMz6U2CzFShy` |
| hinata_elder_worried.png | `1mleEmiSnivF3o4y5m-6vzMf77_hNh1ru` |
| chihiro_elder_angry.png | `14mTR8fnbfU0sfa25qQAbfackBBecCMdr` |
| chihiro_elder_embarrassed.png | `1575IJ4WfbgUgDj-aJ1aJm-laKus2bYf7` |
| chihiro_elder_happy.png | `1ZOqM_Yb9ybQ2tKupz_9bevYbNuoxwV49` |
| chihiro_elder_normal.png | `1e4_L4xo_vhUGCDakFHqPgqXexdGbiUJb` |
| chihiro_elder_sad.png | `15pav6pILjYRYiYwzKirFJN2ituJMVYRD` |
| chihiro_elder_surprised.png | `19cdRRNRjElQnMYY0LhLenh-jUVVxZ7-B` |
| chihiro_elder_worried.png | `1SAOx1aDeYoIumGdtxkzqS92P6ndGGE8K` |
| mom_middle_angry.png | `1s__Q5u5NVTq7voViQ0wmlvOszPJpHj65` |
| mom_middle_embarrassed.png | `16c-KF0tOxs2kjBf1HR58bWM5GPuPg7sK` |
| mom_middle_happy.png | `1Lsnbt_D3TLmAgEN2FsZ_qzxX5Sf_2E44` |
| mom_middle_normal.png | `1bvrjhQXhBKtVYR8oF4R_ranilbg6IF_y` |
| mom_middle_sad.png | `1yeZADQRfRCMoU2-_d1VRu2oUGWq4QIIF` |
| mom_middle_surprised.png | `1PCwBhT2lo5YI_rnyuSDJjqbtlsJ208ji` |
| mom_middle_worried.png | `1zSEO8BdNGb8fmqOgMx-mWMSr-Y4JIvkX` |
| aoi_middle_angry.png | `13OSsEiVUPZEZtcqWumnMbfdE6d5DaLJu` |
| aoi_middle_embarrassed.png | `1-seeBW9s_BM2OkQzgojMJsaJsG8DCNNx` |
| aoi_middle_happy.png | `1WLmA8eRFhK_dEeXzV0uI119P0222Umax` |
| aoi_middle_normal.png | `1hEHqzugEbxKg68Ixr2-ED-QmjUvh20LK` |
| aoi_middle_sad.png | `1vV1rSbb5zb_QOeontO6Xv_B6nSBWJRRQ` |
| aoi_middle_surprised.png | `1nShQKmelbXRD7ckWCsl1rXZIoojgRjiJ` |
| aoi_middle_worried.png | `1vaLhOqgIvV8hwoGoDh_jgCfssWIKc1qb` |
| aoi_elder_angry.png | `1nLVXAEkMsizp1GxLbZRKmgZ6YzAazgFX` |
| aoi_elder_embarrassed.png | `1hpbjqNzrPZlHwWv-BqgWASx03P8_pPMe` |
| aoi_elder_happy.png | `1SaHh6UnKLT1hOHfTgUqkovoSBdgQmOQp` |
| aoi_elder_normal.png | `1e3CCCkSqQZ3dkdjTqfFfm_WXvu848DMs` |
| aoi_elder_sad.png | `1m_jIDUW5QRanlBBWg8gW7dyMs4iY7dWG` |
| aoi_elder_surprised.png | `1QWIQjN7b98zOYYaokz5YCpqNznbobnPL` |
| aoi_elder_worried.png | `10Ayg_Jh1R2wmklMJh7Ig3AkGIt9hPPjw` |
| nanase_middle_angry.png | `1CdmbRS9EAPqidHvzHF-keLcD-Zg_IEdO` |
| nanase_middle_embarrassed.png | `1_5Lvwnpev5Bd5HGmLY9eviRpBXuuHODR` |
| nanase_middle_happy.png | `1-qHnzHbdQsvUAlntfHD6JRaJkUIoL0iz` |
| nanase_middle_normal.png | `1UAuyVEj2HGz_rACCvaQiCT42uR4TVe7l` |
| nanase_middle_sad.png | `1g11tkLBCo0_7rkn9gq2l45USP4kMnDVn` |
| nanase_middle_surprised.png | `1M15cgltK5itCNv0BX4ZDOPwRpbnWZ2QJ` |
| nanase_middle_worried.png | `1Fk0Ox_Zn5L5ArnF7QpLtReAPlQZ7npl5` |
| nanase_elder_angry.png | `1hSZ6Xv4CLsuJpYv0rTg0N19D7j6dWrB2` |
| nanase_elder_embarrassed.png | `1QEcGxqGskwU_ea7LDs5WJ_ottIaHboiv` |
| nanase_elder_happy.png | `1qn-hgXzcgUnP4zSImqhc6TwFbazFgMpI` |
| nanase_elder_normal.png | `1rW8ryqS3_brQG3lxnc8PV1c7YszvedSe` |
| nanase_elder_sad.png | `1-abi8KVqRb24BPBoP3p-kAA2KS8agMNb` |
| nanase_elder_surprised.png | `1nrI1DNJuMUSRdzt0kaL1LE-2A5z5YSao` |
| nanase_elder_worried.png | `183Ghz2EchjgDu_kqtG2-MFwjhL2tz9EU` |
| chihiro_middle_angry.png | `1GFfPwLiDAw8ZyhD7MMd4kZ_13thpEZqc` |
| chihiro_middle_embarrassed.png | `1TzCbfIQNYbbSWfHSs9osACDQEdPAQi70` |
| chihiro_middle_happy.png | `1tu9EfJCbOArafC3bfu9XBKFdElERrajW` |
| chihiro_middle_normal.png | `1Y4LsBvx_N825Uyynn_yTSH3PR44Z2KAK` |
| chihiro_middle_sad.png | `1niGobwZ81-TUXIFcCFA2cy14UL43qNqX` |
| chihiro_middle_surprised.png | `1Ljx3QvxW3zGNXYb9CpcRFxe0UCZG_NJf` |
| chihiro_middle_worried.png | `1fiEGr-NJ7dTQtSB1U8kc9qGERbu4mEXU` |
| ren_adult_determined.png | `1ijKKihRQqA9VHPD6ZrIPEXw_J0lIv5C4` |
| ren_adult_smug.png | `1c-bqyTEmRIXL0qGiIHCKnsCxUI8hNyB8` |
| ren_adult_worried.png | `1r3B7OCbjfetAlg057lqX5vFvmFw1_PuP` |
| ren_middle_angry.png | `1y6-yXBUcgC2qAyp4kwVJ9pINqboFiKg6` |
| ren_middle_determined.png | `1vCqKEU-vUG66H3tAykQn2dEStpevx2lR` |
| ren_middle_happy.png | `177jljnl9BkPHpLy4-r2wJxnJSY0D4Cvq` |
| ren_middle_normal.png | `1czhFx2DbLHFUzlppsMjeBff4nwbBrGbh` |
| ren_middle_sad.png | `142mdggTntNO-sauOc84ZXBOhdnwxWaK-` |
| ren_middle_smug.png | `1NOEEeqZA2dwlWyg2gjqagR1Q-z04nyPZ` |
| ren_middle_surprised.png | `1w8KSU2a7E4uJuiRWLiTg-6sETtm-dhi-` |
| ren_middle_worried.png | `1Xl8omnkFhYe-LwWfm-p5ppm4gfuSnk6m` |
| ren_elder_happy.png | `1RvOmhK60Mp0xyeok-eq-osQfJd24qDd8` |
| ren_elder_normal.png | `1qcIij0bcgvEY1hqfBptnqDUbpAVl6tdA` |
| ren_elder_sad.png | `14ejmkHgmgFQ0T4l7DYWCOA6xcwt62uzt` |
| ren_elder_surprised.png | `1MNWX_mh4526C72l4dBxNORTFNSWmc38v` |
| ren_elder_worried.png | `1yv1nRj7x-qjhNWbzQlX8hVtF7LNI-QD-` |
| chihiro_adult_angry.png | `1MXWKkU8CRjzrVwTjlCIKTrr1UrffRDlT` |
| chihiro_adult_determined.png | `1ICMqzskY7MERLrVyofErUSHM4oEdbLOm` |
| chihiro_adult_embarrassed.png | `1U3cN49HNySLz8ryZOipQn1vRC-r8kV7n` |
| chihiro_adult_excited.png | `1K7wiHLBDvdzmnAKz0SKXBnFEO5XajE47` |
| chihiro_adult_happy.png | `1NPYjYEMSpeZ6uXSaFQeO_dIrt_WYNuKW` |
| chihiro_adult_normal.png | `1gxW0iYpZupe1XAC0RkPMiPauJ_FXlJIY` |
| chihiro_adult_relieved.png | `1sF6jxS2KEpqhnTRHNpGvI4IN_r23u1wx` |
| chihiro_adult_sad.png | `13JzQmNfDEHJoapyVwpEWx15vxKbVdne2` |
| chihiro_adult_surprised.png | `1T15P5Wh_7r7zmeAPfJ2ZeoOxNuMwp9vC` |
| chihiro_adult_worried.png | `1XdAvjtdxgL-jYy3Of1XnP9MFZ5F6bTLS` |
| kiryu_middle_angry.png | `1z8NS4tIvSZNMhBtxA4RxDoERHsCIrohl` |
| kiryu_middle_embarrassed.png | `11JbVfuM1b84tCJEVTxqDLV-ZOuaQGtwl` |
| kiryu_middle_happy.png | `1kpzaatNWiu3SOd2sFyKfo6ACXTrf-T9-` |
| kiryu_middle_normal.png | `1ijcV5HzteYWbFqd7k0XoQVaUrON3GJLd` |
| kiryu_middle_sad.png | `17MUMP9wpQuj3G303XyBei4R4nmvhT3Si` |
| kiryu_middle_surprised.png | `19YgQ9mGR2RynnQc1QiuPC4-aYYMz53YO` |
| kiryu_middle_worried.png | `1v9yFnVYx8B5P1XyOiNdWWzxAsxjmlL7l` |
| kiryu_elder_happy.png | `1a1DEuxay_4nwk-NBqEII-NisVQA6utoB` |
| kiryu_elder_normal.png | `1ZKvI286vhX4ug0BkCZurfBk0gQ9M2mnN` |
| kiryu_elder_sad.png | `1JN8iOnFMHQhWzne6QB2-OtSQhwe7tbJC` |
| kiryu_elder_surprised.png | `1EiDj2FsgS1EJZAgQ69FwYdgjFVgxjkWE` |
| kiryu_elder_worried.png | `1WL4OXeALuNUNzLyly0oTSvFM35YIb_qo` |
| me_child_exhausted.png | `1_I9xKXqmwwNq0coHF9Y3srjmRA9dSemv` |
| me_child_worried.png | `1tHOykC3KfY68bgL_Aq-l9u0Vk62-Zet2` |
| ren_teen_smug.png | `1Peq5Orjkt1ed51qoiVJj-79qabF8_klp` |
| ren_teen_worried.png | `13X9KMrNl45RI3nrIvytGldJ8UCl6bLfL` |
| dad_middle_happy.png | `1nlEqTKp4aUxVi7zKL1jfE_173kBz8Yhk` |
| dad_middle_normal.png | `1xN5zB6vTZdB72Myj4xpCnp9xZLSJb32B` |
| dad_middle_sad.png | `1yw_qpIqRb_CpRTGumtGZ4mZ7eukhYJrj` |
| dad_middle_worried.png | `1jUG0cQB0vp3028c6MLGMR1s93UemIcg_` |
| dad_elder_happy.png | `1Z5C9kEcgZicXWU1Sv28i8143_CSyn7P-` |
| dad_elder_normal.png | `1ULtGULVLcg1knbZ6i9DCururQA1fpb8x` |
| dad_elder_sad.png | `1-vEVcIHmtm_POWWmJpt_at3mibR-V0_v` |
| dad_elder_worried.png | `16EmWH7vEr19igK69apw4pXTN0VwKyY2g` |
| kid_child_angry.png | `1WbJnvvi1YW_liKseXSF-5UFEvUr3SBn3` |
| kid_child_excited.png | `11mqRy_PQXsUdvgjIRXLgSqMaMtYm7Egk` |
| kid_child_happy.png | `1ob89VGPA7LrQibvDyGzgzZHfxhG7eq65` |
| kid_child_normal.png | `17ULLwXBJ5lBXIw-8RsujUIibInE6Yz1w` |
| kid_child_sad.png | `1x4U4ddR3p3Qj7CScyKnuhnzpEWievodJ` |
| kid_teen_angry.png | `11yXSfsLCysLpepXqHqrBMqr4CB5BzXpD` |
| kid_teen_excited.png | `1reLsbknN_vuEGyMYOrVFgjrcSJI6tCew` |
| kid_teen_happy.png | `1wrZ7UaPtHyN4dhZHgplOtYwrSPSyOShh` |
| kid_teen_normal.png | `1Ee8Vld3H_WxKVgnGbBdSAOFvoGU8N54w` |
| kid_teen_sad.png | `1x75Rco_uzAqEH_ziaQlKzDI66PS7cSQp` |
| kid_adult_angry.png | `1O8tX80LoR5bL6AtahmB8cVI1gkm7Uyd3` |
| kid_adult_excited.png | `1APRooA6mjGaZ_vgyT9xAVoka8PSiW8z9` |
| kid_adult_happy.png | `1CXSPcFfULkr7FzJL17x251NRdwkUZjGX` |
| kid_adult_normal.png | `1eIX8fU_9xBf9clo1bNPHpm6Q9RIEvL_z` |
| kid_adult_sad.png | `19zeA3cuh3sNjS09vo9Zct6Wp6t6yKHYj` |
| mob1_determined.png | `1x0NsIEcSywOtgU1oRFfHE_e-HnsNBl8N` |
| mob1_embarrassed.png | `1Kr69nCCDkV5BgfpGtGLI9mvIB51UzB6n` |
| mob1_excited.png | `1rPsm8jcm_P4QqA7q26LdCBJdLBx10C8q` |
| mob1_normal.png | `19zmL7I8Cnk3dTK6yeODguRW_p4J9rIEf` |
| mob1_relieved.png | `1SerjZPDqe9WAP2TfaNlsgLZhlF5MgGLC` |
| mob1_worried.png | `1Eu2-jf7-X6sL9a-v8iUbSvERsWEgHk23` |
| mob1_middle_angry.png | `1IFy8LiDZb9QmveumBXhspIzI4IRgr0Xk` |
| mob1_middle_embarrassed.png | `1hA3-I6jl12IAUlvUg9kDebN6ztJCyhyr` |
| mob1_middle_happy.png | `1l7qs7MAoElZq-WqHIOBn9crz3e1MEfu9` |
| mob1_middle_normal.png | `1mvXNbbupgeKIqbqeRRwIXnMkoKm0UuBg` |
| mob1_middle_sad.png | `1X2ZwkzuA9V6sm1IjeRm3Nl8hnnkRJ8SQ` |
| mob1_middle_surprised.png | `1BbVF3tYFw9nvms5666DN_GdfUmuzjE31` |
| mob1_middle_worried.png | `15AHdLnxKRx_K_uzZ_6qKx4uRk6pxDeIT` |
| mob1_elder_angry.png | `1EUgmw9sx4KDIwUCG-Vxq85Efr0l_7EuT` |
| mob1_elder_embarrassed.png | `1vinKXKvowcraUOU-BW-iC_f5KKlQOs1T` |
| mob1_elder_happy.png | `1SKVY7mVPpDPrAfbqhh7TT2IpyQcNrVgs` |
| mob1_elder_normal.png | `1F7HV7ShhKs5LKrn679C99Pv80_d7ClIF` |
| mob1_elder_sad.png | `12Pafa7pFUz8WwwlQD_axY93a6lfcQ27S` |
| mob1_elder_surprised.png | `1Yooby2OkCBVMQJfbzArPZvwiUfo7v6sx` |
| mob1_elder_worried.png | `1K8d7iOpVGGw5p82PepMIrZitXJkX6eNX` |
| mob2_determined.png | `197Ph9B96XYA1h9AkgjR5s8KBLuOIwGsP` |
| mob2_embarrassed.png | `1LE4H7AzBytwFopidJLdhEgL2wV-OSR5D` |
| mob2_excited.png | `1IKVdf-udFdMeFhi5Pi_ORKupLoJkAJCF` |
| mob2_normal.png | `10zf311PX6b39k3CBY8yKRiAskI-PRCXO` |
| mob2_relieved.png | `1MnfymAYssS1HfWBN8kpjDOH1V_zyYZJT` |
| mob2_worried.png | `10aH03rjXOgP0f-hYtf2GD3f64zUzMdn6` |
| mob2_middle_angry.png | `1Mg98xGOc_FiViSrEtvwE25ttYK3TWjAE` |
| mob2_middle_embarrassed.png | `1M7FFE8Jii2TR5IThywSKl9lr-Getc0cs` |
| mob2_middle_happy.png | `1Mzmce0R44dAcIlszDredFbdIzlxOVCzd` |
| mob2_middle_normal.png | `1mk2zEVZM_iyihDWNeS84rB47AauW1xs5` |
| mob2_middle_sad.png | `1e1Q3Y_6k9zUdg0TTGiukoWIravWvowLs` |
| mob2_middle_surprised.png | `1-T54uGEok7If3Kuk1DP9_E552xI08J92` |
| mob2_middle_worried.png | `1j1_eH2dAEHIJV9FhYFa8K0eVXbNDleS4` |
| mob2_elder_angry.png | `1kM2lnPWWZ73YTZO4sJiVeZNMBFvrjJat` |
| mob2_elder_embarrassed.png | `1yTSnuzoYE_vgIpr-xXDj8FU1pCztGcys` |
| mob2_elder_happy.png | `1DaRUT8cFpCHzUmZBjJ1pfiaeCUc5bJed` |
| mob2_elder_normal.png | `1SKHYlXJSpX1A04PRg8v_lCvHMTUh92Gq` |
| mob2_elder_sad.png | `13XBsgQyRIGKeVZSRocDbk3uTqwvtbVhL` |
| mob2_elder_surprised.png | `1YyKshiRroRCkFnnb2rSe7vq8GF1wjIjo` |
| mob2_elder_worried.png | `1tedICqUlLrKqt96IC5CaLQdv9-EUsPBm` |
| mob3_determined.png | `1nvg1BqVw6YxvbCSLZG9By0vSKu7LpKCb` |
| mob3_embarrassed.png | `1HUe2F2fgsNl1zArsw9I6FyZkLj1YMa8D` |
| mob3_excited.png | `1jjeajFLXqmCfN2o6VhufTUtj_sZK7rqb` |
| mob3_normal.png | `1GXfdtBF9IDQZ-5KLssQ1U-JF9zu8elVq` |
| mob3_relieved.png | `1RrYNOuekXFMTJ3l3rwPyHh6xjgTfNxon` |
| mob3_worried.png | `1Mgnz5vtnJZI5F4jksAl3eiwqCJWbxLiw` |
| mob3_middle_angry.png | `1POx1ifUeUKtIqAXz2WAlxpeE27TJN5ho` |
| mob3_middle_embarrassed.png | `1g5JU1BjeD8BZp40PjenI2MW_uaCwVfzE` |
| mob3_middle_happy.png | `1HnNzD4Zp8hLhot1bLJrlgWdjPAfn8tc5` |
| mob3_middle_normal.png | `1UotoehbImyFArG1cO9otpec08cH7EkxT` |
| mob3_middle_sad.png | `15GUJAHazAVBTpy9Mdp2GHzNy_FkUZ0oe` |
| mob3_middle_surprised.png | `1gUcbDhh0YNYw51Oad67Gbi-hwxgJHkYe` |
| mob3_middle_worried.png | `1aA8O224ZyJ0WqIwQYaEbYw3L1vi7yPpQ` |
| mob3_elder_angry.png | `1dmTIgTqtXgx1xAT5AgLrkeeePw0pn8G3` |
| mob3_elder_embarrassed.png | `1zdMbHyHhe4ESKJX54bk7-Ie20-buomnU` |
| mob3_elder_happy.png | `1Uw0T3a0lda_LgsBVldSMvp_0HaQHTY3U` |
| mob3_elder_normal.png | `1giOEl5zN8NrCTMme3POpKlJpMOX1nk6K` |
| mob3_elder_sad.png | `1UVpVe4JHJmmzaKV6__PVYjIcqPH-UMvu` |
| mob3_elder_surprised.png | `1Byutt8J_2-xcAqT8SaMAhQDIAFUXWajK` |
| mob3_elder_worried.png | `1yqoSUZYo1bT4h2w40WbIOXCHWs1RBhVy` |
| mob4_determined.png | `1DXyJDHcmUnWwa8LfmUCfsUI9f8RpnUXv` |

</details>
