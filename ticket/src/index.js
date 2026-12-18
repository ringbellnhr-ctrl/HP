// 肌ラウンジ 回数券アプリ（Cloudflare Worker + D1）
//
// お客さま：/t/<token>  … 自分の回数券（残り回数・期限・QR・利用履歴）
// スタッフ：/admin      … ダッシュボード、顧客、回数券の発行、化粧品の購入記録
// もぎり   ：スタッフがログインしたスマホの標準カメラでお客さまのQRを読む
//            → 同じ /t/<token> が開き、スタッフにだけ「1回使う」ボタンが出る
import qrcode from "qrcode-generator";
import { TICKET_TYPES, GOALS, PRODUCTS } from "./config.js";

// ---------- 小道具 ----------
const esc = (v) =>
  String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const yen = (n) => `${Number(n || 0).toLocaleString("ja-JP")}円`;
const nowIso = () => new Date().toISOString();
const jstDate = (d = new Date()) => new Date(d.getTime() + 9 * 3600e3).toISOString().slice(0, 10);
const jstDateTime = (iso) => {
  const d = new Date(new Date(iso).getTime() + 9 * 3600e3).toISOString();
  return `${d.slice(0, 10).replace(/-/g, ".")} ${d.slice(11, 16)}`;
};
const dot = (ymd) => String(ymd || "").replace(/-/g, ".");
const jpDate = (ymd) => {
  const [y, m, d] = String(ymd).split("-").map(Number);
  return `${y}年${m}月${d}日`;
};
function addMonths(ymd, months) {
  const [y, m, d] = ymd.split("-").map(Number);
  const t = new Date(Date.UTC(y, m - 1 + months, 1));
  const last = new Date(Date.UTC(t.getUTCFullYear(), t.getUTCMonth() + 1, 0)).getUTCDate();
  t.setUTCDate(Math.min(d, last));
  return t.toISOString().slice(0, 10);
}
const addDays = (ymd, days) => {
  const t = new Date(`${ymd}T00:00:00Z`);
  t.setUTCDate(t.getUTCDate() + days);
  return t.toISOString().slice(0, 10);
};
const isYmd = (s) => /^\d{4}-\d{2}-\d{2}$/.test(s || "");
const toInt = (s) => {
  const n = Number(String(s ?? "").replace(/[,，円\s]/g, "").replace(/[０-９]/g, (c) => String.fromCharCode(c.charCodeAt(0) - 0xfee0)));
  return Number.isInteger(n) ? n : NaN;
};
function randomToken() {
  const b = crypto.getRandomValues(new Uint8Array(16));
  return btoa(String.fromCharCode(...b)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
const redirect = (to) => new Response(null, { status: 303, headers: { Location: to } });

// ---------- ログイン（パスワード1つ＋署名付きクッキー） ----------
const COOKIE = "sl_session";
const SESSION_DAYS = 30;
const enc = new TextEncoder();

async function hmacHex(key, msg) {
  const k = await crypto.subtle.importKey("raw", enc.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, enc.encode(msg));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
async function sameText(a, b) {
  const [x, y] = await Promise.all([a, b].map((s) => crypto.subtle.digest("SHA-256", enc.encode(String(s)))));
  return crypto.subtle.timingSafeEqual(x, y);
}
async function isStaff(request, env) {
  if (!env.ADMIN_PASSWORD) return false;
  const m = (request.headers.get("Cookie") || "").match(new RegExp(`(?:^|;\\s*)${COOKIE}=([^;]+)`));
  if (!m) return false;
  const [exp, sig] = m[1].split(".");
  if (!exp || !sig || Number(exp) < Date.now()) return false;
  return sameText(sig, await hmacHex(env.ADMIN_PASSWORD, `session:${exp}`));
}
async function sessionCookie(env) {
  const exp = Date.now() + SESSION_DAYS * 86400e3;
  const sig = await hmacHex(env.ADMIN_PASSWORD, `session:${exp}`);
  return `${COOKIE}=${exp}.${sig}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_DAYS * 86400}`;
}

// ---------- 画面の枠 ----------
const CSS = `
:root{--bg:#FDF8F6;--card:#fff;--text:#1C1C1C;--muted:#6B655F;--border:#E8E2DC;--accent:#B85C44;--accent-d:#97462F;--ok:#2F6B4F;--warn:#A33524;--tint:#FBEFEC}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",Meiryo,sans-serif;line-height:1.7;letter-spacing:.03em;-webkit-text-size-adjust:100%}
a{color:var(--accent-d)}
.wrap{max-width:720px;margin:0 auto;padding:16px 16px 64px}
header.bar{background:#fff;border-bottom:1px solid var(--border)}
header.bar .wrap{display:flex;align-items:center;gap:12px;padding-top:10px;padding-bottom:10px;flex-wrap:wrap}
header.bar .brand{font-weight:700;text-decoration:none;color:var(--text);margin-right:auto}
header.bar nav a{margin-left:12px;font-size:.92rem}
h1{font-size:1.35rem;margin:8px 0 16px;line-height:1.4}
h2{font-size:1.08rem;margin:28px 0 10px}
.card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:16px;margin:12px 0}
.muted{color:var(--muted);font-size:.9rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.stat{background:#fff;border:1px solid var(--border);border-radius:12px;padding:12px}
.stat b{display:block;font-size:1.4rem;line-height:1.3}
.bar-g{height:8px;background:var(--tint);border-radius:99px;overflow:hidden;margin-top:6px}
.bar-g i{display:block;height:100%;background:var(--accent)}
table{width:100%;border-collapse:collapse;font-size:.93rem}
th,td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--border);vertical-align:top}
th{font-weight:600;color:var(--muted);font-size:.82rem}
td.num,th.num{text-align:right;white-space:nowrap}
label{display:block;font-size:.88rem;color:var(--muted);margin:10px 0 4px}
input,select,textarea{width:100%;font:inherit;padding:10px 12px;border:1px solid var(--border);border-radius:10px;background:#fff}
textarea{min-height:70px}
.btn{display:inline-block;font:inherit;font-weight:600;border:0;border-radius:999px;padding:11px 20px;background:var(--accent);color:#fff;text-decoration:none;cursor:pointer;text-align:center}
.btn:hover{background:var(--accent-d)}
.btn.ghost{background:#fff;color:var(--accent-d);border:1px solid var(--accent)}
.btn.small{padding:6px 14px;font-size:.88rem}
.btn.big{display:block;width:100%;font-size:1.2rem;padding:18px}
.btn.danger{background:#fff;color:var(--warn);border:1px solid var(--warn)}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.row>*{flex:1 1 auto}
form.row{flex-wrap:nowrap}
form.row input{flex:1 1 0;min-width:0}
.flash{border-radius:12px;padding:12px 14px;margin:12px 0;font-weight:600}
.flash.ok{background:#E9F4EE;color:var(--ok)}
.flash.ng{background:#FBEAE7;color:var(--warn)}
.pill{display:inline-block;font-size:.78rem;padding:1px 9px;border-radius:99px;border:1px solid var(--border);background:#fff;white-space:nowrap}
.pill.ok{color:var(--ok);border-color:#BFDCCB}
.pill.ng{color:var(--warn);border-color:#EBC3BA}
.ticket{background:#fff;border:1px solid var(--border);border-radius:20px;padding:22px 18px;text-align:center;box-shadow:0 6px 24px rgba(120,70,50,.08)}
.ticket .shop{font-size:.85rem;color:var(--muted);letter-spacing:.15em}
.ticket .title{font-size:1.15rem;font-weight:700;margin:4px 0 2px}
.ticket .who{margin:4px 0 14px}
.remain{font-size:1rem;margin:6px 0}
.remain b{font-size:3.2rem;line-height:1;color:var(--accent-d);margin:0 4px}
.dots{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;margin:10px auto 14px;max-width:300px}
.dots i{width:20px;height:20px;border-radius:50%;border:2px solid var(--accent)}
.dots i.on{background:var(--accent)}
.qr{width:210px;max-width:70%;margin:14px auto 6px}
.qr svg{width:100%;height:auto}
.benefit{background:var(--tint);border-radius:12px;padding:10px 12px;margin:14px 0 0;font-size:.95rem}
.note{font-size:.82rem;color:var(--muted);margin-top:14px}
details summary{cursor:pointer;color:var(--accent-d);font-weight:600}
.pgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:8px 0}
.pbtn{position:relative;font:inherit;text-align:left;background:#fff;border:1px solid var(--border);border-radius:12px;padding:10px 12px;cursor:pointer;line-height:1.4;color:var(--text)}
.pbtn.main{border-color:var(--accent);background:var(--tint)}
.pbtn small{display:block;color:var(--muted);font-size:.82rem}
.pbtn.on{outline:2px solid var(--accent)}
.pbtn em{position:absolute;top:-8px;right:-6px;min-width:24px;height:24px;border-radius:99px;background:var(--accent);color:#fff;font-style:normal;font-weight:700;font-size:.85rem;display:none;align-items:center;justify-content:center;padding:0 6px}
.pbtn.on em{display:flex}
.cart{margin:10px 0;font-size:.95rem}
.cart .line{display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--border)}
.cart .line span{flex:1 1 auto}
.cart .line button{font:inherit;width:34px;height:34px;border-radius:50%;border:1px solid var(--border);background:#fff;cursor:pointer}
.cart .sum{text-align:right;font-weight:700;padding-top:6px}
`;

function page(title, body, { staff = false, shop = "肌ラウンジ", status = 200, headers = {} } = {}) {
  const nav = staff
    ? `<header class="bar"><div class="wrap"><a class="brand" href="/admin">${esc(shop)} 管理</a><nav><a href="/admin">ホーム</a><a href="/admin/customers">お客さま</a><a href="/admin/customers/new">新規登録</a></nav></div></header>`
    : "";
  const html = `<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><title>${esc(title)}</title><style>${CSS}</style></head><body>${nav}<main class="wrap">${body}</main></body></html>`;
  return new Response(html, {
    status,
    headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", ...headers },
  });
}

const flash = (url) => {
  const ok = url.searchParams.get("ok");
  const ng = url.searchParams.get("ng");
  return (ok ? `<div class="flash ok">${esc(ok)}</div>` : "") + (ng ? `<div class="flash ng">${esc(ng)}</div>` : "");
};
const withMsg = (path, kind, msg) => `${path}${path.includes("?") ? "&" : "?"}${kind}=${encodeURIComponent(msg)}`;

// ---------- データ ----------
async function ticketState(env, t) {
  const uses = (await env.DB.prepare("SELECT * FROM uses WHERE ticket_id = ? ORDER BY used_at DESC").bind(t.id).all()).results;
  const used = uses.filter((u) => !u.undone).length;
  const remaining = Math.max(0, t.total - used);
  const today = jstDate();
  const expired = t.expires_on < today;
  let state = "ok", label = "利用できます";
  if (t.status === "void") { state = "ng"; label = "無効"; }
  else if (remaining === 0) { state = "done"; label = "使い切り"; }
  else if (expired) { state = "ng"; label = "期限切れ"; }
  return { uses, used, remaining, expired, state, label, usable: state === "ok" };
}

const pill = (s) => `<span class="pill ${s.state === "ok" ? "ok" : s.state === "ng" ? "ng" : ""}">${esc(s.label)}</span>`;

// ---------- お客さま用の回数券ページ（スタッフには操作ボタンも出る） ----------
async function ticketPage(request, env, url, token, staff) {
  const t = await env.DB.prepare(
    "SELECT t.*, c.name AS customer_name FROM tickets t JOIN customers c ON c.id = t.customer_id WHERE t.token = ?"
  ).bind(token).first();
  if (!t) return page("見つかりません", `<div class="card">この回数券は見つかりませんでした。お店にお問い合わせください。</div>`, { status: 404, shop: env.SHOP_NAME });
  const s = await ticketState(env, t);
  const link = `${url.origin}/t/${t.token}`;

  const qr = qrcode(0, "M");
  qr.addData(link);
  qr.make();
  const qrSvg = qr.createSvgTag({ cellSize: 6, margin: 2, scalable: true, alt: "回数券のQRコード" });

  const dots = Array.from({ length: t.total }, (_, i) => `<i class="${i < s.used ? "on" : ""}"></i>`).join("");
  const history = s.uses.filter((u) => !u.undone);

  let staffBox = "";
  if (staff) {
    const monthBuy = (await env.DB.prepare("SELECT COALESCE(SUM(amount),0) AS n FROM purchases WHERE customer_id = ? AND purchased_on >= ?")
      .bind(t.customer_id, `${jstDate().slice(0, 7)}-01`).first()).n;
    const msg = `${t.customer_name}様\n${env.SHOP_NAME || "肌ラウンジ"}の回数券です。ご来店時にこのページのQRコードをお見せください。\n${link}`;
    staffBox = `
    <div class="card">
      <div class="row" style="justify-content:space-between"><strong>スタッフ操作</strong>${pill(s)}</div>
      <p class="muted" style="margin:4px 0 12px">お客さま：<a href="/admin/customers/${t.customer_id}">${esc(t.customer_name)} 様</a> ／ 発行 ${dot(t.issued_on)} ／ ${yen(t.price)}</p>
      ${s.usable
        ? `<form method="post" action="/t/${esc(t.token)}/use" onsubmit="return confirm('${esc(t.customer_name)}様の回数券を1回使います。よろしいですか？')">
             <input type="hidden" name="expect" value="${s.used}">
             <button class="btn big" type="submit">1回使う（残り ${s.remaining} → ${s.remaining - 1}）</button>
           </form>`
        : `<div class="flash ng">この回数券は今は使えません（${esc(s.label)}）。${s.expired && s.remaining > 0 && t.status !== "void" ? "下の「期限を変える」で延長できます。" : ""}</div>`}
      ${history.length ? `<form method="post" action="/t/${esc(t.token)}/undo" onsubmit="return confirm('最後の1回（${jstDateTime(history[0].used_at)}）を取り消します。よろしいですか？')" style="margin-top:10px">
             <button class="btn ghost small" type="submit">直前の使用を取り消す</button></form>` : ""}
      <h2>ホームケア（化粧品）の購入</h2>
      <p class="muted" style="margin:0">今月の購入：${yen(monthBuy)}（目安 ${yen(GOALS.monthlyPerPerson)}）</p>
      ${purchaseForm(t.customer_id, `/t/${t.token}`)}
      <h2>お客さまに送る</h2>
      <div class="row">
        <a class="btn small" href="https://line.me/R/msg/text/?${encodeURIComponent(msg)}" target="_blank" rel="noopener">LINEで送る</a>
        <button class="btn ghost small" type="button" onclick="navigator.clipboard.writeText(${esc(JSON.stringify(link))}).then(()=>this.textContent='コピーしました')">URLをコピー</button>
      </div>
      <details style="margin-top:16px"><summary>期限を変える・無効にする</summary>
        <form method="post" action="/t/${esc(t.token)}/edit">
          <label>有効期限（この日まで）</label><input type="date" name="expires_on" value="${esc(t.expires_on)}" required>
          <label>特典・メモ（券に表示されます）</label><textarea name="benefit">${esc(t.benefit)}</textarea>
          <label>状態</label><select name="status"><option value="active"${t.status === "active" ? " selected" : ""}>有効</option><option value="void"${t.status === "void" ? " selected" : ""}>無効（返金・発行ミスなど）</option></select>
          <div style="margin-top:12px"><button class="btn small" type="submit">保存する</button></div>
        </form>
      </details>
    </div>`;
  }

  const body = `
  ${flash(url)}
  <div class="ticket">
    <div class="shop">${esc(env.SHOP_NAME || "肌ラウンジ")}</div>
    <div class="title">${esc(t.title)}</div>
    <div class="who">${esc(t.customer_name)} 様</div>
    <div class="remain">残り<b>${s.remaining}</b>回 <span class="muted">／ ${t.total}回</span></div>
    <div class="dots" aria-hidden="true">${dots}</div>
    <div>${pill(s)}</div>
    <div class="muted" style="margin-top:6px">有効期限：${jpDate(t.expires_on)}まで</div>
    ${s.usable ? `<div class="qr">${qrSvg}</div><div class="muted">ご来店時にこのQRコードをスタッフにお見せください</div>` : ""}
    ${t.benefit ? `<div class="benefit">🎁 ${esc(t.benefit)}</div>` : ""}
    <div class="note">ご本人さまのみご利用いただけます（譲渡・共有はできません）。<br>このページをブックマークかホーム画面に追加しておくと便利です。</div>
  </div>
  ${staffBox}
  <h2>ご利用履歴</h2>
  <div class="card">${history.length
    ? `<table><tbody>${history.map((u, i) => `<tr><td>${history.length - i}回目</td><td class="num">${jstDateTime(u.used_at)}</td></tr>`).join("")}</tbody></table>`
    : `<span class="muted">まだご利用はありません</span>`}</div>`;
  return page(`${t.title}｜${env.SHOP_NAME || "肌ラウンジ"}`, body + (staff ? PURCHASE_JS : ""), { staff, shop: env.SHOP_NAME });
}

async function ticketUse(env, token, form) {
  const t = await env.DB.prepare("SELECT * FROM tickets WHERE token = ?").bind(token).first();
  if (!t) return redirect("/admin");
  const s = await ticketState(env, t);
  const back = `/t/${token}`;
  // 二度押し・別の端末と同時に押した場合の防止：画面を開いた時点の使用回数と違えば止める
  if (String(s.used) !== String(form.get("expect"))) return redirect(withMsg(back, "ng", "すでに使用が記録されています。残り回数を確認してください。"));
  if (!s.usable) return redirect(withMsg(back, "ng", `この回数券は使えません（${s.label}）`));
  await env.DB.prepare("INSERT INTO uses (ticket_id, used_at) VALUES (?, ?)").bind(t.id, nowIso()).run();
  return redirect(withMsg(back, "ok", `1回使いました。残り ${s.remaining - 1} 回です。`));
}

async function ticketUndo(env, token) {
  const t = await env.DB.prepare("SELECT * FROM tickets WHERE token = ?").bind(token).first();
  if (!t) return redirect("/admin");
  const last = await env.DB.prepare("SELECT id FROM uses WHERE ticket_id = ? AND undone = 0 ORDER BY used_at DESC LIMIT 1").bind(t.id).first();
  if (last) await env.DB.prepare("UPDATE uses SET undone = 1 WHERE id = ?").bind(last.id).run();
  return redirect(withMsg(`/t/${token}`, "ok", "直前の使用を取り消しました。"));
}

async function ticketEdit(env, token, form) {
  const t = await env.DB.prepare("SELECT * FROM tickets WHERE token = ?").bind(token).first();
  if (!t) return redirect("/admin");
  const exp = form.get("expires_on");
  const status = form.get("status") === "void" ? "void" : "active";
  if (!isYmd(exp)) return redirect(withMsg(`/t/${token}`, "ng", "期限の日付が正しくありません。"));
  await env.DB.prepare("UPDATE tickets SET expires_on = ?, benefit = ?, status = ? WHERE id = ?")
    .bind(exp, String(form.get("benefit") || "").trim(), status, t.id).run();
  return redirect(withMsg(`/t/${token}`, "ok", "保存しました。"));
}

// ---------- 管理：ダッシュボード ----------
async function dashboard(env, url) {
  const today = jstDate();
  const month = today.slice(0, 7);
  const since = addDays(today, -GOALS.activeDays + 1);
  const sinceIso = new Date(`${since}T00:00:00+09:00`).toISOString();
  const monthIso = new Date(`${month}-01T00:00:00+09:00`).toISOString();

  const [active, buy, useCount, soon, recent] = await Promise.all([
    env.DB.prepare(`SELECT COUNT(*) AS n FROM (
        SELECT t.customer_id AS cid FROM uses u JOIN tickets t ON t.id = u.ticket_id WHERE u.undone = 0 AND u.used_at >= ?
        UNION SELECT customer_id FROM purchases WHERE purchased_on >= ?)`).bind(sinceIso, since).first(),
    env.DB.prepare("SELECT COALESCE(SUM(amount),0) AS total, COUNT(DISTINCT customer_id) AS people FROM purchases WHERE purchased_on >= ?").bind(`${month}-01`).first(),
    env.DB.prepare("SELECT COUNT(*) AS n FROM uses WHERE undone = 0 AND used_at >= ?").bind(monthIso).first(),
    env.DB.prepare(`SELECT t.*, c.name AS customer_name, t.total - (SELECT COUNT(*) FROM uses u WHERE u.ticket_id = t.id AND u.undone = 0) AS remaining
        FROM tickets t JOIN customers c ON c.id = t.customer_id
        WHERE t.status = 'active' AND t.expires_on >= ? AND t.expires_on <= ? ORDER BY t.expires_on`).bind(today, addDays(today, 21)).all(),
    env.DB.prepare(`SELECT u.used_at, t.token, t.title, c.name AS customer_name FROM uses u JOIN tickets t ON t.id = u.ticket_id
        JOIN customers c ON c.id = t.customer_id WHERE u.undone = 0 ORDER BY u.used_at DESC LIMIT 8`).all(),
  ]);
  const soonList = soon.results.filter((t) => t.remaining > 0);
  let top = [];
  try {
    top = (await env.DB.prepare(`SELECT i.name, SUM(i.qty) AS qty, SUM(i.qty * i.price) AS total FROM purchase_items i
        JOIN purchases p ON p.id = i.purchase_id WHERE p.purchased_on >= ?
        GROUP BY i.product_id ORDER BY qty DESC, total DESC LIMIT 10`).bind(`${month}-01`).all()).results;
  } catch { top = []; }
  const n = active.n;
  const pct = (a, b) => Math.min(100, Math.round((a / b) * 100));
  const avg = buy.people ? Math.round(buy.total / buy.people) : 0;
  const goalTotal = GOALS.activeNow * GOALS.monthlyPerPerson;

  const body = `
  ${flash(url)}
  <form action="/admin/customers" class="row" style="margin:8px 0 4px"><input name="q" placeholder="お名前・ふりがな・電話番号で探す"><button class="btn" style="flex:0 0 auto">検索</button></form>
  <h2>目標まで</h2>
  <div class="grid">
    <div class="stat"><span class="muted">通っている人</span><b>${n}人</b>
      <div class="bar-g"><i style="width:${pct(n, GOALS.activeNow)}%"></i></div>
      <span class="muted">当面 ${GOALS.activeNow}人 ／ 最終 ${GOALS.activeFinal}人</span></div>
    <div class="stat"><span class="muted">今月の化粧品購入</span><b>${yen(buy.total)}</b>
      <div class="bar-g"><i style="width:${pct(buy.total, goalTotal)}%"></i></div>
      <span class="muted">${GOALS.activeNow}人×${yen(GOALS.monthlyPerPerson)}＝${yen(goalTotal)}</span></div>
    <div class="stat"><span class="muted">今月の購入者 1人あたり</span><b>${yen(avg)}</b><span class="muted">${buy.people}人が購入 ／ 目安 ${yen(GOALS.monthlyPerPerson)}</span></div>
    <div class="stat"><span class="muted">今月の回数券利用</span><b>${useCount.n}回</b></div>
  </div>
  <p class="muted" style="margin-top:8px">「通っている人」＝直近${GOALS.activeDays}日に回数券の利用か化粧品の購入があった人（${dot(since)}〜）</p>

  <h2>今月よく売れた商品</h2>
  <div class="card">${top.length ? `<table><tbody>${top.map((r) => `<tr><td>${esc(r.name)}</td><td class="num">${r.qty}個</td><td class="num">${yen(r.total)}</td></tr>`).join("")}</tbody></table>`
    : `<span class="muted">まだありません</span>`}</div>

  <h2>期限が近い回数券（3週間以内・残りあり）</h2>
  <div class="card">${soonList.length ? `<table><thead><tr><th>お客さま</th><th>回数券</th><th class="num">残り</th><th class="num">期限</th></tr></thead><tbody>
    ${soonList.map((t) => `<tr><td><a href="/admin/customers/${t.customer_id}">${esc(t.customer_name)}</a></td><td><a href="/t/${esc(t.token)}">${esc(t.title)}</a></td><td class="num">${t.remaining}回</td><td class="num">${dot(t.expires_on)}</td></tr>`).join("")}
    </tbody></table>` : `<span class="muted">ありません</span>`}</div>

  <h2>最近の利用</h2>
  <div class="card">${recent.results.length ? `<table><tbody>
    ${recent.results.map((r) => `<tr><td>${jstDateTime(r.used_at)}</td><td>${esc(r.customer_name)}</td><td><a href="/t/${esc(r.token)}">${esc(r.title)}</a></td></tr>`).join("")}
    </tbody></table>` : `<span class="muted">まだありません</span>`}</div>

  <form method="post" action="/logout" style="margin-top:32px"><button class="btn ghost small">ログアウト</button></form>`;
  return page("管理｜ホーム", body, { staff: true, shop: env.SHOP_NAME });
}

// ---------- 管理：お客さま ----------
async function customerList(env, url) {
  const q = (url.searchParams.get("q") || "").trim();
  const month = jstDate().slice(0, 7);
  const like = `%${q}%`;
  const rows = (await env.DB.prepare(`
    SELECT c.*,
      (SELECT COALESCE(SUM(amount),0) FROM purchases p WHERE p.customer_id = c.id AND p.purchased_on >= ?) AS month_buy,
      (SELECT MAX(u.used_at) FROM uses u JOIN tickets t ON t.id = u.ticket_id WHERE t.customer_id = c.id AND u.undone = 0) AS last_use
    FROM customers c
    WHERE (? = '' OR c.name LIKE ? OR c.kana LIKE ? OR c.phone LIKE ?)
    ORDER BY c.kana = '', c.kana, c.name LIMIT 300`).bind(`${month}-01`, q, like, like, like).all()).results;
  const body = `
  <h1>お客さま</h1>
  <form class="row"><input name="q" value="${esc(q)}" placeholder="お名前・ふりがな・電話番号"><button class="btn" style="flex:0 0 auto">検索</button></form>
  <p><a class="btn ghost small" href="/admin/customers/new">＋ 新しいお客さまを登録</a></p>
  <div class="card">${rows.length ? `<table><thead><tr><th>お名前</th><th class="num">最終利用</th><th class="num">今月の購入</th></tr></thead><tbody>
    ${rows.map((c) => `<tr><td><a href="/admin/customers/${c.id}">${esc(c.name)}</a><div class="muted">${esc(c.kana)}</div></td><td class="num">${c.last_use ? jstDateTime(c.last_use).slice(0, 10) : "—"}</td><td class="num">${c.month_buy ? yen(c.month_buy) : "—"}</td></tr>`).join("")}
    </tbody></table>` : `<span class="muted">${q ? "見つかりませんでした" : "まだ登録がありません"}</span>`}</div>`;
  return page("管理｜お客さま", body, { staff: true, shop: env.SHOP_NAME });
}

// ---------- 化粧品の購入フォーム（商品をタップして選ぶ） ----------
function purchaseForm(customerId, back) {
  const btn = (p) => `<button type="button" class="pbtn${p.main ? " main" : ""}" data-id="${esc(p.id)}" data-name="${esc(p.name)}" data-price="${p.price}">${esc(p.name)}<small>${yen(p.price)}</small><em></em></button>`;
  const main = PRODUCTS.filter((p) => p.main), other = PRODUCTS.filter((p) => !p.main);
  return `
  <form method="post" action="/admin/customers/${customerId}/purchases" class="pform">
    <input type="hidden" name="back" value="${esc(back)}">
    <input type="hidden" name="items" value="">
    <div class="pgrid">${main.map(btn).join("")}</div>
    ${other.length ? `<details><summary>その他の商品</summary><div class="pgrid">${other.map(btn).join("")}</div></details>` : ""}
    <div class="cart"></div>
    <div class="row">
      <div style="flex:1 1 140px"><label>購入日</label><input type="date" name="purchased_on" value="${jstDate()}" required></div>
      <div style="flex:1 1 140px"><label>金額（円）</label><input name="amount" inputmode="numeric" placeholder="商品をタップ"></div>
    </div>
    <label>メモ（空欄なら商品名が入ります）</label><input name="memo" placeholder="現金・値引きなど">
    <p class="muted" style="margin:6px 0 0">金額は商品をタップすると自動で入ります。値引きなどは直接直してください。</p>
    <div style="margin-top:12px"><button class="btn">購入を記録する</button></div>
  </form>`;
}
const PURCHASE_JS = `<script>(()=>{
const yen=n=>n.toLocaleString('ja-JP')+'円';
document.querySelectorAll('.pform').forEach(f=>{
  const cart=new Map(),box=f.querySelector('.cart'),amt=f.querySelector('[name=amount]'),hid=f.querySelector('[name=items]');
  const draw=()=>{let total=0,html='';
    f.querySelectorAll('.pbtn').forEach(b=>{const q=cart.get(b.dataset.id)||0;b.classList.toggle('on',q>0);b.querySelector('em').textContent=q||''});
    for(const [id,q] of cart){const b=f.querySelector('.pbtn[data-id="'+id+'"]'),p=+b.dataset.price;total+=p*q;
      html+='<div class="line"><span>'+b.dataset.name+' × '+q+'</span><span style="flex:0 0 auto">'+yen(p*q)+'</span><button type="button" data-d="'+id+'" aria-label="減らす">−</button><button type="button" data-a="'+id+'" aria-label="増やす">＋</button></div>'}
    box.innerHTML=cart.size?html+'<div class="sum">合計 '+yen(total)+'</div>':'';
    hid.value=JSON.stringify([...cart].map(([id,qty])=>({id,qty})));
    amt.value=cart.size?String(total):''};
  const add=(id,d)=>{const q=(cart.get(id)||0)+d;q>0?cart.set(id,q):cart.delete(id);draw()};
  f.querySelectorAll('.pbtn').forEach(b=>b.addEventListener('click',()=>add(b.dataset.id,1)));
  box.addEventListener('click',e=>{const t=e.target;if(t.dataset.a)add(t.dataset.a,1);if(t.dataset.d)add(t.dataset.d,-1)});
  f.addEventListener('submit',e=>{if(!amt.value.trim()){e.preventDefault();alert('商品を選ぶか、金額を入れてください')}});
});})()</script>`;

const customerFields = (c = {}) => `
  <label>お名前（必須）</label><input name="name" value="${esc(c.name)}" required>
  <label>ふりがな</label><input name="kana" value="${esc(c.kana)}">
  <label>電話番号</label><input name="phone" value="${esc(c.phone)}" inputmode="tel">
  <label>メモ（肌の状態・好みなど。お客さまには見えません）</label><textarea name="memo">${esc(c.memo)}</textarea>`;

function customerNew(env) {
  return page("管理｜新規登録", `<h1>新しいお客さま</h1><form method="post" action="/admin/customers" class="card">${customerFields()}<div style="margin-top:14px"><button class="btn">登録する</button></div></form>`, { staff: true, shop: env.SHOP_NAME });
}

async function customerCreate(env, form) {
  const name = String(form.get("name") || "").trim();
  if (!name) return redirect(withMsg("/admin/customers/new", "ng", "お名前を入れてください"));
  const r = await env.DB.prepare("INSERT INTO customers (name, kana, phone, memo, created_at) VALUES (?, ?, ?, ?, ?)")
    .bind(name, String(form.get("kana") || "").trim(), String(form.get("phone") || "").trim(), String(form.get("memo") || "").trim(), nowIso()).run();
  return redirect(withMsg(`/admin/customers/${r.meta.last_row_id}`, "ok", "登録しました。続けて回数券を発行できます。"));
}

async function customerUpdate(env, id, form) {
  const name = String(form.get("name") || "").trim();
  if (!name) return redirect(withMsg(`/admin/customers/${id}`, "ng", "お名前を入れてください"));
  await env.DB.prepare("UPDATE customers SET name = ?, kana = ?, phone = ?, memo = ? WHERE id = ?")
    .bind(name, String(form.get("kana") || "").trim(), String(form.get("phone") || "").trim(), String(form.get("memo") || "").trim(), id).run();
  return redirect(withMsg(`/admin/customers/${id}`, "ok", "保存しました。"));
}

async function customerDetail(env, url, id) {
  const c = await env.DB.prepare("SELECT * FROM customers WHERE id = ?").bind(id).first();
  if (!c) return page("見つかりません", `<div class="card">お客さまが見つかりません。</div>`, { staff: true, status: 404, shop: env.SHOP_NAME });
  const tickets = (await env.DB.prepare("SELECT * FROM tickets WHERE customer_id = ? ORDER BY issued_on DESC, id DESC").bind(id).all()).results;
  const states = await Promise.all(tickets.map((t) => ticketState(env, t)));
  const purchases = (await env.DB.prepare("SELECT * FROM purchases WHERE customer_id = ? ORDER BY purchased_on DESC, id DESC LIMIT 100").bind(id).all()).results;
  const today = jstDate();

  // 直近6か月の月別購入額
  const months = [];
  for (let i = 5; i >= 0; i--) months.push(addMonths(`${today.slice(0, 7)}-01`, -i).slice(0, 7));
  const byMonth = Object.fromEntries(months.map((m) => [m, 0]));
  for (const p of purchases) { const m = p.purchased_on.slice(0, 7); if (m in byMonth) byMonth[m] += p.amount; }
  const maxM = Math.max(GOALS.monthlyPerPerson, ...Object.values(byMonth));

  const typeOptions = TICKET_TYPES.map((t, i) => `<option value="${esc(t.code)}"${i === 0 ? " selected" : ""}>${esc(t.title)}（${yen(t.price)}・${t.months}か月）</option>`).join("");
  const benefitMap = Object.fromEntries(TICKET_TYPES.map((t) => [t.code, t.benefit]));

  const body = `
  ${flash(url)}
  <h1>${esc(c.name)} 様</h1>
  <p class="muted" style="margin-top:-10px">${esc(c.kana)}${c.phone ? ` ／ ${esc(c.phone)}` : ""}</p>
  ${c.memo ? `<div class="card" style="white-space:pre-wrap">${esc(c.memo)}</div>` : ""}

  <h2>回数券</h2>
  ${tickets.length ? tickets.map((t, i) => {
    const s = states[i];
    return `<a class="card" href="/t/${esc(t.token)}" style="display:block;text-decoration:none;color:inherit">
      <div class="row" style="justify-content:space-between"><strong>${esc(t.title)}</strong>${pill(s)}</div>
      <div class="muted">残り <b style="color:var(--text)">${s.remaining}</b> / ${t.total}回 ／ 期限 ${dot(t.expires_on)} ／ 発行 ${dot(t.issued_on)}</div>
      <div style="margin-top:6px;color:var(--accent-d);font-weight:600">開く（使う・お客さまに送る）→</div></a>`;
  }).join("") : `<div class="card muted">まだ回数券はありません</div>`}

  <details class="card"><summary>＋ 回数券を発行する</summary>
    <form method="post" action="/admin/customers/${id}/tickets">
      <label>種類</label><select name="type" id="type">${typeOptions}</select>
      <label>発行日（購入日）</label><input type="date" name="issued_on" value="${today}" required>
      <label>特典・メモ（券に表示されます。空欄でもOK）</label><textarea name="benefit" id="benefit">${esc(TICKET_TYPES[0].benefit)}</textarea>
      <p class="muted">有効期限は発行日から自動で決まります（5回券3か月・10回券6か月）。お代金は先に受け取ってから発行してください。</p>
      <button class="btn">発行する</button>
    </form>
  </details>
  <script>(()=>{const m=${JSON.stringify(benefitMap).replace(/</g, "\\u003c")};const s=document.getElementById('type'),b=document.getElementById('benefit');s.addEventListener('change',()=>{b.value=m[s.value]||''})})()</script>

  <h2>ホームケア（化粧品）の購入</h2>
  <div class="card">
    <div class="muted" style="margin-bottom:6px">直近6か月（線の目安：${yen(GOALS.monthlyPerPerson)}）</div>
    ${months.map((m) => `<div class="row" style="flex-wrap:nowrap;gap:10px;margin:4px 0"><span style="flex:0 0 52px" class="muted">${Number(m.slice(5))}月</span>
      <div style="flex:1 1 auto;position:relative;height:14px;background:var(--tint);border-radius:99px;overflow:hidden"><i style="display:block;height:100%;width:${Math.round((byMonth[m] / maxM) * 100)}%;background:var(--accent)"></i>
      <span style="position:absolute;top:0;bottom:0;left:${Math.round((GOALS.monthlyPerPerson / maxM) * 100)}%;border-left:2px dashed var(--text);opacity:.35"></span></div>
      <span style="flex:0 0 90px;text-align:right">${yen(byMonth[m])}</span></div>`).join("")}
    <div style="margin-top:14px">${purchaseForm(id, `/admin/customers/${id}`)}</div>
    ${purchases.length ? `<table style="margin-top:16px"><tbody>${purchases.map((p) => `<tr><td>${dot(p.purchased_on)}</td><td>${esc(p.memo)}</td><td class="num">${yen(p.amount)}</td>
      <td class="num"><form method="post" action="/admin/purchases/${p.id}/delete" onsubmit="return confirm('この記録を削除しますか？')"><button class="btn danger small">削除</button></form></td></tr>`).join("")}</tbody></table>` : ""}
  </div>

  <details class="card"><summary>お客さま情報を直す</summary>
    <form method="post" action="/admin/customers/${id}">${customerFields(c)}<div style="margin-top:14px"><button class="btn">保存する</button></div></form>
  </details>${PURCHASE_JS}`;
  return page(`管理｜${c.name}様`, body, { staff: true, shop: env.SHOP_NAME });
}

async function ticketIssue(env, customerId, form) {
  const type = TICKET_TYPES.find((t) => t.code === form.get("type"));
  const issued = form.get("issued_on");
  const back = `/admin/customers/${customerId}`;
  if (!type || !isYmd(issued)) return redirect(withMsg(back, "ng", "種類か発行日が正しくありません。"));
  const c = await env.DB.prepare("SELECT id FROM customers WHERE id = ?").bind(customerId).first();
  if (!c) return redirect("/admin/customers");
  const token = randomToken();
  // 期限は「発行日の◯か月後の前日まで」ではなく「◯か月後の同じ日まで」
  await env.DB.prepare(`INSERT INTO tickets (token, customer_id, type_code, title, menu, total, price, issued_on, expires_on, benefit, created_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`)
    .bind(token, customerId, type.code, type.title, type.menu, type.count, type.price, issued, addMonths(issued, type.months), String(form.get("benefit") || "").trim(), nowIso()).run();
  return redirect(withMsg(`/t/${token}`, "ok", "発行しました。下の「LINEで送る」からお客さまに送れます。"));
}

async function purchaseAdd(env, customerId, form) {
  const backIn = String(form.get("back") || "");
  const back = /^\/(t\/[A-Za-z0-9_-]+|admin\/customers\/\d+)$/.test(backIn) ? backIn : `/admin/customers/${customerId}`;
  let items = [];
  try {
    for (const it of JSON.parse(form.get("items") || "[]")) {
      const p = PRODUCTS.find((x) => x.id === it.id);
      const qty = Number(it.qty);
      if (p && Number.isInteger(qty) && qty > 0 && qty < 100) items.push({ ...p, qty });
    }
  } catch { items = []; }
  const itemsTotal = items.reduce((a, p) => a + p.price * p.qty, 0);
  const rawAmount = String(form.get("amount") || "").trim();
  const amount = rawAmount ? toInt(rawAmount) : itemsTotal;
  const on = form.get("purchased_on");
  if (!Number.isInteger(amount) || amount <= 0 || amount > 10_000_000) return redirect(withMsg(back, "ng", "商品を選ぶか、金額を数字で入れてください。"));
  if (!isYmd(on)) return redirect(withMsg(back, "ng", "購入日が正しくありません。"));
  const c = await env.DB.prepare("SELECT id FROM customers WHERE id = ?").bind(customerId).first();
  if (!c) return redirect("/admin/customers");
  const memo = String(form.get("memo") || "").trim() || items.map((p) => `${p.name}×${p.qty}`).join("、");
  const r = await env.DB.prepare("INSERT INTO purchases (customer_id, purchased_on, amount, memo, created_at) VALUES (?, ?, ?, ?, ?)")
    .bind(customerId, on, amount, memo, nowIso()).run();
  if (items.length) {
    try {
      await env.DB.batch(items.map((p) => env.DB.prepare("INSERT INTO purchase_items (purchase_id, product_id, name, price, qty) VALUES (?, ?, ?, ?, ?)")
        .bind(r.meta.last_row_id, p.id, p.name, p.price, p.qty)));
    } catch (e) { console.log("purchase_items 未作成？", e); } // 表がなくても購入額の記録は残す
  }
  return redirect(withMsg(back, "ok", `${yen(amount)}の購入を記録しました。`));
}

async function purchaseDelete(env, id) {
  const p = await env.DB.prepare("SELECT customer_id FROM purchases WHERE id = ?").bind(id).first();
  if (!p) return redirect("/admin");
  try { await env.DB.prepare("DELETE FROM purchase_items WHERE purchase_id = ?").bind(id).run(); } catch {}
  await env.DB.prepare("DELETE FROM purchases WHERE id = ?").bind(id).run();
  return redirect(withMsg(`/admin/customers/${p.customer_id}`, "ok", "削除しました。"));
}

// ---------- ログイン画面 ----------
function loginPage(env, url, status = 200) {
  const next = url.searchParams.get("next") || "/admin";
  const body = `
  <h1 style="margin-top:40px">${esc(env.SHOP_NAME || "肌ラウンジ")} 管理</h1>
  ${flash(url)}
  ${env.ADMIN_PASSWORD ? "" : `<div class="flash ng">パスワードがまだ設定されていません（ADMIN_PASSWORD）。</div>`}
  <form method="post" action="/login" class="card">
    <input type="hidden" name="next" value="${esc(next)}">
    <label>パスワード</label><input type="password" name="password" autocomplete="current-password" required autofocus>
    <div style="margin-top:14px"><button class="btn">ログイン</button></div>
  </form>`;
  return page("ログイン", body, { status, shop: env.SHOP_NAME });
}

async function login(env, form) {
  const next = String(form.get("next") || "/admin");
  const safeNext = /^\/(admin|t\/)/.test(next) ? next : "/admin";
  if (!env.ADMIN_PASSWORD || !(await sameText(form.get("password") || "", env.ADMIN_PASSWORD))) {
    await new Promise((r) => setTimeout(r, 800));
    return redirect(`/login?ng=${encodeURIComponent("パスワードが違います")}&next=${encodeURIComponent(safeNext)}`);
  }
  return new Response(null, { status: 303, headers: { Location: safeNext, "Set-Cookie": await sessionCookie(env) } });
}

// ---------- 振り分け ----------
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname.replace(/\/+$/, "") || "/";
    const method = request.method;
    const staff = await isStaff(request, env);
    const form = method === "POST" ? await request.formData() : null;
    let m;

    if (path === "/") return redirect("/admin");
    if (path === "/robots.txt") return new Response("User-agent: *\nDisallow: /\n");
    if (path === "/login") return method === "POST" ? login(env, form) : loginPage(env, url);
    if (path === "/logout" && method === "POST")
      return new Response(null, { status: 303, headers: { Location: "/login", "Set-Cookie": `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0` } });

    // お客さまの回数券ページ（誰でも見られる。操作はスタッフだけ）
    if ((m = path.match(/^\/t\/([A-Za-z0-9_-]{10,})$/)) && method === "GET") return ticketPage(request, env, url, m[1], staff);
    if ((m = path.match(/^\/t\/([A-Za-z0-9_-]{10,})\/(use|undo|edit)$/)) && method === "POST") {
      if (!staff) return redirect(`/login?next=${encodeURIComponent(`/t/${m[1]}`)}`);
      if (m[2] === "use") return ticketUse(env, m[1], form);
      if (m[2] === "undo") return ticketUndo(env, m[1]);
      return ticketEdit(env, m[1], form);
    }

    if (path.startsWith("/admin")) {
      if (!staff) return redirect(`/login?next=${encodeURIComponent(path)}`);
      if (path === "/admin" && method === "GET") return dashboard(env, url);
      if (path === "/admin/customers" && method === "GET") return customerList(env, url);
      if (path === "/admin/customers" && method === "POST") return customerCreate(env, form);
      if (path === "/admin/customers/new" && method === "GET") return customerNew(env);
      if ((m = path.match(/^\/admin\/customers\/(\d+)$/))) return method === "POST" ? customerUpdate(env, Number(m[1]), form) : customerDetail(env, url, Number(m[1]));
      if ((m = path.match(/^\/admin\/customers\/(\d+)\/tickets$/)) && method === "POST") return ticketIssue(env, Number(m[1]), form);
      if ((m = path.match(/^\/admin\/customers\/(\d+)\/purchases$/)) && method === "POST") return purchaseAdd(env, Number(m[1]), form);
      if ((m = path.match(/^\/admin\/purchases\/(\d+)\/delete$/)) && method === "POST") return purchaseDelete(env, Number(m[1]));
    }
    return page("見つかりません", `<div class="card">ページが見つかりません。</div>`, { status: 404, shop: env.SHOP_NAME });
  },
};
