#!/usr/bin/env python3
"""TOPページ上部50%の3案を生成する（比較用ドラフト）。

出力: top-a.html / top-b.html / top-c.html（_base.css をインライン化した単体HTML）
"""
import pathlib

HERE = pathlib.Path(__file__).parent
BASE_CSS = (HERE / "_base.css").read_text(encoding="utf-8")
LINE_URL = "https://lin.ee/f2gzRdeJ"

# Lucide icons (stroke 1.5)
I = {
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "menu": '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "briefcase": '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "pen": '<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>',
    "book": '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "baby": '<path d="M9 12h.01"/><path d="M15 12h.01"/><path d="M10 16c.5.3 1.2.5 2 .5s1.5-.2 2-.5"/><path d="M19 6.3a9 9 0 0 1 1.8 3.9 2 2 0 0 1 0 3.6 9 9 0 0 1-17.6 0 2 2 0 0 1 0-3.6A9 9 0 0 1 12 3c2 0 3.5 1.1 3.5 2.5s-.9 2.5-2 2.5c-.8 0-1.5-.4-1.5-1"/>',
}


def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


def pic(name, widths, w, h, alt, cls="", sizes="100vw", fv=False):
    """<picture> AVIF + WebP（design.md 6章）"""
    av = ", ".join(f"img/{name}-{x}.avif {x}w" for x in widths)
    wb = ", ".join(f"img/{name}-{x}.webp {x}w" for x in widths)
    load = 'fetchpriority="high"' if fv else 'loading="lazy" decoding="async"'
    return (f'<picture class="{cls}"><source type="image/avif" srcset="{av}" sizes="{sizes}">'
            f'<img src="img/{name}-{widths[0]}.webp" srcset="{wb}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}></picture>')


def header():
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="/">Ringbellの宿命鑑定<small>算命学・姓名判断</small></a>
    <button class="menu-btn" aria-label="メニューを開く" aria-expanded="false" aria-controls="gnav">{icon("menu", "icon icon-24")}</button>
    <nav class="gnav" id="gnav" aria-label="メインメニュー">
      <ul>
        <li><a href="/business/">法人のご相談</a></li>
        <li><a href="/personal/">個人鑑定</a></li>
        <li><a href="/naming/company/">命名</a></li>
        <li><a href="/school/">スクール</a></li>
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


def page(file, badge, title, desc, css, body, after="", head_extra=""):
    html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500&display=swap" rel="stylesheet">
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
    (HERE / file).write_text(html, encoding="utf-8")


CALLIGRAPHY = '<div class="ph sho" role="img" aria-label="自筆の書（仮置き）">【自筆の書<br>SVG】</div>'

# =====================================================================
# 案A：デザイン優先・シンプル
# =====================================================================
css_a = """
.fv { min-height: auto; padding: var(--space-5) 0 var(--space-6); }
.fv-grid { display: grid; grid-template-columns: auto 1fr; gap: var(--space-4); align-items: start; }
.fv-catch { writing-mode: vertical-rl; font-size: 2rem; line-height: 1.6; letter-spacing: 0.18em; white-space: nowrap; }
.fv-side { display: flex; flex-direction: column; justify-content: space-between; gap: var(--space-4); min-height: 100%; }
.sho { width: 100%; max-width: 260px; aspect-ratio: 1 / 1.15; }
.fv-grid > .sho { width: 100%; max-width: 200px; justify-self: end; }
.fv-side { grid-column: 1 / -1; }
.fv-lead { font-size: 0.9375rem; color: var(--color-text-muted); margin-bottom: var(--space-3); }
@media (min-width: 1024px) {
  .fv { min-height: min(88vh, 760px); display: flex; align-items: center; padding: var(--space-5) 0; }
  .fv-grid { grid-template-columns: 1fr auto 1fr; gap: var(--space-6); align-items: center; width: 100%; }
  .fv-catch { font-size: 2.75rem; justify-self: center; }
  .fv-grid > .sho { width: 300px; max-width: none; justify-self: center; }
  .fv-side { grid-column: auto; }
  .fv-side { justify-content: flex-end; }
}

.promise { text-align: left; }
.photo-band { padding-bottom: var(--space-2); }
.pb-photo { width: 100%; aspect-ratio: 16 / 9; border-left: 0; border-right: 0; }
@media (min-width: 1024px) { .pb-photo { aspect-ratio: 21 / 8; } }
.pb-cap { display: flex; justify-content: space-between; gap: var(--space-2); padding-top: var(--space-2); }
.promise .big { font-family: var(--font-heading); font-weight: 500; font-size: 1.75rem; line-height: 1.6; letter-spacing: 0.08em; margin-bottom: var(--space-3); max-width: none; }
@media (min-width: 640px) { .promise .big { font-size: 2.25rem; } }

.sec-head { display: flex; align-items: baseline; justify-content: space-between; gap: var(--space-2); margin-bottom: var(--space-4); }
.entry { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--color-text); }
.entry li { border-bottom: 1px solid var(--color-border); }
.entry a { display: grid; grid-template-columns: 2.5rem 1fr auto; gap: var(--space-2); align-items: center; padding: var(--space-3) 0; text-decoration: none; min-height: 44px; }
.entry .no { font-family: var(--font-heading); color: var(--color-text-muted); font-size: 0.9375rem; }
.entry h3 { margin-bottom: 2px; }
.entry .sub { font-size: 0.875rem; color: var(--color-text-muted); }
.entry .icon { transition: transform .2s; }
.entry a:hover .icon { transform: translateX(4px); }
.entry a:hover h3 { text-decoration: underline; text-underline-offset: 6px; text-decoration-thickness: 1px; }
@media (min-width: 1024px) {
  .entry a { grid-template-columns: 4rem 16rem 1fr auto; padding: var(--space-4) 0; }
  .entry h3 { margin: 0; }
}

.about-grid { display: grid; gap: var(--space-5); }
.about-lines { font-family: var(--font-heading); font-weight: 500; font-size: 1.25rem; line-height: 2.2; letter-spacing: 0.08em; list-style: none; padding: 0; margin: 0 0 var(--space-3); }
.diagram { width: 100%; max-width: 420px; color: var(--color-text); }
.diagram text { font-family: var(--font-heading); font-size: 15px; letter-spacing: .1em; fill: currentColor; }
@media (min-width: 1024px) { .about-grid { grid-template-columns: 1fr 1fr; align-items: center; gap: var(--space-6); } .diagram { justify-self: end; } }
"""

body_a = f"""
<section class="fv">
  <div class="wrap fv-grid">
    <h1 class="fv-catch">未来は、<br>理解から始まる。</h1>
    {CALLIGRAPHY}
    <div class="fv-side">
      <div>
        <p class="fv-lead">算命学と姓名判断で、<br>生まれ持った性質と、巡ってくる時期を読み解く。</p>
        <a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener" data-fv-cta>相談・予約 {icon("arrow")}</a>
      </div>
      <p class="label">山梨・甲府／東京・代官山</p>
    </div>
  </div>
</section>

<hr class="rule">

<section class="section promise fade">
  <div class="wrap wrap-text">
    <p class="label">Ringbellの約束</p>
    <p class="big">占いを、<br>当てものにしない。</p>
    <p class="muted">生年月日と名前から、人と時期を読み解き、<br>判断の材料としてお渡しします。</p>
  </div>
</section>


<section class="photo-band fade">
  <div class="ph pb-photo">【写真：鑑定ルーム（甲府）・自然光】</div>
  <div class="wrap pb-cap"><p class="label">山梨・甲府のサロン</p><p class="small muted">【写真に添える一文】</p></div>
</section>
<section class="section fade" >
  <div class="wrap">
    <div class="sec-head"><h2>ご相談の入口</h2><span class="label">For you</span></div>
    <ul class="entry">
      <li><a href="/business/"><span class="no">01</span><h3>法人のご相談</h3><span class="sub">経営・人事・企業研修</span>{icon("arrow")}</a></li>
      <li><a href="/personal/"><span class="no">02</span><h3>個人鑑定</h3><span class="sub">宿命鑑定・お試し鑑定・リピート鑑定</span>{icon("arrow")}</a></li>
      <li><a href="/naming/company/"><span class="no">03</span><h3>命名</h3><span class="sub">会社名・屋号／お子さまの名付け</span>{icon("arrow")}</a></li>
      <li><a href="/school/"><span class="no">04</span><h3>スクール</h3><span class="sub">算命学を学ぶ</span>{icon("arrow")}</a></li>
    </ul>
  </div>
</section>

<section class="section fade" style="padding-top:0">
  <div class="wrap about-grid">
    <div>
      <p class="label">About</p>
      <h2 style="margin:8px 0 var(--space-4)">算命学とは</h2>
      <ul class="about-lines">
        <li>生まれ持った、性質を知る。</li>
        <li>巡ってくる、時期を知る。</li>
        <li>人との、組み合わせを知る。</li>
      </ul>
      <a class="btn btn-secondary" href="/timing/">時期の読み方を見る</a>
    </div>
    <svg class="diagram" viewBox="0 0 420 300" role="img" aria-labelledby="dg-a">
      <title id="dg-a">性質・時期・関係の3つの重なり</title>
      <g fill="none" stroke="currentColor" stroke-width="1">
        <circle cx="160" cy="120" r="88"/><circle cx="260" cy="120" r="88"/><circle cx="210" cy="200" r="88"/>
      </g>
      <text x="118" y="104">性質</text><text x="264" y="104">時期</text><text x="190" y="238">関係</text>
    </svg>
  </div>
</section>
"""
page("top-a.html", "案A：デザイン優先", "Ringbellの宿命鑑定｜案A", "算命学と姓名判断で、生まれ持った性質と巡ってくる時期を読み解く。", css_a, body_a)

# =====================================================================
# 案B：情報に忠実
# =====================================================================
css_b = """
.fv { padding: var(--space-4) 0 var(--space-5); }
.fv-grid { display: grid; gap: var(--space-4); }
.fv-top { display: flex; gap: var(--space-3); align-items: flex-start; }
.fv-catch { writing-mode: vertical-rl; font-size: 1.875rem; line-height: 1.6; letter-spacing: 0.14em; white-space: nowrap; flex: none; }
.sho { flex: 1; aspect-ratio: 3 / 4; max-width: 240px; }
.fv-kicker { margin-bottom: var(--space-1); }
.fv-desc { margin-bottom: var(--space-3); }
.fv-facts { display: grid; gap: var(--space-1); margin: var(--space-4) 0 0; padding: var(--space-3) 0 0; border-top: 1px solid var(--color-border); font-size: 0.875rem; }
.fv-facts div { display: grid; grid-template-columns: 5em 1fr; gap: var(--space-2); }
.fv-facts dt { color: var(--color-text-muted); }
.fv-facts dd { margin: 0; }
@media (min-width: 1024px) {
  .fv { min-height: min(88vh, 760px); display: flex; align-items: center; }
  .fv-grid { grid-template-columns: auto 1fr; gap: var(--space-6); align-items: center; width: 100%; }
  .fv-catch { font-size: 2.5rem; }
  .sho { width: 280px; max-width: none; }
}

.summary { background: var(--color-surface); border-top: 1px solid var(--color-border); border-bottom: 1px solid var(--color-border); }
.summary h2 { margin-bottom: var(--space-3); }

.cards { display: grid; gap: var(--space-3); }
@media (min-width: 640px) { .cards { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .cards { grid-template-columns: repeat(3, 1fr); } }
.card { background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 4px; padding: var(--space-3); display: flex; flex-direction: column; gap: var(--space-2); text-decoration: none; transition: border-color .2s; }
a.card:hover { border-color: var(--color-text); }
a.card:hover .more .icon { transform: translateX(4px); }
.card .tag { display: inline-flex; align-items: center; gap: var(--space-0); font-size: 0.8125rem; letter-spacing: 0.08em; }
.card .tag-biz { color: var(--color-business); }
.card .tag-per { color: var(--color-text-muted); }
.card.biz { background: var(--color-business-tint); border-color: #CBD5DE; }
.card.per { background: var(--color-personal-tint); border-color: #E2CFCA; }
.card p { font-size: 0.9375rem; line-height: 1.8; }
.card .price { margin-top: auto; padding-top: var(--space-2); border-top: 1px solid var(--color-border); font-size: 0.875rem; line-height: 1.8; }
.card .price b { font-family: var(--font-heading); font-weight: 500; font-size: 1.125rem; }
.card .more { display: inline-flex; align-items: center; gap: var(--space-0); font-size: 0.875rem; }
.card .more .icon { transition: transform .2s; }
.card ul { margin: 0; padding-left: 1.1em; font-size: 0.875rem; line-height: 1.8; }
.diff { margin-top: var(--space-4); padding: var(--space-3); border: 1px solid var(--color-border); border-radius: 4px; display: grid; gap: var(--space-2); }
@media (min-width: 1024px) { .diff { grid-template-columns: 1fr auto; align-items: center; } }

.times { display: grid; gap: var(--space-3); margin-top: var(--space-4); counter-reset: t; }
@media (min-width: 1024px) { .times { grid-template-columns: repeat(3, 1fr); } }
.time { border-top: 1px solid var(--color-text); padding-top: var(--space-3); }
.time .n { font-family: var(--font-heading); font-size: 2rem; color: var(--color-text-muted); line-height: 1; display: block; margin-bottom: var(--space-2); }
.time h3 { margin-bottom: var(--space-1); }
.timeline { margin-top: var(--space-4); width: 100%; color: var(--color-text); }
.timeline text { font-size: 12px; fill: var(--color-text-muted); font-family: var(--font-body); }
.note-box { margin-top: var(--space-4); background: var(--color-surface); border: 1px solid var(--color-border); border-radius: 4px; padding: var(--space-3); }
.note-box h3 { margin-bottom: var(--space-1); }
"""

body_b = f"""
<section class="fv">
  <div class="wrap fv-grid">
    <div class="fv-top">
      <h1 class="fv-catch">一生モノの<br>自分取扱説明書</h1>
      {CALLIGRAPHY}
    </div>
    <div>
      <p class="label fv-kicker">Ringbell宿命鑑定</p>
      <p class="fv-desc">東洋哲学をもとにした占い鑑定コンサルティング<br>自然の法則を紐解いていくことで<br>「ピンとくる」答えがみつかります</p>
      <a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener" data-fv-cta>LINEで予約・問合せ</a>
      <dl class="fv-facts">
        <div><dt>拠点</dt><dd>山梨県甲府市／東京都渋谷区</dd></div>
        <div><dt>鑑定士</dt><dd>萩原江里・萩原寛之</dd></div>
        <div><dt>鑑定方法</dt><dd>対面・電話・Zoom</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="section summary fade">
  <div class="wrap wrap-text">
    <p class="label">Ringbellについて</p>
    <h2 style="margin-top:8px">占いを「当てもの」として<br>扱わない</h2>
    <p>Ringbellは甲府市にサロンを構え、算命学と姓名判断にもとづく宿命鑑定を対面で行っています。占いを「当てもの」として扱わず、生年月日と名前から、その人が生まれ持った性質と巡ってくる時期を読み解きます。個人の鑑定に加えて、経営者の判断や人事、会社名・お子さまの名付けのご相談も受けています。</p>
    <p class="small muted">※山梨（甲府）ページの冒頭要約を引用。TOP用の文言は【要確認】</p>
  </div>
</section>

<section class="section fade">
  <div class="wrap">
    <p class="label">Menu</p>
    <h2 style="margin:8px 0 var(--space-4)">ご相談の入口</h2>
    <div class="cards">
      <a class="card biz" href="/business/">
        <span class="tag tag-biz">{icon("briefcase")}法人</span>
        <h3>法人のご相談</h3>
        <p>経営者の判断、採用後の配置・育成、チームづくりに、算命学という「人とタイミング」の物差しを。</p>
        <ul><li>経営者の経営相談</li><li>人事×算命学</li><li>企業研修（YOUR CARDS for TEAM）</li></ul>
        <div class="price">企業鑑定（初回）<b>99,000円</b>（税込）</div>
        <span class="more">詳しく見る{icon("arrow")}</span>
      </a>
      <a class="card per" href="/personal/">
        <span class="tag tag-per">{icon("user")}個人</span>
        <h3>個人鑑定</h3>
        <p>生年月日＆姓名判断で総合的に鑑定します。人間関係やお仕事・結婚やお引越しなどなんでも聞いて頂けます。</p>
        <div class="price">宿命鑑定 <b>38,500円</b>（税込・3時間・鑑定書付）<br>お試し鑑定 <b>19,800円</b>（税込・60分）<br>リピート鑑定 30分 8,800円／60分 16,500円（税込）</div>
        <span class="more">詳しく見る{icon("arrow")}</span>
      </a>
      <a class="card" href="/timing/">
        <span class="tag tag-per">{icon("clock")}個人・法人</span>
        <h3>タイミングの相談</h3>
        <p>算命学では、人それぞれに攻めに向く時期と、守りに向く時期が巡ってくると考えます。</p>
        <div class="price">タイミング鑑定 <b>90分 25,300円</b>／120分 33,000円（税込）</div>
        <span class="more">詳しく見る{icon("arrow")}</span>
      </a>
      <a class="card" href="/naming/company/">
        <span class="tag tag-per">{icon("pen")}命名</span>
        <h3>会社名・屋号の命名</h3>
        <p>会社名は、代表者の本名と組み合わさって働きます。代表者の名前の強みを伸ばすか、弱いところを補うかを見極めたうえで、複数の候補をご提案します。</p>
        <div class="price">命名コンサル <b>55,000円</b>（税込）</div>
        <span class="more">詳しく見る{icon("arrow")}</span>
      </a>
      <a class="card per" href="/naming/baby/">
        <span class="tag tag-per">{icon("baby")}命名</span>
        <h3>お子さまの名付け</h3>
        <p>Ringbellの名付けは、家族のなかでお子さまが穏やかに過ごせることを大切にしています。</p>
        <div class="price">お子さま命名コンサル <b>55,000円</b>（税込）</div>
        <span class="more">詳しく見る{icon("arrow")}</span>
      </a>
      <a class="card" href="/school/">
        <span class="tag tag-per">{icon("book")}スクール</span>
        <h3>算命学スクール</h3>
        <p>鑑定の根拠、法則や理論を学ぶ講座</p>
        <div class="price">入門講座・初級講座・中級講座・鑑定士養成</div>
        <span class="more">詳しく見る{icon("arrow")}</span>
      </a>
    </div>
    <div class="diff">
      <p>「ご自身の人生」についてのご相談は個人鑑定、「会社の判断」についてのご相談は企業鑑定です。</p>
      <a class="btn btn-secondary" href="/business/personal-or-business/">個人鑑定と企業鑑定のちがい</a>
    </div>
  </div>
</section>

<section class="section fade" style="padding-top:0">
  <div class="wrap">
    <p class="label">About</p>
    <h2 style="margin:8px 0 var(--space-3)">算命学で見る3つの時間</h2>
    <p>努力しても結果が出ないとき、足りないのは実力ではなく、時期かもしれません。算命学では、人それぞれに攻めに向く時期と、守りに向く時期が巡ってくると考えます。</p>
    <div class="times">
      <div class="time"><span class="n">1</span><h3>大運</h3><p>10年ごとに切り替わる人生の流れ。攻めに向く10年か、守りに向く10年か</p></div>
      <div class="time"><span class="n">2</span><h3>年運</h3><p>1年ごとの流れ。今年は何に力を注ぐ年か</p></div>
      <div class="time"><span class="n">3</span><h3>天中殺</h3><p>12年に2年巡ってくる時期。外へ大きく動くより、学び・準備・整理に向く</p></div>
    </div>
    <svg class="timeline" viewBox="0 0 1080 90" role="img" aria-labelledby="tl-b">
      <title id="tl-b">12年の流れのなかで、天中殺は2年巡ってくる</title>
      <line x1="0" y1="40" x2="1080" y2="40" stroke="currentColor" stroke-width="1"/>
      <g stroke="currentColor" stroke-width="1">{"".join(f'<line x1="{i*90}" y1="34" x2="{i*90}" y2="46"/>' for i in range(13))}</g>
      <rect x="900" y="30" width="180" height="20" fill="#DDD8CC"/>
      <text x="0" y="72">1年目</text><text x="900" y="72">天中殺（2年）</text><text x="1030" y="72">12年目</text>
    </svg>
    <div class="note-box">
      <h3>天中殺についての考え方</h3>
      <p>天中殺は、悪いことが起きる時期ではありません。外に向かって大きく動くより、内側を整え、次に備えることに向く時期です。</p>
    </div>
    <p class="small muted" style="margin-top:var(--space-2)">【要確認】見る時間の種類と説明は、萩原の鑑定の実際に合わせて調整</p>
  </div>
</section>
"""
page("top-b.html", "案B：情報に忠実", "Ringbellの宿命鑑定｜案B", "東洋哲学をもとにした占い鑑定コンサルティング。算命学と姓名判断で、生まれ持った性質と巡ってくる時期を読み解きます。", css_b, body_b)

# =====================================================================
# 案C：中間
# =====================================================================
css_c = """
.fv { padding: var(--space-4) 0 var(--space-5); }
.fv-grid { display: grid; gap: var(--space-4); }
.fv-copy { display: grid; grid-template-columns: auto 1fr; gap: var(--space-3); align-items: start; }
.fv-catch { writing-mode: vertical-rl; font-size: 1.875rem; line-height: 1.6; letter-spacing: 0.16em; white-space: nowrap; }
.fv-text { display: flex; flex-direction: column; justify-content: flex-end; gap: var(--space-3); height: 100%; }
.sho { width: 120px; aspect-ratio: 3 / 4; }
.fv-photo { aspect-ratio: 4 / 3; display: block; overflow: hidden; }
.fv-photo img, picture.photo img { width: 100%; height: 100%; object-fit: cover; }
picture.photo { display: block; overflow: hidden; }
@media (min-width: 1024px) {
  .fv { min-height: min(88vh, 760px); display: flex; align-items: center; }
  .fv-grid { grid-template-columns: 5fr 6fr; gap: var(--space-6); align-items: center; width: 100%; }
  .fv-catch { font-size: 2.5rem; }
  .sho { width: 150px; }
  .fv-photo { aspect-ratio: 4 / 5; }
}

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
"""

body_c = f"""
<section class="fv">
  <div class="wrap fv-grid">
    <div class="fv-copy">
      <h1 class="fv-catch">未来は、<br>理解から始まる。</h1>
      <div class="fv-text">
        {CALLIGRAPHY}
        <p>算命学と姓名判断で、その人が生まれ持った性質と巡ってくる時期を読み解きます。</p>
        <div><a class="btn btn-primary" href="{LINE_URL}" target="_blank" rel="noopener" data-fv-cta>相談・予約</a></div>
        <p class="label">山梨・甲府／東京・代官山　対面・電話・Zoom</p>
      </div>
    </div>
    {pic("kofu-fv", [640, 1000], 1000, 1250, "甲府のサロンの外観", "fv-photo", "(min-width: 1024px) 560px, 100vw", fv=True)}
  </div>
</section>

<hr class="rule">

<section class="section promise fade">
  <div class="wrap wrap-text">
    <p class="label">Ringbellの考え方</p>
    <h2 style="margin-top:8px">違いを生むのは、<br>「誰が」「どの役割で」「いつ」動くか。</h2>
    <p>占いを「当てもの」として扱わず、生年月日と名前から、その人が生まれ持った性質と巡ってくる時期を読み解きます。個人の鑑定に加えて、経営者の判断や人事、会社名・お子さまの名付けのご相談も受けています。</p>
  </div>
</section>

<section class="section fade" style="padding-top:0">
  <div class="wrap">
    <p class="label">For you</p>
    <h2 style="margin:8px 0 var(--space-4)">ご相談の入口</h2>
    <div class="aud">
      <a class="aud-card biz" href="/business/">
        <span class="tag">{icon("briefcase")}経営者・人事担当の方</span>
        <h3>法人のご相談</h3>
        <p>経営者の判断、配置・育成、チームづくりに、「人とタイミング」の物差しを。</p>
        <ul>
          <li><span>経営者の経営相談</span><span>企業鑑定 99,000円〜</span></li>
          <li><span>人事×算命学</span><span>顧問 月額110,000円〜</span></li>
          <li><span>企業研修 YOUR CARDS for TEAM</span><span>10名 198,000円〜</span></li>
        </ul>
        <span class="more">法人のご相談を見る{icon("arrow")}</span>
      </a>
      <a class="aud-card per" href="/personal/">
        <span class="tag">{icon("user")}個人の方</span>
        <h3>個人鑑定</h3>
        <p>人間関係やお仕事・結婚やお引越しなど、ご自身の人生のご相談を。</p>
        <ul>
          <li><span>宿命鑑定（3時間・鑑定書付）</span><span>38,500円</span></li>
          <li><span>お試し鑑定（60分）</span><span>19,800円</span></li>
          <li><span>リピート鑑定</span><span>30分 8,800円〜</span></li>
        </ul>
        <span class="more">個人鑑定を見る{icon("arrow")}</span>
      </a>
    </div>
    <div class="subs">
      <a class="sub" href="/naming/company/">{icon("pen")}<span><b>命名</b><small>会社名・屋号／お子さま</small></span>{icon("arrow")}</a>
      <a class="sub" href="/timing/">{icon("clock")}<span><b>タイミングの相談</b><small>90分 25,300円〜</small></span>{icon("arrow")}</a>
      <a class="sub" href="/school/">{icon("book")}<span><b>スクール</b><small>算命学を学ぶ</small></span>{icon("arrow")}</a>
    </div>
    <p class="small muted" style="margin-top:var(--space-2)">料金はすべて税込</p>
  </div>
</section>

<section class="section fade" style="padding-top:0">
  <div class="wrap">
    <div class="about-head">
      <div><p class="label">About</p><h2 style="margin-top:8px">算命学でわかること</h2></div>
      <p>生年月日から、その人がもともと持っている性質と、時期による変化を読みます。</p>
    </div>
    <div class="three">
      <div><span class="n">1</span><h3>資質</h3><p>前に立って引っ張る人か、仕組みをまとめる人か。一から立ち上げる人か、受け継いで伸ばす人か</p></div>
      <div><span class="n">2</span><h3>攻めどき・守りどき</h3><p>大運（10年ごとの流れ）と天中殺から、動くのに向く時期と、土台を固めるのに向く時期</p></div>
      <div><span class="n">3</span><h3>人との組み合わせ</h3><p>家族・右腕・部下との相性と、役割分担</p></div>
    </div>
  </div>
</section>
"""
page("top-c.html", "案C：中間", "Ringbellの宿命鑑定｜案C", "算命学と姓名判断で、その人が生まれ持った性質と巡ってくる時期を読み解きます。", css_c, body_c)

print("ok")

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
            <li>算命学・姓名判断・数秘を元に理論的に鑑定</li>
            <li>1000人以上の鑑定を経て鑑定体系を創り上げました</li>
            <li>合同会社Ringbell代表社員　1981年生まれ2児の母</li>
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
            <li>企業での営業・人事・組織開発</li>
            <li>人事システムのコンサルティング、保育・介護施設の運営</li>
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
        <a class="logo" href="/">Ringbellの宿命鑑定<small>算命学・姓名判断</small></a>
        <p class="muted">山梨県甲府市富士見1-3-22D<br>東京都渋谷区</p>
      </div>
      <nav aria-label="ご相談メニュー">
        <h3>ご相談</h3>
        <ul>
          <li><a href="/business/">法人のご相談</a></li>
          <li><a href="/personal/">個人鑑定</a></li>
          <li><a href="/naming/company/">会社名・屋号の命名</a></li>
          <li><a href="/naming/baby/">お子さまの名付け</a></li>
          <li><a href="/timing/">タイミングの相談</a></li>
        </ul>
      </nav>
      <nav aria-label="Ringbellについて">
        <h3>Ringbellについて</h3>
        <ul>
          <li><a href="/school/">スクール</a></li>
          <li><a href="/profile/">鑑定士</a></li>
          <li><a href="/area/yamanashi/">甲府のサロン</a></li>
          <li><a href="/area/daikanyama/">代官山のサロン</a></li>
          <li><a href="/column/">コラム</a></li>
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

jsonld = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {"@type": "Organization", "@id": "#org", "name": "合同会社Ringbell", "brand": {"@type": "Brand", "name": "Ringbellの宿命鑑定"}},
    {"@type": "LocalBusiness", "name": "Ringbellの宿命鑑定 甲府", "parentOrganization": {"@id": "#org"},
     "address": {"@type": "PostalAddress", "postalCode": "400-0027", "addressRegion": "山梨県", "addressLocality": "甲府市", "streetAddress": "富士見1-3-22D", "addressCountry": "JP"}},
    {"@type": "LocalBusiness", "name": "Ringbellの宿命鑑定 代官山", "parentOrganization": {"@id": "#org"},
     "address": {"@type": "PostalAddress", "addressRegion": "東京都", "addressLocality": "渋谷区", "addressCountry": "JP"}},
    {"@type": "Person", "name": "萩原江里", "jobTitle": "鑑定士", "worksFor": {"@id": "#org"}},
    {"@type": "Person", "name": "萩原寛之", "jobTitle": "鑑定士・関係性デザイナー", "worksFor": {"@id": "#org"}, "sameAs": ["https://www.instagram.com/hagiwara_hiroyuki22/", "https://note.com/hagi0210"]}
  ]
}
</script>"""

page("top.html", "", "Ringbellの宿命鑑定｜算命学と姓名判断の鑑定・命名・法人相談",
     "山梨・甲府と東京・代官山のサロンで、算命学と姓名判断にもとづく宿命鑑定を行っています。経営者の判断や人事、会社名・お子さまの名付けのご相談も。ご予約はLINEで。",
     css_c + css_c_lower, body_c + body_c_lower, after=footer_c, head_extra=jsonld)
print("top.html ok")


# ===== 下層ページ（下書き）共通 =====
css_sub = """
.sub-head { padding: var(--space-5) 0 var(--space-4); border-bottom: 1px solid var(--color-border); }
.sub-head h1 { margin-top: 8px; }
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
css_all = css_c + css_c_lower + css_sub

body_eri = f"""
<div class="sub-head"><div class="wrap wrap-text"><p class="label">Profile</p><h1>鑑定士：萩原江里</h1></div></div>
<div class="prose"><div class="wrap wrap-text">
  <div class="pf-top">
    {pic("eri", [400, 800], 800, 1000, "鑑定士 萩原江里", "photo", "(min-width: 640px) 200px, 100vw")}
    <div><p class="label">鑑定士</p><h2 style="border:0;padding:0;margin:4px 0 var(--space-2)">萩原江里</h2>
    <p>合同会社Ringbell代表社員　1981年生まれ2児の母</p></div>
  </div>
  <h2>沿革</h2>
  <p>19歳で美容家の道へ、32歳のときに独立。東京と山梨でサロン経営をしています。美容を追求していく中で骨格、内臓の改善が必要だと感じ2名のゴッドハンドと言われる整体師に師事し技術を深めるも、カラダの不調が治る方もいれば、依然として治らない方もいました。「この違いはなんなのだろう？」という疑問を解決してくれたのが算命学でした。そこからこの学問にのめりこみ、月間200時間以上、総額1000万円以上を学びに費やし、1000人以上の鑑定を経て鑑定体系を創り上げました。</p>
  <h2>鑑定について</h2>
  <p>算命学・姓名判断・数秘を元に理論的に鑑定をしていきます。<br>
  私の鑑定の中では超能力のようなものは登場しません。<br>
  むしろ私自身の意見や感情などに流されないように注意して、自然法則に則って読み解いたことを、そのままストレートにお伝えすることを心がけています。<br>
  自分を知る、相手を知る、仕事や家庭内など全ての人間関係、経営やお仕事、結婚やお引越しなどのライフイベント等、お悩み解決にお役に立てればと思います。<br>
  全てにおいて「自然の法則上どうなのか」「どうすれば自分らしく生きられるのか」という視点から極力直球勝負でお答えさせていただきますので、よろしくお願いいたします！</p>
</div></div>
"""
page("profile-eri.html", "", "鑑定士 萩原江里｜Ringbellの宿命鑑定",
     "Ringbellの宿命鑑定の鑑定士、萩原江里のプロフィール。算命学・姓名判断・数秘を元に理論的に鑑定を行います。",
     css_all, body_eri, after=footer_c)

rows = [
 ("販売業者", "合同会社Ringbell"),
 ("担当者", "萩原寛之"),
 ("店舗", "〒400-0027 山梨県甲府市富士見１－３－２２D"),
 ("電話番号", "請求があった場合には遅滞なく開示いたします。"),
 ("問い合わせ先メールアドレス", '<a href="mailto:ringbellnhr@gmail.com">ringbellnhr@gmail.com</a>'),
 ("販売価格", "各メニューページに記載の金額（税込）"),
 ("商品価格以外で必要な料金の説明", "ZOOM鑑定、電話鑑定の場合の通信料"),
 ("支払方法", "現金・銀行振込"),
 ("支払期限", "銀行振込による事前決済を日程確定後2日以内にお願いします"),
 ("振込先", "日程確定時にお知らせします。"),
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
page("legal.html", "", "特定商取引法に基づく表記｜Ringbellの宿命鑑定",
     "Ringbellの宿命鑑定（合同会社Ringbell）の特定商取引法に基づく表記です。",
     css_all, body_legal, after=footer_c)
print("profile-eri.html, legal.html ok")


IG_HIRO = "https://www.instagram.com/hagiwara_hiroyuki22/"
body_hiro = f"""
<div class="sub-head"><div class="wrap wrap-text"><p class="label">Profile</p><h1>萩原寛之</h1></div></div>
<div class="prose"><div class="wrap wrap-text">
  <div class="pf-top">
    {pic("hiroyuki", [400], 400, 500, "鑑定士 萩原寛之", "photo", "(min-width: 640px) 200px, 100vw")}
    <div><p class="label">鑑定士｜関係性デザイナー</p>
    <p style="font-family:var(--font-heading);font-size:1.25rem;margin-top:var(--space-2)">未来は、理解から始まる。</p></div>
  </div>
  <h2>プロフィール</h2>
  <p>企業で営業・人事・組織開発に携わり、人事システムのコンサルティングを経験。その後、保育・介護施設の運営に関わる。採用、配置、育成、チームづくり。どの現場でも向き合ってきたのは、「人と人がどうすればうまくいくか」という問いだった。</p>
  <p>算命学を学んで約10年、姓名判断を学んで約6年。生まれ持った性質の違いがわかると、人を責める理由が減り、活かす方法が見えてくる。その確信から、鑑定士として活動している。</p>
  <p>現在は、Ringbellで法人向けの研修・鑑定と、経営・人事のご相談、命名を担当。個人の宿命鑑定は萩原江里が担当し、法人のご相談には2人で入る。</p>
  <p>書を嗜む。</p>
  <h2>経歴</h2>
  <ul>
    <li>企業での営業・人事・組織開発</li>
    <li>人事システムのコンサルティング</li>
    <li>保育・介護施設の運営</li>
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
    <li><a href="/naming/baby/">お子さまの名付け</a></li>
  </ul>
  <h2>リンク</h2>
  <p style="display:flex;gap:var(--space-3);flex-wrap:wrap"><a class="link-arrow" href="{IG_HIRO}" target="_blank" rel="noopener">Instagram{icon("arrow")}</a><a class="link-arrow" href="https://note.com/hagi0210" target="_blank" rel="noopener">note{icon("arrow")}</a></p>
</div></div>
"""
jsonld_hiro = """<script type="application/ld+json">
{"@context": "https://schema.org", "@type": "Person", "name": "萩原寛之", "jobTitle": "鑑定士・関係性デザイナー",
 "worksFor": {"@type": "Organization", "name": "合同会社Ringbell"}, "sameAs": ["%s", "https://note.com/hagi0210"]}
</script>""" % IG_HIRO
page("profile-hiroyuki.html", "", "萩原寛之｜鑑定士・関係性デザイナー｜Ringbellの宿命鑑定",
     "算命学を約10年、姓名判断を約6年学んだ鑑定士。企業の営業・人事・組織開発、保育・介護施設の運営を経て、人と組織の関係を算命学で読み解く。法人研修、経営・人事のご相談、命名を担当。",
     css_all + "\n.prose ul { padding-left: 1.2em; margin: 0; } .prose li { margin: 4px 0; }", body_hiro, after=footer_c, head_extra=jsonld_hiro)
print("profile-hiroyuki.html ok")
