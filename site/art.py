"""サイト用の線画イラストと図（インラインSVG）。色はC案（墨・朱・淡い朱）"""
INK, ACC, TINT, TINT2 = "#1C1C1C", "#C2412D", "#FBEFEC", "#F4D3CB"
S = f'fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
A = f'fill="none" stroke="{ACC}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'


def svg(inner, vb="0 0 320 240", label=""):
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="art" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" {aria}>{inner}</svg>'


def blob(cx=160, cy=124, r=100):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{TINT}"/>'
            f'<circle cx="{cx + r * .72:.0f}" cy="{cy - r * .62:.0f}" r="{r * .16:.0f}" fill="{TINT2}"/>'
            f'<circle cx="{cx - r * .86:.0f}" cy="{cy + r * .5:.0f}" r="{r * .09:.0f}" fill="{TINT2}"/>')


def person(x, y, s=1.0, acc=False, body=True):
    st = A if acc else S
    fill = TINT2 if acc else "#fff"
    out = f'<circle cx="{x}" cy="{y}" r="{11 * s:.1f}" fill="{fill}" stroke="{ACC if acc else INK}" stroke-width="2.2"/>'
    if body:
        out += f'<path d="M{x - 20 * s:.1f} {y + 40 * s:.1f} q0 -24 {20 * s:.1f} -24 q{20 * s:.1f} 0 {20 * s:.1f} 24" {st}/>'
    return out


def sparkle(x, y, r=7, c=ACC):
    return f'<path d="M{x} {y - r} q1.2 {r - 1.2} {r} {r} q{-r + 1.2} 1.2 {-r} {r} q-1.2 {-r + 1.2} {-r} {-r} q{r - 1.2} -1.2 {r} {-r}z" fill="{c}"/>'


# ---------------------------------------------------------------- ヘッダーイラスト
def biz():  # 経営：グラフと人
    return svg(blob() + f'<rect x="78" y="70" width="150" height="104" rx="8" fill="#fff" {S}/>'
               f'<path d="M96 150 L130 124 L156 136 L204 92" {A}/><circle cx="204" cy="92" r="6" fill="{ACC}"/>'
               f'<path d="M96 160 H212" {S}/><path d="M138 174 v18 M168 174 v18 M120 194 h66" {S}/>'
               + person(250, 118, .9) + person(56, 132, .8, True) + sparkle(238, 62), label="経営のイメージ")


def hr():  # 組織図
    return svg(blob() + person(160, 58, .9, True)
               + f'<path d="M160 104 V122 M100 122 H220 M100 122 V138 M160 122 V138 M220 122 V138" {S}/>'
               + person(100, 152, .8) + person(160, 152, .8) + person(220, 152, .8)
               + f'<rect x="72" y="200" width="176" height="10" rx="5" fill="{TINT2}"/>' + sparkle(250, 70), label="組織と人のイメージ")


def training():  # カードとチーム
    cards = "".join(f'<g transform="rotate({a} 160 180)"><rect x="138" y="70" width="44" height="66" rx="6" fill="{f}" stroke="{INK}" stroke-width="2.2"/></g>'
                    for a, f in [(-24, "#fff"), (-8, "#fff"), (8, TINT2), (24, "#fff")])
    return svg(blob() + cards + f'<circle cx="160" cy="88" r="5" fill="{ACC}"/>' + person(70, 150, .8) + person(250, 150, .8, True)
               + f'<path d="M110 200 H210" {S}/>', label="研修のイメージ")


def fork():  # 個人か企業か
    return svg(blob() + person(160, 150, .9)
               + f'<path d="M160 132 V112 M160 112 Q160 92 118 84 M160 112 Q160 92 202 84" {A}/><path d="M124 78 l-8 6 l10 4 M196 78 l8 6 l-10 4" {A}/>'
               + f'<path d="M72 92 l22 -20 l22 20 v28 h-44z" fill="#fff" {S}/><rect x="88" y="100" width="12" height="20" fill="{TINT2}" stroke="{INK}" stroke-width="2"/>'
               + f'<rect x="208" y="52" width="44" height="68" rx="3" fill="#fff" {S}/>'
               + "".join(f'<rect x="{x}" y="{y}" width="8" height="8" fill="{TINT2}"/>' for x in (216, 236) for y in (62, 80, 98)),
               label="個人と会社の分かれ道")


def naming():  # 筆と名札
    return svg(blob() + f'<rect x="96" y="48" width="80" height="150" rx="4" fill="#fff" {S}/>'
               f'<path d="M136 74 v24 M124 110 h24 M136 110 v40 M126 162 q10 10 20 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
               f'<circle cx="136" cy="184" r="5" fill="{ACC}"/>'
               f'<path d="M232 44 L188 170" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M188 170 l-6 22 l16 -16z" fill="{INK}"/>'
               f'<path d="M226 60 l12 4" {A}/>' + sparkle(222, 120) + sparkle(76, 80, 5), label="名付けのイメージ")


def company():  # 看板・社名
    return svg(blob() + f'<rect x="70" y="66" width="180" height="70" rx="6" fill="#fff" {S}/>'
               f'<path d="M96 92 h58 M96 110 h90" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="222" cy="101" r="12" fill="{ACC}"/>'
               f'<path d="M100 136 v58 M220 136 v58 M80 196 h160" {S}/>' + person(262, 160, .7, True) + sparkle(84, 50), label="会社名のイメージ")


def baby():  # 赤ちゃんと星
    return svg(blob() + f'<circle cx="160" cy="122" r="46" fill="#fff" {S}/>'
               f'<path d="M140 122 h.1 M180 122 h.1" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
               f'<path d="M148 142 q12 10 24 0" {S}/><circle cx="132" cy="138" r="7" fill="{TINT2}"/><circle cx="188" cy="138" r="7" fill="{TINT2}"/>'
               f'<path d="M160 76 q-14 -14 0 -22" {S}/>' + sparkle(232, 70, 9) + sparkle(84, 84, 6) + sparkle(246, 170, 5)
               + f'<path d="M112 196 q48 20 96 0" {A}/>', label="赤ちゃんの名付けのイメージ")


def timing():  # 12年の輪と天中殺
    import math
    segs = []
    for i in range(12):
        a0, a1 = math.radians(i * 30 - 90 + 2), math.radians((i + 1) * 30 - 90 - 2)
        r1, r2 = 62, 86
        p = [(160 + r2 * math.cos(a0), 124 + r2 * math.sin(a0)), (160 + r2 * math.cos(a1), 124 + r2 * math.sin(a1)),
             (160 + r1 * math.cos(a1), 124 + r1 * math.sin(a1)), (160 + r1 * math.cos(a0), 124 + r1 * math.sin(a0))]
        f = ACC if i in (10, 11) else "#fff"
        segs.append(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f} A{r2} {r2} 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f} L{p[2][0]:.1f} {p[2][1]:.1f} A{r1} {r1} 0 0 0 {p[3][0]:.1f} {p[3][1]:.1f}Z" fill="{f}" stroke="{INK}" stroke-width="1.8"/>')
    return svg(blob(r=108) + "".join(segs) + f'<circle cx="160" cy="124" r="40" fill="#fff" {S}/><path d="M160 102 V124 L176 134" {S}/>'
               + sparkle(258, 50), label="12年の巡りのイメージ")


def techo():  # 手帳
    grid = "".join(f'<rect x="{150 + c * 16}" y="{92 + r * 16}" width="11" height="11" rx="2" fill="{ACC if (r, c) in ((1, 2), (3, 4)) else TINT2}"/>' for r in range(5) for c in range(6))
    return svg(blob() + f'<rect x="58" y="62" width="208" height="140" rx="8" fill="#fff" {S}/><path d="M162 62 V202" {S}/>'
               f'<path d="M78 92 h62 M78 112 h50 M78 132 h62 M78 152 h40" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
               f'<path d="M150 80 h96" {S}/>' + grid.replace('x="150', 'x="174').replace('x="166', 'x="190') + sparkle(258, 52)
               + f'<path d="M100 50 v24 M224 50 v24" {S}/>', label="手帳のイメージ")


def personal():  # 対話
    return svg(blob() + person(110, 130, 1.0, True) + person(214, 130, 1.0)
               + f'<path d="M132 60 h72 a12 12 0 0 1 12 12 v22 a12 12 0 0 1 -12 12 h-46 l-12 12 v-12 h-14 a12 12 0 0 1 -12 -12 v-22 a12 12 0 0 1 12 -12z" fill="#fff" {S}/>'
               + sparkle(168, 83, 9) + f'<path d="M80 196 h164" {S}/>', label="対話のイメージ")


def place():  # 地図ピン
    return svg(blob() + f'<path d="M60 188 l50 -26 l50 20 l50 -24 l50 22" {S}/><path d="M110 162 v-0 M160 182" {S}/>'
               f'<path d="M160 156 c-30 -34 -40 -52 -40 -70 a40 40 0 0 1 80 0 c0 18 -10 36 -40 70z" fill="#fff" {S}/>'
               f'<circle cx="160" cy="86" r="14" fill="{ACC}"/>' + sparkle(236, 62) + sparkle(84, 96, 5), label="場所のイメージ")


def contact():  # 吹き出しとスマホ
    return svg(blob() + f'<rect x="132" y="50" width="76" height="138" rx="12" fill="#fff" {S}/><path d="M160 176 h20" {S}/>'
               f'<rect x="64" y="78" width="90" height="40" rx="14" fill="{TINT2}" stroke="{INK}" stroke-width="2.2"/><path d="M80 98 h56" {S}/>'
               f'<rect x="186" y="116" width="82" height="40" rx="14" fill="{ACC}"/><path d="M202 136 h50" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>'
               + sparkle(250, 70), label="LINEでのご相談のイメージ")


def profile():
    return svg(blob() + person(124, 104, 1.3, True) + person(206, 112, 1.15)
               + sparkle(250, 64) + f'<path d="M78 200 h164" {S}/>', label="鑑定士のイメージ")


HEAD_ART = {
    "business/index.html": biz, "business/why/index.html": biz, "business/consulting/index.html": biz,
    "business/hr/index.html": hr, "business/training/index.html": training,
    "business/personal-or-business/index.html": fork,
    "naming/index.html": naming, "naming/company/index.html": company, "naming/baby/index.html": baby,
    "timing/index.html": timing, "techo/index.html": techo, "personal/index.html": personal,
    "area/yamanashi/index.html": place, "area/daikanyama/index.html": place, "contact/index.html": contact,
    "profile/index.html": profile,
}


# ---------------------------------------------------------------- 本文の図
def venn():
    c = [(118, 96, "誰が"), (202, 96, "どの役割で"), (160, 166, "いつ")]
    out = "".join(f'<circle cx="{x}" cy="{y}" r="62" fill="{f}" fill-opacity=".55" stroke="{INK}" stroke-width="2"/>' for (x, y, _), f in zip(c, (TINT2, TINT, TINT2)))
    out += "".join(f'<text x="{x + dx}" y="{y + dy}" text-anchor="middle" class="t">{t}</text>' for (x, y, t), (dx, dy) in zip(c, ((-22, -8), (22, -8), (0, 34))))
    out += f'<circle cx="160" cy="120" r="20" fill="{ACC}"/><text x="160" y="125" text-anchor="middle" class="tw">結果</text>'
    return svg(out, "0 0 320 240", "誰が・どの役割で・いつ、の3つが重なるところで結果が分かれる図")


def wave():
    path = "M20 120 C70 40, 110 40, 160 120 S250 200, 300 120"
    return svg(f'<path d="M20 120 H300" stroke="#DDD" stroke-width="2" stroke-dasharray="4 6"/>'
               f'<path d="{path}" fill="none" stroke="{ACC}" stroke-width="4" stroke-linecap="round"/>'
               f'<circle cx="90" cy="60" r="7" fill="{ACC}"/><circle cx="230" cy="180" r="7" fill="#fff" stroke="{ACC}" stroke-width="3"/>'
               f'<text x="90" y="22" text-anchor="middle" class="t">攻めどき</text><text x="90" y="40" text-anchor="middle" class="s">大きく動く</text>'
               f'<text x="230" y="212" text-anchor="middle" class="t">守りどき</text><text x="230" y="230" text-anchor="middle" class="s">土台を固める</text>',
               "0 0 320 240", "攻めどきと守りどきが波のように巡る図")


def three_times():
    big = "".join(f'<rect x="{20 + i * 56}" y="40" width="52" height="26" rx="4" fill="{ACC if i == 2 else TINT2}"/>' for i in range(5))
    big += '<text x="20" y="30" class="t">大運</text><text x="300" y="30" text-anchor="end" class="s">10年ごとに切り替わる</text>'
    yr = "".join(f'<rect x="{20 + i * 23.5:.1f}" y="112" width="20" height="22" rx="3" fill="{ACC if i == 5 else TINT2}"/>' for i in range(12))
    yr += '<text x="20" y="102" class="t">年運</text><text x="300" y="102" text-anchor="end" class="s">1年ごとの流れ</text>'
    tc = "".join(f'<rect x="{20 + i * 23.5:.1f}" y="184" width="20" height="22" rx="3" fill="{ACC if i in (10, 11) else "#fff"}" stroke="{INK}" stroke-width="1.5"/>' for i in range(12))
    tc += '<text x="20" y="174" class="t">天中殺</text><text x="300" y="174" text-anchor="end" class="s">12年のうち2年</text>'
    return svg(big + yr + tc, "0 0 320 220", "大運・年運・天中殺の3つの時間の図")


def flow_cycle():
    """手帳：12カ月"""
    m = "".join(f'<g><rect x="{12 + (i % 6) * 50}" y="{20 + (i // 6) * 62}" width="44" height="50" rx="6" fill="{ACC if i in (3, 9) else TINT}" stroke="{INK}" stroke-width="1.5"/>'
                f'<text x="{34 + (i % 6) * 50}" y="{50 + (i // 6) * 62}" text-anchor="middle" class="{"tw" if i in (3, 9) else "s"}">{i + 1}月</text></g>' for i in range(12))
    return svg(m, "0 0 320 150", "12カ月それぞれのテーマを読み解くイメージ")


def translate():
    """教科書 → 翻訳 → 行動"""
    def box(x, f, t1, l1, l2, light=False):
        c1, c2 = ("tw", "tw2") if light else ("t", "s2")
        return (f'<rect x="{x}" y="20" width="100" height="120" rx="12" fill="{f}" stroke="{INK}" stroke-width="2"/>'
                f'<text x="{x + 50}" y="66" text-anchor="middle" class="{c1}">{t1}</text>'
                f'<text x="{x + 50}" y="96" text-anchor="middle" class="{c2}">{l1}</text>'
                f'<text x="{x + 50}" y="114" text-anchor="middle" class="{c2}">{l2}</text>')
    arr = lambda x: f'<path d="M{x} 80 h16 m-7 -7 l7 7 l-7 7" fill="none" stroke="{ACC}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(box(4, "#fff", "教科書", "古い中国の", "表現") + arr(110) + box(130, ACC, "翻訳", "人と向き合って", "きた経験", True)
               + arr(236) + box(256, TINT, "行動", "いまの仕事・", "関わり方"),
               "0 0 360 160", "算命学の教科書を、人と向き合ってきた経験で翻訳し、いまの行動に落とし込む図")


def nature():  # 自然思想：太陽・木・水
    return svg(blob() + f'<circle cx="214" cy="74" r="22" fill="{ACC}"/>'
               + "".join(f'<path d="M{214 + 32 * c:.0f} {74 + 32 * s:.0f} l{8 * c:.0f} {8 * s:.0f}" {A}/>' for c, s in [(1, 0), (-1, 0), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)])
               + f'<path d="M118 196 V128" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
               f'<circle cx="118" cy="104" r="34" fill="#fff" {S}/><circle cx="100" cy="120" r="20" fill="{TINT2}"/>'
               f'<path d="M62 198 q24 -12 48 0 t48 0 t48 0 t48 0" {S}/><path d="M86 214 q24 -12 48 0 t48 0 t48 0" {A}/>',
               label="自然のイメージ")


HEAD_ART["sanmeigaku/index.html"] = nature


def equation():
    def b(x, w, t, sub, f, cls="t"):
        return (f'<rect x="{x}" y="34" width="{w}" height="64" rx="12" fill="{f}" stroke="{INK}" stroke-width="2"/>'
                f'<text x="{x + w / 2}" y="73" text-anchor="middle" class="{cls}">{t}</text>'
                + (f'<text x="{x + w / 2}" y="122" text-anchor="middle" class="s">{sub}</text>' if sub else ""))
    op = lambda x, s: f'<text x="{x}" y="74" text-anchor="middle" class="op">{s}</text>'
    return svg('<path d="M10 22 v-6 h178 v6" fill="none" stroke="#999" stroke-width="1.5"/><text x="99" y="12" text-anchor="middle" class="s">変えられないもの</text>'
               + op(10, "(") + b(20, 70, "宿命", "", "#fff") + op(104, "＋") + b(118, 70, "環境", "", "#fff") + op(198, ")")
               + op(214, "×") + b(228, 76, "生き方", "変えられるもの", TINT2) + op(318, "＝") + b(332, 76, "運勢", "", ACC, "tw"),
               "0 0 420 140", "（宿命＋環境）×生き方＝運勢 の図")


def gogyo():
    import math
    names = ["木", "火", "土", "金", "水"]
    pts = [(160 + 78 * math.cos(math.radians(-90 + i * 72)), 112 + 78 * math.sin(math.radians(-90 + i * 72))) for i in range(5)]
    ring = f'<circle cx="160" cy="112" r="78" fill="none" stroke="{TINT2}" stroke-width="6"/>'
    dots = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="28" fill="{ACC if i == 0 else "#fff"}" stroke="{INK}" stroke-width="2"/>'
                   f'<text x="{x:.0f}" y="{y + 7:.0f}" text-anchor="middle" class="{"big w" if i == 0 else "big"}">{n}</text>' for i, ((x, y), n) in enumerate(zip(pts, names)))
    return svg(ring + dots, "0 0 320 224", "自然界を木・火・土・金・水の5つの要素でとらえる陰陽五行の図")


def family():
    cx, cy = 200, 150
    ring = lambda r, f: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="{INK}" stroke-width="1.5"/>'
    lab = lambda dx, dy, t, c="s": f'<text x="{cx + dx}" y="{cy + dy}" text-anchor="middle" class="{c}">{t}</text>'
    return svg(ring(136, "#fff") + ring(72, TINT) + f'<circle cx="{cx}" cy="{cy}" r="28" fill="{ACC}"/>' + lab(0, 5, "自分", "tw")
               + lab(0, -42, "両親") + lab(-42, 30, "配偶者") + lab(42, 30, "子")
               + lab(0, -100, "祖父母") + lab(-102, 5, "兄弟姉妹") + lab(104, -3, "子の") + lab(104, 13, "配偶者") + lab(0, 108, "先祖全般")
               + f'<rect x="96" y="300" width="14" height="14" rx="3" fill="{TINT}" stroke="{INK}" stroke-width="1.2"/><text x="116" y="312" class="s">大きな影響を受ける人物</text>'
               + f'<rect x="96" y="322" width="14" height="14" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.2"/><text x="116" y="334" class="s">影響を受ける人物</text>',
               "0 0 400 344", "自分を中心に、両親・配偶者・子、その外側に祖父母・兄弟姉妹・子の配偶者・先祖が影響し合う図")


def books():  # 読みもの
    return svg(blob() + f'<rect x="86" y="70" width="70" height="120" rx="4" fill="#fff" {S}/><rect x="164" y="70" width="70" height="120" rx="4" fill="{TINT2}" stroke="{INK}" stroke-width="2.2"/>'
               f'<path d="M98 96 h46 M98 114 h46 M98 132 h34 M176 96 h46 M176 114 h40" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
               f'<path d="M80 196 h160" {S}/>' + sparkle(244, 62) + f'<circle cx="199" cy="150" r="12" fill="{ACC}"/>', label="読みもののイメージ")


HEAD_ART["learn/index.html"] = books
