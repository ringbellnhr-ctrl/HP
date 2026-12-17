-- 肌ラウンジ 回数券アプリのデータベース（Cloudflare D1 / SQLite）
-- 何度実行しても壊れないよう IF NOT EXISTS にしてある

CREATE TABLE IF NOT EXISTS customers (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  name       TEXT NOT NULL,
  kana       TEXT NOT NULL DEFAULT '',
  phone      TEXT NOT NULL DEFAULT '',
  memo       TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL
);

-- 回数券。発行した時点の名前・回数・金額・特典をそのまま残す
-- （あとで券の種類や値段を変えても、発行済みの券は変わらない）
CREATE TABLE IF NOT EXISTS tickets (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  token       TEXT NOT NULL UNIQUE,          -- お客さま用URLの鍵（推測できない乱数）
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  type_code   TEXT NOT NULL,
  title       TEXT NOT NULL,
  menu        TEXT NOT NULL,
  total       INTEGER NOT NULL,
  price       INTEGER NOT NULL,
  issued_on   TEXT NOT NULL,                 -- YYYY-MM-DD（日本時間）
  expires_on  TEXT NOT NULL,                 -- この日まで使える
  benefit     TEXT NOT NULL DEFAULT '',
  status      TEXT NOT NULL DEFAULT 'active', -- active / void（無効）
  created_at  TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_tickets_customer ON tickets(customer_id);

-- 回数券の使用（もぎり）記録。取り消したものは undone = 1
CREATE TABLE IF NOT EXISTS uses (
  id        INTEGER PRIMARY KEY AUTOINCREMENT,
  ticket_id INTEGER NOT NULL REFERENCES tickets(id),
  used_at   TEXT NOT NULL,                   -- ISO 8601（UTC）
  undone    INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS idx_uses_ticket ON uses(ticket_id);
CREATE INDEX IF NOT EXISTS idx_uses_used_at ON uses(used_at);

-- ホームケア（化粧品）の購入記録
CREATE TABLE IF NOT EXISTS purchases (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  customer_id  INTEGER NOT NULL REFERENCES customers(id),
  purchased_on TEXT NOT NULL,                -- YYYY-MM-DD（日本時間）
  amount       INTEGER NOT NULL,
  memo         TEXT NOT NULL DEFAULT '',
  created_at   TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_purchases_customer ON purchases(customer_id);
CREATE INDEX IF NOT EXISTS idx_purchases_on ON purchases(purchased_on);

-- 購入した商品の内訳（1回の購入に複数の商品）
CREATE TABLE IF NOT EXISTS purchase_items (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  purchase_id INTEGER NOT NULL REFERENCES purchases(id),
  product_id  TEXT NOT NULL,
  name        TEXT NOT NULL,
  price       INTEGER NOT NULL,
  qty         INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_purchase_items_purchase ON purchase_items(purchase_id);
