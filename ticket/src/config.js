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
