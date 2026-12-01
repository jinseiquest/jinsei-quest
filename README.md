# じんせいクエスト〜お金と幸せをめぐる冒険〜

生まれる家も、才能も、寿命もランダム。お金としあわせをめぐる、人生育成シミュレーションRPG。
死ぬまでに積み上げた「しあわせポイント」で人生が評価されます。

**遊ぶ：** https://martin19900513-ui.github.io/jinsei-quest/
**攻略ガイド：** https://martin19900513-ui.github.io/jinsei-quest/guide/

スマホでは、ブラウザのメニューから「ホーム画面に追加」すると、アプリのように全画面で遊べて、セーブデータも消えにくくなります。

## フォルダの中身

| フォルダ | 内容 |
|---|---|
| `src/` | ゲーム本体（`index.html` と画像・音の `assets/`） |
| `docs/` | 公開用に書き出したもの。GitHub Pages がここを公開する（手で編集しない） |
| `tools/build_site.py` | `src/` から `docs/` を作り直すスクリプト |
| `tools/build_guide.js`・`tools/guide_template.html` | 攻略ガイド（`docs/guide/`）を作るスクリプトと、その文章 |
| `design/` | キャラクター・背景・BGM の制作用プロンプト |

## 更新のしかた

1. `src/` のゲームを修正する
2. `node tools/build_guide.js` で攻略ガイドの表を最新にする（Node と Playwright が必要）。遊び方が変わったら `tools/guide_template.html` の説明と更新履歴も直す
3. `python3 tools/build_site.py` を実行して `docs/` を作り直す（Python と Pillow が必要）
4. コミットして `main` に push すると、数分でサイトに反映される

## セーブデータについて

セーブ・人生アルバム・図鑑は、遊んでいる端末のブラウザに保存されます（保存キー `shiawase-save` / `shiawase-album` / `shiawase-best` / `jq-dex`）。
