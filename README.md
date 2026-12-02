# Ringbellの宿命鑑定 ホームページ

Cloudflare Workers（静的アセット）で公開する静的サイトです。

- `public/` … 公開されるファイル（HTML・CSS・画像）
- `wrangler.jsonc` … Cloudflareの設定
- `build.py` … 共通のヘッダー/フッターを含めて `public/*.html` を生成するスクリプト（`python3 build.py`）
- `preview/` … デザイン確認用のスクリーンショット（git管理外）

## Cloudflareでの公開（GitHub連携）

1. Cloudflareダッシュボード →「Workers & Pages」→「作成」→「GitHubからインポート」
2. このリポジトリを選択
3. ビルドコマンドは空欄、デプロイコマンドは `npx wrangler deploy`
4. デプロイ後、`ringbell-kantei.<アカウント名>.workers.dev` で表示されます

## 独自ドメイン（ringbell.jp）

ドメインのDNSをCloudflareで管理したうえで、Worker の「設定」→「ドメインとルート」→「カスタムドメイン」で `ringbell.jp` を追加します。
