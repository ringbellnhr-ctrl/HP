#!/usr/bin/env python3
"""Ringbellの宿命鑑定 サイト生成スクリプト。

使い方: python3 site/build.py  → public/ 以下に各ページの index.html を書き出す
（_base.css は各ページにインライン化。画像は public/img/）
"""
import pathlib
import json
import os
import re
import art

HERE = pathlib.Path(__file__).parent
BASE_CSS = (HERE / "_base.css").read_text(encoding="utf-8")
OUT = HERE.parent / "public"
LINE_URL = "https://lin.ee/f2gzRdeJ"
# 公開ドメイン。ringbell.jp へ移行したら "https://ringbell.jp" に変える（canonical・OGP・sitemap・構造化データに使う）
SITE = "https://ringbell.jp"
SITE_NAME = "Ringbellの宿命鑑定"
ORG_ID = SITE + "/#org"
SITEMAP = []
# Googleタグ（Googleアナリティクス）。管理画面に表示されたコードをそのまま使う
GTAG = """<!-- Google tag -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WM8LMN4N"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>"""
# 特商法ページのメールアドレス。プログラムには書かず、環境変数 CONTACT_EMAIL で渡す（未設定なら特商法ページは作り直さない）
CONTACT_EMAIL = os.environ.get("CONTACT_EMAIL", "")
IG_HIRO = "https://www.instagram.com/hagiwara_hiroyuki22/"


def ldjson(nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False) + "</script>"


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t.replace("<br>", " "))).strip()


def service(name, desc, offers=None):
    n = {"@type": "Service", "name": name, "description": desc, "provider": {"@id": ORG_ID},
         "areaServed": "JP", "availableChannel": {"@type": "ServiceChannel", "name": "対面（山梨・甲府／東京・代官山）・電話・Zoom"}}
    if offers:
        n["offers"] = [{"@type": "Offer", "name": o, "price": str(pr), "priceCurrency": "JPY"} for o, pr in offers]
    return n


# Lucide icons (stroke 1.5)
I = {
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "briefcase": '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "pen": '<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>',
    "book": '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "trend": '<path d="M22 7 13.5 15.5 8.5 10.5 2 17"/><path d="M16 7h6v6"/>',
    "pin": '<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "star": '<path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5-4.8-4.6 6.6-.9z"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "baby": '<path d="M9 12h.01"/><path d="M15 12h.01"/><path d="M10 16c.5.3 1.2.5 2 .5s1.5-.2 2-.5"/><path d="M19 6.3a9 9 0 0 1 1.8 3.9 2 2 0 0 1 0 3.6 9 9 0 0 1-17.6 0 2 2 0 0 1 0-3.6A9 9 0 0 1 12 3c2 0 3.5 1.1 3.5 2.5s-.9 2.5-2 2.5c-.8 0-1.5-.4-1.5-1"/>',
}


def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


def pic(name, widths, w, h, alt, cls="", sizes="100vw", fv=False):
    """<picture> AVIF + WebP（design.md 6章）"""
    av = ", ".join(f"/img/{name}-{x}.avif {x}w" for x in widths)
    wb = ", ".join(f"/img/{name}-{x}.webp {x}w" for x in widths)
    load = 'fetchpriority="high"' if fv else 'loading="lazy" decoding="async"'
    return (f'<picture class="{cls}"><source type="image/avif" srcset="{av}" sizes="{sizes}">'
            f'<img src="/img/{name}-{widths[0]}.webp" srcset="{wb}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}></picture>')


def bpic(name, alt, cls=""):
    """本文中の写真（横長）。1200/800のwebp・avifを用意しておく"""
    return f'<figure class="bpic {cls}">{pic(name, [1200, 800], 1200, 800, alt, "", "(min-width: 900px) 760px, 100vw")}</figure>'


def header():
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="/">Ringbellの宿命鑑定<small>算命学スクール・鑑定・姓名判断</small></a>
    <button class="menu-btn" aria-label="メニューを開く" aria-expanded="false" aria-controls="gnav">{icon("menu", "icon icon-24")}</button>
    <nav class="gnav" id="gnav" aria-label="メインメニュー">
      <ul>
        <li><a href="/learn/">算命学を知る</a></li>
        <li><a href="/school/">算命学を学ぶ</a></li>
        <li><a href="/business/">経営者の方へ</a></li>
        <li><a href="/personal/">個人鑑定</a></li>
        <li><a href="/naming/">命名</a></li>
        <li><a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener">相談・予約</a></li>
      </ul>
    </nav>
  </div>
</header>"""


SCRIPT = """<script>
(() => {
  const h = document.querySelector('.site-header');
  const onScroll = () => h.classList.toggle('is-scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const btn = document.querySelector('.menu-btn'), nav = document.getElementById('gnav');
  const OPEN = '%(x)s', CLOSED = '%(menu)s';
  btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
    btn.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
    btn.querySelector('svg').innerHTML = open ? OPEN : CLOSED;
    document.body.style.overflow = open ? 'hidden' : '';
  });

  const cta = document.querySelector('.sp-cta'), fvBtn = document.querySelector('[data-fv-cta]');
  if (cta && fvBtn && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => cta.classList.toggle('show', !e.isIntersecting)).observe(fvBtn);
  } else if (cta) { cta.classList.add('show'); }

  const fades = document.querySelectorAll('.fade');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10%% 0px' });
    fades.forEach(el => io.observe(el));
  } else { fades.forEach(el => el.classList.add('in')); }
})();
</script>""" % {"x": I["x"], "menu": I["menu"]}


def url_of(file):
    return SITE + "/" + (file[:-len("index.html")] if file.endswith("index.html") else file)


def page(file, badge, title, desc, css, body, after="", head_extra=""):
    meta = ""
    if file != "404.html":
        u = url_of(file)
        SITEMAP.append(u)
        meta = f"""<link rel="canonical" href="{u}">
<meta property="og:type" content="{'website' if file == 'index.html' else 'article'}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">"""
    html = f"""<!doctype html>
<html lang="ja">
<head>
{GTAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex">' if file == "404.html" else ""}
{meta}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;700&display=swap" rel="stylesheet">
{head_extra}
<style>
{BASE_CSS}
/* ===== {badge} ===== */
{css}
</style>
</head>
<body>
{header()}
<main>
{body}
</main>
{after}
<a class="btn btn-primary sp-cta" href="{LINE_URL}" target="_blank" rel="noopener">相談・予約</a>
{f'<span class="draft-badge">{badge}</span>' if badge else ""}
{SCRIPT}
</body>
</html>
"""
    out = OUT / file
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", file)


SHO_W = {"ryuryoku": 479, "nichinichi": 218, "dohoshizen": 315, "shunka": 596, "seimei": 836, "wajifudo": 335}


def sho_pic(name, alt, sizes, fv=False):
    """自筆の書（背景透過）。ファイルは高さ 450/900"""
    w = SHO_W[name]
    av = f"/img/sho-{name}-450.avif {w // 2}w, /img/sho-{name}-900.avif {w}w"
    wb = f"/img/sho-{name}-450.webp {w // 2}w, /img/sho-{name}-900.webp {w}w"
    load = 'fetchpriority="high"' if fv else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/avif" srcset="{av}" sizes="{sizes}">'
            f'<img src="/img/sho-{name}-900.webp" srcset="{wb}" sizes="{sizes}" width="{w}" height="900" alt="{alt}" {load}></picture>')


def sho_fig(name, word, yomi, meaning, cls=""):
    return (f'<figure class="sho-fig {cls}">{sho_pic(name, "書「" + word + "」", "160px")}'
            f'<figcaption><b>{word}</b>{f'<span class="yomi">{yomi}</span>' if yomi else ''}<span>{meaning}</span></figcaption></figure>')


CALLIGRAPHY = sho_fig("ryuryoku", "柳緑花紅", "", "柳は緑、<br>花は紅。<br>それぞれが、<br>本来の姿で輝く。", "sho")


# =====================================================================
# 案C：中間
# =====================================================================
CSS_C = """
.sub-head h1 .h1p{display:inline-block}
.bpic{margin:var(--space-4) 0}
.bpic img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:8px;display:block}
.tint .tp img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:6px;display:block;margin-bottom:var(--space-2);background:#fff}
.camp-hero{margin:var(--space-4) 0 var(--space-2)}.camp-hero img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:8px;display:block}
.camp-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:var(--space-2);margin-bottom:var(--space-4)}
@media (min-width:900px){.camp-grid{grid-template-columns:repeat(4,1fr)}}
.camp-grid figure{margin:0}.camp-grid img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:6px;display:block}
.camp-grid figcaption{font-size:.8125rem;color:var(--color-text-muted);margin-top:6px}
.camp-ex{border:1px solid var(--color-border);border-radius:8px;padding:var(--space-3);margin-top:var(--space-4);background:#fff}
.camp-ex h3 small{font-size:.875rem;font-weight:500;color:var(--color-text-muted)}
.camp-days{display:grid;gap:var(--space-3);margin:var(--space-3) 0}
@media (min-width:900px){.camp-days{grid-template-columns:1fr 1fr}}
.cd-h{font-weight:700;color:var(--color-accent);margin:0 0 var(--space-1)}
.bpic.narrow{max-width:760px;margin-left:auto;margin-right:auto}
.intro-pic{display:grid;gap:var(--space-3);align-items:center;margin-bottom:var(--space-4)}
.intro-pic>p{margin:0}
.intro-pic .ip-pic img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:8px;display:block}
@media (min-width:900px){.intro-pic{grid-template-columns:1fr 1fr;gap:var(--space-5)}}
@media (min-width:1024px){.three .tp img{height:220px;aspect-ratio:auto}}
.three .tp img{width:100%;height:auto;aspect-ratio:4/3;max-height:240px;object-fit:cover;border-radius:8px;display:block;margin-bottom:var(--space-3)}
.promise-bg{background:#F3EEEC url(/img/top-mist-960.webp) center bottom/cover no-repeat;padding-bottom:clamp(180px,30vw,360px)}
@media (min-width:960px){.promise-bg{background-image:url(/img/top-mist-1600.webp)}}
/* ===== C案：白×墨×朱 ===== */
.lcards { display: grid; gap: var(--space-3); }
@media (min-width: 640px) { .lcards { grid-template-columns: 1fr 1fr; } }
@media (min-width: 1024px) { .lcards { grid-template-columns: repeat(3, 1fr); } }
.lc { display: flex; flex-direction: column; background: #fff; border: 1px solid var(--color-border); border-radius: 12px; overflow: hidden; text-decoration: none; box-shadow: 0 4px 18px rgba(28,28,28,.06); transition: transform .2s, box-shadow .2s; }
.lc:hover { transform: translateY(-2px); box-shadow: 0 10px 28px rgba(28,28,28,.1); }
.lc-art { display: block; background: #FDF8F6; }
.lc-art img { width: 100%; height: auto; aspect-ratio: 16/10; object-fit: cover; display: block; }
.lc-art .art { width: 100%; max-width: 240px; height: auto; display: block; margin: 0 auto; }
.lc-b { display: flex; flex-direction: column; gap: 6px; padding: var(--space-2) var(--space-3) var(--space-3); flex: 1; }
.lc h3 { font-size: 1.125rem; line-height: 1.5; margin: 0; }
.lc p { font-size: .875rem; color: var(--color-text-muted); margin: 0; }
.lc .more { margin-top: auto; padding-top: var(--space-1); font-weight: 700; color: var(--color-accent); display: inline-flex; align-items: center; gap: 4px; }
.label { letter-spacing: .1em; }
.link-arrow { font-weight: 700; border-bottom: 2px solid var(--color-accent); }
.link-arrow .icon { color: var(--color-accent); }
.cta { background: var(--color-accent); color: #fff; border: 0; }
.cta .label { color: rgba(255,255,255,.85); }
.cta .btn-primary { background: #fff; color: var(--color-accent); }
.cta .btn-primary:hover { background: #FBEFEC; }
.cta .btn-secondary { background: transparent; color: #fff; border-color: #fff; }
.sub-head { background: linear-gradient(180deg, var(--color-tint), #fff); border-bottom: 0; }
.sub-head .label, .eyebrow { color: var(--color-accent); font-weight: 700; }
.subpage { counter-reset: blk; }
.blk:nth-of-type(even) { background: var(--color-tint-soft); }
.blk h2 { font-size: 1.5rem; line-height: 1.5; counter-increment: blk; }
.blk h2::before { content: counter(blk, decimal-leading-zero); display: block; font-family: var(--font-body); font-size: .8125rem; font-weight: 700; letter-spacing: .14em; color: var(--color-accent); margin-bottom: 4px; }
.blk h2::after { content: ""; display: block; width: 48px; height: 4px; border-radius: 2px; background: var(--color-accent); margin-top: 14px; }
.blk > .wrap > h2, .biz-page .blk > .wrap > h2 { border-top: 0; padding-top: 0; margin-bottom: var(--space-4); }
@media (min-width: 640px) { .blk h2 { font-size: 1.875rem; } }
@media (min-width: 1024px) { .blk-grid > h2 { font-size: 1.5rem; letter-spacing: .02em; } .blk-body { border-top: 0; padding-top: 0; } }
.blk h3 { color: var(--color-text); }
.mc, .voice, .checks li, .sub, .base, .tint { border-radius: 12px; }
.mc { box-shadow: 0 4px 18px rgba(28,28,28,.06); }
.mc .price { color: var(--color-accent); font-weight: 700; }
a.mc:hover, .sub:hover { border-color: var(--color-accent); }
.steps b, .faq summary, .tbl tbody th { font-weight: 700; }
.steps li::before, .faq summary::before, .toc a::before { color: var(--color-accent); font-weight: 700; }
.checks .icon, .biz-page .checks .icon { color: var(--color-accent); }
.list li::marker { color: var(--color-accent); }
.flow4 li { background: var(--color-tint); }
.flow4 li:not(:last-child)::after { color: var(--color-accent); }
.mark { background: linear-gradient(transparent 62%, rgba(194,65,45,.2) 62%); font-weight: 700; }
.blk .csteps h3, .blk .use h3 { margin: 0; }
@media (min-width: 640px) {
  .tbl thead th { background: var(--color-text); color: #fff; font-weight: 700; font-size: .875rem; padding: 12px 14px; border: 0; }
  .tbl tbody th, .tbl tbody td { padding: 14px; }
  .tbl tbody tr:nth-child(even) > * { background: #FAF7F5; }
  .tbl { border: 1px solid var(--color-border); }
}
@media (max-width: 639px) { .tbl tbody tr:first-child, .biz-page .tbl tbody tr:first-child { border-top: 2px solid var(--color-text); } }
"""

css_c = """
.fv { padding: var(--space-4) 0 var(--space-5); }
.fv-grid { display: grid; gap: var(--space-4); }
.fv-copy { display: grid; grid-template-columns: auto 1fr; gap: var(--space-3); align-items: start; }
.fv-catch { writing-mode: vertical-rl; font-size: 1.875rem; line-height: 1.6; letter-spacing: 0.16em; white-space: nowrap; }
.fv-text { display: flex; flex-direction: column; justify-content: flex-end; gap: var(--space-3); height: 100%; }
.sho-fig { display: flex; align-items: flex-end; gap: var(--space-2); margin: 0; }
.sho-fig picture { flex: none; width: 110px; }
.sho-fig.tall picture { width: auto; }
.sho-fig.tall img { height: 260px; width: auto; }
.sho-fig.sq picture { width: 170px; }
.sho-fig.mid picture { width: 160px; }
.blk .wrap > .sho-fig { margin-top: var(--space-4); }
.sho-fig img { display: block; width: 100%; height: auto; }
.sho-fig figcaption { word-break: keep-all; font-size: .8125rem; line-height: 1.8; color: var(--color-text-muted); display: flex; flex-direction: column; }
.sho-fig figcaption b { font-family: var(--font-heading); font-weight: 500; font-size: 1rem; color: var(--color-text); letter-spacing: .12em; }
.sho-fig figcaption .yomi { font-size: .75rem; letter-spacing: .04em; margin-bottom: 4px; }
.blk-body .sho-fig { margin-top: var(--space-4); }
.fv-photo { aspect-ratio: 4 / 3; display: block; overflow: hidden; }
.fv-photo img, picture.photo img { width: 100%; height: 100%; object-fit: cover; }
picture.photo { display: block; overflow: hidden; }
@media (min-width: 1024px) {
  .fv { min-height: min(88vh, 760px); display: flex; align-items: center; }
  .fv-grid { width: 100%; justify-items: center; }
  .fv-catch { font-size: 2.5rem; }
  .sho picture { width: 140px; }
  .fv-photo { aspect-ratio: 4 / 5; }
}

.trust { margin-top: var(--space-5); text-align: center; }
.trust ul { text-align: center; }
.trust li { align-items: center; }
.trust-cap { font-size: .8125rem; color: var(--color-text-muted, #6b665e); letter-spacing: .08em; margin: 0 0 var(--space-2); }
.trust ul { list-style: none; padding: 0; margin: 0 0 var(--space-2); display: grid; gap: var(--space-2); }
@media (min-width: 640px) { .trust ul { grid-template-columns: repeat(3, 1fr); gap: var(--space-3); } }
.trust li { display: flex; flex-direction: column; gap: 4px; }
.trust b { font-family: var(--font-heading, "Shippori Mincho", serif); font-weight: 700; font-size: 1.75rem; color: var(--color-accent); line-height: 1.4; }
.trust span { font-size: .875rem; line-height: 1.7; }
.promise h2 { font-size: 1.5rem; line-height: 1.7; margin-bottom: var(--space-3); }
@media (min-width: 640px) { .promise h2 { font-size: 2rem; } }

.aud { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .aud { grid-template-columns: 1fr 1fr; } }
.aud-card { border-radius: 4px; padding: var(--space-4) var(--space-3); display: flex; flex-direction: column; gap: var(--space-2); text-decoration: none; border: 1px solid transparent; transition: border-color .2s; }
@media (min-width: 640px) { .aud-card { padding: var(--space-4); } }
.aud-card:hover { border-color: var(--color-text); }
.aud-card:hover .more .icon { transform: translateX(4px); }
.aud-card.biz { background: var(--color-business-tint); }
.aud-card.biz .tag { color: var(--color-business); }
.aud-card.per { background: var(--color-personal-tint); }
.aud-card .tag { display: inline-flex; align-items: center; gap: var(--space-1); font-size: 0.8125rem; letter-spacing: 0.08em; }
.aud-card ul { list-style: none; margin: var(--space-1) 0 0; padding: 0; border-top: 1px solid rgba(31,30,28,.12); }
.aud-card li { padding: 10px 0; border-bottom: 1px solid rgba(31,30,28,.12); font-size: 0.9375rem; display: flex; justify-content: space-between; gap: var(--space-2); }
.aud-card li span:last-child { color: var(--color-text-muted); white-space: nowrap; }
.more { display: inline-flex; align-items: center; gap: var(--space-0); font-size: 0.9375rem; margin-top: auto; padding-top: var(--space-2); }
.more .icon { transition: transform .2s; }

.subs { display: grid; gap: var(--space-2); margin-top: var(--space-3); }
@media (min-width: 640px) { .subs { grid-template-columns: repeat(3, 1fr); } }
.sub { background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 4px; padding: var(--space-3); text-decoration: none; display: grid; grid-template-columns: auto 1fr auto; gap: var(--space-2); align-items: center; min-height: 44px; transition: border-color .2s; }
.sub:hover { border-color: var(--color-text); }
.sub:hover .icon:last-child { transform: translateX(4px); }
.sub .icon:last-child { transition: transform .2s; }
.sub b { font-weight: normal; font-family: var(--font-heading); font-size: 1.0625rem; display: block; }
.sub small { color: var(--color-text-muted); }

.about-head { display: grid; gap: var(--space-3); margin-bottom: var(--space-4); }
@media (min-width: 1024px) { .about-head { grid-template-columns: 1fr 1fr; align-items: end; } }
.three { display: grid; gap: 0; border-top: 1px solid var(--color-text); }
@media (min-width: 1024px) { .three { grid-template-columns: repeat(3, 1fr); } }
.three > div { padding: var(--space-3) 0; border-bottom: 1px solid var(--color-border); }
@media (min-width: 1024px) { .three > div { padding: var(--space-4) var(--space-3) var(--space-4) 0; border-bottom: 0; } .three > div + div { border-left: 1px solid var(--color-border); padding-left: var(--space-3); } }
.three .n { font-family: var(--font-heading); font-size: 2rem; color: var(--color-text-muted); line-height: 1; display: block; margin-bottom: var(--space-2); }
.three h3 { margin-bottom: var(--space-1); }
.three p { font-size: 0.9375rem; }

/* --- C案 TOP --- */
.hero { background: linear-gradient(180deg, var(--color-tint), #fff); padding: var(--space-4) 0 var(--space-6); }
.hero-grid { display: grid; gap: var(--space-4); align-items: center; }
.hero-sho { display: flex; flex-direction: column; gap: var(--space-3); align-items: stretch; }
.hero-sho .hero-img img { display: block; width: 100%; height: auto; aspect-ratio: 4/3; object-fit: cover; object-position: 75% center; border-radius: 8px; }
.hero-sho .fv-catch { font-family: var(--font-heading); font-weight: 700; font-size: 1.625rem; line-height: 1.6; letter-spacing: .16em; white-space: nowrap; margin: 0; max-width: none; }
.hero-sho { gap: 0; }
.hero-sho { position: relative; }
.hero-sho .hero-img { position: relative; display: block; }
.hero-sho .hero-img::after { content: ""; position: absolute; inset: 0; border-radius: 8px; background: linear-gradient(90deg, rgba(255,255,255,.55), rgba(255,255,255,0) 55%); pointer-events: none; }
.hero-sho .sho-fig { position: absolute; left: 7%; top: 50%; transform: translateY(-50%); flex-direction: row; align-items: flex-end; gap: var(--space-2); }
.hero-sho .sho-fig picture { width: 96px; }
.hero-sho .sho-fig figcaption, .hero-sho .sho-fig figcaption b { color: #2b2b2b; text-shadow: 0 0 8px rgba(255,255,255,.9), 0 0 2px rgba(255,255,255,.9); }
.hero-sho .sho-fig figcaption { align-items: flex-start; text-align: left; white-space: nowrap; }
.hero-copy .eyebrow { margin: 0 0 var(--space-1); font-size: .875rem; letter-spacing: .12em; }
.hero-copy h1 { font-size: 2rem; line-height: 1.45; letter-spacing: .04em; }
.hero-copy > p { margin-top: var(--space-2); }
.btns { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: var(--space-3) 0 var(--space-2); }
.doors { display: grid; gap: var(--space-2); margin-top: calc(-1 * var(--space-4)); position: relative; }
.door { display: flex; flex-direction: column; gap: 6px; background: #fff; border-radius: 12px; border-top: 5px solid var(--color-accent); box-shadow: 0 8px 28px rgba(28,28,28,.09); padding: var(--space-3); text-decoration: none; transition: transform .2s, box-shadow .2s; }
.door:hover { transform: translateY(-2px); box-shadow: 0 12px 32px rgba(28,28,28,.13); }
.door.ceo { border-top-color: var(--color-text); }
.door.per { border-top-color: #D98B7E; }
.door .ic { width: 48px; height: 48px; border-radius: 50%; background: var(--color-tint); color: var(--color-accent); display: grid; place-items: center; }
.door.ceo .ic { background: var(--color-text); color: #fff; }
.door .tag { font-size: .75rem; font-weight: 700; letter-spacing: .14em; color: var(--color-accent); margin-top: var(--space-1); }
.door h2 { font-size: 1.375rem; }
.door p { font-size: .9375rem; margin: 0; }
.door .more { font-weight: 700; color: var(--color-accent); }
.h2c { margin-bottom: var(--space-4); }
.h2c .no { display: block; font-size: .8125rem; font-weight: 700; letter-spacing: .14em; color: var(--color-accent); margin-bottom: 4px; }
.h2c h2 { font-size: 1.75rem; line-height: 1.45; }
.h2c h2::after { content: ""; display: block; width: 56px; height: 4px; border-radius: 2px; background: var(--color-accent); margin-top: 14px; }
.mark { background: linear-gradient(transparent 62%, rgba(194,65,45,.2) 62%); font-weight: 700; }
.csteps { list-style: none; margin: var(--space-4) 0 var(--space-2); padding: 0; display: grid; gap: var(--space-3); }
.csteps li { position: relative; background: #fff; border: 2px solid var(--color-text); border-radius: 12px; padding: var(--space-3) var(--space-2) var(--space-2); display: flex; flex-direction: column; }
.csteps .n { position: absolute; top: -14px; left: 16px; background: var(--color-text); color: #fff; font-size: .75rem; font-weight: 700; letter-spacing: .1em; padding: 2px 12px; border-radius: 20px; }
.csteps li:first-child { border-color: var(--color-accent); }
.csteps li:first-child .n { background: var(--color-accent); }
.csteps h3 { font-size: 1.25rem; }
.csteps .what { font-weight: 700; font-size: .9375rem; margin: 6px 0 4px; }
.csteps .kw { font-size: .8125rem; color: var(--color-text-muted); margin: 0; }
.csteps .pr { margin-top: auto; padding-top: var(--space-1); border-top: 1px dashed var(--color-border); display: flex; flex-direction: column; font-size: .8125rem; }
.csteps .pr b { color: var(--color-accent); font-size: 1.125rem; font-family: var(--font-heading); }
.ceo-band { background: var(--color-text); color: #fff; padding: var(--section-gap) 0; }
.ceo-band .h2c .no { color: #F0A493; }
.ceo-band .h2c h2::after { background: #fff; }
.bz-grid { display: grid; gap: var(--space-2); margin: var(--space-3) 0; }
.bz { display: block; background: rgba(255,255,255,.07); border: 1px solid rgba(255,255,255,.28); border-radius: 12px; padding: var(--space-3); text-decoration: none; transition: background-color .2s; }
.bz:hover { background: rgba(255,255,255,.14); }
.bz h3 { font-size: 1.125rem; } .bz p { margin: 4px 0 0; opacity: .85; font-size: .9375rem; }
.btn-light { background: #fff; color: var(--color-text); }
.btn-light:hover { background: var(--color-tint); }
.pmenu { display: grid; gap: var(--space-2); margin-top: var(--space-3); }
.pm { display: grid; grid-template-columns: 1fr auto; align-items: center; column-gap: var(--space-2); background: #fff; border: 1px solid var(--color-border); border-left: 5px solid var(--color-accent); border-radius: 12px; padding: var(--space-2) var(--space-3); text-decoration: none; box-shadow: 0 4px 18px rgba(28,28,28,.05); }
.pm b { font-family: var(--font-heading); font-size: 1.125rem; } .pm small { grid-row: 2; color: var(--color-text-muted); }
.pm span { grid-row: 1 / 3; grid-column: 2; color: var(--color-accent); font-weight: 700; font-family: var(--font-heading); font-size: 1.125rem; }
.tint-band { background: var(--color-tint-soft); }
.three .n { color: var(--color-accent); font-weight: 700; }
.trust-cap { margin-left: auto !important; margin-right: auto !important; max-width: none; }
@media (max-width: 639px) {
  .hero { padding-top: var(--space-3); }
  .hero-sho .fv-catch { font-size: 1.375rem; }
  .hero-sho .sho-fig picture { width: 64px; }
  .hero-sho .sho-fig { left: 5%; gap: var(--space-1); }
  .hero-sho .sho-fig figcaption { font-size: .75rem; line-height: 1.7; }
  .hero-sho .hero-img img { aspect-ratio: 3/2; }
  .hero-grid { gap: var(--space-3); }
}
@media (min-width: 640px) { .pmenu { grid-template-columns: repeat(3, 1fr); } .csteps { grid-template-columns: 1fr 1fr; } }
@media (min-width: 1024px) {
  .hero { padding: var(--space-5) 0 var(--space-7); }
  .hero-grid { grid-template-columns: 7fr 5fr; }
  .hero-sho .fv-catch { font-size: 2.25rem; }
  .hero-copy h1 { font-size: 2.75rem; }
  .doors { grid-template-columns: repeat(3, 1fr); gap: var(--space-3); margin-top: calc(-1 * var(--space-6)); }
  .csteps { grid-template-columns: repeat(4, 1fr); }
  .bz-grid { grid-template-columns: repeat(3, 1fr); }
  .h2c h2 { font-size: 2.125rem; }
}
"""

TRUST = """<div class="trust">
  <p class="trust-cap">鑑定士 萩原江里の経歴</p>
  <ul>
    <li><b>1000人以上</b><span>の鑑定を経て、鑑定体系を創り上げる</span></li>
    <li><b>紹介のみで10年</b><span>芸能人や上場企業の経営者などの鑑定</span></li>
    <li><b>美容経験25年</b><span>一人ひとりと向き合ってきた経験から鑑定へ</span></li>
  </ul>
  <a class="link-arrow" href="/profile/eri/">萩原江里のプロフィール%s</a>
</div>"""

LEARN = [
    ("/sanmeigaku/", ("sm-forest", "朝霧の森に差し込む光"), "算命学とは", "算命学の歴史と、「人間は自然物である」という自然思想。算命学の目的と、運勢を良くする方程式。"),
    ("/business/why/", ("why-go", "対局の途中の碁盤"), "なぜ経営者は算命学を取り入れるのか", "経営者は、判断の連続です。選択肢を狭め、苦労すべきポイントを精査する。事業承継・採用・出店での使い方。"),
    ("/timing/", ("tm-hourglass", "砂時計と、つぼみと紅葉の枝"), "算命学で読む「攻めどき」と「守りどき」", "大運・年運・天中殺の3つの時間と、天中殺は悪いことが起きる時期ではない、という考え方。"),
    ("/naming/", ("nm-paper", "白い半紙と文鎮、筆"), "姓名判断に吉凶はない", "字画の正しい数え方と、生まれたときの名前をベースに鑑定する理由。"),
    ("/business/personal-or-business/", ("pob-split", "湯呑みと一輪挿し、名刺入れと手帳"), "個人鑑定と企業鑑定のちがい", "「ご自身の人生」のご相談か、「会社の判断」のご相談か。4つの問いで見分けます。"),
]


def learn_cards(items=LEARN):
    return '<div class="lcards">' + "".join(
        f'<a class="lc" href="{h}"><span class="lc-art">{pic(im[0], [800], 800, 533, im[1], "", "(min-width: 1024px) 360px, 100vw")}</span><span class="lc-b"><h3>{t}</h3><p>{d}</p><span class="more">読む{icon("arrow")}</span></span></a>'
        for h, im, t, d in items) + "</div>"


COURSES = [
    ("入門講座", "家族や周りの人の性格、才能がわかる", "陰陽五行論｜十大主星｜十二大従星｜純濁・身強身弱", "1回2時間×全5回（合計10時間）", "150,000円（税込）"),
    ("初級講座", "宿命を深堀り人生の目的や星の活かし方がわかる", "適職｜循環法｜回転法｜教育法", "4時間×2回or2時間×4回（合計8時間）", "120,000円（税込）"),
    ("中級講座", "宿命を活かす/気をつけるタイミングがわかる", "天中殺｜干合｜律音納音", "4時間×2回or2時間×4回（合計8時間）", "120,000円（税込）"),
    ("鑑定士養成", "位相法・守護神法・鑑定例題など", "", "その人のペースに合わせて", "2時間33,000円（税込）"),
]


def course_steps():
    return '<ol class="csteps">' + "".join(
        f'<li><span class="n">STEP {i + 1}</span><h3>{n}</h3><p class="what">{w}</p>'
        + (f'<p class="kw">{k}</p>' if k else "") + f'<p class="pr"><span>{h}</span><b>{p}</b></p></li>'
        for i, (n, w, k, h, p) in enumerate(COURSES)) + "</ol>"


body_c = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">山梨・東京・オンライン</p>
      <h1>算命学を学ぶ・<br>鑑定を受けるなら<br>Ringbell</h1>
      <p>算命学と姓名判断で、その人が生まれ持った性質と巡ってくる時期を読み解きます。</p>
      <div class="btns">
        <a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener" data-fv-cta>講座について相談する{icon("arrow")}</a>
        <a class="btn btn-secondary" href="{LINE_URL}" target="_blank" rel="noopener">鑑定を予約する</a>
      </div>
      <p class="label">山梨・甲府／東京・代官山　対面・電話・Zoom</p>
    </div>
    <div class="hero-sho">
      {pic("top-ryuryoku", [800, 1200], 1200, 800, "しだれ柳の緑と紅い椿", "hero-img", "(min-width: 900px) 40vw, 100vw", True)}
      {CALLIGRAPHY}
    </div>
  </div>
</section>

<div class="wrap">
  <div class="doors">
    <a class="door sch" href="/school/"><span class="ic">{icon("book", "icon icon-24")}</span><span class="tag">SCHOOL</span><h2>算命学を学ぶ</h2><p>生まれ持った性質の違いを知り、自分と周りの人に活かす。算命学を基礎から学べる講座です。</p><span class="more">スクール・講座を見る{icon("arrow")}</span></a>
    <a class="door ceo" href="/business/"><span class="ic">{icon("briefcase", "icon icon-24")}</span><span class="tag">FOR CEO</span><h2>経営者・社長の方へ</h2><p>経営者の判断、配置・育成、チームづくりに、「人とタイミング」の物差しを。</p><span class="more">法人のご相談を見る{icon("arrow")}</span></a>
    <a class="door per" href="/personal/"><span class="ic">{icon("user", "icon icon-24")}</span><span class="tag">PERSONAL</span><h2>鑑定を受ける</h2><p>人間関係やお仕事・結婚やお引越しなど、ご自身の人生のご相談を。</p><span class="more">個人鑑定を見る{icon("arrow")}</span></a>
  </div>
  {TRUST % icon("arrow")}
</div>

<section class="section fade" id="school">
  <div class="wrap">
    <div class="h2c"><span class="no">01 ／ SCHOOL</span><h2>算命学スクール・講座</h2></div>
    <div class="intro-pic"><p>入門・初級・中級・鑑定士養成の4段階。<span class="mark">入門だけの受講もできます。</span><br>講座は基本オンライン。お一人でも、ご家族や会社の仲間と一緒のグループでも受講できます。</p>{pic("top-study", [1200, 800], 1200, 800, "机の上に開いたノートと万年筆、ノートパソコン、湯呑み", "ip-pic", "(min-width: 900px) 520px, 100vw")}</div>
    {course_steps()}
    <p class="small muted">料金はすべて税込。①②③は3名以上のグループ受講していただいた方には一人1時間のアフターフォローをプレゼントします</p>
    <p><a class="btn btn-primary" href="/school/">スクールの詳細を見る{icon("arrow")}</a></p>
  </div>
</section>

<section class="ceo-band fade">
  <div class="wrap">
    <div class="h2c"><span class="no">02 ／ FOR CEO</span><h2>経営者・社長の方へ</h2></div>
    <div class="intro-pic"><p>経営者は、判断の連続です。算命学を取り入れている経営者の方からよく言われるのは、「選択肢を狭められる」というメリットです。</p>{pic("top-ceo", [1200, 800], 1200, 800, "夜の書斎のデスクに置かれた革の手帳と万年筆", "ip-pic", "(min-width: 900px) 520px, 100vw")}</div>
    <div class="bz-grid">
      <a class="bz" href="/business/consulting/"><h3>経営者の経営相談</h3><p>企業鑑定 99,000円〜</p></a>
      <a class="bz" href="/business/hr/"><h3>人事×算命学</h3><p>顧問 月額110,000円〜</p></a>
      <a class="bz" href="/business/training/"><h3>企業研修 YOUR CARDS for TEAM</h3><p>10名 198,000円〜</p></a>
    </div>
    <p><a class="btn btn-light" href="/business/">法人のご相談を見る{icon("arrow")}</a></p>
  </div>
</section>

<section class="section fade">
  <div class="wrap">
    <div class="h2c"><span class="no">03 ／ PERSONAL</span><h2>鑑定を受ける</h2></div>
    <div class="intro-pic"><p>人間関係やお仕事・結婚やお引越しなど、ご自身の人生のご相談を。<br>宿命鑑定では、70ページ以上のオリジナル鑑定資料をお渡しします。</p>{pic("top-kantei", [1200, 800], 1200, 800, "和紙の表紙の鑑定資料とお茶", "ip-pic", "(min-width: 900px) 520px, 100vw")}</div>
    <div class="pmenu">
      <a class="pm" href="/personal/"><b>宿命鑑定</b><small>3時間・鑑定書付</small><span>38,500円</span></a>
      <a class="pm" href="/personal/"><b>お試し鑑定</b><small>60分</small><span>19,800円</span></a>
      <a class="pm" href="/personal/"><b>リピート鑑定</b><small>30分</small><span>8,800円〜</span></a>
    </div>
    <div class="subs">
      <a class="sub" href="/naming/">{icon("pen")}<span><b>命名</b><small>会社名・屋号／お子さま</small></span>{icon("arrow")}</a>
      <a class="sub" href="/timing/">{icon("clock")}<span><b>タイミングの相談</b><small>90分 25,300円〜</small></span>{icon("arrow")}</a>
      <a class="sub" href="/techo/">{icon("book")}<span><b>オーダーメイド手帳</b><small>60分 22,000円〜</small></span>{icon("arrow")}</a>
    </div>
    <p class="small muted" style="margin-top:var(--space-2)">個人鑑定の料金はすべて税込</p>
  </div>
</section>

<section class="section fade tint-band">
  <div class="wrap">
    <div class="about-head">
      <div><div class="h2c" style="margin:0"><span class="no">04 ／ ABOUT</span><h2>算命学でわかること</h2></div></div>
      <p>生年月日から、その人がもともと持っている性質と、時期による変化を読みます。<br><a class="link-arrow" href="/sanmeigaku/">算命学とは{icon("arrow")}</a></p>
    </div>
    <div class="three">
      <div>{pic("top-sprout", [600, 400], 600, 600, "鉢から伸びる若い芽", "tp", "(min-width: 1024px) 360px, 100vw")}<span class="n">1</span><h3>資質</h3><p>前に立って引っ張る人か、仕組みをまとめる人か。一から立ち上げる人か、受け継いで伸ばす人か</p></div>
      <div>{pic("top-branch", [600, 400], 600, 600, "つぼみと紅葉がついた一本の枝", "tp", "(min-width: 1024px) 360px, 100vw")}<span class="n">2</span><h3>攻めどき・守りどき</h3><p>大運（10年ごとの流れ）と天中殺から、動くのに向く時期と、土台を固めるのに向く時期</p></div>
      <div>{pic("top-bowls", [600, 400], 600, 600, "白磁と墨色の器、朱色の小皿", "tp", "(min-width: 1024px) 360px, 100vw")}<span class="n">3</span><h3>人との組み合わせ</h3><p>家族・右腕・部下との相性と、役割分担</p></div>
    </div>
  </div>
</section>

<section class="section fade">
  <div class="wrap">
    <div class="h2c"><span class="no">05 ／ LEARN</span><h2>算命学を知る</h2></div>
    <p>算命学の考え方や、暮らし・経営での使い方をまとめています。</p>
    {learn_cards(LEARN[:3])}
    <p style="margin-top:var(--space-3)"><a class="btn btn-secondary" href="/learn/">読みものをすべて見る{icon("arrow")}</a></p>
  </div>
</section>

<section class="section promise promise-bg fade">
  <div class="wrap wrap-text">
    <p class="label">Ringbellの考え方</p>
    <h2 style="margin-top:8px">違いを生むのは、<br>「誰が」「どの役割で」「いつ」動くか。</h2>
    <p>占いを「当てもの」として扱わず、生年月日と名前から、その人が生まれ持った性質と巡ってくる時期を読み解きます。個人の鑑定に加えて、経営者の判断や人事、会社名・お子さまの名付けのご相談も受けています。</p>
  </div>
</section>
"""


# =====================================================================
# 案C 完成版（上部＋下部）→ top.html
# =====================================================================
css_c_lower = """
/* --- 鑑定士 --- */
.people { display: grid; gap: var(--space-5); }
@media (min-width: 640px) { .people { grid-template-columns: 1fr 1fr; gap: var(--space-4); } }
.person { display: grid; gap: var(--space-3); align-content: start; }
.person .photo { aspect-ratio: 4 / 5; border-radius: 0; }
@media (min-width: 1024px) { .person { grid-template-columns: 200px 1fr; gap: var(--space-4); } }
.person .role { font-size: 0.8125rem; letter-spacing: 0.08em; color: var(--color-text-muted); margin-bottom: var(--space-1); }
.person h3 { font-size: 1.5rem; margin-bottom: var(--space-2); }
.person ul { list-style: none; margin: 0 0 var(--space-3); padding: 0; border-top: 1px solid var(--color-border); }
.person li { padding: 10px 0; border-bottom: 1px solid var(--color-border); font-size: 0.9375rem; line-height: 1.7; }
.person .charge { font-size: 0.875rem; color: var(--color-text-muted); margin-bottom: var(--space-2); }
.link-arrow { display: inline-flex; align-items: center; gap: var(--space-0); min-height: 44px; text-decoration: none; font-size: 0.9375rem; border-bottom: 1px solid var(--color-text); }
.link-arrow .icon { transition: transform .2s; }
.link-arrow:hover .icon { transform: translateX(4px); }
.together { margin-top: var(--space-4); padding-top: var(--space-3); border-top: 1px solid var(--color-border); }

/* --- 拠点 --- */
.bases { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .bases { grid-template-columns: 1fr 1fr; } }
.base { background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 4px; overflow: hidden; display: flex; flex-direction: column; }
.base .photo { aspect-ratio: 16 / 9; border: 0; border-bottom: 1px solid var(--color-border); }
.base-body { padding: var(--space-3); display: flex; flex-direction: column; gap: var(--space-2); flex: 1; }
@media (min-width: 640px) { .base-body { padding: var(--space-4); } }
.base h3 { display: flex; align-items: baseline; gap: var(--space-2); }
.base h3 span { font-family: var(--font-body); font-size: 0.8125rem; letter-spacing: 0.08em; color: var(--color-text-muted); }
.base dl { margin: 0; display: grid; gap: var(--space-1); font-size: 0.9375rem; }
.base dl div { display: grid; grid-template-columns: 7em 1fr; gap: var(--space-2); padding: 6px 0; border-bottom: 1px solid var(--color-border); }
.base dt { color: var(--color-text-muted); font-size: 0.875rem; }
.base dd { margin: 0; line-height: 1.7; }
.map-slot { margin-top: var(--space-1); }
.map-btn { display: inline-flex; align-items: center; gap: var(--space-1); min-height: 44px; padding: 0; background: none; border: 0; border-bottom: 1px solid var(--color-text); font: inherit; font-size: 0.9375rem; color: var(--color-text); cursor: pointer; }
.map-slot iframe { width: 100%; aspect-ratio: 4 / 3; border: 1px solid var(--color-border); display: block; }
.base .foot { margin-top: auto; padding-top: var(--space-2); display: flex; flex-wrap: wrap; gap: var(--space-3); justify-content: space-between; align-items: center; }
.online { margin-top: var(--space-3); display: flex; gap: var(--space-2); align-items: flex-start; font-size: 0.9375rem; }

/* --- コラム --- */
.col-head { display: flex; align-items: end; justify-content: space-between; gap: var(--space-2); margin-bottom: var(--space-4); }
.cols { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--color-text); }
.cols a { display: grid; gap: var(--space-1); padding: var(--space-3) 0; border-bottom: 1px solid var(--color-border); text-decoration: none; }
@media (min-width: 1024px) { .cols a { grid-template-columns: 9rem 8rem 1fr auto; align-items: center; gap: var(--space-3); } }
@media (max-width: 1023px) { .cols a { grid-template-columns: auto 1fr; column-gap: var(--space-2); } .cols .t { grid-column: 1 / -1; } }
.cols-empty a { grid-template-columns: 8rem 1fr auto !important; }
.cols time, .cols .cat { font-size: 0.8125rem; letter-spacing: 0.08em; color: var(--color-text-muted); }
.cols .t { font-family: var(--font-heading); font-size: 1.0625rem; line-height: 1.7; }
.cols .icon { display: none; transition: transform .2s; }
@media (min-width: 1024px) { .cols .icon { display: block; } }
.cols a:hover .t { text-decoration: underline; text-underline-offset: 6px; text-decoration-thickness: 1px; }
.cols a:hover .icon { transform: translateX(4px); }

/* --- CTA --- */
.cta { background: var(--color-surface); border-top: 1px solid var(--color-border); border-bottom: 1px solid var(--color-border); }
.cta-grid { display: grid; gap: var(--space-4); }
@media (min-width: 1024px) { .cta-grid { grid-template-columns: 1fr auto; align-items: center; gap: var(--space-6); } }
.cta h2 { margin: 8px 0 var(--space-2); }
.cta .actions { display: flex; flex-wrap: wrap; gap: var(--space-2); }

/* --- フッター --- */
.site-footer { padding: var(--space-5) 0 var(--space-4); font-size: 0.875rem; }
.foot-grid { display: grid; gap: var(--space-4); }
@media (min-width: 1024px) { .foot-grid { grid-template-columns: 1.2fr 1fr 1fr; } }
.site-footer .logo { font-size: 1.125rem; display: inline-block; margin-bottom: var(--space-2); }
.site-footer h3 { font-size: 0.9375rem; margin-bottom: var(--space-1); }
.site-footer ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }
.site-footer ul a { display: inline-block; padding: 8px 0; text-decoration: none; }
.site-footer ul a:hover { text-decoration: underline; text-underline-offset: 4px; }
.copy { margin-top: var(--space-5); padding-top: var(--space-3); border-top: 1px solid var(--color-border); display: flex; flex-wrap: wrap; gap: var(--space-2); justify-content: space-between; color: var(--color-text-muted); font-size: 0.8125rem; }
.copy a { color: inherit; }
"""

body_c_lower = f"""
<section class="section fade" id="profile" style="padding-top:0">
  <div class="wrap">
    <div class="about-head">
      <div><p class="label">Profile</p><h2 style="margin-top:8px">鑑定士</h2></div>
      <p>個人の宿命鑑定は萩原江里が担当し、法人のご相談には2人で入ります。</p>
    </div>
    <div class="people">
      <article class="person">
        {pic("eri", [400, 800], 800, 1000, "鑑定士 萩原江里", "photo", "(min-width: 1024px) 200px, (min-width: 640px) 45vw, 100vw")}
        <div>
          <p class="role">鑑定士</p>
          <h3>萩原江里</h3>
          <ul>
            <li>美容経験25年。一人ひとりと向き合ってきた経験から鑑定へ</li>
            <li>芸能人や上場企業の経営者などの鑑定を、紹介のみで10年</li>
            <li>算命学・姓名判断・数秘を元に理論的に鑑定</li>
          </ul>
          <p class="charge">担当：個人の宿命鑑定・法人のご相談</p>
          <a class="link-arrow" href="/profile/eri/">プロフィールを見る{icon("arrow")}</a>
        </div>
      </article>
      <article class="person">
        {pic("hiroyuki", [400], 400, 500, "鑑定士 萩原寛之", "photo", "(min-width: 1024px) 200px, (min-width: 640px) 45vw, 100vw")}
        <div>
          <p class="role">鑑定士｜関係性デザイナー</p>
          <h3>萩原寛之</h3>
          <ul>
            <li>上場企業の人事部門で採用・労務・給与・制度構築。面接2,000名以上</li>
            <li>介護施設・保育園の立ち上げ、人事担当役員として組織開発</li>
            <li>算命学 約10年／姓名判断 約6年</li>
          </ul>
          <p class="charge">担当：法人研修・企業鑑定、経営・人事のご相談、命名</p>
          <div style="display:flex;flex-wrap:wrap;gap:var(--space-3)">
            <a class="link-arrow" href="/profile/hiroyuki/">プロフィールを見る{icon("arrow")}</a>
            <a class="link-arrow" href="https://www.instagram.com/hagiwara_hiroyuki22/" target="_blank" rel="noopener">Instagram{icon("arrow")}</a>
            <a class="link-arrow" href="https://note.com/hagi0210" target="_blank" rel="noopener">note{icon("arrow")}</a>
          </div>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section fade" id="access" style="padding-top:0">
  <div class="wrap">
    <div class="about-head">
      <div><p class="label">Access</p><h2 style="margin-top:8px">拠点</h2></div>
      <p>山梨・甲府と東京・代官山のサロンで、対面の鑑定を行っています。</p>
    </div>
    <div class="bases">
      <article class="base">
        {pic("kofu-base", [640, 1200], 1200, 675, "甲府のサロンの外観", "photo", "(min-width: 1024px) 520px, 100vw")}
        <div class="base-body">
          <h3>山梨・甲府<span>Kofu</span></h3>
          <dl>
            <div><dt>住所</dt><dd>〒400-0027<br>山梨県甲府市富士見1-3-22D</dd></div>
            <div><dt>アクセス</dt><dd>甲府駅から車で5分・徒歩20分ほど</dd></div>
            <div><dt>駐車場</dt><dd>あり</dd></div>
            <div><dt>営業日</dt><dd>定休日なし</dd></div>
          </dl>
          <div class="map-slot" data-map="山梨県甲府市富士見1-3-22">
            <button class="map-btn" type="button">{icon("arrow")}地図を表示する（Googleマップ）</button>
          </div>
          <div class="foot"><a class="link-arrow" href="/area/yamanashi/">甲府のサロンについて{icon("arrow")}</a></div>
        </div>
      </article>
      <article class="base">
        {pic("daikanyama-base", [640, 1200], 1200, 675, "代官山のサロンでの鑑定の様子", "photo", "(min-width: 1024px) 520px, 100vw")}
        <div class="base-body">
          <h3>東京・代官山<span>Daikanyama</span></h3>
          <dl>
            <div><dt>住所</dt><dd>東京都渋谷区<br><span class="small muted">詳しい場所はご予約時にお知らせします</span></dd></div>
            <div><dt>アクセス</dt><dd>代官山駅から徒歩6分<br>恵比寿駅から徒歩7分</dd></div>
            <div><dt>営業日</dt><dd>不定期（月に5日前後）</dd></div>
          </dl>
          <div class="foot"><a class="link-arrow" href="/area/daikanyama/">代官山のサロンについて{icon("arrow")}</a></div>
        </div>
      </article>
    </div>
    <p class="online">{icon("clock")}<span>遠方の方は、電話やZoomでの鑑定にも対応しています。</span></p>
  </div>
</section>

<section class="section fade" id="column" style="padding-top:0">
  <div class="wrap">
    <div class="col-head">
      <div><p class="label">Column</p><h2 style="margin-top:8px">新着コラム</h2></div>
      <a class="link-arrow" href="https://note.com/hagi0210" target="_blank" rel="noopener">noteで一覧を見る{icon("arrow")}</a>
    </div>
    <ul class="cols" id="note-list" aria-live="polite">
      <li class="cols-empty"><a href="https://note.com/hagi0210" target="_blank" rel="noopener"><span class="cat">note</span><span class="t">コラムはnoteで公開しています</span>{icon("arrow")}</a></li>
    </ul>
  </div>
</section>
<script>
fetch('/api/note').then(r => r.ok ? r.json() : null).then(d => {{
  if (!d || !d.items || !d.items.length) return;
  const ul = document.getElementById('note-list'), arrow = ul.querySelector('svg').outerHTML;
  ul.replaceChildren(...d.items.map(it => {{
    const li = document.createElement('li'), a = document.createElement('a');
    a.href = it.link; a.target = '_blank'; a.rel = 'noopener';
    const t = document.createElement('time'); t.textContent = it.date;
    const c = document.createElement('span'); c.className = 'cat'; c.textContent = 'note';
    const h = document.createElement('span'); h.className = 't'; h.textContent = it.title;
    a.append(t, c, h); a.insertAdjacentHTML('beforeend', arrow); li.append(a); return li;
  }}));
}}).catch(() => {{}});
</script>

<section class="section cta">
  <div class="wrap cta-grid">
    <div>
      <p class="label">Contact</p>
      <h2>ご予約・お問い合わせ</h2>
      <p>希望の鑑定種類や日程についてLINEでご連絡ください。<br>個人鑑定と企業鑑定のどちらか迷う場合も、ご相談内容をお送りいただければご案内します。</p>
    </div>
    <div class="actions">
      <a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener">LINEで相談・予約</a>
      <a class="btn btn-secondary" href="/business/personal-or-business/">個人鑑定と企業鑑定のちがい</a>
    </div>
  </div>
</section>
"""

footer_c = f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="logo" href="/">Ringbellの宿命鑑定<small>算命学スクール・鑑定・姓名判断</small></a>
        <p class="muted">山梨県甲府市富士見1-3-22D<br>東京都渋谷区</p>
      </div>
      <nav aria-label="ご相談メニュー">
        <h3>ご相談</h3>
        <ul>
          <li><a href="/business/">法人のご相談</a></li>
          <li><a href="/business/why/">なぜ経営者は算命学を取り入れるのか</a></li>
          <li><a href="/personal/">個人鑑定</a></li>
          <li><a href="/naming/company/">会社名・屋号の命名</a></li>
          <li><a href="/naming/baby/">赤ちゃんの名付け・命名相談</a></li>
          <li><a href="/timing/">算命学で読む「攻めどき」と「守りどき」</a></li>
        </ul>
      </nav>
      <nav aria-label="Ringbellについて">
        <h3>Ringbellについて</h3>
        <ul>
          <li><a href="/school/">スクール</a></li>
          <li><a href="/learn/">算命学を知る</a></li>
          <li><a href="/sanmeigaku/">算命学とは</a></li>
          <li><a href="/profile/">鑑定士</a></li>
          <li><a href="/area/yamanashi/">甲府のサロン</a></li>
          <li><a href="/area/daikanyama/">代官山のサロン</a></li>
          <li><a href="https://note.com/hagi0210" target="_blank" rel="noopener">コラム（note）</a></li>
        </ul>
      </nav>
    </div>
    <div class="copy">
      <span>&copy; 合同会社Ringbell</span>
      <a href="/legal/">特定商取引法に基づく表記</a>
    </div>
  </div>
</footer>
<script>
document.querySelectorAll('.map-slot').forEach(slot => {{
  slot.querySelector('.map-btn').addEventListener('click', () => {{
    const f = document.createElement('iframe');
    f.src = 'https://maps.google.com/maps?q=' + encodeURIComponent(slot.dataset.map) + '&output=embed';
    f.title = slot.dataset.map + 'の地図'; f.loading = 'lazy'; f.referrerPolicy = 'no-referrer-when-downgrade';
    slot.replaceChildren(f);
  }});
}});
</script>"""

KOFU = {"@type": "LocalBusiness", "@id": SITE + "/area/yamanashi/#place", "name": "Ringbellの宿命鑑定 甲府",
        "url": SITE + "/area/yamanashi/", "image": SITE + "/img/kofu-base-1200.webp", "parentOrganization": {"@id": ORG_ID},
        "address": {"@type": "PostalAddress", "postalCode": "400-0027", "addressRegion": "山梨県", "addressLocality": "甲府市", "streetAddress": "富士見1-3-22D", "addressCountry": "JP"}}
DAIKANYAMA = {"@type": "LocalBusiness", "@id": SITE + "/area/daikanyama/#place", "name": "Ringbellの宿命鑑定 代官山",
              "url": SITE + "/area/daikanyama/", "image": SITE + "/img/daikanyama-base-1200.webp", "parentOrganization": {"@id": ORG_ID},
              "address": {"@type": "PostalAddress", "addressRegion": "東京都", "addressLocality": "渋谷区", "addressCountry": "JP"}}
ERI = {"@type": "Person", "@id": SITE + "/profile/eri/#person", "name": "萩原江里", "jobTitle": "鑑定士", "url": SITE + "/profile/eri/",
       "worksFor": {"@id": ORG_ID}, "knowsAbout": ["算命学", "姓名判断", "数秘術"]}
HIRO = {"@type": "Person", "@id": SITE + "/profile/hiroyuki/#person", "name": "萩原寛之", "jobTitle": "鑑定士・関係性デザイナー",
        "url": SITE + "/profile/hiroyuki/", "worksFor": {"@id": ORG_ID}, "knowsAbout": ["算命学", "姓名判断", "人事", "組織開発"],
        "sameAs": [IG_HIRO, "https://note.com/hagi0210"]}
ORG = {"@type": "Organization", "@id": ORG_ID, "name": "合同会社Ringbell", "url": SITE + "/",
       "brand": {"@type": "Brand", "name": SITE_NAME}}
jsonld = ldjson([{"@type": "WebSite", "@id": SITE + "/#website", "name": SITE_NAME, "url": SITE + "/", "inLanguage": "ja", "publisher": {"@id": ORG_ID}},
                 ORG, KOFU, DAIKANYAMA, ERI, HIRO])

page("index.html", "", "算命学を学ぶ・鑑定を受けるならRingbell｜スクール・講座・鑑定（山梨・東京・オンライン）",
     "算命学を学ぶ・鑑定を受けるならRingbell。入門から鑑定士養成までの算命学スクール、経営者・社長の方の経営相談、個人の宿命鑑定。山梨・甲府と東京・代官山のサロン、オンラインでも。ご相談はLINEで。",
     css_c + css_c_lower + CSS_C, body_c + body_c_lower, after=footer_c, head_extra=jsonld)


# ===== 下層ページ（下書き）共通 =====
css_sub = """
.sub-head { padding: var(--space-5) 0 var(--space-4); border-bottom: 1px solid var(--color-border); }
.sub-head h1 { margin-top: 8px; }
.crumb { font-size: 0.8125rem; color: var(--color-text-muted); margin-bottom: var(--space-2); }
.crumb a { text-decoration: none; } .crumb a:hover { text-decoration: underline; }
.prose { padding: var(--space-5) 0 var(--space-6); }
.prose h2 { font-size: 1.25rem; margin: var(--space-5) 0 var(--space-2); padding-top: var(--space-3); border-top: 1px solid var(--color-border); }
.prose h2:first-child { margin-top: 0; }
.pf-top { display: grid; gap: var(--space-3); align-items: start; }
@media (min-width: 640px) { .pf-top { grid-template-columns: 200px 1fr; gap: var(--space-4); } }
.pf-top .photo { border: 1px solid var(--color-border); }
.legal-table { width: 100%; border-collapse: collapse; font-size: 0.9375rem; }
.legal-table th, .legal-table td { text-align: left; vertical-align: top; padding: var(--space-2) 0; border-bottom: 1px solid var(--color-border); line-height: 1.8; }
.legal-table tr:first-child th, .legal-table tr:first-child td { border-top: 1px solid var(--color-text); }
.legal-table th { font-weight: 500; color: var(--color-text-muted); font-size: 0.875rem; }
@media (min-width: 640px) { .legal-table th { width: 15em; padding-right: var(--space-3); } }
@media (max-width: 639px) { .legal-table tr { display: block; padding: var(--space-2) 0; border-bottom: 1px solid var(--color-border); } .legal-table th, .legal-table td { display: block; padding: 0; border: 0 !important; } .legal-table th { margin-bottom: 4px; } }
"""
css_all = css_c + css_c_lower + css_sub + CSS_C

body_eri = f"""
<div class="sub-head"><div class="wrap wrap-text"><nav class="crumb" aria-label="パンくずリスト"><a href="/">TOP</a> / <a href="/profile/">鑑定士</a> / <a href="/profile/eri/">萩原江里</a></nav><p class="label">Profile</p><h1>萩原江里</h1></div></div>
<div class="prose"><div class="wrap wrap-text">
  <div class="pf-top">
    {pic("eri", [400, 800], 800, 1000, "鑑定士 萩原江里", "photo", "(min-width: 640px) 200px, 100vw")}
    <div><p class="label">鑑定士</p>
    <p style="margin-top:var(--space-2)">合同会社Ringbell代表社員　1981年生まれ2児の母</p></div>
  </div>
  <h2>プロフィール</h2>
  <p>19歳で美容家の道へ、34歳のときに独立。東京と山梨でサロン経営をしています。美容を追求していく中で骨格、内臓の改善が必要だと感じ2名のゴッドハンドと言われる整体師に師事し技術を深めるも、カラダの不調が治る方もいれば、依然として治らない方もいました。「この違いはなんなのだろう？」という疑問を解決してくれたのが算命学でした。そこからこの学問にのめりこみ、月間200時間以上、総額1000万円以上を学びに費やし、1000人以上の鑑定を経て鑑定体系を創り上げました。</p>
  <p>25年の美容経験で一人ひとりと向き合ってきた経験から、芸能人や上場企業の経営者などの鑑定を、紹介のみで10年行ってきました。</p>
  <h2>経歴</h2>
  <ul>
    <li>19歳で美容家の道へ。34歳で独立し、東京と山梨でサロンを経営</li>
    <li>美容経験25年</li>
    <li>2名の整体師に師事し、骨格・内臓の改善の技術を深める</li>
    <li>算命学に月間200時間以上、総額1000万円以上を費やして学ぶ</li>
    <li>1000人以上の鑑定を経て、鑑定体系を創り上げる</li>
    <li>芸能人や上場企業の経営者などの鑑定を、紹介のみで10年</li>
    <li>合同会社Ringbell代表社員</li>
  </ul>
  <h2>専門</h2>
  <ul>
    <li>宿命鑑定（算命学・姓名判断・数秘）</li>
    <li>芸能人・上場企業の経営者などの鑑定</li>
    <li>経営者の年間・月間の運気の把握</li>
  </ul>
  <h2>担当メニュー</h2>
  <ul>
    <li><a href="/personal/">宿命鑑定・お試し鑑定・リピート鑑定</a></li>
    <li><a href="/techo/">オーダーメイド手帳</a></li>
    <li><a href="/business/consulting/">企業鑑定顧問（萩原江里が中心）</a></li>
    <li><a href="/business/">法人のご相談（萩原寛之と2人で担当）</a></li>
  </ul>
  <h2>鑑定について</h2>
  <p>算命学・姓名判断・数秘を元に理論的に鑑定をしていきます。<br>
  私の鑑定の中では超能力のようなものは登場しません。<br>
  むしろ私自身の意見や感情などに流されないように注意して、自然法則に則って読み解いたことを、そのままストレートにお伝えすることを心がけています。<br>
  自分を知る、相手を知る、仕事や家庭内など全ての人間関係、経営やお仕事、結婚やお引越しなどのライフイベント等、お悩み解決にお役に立てればと思います。<br>
  全てにおいて「自然の法則上どうなのか」「どうすれば自分らしく生きられるのか」という視点から極力直球勝負でお答えさせていただきますので、よろしくお願いいたします！</p>
</div></div>
"""
jsonld_eri = ldjson([ERI, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "TOP", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "鑑定士", "item": SITE + "/profile/"}, {"@type": "ListItem", "position": 3, "name": "萩原江里", "item": SITE + "/profile/eri/"}]}])
page("profile/eri/index.html", "", "萩原江里｜鑑定士｜Ringbellの宿命鑑定",
     "美容経験25年。芸能人や上場企業の経営者などの鑑定を、紹介のみで10年。算命学・姓名判断・数秘を元に理論的に鑑定する、合同会社Ringbell代表社員の萩原江里のプロフィール。",
     css_all + "\n.prose ul { padding-left: 1.2em; margin: 0; } .prose li { margin: 4px 0; }", body_eri, after=footer_c, head_extra=jsonld_eri)

rows = [
 ("販売業者", "合同会社Ringbell"),
 ("担当者", "萩原寛之"),
 ("店舗", "〒400-0027 山梨県甲府市富士見１－３－２２D"),
 ("電話番号", "請求があった場合には遅滞なく開示いたします。"),
 ("問い合わせ先メールアドレス", f'<a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>'),
 ("販売価格", "各メニューページに記載の金額（税込）"),
 ("商品価格以外で必要な料金の説明", "ZOOM鑑定、電話鑑定の場合の通信料"),
 ("支払方法", "現金・銀行振込"),
 ("支払期限", "銀行振込による事前決済を日程確定後2日以内にお願いします"),
 ("振込先", "日程確定時にLINEでお知らせします。当方から別の口座をご案内することはありません。"),
 ("役務の提供時期", "日程確定後、ご予約いただいた日時に鑑定を行います。"),
 ("キャンセルについて", "決済後のキャンセル（返金）不可となります。<br>やむを得ず予定を変更する場合、3日前までは調整可能ですが、それ以降はキャンセル料10,000円をいただき別日にリスケ可能です。"),
]
trs = "\n".join(f"    <tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a,b in rows)
body_legal = f"""
<div class="sub-head"><div class="wrap wrap-text"><p class="label">Legal</p><h1>特定商取引法に基づく表記</h1></div></div>
<div class="prose"><div class="wrap wrap-text">
  <table class="legal-table"><tbody>
{trs}
  </tbody></table>
</div></div>
"""
if CONTACT_EMAIL:
    page("legal/index.html", "", "特定商取引法に基づく表記｜Ringbellの宿命鑑定",
         "Ringbellの宿命鑑定（合同会社Ringbell）の特定商取引法に基づく表記です。",
         css_all, body_legal, after=footer_c)
else:
    # メールアドレスはプログラムに書かない。未設定なら公開中の特商法ページをそのまま残す
    SITEMAP.append(url_of("legal/index.html"))
    print("skip legal/index.html (CONTACT_EMAIL not set; existing page kept)")


body_hiro = f"""
<div class="sub-head"><div class="wrap wrap-text"><nav class="crumb" aria-label="パンくずリスト"><a href="/">TOP</a> / <a href="/profile/">鑑定士</a> / <a href="/profile/hiroyuki/">萩原寛之</a></nav><p class="label">Profile</p><h1>萩原寛之</h1></div></div>
<div class="prose"><div class="wrap wrap-text">
  <div class="pf-top">
    {pic("hiroyuki", [400], 400, 500, "鑑定士 萩原寛之", "photo", "(min-width: 640px) 200px, 100vw")}
    <div><p class="label">鑑定士｜関係性デザイナー</p>
    <p style="font-family:var(--font-heading);font-size:1.25rem;margin-top:var(--space-2)">未来は、理解から始まる。</p></div>
  </div>
  <h2>プロフィール</h2>
  <p>20代は上場企業に勤務し、人事部門で採用、労務、給与、制度構築などを経験。面接した人数は2,000名以上。30代で社員10名ほどの会社に入社し、新規事業として介護施設や保育園の立ち上げを行った後、人事担当役員として新卒採用の立ち上げ、組織開発を行う。そこで組織作りに占星術を活かす実践を行う。採用、配置、育成、チームづくり。どの現場でも向き合ってきたのは、「人と人がどうすればうまくいくか」という問いだった。</p>
  <p>算命学を学んで約10年、姓名判断を学んで約6年。生まれ持った性質の違いがわかると、人を責める理由が減り、活かす方法が見えてくる。その確信から、鑑定士として活動している。</p>
  <p>現在は、Ringbellで法人向けの研修・鑑定と、経営・人事のご相談、命名を担当。個人の宿命鑑定は萩原江里が担当し、法人のご相談には2人で入る。</p>
  <h2>経歴</h2>
  <ul>
    <li>上場企業の人事部門で採用・労務・給与・制度構築。面接した人数は2,000名以上</li>
    <li>社員10名ほどの会社で、介護施設・保育園を新規事業として立ち上げ</li>
    <li>人事担当役員として新卒採用の立ち上げ・組織開発</li>
    <li>企業での営業、人事システムのコンサルティング</li>
    <li>算命学 約10年／姓名判断 約6年</li>
  </ul>
  <h2>専門</h2>
  <ul>
    <li>人と組織の関係の読み解き（採用・配置・育成・チームづくり）</li>
    <li>会社名・屋号・お子さまの命名</li>
    <li>法人研修「YOUR CARDS for TEAM」</li>
  </ul>
  <h2>担当メニュー</h2>
  <ul>
    <li>法人研修・企業鑑定</li>
    <li>経営・人事のご相談</li>
    <li><a href="/naming/company/">会社名・屋号の命名</a></li>
    <li><a href="/naming/baby/">赤ちゃんの名付け・命名相談</a></li>
  </ul>
  <h2>リンク</h2>
  <p style="display:flex;gap:var(--space-3);flex-wrap:wrap"><a class="link-arrow" href="{IG_HIRO}" target="_blank" rel="noopener">Instagram{icon("arrow")}</a><a class="link-arrow" href="https://note.com/hagi0210" target="_blank" rel="noopener">note{icon("arrow")}</a></p>
</div></div>
"""
jsonld_hiro = ldjson([HIRO, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "TOP", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "鑑定士", "item": SITE + "/profile/"}, {"@type": "ListItem", "position": 3, "name": "萩原寛之", "item": SITE + "/profile/hiroyuki/"}]}])
page("profile/hiroyuki/index.html", "", "萩原寛之｜鑑定士・関係性デザイナー｜Ringbellの宿命鑑定",
     "算命学を約10年、姓名判断を約6年学んだ鑑定士。企業の営業・人事・組織開発、保育・介護施設の運営を経て、人と組織の関係を算命学で読み解く。法人研修、経営・人事のご相談、命名を担当。",
     css_all + "\n.prose ul { padding-left: 1.2em; margin: 0; } .prose li { margin: 4px 0; }", body_hiro, after=footer_c, head_extra=jsonld_hiro)


# =====================================================================
# 下層ページ共通の部品
# =====================================================================
css_parts = """
.lead { font-size: 1.0625rem; line-height: 2; margin-top: var(--space-3); }
.crumb { font-size: 0.8125rem; color: var(--color-text-muted); margin-bottom: var(--space-2); }
.crumb a { text-decoration: none; } .crumb a:hover { text-decoration: underline; }
.subpage { font-size: 1.0625rem; }
.blk { padding: var(--space-5) 0; }
.blk:nth-of-type(even) { background: var(--color-surface); }
@media (min-width: 1024px) {
  .blk { padding: var(--space-6) 0; }
  .blk-grid { display: grid; grid-template-columns: 15em minmax(0, 680px); gap: var(--space-5); justify-content: start; }
  .blk-grid > h2 { position: sticky; top: 80px; align-self: start; }
  .blk-body { padding-top: var(--space-3); border-top: 1px solid var(--color-border); }
}
.toc { padding: var(--space-4) 0; border-bottom: 1px solid var(--color-border); }
.toc ol { list-style: none; margin: var(--space-1) 0 0; padding: 0; display: grid; gap: 2px var(--space-3); counter-reset: tc; }
@media (min-width: 640px) { .toc ol { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .toc ol { grid-template-columns: repeat(3, 1fr); } }
.toc li { counter-increment: tc; }
.toc a { display: flex; gap: var(--space-1); padding: 8px 0; text-decoration: none; font-size: 0.9375rem; border-bottom: 1px solid var(--color-border); }
.toc a::before { content: counter(tc, decimal-leading-zero); color: var(--color-text-muted); font-size: 0.8125rem; min-width: 1.8em; line-height: 1.9; }
.toc a:hover { text-decoration: underline; text-underline-offset: 4px; }
html { scroll-padding-top: 72px; }
.checks { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-1); }
@media (min-width: 640px) { .checks { grid-template-columns: 1fr 1fr; } }
.checks li { display: flex; gap: var(--space-1); align-items: flex-start; padding: var(--space-2); background: var(--color-bg); border: 1px solid var(--color-border); border-radius: 4px; font-size: 0.9375rem; line-height: 1.7; }
.blk:nth-of-type(even) .checks li { background: var(--color-surface); }
.checks .icon { margin-top: 3px; color: var(--color-text-muted); }
.biz-page .checks .icon { color: var(--color-business); }
.blk > .wrap > h2 { margin-bottom: var(--space-3); padding-top: var(--space-3); border-top: 1px solid var(--color-text); }
.biz-page .blk > .wrap > h2 { border-top-color: var(--color-business); }
.blk h3 { margin: var(--space-3) 0 var(--space-1); }
.blk p + p { margin-top: 0; }
.list { margin: 0; padding-left: 1.2em; } .list li { margin: 4px 0; }
.list li::marker { color: var(--color-text-muted); }
.steps { list-style: none; margin: 0; padding: 0; counter-reset: st; border-top: 1px solid var(--color-border); }
.steps li { counter-increment: st; display: grid; grid-template-columns: 2.5em 1fr; gap: var(--space-2); padding: var(--space-2) 0; border-bottom: 1px solid var(--color-border); }
.steps li::before { content: counter(st); font-family: var(--font-heading); font-size: 1.25rem; color: var(--color-text-muted); line-height: 1.5; }
.steps b { font-weight: 500; display: block; }
.steps span { color: var(--color-text-muted); font-size: 0.9375rem; }
.tbl-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; margin: var(--space-2) 0; }
.tbl { width: 100%; border-collapse: collapse; font-size: 0.9375rem; min-width: 32em; }
.tbl.narrow { min-width: 0; }
.tbl th, .tbl td { text-align: left; vertical-align: top; padding: 12px var(--space-2) 12px 0; border-bottom: 1px solid var(--color-border); line-height: 1.7; }
.tbl thead th { font-weight: 500; font-size: 0.8125rem; color: var(--color-text-muted); border-bottom: 1px solid var(--color-text); }
.tbl tbody th { font-weight: 500; }
.biz-page .tbl thead th { border-bottom-color: var(--color-business); }
@media (max-width: 639px) {
  .tbl { min-width: 0; }
  .tbl thead { display: none; }
  .tbl tr { display: block; padding: var(--space-2) 0; border-bottom: 1px solid var(--color-border); }
  .tbl tbody tr:first-child { border-top: 1px solid var(--color-text); }
  .biz-page .tbl tbody tr:first-child { border-top-color: var(--color-business); }
  .tbl th, .tbl td { display: block; padding: 0; border: 0; }
  .tbl tbody th { font-family: var(--font-heading); font-size: 1rem; margin-bottom: 4px; }
  .tbl td + td, .tbl th + td { margin-top: 4px; }
  .tbl td[data-label]::before { content: attr(data-label); display: block; font-size: 0.75rem; color: var(--color-text-muted); letter-spacing: .06em; }
}
.faq { border-top: 1px solid var(--color-border); }
.faq details { border-bottom: 1px solid var(--color-border); }
.faq summary { cursor: pointer; list-style: none; padding: var(--space-2) 2em var(--space-2) 0; position: relative; font-weight: 500; min-height: 44px; }
.faq summary::-webkit-details-marker { display: none; }
.faq summary::before { content: "Q."; font-family: var(--font-heading); margin-right: .5em; color: var(--color-text-muted); }
.faq summary::after { content: "+"; position: absolute; right: 4px; top: var(--space-2); font-size: 1.25rem; line-height: 1.4; color: var(--color-text-muted); }
.faq details[open] summary::after { content: "−"; }
.faq .a { padding: 0 0 var(--space-3) 1.6em; }
.menu-cards { display: grid; gap: var(--space-2); }
@media (min-width: 640px) { .menu-cards { grid-template-columns: 1fr 1fr; } }
.mc { background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 4px; padding: var(--space-3); display: flex; flex-direction: column; gap: var(--space-1); text-decoration: none; }
a.mc { transition: border-color .2s; } a.mc:hover { border-color: var(--color-text); }
.mc h3 { margin: 0; font-size: 1.125rem; }
.mc .price { font-family: var(--font-heading); font-size: 1.25rem; line-height: 1.5; }
.mc p { font-size: 0.9375rem; color: var(--color-text-muted); }
.per-page .mc { background: var(--color-surface); }
.per-page .tint { background: var(--color-personal-tint); }
.biz-page .tint { background: var(--color-business-tint); }
.tint { border-radius: 4px; padding: var(--space-3); }
@media (min-width: 640px) { .tint { padding: var(--space-4); } }
.voices { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .voices { grid-template-columns: 1fr 1fr; } }
.blk-body .voices { grid-template-columns: 1fr; }
.voice { margin: 0; padding: var(--space-3); background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 4px; }
.voice p { font-size: 0.9375rem; }
.voice cite { display: block; margin-top: var(--space-2); font-style: normal; font-size: 0.8125rem; color: var(--color-text-muted); }
.fig { margin: var(--space-3) 0; } .fig img { border: 1px solid var(--color-border); }
.fig figcaption { font-size: 0.8125rem; color: var(--color-text-muted); margin-top: var(--space-1); }
.gallery { display: grid; grid-template-columns: 1fr 1fr; gap: var(--space-1); }
@media (min-width: 640px) { .gallery { grid-template-columns: repeat(3, 1fr); } }
.gallery img { border: 1px solid var(--color-border); width: 100%; }
.hero-photo { margin-top: var(--space-4); }
.hero-photo img { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
.hero-photo .tall img { aspect-ratio: auto; }
.cols2 { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .cols2 { grid-template-columns: 1fr 1fr; gap: var(--space-4); } }
.cols3 { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .cols3 { grid-template-columns: repeat(3, 1fr); } }
.next-links { display: flex; flex-wrap: wrap; gap: var(--space-1) var(--space-3); }
.note { font-size: 0.875rem; color: var(--color-text-muted); }
.catch { font-family: var(--font-heading); font-size: 1.25rem; line-height: 1.8; margin-top: var(--space-2); }
.flow4 { display: grid; gap: var(--space-1); list-style: none; padding: 0; margin: 0; }
@media (min-width: 1024px) { .flow4 { grid-template-columns: repeat(4, 1fr); } }
.flow4 li { background: var(--color-business-tint); border-radius: 4px; padding: var(--space-2); font-family: var(--font-heading); text-align: center; position: relative; }
.flow4 { gap: var(--space-3); }
.flow4 li:not(:last-child)::after { content: "↓"; position: absolute; left: 50%; bottom: calc(-1 * var(--space-3)); transform: translate(-50%, 15%); color: var(--color-business); font-family: var(--font-body); }
@media (min-width: 1024px) { .flow4 li:not(:last-child)::after { content: "→"; left: auto; right: calc(-1 * var(--space-3)); bottom: auto; top: 50%; transform: translate(-25%, -50%); } }
"""
CSS_SCHOOL = """
.uses { display: grid; gap: var(--space-3); }
@media (min-width: 640px) { .uses { grid-template-columns: 1fr 1fr; } }
.use { background: #fff; border-radius: 12px; overflow: hidden; box-shadow: 0 6px 24px rgba(28,28,28,.08); display: flex; flex-direction: column; }
.use img { width: 100%; aspect-ratio: 600 / 411; object-fit: cover; }
.use-b { padding: var(--space-3); }
.use h3 { margin: 0; font-size: 1.375rem; }
.use .use-s { color: var(--color-accent); font-weight: 700; margin: 2px 0 var(--space-1); }
.use p { font-size: .9375rem; }
.sub-head .catch { font-size: 1.5rem; margin: var(--space-1) 0; }
.badges { list-style: none; padding: 0; margin: var(--space-3) 0 0; display: flex; flex-wrap: wrap; gap: 8px; }
.badges li { background: #fff; border: 1px solid var(--color-accent); color: var(--color-accent); font-weight: 700; font-size: .8125rem; border-radius: 20px; padding: 4px 14px; }
.sub-head .btns { display: flex; flex-wrap: wrap; gap: var(--space-2); margin: var(--space-3) 0 0; max-width: none; }
.feats { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .feats { grid-template-columns: repeat(3, 1fr); } }
.feat { background: #fff; border-radius: 12px; padding: var(--space-4) var(--space-3) var(--space-3); box-shadow: 0 6px 24px rgba(28,28,28,.07); position: relative; text-align: center; }
.feat .fn { display: block; font-family: var(--font-heading); font-weight: 700; font-size: 2.5rem; line-height: 1; color: var(--color-accent); }
.feat .fic { width: 56px; height: 56px; margin: var(--space-2) auto; border-radius: 50%; background: var(--color-tint); color: var(--color-accent); display: grid; place-items: center; }
.blk .feat h3 { margin: 0 0 var(--space-1); font-size: 1.25rem; }
.feat p { text-align: left; font-size: .9375rem; max-width: none; }
.tl { margin: var(--space-4) 0; background: #fff; border: 1px solid var(--color-border); border-radius: 12px; padding: var(--space-3); }
.tl-h { font-weight: 700; margin: 0 0 var(--space-2); }
.tl ol { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(5, 1fr); gap: 6px; position: relative; }
.tl li { text-align: center; background: var(--color-tint); border-radius: 8px; padding: 10px 4px; display: flex; flex-direction: column; font-size: .8125rem; }
.tl li b { color: var(--color-accent); font-size: .9375rem; }
.tl-f { margin: var(--space-2) 0 0; text-align: right; font-weight: 700; color: var(--color-accent); }
.tl-f::before { content: "→ "; }
.whos { display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .whos { grid-template-columns: 1fr 1fr; } }
.who { background: #fff; border: 1px solid var(--color-border); border-radius: 12px; padding: var(--space-3); display: grid; grid-template-columns: auto 1fr; column-gap: var(--space-2); align-content: start; }
.who .wn { grid-row: 1 / 3; width: 40px; height: 40px; border-radius: 50%; border: 2px solid var(--color-accent); color: var(--color-accent); font-weight: 700; display: grid; place-items: center; font-size: .875rem; }
.blk .who h3 { margin: 6px 0 var(--space-1); font-size: 1.125rem; }
.who p { font-size: .9375rem; }
.flow { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-3); }
@media (min-width: 1024px) { .flow { grid-template-columns: repeat(3, 1fr); } }
.flow li { position: relative; background: #fff; border: 2px solid var(--color-text); border-radius: 12px; padding: var(--space-3); }
.flow .fs { display: inline-block; background: var(--color-accent); color: #fff; font-weight: 700; font-size: .75rem; letter-spacing: .1em; padding: 2px 12px; border-radius: 20px; }
.blk .flow h3 { margin: var(--space-1) 0; font-size: 1.25rem; }
.flow p { font-size: .9375rem; }
.flow li:not(:last-child)::after { content: "▼"; position: absolute; left: 50%; bottom: -22px; transform: translateX(-50%); color: var(--color-accent); font-size: .875rem; }
@media (min-width: 1024px) { .flow li:not(:last-child)::after { content: "▶"; left: auto; right: -20px; bottom: auto; top: 50%; transform: translateY(-50%); } }
.cta-box { background: var(--color-tint); border-radius: 12px; padding: var(--space-4) var(--space-3); text-align: center; }
.cta-box p { margin-left: auto; margin-right: auto; }
.art .op { font: 700 22px sans-serif; fill: #C2412D; }
.art .big { font: 700 24px "Shippori Mincho", serif; fill: #1C1C1C; } .art .big.w { fill: #fff; }
.diagram .art[viewBox="0 0 420 140"] { max-width: 560px; }
.feat6 { list-style: none; padding: 0; margin: var(--space-3) 0 0; display: grid; gap: var(--space-2); counter-reset: f6; }
@media (min-width: 640px) { .feat6 { grid-template-columns: 1fr 1fr; } }
@media (min-width: 1024px) { .feat6 { grid-template-columns: repeat(3, 1fr); } }
.feat6 li { counter-increment: f6; background: #fff; border: 1px solid var(--color-border); border-radius: 12px; padding: var(--space-2) var(--space-2) var(--space-2) 64px; position: relative; font-weight: 700; line-height: 1.7; min-height: 72px; display: flex; align-items: center; }
.feat6 li::before { content: counter(f6); position: absolute; left: 16px; top: 50%; transform: translateY(-50%); width: 36px; height: 36px; border-radius: 50%; background: var(--color-accent); color: #fff; display: grid; place-items: center; font-family: var(--font-heading); }
.art .tw2 { font: 12px sans-serif; fill: #fff; }
.art .s2 { font: 12px sans-serif; fill: #5F5B56; }
.diagram .art[viewBox="0 0 360 160"] { max-width: 520px; }
.nums { list-style: none; padding: 0; margin: var(--space-3) 0 0; display: grid; gap: var(--space-2); }
@media (min-width: 640px) { .nums { grid-template-columns: repeat(3, 1fr); } }
.nums li { background: #fff; border: 1px solid var(--color-border); border-top: 4px solid var(--color-accent); border-radius: 12px; padding: var(--space-2); display: flex; flex-direction: column; gap: 4px; }
.nums b { font-family: var(--font-heading); font-size: 1.5rem; color: var(--color-accent); line-height: 1.3; }
.nums span { font-size: .875rem; line-height: 1.7; }
.reach { display: grid; gap: var(--space-2); margin-top: var(--space-3); }
@media (min-width: 640px) { .reach { grid-template-columns: 1fr 1fr; } }
.reach > div { border-radius: 12px; padding: var(--space-3); }
.reach .r1 { background: var(--color-tint); }
.reach .r2 { background: var(--color-text); color: #fff; }
.reach .rh { font-family: var(--font-heading); font-weight: 700; font-size: 1.125rem; margin: 0 0 var(--space-1); }
.reach .rh span { display: block; font-family: var(--font-body); font-size: .8125rem; letter-spacing: .08em; color: var(--color-accent); }
.reach .r2 .rh span { color: #F0A493; }
.reach ul { margin: 0; padding-left: 1.2em; } .reach li { margin: 4px 0; font-size: .9375rem; }
.sh-grid { display: grid; gap: var(--space-3); align-items: center; }
.sh-text { max-width: var(--width-text); }
.sh-art .art { width: 100%; max-width: 320px; height: auto; margin: 0 auto; display: block; }
@media (max-width: 639px) { .sh-art .art { max-width: 230px; } }
@media (min-width: 1024px) { .sh-grid { grid-template-columns: minmax(0, 1fr) 340px; gap: var(--space-5); } }
.art .t { font: 700 15px "Shippori Mincho", serif; fill: #1C1C1C; }
.art .s { font: 12px sans-serif; fill: #5F5B56; }
.art .tw { font: 700 15px "Shippori Mincho", serif; fill: #fff; }
.diagram { margin: var(--space-3) 0; background: #fff; border: 1px solid var(--color-border); border-radius: 12px; padding: var(--space-3); }
.diagram .art { width: 100%; max-width: 460px; height: auto; margin: 0 auto; display: block; }
.diagram figcaption { text-align: center; font-size: .875rem; color: var(--color-text-muted); margin-top: var(--space-1); }
.steps { border-top: 0; display: grid; gap: 14px; }
.steps li { position: relative; grid-template-columns: 44px 1fr; gap: 16px; padding: 0; border: 0; align-items: start; }
.steps li::before { width: 44px; height: 44px; border-radius: 50%; background: var(--color-accent); color: #fff; display: grid; place-items: center; font-size: 1.125rem; line-height: 1; }
.steps li:not(:last-child)::after { content: ""; position: absolute; left: 21px; top: 50px; bottom: -12px; width: 2px; background: #F4D3CB; }
.steps li > div { background: #fff; border: 1px solid var(--color-border); border-radius: 12px; padding: 12px 16px; box-shadow: 0 3px 12px rgba(28,28,28,.04); }
.steps span { display: block; margin-top: 2px; }
.tic { width: 48px; height: 48px; border-radius: 50%; background: #fff; color: var(--color-accent); display: grid; place-items: center; margin-bottom: var(--space-1); box-shadow: 0 2px 8px rgba(194,65,45,.15); }
.photo-band { margin: var(--space-3) 0; border-radius: 12px; overflow: hidden; }
.photo-band img { width: 100%; height: auto; display: block; }
"""

css_page = css_c + css_c_lower + css_sub + css_parts + CSS_C


def D(t):
    return f'<span class="dummy">【{t}】</span>'


_CRUMBS = []
_FAQ = []


def head(label, h1, lead="", crumbs=()):
    _CRUMBS[:] = list(crumbs)
    cr = ""
    if crumbs:
        cr = '<nav class="crumb" aria-label="パンくずリスト"><a href="/">TOP</a>' + "".join(
            f' / <a href="{h}">{t}</a>' for t, h in crumbs) + "</nav>"
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    if "<wbr>" in h1:  # 句ごとに折り返す（スマホで語の途中で改行しない）
        h1 = "<br>".join("".join(f'<span class="h1p">{x}</span>' for x in ln.split("<wbr>")) for ln in h1.split("<br>"))
    return f'<div class="sub-head"><div class="wrap wrap-text">{cr}<p class="label">{label}</p><h1>{h1}</h1>{ld}<!--ART--></div></div>'


_TOC = []


def blk(title, inner, wide=False):
    if not title:
        return f'<section class="blk fade"><div class="wrap wrap-text">{inner}</div></section>'
    _TOC.append(title)
    bid = f"s{len(_TOC)}"
    if wide:
        return f'<section class="blk fade" id="{bid}"><div class="wrap"><h2>{title}</h2>{inner}</div></section>'
    return f'<section class="blk fade" id="{bid}"><div class="wrap blk-grid"><h2>{title}</h2><div class="blk-body">{inner}</div></div></section>'


def checks(items):
    return '<ul class="checks">' + "".join(f'<li>{icon("check")}<span>{x}</span></li>' for x in items) + "</ul>"


def toc():
    items = [(i + 1, re.sub(r"<[^>]+>", "", t)) for i, t in enumerate(_TOC) if t not in ("あわせて読む",)]
    _TOC.clear()
    if len(items) < 4:
        return ""
    lis = "".join(f'<li><a href="#s{i}">{t}</a></li>' for i, t in items)
    return f'<nav class="toc fade" aria-label="このページの内容"><div class="wrap"><p class="label">このページでわかること</p><ol>{lis}</ol></div></nav>'


def ul(items):
    return '<ul class="list">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def steps(items):
    out = []
    for it in items:
        if isinstance(it, tuple):
            out.append(f"<li><div><b>{it[0]}</b><span>{it[1]}</span></div></li>")
        else:
            out.append(f"<li><div><b>{it}</b></div></li>")
    return '<ol class="steps">' + "".join(out) + "</ol>"


def table(headers, rows, narrow=False):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers) if headers else ""
    hs = list(headers) if headers else []
    lab = lambda i: f' data-label="{hs[i]}"' if i < len(hs) and hs[i] else ""
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td{lab(i + 1)}>{c}</td>" for i, c in enumerate(r[1:]) if c != "") + "</tr>" for r in rows)
    cls = "tbl narrow" if narrow else "tbl"
    return f'<div class="tbl-wrap"><table class="{cls}">' + (f"<thead><tr>{th}</tr></thead>" if th else "") + f"<tbody>{body}</tbody></table></div>"


def faq(items):
    _FAQ.extend(items)
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in items) + "</div>"


def mcards(items):
    out = []
    for it in items:
        title, price, desc = it[0], it[1], it[2]
        href = it[3] if len(it) > 3 else None
        inner = f'<h3>{title}</h3><p class="price">{price}</p>' + (f"<p>{desc}</p>" if desc else "")
        if href:
            inner += f'<span class="more">詳しく見る{icon("arrow")}</span>'
            out.append(f'<a class="mc" href="{href}">{inner}</a>')
        else:
            out.append(f'<div class="mc">{inner}</div>')
    return '<div class="menu-cards">' + "".join(out) + "</div>"


def links(items):
    return '<p class="next-links">' + "".join(f'<a class="link-arrow" href="{h}">{t}{icon("arrow")}</a>' for t, h in items) + "</p>"


def img(src, alt, w, h, cls=""):
    return f'<img src="/img/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"{f" class={cls!r}" if cls else ""}>'


VOICE = {
    "M": ("2023年のオーダーメイド手帳鑑定をしました。<br>ビックリするほどその月々に対して言われたことが起こり、来年もお願いしたいと思いました。<br>何より江里さんと話していると、なんでも話せてしまいます。ときには厳しく伝えてくれるのもありがたくて、普段あまり人に相談しないのですが、自分が迷ったときには頼りにしています。", "40代：M様"),
    "S": ("自分を知る宿命鑑定をしていただきました。<br>普通の占いとは全然違うと感じました。3時間は長いと思っていましたが、当日はあっという間で、もっと江里さんと話したいと思うほど。<br>伸ばしていくべきところと、向き合っていかなければいけないところが明確になり、これからの生き方の指針になりました。<br>また、すごいボリュームのパワポの資料もいただけたことにビックリ。占いって、聞いたあと忘れてしまうことも多かったですが、これまでで一番活用できていると思います。", "30代：S様"),
    "R": ("以前鑑定をしてもらってからは、定期的にセッションをお願いしています。<br>起業から事業の勝負時、スタッフの採用など、節目節目に利用することで自分のなかの選択肢を限定することが出来て助かっています。<br>事業もうまく軌道に乗ることができました。<br>妄信的に信じるわけではないのですが、いつも採用のときはビックリさせられます。これまでうまくいかなかった理由もだんだんわかってきました。<br>これからもサポートよろしくお願いします。", "30代：R様"),
    "A": ("次男の名付けをお願いしました。<br>希望している響きに対して、自分達では思いつかない漢字を提案してもらえました。長女や私たち両親との相性も考えてくれていたので安心しました。<br>姓名判断って色々な本やWEBサイトがあって、何が本当かよくわからなかったのですが、こちらにお願いして本当に良かったです。", "30代：A様"),
}


def voices(keys):
    return '<div class="voices">' + "".join(f'<blockquote class="voice"><p>{VOICE[k][0]}</p><cite>（{VOICE[k][1]}）</cite></blockquote>' for k in keys) + "</div>"


CTA = f"""
<section class="section cta" style="margin-top:var(--space-6)">
  <div class="wrap cta-grid">
    <div>
      <p class="label">Contact</p>
      <h2>ご予約・お問い合わせ</h2>
      <p>希望の鑑定種類や日程についてLINEでご連絡ください。</p>
    </div>
    <div class="actions">
      <a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener">LINEで相談・予約</a>
    </div>
  </div>
</section>"""


def sub(path, title, desc, body, kind="", extra_css="", ld=()):
    nodes = list(ld)
    if _CRUMBS:
        items = [("TOP", "/")] + _CRUMBS
        nodes.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": plain(t), "item": SITE + h} for i, (t, h) in enumerate(items)]})
    if _FAQ:
        nodes.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in _FAQ]})
    _CRUMBS.clear(); _FAQ.clear()
    cls = {"biz": "biz-page", "per": "per-page"}.get(kind, "")
    t = toc()
    i = body.find('<section class="blk')
    if t and i >= 0:
        body = body[:i] + t + body[i:]
    fn = art.HEAD_ART.get(path)
    if fn and "<!--ART-->" in body:
        body = body.replace('<div class="sub-head"><div class="wrap wrap-text">', '<div class="sub-head"><div class="wrap sh-grid"><div class="sh-text">', 1)
        body = body.replace("<!--ART-->", f'</div><div class="sh-art">{fn()}</div>', 1)
    body = body.replace("<!--ART-->", "")
    page(path, "", title, desc, css_page + CSS_SCHOOL + (extra_css if extra_css != CSS_SCHOOL else ""), f'<div class="subpage {cls}">{body}</div>{CTA}', after=footer_c,
         head_extra=ldjson(nodes) if nodes else "")


# 共通の原文（旧サイト seimei.html）
SEIMEI_KIKKYO = """<p>←運命を断定し吉数・凶数と解釈する無料鑑定や書籍などがあります。<br>凶数だから「印鑑をつくりなさい」「改名しましょう」などお金儲けの手段として考え出されたものが今も続いているのです。</p>
<p>本来は<br>吉数とか凶数とかいうものはありません。<br>姓名判断や易学というのは良い人生を送る為に考えられた学問でした。<br>「命を運ぶ」<br>与えられたエネルギーをいかに良い方向に自ら運んでいくのかということの指針を示すものであると私たちは考えています。</p>"""
SEIMEI_JIKAKU = """<p>字画を正しく算定するには、次の3条件をすべて満たす必要があります。<br>①旧字体で数える<br>②江戸時代までの筆字体を基準にする<br>③偏・旁・冠が部首の場合は本来の独立した字の画数で数える。</p>
<p>今の学校で習う新字体で鑑定することはできません。<br>※「明治時代に筆字→ペン字」「戦後簡略字＝当用漢字」に変更され<br>20％近い字が変化してしまっています。</p>
<p>①旧字体だけを満たしていても、<br>②③が伴わなければ正しい字画にはならないことがポイントです。</p>"""
SEIMEI_AISHO = """<p>お子様の名付けを行うに当たって重要視しているのが、ご両親やご兄弟との相性診断です。<br>五行陰陽論を元に相性を算出しています。<br>特に自分の価値観を表す内画での相性をみることでまずは家庭で穏やかに過ごせるようなお名前を一緒に考えていきます。<br>※この相性は地画でみることで恋愛の相性をみることもできます</p>"""
SEIMEI_KAKUSU = """<p><b>地画：自分が思ってきた自分</b><br>子供の頃は下の名前で呼ばれることが多く、自分の性格に影響します。親や友達も地画のイメージを受け取り「君の性格はこうだね」と言われます。自分も性格や将来の希望、恋愛観に影響します。</p>
<p><b>外画：周囲の人が感じている自分</b><br>大人になり、フルネームで呼ばれるようになると周囲の人は外画のエネルギーを感じ、あなたに対する印象を決めていくときに作用します。同時にあなた自身もそういう自分を感じていきます。</p>
<p><b>内画：本来の自分</b><br>自分自身の内面を見つめると内画が本当の自分の性格・価値観だと気づきます。本当の価値観を活かした仕事の環境・結婚生活を求めていくことが幸せに近づきます。</p>"""
FIG_KIKKYO = f'<figure class="fig">{img("seimei-kikkyo.webp", "姓名判断の吉凶の例", 456, 325)}</figure>'
FIG_AISHO = f'<figure class="fig" style="max-width:360px">{img("seimei-aisho.webp", "五行陰陽論による相性の図", 614, 626)}</figure>'
FIG_KAKUSU = f'<figure class="fig">{img("seimei-kakusu.webp", "地画・外画・内画の図", 1074, 571)}</figure>'
NAMING_FLOW = steps([
    ("LINEで名付け希望の旨を連絡", "日程を調整後に事前決済していただきます（銀行振込）"),
    ("名前に関するヒアリング（30分程度）", "ご希望のイメージや使いたい漢字や響き・候補などをお伺いします"),
    ("初回提案と方向性のすり合わせ（30分程度）", "複数の候補をお出しし意見交換をしていきます"),
    ("最終提案で複数の候補を提示（60分程度）", "いくつかのパターンで最終候補をお出しします"),
])


# =====================================================================
# 個人鑑定 /personal/ （旧 menu.html・shiryo.html・index.html の原文）
# =====================================================================
shiryo_imgs = "".join(img(f"shiryo-{i:02d}.webp", f"鑑定資料の例 {i}", 960, 720) for i in range(1, 13))
body = head("Personal", "算命学の宿命鑑定で、<br>自分の<wbr>天命を知る",
            "東洋哲学をもとにした占い鑑定コンサルティング<br>自然の法則を紐解いていくことで<br>「ピンとくる」答えがみつかります",
            [("個人鑑定", "/personal/")])
body += blk("算命学×姓名判断×数秘で読む、Ringbellの鑑定の特徴", bpic("per-tools", "和紙の上に並ぶ和綴じの本、朱肉、硯、筆") + "<p>東洋系命術の祖である算命学を軸に、姓名判断と数秘を組み合わせて多角的にその方の本来持っている宿命・生き方について鑑定していきます。「自然の法則に則る」ことで人生がスムーズに動き出すお手伝いをさせていただきます。</p>"
    + '<ol class="feat6">' + "".join(f"<li>{x}</li>" for x in ["ご両親や配偶者・子供の宿命と共に立体的に鑑定", "自分に持たされた天命がわかる", "自分のバイオリズムや人生のキーとなる時期がわかる", "人間関係（上司部下・恋愛・家族など）の問題点・改善点がわかる", "初回2時間超でたっぷり気になることを質問できる", "アフターフォローセッションでおさらいできる"]) + "</ol>", wide=True)
body += blk("宿命鑑定の主な目的「自分の天命を知る」", bpic("per-tenmei", "夕焼けの丘に立つ一本の木") + '<p class="catch" style="margin-top:0">「天命を知る」とは？</p>' + checks(["人生の目的、生まれてきた意味がわかる", "持って生まれた才能と生きる道がわかる", "人生の開花のさせ方・回し方がわかる", "自分にとっての「幸せ」がわかる"])
    + links([("算命学とは", "/sanmeigaku/")]))
PER_PIC = {"家庭": ("per-family", "大きさの違う3つの湯呑み"), "仕事": ("per-work", "黒い手帳と万年筆、クリップでとめた白紙"), "恋愛": ("per-love", "寄り添う白と朱色の椿")}
body += blk("家庭・仕事・恋愛…宿命鑑定でお答えできるお悩み", '<div class="cols3">' + "".join(
    f'<div class="tint">{pic(PER_PIC[t][0], [600, 400], 600, 600, PER_PIC[t][1], "tp", "(min-width: 1024px) 340px, 100vw")}<h3 style="margin-top:0">{t}</h3>{ul(x)}</div>' for t, x in [
        ("家庭", ["親との関係改善", "親との同居や介護、相続", "夫婦関係改善", "妊活をうまくいかせる方法", "円満離婚の方法", "子供との関係改善", "子供の才能の伸ばし方", "引越しの時期", "家族と相性の良いお子様名付け"]),
        ("仕事", ["何に向いているの？", "自分が活躍できる環境とは", "職場での人間関係改善", "転職に良いタイミング", "起業や上場の時期", "採用や人事のこと", "事業継承や跡継ぎ問題", "投資や出店等のタイミング", "会社名や屋号名付け", "ビジネスネーム名付け"]),
        ("恋愛", ["相手とうまくいくには？", "相手の性格や考え方", "向いている恋愛スタイル", "結婚に良い時期", "同棲のタイミング", "どんな人と相性が良いのか", "自分に向いている婚活とは", "モテ期はくるのか？", "綺麗に縁切りするには？"]),
    ]) + "</div>", wide=True)
body += blk("宿命鑑定・お試し鑑定・リピート鑑定｜鑑定メニューと料金", mcards([
    ("宿命鑑定", "38,500円", "生年月日＆姓名判断で総合的に鑑定します。<br>人間関係やお仕事・結婚やお引越しなどなんでも聞いて頂けます。<br>本鑑定135分、アフターセッション45分の合計3時間となります。<br>アフターセッションは2週間以内に行います。"),
    ("お試し鑑定", "19,800円 / 60分", "生年月日に基づいて鑑定します。<br>時間内に人間関係やお仕事・結婚やお引越しなどなんでも聞いて頂けます。"),
    ("リピート鑑定", "30分 8,800円　60分 16,500円", "宿命鑑定または、お試し鑑定をされたあとに、気になることがあった場合リピート鑑定が可能です。ビジネスオーナーの方などで定期的に採用や事業の拡大縮小についてご相談いただく場合も多いです。その他人間関係の変化に応じていつでもご連絡ください。電話やZOOMでも鑑定可能です。"),
    ("LINEでリピート鑑定", "質問1つにつき 5,500円〜", "LINEでひとつのご質問に対して返答させていただきます。1つの質問につき5,500円。"),
]) + '<p class="note" style="margin-top:var(--space-2)">料金はすべて税込。日付やタイミングのご相談は、90分以上の鑑定でお受けしています（<a href="/timing/">算命学で読む「攻めどき」と「守りどき」</a>）。</p>', wide=True)
body += blk("70ページ以上のオリジナル鑑定資料つき", '<p>「宿命鑑定」ではあなたオリジナルの鑑定資料付<br>70ページ以上の鑑定資料</p><p>東洋占星術/五行陰陽論をベースに<br>そもそも自然哲学とは？人間とは？<br>というところから個別の姓名判断に至るまで<br>お一人お一人に資料を作成しております。</p>'
            + f'<div class="gallery" style="margin-top:var(--space-3)">{shiryo_imgs}</div>', wide=True)
body += blk("算命学でつくるオーダーメイド手帳", '<div class="tint"><p class="catch" style="margin-top:0">来年を<br>なんとなくはじめない</p><p>2027年は、あなたにとってどんな一年になるのでしょうか？<br>新しいことに挑戦する年？<br>じっくり力を蓄える年？<br>それとも、大きな転機を迎える年？<br>算命学では、一人ひとりに異なる運勢の流れがあると考えます。<br>その流れを知り、上手に活かしていくために、2027年の運勢をじっくり読み解きながら、<br>世界にひとつだけの「あなた専用の年間計画」を一緒につくっていきましょう🗓️</p>'
            + links([("オリジナル手帳作り2027詳細", "/techo/")]) + "</div>")
body += blk("宿命鑑定の流れ｜LINEでのご予約から鑑定当日まで", bpic("per-room", "窓辺の丸テーブルと向かい合う2脚の椅子、湯呑みと一輪挿し") + '<p>鑑定の種類によって多少流れが変わります。<br>詳細はLINEにてお問い合わせください。</p><h3>宿命鑑定（鑑定書付）の場合</h3>' + steps([
    "LINEで希望の鑑定種類を送る",
    "「対面鑑定」か「オンライン鑑定」を選択し日時を調整する（普段は山梨県甲府市または東京での鑑定が可能です）",
    "事前決済（銀行振込）", "生年月日など必要情報を送信", "メインセッション135分鑑定書を受け取る", "アフターフォローセッション45分"]))
body += blk("宿命鑑定でよくあるご相談のケース", "<p>合計3時間の宿命鑑定もなかなかのボリュームです。しかし人間お一人の人生を紐解くには、それでも一部しかお伝え出来ないくらい算命学は奥深い学問です。</p>"
    + '<p class="catch">初回でよくあるパターン</p><div class="cols2" style="margin-top:var(--space-2)">'
    + "".join(f'<div class="tint"><span class="tic">{icon(ic, "icon icon-24")}</span><p>{x}</p></div>' for ic, x in [("users", "「自分の深堀はだいぶ出来たので、家族や仕事関係の人のことをもっと聞きたい」"), ("user", "「家族や仕事など緊急な問題について沢山聞いたので、自分の深堀をもっとしたい」")])
    + "</div><p style=\"margin-top:var(--space-3)\">このような場合はリピート鑑定をご利用ください。</p><p>その他、新たな出会いやライフイベントごとにご連絡いただくケースや、ビジネスオーナーの方などで面接時に利用されたり、採用や事業の拡大縮小についてご相談いただくケースが多くなっています。身の回りの変化に応じて、ご連絡いただければと思います。電話やZOOMでも鑑定可能です。</p>", wide=True)
body += blk("宿命鑑定を受けたお客様の声", voices(["S", "M"]), wide=True)
body += blk("宿命鑑定を担当する鑑定士", '<p>個人の宿命鑑定は萩原江里が担当します。</p>' + links([("萩原江里のプロフィール", "/profile/eri/"), ("姓名判断・命名", "/naming/"), ("個人鑑定と企業鑑定のちがい", "/business/personal-or-business/")]))
sub("personal/index.html", "算命学の鑑定｜宿命鑑定・お試し鑑定・リピート鑑定（山梨・東京・オンライン）｜Ringbell",
    "算命学と姓名判断で総合的に鑑定する宿命鑑定（3時間・70ページ以上の鑑定資料付）、お試し鑑定、リピート鑑定。人間関係・お仕事・結婚・お引越しのご相談に。",
    body, "per", ld=[service("算命学の個人鑑定（宿命鑑定）", "生年月日＆姓名判断で総合的に鑑定します。本鑑定135分、アフターセッション45分の合計3時間。70ページ以上の鑑定資料付。", [("宿命鑑定", 38500), ("お試し鑑定（60分）", 19800), ("リピート鑑定（30分）", 8800), ("リピート鑑定（60分）", 16500)])])


# =====================================================================
# 姓名判断・命名 /naming/ （旧 seimei.html の原文）
# =====================================================================
body = head("Name Reading", "姓名判断と<wbr>命名コンサルティング<br>正しい字画で<wbr>名前を読む", "", [("命名", "/naming/")])
body += blk("正しい字画と相性で読む、Ringbellの姓名判断", steps([
    "正しい字画の算出により鑑定を行っています",
    "お子様の命名に関してはご家族との相性を算出し、家庭内での安定を重要視しています",
    "ビジネスネームや会社名の命名に関しては、ご本人の本名をまず大切にしたうえで、その強みを伸ばす・または弱みを補う命名を行っていきます",
    "命名は単に名前をご提案するだけでなく２人３脚で、納得のいく形のお名前になるよう伴走しながら決定していくことが特徴です"]) + sho_fig("seimei", "正名", "せいめい", "名を正す。<br>『論語』の言葉です。", "sq"))
body += blk("姓名判断に「吉凶」はない——画数の良し悪しで名前を決めない理由", FIG_KIKKYO + SEIMEI_KIKKYO)
body += blk("姓名判断の重要なポイント①　正しい字画（画数）の数え方", SEIMEI_JIKAKU)
body += blk("姓名判断の重要なポイント②　旧姓・生まれたときの名前で鑑定する理由",
            "<p>例えば女性は旧姓が一生影響してくるので、旧姓での鑑定を一番重要視しています。結婚などで新しい姓に変わると、その名前で呼ばれる機会が増え、徐々に新しい姓のエネルギーの影響が高まっていくと考えます。</p><p>ご自身の名前は生まれてくる前に自分で決めてきているとも言われており、大切にしていくことをおすすめしています。</p>")
body += blk("名前でわかる家族・恋愛の相性｜五行陰陽論で見る姓名判断", FIG_AISHO + SEIMEI_AISHO)
body += blk("姓名判断の画数の見方｜それぞれの画が表すもの", FIG_KAKUSU + SEIMEI_KAKUSU)
body += blk("会社名・子供の名付けの命名コンサルティング", mcards([
    ("会社名・屋号の命名", "55,000円", "会社・屋号・ビジネスネームの命名コンサルティング。<br>候補のお名前、その他つけたい響きや漢字・名前に込めたい想いなどをお伺いして、ご自身のお名前との相性が良い複数パターンのご提案をいたします。", "/naming/company/"),
    ("お子さまの名付け", "55,000円", "生まれてくるお子様の命名コンサルティング。<br>候補のお名前、その他つけたい響きや漢字・名前に込めたい想いなどをお伺いして、ご両親や兄弟間で相性の良いお名前をいくつかご提案いたします。", "/naming/baby/"),
]) + '<p style="margin-top:var(--space-2)">既存のお名前の鑑定もお受けしております。<br>1件16,500円<br>（追加1名分ごとに11,000円）</p>', wide=True)
body += blk("名付け・命名コンサルティングの流れ", "<p>大切なお名前を伴走して決定していきます</p>" + NAMING_FLOW)
sub("naming/index.html", "姓名判断・命名コンサルティング｜会社名・子供の名付け｜算命学と姓名判断のRingbell",
    "正しい字画の算出による姓名判断と、会社名・屋号・お子さまの命名コンサルティング。吉凶で決めず、本名やご家族との相性から、納得のいく名前まで伴走します。",
    body, "per")


# =====================================================================
# 会社名・屋号の命名 /naming/company/ （contents.md 3）
# =====================================================================
body = head("Naming", "会社名・屋号の命名<br>代表者の名前との<wbr>相性で考える",
            "会社名は、代表者の本名と組み合わさって働きます。Ringbellの社名命名は、画数の吉凶だけで決めるのではなく、代表者の名前の強みを伸ばすか、弱いところを補うかを見極めたうえで、複数の候補をご提案します。候補を出して終わりにせず、納得できる名前に決まるまで伴走します。",
            [("命名", "/naming/"), ("会社名・屋号の命名", "/naming/company/")])
body += blk("社名・屋号の命名をおすすめする方", checks(["これから会社を設立する、法人成りする", "屋号やビジネスネームを決めたい", "今の社名が事業に合っているか確かめたい", "社名変更やブランドの立ち上げを考えている"]))
body += blk("姓名判断で考える、Ringbellの社名命名",
            bpic("nm-sign", "白い壁にかけられた無地の木の看板と鉢植え") +
            "<h3>1. 本名が土台</h3><p>ビジネスネームや会社名の命名に関しては、ご本人の本名をまず大切にしたうえで、その強みを伸ばす・または弱みを補う命名を行っていきます</p>"
            "<h3>2. 吉凶で決めない</h3>" + SEIMEI_KIKKYO.replace("<p>←", "<p>") +
            "<h3>3. 正しい字画で数える</h3>" + SEIMEI_JIKAKU +
            "<h3>4. 経営の視点で考える</h3><p>人事・組織づくりの現場にいた鑑定士として、社名が「社員や取引先にどう呼ばれ、どう覚えられるか」まで含めて考えます。</p>"
            "<h3>5. 時期も合わせて見る</h3><p>算命学で、設立日や名前を変える時期も一緒に見られます（<a href=\"/timing/\">タイミングの相談</a>）。</p>")
body += blk("会社名・屋号の命名の進め方", steps([
    ("LINEで希望を連絡", "日程調整後に銀行振込で事前決済"),
    ("ヒアリング（約30分）", "事業内容、大切にしたい想い、響きの希望、代表者の本名・生年月日"),
    ("初回提案と方向性のすり合わせ（約30分）", ""),
    ("最終提案（約60分）", "複数の候補と、それぞれの意味・相性の説明")]))
body += blk("社名を決める前に確認したい商標・ドメイン", "<p>名前の候補が決まったら、商標やドメインが使えるかを、ご自身または専門家（弁理士など）でご確認ください。Ringbellは姓名判断の観点からのご提案を行います。</p>")
body += blk("会社名・屋号の命名の料金", table(["メニュー", "料金（税込）"], [
    ("会社名・屋号・ビジネスネーム命名コンサル", "55,000円"),
    ("既存のお名前（社名・屋号）の鑑定", "1件 16,500円（追加1名につき 11,000円）")], narrow=True))
body += blk("会社名・屋号の命名 よくあるご質問", faq([
    ("社名に英語やカタカナを使いたいのですが、鑑定できますか？", "できます。"),
    ("今の社名がよくないと言われたら、変えないといけませんか？", "いいえ。Ringbellの姓名判断に吉凶はありません。今の名前が持つ力をどう活かすかをお伝えします。"),
    ("代表者が複数いる場合は？", "代表者全員のお名前との相性を見ます。"),
    ("法人としての顧問契約や、社員の方の鑑定もできますか？", 'できます。<a href="/business/">法人のご相談</a>をご覧ください。')]))
body += blk("あわせて読む", links([("赤ちゃんの名付け・命名相談", "/naming/baby/"), ("法人のご相談", "/business/"), ("算命学で読む「攻めどき」と「守りどき」", "/timing/"), ("鑑定士", "/profile/")]))
sub("naming/company/index.html", "会社名・屋号の命名と姓名判断｜代表者の名前との相性から考える｜Ringbell",
    "会社名・屋号・ビジネスネームを、代表者の本名との相性と正しい字画から考える命名コンサルティング。複数の候補を提案し、納得できる名前になるまで伴走します。55,000円。既存の社名の鑑定は16,500円から。",
    body, "per", ld=[service("会社名・屋号の命名コンサルティング", "会社名・屋号・ビジネスネームを、代表者の本名との相性と正しい字画から考える命名コンサルティング。", [("会社名・屋号・ビジネスネーム命名コンサル", 55000), ("既存のお名前（社名・屋号）の鑑定", 16500)])])


# =====================================================================
# お子さまの名付け /naming/baby/ （contents.md 4）
# =====================================================================
body = head("Naming", "赤ちゃんの名付け・<wbr>命名相談<br>家族との相性から<wbr>考える",
            "Ringbellの名付けは、家族のなかでお子さまが穏やかに過ごせることを大切にしています。ご両親やごきょうだいの名前との相性を五行陰陽論で読み解き、ご希望の響きに合う漢字で、複数の候補をご提案します。",
            [("命名", "/naming/"), ("赤ちゃんの名付け・命名相談", "/naming/baby/")])
body += blk("赤ちゃんの名付け相談をおすすめする方", checks(["生まれてくる子の名前を、家族みんなが納得できる形で決めたい", "呼びたい響きは決まっているが、漢字で迷っている", "名付けの本や無料サイトで、結果がバラバラで決められない", "上の子との相性も大切にしたい"]))
body += blk("家族との相性から考える、Ringbellの名付け",
            "<h3>1. 家族との相性を見る</h3>" + FIG_AISHO + SEIMEI_AISHO +
            "<h3>2. 吉凶で決めない</h3>" + SEIMEI_KIKKYO.replace("<p>←", "<p>") +
            "<h3>3. 正しい字画で数える</h3>" + SEIMEI_JIKAKU +
            "<h3>4. 名前の3つの側面</h3>" + FIG_KAKUSU + SEIMEI_KAKUSU +
            "<h3>5. ご希望の響きを大切にする</h3><p>響きから漢字を一緒に考えます。</p>"
            "<h3>6. 生年月日もあわせて見る（ご希望の方）</h3><p>出産予定日では鑑定になりません。生年月日をあわせて見る場合は、お生まれになってから、その日をもとに鑑定します。</p>")
body += blk("赤ちゃんの名付け相談の進め方", steps([
    ("LINEで希望を連絡", "日程調整後に銀行振込で事前決済"),
    ("ヒアリング（約30分）", "響きの希望、込めたい想い、ご家族のお名前"),
    ("初回提案と方向性のすり合わせ（約30分）", ""),
    ("最終提案（約60分）", "複数の候補と、それぞれの意味・家族との相性の説明")])
    + '<p class="note" style="margin-top:var(--space-2)">※生年月日もあわせて見る場合は、1〜3を出産前に行い、4をお生まれになってから数日以内に行います。</p>')
body += blk("名付けはいつ相談する？出生届の期限から考える", "<p>出生届は、生まれた日を含めて14日以内に提出が必要です。</p>" + ul([
    "<b>名前だけで考える場合:</b> 出産前からご相談いただけます",
    "<b>生年月日もあわせて見る場合:</b> 出産予定日の1か月前くらいまでにご相談ください。事前にヒアリングと方向性のすり合わせを済ませておき、お生まれになってから数日以内に、生年月日をふまえた最終提案のセッションを行います"]))
body += blk("赤ちゃんの名付け相談の料金", table(["メニュー", "料金（税込）"], [
    ("お子さま命名コンサル", "55,000円"), ("すでにある名前の鑑定", "1件 16,500円（追加1名につき 11,000円）")], narrow=True))
body += blk("名付け相談をしたお客様の声", voices(["A"]))
body += blk("赤ちゃんの名付け よくあるご質問", faq([
    ("候補はいくつもらえますか？", "5候補程度です。"),
    ("生まれる前でも相談できますか？", "はい。生まれる前からのご相談をおすすめしています。生年月日もあわせて見る場合は、出産予定日の1か月前くらいまでにご相談ください。出産予定日では鑑定ができないため、お生まれになってから数日以内に最終提案のセッションを行います。"),
    ("夫婦で意見が分かれています。", "お二人のお話を伺ってご提案することも可能です。両方が納得できるように伴走します。ただ、最後に決めるのはお二人です。"),
    ("遠方ですが相談できますか？", "はい。基本的にZoomなどのオンラインで行っています。"),
    ("戸籍に使えない漢字を提案されることはありますか？", "ありません。戸籍に使える漢字の範囲でご提案します。")]))
body += blk("あわせて読む", links([("会社名・屋号の命名", "/naming/company/"), ("個人鑑定", "/personal/"), ("スクール", "/school/")]))
sub("naming/baby/index.html", "子供の名付け・赤ちゃんの命名相談｜家族との相性から考える姓名判断｜Ringbell",
    "生まれてくるお子さまの名前を、ご両親・ごきょうだいとの相性と正しい字画から考える命名コンサルティング。響きや漢字のご希望を伺い、複数の候補をご提案します。55,000円。",
    body, "per", ld=[service("子供の名付け・命名コンサルティング", "生まれてくるお子さまの名前を、ご両親・ごきょうだいとの相性と正しい字画から考える命名コンサルティング。", [("お子さま命名コンサル", 55000), ("すでにある名前の鑑定", 16500)])])


# =====================================================================
# タイミングの相談 /timing/ （contents.md 10）
# =====================================================================
body = head("Timing", "算命学で読む<br>「攻めどき」と<wbr>「守りどき」",
            "努力しても結果が出ないとき、足りないのは実力ではなく、時期かもしれません。算命学では、人それぞれに攻めに向く時期と、守りに向く時期が巡ってくると考えます。Ringbellは、いま自分がどちらの時期にいるのか、次の節目はいつかを読み解き、動き方を一緒に決めます。",
            [("算命学で読む「攻めどき」と「守りどき」", "/timing/")])
body += blk("起業・転職・結婚・引越し…タイミングを相談したいとき", bpic("tm-hourglass", "砂時計と、つぼみと紅葉の枝") + checks(["起業・開業・法人化の日を決めたい", "転職・独立・異動を考えている", "引越し・結婚・家を建てるなど、大きな決断を控えている", "新規事業や大きな投資の時期を見極めたい", "頑張っているのに、空回りしている気がする"]))
body += blk("大運・年運・天中殺——算命学で見る3つの時間", f'<figure class="diagram">{art.three_times()}<figcaption>10年・1年の流れと、12年に2年巡ってくる天中殺</figcaption></figure>' '<div class="three">'
            '<div><span class="n">1</span><h3>大運</h3><p>10年ごとに切り替わる人生の流れ。攻めに向く10年か、守りに向く10年か</p></div>'
            '<div><span class="n">2</span><h3>年運</h3><p>1年ごとの流れ。今年は何に力を注ぐ年か</p></div>'
            '<div><span class="n">3</span><h3>天中殺</h3><p>12年に2年巡ってくる時期。外へ大きく動くより、学び・準備・整理に向く</p></div></div>', wide=True)
body += blk("天中殺は悪いことが起きる時期ではない", "<p>天中殺は、悪いことが起きる時期ではありません。外に向かって大きく動くより、内側を整え、次に備えることに向く時期です。</p><p>とはいえ、仕事や人生には、天中殺でも動かなければならない場面があります。その場合も、どう動けばよいかの処方箋をお出しできることが多くあります。「動いてはいけない」で終わらせず、動くならどう動くかを一緒に考えます。</p>"
            + sho_fig("shunka", "春有百花秋有月", "はるにひゃっかあり<br>あきにつきあり", "春には百花が、秋には月がある。<br>どの季節にも、その時ならではの良さがある。<br>『無門関』の句です。", "mid"))
body += blk("日取り・タイミング鑑定の方法と料金", bpic("tm-book", "和紙の上の和綴じの本と万年筆、湯呑み") + "<p><b>日付やタイミングのご相談は、90分以上の鑑定でお受けしています。</b></p><p>日付は、鑑定のなかでいちばん難しいご相談です。そもそも「良い日付」の定義が、人によって違います。その人の宿命や、これまでの生き方を総合的に見て、やっとわかるものです。</p><p>それでも、ただ一つのベストな日付が出るとは限りません。「この日なら、こういう目的のために」「この日なら、こういう可能性もある」と、日付ごとに意味が変わります。その中身をご説明し、ご自身で選んでいただくために、90分以上の時間をいただいています。</p>"
            + table(["メニュー", "料金（税込）", "こんな方に"], [
                ("タイミング鑑定", "90分 25,300円／120分 33,000円", "開業日・入籍日など、決めたい日や時期がある"),
                ('<a href="/techo/">オーダーメイド手帳</a>', "22,000円〜", "1年間の流れを、月ごとに知って計画したい"),
                ('<a href="/personal/">宿命鑑定</a>', "38,500円（3時間）", "初めての方。人生全体の流れから知りたい"),
                ('<a href="/business/consulting/">企業鑑定</a>', "99,000円", "会社の上場・投資・組織変更の時期を見たい")])
            + '<div class="tint" style="margin-top:var(--space-3)"><p><b>初めての方へ:</b> タイミング鑑定は、宿命鑑定またはお試し鑑定を受けた方が対象です。初めての方は、まず宿命鑑定かお試し鑑定からお申し込みください。日付を見るには、その方の宿命を知っていることが前提になるためです。</p></div>'
            + '<p class="note" style="margin-top:var(--space-2)">※30分・60分のリピート鑑定、LINEでのリピート鑑定では、日付やタイミングのご相談はお受けしていません。</p>')
body += blk("タイミングの相談をしたお客様の声", voices(["M", "R"]), wide=True)
body += blk("天中殺・日取りのよくあるご質問", faq([
    ("天中殺の時期に、どうしても動かないといけない場合は？", "天中殺の時期に動く場合でも、処方箋をお出しできることが多くあります。何のために、どう動くかを、その方の宿命とあわせて一緒に考えます。"),
    ("日付だけを短く見てもらえますか？", "日付やタイミングのご相談は、90分以上の鑑定でお受けしています。良い日付は、その人の宿命やこれまでの生き方を総合的に見て、やっとわかるものです。また、日付ごとに「この目的に向く」「こういう可能性がある」と意味が変わるため、それをご説明する時間が必要です。"),
    ("一番良い日を1日だけ教えてもらえますか？", "ただ一つのベストな日付が出るとは限りません。いくつかの候補日と、それぞれの日が持つ意味をお伝えし、目的に合わせて選んでいただきます。"),
    ("会社の設立日も見られますか？", 'はい。代表者の方の宿命とあわせて見ます。会社名もあわせて決める場合は<a href="/naming/company/">会社名・屋号の命名</a>をご覧ください。')]))
body += blk("あわせて読む", links([("経営者の経営相談", "/business/consulting/"), ("個人鑑定", "/personal/"), ("会社名・屋号の命名", "/naming/company/"), ("赤ちゃんの名付け・命名相談", "/naming/baby/"), ("スクール（天中殺は中級講座で学べます）", "/school/")]))
sub("timing/index.html", "算命学で読む「攻めどき」と「守りどき」｜タイミングの相談｜Ringbell",
    "起業、開業日、転職、引越し、結婚、投資。算命学の大運と天中殺で、動くのに向く時期と、土台を固めるのに向く時期を読み解きます。日付・タイミングのご相談は90分からの鑑定でお受けします。",
    body, "per")


# =====================================================================
# 法人のご相談 /business/ （contents.md 6）
# =====================================================================
BIZ = ("法人のご相談", "/business/")
body = head("Business", "経営・人事・研修に<wbr>算命学を<br>法人のご相談",
            "同じ戦略、同じ努力でも、結果が分かれることがあります。違いを生むのは、「誰が」「どの役割で」「いつ」動くか。Ringbellは算命学で、経営者と社員それぞれの生まれ持った資質と、巡ってくる時期を読み解き、経営と人事の判断材料としてお渡しします。",
            [BIZ])
body += blk("経営相談・人事顧問・企業研修——3つの入口", mcards([
    ("経営者の経営相談", "企業鑑定 99,000円〜", "起業・事業拡大・上場・後継者など、経営の節目を迎えている経営者", "/business/consulting/"),
    ("人事×算命学", "顧問 月額110,000円〜", "配置・育成・面談・チームづくりに悩む経営者・人事担当者", "/business/hr/"),
    ("企業研修 YOUR CARDS for TEAM", "10名 198,000円〜", "お互いの違いを理解し、チームとして動ける組織にしたい会社", "/business/training/"),
]), wide=True)
body += blk("なぜ経営者は算命学を取り入れるのか", '<p>経営者は、判断の連続です。算命学を取り入れている経営者の方からよく言われるのは、「選択肢を狭められる」というメリットです。</p>' + links([("なぜ経営者は算命学を取り入れるのか", "/business/why/")]))
body += blk("経営と人事の現場を知る鑑定士が、法人のご相談を受ける理由", f'<div class="photo-band" style="max-width:360px">{pic("training", [716], 716, 960, "企業研修の様子", "photo", "360px")}</div>' + ul([
    "鑑定士の萩原江里は、1000人以上の鑑定を経て鑑定体系を創り上げ、芸能人や上場企業の経営者などの鑑定を紹介のみで10年行ってきました",
    "鑑定士の萩原寛之は、企業の営業・人事・組織開発、保育・介護施設の運営を経験。現場の言葉で話せます",
    "個人鑑定のお客さまから、採用や事業の節目、上場の時期のご相談を多くいただいてきました",
    "法人のご相談には、萩原寛之と萩原江里の2人で入ります"]))
body += blk("算命学を会社の判断材料として使うために", bpic("biz-seal", "朱色の封蝋で封をした封筒と万年筆") + ul([
    "お預かりした社員の方・候補者の方の情報は、鑑定の目的以外には使わず、外部に出しません（秘密保持契約にも対応）",
    "採用・配置・育成・面談・チームづくりの判断材料としてお使いいただけます。最終的な判断は貴社が行い、算命学はそのための材料のひとつです"]))
body += blk("個人鑑定と企業鑑定の違い", '<p>「ご自身の人生」のご相談は個人鑑定、「会社の判断」のご相談は企業鑑定です。迷ったときの見分け方は、<a href="/business/personal-or-business/">個人鑑定と企業鑑定のちがい</a>にまとめています。</p>')
body += blk("企業鑑定・企業顧問の料金（概要）", table(None, [("企業鑑定（初回）", "99,000円"), ("企業顧問（月額）", "55,000円／110,000円／個別見積もり")], narrow=True)
            + links([("料金表の詳細", "/business/consulting/")]))
body += blk("法人のご相談 よくあるご質問", faq([
    ("占いを会社の判断に使って大丈夫ですか？", "判断を占いに委ねるのではありません。数字や現場の情報に、「人の資質」と「時期」という見落としやすい視点を足すために使います。"),
    ("秘密は守られますか？", "はい。ご相談の内容は外部に出しません。ご希望があれば秘密保持契約（NDA）を結びます。"),
    ("請求書払いはできますか？", "はい、対応しています。"),
    ("東京・山梨以外の会社でも依頼できますか？", "はい。基本はオンラインですが、ご相談いただければ出張も可能です。")]))
body += blk("あわせて読む", links([("算命学で読む「攻めどき」と「守りどき」", "/timing/"), ("会社名・屋号の命名", "/naming/company/"), ("萩原寛之のプロフィール", "/profile/hiroyuki/")]))
sub("business/index.html", "法人のご相談｜経営・人事・研修に算命学を｜Ringbellの宿命鑑定",
    "経営者の判断、採用後の配置・育成、チームづくりに、算命学という「人とタイミング」の物差しを。人事・組織開発の現場経験をもつ鑑定士が、経営相談・人事相談・企業研修を行います。",
    body, "biz")


# =====================================================================
# 経営者に算命学が役立つ理由 /business/why/ （萩原の言葉をもとに構成）
# =====================================================================
body = head("Business / Why", "なぜ経営者は<br>算命学を<wbr>取り入れるのか",
            "経営者は、判断の連続です。算命学を取り入れている経営者の方から、よく言われるメリットがあります。それは「選択肢を狭められること」。自分の宿命やリズム、自分にとって良いタイミングがわかると、苦労すべきポイントを精査できるようになります。",
            [BIZ, ("なぜ経営者は算命学を取り入れるのか", "/business/why/")])
body += blk("同じ戦略でも結果が分かれる理由は「人」と「時期」",
            "<p>同じ戦略、同じ努力でも、結果が分かれることがあります。前任の社長と同じやり方をしているのに、自分の代では結果が出ない。他社でうまくいった方法をまねても、うまくいかない。</p>"
            "<p>数字や戦略では説明しきれないこの差は、多くの場合「誰が」「どの役割で」「いつ」動いたかの違いから生まれます。経営者自身の資質に合ったやり方か、力を注ぐ時期が合っているか。人数の限られた会社ほど、一人の配置やひとつの決断のタイミングが、業績に直結します。</p>"
            + f'<figure class="diagram">{art.venn()}<figcaption>「誰が」「どの役割で」「いつ」が重なるところで、結果が分かれます</figcaption></figure>')
body += blk("経営がすいすい進むとき、進まないときの違い",
            "<p>誰しも、なんだかうまくいかない、予定が合わない、進めようと思っても進まない、というときがあると思います。反対に、すいすい話が決まって、スムーズに進んでしまうときもあります。</p>"
            "<p>後者は、宿命に合った行動をとっていたり、自分の良いタイミングで事を起こしていたりする可能性が高いと考えています。そういうときは、天に味方される感じになります。</p>"
            "<p>別の言い方をすると、自然の摂理に則っているから、流れに乗れている。そこに自然からの応援が入るイメージです。自分のリズムや宿命・天命に合った行動は、応援されます。</p>"
            + sho_fig("dohoshizen", "道法自然", "みちはしぜんにのっとる", "道は、自然にのっとる。<br>『老子』の言葉です。", "tall"))
body += blk("経営判断の選択肢を狭め、苦労すべきポイントを精査する",
            bpic("why-path", "朝の光が差す、二手に分かれた森の小道") +
            "<p>だから経営者は、苦労すべきポイントを精査できます。選択肢を狭められる。これが、経営者の方から算命学のメリットとしてよく言われることです。</p>"
            "<h3>経営者のご相談で見ること</h3>" + checks(["人事・配置", "採用", "拡大の時期・縮小の時期", "自分のやり方が宿命に合っているか"]))
body += blk("経営の「攻めどき」「守りどき」を大運・年運・天中殺で読む",
            "<p>算命学では、人それぞれに攻めに向く時期と、守りに向く時期が巡ってくると考えます。10年ごとに切り替わる大運、1年ごとの年運、そして12年に2年巡ってくる天中殺です。</p>"
            f'<figure class="diagram">{art.wave()}<figcaption>攻めに向く時期と、守りに向く時期が巡ってきます</figcaption></figure>'
            "<p>守りに向く時期に無理に攻めると、力を使うわりに形になりにくい。反対に、その時期に土台固めや人材育成、仕組みの見直しに力を注いでおくと、次の攻めどきに大きく動けます。努力が足りないのではなく、時期が合っていないだけ、ということも少なくありません。</p>"
            "<p>天中殺は、悪いことが起きる時期ではありません。内側を整え、次に備えることに向く時期です。どうしても動かなければならない場面でも、どう動けばよいかの処方箋をお出しできることが多くあります。</p>"
            + links([("算命学で読む「攻めどき」と「守りどき」", "/timing/")]))
WHY_PIC = {"事業承継": ("why-key", "黒い盆の上に置かれた古い鍵"), "重要な採用": ("why-chair", "白い壁の前に置かれた一脚の木の椅子"), "出店": ("why-noren", "格子戸にかかる朱色の暖簾")}
body += blk("事業承継・採用・出店——算命学が経営に役立つ3つの場面", '<div class="cols3">' + "".join(f'<div class="tint">{pic(WHY_PIC[t][0], [600, 400], 600, 600, WHY_PIC[t][1], "tp", "(min-width: 1024px) 340px, 100vw")}<h3 style="margin-top:0">{t}</h3><p>{d}</p></div>' for ic, t, d in [
    ("users", "事業承継", "誰に引き継ぐか、いつ引き継ぐか"),
    ("user", "重要な採用", "この人を採用していいのか"),
    ("pin", "出店", "出店のタイミングや出店する場所、お店のやり方")]) + "</div>", wide=True)
body += blk("採用・出店・撤退——経営者の実際のご相談から",
            "<h3>採用</h3><p>採用した人が活躍したというお声はもちろんなのですが、逆に、いつ頃辞めてしまう可能性があるとか、どんな問題をいつ頃起こす可能性があるなどのようなこともお伝えしています。それがそのまま当たってしまい、江里さんに「やめておいたほうがいい」と言われた人を採用することは怖くてできなくなりました。というお声をいただくことが多いです。</p>"
            "<h3>出店</h3><p>新しい出店がすごくうまくいって、感謝されている事例があります。出店タイミングやその経営者様の宿命に合うようなコンセプトをご提案させていただき、そのまま実行してくださった結果、事業が急成長されました。こういった例からのご紹介を多くいただいています。</p>"
            "<h3>うまくいったとき、撤退するとき</h3><p>不自然にうまくいきすぎたとき反動がきてしまうという法則もあると考えています。</p><p>うまくいったときの心持ちや、反対に撤退の仕方やその時期など、極力ダメージが少なくなるようなやり方までお伝えしています。</p>"
            "<h3 style=\"margin-bottom:var(--space-2)\">お客様の声</h3>" + voices(["R"]))
body += blk("算命学は占いではなく、自然の法則であり「軍略」",
            bpic("why-go", "対局の途中の碁盤と碁笥") +
            "<p>私たちは、算命学をあまり「占い」だとは思っていません。便宜的に占いと言っていますが、算命学は自然の法則であり、軍略です。そもそもが、軍略や帝王学のようなルーツを持っています。</p>"
            "<p>判断を占いに委ねるのではありません。数字や現場の情報に、「人の資質」と「時期」という見落としやすい視点を足すために使います。</p>"
            "<h3>天の時・地の利・人の和</h3>"
            "<p>古くから、物事の成否を分けるものとして「天の時・地の利・人の和」が語られてきました。立地や資源（地の利）、組織や人材（人の和）は、知恵と努力で整えることができます。けれど「天の時」だけは、どれほど優秀な経営者でも思いどおりにはできません。</p>"
            "<p>算命学は、この「天の時」と、目に見えにくい「人」の資質を読むための知恵です。いつ動くか、誰をどこに置くか、何に備えるか。経営の判断に、その視点を加えます。</p>"
            + links([("算命学とは", "/sanmeigaku/")]))
body += blk("スピリチュアルではない、Ringbellの経営者向け鑑定",
            "<p>見えないものが見えるような、スピリチュアルな能力は私たちにはありません。むしろ、昔からの知恵や叡智である算命学や東洋思想をしっかり遡って研究し、そこに忠実にお伝えしています。</p>"
            "<p>そのうえで、事業の経験や、美容の仕事で人と向き合ってきた経験が、それを現代に通じるように翻訳することに役立っていると思います。</p>"
            + links([("萩原江里のプロフィール", "/profile/eri/"), ("萩原寛之のプロフィール", "/profile/hiroyuki/")]))
body += blk("経営者に必要な「社外の相談相手」として",
            bpic("why-lighthouse", "夕暮れの岬に立つ灯台") +
            "<p>経営者は、立場が上がるほど、率直に意見を言ってくれる人が少なくなります。帝王学では、優れたリーダーは師を持ち、耳の痛いことを言ってくれる側近を持ち、社外の相談役を持つべきだとされてきました。</p>"
            "<p>Ringbellは、利害関係のない社外の相談相手として、経営者が自分自身と時期を客観的に見るためのお手伝いをします。継続してご相談いただく場合は、月額の顧問契約もご用意しています。</p>"
            + links([("企業顧問の料金", "/business/consulting/")]))
body += blk("経営相談・人事・企業研修｜目的別のご相談メニュー", mcards([
    ("経営者の経営相談", "企業鑑定 99,000円〜", "起業・事業拡大・上場・後継者など、経営の節目に", "/business/consulting/"),
    ("人事×算命学", "顧問 月額110,000円〜", "配置・育成・面談・チームづくりに", "/business/hr/"),
    ("企業研修 YOUR CARDS for TEAM", "10名 198,000円〜", "お互いの違いを理解し、チームとして動ける組織に", "/business/training/"),
    ("個人鑑定と企業鑑定のちがい", "", "どちらに申し込めばいいか迷ったら", "/business/personal-or-business/"),
]), wide=True)
body += blk("経営に算命学を使うときのよくあるご質問", faq([
    ("占いを会社の判断に使って大丈夫ですか？", "判断を占いに委ねるのではありません。数字や現場の情報に、「人の資質」と「時期」という見落としやすい視点を足すために使います。"),
    ("結果が悪い時期だったら、動いてはいけませんか？", "いいえ。動けない時期ではなく、準備や土台固めに向く時期です。その時期に何をすれば次に生きるかをお伝えします。"),
    ("適性検査とは何が違いますか？", "適性検査は、回答した時点の状態を測ります。算命学は生年月日から、その人がもともと持っている性質と、時期による変化を読みます。両方を合わせると、人の見え方が立体的になります。")]))
WHY_ARTICLES = []  # (タイトル, URL) を入れると「関連する記事」が表示される
if WHY_ARTICLES:
    body += blk("関連する記事", '<ul class="list">' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in WHY_ARTICLES) + "</ul>")
body += blk("あわせて読む", links([("法人のご相談", "/business/"), ("算命学で読む「攻めどき」と「守りどき」", "/timing/")]))
sub("business/why/index.html", "なぜ経営者は算命学を取り入れるのか｜事業承継・採用・出店の判断に活かす｜Ringbell",
    "経営者は判断の連続。宿命やリズム、良いタイミングに合った行動は流れに乗れる。事業承継・重要な採用・出店のタイミングまで、算命学で選択肢を狭め、苦労すべきポイントを精査する方法を紹介します。",
    body, "biz")


# =====================================================================
# 経営者の経営相談 /business/consulting/ （contents.md 7）
# =====================================================================
body = head("Business", "経営者のための<wbr>算命学 経営相談<br>資質と<wbr>攻めどきを読む",
            "成果は、努力だけでは決まりません。経営者自身の資質に合った戦い方をしているか、力を注ぐ時期が合っているか。Ringbellの経営相談は、算命学で経営者の宿命と時期を読み解き、「何に集中し、いつ動くか」を一緒に整理します。",
            [BIZ, ("経営者の経営相談", "/business/consulting/")])
body += blk("起業・事業拡大・後継者…経営相談をおすすめする経営者", checks(["起業・法人化・新規事業・上場の時期を見極めたい", "前任者や他社のやり方をまねても、うまくいかない", "自分が前に出るべきか、参謀を立てるべきか迷っている", "組織が大きくなり、任せ方・育て方に悩んでいる", "後継者や幹部候補を誰にするか考えている", "相談できる相手がいない"]))
CON_PIC = {"1. 経営者としての資質": ("top-sprout", "鉢から伸びる若い芽"), "2. 勝ちパターン": ("biz-shogi", "白い台の上の将棋の駒と朱色の扇子"), "3. 攻めどき・守りどき": ("top-branch", "つぼみと紅葉がついた一本の枝"), "4. 人との組み合わせ": ("top-bowls", "白磁と墨色の器、朱色の小皿")}
body += blk("算命学の経営相談でわかること", '<div class="cols2">' + "".join(f'<div class="tint">{pic(CON_PIC[t][0], [600, 400], 600, 600, CON_PIC[t][1], "tp", "(min-width: 1024px) 480px, 100vw")}<h3 style="margin-top:0">{t}</h3><p>{d}</p></div>' for ic, (t, d) in zip(["star", "trend", "clock", "users"], [
    ("1. 経営者としての資質", "前に立って引っ張る人か、仕組みをまとめる人か。一から立ち上げる人か、受け継いで伸ばす人か"),
    ("2. 勝ちパターン", "規模を広げるのが合うか、地域や顧客との関係を深めるのが合うか。自分がやるべき仕事と、人に任せるべき仕事"),
    ("3. 攻めどき・守りどき", '大運（10年ごとの流れ）と天中殺から、投資や拡大に向く時期と、土台固めや人材育成に向く時期（<a href="/timing/">算命学で読む「攻めどき」と「守りどき」</a>）'),
    ("4. 人との組み合わせ", "右腕・幹部・後継者との相性と、役割分担")])) + "</div>", wide=True)
body += blk("経営相談（企業鑑定）の進め方", steps([
    ("お問い合わせ", "LINEまたはフォーム"),
    ("初回ヒアリング（60分）", "事業の状況、ご相談のテーマ、経営者と関係者の生年月日"),
    ("セッション（120分）", "鑑定結果をもとに、経営の判断を一緒に整理（対面またはオンライン）"),
    ("鑑定結果の資料（PDF）をお渡し", ""),
    ("その後は、単発のご相談、または月額の顧問契約へ", "")]))
body += blk("企業鑑定・企業顧問の料金", "<h3>企業鑑定（初回）</h3>" + table(["メニュー", "料金（税込）", "内容"], [("企業鑑定", "99,000円", "初回ヒアリング60分＋セッション120分")])
            + "<h3>単発のご相談（企業鑑定を受けた会社が対象）</h3>" + table(["メニュー", "料金（税込）"], [("LINE鑑定", "1案件 11,000円"), ("30分鑑定", "16,500円"), ("60分鑑定", "33,000円"), ("夫婦2人での経営相談", "60分 55,000円")], narrow=True)
            + "<h3>企業顧問（月額制）</h3>" + table(["プラン", "月額（税込）", "内容"], [
                ("企業鑑定顧問（萩原江里が中心）", "55,000円", "月60分の鑑定（分割利用可）／LINEでの鑑定・相談 月5案件まで／優先予約・優先回答／経営者の年間・月間の運気の把握"),
                ("企業経営顧問（夫婦2人体制）", "110,000円", "月120分の鑑定・経営相談（分割利用可）／LINEでの鑑定・相談 月10案件まで／優先予約・優先回答／人事・組織・経営に関する実務的な助言／経営チームの継続的な把握"),
                ("組織開発・研修付き顧問", "個別見積もり", 'YOUR CARDSを活用した社員研修・幹部育成・組織開発まで実施（<a href="/business/training/">企業研修</a>）')]), wide=True)
body += blk("経営相談 よくあるご質問", faq([
    ("個人の宿命鑑定と何が違いますか？", '個人の宿命鑑定は、人生全体をご本人と見ていきます。経営相談は、会社の判断に焦点を絞り、必要に応じて役員や社員の方との関係も見ます。詳しくは<a href="/business/personal-or-business/">個人鑑定と企業鑑定のちがい</a>をご覧ください。'),
    ("上場や資金調達の時期も相談できますか？", "できます。算命学で見た時期を、事業計画と照らし合わせて一緒に考えます。"),
    ("結果が悪い時期だったら、動いてはいけませんか？", "いいえ。動けない時期ではなく、準備や土台固めに向く時期です。その時期に何をすれば次に生きるかをお伝えします。")]))
body += blk("あわせて読む", links([("なぜ経営者は算命学を取り入れるのか", "/business/why/"), ("人事×算命学", "/business/hr/"), ("算命学で読む「攻めどき」と「守りどき」", "/timing/"), ("会社名・屋号の命名", "/naming/company/"), ("萩原寛之のプロフィール", "/profile/hiroyuki/"), ("代官山のサロン", "/area/daikanyama/")]))
sub("business/consulting/index.html", "経営者の経営相談×算命学｜資質と攻めどきを読む｜Ringbellの宿命鑑定",
    "起業、事業拡大、上場、後継者選び。経営者の宿命から、勝ちパターンと攻めどき・守りどきを算命学で読み解く経営相談。企業鑑定は初回ヒアリング60分＋セッション120分で99,000円。月額の顧問契約にも対応。",
    body, "biz", ld=[service("経営者の経営相談（企業鑑定）", "経営者の宿命から、勝ちパターンと攻めどき・守りどきを算命学で読み解く経営相談。初回ヒアリング60分＋セッション120分。", [("企業鑑定（初回）", 99000)])])


# =====================================================================
# 人事×算命学 /business/hr/ （contents.md 8）
# =====================================================================
body = head("Business", "人事×算命学<br>採用・配置・育成・<wbr>チームづくりに",
            "人事の仕事は、利益を生む仕事です。誰をどこに置き、何を評価し、どう育てるかで、同じ人数でも組織の力は大きく変わります。Ringbellは算命学で社員一人ひとりの資質を読み解き、人事の判断に「その人がもともと持っている力」という視点を加えます。",
            [BIZ, ("人事×算命学", "/business/hr/")])
body += blk("採用・配置に悩む会社・人事担当者へ", checks(["採用で、面接だけでは人柄や相性が見えきれない", "空いたポジションに、手の空いている人を入れる配置になっている", "優秀なはずの人が、部署を変えたら力を発揮できなくなった", "上司と部下の関係がうまくいかず、離職につながっている", "面談で、相手が何を大事にしているのかがつかめない", "少人数の会社で、一人の配置が業績に直結する"]))
body += blk("配置・評価・育成・チームづくり——人事の場面で算命学がわかること", bpic("hr-blocks", "形と色の違う積み木を組み合わせた形") + table(["場面", "算命学でわかること"], [
    ("配置", "その人が力を発揮しやすい役割（前に出て開拓する／仕組みを守る／考えて企画する、など）"),
    ("評価", "その人が何を「やりがい」と感じるか。同じ評価でも、響く人と響かない人がいる理由"),
    ("育成・面談", "伸ばし方、声のかけ方、つまずきやすいところ"),
    ("チームづくり", "メンバーの組み合わせ、上司と部下の相性、役割分担"),
    ("採用", "候補者の資質と、今のチームに加わったときの組み合わせ")]))
body += blk("企業の人事・組織開発を経験した鑑定士が担当", '<p>萩原寛之は、企業で人事・組織開発に携わり、人事システムのコンサルティング、保育・介護施設の運営を経験しています。人事制度の言葉と、算命学の言葉の両方で、現場で使える形にしてお伝えします。</p>')
body += blk("人事×算命学の進め方", steps(["お問い合わせ", ("ヒアリング", "組織の状況、課題、対象の方の範囲"), "対象の方の生年月日をお預かり", "鑑定と分析",
                             ("報告", "一人ひとりの資質と、配置・関わり方の提案（PDF）"), ("フォロー", "面談の前の相談、異動の時期の相談など")]))
body += blk("人事×算命学の料金", ul(["継続して人事の相談をする場合: 企業経営顧問（夫婦2人体制）月額110,000円。人事・組織・経営に関する実務的な助言を含む",
                       "社員研修・幹部育成まで含める場合: 組織開発・研修付き顧問（個別見積もり）"]) + links([("料金表の詳細", "/business/consulting/")]))
body += blk("人事×算命学 よくあるご質問", faq([
    ("お預かりした社員の情報はどう扱われますか？", "鑑定の目的以外には使わず、外部に出しません。ご希望があれば秘密保持契約を結びます。"),
    ("適性検査とは何が違いますか？", "適性検査は、回答した時点の状態を測ります。算命学は生年月日から、その人がもともと持っている性質と、時期による変化を読みます。両方を合わせると、人の見え方が立体的になります。"),
    ("何人から依頼できますか？", "1名からご依頼いただけます。")]))
body += blk("あわせて読む", links([("なぜ経営者は算命学を取り入れるのか", "/business/why/"), ("企業研修", "/business/training/"), ("経営者の経営相談", "/business/consulting/"), ("スクール（人事担当者向けの講座）", "/school/"), ("萩原寛之のプロフィール", "/profile/hiroyuki/")]))
sub("business/hr/index.html", "人事×算命学｜配置・評価・育成・チームづくりに｜Ringbellの宿命鑑定",
    "「空いた席に人を入れる配置」から「資質に合わせた配置」へ。人事・組織開発の現場を経験した鑑定士が、算命学で社員一人ひとりの資質を読み解き、配置・面談・育成・チームづくりを支援します。",
    body, "biz", ld=[service("人事×算命学（人事顧問）", "算命学で社員一人ひとりの資質を読み解き、配置・評価・育成・チームづくりの判断材料をお渡しします。", [("人事顧問（月額）", 110000)])])


# =====================================================================
# 企業研修 /business/training/ （contents.md 9）
# =====================================================================
body = head("Business / Training", "YOUR CARDS for TEAM",
            "YOUR CARDS for TEAMは、会社をひとつの冒険パーティーに見立て、社員一人ひとりに配られたカードを使って、自分と仲間の才能・役割・働き方の違いを発見する研修です。目指すのは、相手のタイプを知ることではありません。「このメンバーで、どうすればもっといい仕事ができるか」を考え、実際の行動に落とし込むことです。",
            [BIZ, ("企業研修", "/business/training/")])
body = body.replace('<p class="lead">', '<p class="catch">一人ひとりが主人公。違いを活かして、最強のパーティーをつくる。</p><p class="lead">', 1)
body += f'<div class="wrap wrap-text hero-photo fade" style="max-width:520px">{pic("training", [716], 716, 960, "企業研修の様子", "photo tall", "(min-width: 560px) 480px, 100vw")}</div>'
body += blk("自分を知り、仲間を知る——研修の考え方", '<ol class="flow4"><li>自分を知る</li><li>仲間を知る</li><li>違いを理解する</li><li>違いを活かしてチームをつくる</li></ol><p style="margin-top:var(--space-3)">RPGの世界観は、ただの演出ではありません。自己理解やチームづくりを、楽しみながら体験するための仕組みです。</p>'
            + sho_fig("wajifudo", "和而不同", "わしてどうぜず", "人と和しながら、<br>むやみに同調しない。<br>『論語』の言葉です。", "tall"), wide=True)
body += blk("チームビルディング研修をおすすめするチーム", checks(["部署間・世代間で、話がかみ合わない", "新しいチームやプロジェクトを、早くまとまらせたい", "管理職が、部下一人ひとりへの関わり方に悩んでいる", "研修をやっても、翌日には元に戻ってしまう"]))
body += blk("算命学をもとにした、研修で使う4種類のカード", table(["カード", "もとになる算命学の要素", "わかること", "問い"], [
    ("AVATAR｜主人公", "十大主星（10種類）", "生まれ持った才能や個性。どんなことを大切にし、どんな強みを発揮する主人公なのか", "自分はどんな主人公なのか？"),
    ("JOB｜職業", "十二大従星（12種類）／BASE・WITH・SHINE", "チームの中で活かせる役割や持ち味。どんな場面で力を発揮するか", "自分はどんな役割で貢献できるか？"),
    ("ROOTS｜属性", "十干（10種類）", "自分らしい生き方の根っこ。迷ったとき、立ち返るべき原点", "自分が忘れてはいけないことは？"),
    ("ENERGY｜エネルギー", "精神寄り〜現実寄り（5段階）", "成果へのたどり着き方。戦略を立てて動くのか、行動と経験から学ぶのか", "自分に合った攻略方法は？")])
    + "<h3>ENERGYの5段階</h3>" + table(["LEVEL", "攻略スタイル"], [
        ("1", "最小限の行動で、人や仕組みを動かす"), ("2", "リスクを洗い出し、省エネで戦略的に進める"), ("3", "バランスを取り、臨機応変に対応する"),
        ("4", "トライ＆エラーで、動きながら考える"), ("5", "行動量と実践経験で突破する")], narrow=True), wide=True)
body += blk("研修当日の流れ（標準180分）", "<p>10〜30名程度、4〜5名で1パーティー</p>" + table(["時間", "章", "内容"], [
    ("0:00–0:15", "オープニング｜冒険のはじまり", "RPGの世界観と研修の目的を共有。会社をパーティーに見立て、今日のゴール「自分と仲間の違いを知り、チームの攻略法を見つける」を確認する"),
    ("0:15–0:50", "第1章｜自分のカードを知る", "4枚のカードの意味を知り、当てはまる点・意外だった点・普段の働き方とのつながりを書き出す（個人ワーク＋ペア共有）"),
    ("0:50–1:20", "第2章｜仲間のカードを知る", "パーティーでカードを見せ合い、「得意なこと」「苦手な進め方」「周囲に助けてほしいこと」を共有する"),
    ("1:20–1:30", "休憩", ""),
    ("1:30–2:10", "第3章｜チームの得意な戦い方を発見", "架空のミッションで役割分担を考える（メインワーク）"),
    ("2:10–2:45", "第4章｜実際の仕事を攻略する", "実際の職場の課題をひとつ選び、誰がどの役割で動き、どこで連携するかを考える"),
    ("2:45–3:00", "エンディング｜パーティーの作戦会議", "チームごとの作戦を発表し、一人ひとりが実践することを宣言する")]), wide=True)
body += blk("研修の山場「パーティー編成」", "<p>ミッション例: 新商品を3か月後に発売せよ</p><p>4〜5名でパーティーを組み、4つのポジションで役割を分担してミッションに挑みます。</p>"
            + table(["ポジション", "役割", "仕事の例"], [("ピッチャー", "新しいことを仕掛ける", "企画・開発・新規営業"), ("キャッチャー", "要望を受け止め、形にする", "既存営業・顧客対応・受注業務"), ("監督", "全体を動かす", "マネジメント・進行管理・調整"), ("審判", "適切か見極める", "審査・監査・経理・分析")])
            + "<p>カードは役割を決めつけるためのものではありません。同じミッションでも、一人ひとりのカードの組み合わせによって、どんな貢献ができるかを考えます。</p><h3>ワークで考えること</h3>"
            + ul(["誰が最初に動くといいか？", "誰が計画を立て、リスクを確認するか？", "誰がメンバー同士をつなげるか？", "誰の力が不足しているか？", "自分たちのチームが失敗しやすい場面はどこか？"])
            + "<p style=\"margin-top:var(--space-2)\">ゲームの楽しさから、実際の組織の課題へつなげます。</p>")
body += blk("研修前・当日・研修後のサポート", table(["タイミング", "内容"], [
    ("研修前", "目的・組織課題のヒアリング、参加者情報のお預かり、一人ひとりのカード制作"), ("研修当日", "4種類のカード（実物）、個人ワークシート、チーム分析、パーティー編成ワーク"),
    ("研修後", "カードの持ち帰り、チームの作戦シート、行動目標"), ("オプション", "個人ステータスシート（A4）、管理職向けフォローアップ")])
    + "<p>カードは研修中に実際に手に取り、並べて動かします。紙のカードは標準でお付けします。</p>")
body += blk("企業研修の料金", table(["メニュー", "時間", "料金（税込）"], [("YOUR CARDS for TEAM", "180分", "10名 198,000円〜")]))
body += blk("この先のプログラム（準備中）", table(["プログラム", "対象", "内容"], [
    ("YOUR CARDS for LEADERS", "管理職・幹部・経営者", "自分のリーダーシップを理解し、部下の違いを活かした任せ方・育て方・チーム編成を考える"),
    ("CAREER DESIGN", "キャリア・配置・次世代リーダー育成", "複数の才能や役割のカードを展開し、本人の可能性やこれからのキャリアを考える")]))
body += blk("継続して組織づくりをしたい会社へ", "<p>社員研修・幹部育成・組織開発まで継続して行う「組織開発・研修付き顧問」（個別見積もり）もあります。</p>" + links([("料金表を見る", "/business/consulting/")]))
body += blk("企業研修 よくあるご質問", faq([
    ("占いに抵抗がある社員がいても大丈夫ですか？", "研修では、当たる・当たらないではなく、自分と仲間の違いを知るための共通言語としてカードを使います。RPGの形にしているのも、身構えずに楽しみながら参加してもらうためです。"),
    ("何人から実施できますか？", "10〜30名程度を想定しています。4〜5名で1つのパーティーを組みます。10名未満でも実施できます。"),
    ("研修のあと、何が残りますか？", "一人ひとりのカードと、チームの作戦シート、行動目標をお持ち帰りいただきます。"),
    ("オンラインで実施できますか？", "現在は対面での実施を考えています。")]))
body += blk("あわせて読む", links([("法人のご相談", "/business/"), ("人事×算命学", "/business/hr/"), ("スクール", "/school/"), ("萩原寛之のプロフィール", "/profile/hiroyuki/")]))
sub("business/training/index.html", "RPG型チームビルディング研修 YOUR CARDS for TEAM｜算命学の企業研修｜Ringbell",
    "会社をひとつの冒険パーティーに見立て、一人ひとりに配られた4枚のカードで、自分と仲間の才能・役割・働き方の違いを発見する体験型研修。180分、10〜30名。違いを活かしたチームの攻略法を、明日からの行動に落とし込みます。",
    body, "biz", ld=[service("算命学の企業研修 YOUR CARDS for TEAM", "会社をひとつの冒険パーティーに見立て、自分と仲間の才能・役割・働き方の違いを発見する体験型のチームビルディング研修。", [("10名", 198000)])])


# =====================================================================
# 個人鑑定と企業鑑定のちがい /business/personal-or-business/ （contents.md 11）
# =====================================================================
body = head("Personal or Business", "個人鑑定と<wbr>企業鑑定、<br>どちらを<wbr>選べばいい？",
            "「ご自身の人生」についてのご相談は個人鑑定、「会社の判断」についてのご相談は企業鑑定です。経営者の方が、ご自身の生き方として仕事の話をされるのは個人鑑定の範囲です。会社としての決定や、社員・役員・取引先が関わるご相談は、企業鑑定でお受けします。",
            [BIZ, ("個人鑑定と企業鑑定のちがい", "/business/personal-or-business/")])
body += blk("4つの問いでわかる、個人鑑定と企業鑑定の見分け方", bpic("pob-split", "湯呑みと一輪挿し、名刺入れと手帳") + steps([
    ("誰のための判断ですか？", "ご自身の人生 → 個人鑑定／会社 → 企業鑑定"),
    ("ご自身以外の人が関わりますか？", "社員・役員・後継者・取引先が関わる → 企業鑑定"),
    ("事業はもう始まっていますか？", "「起業したい」段階まで → 個人鑑定／事業をしていて、その事業をどうするかのご相談 → 企業鑑定（個人事業主の方も同じ）"),
    ("会社のお金で支払いますか？", "法人として支払う、請求書が必要 → 企業鑑定")]))
body += blk("このご相談は個人鑑定？企業鑑定？よくある例", table(["ご相談", "区分"], [
    ("自分は起業に向いているか、起業したい", "個人鑑定"), ("個人事業主として、事業をこの先どうするか", "企業鑑定"), ("個人事業主で、初めて人を雇うか迷っている", "企業鑑定"),
    ("独立・転職するならいつがいいか", "個人鑑定（日付・時期はタイミング鑑定 90分〜）"), ("経営者として、自分の強みと弱みを知りたい", "個人鑑定"),
    ("会社の設立日・上場の時期を決めたい", "企業鑑定"), ("新規事業・大きな投資・組織変更の時期", "企業鑑定"), ("社員の配置・育成・面談の進め方", "企業鑑定"),
    ("役員・右腕・後継者との相性や役割分担", "企業鑑定"), ("社員同士・部署間の関係", "企業鑑定（研修も可）"),
    ("会社名・屋号を決めたい", '命名コンサル（<a href="/naming/company/">会社名・屋号の命名</a>）'), ("夫婦で経営していて、仕事上の2人の役割を見直したい", "企業鑑定")], narrow=True)
    + "<p>迷う場合も、まずはお申し込みください。鑑定の中で、どちらにあたるかをお伝えします。</p>")
body += blk("個人鑑定と企業鑑定の料金・申し込み方のちがい", table(["", "個人鑑定", "企業鑑定"], [
    ("最初の鑑定", "宿命鑑定 38,500円（3時間）／お試し鑑定 19,800円（60分）", "企業鑑定 99,000円（初回ヒアリング60分＋セッション120分）"),
    ("2回目以降", "30分 8,800円／60分 16,500円／LINE 1質問 5,500円〜", "30分 16,500円／60分 33,000円／LINE 1案件 11,000円／夫婦2人での経営相談 60分 55,000円"),
    ("日付・タイミング", "タイミング鑑定 90分 25,300円／120分 33,000円", "90分以上のセッションで対応（企業鑑定・顧問の中でも可）"),
    ("継続の相談", "―", "月額顧問 55,000円／110,000円／個別見積もり"),
    ("担当", "萩原江里", "萩原江里・萩原寛之（プランによる）"),
    ("ご依頼主・請求", "個人", "法人（請求書払い・NDAに対応）")]), wide=True)
body += blk("個人鑑定の途中で、会社の話になったら", "<p>個人と企業の境目は、ご相談を始める前には決めきれないこともあります。ご自身の生き方や働き方としてのお話であれば、そのまま個人鑑定の中でお受けします。お話を伺うなかで会社の判断にあたる内容が出てきたときは、その場で「これは企業鑑定のご相談ですね」とお伝えし、次回からは企業鑑定をご案内します。</p>")
body += blk("個人鑑定・企業鑑定の選び方 よくあるご質問", faq([
    ("個人鑑定を受けたことがあります。企業鑑定も初回から必要ですか？", "これまでの個人鑑定の内容をふまえて進められる場合もあります。まずはご相談ください。"),
    ("個人事業主です。どちらになりますか？", "ご相談の内容によります。「起業したい」「自分は事業に向いているか」という段階までは、個人鑑定でお受けします。すでに事業をしていて、事業をどうしていくか、誰かを採用するかといったご相談は、企業鑑定になります。"),
    ("企業鑑定を受けずに、30分やLINEの相談だけ頼めますか？", "単発のご相談は、基本的に企業鑑定を受けた会社が対象です。会社の状況と経営者の宿命を最初に把握しておくことで、短い時間でも的確にお答えできるためです。"),
    ("どちらか迷っています。", "LINEでご相談内容をお送りください。どちらが合うかをご案内します。")]))
body += blk("あわせて読む", links([("個人鑑定", "/personal/"), ("法人のご相談", "/business/"), ("経営者の経営相談", "/business/consulting/"), ("算命学で読む「攻めどき」と「守りどき」", "/timing/"), ("会社名・屋号の命名", "/naming/company/")]))
sub("business/personal-or-business/index.html", "個人鑑定と企業鑑定のちがい｜どちらを選べばいい？｜Ringbellの宿命鑑定",
    "自分の人生の相談は個人鑑定、会社の判断の相談は企業鑑定。起業・採用・上場・社員との関係など、よくあるご相談がどちらにあたるかを一覧で。料金と申し込み方のちがいも。",
    body, "biz")


# =====================================================================
# 地域ページ /area/yamanashi/ ・ /area/daikanyama/ （contents.md 1・2）
# =====================================================================
AREA_MENU = mcards([
    ("宿命鑑定", "38,500円・3時間・鑑定書付", "", "/personal/"),
    ("お試し鑑定", "19,800円・60分", "", "/personal/"),
    ("リピート鑑定", "30分 8,800円／60分 16,500円", "", "/personal/"),
    ("会社名・屋号の命名", "55,000円", "", "/naming/company/"),
    ("お子さまの名付け", "55,000円", "", "/naming/baby/"),
    ("経営・人事のご相談", "企業鑑定 99,000円〜", "", "/business/"),
    ("算命学スクール", "", "", "/school/"),
])

body = head("Area / Kofu", "山梨・甲府の算命学鑑定",
            "Ringbellは甲府市にサロンを構え、算命学と姓名判断にもとづく宿命鑑定を対面で行っています。占いを「当てもの」として扱わず、生年月日と名前から、その人が生まれ持った性質と巡ってくる時期を読み解きます。個人の鑑定に加えて、経営者の判断や人事、会社名・お子さまの名付けのご相談も受けています。県内の方はもちろん、東京から甲府まで足を運ぶ経営者や芸能関係のお客さまも多くいらっしゃいます。",
            [("甲府のサロン", "/area/yamanashi/")])
body += f'<div class="wrap wrap-text hero-photo fade">{pic("kofu-base", [640, 1200], 1200, 675, "甲府のサロンの外観", "photo", "(min-width: 760px) 680px, 100vw")}</div>'
body += blk("アクセス", '<div class="base" style="border:0;background:none"><dl>'
            '<div><dt>住所</dt><dd>〒400-0027<br>山梨県甲府市富士見1-3-22D</dd></div>'
            '<div><dt>アクセス</dt><dd>甲府駅から車で5分・徒歩20分ほど</dd></div>'
            '<div><dt>駐車場</dt><dd>あり</dd></div>'
            '<div><dt>営業日</dt><dd>定休日なし</dd></div></dl>'
            f'<div class="map-slot" data-map="山梨県甲府市富士見1-3-22" style="margin-top:var(--space-2)"><button class="map-btn" type="button">{icon("arrow")}地図を表示する（Googleマップ）</button></div></div>')
body += blk("甲府のサロンで受けられる鑑定メニュー", AREA_MENU + '<p class="note" style="margin-top:var(--space-2)">料金はすべて税込</p>', wide=True)
body += blk("県外・遠方の方へ", '<p>電話やZOOMでも鑑定可能です。</p>' + links([("代官山のサロン", "/area/daikanyama/")]))
body += blk("山梨・甲府で鑑定を受けたお客様の声", voices(["S", "M"]), wide=True)
body += blk("甲府での鑑定 よくあるご質問", faq([
    ("駐車場はありますか？", "あります。"),
    ("山梨県外からも来られますか？", "はい。東京から甲府のサロンまでお越しになる方もいます。経営者や芸能関係のお客さまも多くいらっしゃいます。対面が難しい場合は、電話やZoomでの鑑定もできます。"),
    ("1回の鑑定にどれくらい時間がかかりますか？", "宿命鑑定は本鑑定135分とアフターセッション45分で、合計3時間です。アフターセッションは本鑑定から2週間以内に行います。"),
    ("家族や会社のことも一緒に相談できますか？", "できます。人間関係・仕事・結婚・引越し・経営の判断まで、幅広くご相談いただけます。")]))
body += blk("あわせて読む", links([("個人鑑定", "/personal/"), ("会社名・屋号の命名", "/naming/company/"), ("赤ちゃんの名付け・命名相談", "/naming/baby/"), ("スクール", "/school/"), ("鑑定士", "/profile/")]))
sub("area/yamanashi/index.html", "山梨・甲府で算命学の宿命鑑定｜Ringbellの宿命鑑定",
    "甲府市のサロンで、算命学と姓名判断による宿命鑑定・命名・経営のご相談を対面で受けられます。宿命鑑定は鑑定書付きの3時間。山梨県内からのご予約はLINEで。",
    body, ld=[KOFU])

body = head("Area / Daikanyama", "代官山の算命学鑑定",
            "Ringbellは東京・代官山にもサロンを構え、算命学と姓名判断にもとづく宿命鑑定を対面で行っています。経営者や芸能関係のお客さまが多く、起業・採用・事業の節目の判断についてのご相談も多くいただいています。",
            [("代官山のサロン", "/area/daikanyama/")])
body += f'<div class="wrap wrap-text hero-photo fade">{pic("daikanyama-base", [640, 1200], 1200, 675, "代官山のサロンでの鑑定の様子", "photo", "(min-width: 760px) 680px, 100vw")}</div>'
body += blk("アクセス", '<div class="base" style="border:0;background:none"><dl>'
            '<div><dt>住所</dt><dd>東京都渋谷区<br><span class="small muted">詳しい場所はご予約時にお知らせします</span></dd></div>'
            '<div><dt>アクセス</dt><dd>代官山駅から徒歩6分<br>恵比寿駅から徒歩7分</dd></div>'
            '<div><dt>営業日</dt><dd>不定期（月に5日前後）</dd></div></dl></div>')
body += blk("代官山のサロンで受けられる鑑定メニュー", AREA_MENU + f'<p class="note" style="margin-top:var(--space-2)">料金はすべて税込</p>', wide=True)
body += blk("経営者・個人事業主の方へ", '<div class="tint" style="background:var(--color-business-tint)"><p>起業・採用・事業の節目の判断についてのご相談は、法人のご相談ページをご覧ください。</p>' + links([("法人のご相談", "/business/"), ("個人鑑定と企業鑑定のちがい", "/business/personal-or-business/")]) + "</div>")
body += blk("代官山で鑑定を受けたお客様の声", voices(["R"]))
body += blk("代官山での鑑定 よくあるご質問", faq([
    ("代官山のサロンは毎日開いていますか？", "営業日は不定期で、月に5日前後です。"),
    ("会社の相談を、個人の鑑定として受けてもいいですか？", '宿命鑑定の中で、経営や採用のご相談もしていただけます。会社としての判断や、社員の方が関わるご相談は、企業鑑定をご案内します（<a href="/business/personal-or-business/">個人鑑定と企業鑑定のちがい</a>）。'),
    ("人目が気になります。個室ですか？", "個室ですので、ご安心ください。"),
    ("オンラインでも受けられますか？", "はい。電話やZoomでの鑑定にも対応しています。")]))
body += blk("あわせて読む", links([("法人のご相談", "/business/"), ("会社名・屋号の命名", "/naming/company/"), ("個人鑑定", "/personal/"), ("甲府のサロン", "/area/yamanashi/"), ("鑑定士", "/profile/")]))
sub("area/daikanyama/index.html", "東京・代官山で算命学の宿命鑑定｜Ringbellの宿命鑑定",
    "東京・代官山のサロンで、算命学と姓名判断による宿命鑑定を対面で受けられます。経営者の判断、採用・人事、社名の命名のご相談も。ご予約はLINEで。",
    body, ld=[DAIKANYAMA])


# =====================================================================
# スクール /school/ （旧 school.html の原文）
# =====================================================================


def spic(name, alt):
    return (f'<picture><source type="image/avif" srcset="/img/school-{name}-600.avif">'
            f'<img src="/img/school-{name}-600.webp" width="600" height="411" alt="{alt}" loading="lazy" decoding="async"></picture>')


LINE_BTN = f'<a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener">講座についてLINEで相談する{icon("arrow")}</a>'
body = head("School", "算命学スクール<br>入門講座から<wbr>鑑定士養成まで",
            "生年月日から、その人が生まれ持った性質と巡ってくる時期を読み解く算命学。Ringbellのスクールでは、自分や身近な人を理解するための入門から、鑑定士を目指す講座まで、目的に合わせて段階的に学べます。</p>"
            '<ul class="badges"><li>基本オンライン受講</li><li>入門〜鑑定士養成の4段階</li><li>入門だけの受講もOK</li><li>グループ受講もできます</li></ul>'
            f'<p class="btns">{LINE_BTN}<a class="btn btn-secondary" href="#s3">講座と料金を見る</a>',
            [("スクール", "/school/")])
body += blk("算命学を、いまの言葉に翻訳する",
    "<p>算命学は、古代中国で生まれた、とても古い学問です。教科書に書かれているのは、昔の中国の表現です。</p>"
    "<p>たとえば「名誉を大切にする星」。名誉が何を指すかは、時代によって変わります。元の意味を変えずに、いまの私たちにとっては、どんな行動・どんな仕事・どんな関わり方にあたるのか。そこまで落とし込んで、はじめて宿命は使えるものになります。</p>"
    + f'<figure class="diagram">{art.translate()}<figcaption>教科書の言葉を、いまの行動の言葉へ</figcaption></figure>'
    + "<p>この<span class=\"mark\">「翻訳」が、Ringbellのいちばんの強み</span>です。算命学の知識に、人と向き合ってきた経験を重ねて、教科書を行動の言葉に変えていきます。</p>"
    + '<ul class="nums"><li><b>延べ約6万人</b><span>萩原江里が美容の現場で25年、深く向き合ってきたお客さま</span></li>'
      '<li><b>2,000人以上</b><span>萩原寛之が人事として行ってきた面接。組織やチームも実際につくってきました</span></li>'
      '<li><b>10年</b><span>紹介のみで続けてきた鑑定。芸能人や上場企業の経営者なども</span></li></ul>')
body += blk("実践で使える算命学へ。組み直したカリキュラム",
    "<p>算命学は範囲が膨大で、すべてを学び切るのは難しいと言われる学問です。Ringbellのスクールは、鑑定の実践に必要な部分を、重要なものから順に組み直しています。</p>"
    "<p>また、算命学は「覚える」ような勉強ではないと考えています。学習する上で大事なことは、とことん「考える」、そして「理解する」ことです。</p>"
    + bpic("school-classic", "古い和綴じの本と、新しいノートと万年筆")
    + '<div class="reach"><div class="r1"><p class="rh"><span>入門・初級・中級</span>ふだんの鑑定がひととおりできる</p><ul>'
    + "".join(f"<li>{x}</li>" for x in ["宿命の活かし方", "向いている環境・生き方・仕事・パートナー", "どんな時期に、どうしたらいいか", "家族の関係を良くする、接客に活かす", "人の違いや得意・不得意を知り、関わり方を整える"])
    + '</ul></div><div class="r2"><p class="rh"><span>鑑定士養成</span>より深いご相談に応えられる</p><ul>'
    + "".join(f"<li>{x}</li>" for x in ["時期をはっきり特定する", "何人もが関わる、複雑なご相談", "経営の判断"])
    + "</ul></div></div>")
CAMP_PICS = [('camp-nabe', 'ジビエやキノコの鍋', '季節の食べ物'), ('camp-stream', '川辺で植物や水を観察する受講生の後ろ姿', '山と川'), ('camp-kominka', '茅葺き屋根の古民家', '古民家'), ('camp-cook', '野外のテーブルで料理の準備', 'みんなで料理')]
body += blk("五感で陰陽五行を感じる、山梨合宿",
    "<p>Ringbellのスクールでは、受講生向けに、山梨での合宿をこれまで何度か開催してきました。今後も年1〜2回、春と秋の過ごしやすい季節に開催する予定です。</p>"
    "<p>陰陽五行は、机の上で覚えるだけでは、なかなか自分のものになりません。合宿では、山梨の自然の中で五感を使って陰陽五行を感じ、頭で理解するだけでなく、感覚として落とし込むことを大切にしています。</p>"
    + '<figure class="camp-hero">' + pic("camp-lake", [1200, 800], 1200, 675, "山梨の湖と山並み", "", "(min-width: 900px) 760px, 100vw") + '</figure>'
    + '<div class="camp-grid">' + "".join(f'<figure>{pic(n, [600, 400], 600, 450, a, "", "(min-width: 900px) 190px, 50vw")}<figcaption>{c}</figcaption></figure>' for n, a, c in CAMP_PICS) + '</div>'
    + "<h3>合宿でふれるもの</h3>" + checks(["山や川など、山梨の自然", "湧き水汲み", "自然栽培の農家さんでの体験", "温泉", "季節の食べ物（ジビエやキノコなど）"])
    + "<p>こだわってきたのは、学んだことを実践し、行動に移して、現実を変えていけるかどうか。受講生の方からも好評をいただいています。</p>"
    + '<div class="camp-ex"><p class="label" style="margin:0">開催例</p><h3 style="margin-top:6px">算命学スクール生特別合宿2023<br><small>～木火土金水を感じる旅@山梨～</small></h3>'
    + '<div class="camp-days"><div><p class="cd-h">1日目</p>' + steps(["甲府駅集合 9時", "本栖湖など富士五湖散策", "ごぼうカフェでランチ", "古民家で算命なんでも質問会", "椿の湯", "萩原家でディナー", "実践鑑定会"]) + '</div>'
    + '<div><p class="cd-h">2日目</p>' + steps(["湧き水汲み", "有機村・道の駅で買い物", "土鍋ランチ", "初級授業 2時間", "解散"]) + '</div></div>'
    + '<p class="small muted">内容は2023年開催時のものです。次回の内容は、LINEでお問い合わせください。</p></div>')
body += blk("家族・経営・接客・鑑定の仕事に。算命学を学んで活かせること", '<div class="uses">' + "".join(
    f'<div class="use">{spic(k, "")}<div class="use-b"><h3>{h}</h3><p class="use-s">{s}</p><p>{d}</p></div></div>' for k, h, s, d in [
        ("family", "家族・人間関係に", "身近な人をもっと理解する", "「どうしてそう考えるの？」と感じていた家族やパートナーの言動も、生まれ持った性質の違いとして見えてくると、受け止め方が変わります。"),
        ("mgmt", "経営・人材育成に", "人の違いを知り、活かす", "社員一人ひとりの持ち味と、力を発揮しやすい役割がわかると、配置や育成、上司と部下の組み合わせを考える手がかりになります。"),
        ("salon", "接客・顧客づくりに", "寄り添い方・伝え方がわかる", "喜ばれる言葉や心地よい距離感は、お客様によって違います。相手の性質を知ることで、その方に合った接し方を考えられるようになります。"),
        ("kantei", "鑑定の学びに", "鑑定の土台を深める", "これから鑑定を始めたい方はもちろん、他の占術を学んでいる方にとっても、宿命を読むという新しい視点が加わります。"),
    ]) + '</div>', wide=True)
body += blk("オンラインで学べる算命学講座｜受講のしかた", bpic("school-online", "自宅のテーブルに置かれたノートパソコンとノート、マグカップ", "narrow") + '<div class="feats">' + "".join(
    f'<div class="feat"><span class="fn">{n}</span><span class="fic">{icon(ic, "icon icon-24")}</span><h3>{h}</h3><p>{d}</p></div>' for n, ic, h, d in [
        ("01", "book", "目的に合わせて選べる", "入門・初級・中級・鑑定士養成の4段階。自分や家族を知りたい方は入門だけ、鑑定を仕事にしたい方は鑑定士養成まで、と学ぶ深さを選べます。"),
        ("02", "users", "グループでも学べる", "お一人でも、ご家族や会社の仲間と一緒でも受講できます。3名以上のグループ受講では、一人1時間のアフターフォローが付きます（入門・初級・中級）。"),
        ("03", "clock", "オンラインで、日程も相談できる", "講座は基本オンラインで行うので、ご自宅や職場から受講できます。日程は受講される方のご都合に合わせて決め、入門講座は1回ごとの分割払い（30,000円×5回）もできます。"),
    ]) + "</div>", wide=True)
body += blk("入門から鑑定士養成まで｜学びのステップと料金", course_steps()
            + '<p class="note">料金はすべて税込。①②③は3名以上のグループ受講していただいた方には一人1時間のアフターフォローをプレゼントします</p>', wide=True)
body += blk("算命学 入門講座｜基礎から学ぶ全5回", "<p>入門講座は算命学の基礎的な知識を学びます。一人ひとりの宿命というものの構成要素を楽しみながら習得していきます。</p>"
    + '<p class="catch">入門講座でわかること</p>' + checks([
    "東洋思想・自然思想の基礎", "宿命の構成と基本的な読み取り方", "自分の進むべき道・生きやすい生き方",
    "家族や恋人、周りの人の性格・才能・適職", "ビジネス相手の趣味嗜好", "理解できないあの人の言動の源", "人と人との違いを知り、人間関係が潤滑に"])
    + '<p class="catch" style="margin-top:var(--space-4)">入門講座で学ぶ内容</p>' + steps([
        ("算命学の歴史と自然思想", "人間は自然物である、という算命学の土台となる考え方"),
        ("陰陽五行説・十干・十二支", "自然界を5つの要素でとらえる、算命学の基本"),
        ("宿命の成り立ち", "生年月日の3つの干支からできている宿命と、陰占・陽占"),
        ("十大主星", "人間の本能を表す10の星と、人間関係・組織の中でそれぞれ気をつけること"),
        ("十二大従星", "人の一生の段階（胎児からあの世まで）になぞらえた12の星"),
        ("人体図をみて分析してみる", "身の回りの人の人体図をみて、普段の言動を読み解くワーク")])
    + '<div class="tl"><p class="tl-h">受講のイメージ（月2回のペースの場合）</p><ol>' + "".join(f"<li><b>{n}回目</b><span>2時間</span></li>" for n in range(1, 6)) + '</ol><p class="tl-f">約3カ月で修了</p></div>'
    + table(None, [("受講時間", "1回2時間×5回（合計10時間）<br><span class=\"note\">1回の時間や回数の組み方はご相談ください。</span>"),
                   ("受講料", "150,000円（税込）<br><span class=\"note\">1回ごとのお支払い（30,000円×5回）もできます。</span>"),
                   ("日程", "受講される方のご都合を伺いながら決めます。")], narrow=True))
body += blk("算命学講座の比較｜内容・時間・料金", table(["講座", "わかること・内容", "時間", "料金（税込）"], [
    (f"{'①②③④'[n]}　{c[0]}", c[1] + (f'<br><span class="note">{c[2]}</span>' if c[2] else ""), c[3], c[4].replace("（税込）", "")) for n, c in enumerate(COURSES)]), wide=True)
body += blk("算命学スクールの講師", '<div class="people">' + "".join(
    f'<article class="person">{pic(k, ws, w, h, "講師 " + n, "photo", "(min-width: 1024px) 200px, (min-width: 640px) 45vw, 100vw")}<div><p class="role">{role}</p><h3>{n}</h3><ul>{items}</ul><a class="link-arrow" href="/profile/{k}/">プロフィールを見る{icon("arrow")}</a></div></article>'
    for k, ws, w, h, n, role, items in [
        ("hiroyuki", [400], 400, 500, "萩原寛之", "講師", "<li>上場企業の人事部門で採用・労務・給与・制度構築。面接した人数は2,000名以上</li><li>介護施設・保育園の立ち上げ、人事担当役員として新卒採用の立ち上げ・組織開発</li><li>算命学 約10年／姓名判断 約6年</li>"),
        ("eri", [400, 800], 800, 1000, "萩原江里", "講師", "<li>1000人以上の鑑定を経て、鑑定体系を創り上げる</li><li>芸能人や上場企業の経営者などの鑑定を、紹介のみで10年</li><li>算命学・姓名判断・数秘を元に理論的に鑑定</li>"),
    ]) + "</div>", wide=True)
body += blk("こんな方が算命学を学んでいます", '<div class="whos">' + "".join(f'<div class="who"><span class="wn">{i + 1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
    ("経営者／人事担当者／組織開発／コンサルタント", "一人ひとりの性格・才能・エネルギーの違いを理解することで、<br>「なぜこの人はこう動くのか」<br>「どんな役割なら力を発揮しやすいのか」<br>「上司と部下のすれ違いはどこから生まれるのか」<br>を整理できるようになります。<br>採用、配置、人材育成、チームづくり、面談などにも活用できます。"),
    ("エステ／美容院／接客業の経営者・幹部", "同じ言葉でも、嬉しい人と響かない人がいます。<br>お客様の特性を理解することで、<br>「この方には、どう寄り添えばいいのか」<br>「どんな説明なら納得してもらいやすいのか」<br>「どんな距離感を心地よく感じるのか」<br>を見るヒントになります。<br>商品を売るためというより、お客様を理解し、長い関係をつくるための人間理解として活用します。"),
    ("夫婦、子ども、家族、友人など身近な人をもっと理解したい方", "「なんでそんな考え方するの？」<br>と思っていたことが、<br>性格が悪いのではなく、自分とは違うだけだった<br>と分かることがあります。<br>自分、パートナー、子ども、家族などを見ながら、楽しんで東洋占星術を学びます。"),
    ("これから鑑定を始めたい方／すでに鑑定をしている方", "算命学を使って人を見られるようになりたい。<br>あるいは、タロット・数秘・姓名判断・西洋占星術・カウンセリングなど、すでに持っている技術に「宿命を見る視点」を加えたい方に。<br>鑑定士養成コースをご用意しています。"),
])) + "</div>", wide=True)
body += blk("算命学講座の受講までの流れ", '<ol class="flow">' + "".join(f'<li><span class="fs">STEP {i + 1}</span><h3>{h}</h3><p>{d}</p></li>' for i, (h, d) in enumerate([
    ("LINEでご相談", "学びたい目的や、気になっている講座をお送りください。「どこまで学べばいいか」というご相談からでも大丈夫です。"),
    ("講座と日程を決める", "目的に合う講座と、受講のペース・日程を一緒に決めます。"),
    ("受講スタート", "決めた日程で講座を始めます。"),
])) + "</ol>", wide=True)
body += blk("算命学スクール よくあるご質問", faq([
    ("入門講座だけ受けることはできますか？", "はい、できます。入門で区切っても、続けて初級・中級へ進んでも大丈夫です。"),
    ("算命学の知識がなくても受講できますか？", "はい。入門講座では、算命学がどんな法則と理論で人を読み解くのかを基礎から学びます。"),
    ("すでに他の占術を学んでいますが、受講できますか？", "はい。今お持ちの技術に、宿命を読むという視点を加えたい方にも向いています。鑑定士養成コースもご用意しています。"),
    ("家族や会社の仲間と一緒に受講できますか？", "はい、グループ受講もできます。入門・初級・中級を3名以上のグループで受講された場合は、一人1時間のアフターフォローが付きます。"),
    ("受講料は分割で払えますか？", "入門講座は、1回ごとのお支払い（30,000円×5回）もできます。"),
    ("受講はオンラインですか？", "はい、講座は基本オンラインで行います。"),
    ("日程はどのように決めますか？", "受講される方のご都合を伺いながら決めます。"),
]))
body += blk("講座のご相談", bpic("school-sprout", "窓辺に置かれた鉢植えの若木") + '<div class="cta-box"><p class="catch" style="margin-top:0">「どこまで学べばいいかわからない」<br>「仕事に活かすなら、どの講座がいい？」</p><p>そんな段階からでも、LINEでお気軽にご相談ください。</p>' + f"<p>{LINE_BTN}</p></div>")
body += blk("あわせて読む", links([("算命学とは", "/sanmeigaku/"), ("経営者・社長の方へ", "/business/"), ("人事×算命学", "/business/hr/"), ("鑑定士", "/profile/")]))
sub("school/index.html", "算命学スクール・講座｜入門から鑑定士養成まで｜Ringbell",
    "算命学を学ぶならRingbellのスクール。生まれ持った性質の違いを知り、家族・仕事・接客に活かす入門講座から、鑑定士養成まで4段階。基本オンライン受講で、グループ受講・分割払いのご相談も。",
    body, "per", extra_css=CSS_SCHOOL, ld=[service("算命学スクール", "家族や会社の仲間、ご自身のビジネスに活かせる算命学の講座（入門・初級・中級・鑑定士養成）。")])


# =====================================================================
# 算命学を知る /learn/ （読みものの一覧）
# =====================================================================
body = head("Learn", "算命学を知る", "算命学の考え方や、暮らし・経営での使い方をまとめた読みものです。", [("算命学を知る", "/learn/")])
body += blk("", learn_cards())
body += blk("", '<p>萩原寛之のコラムは、noteでも読めます。</p>' + links([("note のコラム一覧", "https://note.com/hagi0210")]))
sub("learn/index.html", "算命学を知る｜算命学とは・経営・タイミング・姓名判断の読みもの｜Ringbell",
    "算命学とは何か、なぜ経営者は算命学を取り入れるのか、攻めどき・守りどきと天中殺、姓名判断の考え方など、算命学スクール・鑑定のRingbellがまとめた読みものの一覧です。",
    body, "", ld=[{"@type": "CollectionPage", "name": "算命学を知る", "url": SITE + "/learn/"}])


# =====================================================================
# 算命学とは /sanmeigaku/ （セッション共通事前資料・入門講座資料の原文）
# =====================================================================
def dg(svg_, cap):
    return f'<figure class="diagram">{svg_}<figcaption>{cap}</figcaption></figure>'


body = head("About Sanmeigaku", "算命学とは？<br>自然思想から<wbr>生まれた<wbr>運命学",
            "算命学は、中国に発祥した干支暦をもとに、人の運命を占う中国占星術、陰陽五行を土台とした運命学であり、伝統を継承しながら日本で学問として大成されました。四柱推命や動物占いの大元になるものです。",
            [("算命学を知る", "/learn/"), ("算命学とは", "/sanmeigaku/")])
body += blk("算命学の歴史｜春秋戦国時代に始まった学問", bpic("sm-bamboo", "古い机の上に広げられた竹の巻物と筆、硯") + "<p>キングダムの少し前の時代、春秋戦国時代に始まるとされています。陰陽五行思想および、運命予測の技術がまとまってきて生まれました。</p>"
            "<p>中国大陸を統一した秦の始皇帝が算命学を秦王朝内部だけの秘伝とし、宮廷の外には一切出しませんでした。その後も王朝お抱えの占い師達によってのみ命脈を保たれる、一子相伝の運命学となりました。</p>")
body += blk("努力はなぜ報われない？——算命学の出発点", bpic("sm-stream", "澄んだ小川の流れに乗る一枚の紅葉") + '<p class="catch" style="margin-top:0">「こうすれば上手くいくはずだ」</p>'
            "<p>そう思ってやったことでも、必ずしもうまくいくとは限らない。</p>"
            "<p>よくあるビジネスセミナーに大金をはたいても必ずしもうまくいくわけではないし、すごいお金持ちの人と結婚したからといって絶対に幸せになる…とは限らない。</p>"
            "<p>自分では健康に気を付けていても、病気になってしまうこともあるし、特に健康に気を付けていなくても、病気にならない人もいる。</p>")
body += blk("「目には見えない何か」を探し、自然思想にいきついた", bpic("sm-forest", "朝霧の森に差し込む光") + "<p>「自分の意志ではどうすることもできない何かがあるのではないか」<br>「目には見えないけれども、明暗を分ける何かがあるはずだ」<br>という考えに至った。</p>"
            "<p>そんなものがあるとしたら、どのように決まるのだろう？と考えていったところ、『自然思想』に行き着いた。</p>"
            "<p>この自然思想は、算命学の最も基本となる考え方。これはひと言で言えば、<span class=\"mark\">「人間は自然物である」</span>という考え方です。</p>"
            "<h3>人間が自然物って？</h3>"
            "<p>私たち人間は、自然によって生かされている存在。太陽の光が大地を温め、植物を育てる。雨が降り、川となって流れ、あらゆる生命を潤す。植物は太陽のエネルギーを蓄え、動物はその命をいただきながら生きている。</p>"
            "<p>私たちの身体も、水や酸素、大地のミネラル、植物や動物から得た栄養によってつくられている。つまり、人間は自然の外側にいるのではなく、この大きな循環の中に生まれ、生かされている自然物。</p>"
            "<p>そして自然界には、大樹にも草花にも、山にも川にも、それぞれ異なる性質と役割がある。人間もまた同じように、一人ひとり異なる性質を持ち、それぞれの役割を果たしながら、互いに支え合って生きている。</p>"
            "<p>人間も自然の一部であり、自然の中で自分の役割を持って生きる存在である。これが、算命学の根底にある自然観です。</p>")
body += blk("自然法則から、人間の運勢法則へ", "<p>「一日に昼と夜があるが、なぜかみんな昼活動して夜休むという生活パターンだ」そして一年間の生活も、「春夏秋冬と季節が変わるごとに生活パターンを変えなければいけない」ということは、</p>"
            "<p>「もしかしたら、この自然の法則は、人間の結婚や仕事、あるいは財産や健康などにも影響しているのではないだろうか？」そんなふうに考えていった。</p>"
            "<p>季節が廻ると、自然界ではその時期にあった花が咲く。例えば桜であれば、春に花が咲く。桜は、夏と秋と冬には花が咲かない、と最初から決まっている。人間も自然物である以上、似たようなことが人生にあるかもしれない。ある人は、若いうちに花が咲き、逆にある人は晩年になると花が咲く。</p>"
            '<p class="catch">「自然の法則が解明できれば、我々の運勢がわかるはずだ」</p><p>そう考えて出来上がったのが算命学です。</p>'
            + sho_fig("shunka", "春有百花秋有月", "はるにひゃっかあり<br>あきにつきあり", "春には百花が、秋には月がある。<br>どの季節にも、その時ならではの良さがある。<br>『無門関』の句です。", "mid"))
body += blk("うまくいく・いかない理由がわかるのが算命学", "<p>自然の法則と人間の人生を研究していった結果、算命学という学問ができ上がった。だから算命学においては、「何でこの人がこういう運勢なのか」という理由がある。</p>"
            + checks(["何で今年は、こういう運勢なのか", "何でこの人は、財運が強いのか", "何でこの人は、健康運が良くないのか", "何でこの人は、親縁が薄いのか", "何でこの人は、結婚運が良くないのか"])
            + "<p style=\"margin-top:var(--space-2)\">このようなことに対する理由があります。</p>")
body += blk("算命学の目的——必要とされない人は、生まれてこない", bpic("sm-flowers", "さまざまな野の花が咲く野原") + "<p>「自然が人間を必要とした」つまり、「必要とされない人は、生まれてこない」というのが算命学の根本にある大事な考え方。この世に生まれてくるときに、自分の意志で生まれてくる人は一人もいない。これは自然の意志で生まれてきたのだろうと考えた。</p>"
            "<p>必要とされたから生まれてくるとしたら、これは言い換えれば、「どんな人にも『役目』がある」と言える。</p>"
            '<div class="cta-box" style="margin:var(--space-3) 0"><p class="catch" style="margin-top:0">算命学の真の目的は、『自分の役目を知ること』</p><p>自分が何のために生まれてきたのか。どんな役目を与えられているのか。それを見つけるのが、算命学の真の目的です。</p></div>'
            "<h3>役目の考え方</h3>"
            "<p>熱帯でしか育たない植物を寒い地方に植えるとどうなるだろう？その植物は寒いのは苦手。でも無理して成長しようとすれば、力尽きて途中で枯れてしまうはず。北海道のじゃがいもは、北海道という寒い土地、その風土で立派に育つ。</p>"
            "<p>サボテンは、雨がほとんど降らないような厳しい環境の方がよく育つ。自然にとって、雨がほとんど降らないような土地でも、立派に育つ植物が必要だった。サボテンにとっては「雨が降らないような厳しい土地で生きていくことが役目を果たすことになる」と言える。</p>"
            "<p>人も同じです。生まれつきおとなしく、人としゃべるのが苦手な人が、会社に入ったら営業に回されるかもしれない。まず自分に与えられた役目が、どんな役目なのか分からないと、次の正しい答えが出せません。</p>")
body += blk("運勢を良くする方程式「（宿命＋環境）×生き方＝運勢」", dg(art.equation(), "（宿命＋環境）×生き方＝運勢")
            + "<p>宿命・環境は、変えられないもの。生き方は、変えられるもの。</p><p>自分が何者で何の為に生かされているのかを知り、それを体現していく事が、真の運勢を活かす事と言えます。</p>")
body += blk("算命学は「中庸」を目指す", bpic("sm-stones", "バランスよく積み上げられた石") + "<p><b>中庸：</b>極端に偏らず、また過不足なく調和がとれていること。</p>"
            "<p>何かを極端に良くする・伸ばすということを求め、そのアドバイスを求める方がいらっしゃいますが、それは何かの運を縮めるということが同時に行われることになります。</p>"
            "<p>良い時期もあれば苦しい時期もあります。それが本来の自分にとって自然な状態なのかどうかを知り、大きなトラブルを避けるために算命学が役に立つと考えています。</p>")
body += blk("運勢は一人では完結しない——立体的な算命学", '<p class="catch" style="margin-top:0">運勢は一人では完結しない</p>' + dg(art.family(), "自分の運勢は、身近な人と影響し合っています")
            + "<p>宿命の中には親や子供・配偶者のことも書かれています。ということは、親子間や夫婦間は非常に強く影響し合っています。</p>"
            "<p>結婚や出産によってガラリと人生が変わる（結婚した途端に仕事が絶好調または絶不調など）。結婚した瞬間や子供ができた瞬間に運勢が好転したり、逆に落下したりする場合があるのは、そのためです。夫婦で運勢の交換ができる、とも考えます。</p>"
            "<h3>周りの運勢も重要</h3><p>算命学は、気の学問です。世の中の状態（気の流れ）を知り、それに合った生き方をして運勢を味方にすることができます。</p>"
            + '<ul class="badges" style="margin-top:var(--space-1)"><li>働く会社の気</li><li>住む地域の気</li><li>住む国の気</li><li>一年の気</li></ul>')
body += blk("陰陽五行説と算命学の成り立ち", "<p>算命学は、思想学（自然思想）と運勢学からなります。運勢学には、運勢判断を行う<b>陰占</b>と、性格判断を行う<b>陽占</b>があります。</p>"
            + dg(art.gogyo(), "自然界は木・火・土・金・水の5つの要素で成り立っている、と定義した")
            + "<p>生年月日の年・月・日の3つの干支から、その人の宿命を読み解いていきます。</p>")
body += blk("算命学が考える、一番幸せな生き方", bpic("sm-rice", "夕暮れの田んぼで頭を垂れる稲穂") + "<p>どんな人でも、自分に与えられた役目をきちんと果たしていく生き方こそが、一番幸せになれるし、一番満足した人生を送れることになると算命学では考えている。</p>"
            '<p class="catch">「与えられた宿命を果たしていく」→ 1番幸せな生き方</p>')
body += blk("算命学を学ぶ・鑑定を受ける", '<div class="cols2">'
            + f'<a class="mc" href="/school/"><h3>算命学を学ぶ</h3><p>入門から鑑定士養成まで。基本オンラインで、自分や身近な人を読み解く力を身につけます。</p><span class="more">算命学スクール・講座{icon("arrow")}</span></a>'
            + f'<a class="mc" href="/personal/"><h3>鑑定を受ける</h3><p>ご自身の宿命と天命、人生のキーとなる時期を、鑑定書付きで読み解きます。</p><span class="more">個人鑑定{icon("arrow")}</span></a></div>', wide=True)
sub("sanmeigaku/index.html", "算命学とは？わかりやすく｜歴史・自然思想・目的と運勢を良くする方程式｜Ringbell",
    "算命学とは何か。中国の春秋戦国時代に始まり、日本で学問として大成された運命学。「人間は自然物である」という自然思想、算命学の目的、運勢の方程式、陰陽五行までを、算命学スクール・鑑定のRingbellが解説します。",
    body, "", ld=[{"@type": "Article", "headline": "算命学とは", "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": SITE + "/sanmeigaku/"}])


# =====================================================================
# オーダーメイド手帳 /techo/ （旧 techo.html の原文）
# =====================================================================
body = head("Order-made Planner", "2027版<br>オーダーメイド手帳作り",
            "あなたの来年の運勢<br>月々のテーマ<br>勝負をかける時期<br>体調を崩しやすいとき<br>天中殺と処方箋<br>結婚の運気、出会いの運気<br>引っ越しのタイミング<br>転職・起業にベストな時期<br>その他変化のありそうな時期<br>などなどあなた独自のタイミングを考察します！",
            [("オーダーメイド手帳", "/techo/")])
body += blk("来年をなんとなく始めない", "<p>2027年は、あなたにとってどんな一年になるのでしょうか？</p><p>新しいことに挑戦する年？<br>じっくり力を蓄える年？<br>それとも、大きな転機を迎える年？</p><p>算命学では、一人ひとりに異なる運勢の流れがあると考えます。</p><p>その流れを知り、上手に活かしていくために、2027年の運勢をじっくり読み解きながら、<br>世界にひとつだけの「あなた専用の年間計画」を一緒につくっていきましょう🗓️</p>"
            + f'<figure class="diagram">{art.flow_cycle()}<figcaption>月々のテーマや、勝負をかける時期を考察します</figcaption></figure>'
            + sho_fig("nichinichi", "日日是好日", "にちにちこれこうじつ", "良い日も、そうでない日も、<br>かけがえのない一日。", "tall"))
body += blk("2027年版 手帳作りセッション", "<p class=\"catch\" style=\"margin-top:0\">心地よく生きる、私の設計図</p>" + '<div class="cols3">' + "".join(f'<div class="mc">{t}<p class="price">{p}</p><p>{d}</p></div>' for t, p, d in [
    ("<h3>① 手帳作りセッション<br>RIGHT</h3><p>来年の流れをシンプルに知りたい方に</p>", "60分22,000円 (税込)", "2027年の全体の流れ<br>あなたにとってのテーマ<br>手帳の使い方アドバイス"),
    ("<p class=\"label\">1番人気</p><h3>② 手帳作りセッション<br>BASIC</h3><p>来年の流れと、ご自身の宿命をしっかり照らし合わせたい方に</p>", "90分30,800円 (税込)", "2027年の全体の流れ<br>あなたの宿命との照らし合わせ<br>運気の波を活かす過ごし方<br>手帳への落とし込み・使い方アドバイス"),
    ("<h3>③ 手帳作りセッション＆天冲殺対策</h3><p>天冲殺の時期や天冲殺が近い方にしっかり備えたい方に</p>", "120分38,500円 (税込)", "2027年の全体の流れ<br>あなたの宿命との照らし合わせ<br>天冲殺の時期と過ごし方・対策<br>手帳への落とし込み・使い方アドバイス"),
]) + '</div><div class="tint" style="margin-top:var(--space-3)"><p><b>ご家族の分の手帳作成も承ります</b><br>ご家族それぞれの来年の流れを知ることで、<br>家族全体の計画が立てやすくなります。<br>1名追加　22,000円 (税込)</p></div>', wide=True)
body += blk("鑑定場所について", steps([
    ("Zoom鑑定｜最もご予約が取りやすい", "日程の調整もしやすいため、お忙しい方には特におすすめです。"),
    ("山梨対面鑑定｜一番おすすめ！", "新宿から約90分。<br>紅葉が美しい季節、少し足を延ばして山梨へいらっしゃいませんか？🍁<br>美しい山々の景色や温泉に癒されながら、日常から少し離れて、ゆっくり来年の自分に想いを馳せる。<br>そんな贅沢な一日を過ごしていただけたら嬉しいです♨️"),
    ("東京対面鑑定｜約10枠限定", "東京での対面鑑定もご用意しておりますが、今回は10枠程度のご案内となります。<br>ご希望の方は、なるべくお早めにご連絡くださいませ。")]))
body += blk("お客様の声", voices(["M"]))
body += blk("あわせて読む", links([("算命学で読む「攻めどき」と「守りどき」", "/timing/"), ("個人鑑定", "/personal/")]))
sub("techo/index.html", "2027版 オーダーメイド手帳作り｜Ringbellの宿命鑑定",
    "算命学で2027年の運勢を読み解き、月々のテーマや勝負の時期、天中殺と処方箋まで、あなた専用の年間計画をつくる手帳作りセッション。60分22,000円から。",
    body, "per")


# =====================================================================
# 鑑定士一覧 /profile/ ・ お問い合わせ /contact/ ・ 404
# =====================================================================
people = body_c_lower[body_c_lower.index('<div class="people">'):body_c_lower.index('<section class="section fade" id="access"')]
people = people[:people.rindex("</div>\n  </div>\n</section>")]
body = head("Profile", "鑑定士", "個人の宿命鑑定は萩原江里が担当し、法人のご相談には2人で入ります。", [("鑑定士", "/profile/")])
body += f'<section class="blk fade"><div class="wrap">{people}</div></section>'
sub("profile/index.html", "鑑定士｜Ringbellの宿命鑑定", "Ringbellの宿命鑑定の鑑定士、萩原江里と萩原寛之のプロフィール。", body)

body = head("Contact", "お問い合わせ", "ご予約・お問い合わせ<br>希望の鑑定種類や日程についてLINEでご連絡ください", [("お問い合わせ", "/contact/")])
body += blk("鑑定の流れ（宿命鑑定の場合）", steps([
    "LINEで希望の鑑定種類を送る", "「対面鑑定」か「オンライン鑑定」を選択し日時を調整する（普段は山梨県甲府市または東京での鑑定が可能です）",
    "事前決済（銀行振込）", "生年月日など必要情報を送信", "メインセッション135分鑑定書を受け取る", "アフターフォローセッション45分"])
    + "<p style=\"margin-top:var(--space-2)\">鑑定の種類によって多少流れが変わります。<br>詳細はLINEにてお問い合わせください。</p>")
sub("contact/index.html", "お問い合わせ・ご予約｜Ringbellの宿命鑑定", "Ringbellの宿命鑑定へのご予約・お問い合わせはLINEで。希望の鑑定種類や日程をお送りください。", body)

body = head("404", "ページが見つかりません", "お探しのページは移動したか、削除された可能性があります。")
body += blk("", links([("TOPへ戻る", "/"), ("個人鑑定", "/personal/"), ("法人のご相談", "/business/")]))
sub("404.html", "ページが見つかりません｜Ringbellの宿命鑑定", "", body)


# =====================================================================
# sitemap.xml / robots.txt
# =====================================================================
def _prio(u):
    path = u[len(SITE):]
    if path == "/":
        return "1.0"
    if path in ("/legal/", "/contact/"):
        return "0.3"
    return "0.8" if path.count("/") <= 2 else "0.6"


(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{u}</loc><priority>{_prio(u)}</priority></url>\n" for u in sorted(set(SITEMAP), key=lambda x: (x != SITE + "/", x)))
    + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
print("wrote sitemap.xml, robots.txt", len(set(SITEMAP)), "urls")
