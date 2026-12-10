// Ringbell サイト用 Worker
// - /api/note : note の RSS から新着記事を JSON で返す（1時間キャッシュ）
// - それ以外   : public/ の静的ファイルをそのまま返す
//
// 鑑定の記事だけを出したくなったら、note で「マガジン」を作り、
// FEED_URL を https://note.com/hagi0210/m/<マガジンID>/rss に変える。
const FEED_URL = "https://note.com/hagi0210/rss";
const LIMIT = 3;

const decode = (s) =>
  s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1")
   .replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"')
   .replace(/&#39;|&apos;/g, "'").replace(/&amp;/g, "&").trim();

const pick = (xml, tag) => {
  const m = xml.match(new RegExp(`<${tag}>([\\s\\S]*?)</${tag}>`));
  return m ? decode(m[1]) : "";
};

export function parseFeed(xml, limit = LIMIT) {
  const items = [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].slice(0, limit);
  return items.map(([, it]) => {
    const link = pick(it, "link");
    const d = new Date(pick(it, "pubDate"));
    const date = isNaN(d) ? "" :
      new Intl.DateTimeFormat("ja-JP", { timeZone: "Asia/Tokyo", year: "numeric", month: "2-digit", day: "2-digit" })
        .format(d).replace(/\//g, ".");
    return { title: pick(it, "title"), link: link.startsWith("https://note.com/") ? link : "", date };
  }).filter((x) => x.title && x.link);
}

async function noteApi() {
  try {
    const res = await fetch(FEED_URL, { cf: { cacheTtl: 3600, cacheEverything: true } });
    if (!res.ok) throw new Error(String(res.status));
    const items = parseFeed(await res.text());
    return Response.json({ items }, { headers: { "Cache-Control": "public, max-age=900" } });
  } catch {
    return Response.json({ items: [] }, { status: 502, headers: { "Cache-Control": "no-store" } });
  }
}

// 公開ドメイン。www や workers.dev へのアクセスはここへ 301 でまとめる
const CANONICAL_HOST = "ringbell.jp";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.ringbell.jp" || url.hostname.endsWith(".workers.dev")) {
      url.hostname = CANONICAL_HOST; url.protocol = "https:"; url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === "/api/note") return noteApi();
    return env.ASSETS.fetch(request);
  },
};
