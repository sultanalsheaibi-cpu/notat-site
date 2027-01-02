import { community, daily } from "./community.js";
// Exact files are served by Cloudflare before this code runs. This keeps the addresses the site already uses:
// Entry pages have one address: /lexicon/kadi.html moves to /lexicon/kadi for good (the same pages were listed twice in Google).
// /lexicon/kadi -> lexicon/kadi.html, / and /lisan/ -> index.html, /lisan -> /lisan/, anything else -> 404.
const page = async (request, env, path) => {
  const url = new URL(request.url); url.pathname = path; url.search = "";
  const r = await env.ASSETS.fetch(new Request(url, request));
  return r.ok || r.status === 304 ? r : null;
};
export default {
  async scheduled(event, env, ctx) { if (env.DB) ctx.waitUntil(daily(env)); },
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.notat.sa") { url.hostname = "notat.sa"; return Response.redirect(url, 301); }
    const p = url.pathname;
    if (p.startsWith("/api/")) return community(request, env, url);
    const old = /^((?:\/(?:en|fr|es))?\/lexicon\/[a-z0-9-]+)\.html$/.exec(p);
    if (old && (await page(new Request(request.url), env, p))) { url.pathname = old[1]; return Response.redirect(url, 301); }
    if (p.endsWith("/")) { const r = await page(request, env, p + "index.html"); if (r) return r; }
    else if (!/\.[a-z0-9]{2,5}$/i.test(p)) {
      const r = await page(request, env, p + ".html"); if (r) return r;
      const d = await page(new Request(request.url), env, p + "/index.html");
      if (d) { url.pathname = p + "/"; return Response.redirect(url, 301); }
    }
    return new Response("404", { status: 404, headers: { "content-type": "text/plain; charset=utf-8" } });
  },
};
