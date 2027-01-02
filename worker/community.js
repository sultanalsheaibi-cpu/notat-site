// Members' comments and contributions on the lexicon. Sign-in with Google (and Apple, once APPLE_CLIENT_ID is set); no passwords, no codes, no client secret.
// Rule (founder, 1 Jan 2027): members only, and nothing is public before review.
const IDP = {
  google: { auth: "https://accounts.google.com/o/oauth2/v2/auth", jwks: "https://www.googleapis.com/oauth2/v3/certs", iss: ["https://accounts.google.com", "accounts.google.com"], type: "id_token", scope: "openid email profile", id: (e) => e.GOOGLE_CLIENT_ID },
  apple: { auth: "https://appleid.apple.com/auth/authorize", jwks: "https://appleid.apple.com/auth/keys", iss: ["https://appleid.apple.com"], type: "code id_token", scope: "name email", id: (e) => e.APPLE_CLIENT_ID },
};
const KINDS = ["comment", "note", "suggest", "edit"], LANGS = ["ar", "en", "fr", "es"], DAY = 864e5, PER_DAY = 10, WRITES = 60, LOGINS = 20, KEEP_REJECTED = 90;
const BACK = /^\/(?:(?:en|fr|es)\/)?(?:lexicon(?:\.html|\/[a-z0-9-]+)?|review)$/;
const json = (o, status = 200, h = {}) => new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-content-type-options": "nosniff", ...h } });
const b64 = (u) => btoa(String.fromCharCode(...new Uint8Array(u))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const un64 = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
const rnd = () => b64(crypto.getRandomValues(new Uint8Array(32)));
const sha = async (s) => b64(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)));
const cookie = (r, n) => (r.headers.get("cookie") || "").split(/; */).find((c) => c.startsWith(n + "="))?.slice(n.length + 1) || "";
// Texts keep their line breaks; names and sources are one line. Invisible characters, direction tricks and stacked marks are dropped.
const clean = (s, max, lines) => {
  s = String(s ?? "").normalize("NFC").replace(/[\u0000-\u0009\u000b-\u001f\u007f-\u009f]/g, " ").replace(lines ? /[\u00ad\u061c\u180e\u200b\u200e\u200f\u202a-\u202e\u2060-\u206f\ufeff\u{e0000}-\u{e007f}]/gu : /[\p{Cf}\p{Default_Ignorable_Code_Point}]/gu, "").replace(/(\p{M}{3})\p{M}+/gu, "$1");
  s = lines ? s.replace(/\n{3,}/g, "\n\n") : s.replace(/\s+/g, " "); return Array.from(s.trim()).slice(0, max).join("");
};
// A display name is a person's name: no organisation, no handle, no number, no link.
const fold = (s) => s.toLowerCase().normalize("NFKD").replace(/[\p{M}\u0640\s.'’`_-]/gu, "").replace(/[أإآٱ]/g, "ا").replace(/ة/g, "ه").replace(/[ىیې]/g, "ي").replace(/[ۆۇۈۋ]/g, "و").replace(/ک/g, "ك").replace(/0/g, "o").replace(/[1|]/g, "l");
const badName = (n) => !/\p{L}/u.test(n) || /[@_/\\<>]|https?:|www\.|\.(?:com|sa|net)\b|[\d٠-٩]{5,}/iu.test(n) || [/\p{sc=Latin}/u, /\p{sc=Cyrillic}/u, /\p{sc=Greek}/u].filter((x) => x.test(n)).length > 1 || /نوتات|notat|لودوري|lodore|^(?:ال)?(?:فريق|اداره|مشرف)|admin|moderator|official/u.test(fold(n));
const empty = (s) => s.replace(/[\p{Cf}\p{Default_Ignorable_Code_Point}\s]/gu, "").length < 3;
const paused = async (env) => !!(await env.DB.prepare("SELECT 1 x FROM settings WHERE k = 'off' AND v = '1'").first());
const today = () => new Date().toISOString().slice(0, 10);
// counts first, then acts; deleting a post or the account does not give the attempts back
const spend = async (env, ident, what, max) => !!(await env.DB.prepare("INSERT INTO quota VALUES (?1,?2,?3,1) ON CONFLICT(ident, day, what) DO UPDATE SET n = n + 1 WHERE n < ?4 RETURNING n").bind(ident, today(), what, max).first());

export async function verify(token, p, aud, nonce, getKeys = async () => (await fetch(p.jwks, { cf: { cacheTtl: 3600 } })).json()) {
  const [h, b, s, extra] = String(token).split("."); if (!s || extra) return null;
  const J = (x) => JSON.parse(new TextDecoder().decode(un64(x))); let head, c;
  try { head = J(h); c = J(b); } catch { return null; }
  if (head.alg !== "RS256") return null;
  const jwk = (await getKeys()).keys.find((k) => k.kid === head.kid && k.kty === "RSA"); if (!jwk) return null;
  const key = await crypto.subtle.importKey("jwk", { kty: "RSA", n: jwk.n, e: jwk.e }, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  if (!(await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, un64(s), new TextEncoder().encode(h + "." + b)))) return null;
  const now = Date.now() / 1000;
  return p.iss.includes(c.iss) && c.aud === aud && c.nonce === nonce && nonce && c.exp > now && c.iat < now + 300 && c.sub ? c : null;
}

async function who(req, env) {
  const t = cookie(req, "__Host-nt"); if (!t) return null;
  return env.DB.prepare("SELECT u.id, u.name, u.ident, u.blocked, u.news, u.email IS NOT NULL AS mail, EXISTS(SELECT 1 FROM reviewers r WHERE r.email = u.email) AS admin FROM sessions s JOIN users u ON u.id = s.uid WHERE s.hash = ? AND s.exp > ?").bind(await sha(t), Date.now()).first();
}
const back = (to, mark) => to + (to.endsWith("/review") ? "" : "#" + mark);

// daily totals without personal data; capped, so a flood of visits cannot use up the free daily writes
const tally = (env, what) => env.DB.prepare("INSERT INTO totals VALUES (?, ?, 1) ON CONFLICT(day, what) DO UPDATE SET n = n + 1 WHERE n < 2000").bind(today(), what).run().catch(() => {});

async function start(name, url, env, req) {
  const p = IDP[name], id = p?.id(env); if (!id) return json({ error: "off" }, 404); // a rough indicator: only sign-ins that begin on our own pages are counted
  const ours = req.headers.get("sec-fetch-site") === "same-origin"; if (ours) await tally(env, "start");
  const to = BACK.test(url.searchParams.get("to") || "") ? url.searchParams.get("to") : "/lexicon.html", state = (ours ? "s" : "x") + rnd(), nonce = rnd();
  const q = new URLSearchParams({ client_id: id, response_type: p.type, response_mode: "form_post", scope: p.scope, redirect_uri: `${url.origin}/api/auth/${name}/done`, state, nonce });
  if (name === "google") q.set("prompt", "select_account");
  return new Response(null, { status: 302, headers: { location: `${p.auth}?${q}`, "cache-control": "no-store", "set-cookie": `__Host-nst=${state}.${nonce}.${encodeURIComponent(to)}; Path=/; Max-Age=600; HttpOnly; Secure; SameSite=None` } });
}
async function done(name, req, env, keys) {
  const [state, nonce, to0] = cookie(req, "__Host-nst").split("."), to1 = decodeURIComponent(cookie(req, "__Host-nst").split(".").slice(2).join(".")), to = to0 && BACK.test(to1) ? to1 : "/lexicon.html";
  const wipe = "__Host-nst=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=None";
  const fail = () => new Response(null, { status: 303, headers: [["location", back(to, "talk-retry")], ["set-cookie", wipe], ["cache-control", "no-store"]] });
  let f; try { f = await req.formData(); } catch { return fail(); }
  if (!state || f.get("state") !== state) return fail();
  const p = IDP[name], c = p?.id(env) && (await verify(f.get("id_token"), p, p.id(env), nonce, keys)); if (!c) return fail();
  const email = c.email && (c.email_verified === true || c.email_verified === "true") ? String(c.email).toLowerCase() : null;
  let nm = c.given_name || c.name || ""; if (!nm && f.get("user")) try { nm = JSON.parse(f.get("user")).name.firstName || ""; } catch {}
  const ident = await sha(`${name}:${c.sub}`); if (!(await spend(env, ident, "login", LOGINS))) return fail();
  const u = await env.DB.prepare("INSERT INTO users (provider, sub, email, name, created, ident, blocked) VALUES (?1,?2,?3,?4,?5,?6, EXISTS(SELECT 1 FROM banned WHERE ident = ?6)) ON CONFLICT(provider, sub) DO UPDATE SET email = ?3 RETURNING id").bind(name, c.sub, email, clean(nm, 40), Date.now(), ident).first();
  if (state[0] === "s") await tally(env, "login");
  const t = rnd();
  await env.DB.batch([env.DB.prepare("DELETE FROM sessions WHERE exp < ?").bind(Date.now()), env.DB.prepare("INSERT INTO sessions VALUES (?,?,?)").bind(await sha(t), u.id, Date.now() + 90 * DAY)]);
  return new Response(null, { status: 303, headers: [["location", back(to, "talk")], ["set-cookie", wipe], ["set-cookie", `__Host-nt=${t}; Path=/; Max-Age=${90 * 86400}; HttpOnly; Secure; SameSite=Lax`], ["cache-control", "no-store"]] });
}

export async function community(req, env, url, keys) {
  const p = url.pathname, m = /^\/api\/auth\/(google|apple)(\/done)?$/.exec(p);
  if (!env.DB) return json({ error: "off" }, 503);
  if (m) return m[2] ? (req.method === "POST" ? done(m[1], req, env, keys) : json({ error: "method" }, 405)) : start(m[1], url, env, req);
  if (req.method === "GET" && p === "/api/talk") {
    const e = url.searchParams.get("e") ?? ""; if (!/^[a-z0-9-]{0,80}$/.test(e)) return json({ error: "entry" }, 400);
    const me = await who(req, env);
    const list = (await env.DB.prepare("SELECT id, name, body, reply, lang, created FROM posts WHERE entry = ? AND status = 'approved' AND kind = 'comment' ORDER BY created DESC LIMIT 100").bind(e).all()).results;
    const mine = me ? (await env.DB.prepare("SELECT id, kind, name, body, reply, src, status, created FROM posts WHERE uid = ? AND entry = ? ORDER BY created DESC LIMIT 30").bind(me.id, e).all()).results : [];
    // everything the member sent, on any page: so they learn what happened to it without e-mail
    const all = me ? (await env.DB.prepare("SELECT id, entry, title, kind, status, reviewed, reply != '' AS replied, CASE WHEN status = 'rejected' THEN reply ELSE '' END AS why FROM posts WHERE uid = ? ORDER BY created DESC LIMIT 30").bind(me.id).all()).results : [];
    const off = await paused(env);
    return json({ off, me: me && { name: me.name, admin: !!me.admin, mail: !!me.mail, news: !!me.news }, by: Object.keys(IDP).filter((k) => IDP[k].id(env)), list, mine, all });
  }
  if (req.method === "GET" && p === "/api/review") {
    const me = await who(req, env); if (!me) return json({ error: "signin" }, 401); if (!me.admin) return json({ error: "reviewers" }, 403);
    const cols = "SELECT p.id, p.entry, p.title, p.lang, p.kind, p.name, p.body, p.src, p.reply, p.status, p.created, p.edited, u.ident AS who, COALESCE(u.blocked, 0) AS blocked, (SELECT GROUP_CONCAT(reason || ':' || n) FROM strikes k WHERE k.ident = u.ident) AS strikes FROM posts p LEFT JOIN users u ON u.id = p.uid WHERE";
    // a report by e-mail carries the number: this opens that one
    if (url.searchParams.has("id")) return json({ one: (await env.DB.prepare(`${cols} p.id = ?`).bind(Number(url.searchParams.get("id")) || 0).first()) || null });
    const s = url.searchParams.get("s"); if (!["pending", "approved", "rejected"].includes(s)) return json({ error: "status" }, 400);
    const n = Object.fromEntries((await env.DB.prepare("SELECT status, COUNT(*) n FROM posts GROUP BY status").all()).results.map((r) => [r.status, r.n]));
    const page = Math.min(Math.max(parseInt(url.searchParams.get("p")) || 0, 0), 1000), rows = (await env.DB.prepare(`${cols} p.status = ? ORDER BY p.created ${s === "pending" ? "ASC" : "DESC"}, p.id LIMIT 31 OFFSET ?`).bind(s, page * 30).all()).results;
    return json({ n, off: await paused(env), more: rows.length > 30, list: rows.slice(0, 30) });
  }
  if (req.method !== "POST") return json({ error: "not found" }, 404);
  // changes: only from our own pages, only as JSON, only for members
  if (req.headers.get("origin") !== url.origin || !(req.headers.get("content-type") || "").startsWith("application/json")) return json({ error: "origin" }, 403);
  const me = await who(req, env); if (!me) return json({ error: "signin" }, 401);
  const raw = await req.text(); if (raw.length > 20000) return json({ error: "long" }, 413);
  let d; try { d = JSON.parse(raw); } catch { d = null; } if (!d || typeof d !== "object") return json({ error: "json" }, 400);
  // leaving, deleting and stopping e-mails are never limited; everything else a member changes counts toward a daily ceiling
  if (Array.from(clean(d.body, 2001, true)).length > 2000) return json({ error: "long" }, 413);
  if (!me.admin && !["/api/logout", "/api/forget", "/api/talk/delete"].includes(p) && !(p === "/api/news" && d.on !== true) && !(await spend(env, me.ident, "write", WRITES))) return json({ error: "limit" }, 429);
  if (p === "/api/talk") {
    if (me.blocked) return json({ error: "blocked" }, 403);
    if (await paused(env)) return json({ error: "off" }, 503);
    const e = String(d.e ?? ""), body = clean(d.body, 2000, true), name = clean(d.name, 40), src = clean(d.src, 500);
    if (!KINDS.includes(d.kind) || !LANGS.includes(d.lang) || !/^[a-z0-9-]{0,80}$/.test(e) || (!e && d.kind === "comment")) return json({ error: "fields" }, 400);
    if (!name) return json({ error: "name" }, 400); if (!me.admin && badName(name)) return json({ error: "badname" }, 400); if (empty(body)) return json({ error: "body" }, 400);
    // the name comes from our own page, not from the sender
    let title = ""; if (e) { const pg = await env.ASSETS.fetch(new Request(`${url.origin}${d.lang === "ar" ? "" : "/" + d.lang}/lexicon/${e}.html`)); if (!pg.ok) return json({ error: "entry" }, 404); title = clean((/<h1[^>]*>([^<]*)/.exec(await pg.text()) || [])[1], 80); }
    if (!(await spend(env, me.ident, "post", PER_DAY))) return json({ error: "limit" }, 429);
    const r = await env.DB.prepare("INSERT INTO posts (uid, entry, lang, kind, name, body, src, created, queued, title) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?8,?9) RETURNING id").bind(me.id, e, d.lang, d.kind, name, body, src, Date.now(), title).first();
    await env.DB.prepare("UPDATE users SET name = ? WHERE id = ?").bind(name, me.id).run();
    return json({ ok: true, id: r.id }, 201);
  }
  if (p === "/api/talk/edit") { // while it waits, or after a refusal: it then goes back to waiting
    const body = clean(d.body, 2000, true); if (empty(body)) return json({ error: "body" }, 400); if (me.blocked) return json({ error: "blocked" }, 403); if (await paused(env)) return json({ error: "off" }, 503);
    const name = clean(d.name, 40); if (name && !me.admin && badName(name)) return json({ error: "badname" }, 400);
    const was = await env.DB.prepare("SELECT status FROM posts WHERE id = ? AND uid = ?").bind(Number(d.id) || 0, me.id).first();
    // sending again after a refusal counts like a new one
    if (was?.status === "rejected" && !(await spend(env, me.ident, "post", PER_DAY))) return json({ error: "limit" }, 429);
    const r = await env.DB.prepare("UPDATE posts SET body = ?, src = ?, edited = edited + 1, queued = CASE WHEN status = 'rejected' THEN ? ELSE queued END, status = 'pending', reply = '', name = COALESCE(NULLIF(?, ''), name) WHERE id = ? AND uid = ? AND status IN ('pending','rejected') RETURNING id").bind(body, clean(d.src, 500), Date.now(), name, Number(d.id) || 0, me.id).first();
    return r ? json({ ok: true }) : json({ error: "late" }, 409);
  }
  if (p === "/api/talk/delete") { const r = await env.DB.prepare("DELETE FROM posts WHERE id = ? AND uid = ? RETURNING id").bind(Number(d.id) || 0, me.id).first(); return r ? json({ ok: true }) : json({ error: "not found" }, 404); }
  // mailing list: only members who said yes, with the time they said it
  if (p === "/api/news") { const on = d.on === true, at = Date.now(); if (on === !!me.news) return json({ ok: true }); await env.DB.batch([env.DB.prepare("UPDATE users SET news = ? WHERE id = ?").bind(on ? at : 0, me.id), env.DB.prepare("INSERT INTO consents (uid, act, lang, wording, at) VALUES (?,?,?,?,?)").bind(me.id, on ? "yes" : "stop", LANGS.includes(d.lang) ? d.lang : "ar", clean(d.wording, 200), at)]); return json({ ok: true }); }
  const out = { "set-cookie": "__Host-nt=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax" };
  if (p === "/api/logout") { await env.DB.prepare("DELETE FROM sessions WHERE hash = ?").bind(await sha(cookie(req, "__Host-nt"))).run(); return json({ ok: true }, 200, out); }
  if (p === "/api/forget") { await env.DB.batch(["DELETE FROM posts WHERE uid = ?", "DELETE FROM sessions WHERE uid = ?", "DELETE FROM consents WHERE uid = ?", "DELETE FROM users WHERE id = ?"].map((q) => env.DB.prepare(q).bind(me.id))); return json({ ok: true }, 200, out); }
  if (p === "/api/review") {
    if (!me.admin) return json({ error: "reviewers" }, 403);
    if (!["approved", "rejected", "pending"].includes(d.status)) return json({ error: "status" }, 400);
    const reply = clean(d.reply, 1000, true); if (d.status === "rejected" && !reply) return json({ error: "reason" }, 400);
    // the reviewer decides on the text and the state they saw: if the writer or another reviewer changed either, nothing happens
    const now = Date.now(), r = await env.DB.prepare("UPDATE posts SET status = ?1, reply = ?2, reviewed = ?3 WHERE id = ?4 AND edited = ?5 AND created = ?6 AND status = ?7 RETURNING queued, uid").bind(d.status, reply, now, Number(d.id) || 0, Number(d.edited) || 0, Number(d.created) || 0, String(d.from ?? "")).first();
    if (!r) return json({ error: "changed" }, 409);
    // the three figures of the standard, kept apart from the posts so deleting a post does not change them
    if (d.from === "pending") { await tally(env, "reviewed"); if (now - r.queued > 2 * DAY) await tally(env, "late"); }
    if (d.from === "approved" && d.status !== "approved") await tally(env, "pulled");
    if (d.status === "rejected") await env.DB.prepare("INSERT INTO strikes SELECT ident, ?1, 1, ?2 FROM users WHERE id = ?3 ON CONFLICT(ident, reason) DO UPDATE SET n = n + 1, at = ?2").bind(["source", "topic", "ad", "hurt", "private", "health", "faith", "copied", "name"].includes(d.why) ? d.why : "other", now, r.uid).run();
    return json({ ok: true });
  }
  if (p === "/api/review/ban") { // by fingerprint, so deleting the post or the account first does not help
    if (!me.admin) return json({ error: "reviewers" }, 403);
    const who = String(d.who ?? ""); if (!/^[\w-]{43}$/.test(who) || await env.DB.prepare("SELECT 1 x FROM users u JOIN reviewers r ON r.email = u.email WHERE u.ident = ?").bind(who).first()) return json({ error: "not found" }, 404);
    await env.DB.batch([d.on === true ? env.DB.prepare("INSERT OR REPLACE INTO banned VALUES (?,?)").bind(who, Date.now()) : env.DB.prepare("DELETE FROM banned WHERE ident = ?").bind(who), env.DB.prepare("UPDATE users SET blocked = ? WHERE ident = ?").bind(d.on === true ? 1 : 0, who)]);
    return json({ ok: true });
  }
  if (p === "/api/review/off") { if (!me.admin) return json({ error: "reviewers" }, 403); await env.DB.prepare("INSERT OR REPLACE INTO settings VALUES ('off', ?)").bind(d.on === true ? "1" : "0").run(); return json({ ok: true }); }
  return json({ error: "not found" }, 404);
}

// Once a day: tell the reviewers if something waits (free: Cloudflare sends at no cost to verified addresses), and drop what we promised not to keep.
export async function daily(env) {
  const now = Date.now(), old = new Date(now - 2 * DAY).toISOString().slice(0, 10);
  await env.DB.batch([env.DB.prepare("DELETE FROM posts WHERE status = 'rejected' AND reviewed < ?").bind(now - KEEP_REJECTED * DAY), env.DB.prepare("DELETE FROM sessions WHERE exp < ?").bind(now), env.DB.prepare("DELETE FROM quota WHERE day < ?").bind(old), env.DB.prepare("DELETE FROM strikes WHERE at < ? AND ident NOT IN (SELECT ident FROM banned)").bind(now - KEEP_REJECTED * DAY)]);
  const w = await env.DB.prepare("SELECT COUNT(*) n, MIN(queued) oldest FROM posts WHERE status = 'pending'").first(); if (!w.n || !env.EMAIL) return w.n;
  const late = now - w.oldest > 2 * DAY, text = `${w.n === 1 ? "مشاركة وحدة تنتظر" : w.n === 2 ? "مشاركتين تنتظر" : w.n <= 10 ? w.n + " مشاركات تنتظر" : w.n + " مشاركة تنتظر"} مراجعتك في معجم نوتات.${late ? " أقدمها لها أكثر من يومين." : ""}`;
  for (const { email } of (await env.DB.prepare("SELECT email FROM reviewers").all()).results) try { await env.EMAIL.send({ from: { email: "s@notat.sa", name: "معجم نوتات" }, to: email, subject: text, text: text + "\nhttps://notat.sa/review", html: `<div dir="rtl" style="text-align:right;font-size:17px;line-height:1.8"><p>${text}</p><p><a href="https://notat.sa/review">افتح شاشة المراجعة</a></p></div>` }); } catch (e) { console.error("review mail", e && e.code); }
  return w.n;
}
