# 前のURL（martin19900513-ui.github.io/jinsei-quest/）用の引っ越しページ

GitHub のユーザー名を jinseiquest に変えたため、前のURLのブラウザに残っているデータ（セーブ・称号・図鑑・アルバムなど）は新しいURLから読めない。
このフォルダの3ファイルを、一時アカウント `martin19900513-ui` のリポジトリ `jinsei-quest` に置いて GitHub Pages で公開すると、
前のURLを開いた人のデータを `#migrate=` に付けて新しいURLへ移動させる。受け取り側はゲーム本体の `MIG.importData`（今のデータに足して引き継ぐ）。

- `index.html`：引っ越しページ（404.html は同じ内容。前のURLの別のページを開いた人にも出す）
- `sw.js`：前のゲームが残した service worker を片付ける（データは消さない）

みんなの引き継ぎが終わったら、一時アカウントは削除してよい。
