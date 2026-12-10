# Ringbellの宿命鑑定 ホームページ

Cloudflare Workers（静的アセット＋小さなWorker）で公開しているサイトです。

- `site/build.py` … 全ページを生成するスクリプト（`python3 site/build.py` → `public/` 以下に書き出し）
- `site/_base.css` … デザインの土台（色・文字・ボタンなど。design.md に準拠）。各ページにインライン化される
- `public/` … 公開されるファイル。HTMLは生成物なので直接編集しない
- `public/_redirects` … 旧サイトのURL（menu.html など）から新しいページへの転送
- `src/worker.js` … `/api/note` で note の新着記事を返す（TOPの「新着コラム」用）
- `wrangler.jsonc` … Cloudflareの設定

## 更新のしかた

1. `site/build.py` の文言を直す
2. `python3 site/build.py`
   - 特商法ページ（`legal/`）のメールアドレスはプログラムに書いていません。特商法ページを作り直すときだけ `CONTACT_EMAIL=アドレス python3 site/build.py` で実行します。指定しなければ特商法ページは今のまま残ります
3. コミットして `main` に push → Cloudflare が自動で公開

## ringbell.jp での公開（ブランチ ringbell-jp-launch）

- `SITE` は `https://ringbell.jp`。noindex は 404 ページ以外から外してある
- `wrangler.jsonc` の `routes` で ringbell.jp と www.ringbell.jp を Worker に割り当てる。ringbell.jp が Cloudflare に追加され、ネームサーバーの切り替えが済んでから main に入れる
- www.ringbell.jp と workers.dev へのアクセスは `src/worker.js` で https://ringbell.jp に 301
- 旧WordPressのURLは `public/_redirects` で新しいページへ 301
