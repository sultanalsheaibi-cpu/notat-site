import pathlib, json, re
src = pathlib.Path('/home/claude/site2/build_c.py').read_text(encoding='utf-8').split("pages = {")[0]
exec(src)

SOC=[("إنستغرام","https://www.instagram.com/notatpodcast"),("X","https://x.com/Notatpodcast"),("يوتيوب","https://www.youtube.com/@NotatPodcast"),("سناب","https://www.snapchat.com/add/notatpodcast"),("تيك توك","https://www.tiktok.com/@notat_podcast"),("لنكدإن","https://www.linkedin.com/company/نوتات-notat")]
FOOT = f'''<footer id="contact"><div class="wrap">
<div class="row"><div>{logo("#F4EDE4",150)}<p class="r" style="font-size:26px;margin:18px 0 0">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</p></div>
<div style="min-width:260px"><p style="font-weight:700;margin:0 0 8px">القائمة البريدية</p><p style="margin:0 0 12px;opacity:.85">مبادرات نوتات وأخبارها في بريدك</p>
<form onsubmit="event.preventDefault()" style="display:flex;gap:8px"><label class="sr" for="em">بريدك</label><input id="em" type="email" placeholder="بريدك الإلكتروني" style="flex:1;min-height:48px;border-radius:999px;border:1.5px solid var(--w);background:transparent;color:var(--w);padding:0 18px;font:inherit"><button class="btn light" type="submit">اشترك</button></form></div></div>
<div class="row" style="margin-top:44px;border-top:1px solid var(--line);padding-top:22px;font-size:15px"><ul style="list-style:none;margin:0;padding:0;display:flex;gap:18px;flex-wrap:wrap"><li><a href="mailto:s@notat.sa">s@notat.sa</a></li>{''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in SOC)}</ul><span>© 2026 نوتات <span aria-hidden="true">·</span> منصة عطرية ثقافية سعودية</span></div>
<p style="margin:18px 0 0;font-size:15px;opacity:.9">نوتات برعاية <a href="https://lodore.com">لودوريه</a> <span aria-hidden="true">·</span> <span class="en">Powered by</span> <a class="en" href="https://lodore.com">L’Odore</a> <span aria-hidden="true">·</span> <a href="https://notat.sa/lodore/">عن لودوريه</a></p>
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
NAV = [(s,p) for k,n,s,p,bg,fg,img,c in INIT] + [("عن نوتات","about.html")]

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
    e = ENTRY
    latest = pod[0]
    main = f'''
<section class="hero"><div class="wrap"><span class="cap" style="background:var(--d)"><span class="dia" style="color:var(--p)"></span>كلمة من لسان معتسال</span>
<p class="w">{e["w"]}</p><p class="pos">{e["pos"]}</p><p class="def">{e["def"]}</p><p class="src">{e["src"]}</p>
<h1>خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn" href="#initiatives">مبادرات نوتات</a><a class="btn ghost" href="lisan.html">لسان معتسال</a></p></div></section>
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
    main = head("pod","البودكاست","حوارات مع صنّاع العطر وأهله عن الصنعة والذاكرة، يقدّمها سلطان الشعيبي.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{items}<p class="meta" style="margin-top:20px">نبذ الضيوف ومواضيع الحلقات مأخوذة بتصرّف من وصف كل حلقة في قناة نوتات على يوتيوب.</p><p style="margin-top:30px;text-align:center"><a class="btn ghost" href="{CH}" target="_blank" rel="noopener">قناة نوتات على يوتيوب</a></p></div></section>'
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
    return lisan().replace(navc('c-lisan.html'), navx('lisan.html'))

def about_p():
    inits = ''.join(f'''<a class="cover rv{' wbg' if bg=='--w' else ''}" href="{p}" style="background:var({bg});color:var({fg})"><p class="w" style="font-size:40px">{s}</p><p style="margin:0">{DESC[k]}</p></a>''' for k,n,s,p,bg,fg,img,c in INIT)
    vals = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in VALUES)
    main = f'''<section class="phead"><div class="wrap"><span class="cap" style="background:var(--d)">عن نوتات</span><p class="w">حنا نوتات</p><p class="lead">منصة معرفية سعودية للعطور والعود، برعاية عطور لودوريه، أسّسها ويقدّمها سلطان الشعيبي.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap split"><div class="rv"><h2 class="h2">مين حنا</h2><p class="lead">نوتات تحكي عن عالم العطور وثقافتها: من مقابلات مع صنّاعها، ورحلات وثائقية إلى مصادر مكوّناتها، إلى أخبار القطاع كل يوم.</p>
<h2 class="h2" style="margin-top:40px">هدفنا</h2><p class="lead">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها. نحفظ ذاكرة العطر وأهله، ونقرّب الناس من الأرض اللي يطلع منها العطر واليد اللي تصنعه، ومن الثقافة اللي تحيط بالعطر نبني منتجات معرفية تخدم الناس، أولها لسان معتسال.</p></div>
<img class="rv" src="{A}hands_vial.jpg" alt="يدان تمسكان قارورة دهن" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">مبادرات نوتات</h2><p class="lead">كل مبادرة لها صفحتها ولونها.</p><div class="grid6 g4">{inits}</div></div></section>
<section class="sec"><div class="wrap"><h2 class="h2">قيمنا</h2><div class="vals">{vals}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap" style="text-align:center"><p class="meta">نوتات برعاية</p><p class="r" style="font-size:40px;margin:6px 0">لودوريه</p><a class="ytl" href="https://lodore.com">lodore.com</a></div></section>'''
    return buildx('about.html', main)

DESC={'film':'أفلام وثائقية عن المكوّنات وأرضها وأهلها.','pod':'حوارات مع صنّاع العطر عن الصنعة والذاكرة.','comm':'لقاءات تجمع قادة قطاع العطور وصنّاعه.','news':'أخبار قطاع العطور كل يوم، بمصدرها.','ing':'مقاطع قصيرة، كل مقطع قصة مكوّن.','bull':'نشرة اقتصادية عن سوق العطور.','mom':'مقالات صحفية عن لحظات غيّرت مسار العطر.','lisan':'الدليل التوليدي لألفاظ اللهجة النجدية المحكية.'}
pages = {"moments.html":mom_p(),"moment-template.html":mom_t(),"index.html":home(),"films.html":films_p(),"podcast.html":pod_p(),"community.html":comm_p(),"news.html":news_p(),
         "ingredients.html":ing_p(),"bulletin.html":bull_p(),"lisan.html":lisan_p(),"about.html":about_p()}
for n,h in pages.items():
    h = h.replace('href="c.html"','href="index.html"').replace('href="c-lisan.html"','href="lisan.html"').replace('href="c-about.html"','href="about.html"').replace('href="c-ingredients.html"','href="ingredients.html"')
    (OUT/n).write_text(h, encoding='utf-8')
print('built', list(pages))
