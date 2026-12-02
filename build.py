#!/usr/bin/env python3
"""Generate standalone HTML pages for the Ringbell site."""
import pathlib

OUT = pathlib.Path(__file__).parent / "public"
LINE_URL = "https://lin.ee/f2gzRdeJ"
SITE = "Ringbellの宿命鑑定"

LINE_ICON = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3C6.48 3 2 6.6 2 11.04c0 3.98 3.55 7.31 8.35 7.94.33.07.77.22.88.5.1.25.07.65.03.9l-.14.85c-.04.25-.2.98.86.53 1.06-.45 5.7-3.36 7.78-5.75C21.2 14.44 22 12.84 22 11.04 22 6.6 17.52 3 12 3Zm-3.6 10.4H6.4a.5.5 0 0 1-.5-.5V9a.5.5 0 0 1 1 0v3.4h1.5a.5.5 0 0 1 0 1Zm2.1-.5a.5.5 0 0 1-1 0V9a.5.5 0 0 1 1 0v3.9Zm4.8 0a.5.5 0 0 1-.9.3l-2-2.7v2.4a.5.5 0 0 1-1 0V9a.5.5 0 0 1 .9-.3l2 2.7V9a.5.5 0 0 1 1 0v3.9Zm3.2-2.45a.5.5 0 0 1 0 1h-1.5v.95h1.5a.5.5 0 0 1 0 1h-2a.5.5 0 0 1-.5-.5V9a.5.5 0 0 1 .5-.5h2a.5.5 0 0 1 0 1h-1.5v.95h1.5Z"/></svg>')

NAV = [
    ("index.html", "Home"),
    ("menu.html", "鑑定メニュー"),
    ("techo.html", "オーダーメイド手帳"),
    ("seimei.html", "姓名判断・命名"),
    ("school.html", "スクール情報"),
    ("shiryo.html", "鑑定資料"),
    ("contact.html", "お問い合わせ"),
]


def line_btn(label="LINEで予約・問合せ", extra=""):
    return f'<a class="btn btn-line {extra}" href="{LINE_URL}" target="_blank" rel="noopener">{LINE_ICON}{label}</a>'


def page(file, title, desc, body):
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{name}</a>' for href, name in NAV
    )
    footer_nav = "\n".join(f'<a href="{href}">{name}</a>' for href, name in NAV)
    full_title = SITE if file == "index.html" else f"{title} | {SITE}"
    html = f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="/img/menu-shukumei.webp">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500&family=Zen+Old+Mincho:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="/"><img src="/img/logo.webp" alt="" width="40" height="40"><span>{SITE}</span></a>
    <button class="menu-toggle" aria-label="メニューを開く" aria-expanded="false" aria-controls="site-nav">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <nav class="nav" id="site-nav">
{nav}
    </nav>
  </div>
</header>
<main>
{body}
</main>
<section class="cta">
  <div class="cta-bg"><img src="/img/salon-candle.webp" alt="" loading="lazy"></div>
  <div class="container">
    <span class="eyebrow" style="color:#e6cfa3">Reservation</span>
    <h2>ご予約・お問い合わせ</h2>
    <p>希望の鑑定種類や日程についてLINEでご連絡ください</p>
    {line_btn()}
  </div>
</section>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="footer-brand"><img src="/img/logo.webp" alt="" width="48" height="48"><span>{SITE}</span></div>
        <p>東洋哲学をもとにした占い鑑定コンサルティング<br>合同会社Ring bell</p>
      </div>
      <nav class="footer-nav" aria-label="フッターメニュー">
{footer_nav}
      </nav>
    </div>
    <p class="copyright">&copy; 合同会社Ring bell</p>
  </div>
</footer>
{line_btn("LINEで予約", "float-line")}
<script>
  const t = document.querySelector('.menu-toggle'), n = document.getElementById('site-nav');
  t.addEventListener('click', () => {{
    const open = n.classList.toggle('open');
    t.setAttribute('aria-expanded', open);
    t.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
  }});
</script>
</body>
</html>
"""
    (OUT / file).write_text(html, encoding="utf-8")


def page_hero(eyebrow, title, lead=""):
    lead_html = f"<p>{lead}</p>" if lead else ""
    return f"""<div class="page-hero"><div class="container">
  <span class="eyebrow">{eyebrow}</span>
  <h1>{title}</h1>
  {lead_html}
</div></div>"""


# ------------------------------------------------------------------ HOME
home = f"""
<section class="hero">
  <div class="container hero-grid">
    <div>
      <p class="hero-kicker">Ringbell宿命鑑定</p>
      <h1>一生モノの<br><em>自分取扱説明書</em></h1>
      <p class="hero-lead">東洋哲学をもとにした占い鑑定コンサルティング<br>自然の法則を紐解いていくことで<br>「ピンとくる」答えがみつかります</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/menu.html">鑑定メニュー</a>
        {line_btn()}
      </div>
    </div>
    <div class="hero-visual"><img src="/img/hero.webp" alt="" width="700" height="467"></div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">News</span><h2>お知らせ</h2></div>
    <div class="split">
      <div class="split-media"><img src="/img/techo-card.webp" alt="オーダーメイド手帳作り オリジナル手帳付き ¥22,000〜" loading="lazy"></div>
      <div class="split-body">
        <span class="label">オーダーメイド手帳</span>
        <h3>2027年版スタート</h3>
        <p>算命学を使った、あなただけのオリジナル手帳作り！<br>来年を徹底的に予測して、自分の運勢に対する処方箋を準備します。</p>
        <div class="actions"><a class="btn btn-outline" href="/techo.html">手帳作り詳細</a></div>
      </div>
    </div>
    <div class="split reverse">
      <div class="split-media"><img src="/img/school-main.webp" alt="東洋占星術スクール 自分を知る。人を知る。" loading="lazy"></div>
      <div class="split-body">
        <span class="label">スクール</span>
        <h3>ご要望の多いスクールを開講しました</h3>
        <p>ご要望の多いスクールを開講しました。</p>
        <p>鑑定を受けられて、もっと法則を知りたい方<br>ご家族や会社の仲間などに活かしたい方<br>ご自身のビジネスに活かしたい方<br>など</p>
        <p>要点を絞ってお伝えしていきます！</p>
        <div class="actions"><a class="btn btn-outline" href="/school.html">スクール情報詳細</a></div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Consultation</span><h2>こんなお悩みにお答えします</h2></div>
    <div class="cards cards-3">
      <div class="card worry-card">
        <h3>家庭</h3>
        <ul>
          <li>親との関係改善</li><li>親との同居や介護、相続</li><li>夫婦関係改善</li><li>妊活をうまくいかせる方法</li><li>円満離婚の方法</li><li>子供との関係改善</li><li>子供の才能の伸ばし方</li><li>引越しの時期</li><li>家族と相性の良いお子様名付け</li>
        </ul>
      </div>
      <div class="card worry-card">
        <h3>仕事</h3>
        <ul>
          <li>何に向いているの？</li><li>自分が活躍できる環境とは</li><li>職場での人間関係改善</li><li>転職に良いタイミング</li><li>起業や上場の時期</li><li>採用や人事のこと</li><li>事業継承や跡継ぎ問題</li><li>投資や出店等のタイミング</li><li>会社名や屋号名付け</li><li>ビジネスネーム名付け</li>
        </ul>
      </div>
      <div class="card worry-card">
        <h3>恋愛</h3>
        <ul>
          <li>相手とうまくいくには？</li><li>相手の性格や考え方</li><li>向いている恋愛スタイル</li><li>結婚に良い時期</li><li>同棲のタイミング</li><li>どんな人と相性が良いのか</li><li>自分に向いている婚活とは</li><li>モテ期はくるのか？</li><li>綺麗に縁切りするには？</li>
        </ul>
      </div>
    </div>
    <div class="center mt-l"><a class="btn btn-outline" href="/menu.html">鑑定メニューを見る</a></div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Voice</span><h2>お客様の声</h2></div>
    <div class="cards cards-2">
      <div class="card voice">
        <img src="/img/voice01.webp" alt="" loading="lazy">
        <div>
          <p>2023年のオーダーメイド手帳鑑定をしました。<br>ビックリするほどその月々に対して言われたことが起こり、来年もお願いしたいと思いました。<br>何より江里さんと話していると、なんでも話せてしまいます。ときには厳しく伝えてくれるのもありがたくて、普段あまり人に相談しないのですが、自分が迷ったときには頼りにしています。</p>
          <p class="who">（40代：M様）</p>
        </div>
      </div>
      <div class="card voice">
        <img src="/img/voice03.webp" alt="" loading="lazy">
        <div>
          <p>自分を知る宿命鑑定をしていただきました。<br>普通の占いとは全然違うと感じました。3時間は長いと思っていましたが、当日はあっという間で、もっと江里さんと話したいと思うほど。<br>伸ばしていくべきところと、向き合っていかなければいけないところが明確になり、これからの生き方の指針になりました。<br>また、すごいボリュームのパワポの資料もいただけたことにビックリ。占いって、聞いたあと忘れてしまうことも多かったですが、これまでで一番活用できていると思います。</p>
          <p class="who">（30代：S様）</p>
        </div>
      </div>
      <div class="card voice">
        <img src="/img/voice02.webp" alt="" loading="lazy">
        <div>
          <p>以前鑑定をしてもらってからは、定期的にセッションをお願いしています。<br>起業から事業の勝負時、スタッフの採用など、節目節目に利用することで自分のなかの選択肢を限定することが出来て助かっています。<br>事業もうまく軌道に乗ることができました。<br>妄信的に信じるわけではないのですが、いつも採用のときはビックリさせられます。これまでうまくいかなかった理由もだんだんわかってきました。<br>これからもサポートよろしくお願いします。</p>
          <p class="who">（30代：R様）</p>
        </div>
      </div>
      <div class="card voice">
        <img src="/img/voice01.webp" alt="" loading="lazy">
        <div>
          <p>次男の名付けをお願いしました。<br>希望している響きに対して、自分達では思いつかない漢字を提案してもらえました。長女や私たち両親との相性も考えてくれていたので安心しました。<br>姓名判断って色々な本やWEBサイトがあって、何が本当かよくわからなかったのですが、こちらにお願いして本当に良かったです。</p>
          <p class="who">（30代：A様）</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section id="profile">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Profile</span><h2>鑑定士紹介</h2></div>
    <div class="profile">
      <div class="profile-photo"><img src="/img/profile.webp" alt="鑑定士 萩原江里" loading="lazy"></div>
      <div>
        <p class="profile-name">鑑定士：萩原江里</p>
        <p class="profile-role">合同会社Ring bell代表社員　1981年生まれ2児の母</p>
        <h3>沿革</h3>
        <p>19歳で美容家の道へ、32歳のときに独立。東京と山梨でサロン経営をしています。美容を追求していく中で骨格、内蔵の改善が必要だと感じ2名のゴッドハンドと言われる整体師に師事し技術を深めるも、カラダの不調が治る方もいれば、依然として治らない方もいました。「この違いはなんなのだろう？」という疑問を解決してくれたのが算命学でした。そこからこの学問にのめりこみ、月間200時間以上、総額1000万円以上を学びに費やし、1000人以上の鑑定を経て鑑定体系を創り上げました。</p>
        <h3>鑑定について</h3>
        <p>算命学・姓名判断・数秘を元に理論的に鑑定をしていきます。<br>私の鑑定の中では超能力のようなものは登場しません。<br>むしろ私自身の意見や感情などに流されないように注意して、自然法則に則って読み解いたことを、そのままストレートにお伝えすることを心がけています。<br>自分を知る、相手を知る、仕事や家庭内など全ての人間関係、経営やお仕事、結婚やお引越しなどのライフイベント等、お悩み解決にお役に立てればと思います。<br>全てにおいて「自然の法則上どうなのか」「どうすれば自分らしく生きられるのか」という視点から極力直球勝負でお答えさせていただきますので、よろしくお願いいたします！</p>
      </div>
    </div>
  </div>
</section>
"""
page("index.html", "Home", "東洋哲学をもとにした占い鑑定コンサルティング。自然の法則を紐解いていくことで「ピンとくる」答えがみつかります。", home)

# ------------------------------------------------------------------ MENU
menu = page_hero("Menu", "鑑定メニュー") + f"""
<section>
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/shiryo-main.webp" alt="Ringbell宿命鑑定 鑑定資料" loading="lazy"></div>
      <div class="split-body">
        <span class="label">「宿命鑑定」ではあなたオリジナルの鑑定資料付</span>
        <h3>70ページ以上の鑑定資料</h3>
        <div class="actions"><a class="btn btn-outline" href="/shiryo.html">鑑定資料の例をみる</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Fortune Reading</span><h2>宿命鑑定・お試し鑑定・リピート鑑定</h2></div>
    <div class="cards cards-2">
      <article class="card">
        <div class="card-media"><img src="/img/menu-shukumei.webp" alt="宿命鑑定 生まれ持った地図を読み解く 38,500円" loading="lazy"></div>
        <div class="card-body">
          <h3>宿命鑑定</h3>
          <p class="price">38,500円</p>
          <p>生年月日＆姓名判断で総合的に鑑定します。<br>人間関係やお仕事・結婚やお引越しなどなんでも聞いて頂けます。<br>本鑑定135分、アフターセッション45分の合計3時間となります。<br>アフターセッションは2週間以内に行います。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/menu-otameshi.webp" alt="お試し鑑定 はじめの一歩に 19,800円/60分" loading="lazy"></div>
        <div class="card-body">
          <h3>お試し鑑定</h3>
          <p class="price">19,800円 / 60分</p>
          <p>生年月日に基づいて鑑定します。<br>時間内に人間関係やお仕事・結婚やお引越しなどなんでも聞いて頂けます。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/menu-repeat.webp" alt="リピート鑑定 30分 8,800円 60分 16,500円" loading="lazy"></div>
        <div class="card-body">
          <h3>リピート鑑定</h3>
          <p class="price">30分 8,800円　60分 16,500円</p>
          <p>宿命鑑定または、お試し鑑定をされたあとに、気になることがあった場合リピート鑑定が可能です。ビジネスオーナーの方などで定期的に採用や事業の拡大縮小についてご相談いただく場合も多いです。その他人間関係の変化に応じていつでもご連絡ください。電話やZOOMでも鑑定可能です。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/menu-line.webp" alt="LINEでリピート鑑定 質問1つにつき5,500円〜" loading="lazy"></div>
        <div class="card-body">
          <h3>LINEでリピート鑑定</h3>
          <p class="price">質問1つにつき 5,500円〜</p>
          <p>LINEでひとつのご質問に対して返答させていただきます。1つの質問につき5,500円。<br>開業日や就職する日など日付の特定については1案件につき8,800となります。</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/techo-card.webp" alt="オーダーメイド手帳作り オリジナル手帳付き ¥22,000〜" loading="lazy"></div>
      <div class="split-body">
        <span class="label">オーダーメイド手帳</span>
        <h3>来年を<br>なんとなくはじめない</h3>
        <p>2027年は、あなたにとってどんな一年になるのでしょうか？<br>新しいことに挑戦する年？<br>じっくり力を蓄える年？<br>それとも、大きな転機を迎える年？<br>算命学では、一人ひとりに異なる運勢の流れがあると考えます。<br>その流れを知り、上手に活かしていくために、2027年の運勢をじっくり読み解きながら、<br>世界にひとつだけの「あなた専用の年間計画」を一緒につくっていきましょう🗓️</p>
        <div class="actions"><a class="btn btn-outline" href="/techo.html">オリジナル手帳作り2027詳細</a></div>
      </div>
    </div>
    <div class="split reverse">
      <div class="split-media"><img src="/img/seimei-banner.webp" alt="Ringbellの命名 お子様の命名・会社名・屋号のご相談に" loading="lazy"></div>
      <div class="split-body">
        <span class="label">姓名判断</span>
        <h3>Ringbellの姓名判断</h3>
        <p>算命学と同様に東洋思想から発展した姓名判断。<br>当社の姓名判断の特徴は↓</p>
        <div class="actions"><a class="btn btn-outline" href="/seimei.html">姓名判断詳細</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Naming</span><h2>命名コンサルティング</h2></div>
    <div class="cards cards-2">
      <article class="card">
        <div class="card-media"><img src="/img/naming-child.webp" alt="お子様命名コンサル 55,000円" loading="lazy"></div>
        <div class="card-body">
          <h3>お子様命名コンサル</h3>
          <p class="price">55,000円</p>
          <p>生まれてくるお子様の命名コンサルティング。<br>候補のお名前、その他つけたい響きや漢字・名前に込めたい想いなどをお伺いして、ご両親や兄弟間で相性の良いお名前をいくつかご提案いたします。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/naming-biz.webp" alt="会社名・ビジネスネーム命名コンサル 55,000円" loading="lazy"></div>
        <div class="card-body">
          <h3>会社名・ビジネスネーム命名コンサル</h3>
          <p class="price">55,000円</p>
          <p>会社・屋号・ビジネスネームの命名コンサルティング。<br>候補のお名前、その他つけたい響きや漢字・名前に込めたい想いなどをお伺いして、ご自身のお名前との相性が良い複数パターンのご提案をいたします。</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Flow</span><h2>鑑定の流れ</h2><p>鑑定の種類によって多少流れが変わります。<br>詳細はLINEにてお問い合わせください。</p></div>
    <div class="cards cards-2">
      <div class="card prose-card">
        <h3>宿命鑑定（鑑定書付）の場合</h3>
        <ol class="flow">
          <li><strong>LINEで希望の鑑定種類を送る</strong></li>
          <li><strong>「対面鑑定」か「オンライン鑑定」を選択し日時を調整する</strong><small>（普段は山梨県甲府市または東京での鑑定が可能です）</small></li>
          <li><strong>事前決済（カードor銀行振込）</strong></li>
          <li><strong>生年月日など必要情報を送信</strong></li>
          <li><strong>メインセッション135分</strong><small>鑑定書を受け取る</small></li>
          <li><strong>アフターフォローセッション45分</strong></li>
        </ol>
        <div class="actions" style="margin-top:28px">{line_btn("予約・お問合せ", "btn-sm")}</div>
      </div>
      <div class="card prose-card">
        <h3>名付け鑑定の場合</h3>
        <ol class="flow">
          <li><strong>LINEで名付け希望の旨を連絡する</strong></li>
          <li><strong>事前決済（カードor銀行振込）</strong></li>
          <li><strong>名前に関するヒアリングを受ける（30分程度）</strong></li>
          <li><strong>初回提案と方向性のすり合わせ（30分程度）</strong></li>
          <li><strong>最終提案で複数の候補を提示（60分程度）</strong></li>
        </ol>
        <div class="actions" style="margin-top:28px">{line_btn("予約・お問合せ", "btn-sm")}</div>
      </div>
    </div>
  </div>
</section>
"""
page("menu.html", "鑑定メニュー", "宿命鑑定・お試し鑑定・リピート鑑定・命名コンサルティングなど、Ringbellの鑑定メニューと料金、鑑定の流れ。", menu)

# ------------------------------------------------------------------ TECHO
techo = page_hero("Order-made Planner", "2027版<br>オーダーメイド手帳作り") + f"""
<section>
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/techo-card.webp" alt="オーダーメイド手帳作り オリジナル手帳付き ¥22,000〜" loading="lazy"></div>
      <div class="split-body">
        <p>あなたの来年の運勢<br>月々のテーマ<br>勝負をかける時期<br>体調を崩しやすいとき<br>天中殺と処方箋<br>結婚の運気、出会いの運気<br>引っ越しのタイミング<br>転職・起業にベストな時期<br>その他変化のありそうな時期<br>などなどあなた独自のタイミングを考察します！</p>
        <div class="actions">{line_btn()}</div>
      </div>
    </div>
    <div class="split reverse">
      <div class="split-media"><img src="/img/hero.webp" alt="" loading="lazy"></div>
      <div class="split-body">
        <h3>来年をなんとなく<br>始めない</h3>
        <p>2027年は、あなたにとってどんな一年になるのでしょうか？</p>
        <p>新しいことに挑戦する年？<br>じっくり力を蓄える年？<br>それとも、大きな転機を迎える年？</p>
        <p>算命学では、一人ひとりに異なる運勢の流れがあると考えます。</p>
        <p>その流れを知り、上手に活かしていくために、2027年の運勢をじっくり読み解きながら、<br>世界にひとつだけの「あなた専用の年間計画」を一緒につくっていきましょう🗓️</p>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Plan</span><h2>2027年版 手帳作りセッション</h2><p>心地よく生きる、私の設計図</p></div>
    <div class="plans">
      <div class="plan">
        <h3>① 手帳作りセッション</h3><p class="plan-en">RIGHT</p>
        <p class="for">来年の流れをシンプルに知りたい方に</p>
        <div class="fee"><div><span>60分</span><span><b>22,000円</b> <small>(税込)</small></span></div></div>
        <ul><li>2027年の全体の流れ</li><li>あなたにとってのテーマ</li><li>手帳の使い方アドバイス</li></ul>
      </div>
      <div class="plan featured">
        <span class="badge">1番人気</span>
        <h3>② 手帳作りセッション</h3><p class="plan-en">BASIC</p>
        <p class="for">来年の流れと、ご自身の宿命をしっかり照らし合わせたい方に</p>
        <div class="fee"><div><span>90分</span><span><b>30,800円</b> <small>(税込)</small></span></div></div>
        <ul><li>2027年の全体の流れ</li><li>あなたの宿命との照らし合わせ</li><li>運気の波を活かす過ごし方</li><li>手帳への落とし込み・使い方アドバイス</li></ul>
      </div>
      <div class="plan">
        <h3>③ 手帳作りセッション＆天冲殺対策</h3>
        <p class="for">天冲殺の時期や天冲殺が近い方にしっかり備えたい方に</p>
        <div class="fee"><div><span>120分</span><span><b>38,500円</b> <small>(税込)</small></span></div><div><span>150分</span><span><b>46,200円</b> <small>(税込)</small></span></div></div>
        <ul><li>2027年の全体の流れ</li><li>あなたの宿命との照らし合わせ</li><li>天冲殺の時期と過ごし方・対策</li><li>手帳への落とし込み・使い方アドバイス</li></ul>
      </div>
    </div>
    <div class="prose-card mt-l center">
      <h3>ご家族の分の手帳作成も承ります</h3>
      <p>ご家族それぞれの来年の流れを知ることで、<br>家族全体の計画が立てやすくなります。</p>
      <p class="price" style="font-family:var(--serif);color:var(--gold-dark);font-size:1.2rem;margin-top:12px">1名追加　22,000円 <small>(税込)</small></p>
    </div>
    <details class="mt-l">
      <summary class="note" style="cursor:pointer">料金表の画像を見る</summary>
      <img src="/img/techo-plans.webp" alt="2027年版 手帳作りセッション 料金表" loading="lazy" style="margin-top:16px;border-radius:var(--radius)">
    </details>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Place</span><h2>鑑定場所について</h2></div>
    <div class="cards cards-3">
      <div class="card prose-card"><h3>① Zoom鑑定｜最もご予約が取りやすい</h3><p>日程の調整もしやすいため、お忙しい方には特におすすめです。</p></div>
      <div class="card prose-card"><h3>② 山梨対面鑑定｜一番おすすめ！</h3><p>新宿から約90分。<br>紅葉が美しい季節、少し足を延ばして山梨へいらっしゃいませんか？🍁<br>美しい山々の景色や温泉に癒されながら、日常から少し離れて、ゆっくり来年の自分に想いを馳せる。<br>そんな贅沢な一日を過ごしていただけたら嬉しいです♨️</p></div>
      <div class="card prose-card"><h3>③ 東京対面鑑定｜約10枠限定</h3><p>東京での対面鑑定もご用意しておりますが、今回は10枠程度のご案内となります。<br>ご希望の方は、なるべくお早めにご連絡くださいませ。</p></div>
    </div>
  </div>
</section>
"""
page("techo.html", "オーダーメイド手帳", "算命学を使った、あなただけのオリジナル手帳作り。2027年版の手帳作りセッションの内容と料金。", techo)

# ------------------------------------------------------------------ SEIMEI
seimei = page_hero("Name Reading", "姓名判断・命名コンサルティング") + f"""
<section>
  <div class="container">
    <img src="/img/seimei-banner.webp" alt="Ringbellの命名 お子様の命名・会社名・屋号のご相談に" style="border-radius:var(--radius);margin-bottom:56px" loading="lazy">
    <div class="section-head"><span class="eyebrow">Feature</span><h2>Ringbellの姓名判断</h2></div>
    <ol class="points">
      <li><span>１</span><mark>正しい字画</mark>の算出により鑑定を行っています</li>
      <li><span>２</span>お子様の命名に関しては<mark>ご家族との相性</mark>を算出し、家庭内での安定を重要視しています</li>
      <li><span>３</span>ビジネスネームや会社名の命名に関しては、ご本人の本名をまず大切にしたうえで、その<mark>強みを伸ばす・または弱みを補う命名</mark>を行っていきます</li>
      <li><span>４</span>命名は単に名前をご提案するだけでなく２人３脚で、納得のいく形のお名前になるよう<mark>伴走しながら決定していくことが特徴</mark>です</li>
    </ol>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/seimei-kikkyo.webp" alt="姓名判断の吉凶の例" loading="lazy"></div>
      <div class="split-body">
        <h3>姓名判断に吉凶はない</h3>
        <p>←運命を断定し吉数・凶数と解釈する無料鑑定や書籍などがあります。<br>凶数だから「印鑑をつくりなさい」「改名しましょう」などお金儲けの手段として考え出されたものが今も続いているのです。</p>
        <p>本来は<br>吉数とか凶数とかいうものはありません。<br>姓名判断や易学というのは良い人生を送る為に考えられた学問でした。<br>「命を運ぶ」<br>与えられたエネルギーをいかに良い方向に自ら運んでいくのかということの指針を示すものであると私たちは考えています。</p>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="cards cards-2">
      <div class="card prose-card">
        <span class="eyebrow">Point 1</span>
        <p class="note" style="margin:4px 0 6px">姓名判断の重要なポイント①</p>
        <h3>姓名判断の自画の数え方</h3>
        <p>字画を正しく算定するには、次の3条件をすべて満たす必要があります。<br>①旧字体で数える<br>②江戸時代までの筆字体を基準にする<br>③偏・旁・冠が部首の場合は本来の独立した字の画数で数える。</p>
        <p>今の学校で習う新字体で鑑定することはできません。<br>※「明治時代に筆字→ペン字」「戦後簡略字＝当用漢字」に変更され<br>20％近い字が変化してしまっています。</p>
        <p>①旧字体だけを満たしていても、<br>②③が伴わなければ正しい字画にはならないことがポイントです。</p>
      </div>
      <div class="card prose-card">
        <span class="eyebrow">Point 2</span>
        <p class="note" style="margin:4px 0 6px">姓名判断の重要なポイント②</p>
        <h3>生まれたときの名前をベースに鑑定しま</h3>
        <p>例えば女性は旧姓が一生影響してくるので、旧姓での鑑定を一番重要視しています。結婚などで新しい姓に変わると、その名前で呼ばれる機会が増え、徐々に新しい姓のエネルギーの影響が高まっていくと考えます。</p>
        <p>ご自身の名前は生まれてくる前に自分で決めてきているとも言われており、大切にしていくことをおすすめしています。</p>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/seimei-aisho.webp" alt="五行陰陽論による相性の図" loading="lazy"></div>
      <div class="split-body">
        <h3>姓名判断による相性</h3>
        <p>お子様の名付けを行うに当たって重要視しているのが、ご両親やご兄弟との相性診断です。<br>五行陰陽論を元に相性を算出しています。<br>特に自分の価値観を表す内画での相性をみることでまずは家庭で穏やかに過ごせるようなお名前を一緒に考えていきます。<br>※この相性は地画でみることで恋愛の相性をみることもできます</p>
      </div>
    </div>
    <div class="split reverse">
      <div class="split-media"><img src="/img/seimei-kakusu.webp" alt="地画・外画・内画の図" loading="lazy"></div>
      <div class="split-body">
        <h3>画数の解説</h3>
        <p><strong>地画：自分が思ってきた自分</strong><br>子供の頃は下の名前で呼ばれることが多く、自分の性格に影響します。親や友達も地画のイメージを受け取り「君の性格はこうだね」と言われます。自分も性格や将来の希望、恋愛観に影響します。</p>
        <p><strong>外画：周囲の人が感じている自分</strong><br>大人になり、フルネームで呼ばれるようになると周囲の人は外画のエネルギーを感じ、あなたに対する印象を決めていくときに作用します。同時にあなた自身もそういう自分を感じていきます。</p>
        <p><strong>内画：本来の自分</strong><br>自分自身の内面を見つめると内画が本当の自分の性格・価値観だと気づきます。本当の価値観を活かした仕事の環境・結婚生活を求めていくことが幸せに近づきます。</p>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Flow</span><h2>命名コンサルティングの流れ</h2><p>大切なお名前を伴走して決定していきます</p></div>
    <div class="prose-card" style="max-width:720px;margin:0 auto">
      <ol class="flow">
        <li><strong>LINEで名付け希望の旨を連絡</strong><small>日程を調整後に事前決済していただきます（銀行振込）</small></li>
        <li><strong>名前に関するヒアリング（30分程度）</strong><small>ご希望のイメージや使いたい漢字や響き・候補などをお伺いします</small></li>
        <li><strong>初回提案と方向性のすり合わせ（30分程度）</strong><small>複数の候補をお出しし意見交換をしていきます</small></li>
        <li><strong>最終提案で複数の候補を提示（60分程度）</strong><small>いくつかのパターンで最終候補をお出しします</small></li>
      </ol>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Price</span><h2>料金</h2></div>
    <div class="cards cards-2">
      <article class="card">
        <div class="card-media"><img src="/img/naming-child.webp" alt="お子様命名コンサル 55,000円" loading="lazy"></div>
        <div class="card-body">
          <h3>お子様命名コンサル</h3><p class="price">55,000円</p>
          <p>生まれてくるお子様の命名コンサルティング。<br>候補のお名前、その他つけたい響きや漢字・名前に込めたい想いなどをお伺いして、ご両親や兄弟間で相性の良いお名前をいくつかご提案いたします。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/naming-biz.webp" alt="会社名・ビジネスネーム命名コンサル 55,000円" loading="lazy"></div>
        <div class="card-body">
          <h3>会社名・ビジネスネーム命名コンサル</h3><p class="price">55,000円</p>
          <p>会社・屋号・ビジネスネームの命名コンサルティング。<br>候補のお名前、その他つけたい響きや漢字・名前に込めたい想いなどをお伺いして、ご自身のお名前との相性が良い複数パターンのご提案をいたします。</p>
        </div>
      </article>
    </div>
    <div class="prose-card mt-l center">
      <p>既存のお名前の鑑定もお受けしております。</p>
      <p style="font-family:var(--serif);color:var(--gold-dark);font-size:1.15rem">1件16,500円<br><small>（追加1名分ごとに11,000円）</small></p>
    </div>
    <div class="center mt-l">{line_btn("LINEで申込み・問合せ")}</div>
  </div>
</section>
"""
page("seimei.html", "姓名判断・命名コンサルティング", "正しい字画の算出による姓名判断と、お子様・会社名・ビジネスネームの命名コンサルティング。", seimei)

# ------------------------------------------------------------------ SCHOOL
school = page_hero("School", "スクール情報") + f"""
<section>
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/school-main.webp" alt="東洋占星術スクール 自分を知る。人を知る。" loading="lazy"></div>
      <div class="split-body">
        <p>ご要望の多いスクールを開講しました。</p>
        <p>鑑定を受けられて、もっと法則を知りたい方<br>ご家族や会社の仲間などに活かしたい方<br>ご自身のビジネスに活かしたい方<br>など<br>要点を絞ってお伝えしていきます！</p>
        <div class="actions">{line_btn("LINEで申込み・問合せ")}</div>
      </div>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">For You</span><h2>こんな方に</h2></div>
    <div class="cards cards-2">
      <article class="card">
        <div class="card-media"><img src="/img/school-biz.webp" alt="" loading="lazy"></div>
        <div class="card-body">
          <h3>経営者／人事担当者／組織開発／コンサルタント</h3>
          <p>一人ひとりの性格・才能・エネルギーの違いを理解することで、<br>「なぜこの人はこう動くのか」<br>「どんな役割なら力を発揮しやすいのか」<br>「上司と部下のすれ違いはどこから生まれるのか」<br>を整理できるようになります。<br>採用、配置、人材育成、チームづくり、面談などに<br>も活用できます。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/school-salon.webp" alt="" loading="lazy"></div>
        <div class="card-body">
          <h3>エステ／美容院／接客業の経営者・幹部</h3>
          <p>同じ言葉でも、嬉しい人と響かない人がいます。<br>お客様の特性を理解することで、<br>「この方には、どう寄り添えばいいのか」<br>「どんな説明なら納得してもらいやすいのか」<br>「どんな距離感を心地よく感じるのか」<br>を見るヒントになります。<br>商品を売るためというより、<br>お客様を理解し、長い関係をつくるための人間理解<br>として活用します。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/school-family.webp" alt="" loading="lazy"></div>
        <div class="card-body">
          <h3>夫婦、子ども、家族、友人など身近な人をもっと理解したい方</h3>
          <p>「なんでそんな考え方するの？」<br>と思っていたことが、<br>性格が悪いのではなく、自分とは違うだけだった</p>
          <p>と分かることがあります。<br>自分、パートナー、子ども、家族などを見ながら、楽しんで東洋占星術を学びます。</p>
        </div>
      </article>
      <article class="card">
        <div class="card-media"><img src="/img/school-pro.webp" alt="" loading="lazy"></div>
        <div class="card-body">
          <h3>これから鑑定を始めたい方／すでに鑑定をしている方</h3>
          <p>算命学を使って人を見られるようになりたい。<br>あるいは、タロット・数秘・姓名判断・ 西洋占星術<br>カウンセリング<br>など、すでに持っている技術に「宿命を見る視点」を加えたい方に。<br>鑑定士養成コースをご用意しています。</p>
        </div>
      </article>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Course</span><h2>鑑定の根拠、法則や理論を学ぶ講座</h2></div>
    <div class="cards cards-2">
      <div class="course">
        <h3>①　入門講座</h3>
        <p class="lead">家族や周りの人の性格、才能がわかる</p>
        <p class="topics">陰陽五行論｜十大主星｜十二大従星 ｜純濁・身強身弱</p>
        <p class="fee">5時間×2回or3時間＋2時間＋2時間　合計10時間　150,000</p>
      </div>
      <div class="course">
        <h3>②　初級講座</h3>
        <p class="lead">宿命を深堀り人生の目的や星の活かし方がわかる</p>
        <p class="topics">適職｜循環法｜回転法｜教育法｜</p>
        <p class="fee">4時間×2回or2時間×4回　合計8時間　120,000</p>
      </div>
      <div class="course">
        <h3>③　中級講座</h3>
        <p class="lead">宿命を活かす/気をつけるタイミングがわかる</p>
        <p class="topics">天中殺｜干合｜律音納音</p>
        <p class="fee">4時間×2回or2時間×4回　合計8時間　120,000</p>
      </div>
      <div class="course">
        <h3>④　鑑定士養成</h3>
        <p class="lead">位相法・守護神法・鑑定例題など</p>
        <p class="fee">2時間33,000でその人のペースに合わせて</p>
      </div>
    </div>
    <p class="center mt-l">①②③は3名以上のグループ受講していただいた方には一人1時間のアフターフォローをプレゼントします</p>
    <div class="center mt-l">{line_btn("LINEで申込み・問合せ")}</div>
  </div>
</section>
"""
page("school.html", "スクール情報", "算命学・東洋占星術を学べるスクール。入門講座から鑑定士養成まで。", school)

# ------------------------------------------------------------------ SHIRYO
gallery = "\n".join(
    f'<img src="/img/shiryo-{i:02d}.webp" alt="鑑定資料の例 {i}" loading="lazy">' for i in range(1, 13)
)
shiryo = page_hero("Report", "鑑定資料", "宿命鑑定では、あなたオリジナル鑑定資料付き") + f"""
<section>
  <div class="container">
    <div class="split">
      <div class="split-media"><img src="/img/shiryo-main.webp" alt="Ringbell宿命鑑定 鑑定資料" loading="lazy"></div>
      <div class="split-body">
        <p>東洋占星術/五行陰陽論をベースに<br>そもそも自然哲学とは？人間とは？<br>というところから個別の姓名判断に至るまで<br>お一人お一人に資料を作成しております。</p>
        <div class="actions">{line_btn("予約・お問い合わせ")}</div>
      </div>
    </div>
  </div>
</section>
<section class="section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Sample</span><h2>鑑定資料の例</h2></div>
    <div class="gallery">
{gallery}
    </div>
  </div>
</section>
"""
page("shiryo.html", "鑑定資料", "宿命鑑定では、あなたオリジナルの鑑定資料（70ページ以上）が付きます。", shiryo)

# ------------------------------------------------------------------ CONTACT
contact = page_hero("Contact", "お問い合わせ") + f"""
<section>
  <div class="container" style="max-width:760px">
    <div class="prose-card center">
      <h3>ご予約・お問い合わせ</h3>
      <p>希望の鑑定種類や日程についてLINEでご連絡ください</p>
      <div style="margin-top:24px">{line_btn()}</div>
    </div>
    <div class="prose-card mt-l">
      <h3>鑑定の流れ（宿命鑑定の場合）</h3>
      <ol class="flow">
        <li><strong>LINEで希望の鑑定種類を送る</strong></li>
        <li><strong>「対面鑑定」か「オンライン鑑定」を選択し日時を調整する</strong><small>（普段は山梨県甲府市または東京での鑑定が可能です）</small></li>
        <li><strong>事前決済（カードor銀行振込）</strong></li>
        <li><strong>生年月日など必要情報を送信</strong></li>
        <li><strong>メインセッション135分</strong><small>鑑定書を受け取る</small></li>
        <li><strong>アフターフォローセッション45分</strong></li>
      </ol>
      <p class="note" style="margin-top:20px">鑑定の種類によって多少流れが変わります。<br>詳細はLINEにてお問い合わせください。</p>
    </div>
  </div>
</section>
"""
page("contact.html", "お問い合わせ", "ご予約・お問い合わせはLINEで受け付けています。", contact)

print("built", sorted(p.name for p in OUT.glob("*.html")))
