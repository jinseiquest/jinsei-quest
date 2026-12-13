# じんせいクエスト：作業メモ

## 構成
- ゲーム本体：`src/index.html`（1ファイル）と `src/assets/`
- 攻略ガイド：`tools/guide_template.html`（文章）＋ `tools/build_guide.js`（ゲームからデータを読んで表を作る）→ `src/guide/index.html`
- 公開用：`python3 tools/build_site.py` が `docs/` を作り直す（GitHub Pages が公開）

## ゲームを更新したら（毎回）
1. `node tools/build_guide.js`（職業・特殊能力・称号・チャレンジなどの表は自動で最新になる）
2. 遊び方や仕様が変わったら、`tools/guide_template.html` の該当する説明と「更新履歴」を書き足す
3. `python3 tools/build_site.py`
4. `src/`・`docs/`・`tools/` をまとめてコミットして main に push

## 守ること
- 保存データのキー（`shiawase-*`・`jq-*`）は変えない。古いセーブは `migrate()` で補う
- キャラはオリジナルのみ

## 設計方針（将来の機能）
- 世代継続（子どもとして続行・資産の引き継ぎ）を実装する場合は、通常プレイの続きにせず「別モードとして選択できる形」にする（資産を引き継ぐと次の人生が簡単になりすぎるため。開発者方針）
