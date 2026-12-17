// 回数券の種類。値段や回数を変えるときはここを書き換える。
// 発行済みの回数券には影響しない（発行時の内容がデータベースに残る）。
//
// よもぎ蒸しの回数券を作るときは、同じ形で1つ足す。例：
//   { code: "y5", title: "よもぎ蒸し 5回券", menu: "よもぎ蒸し", count: 5, price: 00000, months: 3, benefit: "" },
export const TICKET_TYPES = [
  {
    code: "mc5",
    title: "マツヤニ＋クレイ 5回券",
    menu: "マツヤニ＋クレイ",
    count: 5,
    price: 38500,
    months: 3,
    benefit: "",
  },
  {
    code: "mc10",
    title: "マツヤニ＋クレイ 10回券",
    menu: "マツヤニ＋クレイ",
    count: 10,
    price: 66000,
    months: 6,
    // 発行画面で書き換え・削除できる（初期値）
    benefit: "よもぎ蒸しを2,200円で追加できます",
  },
];

// 目標（ダッシュボードに表示）
export const GOALS = {
  activeNow: 100,      // 当面の目標：通っている人数
  activeFinal: 200,    // 最終目標
  monthlyPerPerson: 15000, // 1人あたり月の化粧品購入額
  activeDays: 30,      // 「通っている」＝直近この日数に回数券の利用か化粧品の購入がある
};

// 化粧品（ホームケア）の商品。購入記録の画面にボタンとして並ぶ。
// 金額は Square の商品一覧に出ている金額（税込）。並び順＝画面の並び順。
// main: true の商品は「主力」として一番上に大きく出る。
export const PRODUCTS = [
  { id: "lotion",     name: "ローション",           price: 6050,  main: true },
  { id: "cleansing",  name: "垢取りクレンジング",     price: 6050,  main: true },
  { id: "rege",       name: "ボーンリジェ 究",       price: 11550, main: true },
  { id: "morerich",   name: "モアリッチネローラ",     price: 10450, main: true },
  { id: "beauserum",  name: "ボゥ・セラム",          price: 13200, main: true },

  { id: "soap",       name: "Louis 石鹸",           price: 4400 },
  { id: "uv",         name: "UVヴェール",            price: 4950 },
  { id: "foundation", name: "ファンデーション",       price: 4400 },
  { id: "rizro",      name: "リズロ",               price: 4950 },
  { id: "hairsoap",   name: "ボーンリジェ ヘアソープ", price: 6050 },
  { id: "hairmask",   name: "ボーンリジェ ヘアマスク", price: 6050 },
  { id: "toothpaste", name: "歯磨きログー",          price: 3850 },

  { id: "kestose30",  name: "ケストース 30包",       price: 2862 },
  { id: "kestoseL",   name: "ケストース お得用",      price: 8586 },
  { id: "meale90",    name: "ミ・エール 90粒",       price: 8640 },
  { id: "refre90",    name: "リフレ 90粒",           price: 9720 },
  { id: "refre270",   name: "リフレ 270粒",          price: 25380 },
];
