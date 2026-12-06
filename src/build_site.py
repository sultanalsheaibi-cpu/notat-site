import pathlib, json, re
src = pathlib.Path('/home/claude/site2/build_c.py').read_text(encoding='utf-8').split("pages = {")[0]
exec(src)

SOC=[("إنستغرام","https://www.instagram.com/notatpodcast"),("X","https://x.com/Notatpodcast"),("يوتيوب","https://www.youtube.com/@NotatPodcast"),("سناب","https://www.snapchat.com/add/notatpodcast"),("تيك توك","https://www.tiktok.com/@notat_podcast"),("لنكدإن","https://www.linkedin.com/company/نوتات-notat")]
FOOT = f'''<footer id="contact"><div class="wrap">
<div class="row"><div>{logo("#F4EDE4",150)}<p class="r" style="font-size:26px;margin:18px 0 0">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</p></div>
<div style="min-width:260px"><p style="font-weight:700;margin:0 0 8px">القائمة البريدية</p><p style="margin:0 0 12px;opacity:.85">مبادرات نوتات وأخبارها في بريدك</p>
<form onsubmit="event.preventDefault()" style="display:flex;gap:8px"><label class="sr" for="em">بريدك</label><input id="em" type="email" placeholder="بريدك الإلكتروني" style="flex:1;min-height:48px;border-radius:999px;border:1.5px solid var(--w);background:transparent;color:var(--w);padding:0 18px;font:inherit"><button class="btn light" type="submit">اشترك</button></form></div></div>
<div class="fz fA"><div class="fbar"><ul class="fsoc"><li><a href="https://www.instagram.com/notatpodcast" aria-label="إنستغرام" title="إنستغرام"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg></a></li><li><a href="https://x.com/Notatpodcast" aria-label="X" title="X"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M14.234 10.162 22.977 0h-2.072l-7.591 8.824L7.251 0H.258l9.168 13.343L.258 24H2.33l8.016-9.318L16.749 24h6.993zm-2.837 3.299-.929-1.329L3.076 1.56h3.182l5.965 8.532.929 1.329 7.754 11.09h-3.182z"/></svg></a></li><li><a href="https://www.youtube.com/@NotatPodcast" aria-label="يوتيوب" title="يوتيوب"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg></a></li><li><a href="https://www.snapchat.com/add/notatpodcast" aria-label="سناب" title="سناب"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12.206.793c.99 0 4.347.276 5.93 3.821.529 1.193.403 3.219.299 4.847l-.003.06c-.012.18-.022.345-.03.51.075.045.203.09.401.09.3-.016.659-.12 1.033-.301.165-.088.344-.104.464-.104.182 0 .359.029.509.09.45.149.734.479.734.838.015.449-.39.839-1.213 1.168-.089.029-.209.075-.344.119-.45.135-1.139.36-1.333.81-.09.224-.061.524.12.868l.015.015c.06.136 1.526 3.475 4.791 4.014.255.044.435.27.42.509 0 .075-.015.149-.045.225-.24.569-1.273.988-3.146 1.271-.059.091-.12.375-.164.57-.029.179-.074.36-.134.553-.076.271-.27.405-.555.405h-.03c-.135 0-.313-.031-.538-.074-.36-.075-.765-.135-1.273-.135-.3 0-.599.015-.913.074-.6.104-1.123.464-1.723.884-.853.599-1.826 1.288-3.294 1.288-.06 0-.119-.015-.18-.015h-.149c-1.468 0-2.427-.675-3.279-1.288-.599-.42-1.107-.779-1.707-.884-.314-.045-.629-.074-.928-.074-.54 0-.958.089-1.272.149-.211.043-.391.074-.54.074-.374 0-.523-.224-.583-.42-.061-.192-.09-.389-.135-.567-.046-.181-.105-.494-.166-.57-1.918-.222-2.95-.642-3.189-1.226-.031-.063-.052-.15-.055-.225-.015-.243.165-.465.42-.509 3.264-.54 4.73-3.879 4.791-4.02l.016-.029c.18-.345.224-.645.119-.869-.195-.434-.884-.658-1.332-.809-.121-.029-.24-.074-.346-.119-1.107-.435-1.257-.93-1.197-1.273.09-.479.674-.793 1.168-.793.146 0 .27.029.383.074.42.194.789.3 1.104.3.234 0 .384-.06.465-.105l-.046-.569c-.098-1.626-.225-3.651.307-4.837C7.392 1.077 10.739.807 11.727.807l.419-.015h.06z"/></svg></a></li><li><a href="https://www.tiktok.com/@notat_podcast" aria-label="تيك توك" title="تيك توك"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"/></svg></a></li><li><a href="https://www.linkedin.com/company/نوتات-notat" aria-label="لنكدإن" title="لنكدإن"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.75h4v11H3v-11Zm6.5 0h3.8v1.6h.06c.53-.95 1.84-1.95 3.78-1.95 4.04 0 4.86 2.5 4.86 5.75v5.6h-4v-4.96c0-1.18-.02-2.7-1.7-2.7-1.7 0-1.96 1.28-1.96 2.6v5.06h-3.84v-11Z"/></svg></a></li></ul><a class="fmail" href="mailto:s@notat.sa"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg><span>s@notat.sa</span></a></div><div class="fmeta"><span>© 2026 نوتات، منصة عطرية ثقافية</span><a class="fspon" href="/lodore/">برعاية لودوريه</a></div></div>
</div></footer>'''

import os
D = lambda n: json.load(open(os.environ.get('NOTAT_DATA','/home/claude/site2/data')+f'/{n}.json', encoding='utf-8'))
films, pod, ingv, comm, news, bull, moms = D('films'), D('podcast'), D('ingredients'), D('community'), D('news'), D('bulletin'), D('moments')
MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
def dt(s): y,m,d = s.split('-'); return f'{int(d)} {MONTHS[int(m)-1]} {y}'
YT = lambda i: f'https://www.youtube.com/watch?v={i}'
CH = 'https://www.youtube.com/@NotatPodcast'

# initiatives: key, name, short, page, bg, fg, cover image, count label
INIT = [("film","الأفلام الوثائقية","الأفلام","films.html","--k","--o","distill.jpg", f"{len(films)} فيلم" if films else "قريبًا"),
        ("pod","بودكاست نوتات","البودكاست","podcast.html","--b","--o","mabkhara.jpg", f"{len(pod)} حلقات" if pod else "قريبًا"),
        ("comm","مجتمع نوتات","المجتمع","community.html","--d","--o","hands_vial.jpg", f"{len(comm)} لقاء" if comm else "قريبًا"),
        ("news","أخبار نوتات","الأخبار","news.html","--w","--o","hero_rose.jpg", "يومية" if news else "قريبًا"),
        ("ing","مكونات نوتات","المكوّنات","ingredients.html","--o","--w","pat_rose.jpg", f"{len(ingv)} حلقات" if ingv else "قريبًا"),
        ("bull","النشرة الاقتصادية","النشرة","bulletin.html","--m","--w","pat_oud.jpg", f"العدد {len(bull)}" if bull else "قريبًا"),
        ("mom","لحظات مفصلية","لحظات مفصلية","moments.html","--o","--p","hero_oud.jpg", f"{len(moms)} مقالات" if moms else "قريبًا"),
        ("lisan","لسان معتسال","لسان معتسال","lisan.html","--p","--o","najd_door.jpg","المنتج الأول")]
IK = {k:(n,s,p,bg,fg,img,c) for k,n,s,p,bg,fg,img,c in INIT}
NAV = [("عن نوتات","about.html"),("مجتمع نوتات","community.html"),("الأفلام","films.html"),("البودكاست","podcast.html"),("سلسلة مكونات عطرية","ingredients.html"),("الأخبار","news.html"),("النشرة الاقتصادية","bulletin.html"),("مقالات","moments.html"),("لسان معتسال","lisan.html")]

def navx(cur=""):
    li = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for t,h in NAV)
    return f'''<div class="wrap nav"><a href="index.html" aria-label="نوتات، الرئيسية">{logo("#353524",104)}</a>
<nav class="dnav" aria-label="القائمة الرئيسية"><ul>{li}</ul></nav>
<details class="mnav"><summary aria-label="فتح القائمة"><span class="bars" aria-hidden="true"></span>القائمة</summary><nav aria-label="القائمة على الجوال"><ul>{li}</ul></nav></details></div>'''

CSS2 = CSS + '''
.nav ul{gap:18px;font-size:15px}
.grid6.g4{grid-template-columns:repeat(4,minmax(0,1fr))}.g4 .cover .w{font-size:40px}
@media (max-width:1100px){.grid6.g4{grid-template-columns:repeat(2,minmax(0,1fr))}}
.art{max-width:760px;margin:0 auto}.art .kicker{font-weight:700;color:var(--m)}.art h1{font-family:R,serif;font-weight:400;font-size:clamp(44px,6vw,80px);line-height:1.3;margin:10px 0}.art .dek{font-size:clamp(20px,2vw,24px);line-height:1.6}.art .by{border-block:1px solid var(--b);padding:12px 0;font-size:15px;display:flex;gap:18px;flex-wrap:wrap}.art figure{margin:34px 0}.art figure img{border-radius:24px;width:100%}.art figcaption{font-size:15px;color:var(--m);margin-top:8px}.art .body p{font-size:19px;line-height:1.9}.art .pull{font-family:R,serif;font-size:clamp(28px,3vw,38px);line-height:1.5;border-inline-start:3px solid var(--p);padding-inline-start:20px;margin:34px 0}.ph{background:var(--d);border-radius:6px;padding:0 6px;color:var(--m)}
@media (max-width:1399px){.dnav{display:none}.mnav{display:block}.mnav[open]{width:100%}.mnav[open] summary{float:left}}
.cover.wbg{border:1.5px solid var(--o)}
.feat{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:40px;align-items:center;border-top:2px solid var(--o);padding:34px 0}
.feat:first-of-type{border-top:0}
.thumb{position:relative;display:block;border-radius:24px;overflow:hidden}
.thumb img{width:100%;aspect-ratio:16/9;object-fit:cover}
.thumb .play{position:absolute;inset:auto auto 16px 16px;display:inline-flex;align-items:center;gap:8px;background:var(--w);color:var(--o);border-radius:999px;padding:8px 16px;font-weight:700;font-size:15px}
.thumb .play::before{content:"";border-inline-start:11px solid currentColor;border-block:7px solid transparent;transform:scaleX(-1)}
.thumb:focus-visible{outline:3px solid var(--o);outline-offset:4px}
.meta{font-size:15px;color:var(--m);font-weight:700;margin:0}
.feat h2,.feat h3{font-family:R,serif;font-weight:400;line-height:1.35;margin:8px 0 10px}
.feat h2{font-size:clamp(36px,4vw,54px)}.feat h3{font-size:clamp(30px,3vw,40px)}
.guest{background:var(--d);border-radius:20px;padding:14px 18px;margin:12px 0}
.guest b{display:block}
.empty{background:var(--d);border-radius:28px;padding:48px 40px;text-align:center;max-width:820px;margin:0 auto}
.empty ul{list-style:none;padding:0;margin:22px 0 0;display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.empty li{background:var(--w);border-radius:999px;padding:6px 16px;font-weight:700;font-size:15px}
.tbl{width:100%;border-collapse:collapse;font-size:16px}
.tbl th{text-align:start;border-bottom:2px solid var(--o);padding:10px 8px}
.tbl td{border-bottom:1px solid var(--b);padding:12px 8px}
.ytl{display:inline-flex;align-items:center;gap:8px;font-weight:700}
@media (max-width:900px){.feat{grid-template-columns:minmax(0,1fr);gap:20px}.empty{padding:32px 20px}}
'''

def buildx(cur, main):
    h = page_raw('', CSS2, f'<header>{navx(cur)}</header>', main)
    return finish(h).replace('</body>', JS+'</body>')
def head(k, word, lead):
    n,s,p,bg,fg,img,c = IK[k]
    bd = ';border:1.5px solid var(--o)' if bg=='--w' else ''
    return f'<section class="phead"><div class="wrap"><span class="cap" style="background:var({bg});color:var({fg}){bd}">{n}</span><p class="w">{word}</p><p class="lead">{lead}</p></div></section>'
def thumb(yid, alt):
    return f'<a class="thumb" href="{YT(yid)}" target="_blank" rel="noopener"><img src="{A}yt/{yid}.jpg" alt="{alt}" loading="lazy"><span class="play">شاهد على يوتيوب</span></a>'
def empty(title, fields, note):
    lis = ''.join(f'<li>{f}</li>' for f in fields)
    return f'<div class="empty rv"><p class="r" style="font-size:38px;margin:0">{title}</p><p>{note}</p><ul aria-label="محتوى كل عنصر">{lis}</ul></div>'

def cover2(k):
    n,s,p,bg,fg,img,c = IK[k]
    cls = 'cover rv wbg' if bg=='--w' else 'cover rv'
    return f'<a class="{cls}" href="{p}" style="background:var({bg});color:var({fg})"><div class="top"><span>{n}</span><span class="cap" style="background:var(--w);color:var(--o)">{c}</span></div><img src="{A}{img}" alt=""><p class="w">{s}</p></a>'
def legend2():
    out=''
    for k,n,s,p,bg,fg,img,c in INIT:
        bd = ';border:1.5px solid var(--o)' if bg=='--w' else ''
        out += f'<a href="{p}" style="background:var({bg});color:var({fg}){bd}">{n}</a>'
    return f'<div class="legend">{out}</div>'

def home():
    latest = pod[0]
    main = f'''
<section class="hero"><div class="wrap"><span class="cap" style="background:var(--d)">منصة عطرية ثقافية</span>
<p class="w">نوتات</p>
<h1>خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p class="lead hlead">نوتات منصة إعلامية معرفية تُعنى بثقافة العطور والعود، وتقدّم قصصها ومعارفها عبر اللقاءات والحوارات والأفلام الوثائقية.</p>
<nav class="ipills" aria-label="مبادرات نوتات">{''.join(f'<a class="ipill" href="{IK[k][2]}" style="background:var({IK[k][3]});color:var({IK[k][4]})">{dict((h,t) for t,h in NAV)[IK[k][2]]}</a>' for k in ["comm","film","pod","ing","news","bull","mom","lisan"])}</nav>
<p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn" href="#initiatives">اكتشف المبادرات</a><a class="btn ghost" href="about.html">عن نوتات</a></p></div></section>
<section class="sec" id="initiatives" style="padding-top:10px"><div class="wrap"><span class="cap" style="background:var(--d)">المبادرات</span><h2 class="h2" style="margin-top:14px">مبادرات نوتات، كل وحدة بلونها</h2><p class="lead">أفلام وثائقية، وبودكاست، ولقاءات المجتمع، وأخبار يومية، ومقاطع المكوّنات، ونشرة اقتصادية، ومقالات «لحظات مفصلية»، ولسان معتسال.</p>{legend2()}
<div class="grid6 g4">{''.join(cover2(k) for k in ["film","pod","comm","news","ing","bull","mom","lisan"])}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="feat rv" style="border-top:2px solid var(--o)">{thumb(latest["yt"], latest["guest"])}<div><p class="meta">أحدث حلقة · {dt(latest["date"])}</p><h2>{latest["guest"]}</h2><p>{latest["topic"]}</p><a class="btn ghost" href="podcast.html">كل الحلقات</a></div></div></div></section>
<section class="sec" id="lisan" style="background:var(--p)"><div class="wrap split"><div class="rv"><span class="cap" style="background:var(--o);color:var(--w)">منتجنا الأول · قريبًا</span><div style="margin-top:26px">{LISAN_DICT.replace("مدخل من المعجم · مثال توضيحي","نوتات · المنتج الأول")}</div>{stats_html()}<p style="margin-top:30px"><a class="btn" href="lisan.html">صفحة لسان معتسال</a></p></div><img class="rv" src="{A}najd_door.jpg" alt="باب نجدي ملوّن في جدار طين" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec q"><div class="wrap"><span class="cap" style="background:var(--w)">السؤال الكبير</span><h2 style="margin-top:20px">وش أول ذكرى عطرية في طفولتك؟</h2><form onsubmit="event.preventDefault()"><label class="sr" for="ans">جوابك</label><input id="ans" placeholder="اكتب ذكرتك بكلمتين"><button class="btn" type="submit">شاركها</button></form></div></section>
<section class="sec" id="about"><div class="wrap" style="max-width:900px"><span class="cap" style="background:var(--d)">عن نوتات</span><h2 class="h2" style="margin-top:14px">منصة تجمع العطر وأهله وحكايته</h2><p class="lead">نوتات منصة معرفية للعطور والعود، برعاية عطور لودوريه. ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس، أولها لسان معتسال.</p><p><a class="btn ghost" href="about.html">اعرف أكثر</a></p></div></section>'''
    return buildx('index.html', main)

def films_p():
    items = ''.join(f'''<article class="feat rv">{thumb(f["yt"], f["title"])}<div><p class="meta">فيلم وثائقي في {f["place"]} · {dt(f["date"])}</p><h2>{f["title"]}</h2>{''.join(f"<p>{p}</p>" for p in f["about"])}<p class="meta">{f["credits"]}</p><a class="btn" href="{YT(f["yt"])}" target="_blank" rel="noopener">شاهد الفيلم</a></div></article>''' for f in films)
    main = head("film","الأفلام","أفلام وثائقية عن المكوّنات وأرضها، والناس اللي يزرعونها ويقطفونها، والثقافة اللي تحيط بالعطر.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{items}</div></section>'
    return buildx('films.html', main)

def pod_p():
    items = ''.join(f'''<article class="feat rv">{thumb(e["yt"], e["guest"])}<div><p class="meta">{e.get("label","حلقة")} · {dt(e["date"])}</p><h3>{e["topic"].split("؟")[0]+"؟" if "؟" in e["topic"] else e["guest"]}</h3><div class="guest"><b>{e["guest"]}</b><span>{e["bio"]}</span></div><p>{e["topic"]}</p><a class="ytl" href="{YT(e["yt"])}" target="_blank" rel="noopener">شاهد الحلقة على يوتيوب</a></div></article>''' for e in pod)
    main = head("pod","البودكاست","حوارات مع صنّاع العطر وأهله عن الصنعة والذاكرة، يقدّمها سلطان الشعيبي.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{items}<p style="margin-top:30px;text-align:center"><a class="btn ghost" href="{CH}" target="_blank" rel="noopener">قناة نوتات على يوتيوب</a></p></div></section>'
    return buildx('podcast.html', main)

def ing_p():
    vids = ''.join(f'''<article class="feat rv">{thumb(v["yt"], v["name"])}<div><p class="meta">{v["label"]} · {dt(v["date"])}</p><h2>{v["name"]}</h2><p class="lat" style="font-family:C,serif;font-style:italic;font-weight:600;font-size:20px;direction:ltr;text-align:right;margin:0 0 8px">{v["lat"]}</p><p><b>{v["hook"]}</b></p><p>{v["note"]}</p><p class="meta">المرجع: {"، ".join(f'<a href="{u}">{t}</a>' for t,u in v["src"])}</p><a class="ytl" href="{YT(v["yt"])}" target="_blank" rel="noopener">شاهد المقطع على يوتيوب</a></div></article>''' for v in ingv)
    arts = ''.join(f'''<article class="rv"><img src="{A}{img}" alt="{n}"><div><h3>{n}</h3><p class="lat">{lat}</p><dl><dt>الجزء المستخدم</dt><dd>{part}</dd><dt>الموطن</dt><dd>{org}</dd></dl><p style="margin:10px 0 0">{d}</p></div></article>''' for (n,lat,img,part,org,d) in ING)
    srcl = ''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in SOURCES)
    main = head("ing","المكوّنات","مقاطع قصيرة، كل مقطع يحكي قصة مكوّن واحد: أصله، وشكله، ومكانه في العطر.") + f'''
<section class="sec" style="padding-top:10px"><div class="wrap">{vids}</div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><span class="cap" style="background:var(--w)">مكتبة المكوّنات</span><h2 class="h2" style="margin-top:14px">بطاقات علمية للمكوّنات</h2><p class="lead">لكل مكوّن اسمه العلمي والجزء اللي يُستخدم منه وموطنه، من مراجع نباتية.</p><div class="ing" style="margin-top:34px">{arts}</div>
<h2 style="font-weight:700;font-size:20px;margin:60px 0 0">المراجع العلمية</h2><ol class="src-list">{srcl}</ol><p style="font-size:15px;color:var(--m)">صور البطاقات مولّدة بالذكاء الاصطناعي ومراجَعة على وصف هذه المراجع.</p></div></section>'''
    return buildx('ingredients.html', main)

def comm_p():
    body = empty("أول لقاء ينضاف هنا", ["صور اللقاء","الضيف ونبذة عنه","محاور اللقاء","التاريخ والمكان"], "مجتمع نوتات ملتقى يجمع قادة قطاع العطور وصنّاعه. كل لقاء له صفحة فيها:")
    main = head("comm","المجتمع","ملتقى يجمع قادة قطاع العطور وصنّاعه في لقاءات دورية.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{body}</div></section>'
    return buildx('community.html', main)

def news_p():
    body = empty("الأخبار اليومية تتجمع هنا", ["العنوان","الصورة","سطر المصدر","التاريخ"], "أخبار قطاع العطور كل يوم، بمصدرها. كل خبر فيه:")
    main = head("news","الأخبار","أخبار قطاع العطور، تنزل كل يوم وتتجمع هنا بمصدرها.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{body}</div></section>'
    return buildx('news.html', main)

def bull_p():
    if bull:
        rows = ''.join(f'<tr><td>{b["no"]}</td><td>{b["topic"]}</td><td>{dt(b["date"])}</td><td><a href="{b["pdf"]}">تحميل</a></td></tr>' for b in bull)
        body = f'<table class="tbl"><thead><tr><th>العدد</th><th>الموضوع</th><th>التاريخ</th><th>الملف</th></tr></thead><tbody>{rows}</tbody></table>'
    else:
        body = empty("أول عدد ينضاف هنا", ["رقم العدد","الموضوع","التاريخ","رابط التحميل (PDF)"], "نشرة اقتصادية عن قطاع العطور. كل عدد فيه:")
    main = head("bull","النشرة","النشرة الاقتصادية لقطاع العطور: أرقام السوق واتجاهاته، عدد بعد عدد.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{body}</div></section>'
    return buildx('bulletin.html', main)

def mom_p():
    body = empty("أول مقال ينضاف هنا", ["العنوان والمقدمة","الكاتب والتاريخ","صور بتعليقها","نص المقال واقتباس بارز"], "سلسلة مقالات صحفية عن لحظات غيّرت مسار العطر. كل مقال فيه:")
    main = head("mom","لحظات مفصلية","سلسلة مقالات بأسلوب صحفي عن لحظات غيّرت مسار العطر وأهله.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{body}<p style="text-align:center;margin-top:24px"><a class="btn ghost" href="moment-template.html">شوف قالب المقال</a></p></div></section>'
    return buildx('moments.html', main)

def mom_t():
    ph = lambda t: f'<span class="ph">[{t}]</span>'
    main = f'''<article class="sec" style="padding-top:50px"><div class="wrap"><div class="art">
<a class="cap" href="moments.html" style="background:var(--o);color:var(--p);text-decoration:none">لحظات مفصلية</a>
<p class="kicker" style="margin-top:18px">{ph("الحلقة")} · {ph("السنة أو المكان")}</p>
<h1>{ph("عنوان المقال")}</h1>
<p class="dek">{ph("مقدمة من سطرين تلخص اللحظة ولماذا كانت مفصلية")}</p>
<div class="by"><span>الكاتب: {ph("الاسم")}</span><span>{ph("تاريخ النشر")}</span><span>{ph("مدة القراءة")}</span></div>
<figure><img src="{A}hero_oud.jpg" alt=""><figcaption>{ph("تعليق الصورة ومصدرها")} · صورة توضيحية للقالب</figcaption></figure>
<div class="body"><p>{ph("الفقرة الأولى: المشهد")}</p><p>{ph("الفقرة الثانية: السياق")}</p><p class="pull">{ph("اقتباس بارز من مصدر موثّق")}</p><p>{ph("الفقرة الثالثة: الأثر")}</p></div>
<p class="meta" style="margin-top:30px">المصادر: {ph("المراجع بروابطها")}</p></div></div></article>'''
    return buildx('moments.html', main)

def lisan_p():
    g = globals(); _orig = g['build']; g['build'] = lambda cur, main: main
    try: main = lisan()
    finally: g['build'] = _orig
    return buildx('lisan.html', main)

def about_p():
    inits = ''.join(f'''<a class="cover rv{' wbg' if bg=='--w' else ''}" href="{p}" style="background:var({bg});color:var({fg})"><p class="w" style="font-size:40px">{s}</p><p style="margin:0">{DESC[k]}</p></a>''' for k,n,s,p,bg,fg,img,c in INIT)
    vals = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in VALUES)
    main = f'''<section class="phead"><div class="wrap"><span class="cap" style="background:var(--d)">عن نوتات</span><p class="w">حنا نوتات</p><p class="lead">منصة معرفية سعودية للعطور والعود، برعاية عطور لودوريه، أسّسها ويقدّمها سلطان الشعيبي.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap split"><div class="rv"><h2 class="h2">مين حنا</h2><p class="lead">نوتات تحكي عن عالم العطور وثقافتها: من مقابلات مع صنّاعها، ورحلات وثائقية إلى مصادر مكوّناتها، إلى أخبار القطاع كل يوم.</p>
<h2 class="h2" style="margin-top:40px">هدفنا</h2><p class="lead">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها. نحفظ ذاكرة العطر وأهله، ونقرّب الناس من الأرض اللي يطلع منها العطر واليد اللي تصنعه، ومن الثقافة اللي تحيط بالعطر نبني منتجات معرفية تخدم الناس، أولها لسان معتسال.</p></div>
<img class="rv" src="{A}hands_vial.jpg" alt="يدان تمسكان قارورة دهن" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">مبادرات نوتات</h2><p class="lead">كل مبادرة لها صفحتها ولونها.</p><div class="grid6 g4">{inits}</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap" style="text-align:center"><p class="meta">نوتات برعاية</p><p class="r" style="font-size:40px;margin:6px 0">لودوريه</p><a class="ytl" href="https://lodore.com">lodore.com</a></div></section>'''
    return buildx('about.html', main)

DESC={'film':'أفلام وثائقية عن المكوّنات وأرضها وأهلها.','pod':'حوارات مع صنّاع العطر عن الصنعة والذاكرة.','comm':'لقاءات تجمع قادة قطاع العطور وصنّاعه.','news':'أخبار قطاع العطور كل يوم، بمصدرها.','ing':'مقاطع قصيرة، كل مقطع قصة مكوّن.','bull':'نشرة اقتصادية عن سوق العطور.','mom':'مقالات صحفية عن لحظات غيّرت مسار العطر.','lisan':'الدليل التوليدي لألفاظ اللهجة النجدية المحكية.'}
pages = {"moments.html":mom_p(),"moment-template.html":mom_t(),"index.html":home(),"films.html":films_p(),"podcast.html":pod_p(),"community.html":comm_p(),"news.html":news_p(),
         "ingredients.html":ing_p(),"bulletin.html":bull_p(),"lisan.html":lisan_p(),"about.html":about_p()}
for n,h in pages.items():
    h = h.replace('href="c.html"','href="index.html"').replace('href="c-lisan.html"','href="lisan.html"').replace('href="c-about.html"','href="about.html"').replace('href="c-ingredients.html"','href="ingredients.html"')
    (OUT/n).write_text(h, encoding='utf-8')
print('built', list(pages))
