# 肌ラウンジ 回数券アプリ

ホームページ（親フォルダ）とは別の Cloudflare Worker です。データは Cloudflare D1 に保存します。

## できること
- お客さまの登録、検索、メモ
- 回数券の発行（種類・値段・期限は `src/config.js`）。発行すると、お客さま専用のURLができる
- お客さまの回数券ページ：残り回数、有効期限、QRコード、特典、利用履歴
- もぎり：ログインしたスタッフのスマホの**標準カメラ**でQRを読む → 開いたページで「1回使う」
  - 二度押し防止あり。間違えたら「直前の使用を取り消す」
- 期限の延長、無効化（返金・発行ミス）
- ホームケア（化粧品）の購入記録と、月別グラフ
- ダッシュボード：通っている人数（直近30日に利用か購入があった人）、今月の化粧品購入額、期限が近い回数券

## 最初の公開（1回だけ）
```
cd ticket
npm install
npx wrangler login
npx wrangler d1 create skin-lounge-ticket   # 表示された database_id を wrangler.jsonc に書く
npm run db:init                              # 表を作る
npx wrangler secret put ADMIN_PASSWORD       # 管理画面のパスワード（長めに）
npm run deploy
```
公開されたURLの `/admin` を開き、パスワードでログインします。
スタッフのスマホは、**カメラでQRを読んだときに開くブラウザ（iPhoneならSafari）でログイン**しておきます（30日間有効）。

## 手元で試す
```
echo 'ADMIN_PASSWORD=test-pass' > .dev.vars
npm run db:init:local
npm run dev        # http://localhost:8787/admin
```

## 回数券の種類を変える・足す
`src/config.js` の `TICKET_TYPES` を書き換えて `npm run deploy`。発行済みの券は発行時の内容のまま変わりません。

## 化粧品の商品を変える・足す
`src/config.js` の `PRODUCTS` を書き換える。`main: true` を付けた商品が「主力」として一番上に出ます。
過去の購入記録は、記録した時点の商品名と金額のまま残ります。
