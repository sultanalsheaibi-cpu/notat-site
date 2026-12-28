import os
import re
import pathlib, json, re, html as H
src = pathlib.Path('/home/claude/site2/build_site.py').read_text(encoding='utf-8').split("DESC={")[0]
exec(src)
moms = D('moments'); news = D('news'); films = D('films'); comm = D('community'); bull = D('bulletin'); ingv = D('ingredients')
esc = H.escape
CATS = {"عطور","عطور النيش","مكونات وأنظمة","صفقات واستثمار","تجزئة وأسواق","تجميل وعناية","أزياء ومجوهرات"}
for n in news:
    if n['cat'] not in CATS: n['cat'] = 'عطور'

# real images on covers
REAL = {"film":"rosemen/laqta_08.jpg","comm":"ig/DfosvLgCNBP_1.jpg","news":"ig/"+news[0]['id']+".jpg","mom":"ig/DgIdM7ZieES_0.jpg"}
def arc(n,one,two,pl,sg):
    return one if n==1 else two if n==2 else f"{n} {pl}" if n<=10 else f"{n} {sg}"
cnt0 = {"film":f"{len(films)} أفلام","pod":f"{len(pod)} حلقات","comm":f"{len([c for c in comm if c['status']=='done'])} لقاءات","news":f"{len(news)} خبر","ing":f"{len(ingv)} حلقات","bull":f"العدد {bull[0]['no']}","mom":f"{len(moms)} حلقات"}
cnt = {"film":arc(len(films),"فيلم","فيلمان","أفلام","فيلمًا"),"pod":arc(len(pod),"حلقة","حلقتان","حلقات","حلقة"),"comm":arc(len([c for c in comm if c['status']=='done']),"لقاء","لقاءان","لقاءات","لقاءً"),"news":arc(len(news),"خبر","خبران","أخبار","خبرًا"),"ing":arc(len(ingv),"حلقة","حلقتان","حلقات","حلقة"),"bull":f"العدد {bull[0]['no']}","mom":arc(len(moms),"حلقة","حلقتان","حلقات","حلقة")}
INIT = [(k,n,s,p,bg,fg,REAL.get(k,img),cnt.get(k,c)) for k,n,s,p,bg,fg,img,c in INIT]
IK = {k:(n,s,p,bg,fg,img,c) for k,n,s,p,bg,fg,img,c in INIT}

CSS2 += '''
.ytl{display:inline-flex;align-items:center;min-height:44px}
.gal{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:20px}
.gal img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:16px}
.gal.sq img{aspect-ratio:1/1}
.film{border-top:2px solid var(--o);padding:40px 0}
.film .top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:40px;align-items:start}
.poster{width:100%;border-radius:24px}
.badge{display:inline-block;background:var(--p);color:var(--o);border-radius:999px;padding:6px 16px;font-weight:700;font-size:15px}
.nf{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 30px}
.nf button{min-height:44px;padding:0 16px;border-radius:999px;border:1.5px solid var(--o);background:transparent;color:var(--o);font:inherit;font-weight:700;font-size:15px;cursor:pointer}
.nf button[aria-pressed=true]{background:var(--o);color:var(--w)}
.day{font-family:R,serif;font-size:32px;margin:40px 0 14px;border-bottom:1px solid var(--b);padding-bottom:8px}
.news{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.ncard{background:var(--w);border:1px solid var(--b);border-radius:24px;overflow:hidden;display:flex;flex-direction:column}
.ncard img{width:100%;aspect-ratio:4/5;object-fit:cover}
.ncard .in{padding:16px 18px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.ncard p{margin:0;font-size:16px;line-height:1.7}
.ncard .s{font-size:14px;color:var(--m)}
.ncard details summary{cursor:pointer;font-weight:700;font-size:15px;min-height:32px}
.lead-n{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:32px;align-items:center;margin-bottom:20px}
.lead-n img{width:100%;border-radius:24px;aspect-ratio:4/5;object-fit:cover}
.meet{border-top:2px solid var(--o);padding:40px 0}
.art .box{background:var(--d);border-radius:20px;padding:18px 22px;margin:24px 0}
.art .stat{background:var(--o);color:var(--w);border-radius:20px;padding:24px;margin:24px 0}
.art .stat b{font-size:clamp(44px,6vw,72px);display:block;line-height:1.1}
.tl{list-style:none;padding:0;margin:24px 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.tl li{border-top:2px solid var(--o);padding-top:8px;font-size:15px}.tl b{display:block;font-size:24px}
.mlist{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}
.mcard{display:block;text-decoration:none;background:var(--o);color:var(--w);border-radius:28px;overflow:hidden}
.mcard img{width:100%;aspect-ratio:4/5;object-fit:cover}
.mcard .in{padding:20px 22px}
.mcard h3{font-family:R,serif;font-weight:400;font-size:40px;margin:6px 0;color:var(--p)}

.dstrip{display:flex;gap:8px;overflow-x:auto;padding:6px 0 14px;position:sticky;top:0;background:var(--w);z-index:4;scrollbar-width:thin}
.dstrip a{flex:none;display:grid;justify-items:center;min-width:64px;padding:8px 6px;border:1.5px solid var(--b);border-radius:16px;text-decoration:none;line-height:1.2}
.dstrip b{font-size:22px}.dstrip small{font-size:13px;color:var(--m)}.dstrip i{font-style:normal;font-size:12px;background:var(--d);border-radius:999px;padding:0 8px;margin-top:4px}
.ntools{display:flex;gap:14px;flex-wrap:wrap;align-items:center;justify-content:space-between;margin:10px 0 10px}
.ntools .nf{margin:0}.nf button span{font-weight:400;opacity:.75}
#nq{min-height:44px;border-radius:999px;border:1.5px solid var(--o);background:var(--w);padding:0 18px;font:inherit;min-width:240px;color:var(--o)}
.day small{font-family:F,sans-serif;font-size:15px;color:var(--m)}
.c{display:inline-block;background:var(--d);border-radius:999px;padding:2px 12px;font-size:13px;font-weight:700}
.nlead{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:28px;align-items:start;margin-bottom:10px}
.nlead img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:24px}
.nlead h3{font-family:F,sans-serif;font-weight:700;font-size:clamp(22px,2.4vw,30px);line-height:1.4;margin:10px 0}
.nlead p{margin:0 0 10px}.s{font-size:14px;color:var(--m)}
.nlist{border-top:1px solid var(--b)}
.nrow{border-bottom:1px solid var(--b)}
.nrow summary{list-style:none;display:flex;gap:16px;align-items:center;padding:12px 0;cursor:pointer;min-height:44px}
.nrow summary::-webkit-details-marker{display:none}
.nrow summary img{width:76px;height:76px;object-fit:cover;border-radius:14px;flex:none}
.nrow .t{display:grid;gap:4px;justify-items:start}.nrow .t b{font-size:18px;line-height:1.5}.nrow .t b.lead1{font-weight:400;font-size:16px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.nrow details[open] .t b.lead1{-webkit-line-clamp:unset}
.nrow summary::after{content:"+";margin-inline-start:auto;font-size:24px;color:var(--m)}
.nrow details[open] summary::after{content:"−"}
.nrow .nb{padding:0 92px 16px 0}.nrow .nb p{margin:0 0 10px}
@media (max-width:700px){.nlead{grid-template-columns:minmax(0,1fr)}.nlead img{aspect-ratio:16/10}.nrow .nb{padding:0 0 16px}#nq{min-width:0;width:100%}}
@media (max-width:900px){.gal{grid-template-columns:repeat(2,minmax(0,1fr))}.film .top,.lead-n{grid-template-columns:minmax(0,1fr)}.news{grid-template-columns:repeat(2,minmax(0,1fr))}.tl{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.news,.mlist{grid-template-columns:minmax(0,1fr)}}
'''

def gallery(imgs, alt, sq=False):
    return f'<div class="gal{" sq" if sq else ""}">' + ''.join(f'<img src="{A}{i}" alt="{alt}" loading="lazy">' for i in imgs) + '</div>'

def films_p():
    out=''
    for f in films:
        if f['status']=='upcoming':
            act = f'<p class="badge">عُرض في ديسمبر 2026، وقريبًا على يوتيوب</p>'
            btn = ''
        else:
            act = ''
            btn = f'<a class="btn" href="{YT(f["yt"])}" target="_blank" rel="noopener">شاهد الفيلم على يوتيوب</a>'
        out += f'''<article class="film rv" id="{f["id"]}"><div class="top"><img class="poster" src="{A}{f["poster"]}" alt="ملصق فيلم {f["title"]}">
<div>{act}<p class="meta">فيلم وثائقي · {f["place"]}</p><h2 class="h2" style="margin:6px 0 0">{f["title"]}</h2><p class="en" style="margin:0 0 6px">{f["en"]}</p>{f'<p class="lead" style="margin:0 0 12px"><b>{f["tag"]}</b></p>' if f["tag"] else ''}
{''.join(f"<p>{p}</p>" for p in f["about"])}<p class="meta">{f["premiere"]}</p>{btn}</div></div>
<h3 style="font-weight:700;font-size:20px;margin:34px 0 0">لقطات من الفيلم</h3>{gallery(f["stills"], "لقطة من فيلم "+f["title"])}</article>'''
    main = head("film","الأفلام","أعمال تستكشف ثقافة العطور وموروثها، وتوثّق قصصها وصلتها بالإنسان والمكان.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{out}</div></section>'
    return buildx('films.html', main)

def comm_p():
    out=''
    for c in comm:
        st = '<p class="badge">اللقاء القادم</p>' if c['status']=='upcoming' else ''
        axes = ('<p><b>محاور اللقاء:</b> '+'، '.join(c['axes'])+'</p>') if c['axes'] else ''
        guest = f'<div class="guest"><b>{c["guest"]}</b><span>{c["bio"]}</span></div>'
        extra = (f'<p style="margin:18px 0 0"><a class="btn" href="{c["book_url"]}" target="_blank" rel="noopener">{c["book"]}</a></p>' if c.get('book_url') else f'<p class="meta">{c["book"]}</p>') if c.get('book') else ''
        out += f'''<article class="meet rv">{st}<p class="meta">اللقاء {c["no"]} · {c["time"]}{" · "+c["place"] if c["place"] else ""}</p><h2 class="h2" style="font-size:clamp(32px,4vw,52px)">{c["topic"]}</h2>{guest}{axes}{extra}
{gallery(c["photos"], "من لقاء مجتمع نوتات "+c["no"], sq=True)}<p style="margin-top:12px"><a class="ytl" href="{c["ig"]}" target="_blank" rel="noopener">المنشور على إنستغرام</a></p></article>'''
    main = head("comm","المجتمع","لقاءات تجمع المهتمين والمختصين في عالم العطور والعود، لتبادل المعرفة والتجارب.") + f'<section class="sec" style="padding-top:10px"><div class="wrap">{out}</div></section>'
    return buildx('community.html', main)

NCATS=["عطور","عطور النيش","مكونات وأنظمة","صفقات واستثمار","تجزئة وأسواق","تجميل وعناية","أزياء ومجوهرات"]
def nbody(n):
    return ''.join(f'<p>{esc(p)}</p>' for p in n['body'])+(f'<p class="s">{esc(n["src"])}</p>' if n['src'] else '')+f'<a class="ytl" style="font-size:14px" href="{n["url"]}" target="_blank" rel="noopener">الخبر على إنستغرام</a>'
def nrow(n):
    return f'''<article class="nrow" data-cat="{esc(n["cat"])}" data-q="{esc(n["title"]+" "+" ".join(n["body"]))}"><details><summary><img src="{A}ig/{n["id"]}.jpg" alt="" loading="lazy"><span class="t"><span class="c">{esc(n["cat"])}</span>{f'<b>{esc(n["title"])}</b>' if n["title"] else f'<b class="lead1">{esc(n["body"][0] if n["body"] else "")}</b>'}</span></summary><div class="nb">{nbody(n) if n["title"] else nbody(dict(n,body=n["body"][1:]))}</div></details></article>'''
def nlead(n):
    return f'''<article class="nlead" data-cat="{esc(n["cat"])}" data-q="{esc(n["title"]+" "+" ".join(n["body"]))}"><img src="{A}ig/{n["id"]}.jpg" alt="" loading="lazy"><div><span class="c">{esc(n["cat"])}</span>{f'<h3>{esc(n["title"])}</h3>' if n["title"] else ''}{nbody(n)}</div></article>'''
def news_p():
    from collections import Counter, OrderedDict
    cc=Counter(n['cat'] for n in news)
    btns='<button type="button" data-f="الكل" aria-pressed="true">الكل <span>'+str(len(news))+'</span></button>'+''.join(f'<button type="button" data-f="{c}" aria-pressed="false">{c} <span>{cc[c]}</span></button>' for c in NCATS)
    days=OrderedDict()
    for n in news: days.setdefault(n['date'],[]).append(n)
    strip=''.join(f'<a href="#d{d}"><b>{int(d[8:])}</b><small>{MONTHS[int(d[5:7])-1]}</small></a>' for d,v in days.items())
    secs=''
    for k,(d,v) in enumerate(days.items()):
        secs+=f'<section class="dsec" id="d{d}"{" data-old" if k>=7 else ""}><h2 class="day">{dt(d)} <small>{arc(len(v),"خبر واحد","خبران","أخبار","خبرًا")}</small></h2>{nlead(v[0])}<div class="nlist">{"".join(nrow(n) for n in v[1:])}</div></section>'
    js='''<script>(function(){var f='الكل',q='',dd='';var nd=document.getElementById('nd'),ndc=document.getElementById('ndc'),ndn=document.getElementById('ndn');var bs=document.querySelectorAll('.nf button'),inp=document.getElementById('nq'),more=document.getElementById('nmore');
document.querySelectorAll('.dsec[data-old]').forEach(function(s){s.hidden=true});
function apply(){var any=false;document.querySelectorAll('.nlead,.nrow').forEach(function(a){var ok=(f==='الكل'||a.dataset.cat===f)&&(!q||a.dataset.q.indexOf(q)>-1);a.hidden=!ok});
document.querySelectorAll('.dsec').forEach(function(s){var vis=s.querySelector('.nlead:not([hidden]),.nrow:not([hidden])');if(dd){s.hidden=s.id!=='d'+dd||!vis}else if(f!=='الكل'||q){s.hidden=!vis}else{s.hidden=s.hasAttribute('data-old')&&more&&!more.dataset.open};});if(ndn)ndn.hidden=!dd||!!document.querySelector('.dsec:not([hidden])');if(more)more.hidden=!!dd||!!more.dataset.open;}
if(nd)nd.addEventListener('change',function(){dd=nd.value;ndc.hidden=!dd;apply();var t=document.getElementById('d'+dd);if(t&&!t.hidden)t.scrollIntoView({behavior:'smooth',block:'start'})});if(ndc)ndc.addEventListener('click',function(){nd.value='';dd='';ndc.hidden=true;apply()});
bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){x.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');f=b.dataset.f;apply()})});
if(inp)inp.addEventListener('input',function(){q=inp.value.trim();apply()});
if(more)more.addEventListener('click',function(){more.dataset.open=1;more.hidden=true;apply()});})();</script>'''
    main = head("news","الأخبار",f"أخبار يومية عن القطاع ترصد أبرز النتائج والصفقات من مصادرها.") + f'''
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="ndate"><label for="nd">ابحث بتاريخ محدد</label><input id="nd" type="date" min="{news[-1]['date']}" max="{news[0]['date']}"><button type="button" id="ndc" hidden>كل الأيام</button></div><p id="ndn" hidden style="margin:10px 0 0">ما فيه أخبار في هذا التاريخ.</p>
<nav class="dstrip" aria-label="الأيام">{strip}</nav>
<div class="ntools"><div class="nf" role="group" aria-label="تصفية حسب نوع الخبر">{btns}</div><label class="sr" for="nq">ابحث في الأخبار</label><input id="nq" type="search" placeholder="ابحث باسم دار أو شركة"></div>
{secs}{'<p style="text-align:center;margin-top:30px"><button id="nmore" class="btn ghost" type="button">أيام أقدم</button></p>' if len(days)>7 else ''}</div></section>{js}'''
    return buildx('news.html', main)

def ing_p():
    vids=''
    for v in ingv:
        link = YT(v['yt']) if v.get('yt') else v['ig']
        where = 'يوتيوب' if v.get('yt') else 'إنستغرام'
        vids += f'''<article class="feat rv"><a class="thumb" href="{link}" target="_blank" rel="noopener"><img src="{A}{v["img"]}" alt="{v["name"]}" loading="lazy" style="aspect-ratio:{'16/9' if v.get('yt') else '4/5'}"><span class="play">شاهد على {where}</span></a><div><p class="meta">{v["label"]} · {dt(v["date"])}{" · "+v["place"] if v["place"] else ""}</p><h2>{v["name"]}</h2>{f'<p class="lat" style="font-family:C,serif;font-style:italic;font-weight:600;font-size:20px;direction:ltr;text-align:right;margin:0 0 8px">{v["lat"]}</p>' if v["lat"] else ''}<p><b>{v["hook"]}</b></p><p>{v["note"]}</p>{''.join(f'<p>{c["hook"]} <a class="ytl" href="{YT(c["yt"])}" target="_blank" rel="noopener">شاهد المقطع: {c["title"]}</a></p>' for c in v.get("clips",[]))}{f'<p class="meta">{v["gen"]}</p>' if v.get("gen") else ''}{f'<p><b>من المرجع العلمي:</b> {v["sci"]}</p>' if v.get("sci") else ''}{('<p class="meta">المرجع العلمي: '+"، ".join(f'<a href="{u}">{t}</a>' for t,u in v["src"])+'</p>') if v["src"] else ''}</div></article>'''
    arts = ''.join(f'''<article class="rv"><img src="{A}{img}" alt="{n}"><div><h3>{n}</h3><p class="lat">{lat}</p><dl><dt>الجزء المستخدم</dt><dd>{part}</dd><dt>الموطن</dt><dd>{org}</dd></dl><p style="margin:10px 0 0">{d}</p></div></article>''' for (n,lat,img,part,org,d) in ING)
    srcl = ''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in SOURCES)
    main = head("ing","المكوّنات","مقاطع قصيرة، كل مقطع يحكي قصة مكوّن واحد من أرضه: أصله، وأهله، ومكانه في العطر.") + f'''
<section class="sec" style="padding-top:10px"><div class="wrap">{vids}</div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><span class="cap" style="background:var(--w)">مكتبة المكوّنات</span><h2 class="h2" style="margin-top:14px">بطاقات المكوّنات صارت في المعجم</h2><p class="lead">لكل مكوّن اسمه العلمي والجزء المستخدم وموطنه وسعره المرجعي، في معجم نوتات العطري.</p><p style="margin-top:24px"><a class="btn" href="lexicon.html#ingredients">افتح مكتبة المكوّنات</a></p></div></section>'''
    return buildx('ingredients.html', main)

def bull_p():
    rows = ''.join(f'<tr><td><b>{b["no"]}</b></td><td>{b["topic"]}</td><td style="white-space:nowrap">{dt(b["date"])}</td><td><a class="btn" style="min-height:44px;padding:0 18px;font-size:15px" href="{b["pdf"]}" download>تحميل PDF</a></td></tr>' for b in bull)
    main = head("bull","النشرة","«نوتات للأبحاث» تقرير قطاعي أسبوعي يصدر كل أحد، عن قطاعات العطور والتجميل والأزياء في منطقتنا. يجمع لك في ملف واحد أحدث الأرقام من إفصاحات الشركات والبيانات، وتقارير بيوت الاستثمار. الهدف إنه يصير المرجع الأسبوعي اللي يرسله الرئيس التنفيذي لفريقه. بالعربي، ومعه نسخة إنجليزية كاملة.") + f'''
<section class="sec" style="padding-top:10px"><div class="wrap" style="overflow-x:auto"><table class="tbl"><thead><tr><th>العدد</th><th>الموضوع</th><th>التاريخ</th><th>الملف</th></tr></thead><tbody>{rows}</tbody></table>
<p class="meta" style="margin-top:16px">النظرة التشغيلية للقطاع في النشرة ليست تصنيفًا استثماريًا.</p></div></section>'''
    return buildx('bulletin.html', main)

BCSS = """<style>
.bk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:22px 0}
.bk div{background:var(--w);border:1px solid var(--line,rgba(0,0,0,.12));border-radius:16px;padding:14px 16px}
.bk span{display:block;font-size:15px;color:var(--m)}.bk b{display:block;font-size:24px;margin-top:6px;font-variant-numeric:tabular-nums}
.bk i{font-style:normal;font-size:15px;font-weight:700}.bk .up{color:#3d6b3d}.bk .down{color:#9b3b2f}
.outl{border:1.5px solid var(--o);border-radius:16px;padding:14px 18px;margin:18px 0}.outl small{display:block;color:var(--m);font-size:15px}.outl p{font-family:var(--font-display);font-size:30px;margin:4px 0 0;line-height:1.5}
.bmeta{font-size:15px;color:var(--m);display:flex;flex-wrap:wrap;gap:6px 14px;margin:0 0 8px}
.feat-b{display:grid;grid-template-columns:260px minmax(0,1fr);gap:36px;align-items:start}
.feat-b img.cv{width:100%;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.18);display:block}
.pts{padding-inline-start:20px;margin:10px 0 0}.pts li{margin:6px 0}
.arch{list-style:none;padding:0;margin:20px 0 0}.arch li{display:grid;grid-template-columns:74px minmax(0,1fr) auto;gap:18px;align-items:start;padding:18px 0;border-top:1px solid var(--line,rgba(0,0,0,.12))}
.arch img{width:74px;border-radius:8px;box-shadow:0 6px 16px rgba(0,0,0,.14)}.arch h3{font-size:18px;font-weight:700;margin:4px 0;line-height:1.6}
.bgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:24px}.bgrid img{width:100%;border-radius:14px;box-shadow:0 14px 30px rgba(0,0,0,.16);display:block}.bgrid h3{font-size:18px;font-weight:700;line-height:1.6;margin:12px 0 6px}
.dband{background:var(--o);color:var(--w);border-radius:24px;padding:26px 24px}.dband .bk div{background:rgba(244,237,228,.08);border-color:rgba(244,237,228,.2)}.dband .bk span{color:rgba(244,237,228,.75)}
.dband .bk .up{color:#a9d39a}.dband .bk .down{color:#f2a08e}
.bfil{margin:18px 0 6px}.bfil select{min-height:48px;border-radius:999px;border:1.5px solid var(--o);background:var(--w);color:var(--o);padding:0 18px;font:inherit;font-size:16px;max-width:100%;margin-bottom:12px}.bfil .ntools{display:flex;flex-wrap:wrap;gap:8px}.bfil .ntools button{min-height:44px;border-radius:999px;border:1.5px solid var(--o);background:transparent;color:var(--o);padding:0 16px;font-weight:700;cursor:pointer}.bfil .ntools button.on{background:var(--o);color:var(--w)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.tags span{font-size:15px;border-radius:999px;padding:2px 12px;background:var(--d)}
@media(max-width:900px){.bk{grid-template-columns:repeat(2,minmax(0,1fr))}.feat-b{grid-template-columns:minmax(0,1fr)}.feat-b img.cv{max-width:220px}.bgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.arch li{grid-template-columns:64px minmax(0,1fr)}.arch li .btn{grid-column:2}.arch img{width:64px}.bgrid{grid-template-columns:minmax(0,1fr)}}
</style>"""
def _kpis(b): return '<div class="bk">'+''.join(f'<div><span>{l}</span><b>{v}</b>'+(f'<i style="color:inherit;font-style:normal;font-weight:400">{t}</i>' if len(t or '')>9 else f'<i class="{"up" if t=="up" or t.startswith("+") else "down" if t=="down" or t.startswith("−") else ""}">{t if t not in ("up","down") else ""}</i>' if t else '')+'</div>' for l,v,t in b['kpis'])+'</div>'
def _meta(b): return f'<p class="bmeta"><span>العدد {b["no"]}</span><span>{dt(b["date"])}</span><span>{b["pages"]} صفحة</span><span>عربي، ومعه النسخة الإنجليزية من ص{b["en_page"]}</span></p>'
def _dl(b,cls="btn"): return f'<a class="{cls}" href="{b["pdf"]}" download>تحميل PDF</a>'
def bull_v(v):
    B=bull; L=B[0]; rest=B[1:]
    lead = head("bull","النشرة","«نوتات للأبحاث» تقرير قطاعي أسبوعي يصدر كل أحد، عن قطاعات العطور والتجميل والأزياء في منطقتنا. يجمع لك في ملف واحد أحدث الأرقام من إفصاحات الشركات والبيانات، وتقارير بيوت الاستثمار. الهدف إنه يصير المرجع الأسبوعي اللي يرسله الرئيس التنفيذي لفريقه. بالعربي، ومعه نسخة إنجليزية كاملة.")
    TOPS=['العطور والعود','التجميل والعناية','الأزياء والمجوهرات','الإنفاق ونقاط البيع','الاقتصاد الكلي','نتائج الشركات','صفقات واستحواذات','بيوت الاستثمار والتوقعات']
    cnt={t:sum(t in b['topics'] for b in B) for t in TOPS}
    weeks=''.join(f'<option value="{b["date"]}">الأسبوع المنتهي {dt(b["date"])}، العدد {b["no"]}</option>' for b in B)
    disc=f'''<div class="bfil"><label class="sr" for="bw">الأسبوع</label><select id="bw"><option value="">كل الأسابيع</option>{weeks}</select>
<div class="ntools" role="group" aria-label="تصفية حسب الموضوع"><button class="on" data-t="" aria-pressed="true">الكل {len(B)}</button>{''.join(f'<button data-t="{t}" aria-pressed="false">{t} {cnt[t]}</button>' for t in TOPS)}</div></div>'''
    js='''<script>(function(){var w=document.getElementById('bw'),bs=[].slice.call(document.querySelectorAll('.bfil [data-t]')),t='';function f(){var n=0;document.querySelectorAll('[data-issue]').forEach(function(e){var ok=(!w.value||e.dataset.date===w.value)&&(!t||e.dataset.topics.split('|').indexOf(t)>-1);e.hidden=!ok;if(ok)n++});var m=document.getElementById('bnone');if(m)m.hidden=n>0}w.addEventListener('change',f);bs.forEach(function(b){b.addEventListener('click',function(){t=b.dataset.t;bs.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});f()})})})();</script>'''
    none='<p id="bnone" hidden style="margin-top:18px">ما فيه أعداد تطابق هذا الاختيار.</p>'
    at=lambda b: f' data-issue data-date="{b["date"]}" data-topics="{"|".join(b["topics"])}"'
    tg=lambda b: '<div class="tags">'+''.join(f'<span>{x}</span>' for x in b['topics'])+'</div>'
    if v=='A':
        arch=''.join(f'<li{at(b)}><img src="{A}{b["cover"][7:]}" alt="غلاف العدد {b["no"]}" loading="lazy"><div>{_meta(b)}<h3>{b["topic"]}</h3><p style="margin:0;color:var(--m)">النظرة: {b["outlook"]}</p>{tg(b)}</div>{_dl(b,"btn ghost")}</li>' for b in B)
        body=f"""<section class="sec" style="padding-top:10px"><div class="wrap"><span class="cap" style="background:var(--d)">أحدث عدد</span>
<div class="feat-b" style="margin-top:20px"><a href="{L["pdf"]}" download><img class="cv" src="{A}{L["cover"][7:]}" alt="غلاف العدد {L["no"]}"></a><div>{_meta(L)}<h2 class="h2" style="font-family:inherit;font-weight:700;font-size:clamp(24px,3vw,34px);line-height:1.5">{L["topic"]}</h2>
<div class="outl"><small>النظرة التشغيلية للقطاع (ليست تصنيفًا استثماريًا)</small><p>{L["outlook"]}</p></div>{_kpis(L)}<h3 style="font-weight:700;font-size:20px;margin:6px 0 0">أبرز النقاط</h3><ul class="pts">{''.join(f'<li>{x}</li>' for x in L["points"])}</ul>
<p style="margin-top:22px">{_dl(L)}</p></div></div></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">كل الأعداد</h2>{disc}<ul class="arch">{arch}</ul>{none}</div></section>"""+js
    elif v=='B':
        cards=''.join(f'<article{at(b)}><a href="{b["pdf"]}" download><img src="{A}{b["cover"][7:]}" alt="غلاف العدد {b["no"]}" loading="lazy"></a>{"<span class=cap style=background:var(--p);margin-top:14px;display:inline-block>أحدث عدد</span>" if i==0 else ""}<div style="margin-top:12px">{_meta(b)}</div><h3>{b["topic"]}</h3><p style="margin:0 0 6px;color:var(--m)">النظرة: {b["outlook"]}</p>{tg(b)}<p style="margin-top:14px">{_dl(b,"btn" if i==0 else "btn ghost")}</p></article>' for i,b in enumerate(B))
        body=f'<section class="sec" style="padding-top:10px"><div class="wrap"><h2 class="h2">مكتبة الأعداد</h2>{disc}<div class="bgrid">{cards}</div>{none}</div></section>'+js
    else:
        rows=''.join(f'<li{at(b)} style="grid-template-columns:minmax(0,1fr) auto"><div>{_meta(b)}<h3>{b["topic"]}</h3><p style="margin:0;color:var(--m)">النظرة: {b["outlook"]}</p>{tg(b)}</div>{_dl(b,"btn ghost")}</li>' for b in B)
        body=f"""<section class="sec" style="padding-top:10px"><div class="wrap"><div class="dband"><p class="bmeta" style="color:rgba(244,237,228,.8)"><span>مؤشرات العدد {L["no"]}</span><span>{dt(L["date"])}</span></p><p style="font-family:var(--font-display);font-size:32px;margin:0;line-height:1.5">{L["outlook"]}</p>{_kpis(L)}{_dl(L,"btn light")}</div>
<h2 class="h2" style="margin-top:44px">كل الأعداد</h2>{disc}<ul class="arch">{rows}</ul>{none}</div></section>"""+js
    return buildx('bulletin.html', BCSS+lead+body)

PCSS="""<style>
.ep-feat{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:36px;align-items:start}
.lyt{position:relative;display:block;border-radius:22px;overflow:hidden;aspect-ratio:16/9;background:#000;cursor:pointer;border:0;padding:0;width:100%}
.lyt img{width:100%;height:100%;object-fit:cover;display:block}.lyt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.lyt .pb{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:68px;height:68px;border-radius:50%;background:rgba(244,237,228,.92);color:var(--o);display:grid;place-items:center;font-size:24px;box-shadow:0 6px 20px rgba(0,0,0,.3)}.lyt .pb span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.chs{list-style:none;padding:0;margin:6px 0 0}.chs li{border-top:1px solid var(--line,rgba(0,0,0,.12))}.chs a{display:flex;gap:14px;align-items:center;min-height:44px;text-decoration:none;color:inherit}.chs b{font-variant-numeric:tabular-nums;direction:ltr;min-width:52px;color:var(--m)}.chs a:hover span{text-decoration:underline}
.epno{font-size:15px;color:var(--m);font-weight:700}.ephook{font-family:var(--font-display);font-size:clamp(26px,3vw,36px);line-height:1.55;margin:10px 0}
.gcard{display:flex;gap:12px;align-items:center;background:var(--d);border-radius:18px;padding:14px 16px;margin:14px 0}.gcard b{display:block}.gcard span{color:var(--m)}
.axes{list-style:none;padding:0;margin:8px 0 0;display:flex;flex-wrap:wrap;gap:8px}.axes li{border:1.5px solid var(--o);border-radius:999px;padding:4px 14px;font-size:15px;font-weight:700}
.epgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px;margin-top:24px}.epgrid h3{font-weight:700;font-size:20px;line-height:1.6;margin:12px 0 4px}
.eprow{display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;padding:18px 0;border-top:1px solid var(--line,rgba(0,0,0,.12))}.eprow img{width:100%;border-radius:12px;aspect-ratio:16/9;object-fit:cover}.eprow h3{font-weight:700;font-size:18px;line-height:1.6;margin:4px 0}
.eprow details summary{cursor:pointer;font-weight:700;min-height:44px;display:inline-flex;align-items:center}
@media(max-width:900px){.ep-feat,.epgrid{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.eprow{grid-template-columns:110px minmax(0,1fr);gap:12px}}
</style>"""
PJS="""<script>function nplay(b,t){var o=b.querySelector('iframe');if(o)o.remove();var p=b.querySelector('.pb');if(p)p.remove();var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1'+(t?'&start='+t:'');i.allow='autoplay; encrypted-media; picture-in-picture';i.allowFullscreen=true;i.title=b.getAttribute('aria-label');b.appendChild(i)}
document.querySelectorAll('.chl').forEach(function(a){a.addEventListener('click',function(ev){var b=document.querySelector('.lyt[data-id="'+a.dataset.yt+'"]');if(!b)return;ev.preventDefault();nplay(b,a.dataset.t);b.scrollIntoView({behavior:'smooth',block:'center'})})});
document.querySelectorAll('.lyt').forEach(function(b){b.addEventListener('click',function(){if(b.querySelector('iframe'))return;var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1';i.allow='autoplay; encrypted-media; picture-in-picture';i.allowFullscreen=true;i.title=b.getAttribute('aria-label');b.appendChild(i);b.querySelector('.pb').remove()},{once:true})})</script>"""
def _lyt(e): return f'<button class="lyt" data-id="{e["yt"]}" aria-label="تشغيل الحلقة {e["no"]}: {e["title"]}"><img src="{A}yt/{e["yt"]}.jpg" alt="" loading="lazy"><span class="pb" aria-hidden="true">▶<span>تشغيل الحلقة</span></span></button>'
def _guest(e): return f'<div class="gcard"><div><b>{e["guest"]}</b><span>{e["role"]}</span></div></div>'
def _axes(e): return '<p style="margin:14px 0 0;font-weight:700">محاور الحوار</p><ul class="axes">'+''.join(f'<li>{a}</li>' for a in e['axes'])+'</ul>'
def _ch(e):
    if not e.get('chapters'): return ''
    li=''.join(f'<li><a class="chl" href="{YT(e["yt"])}&t={t}s" data-yt="{e["yt"]}" data-t="{t}" target="_blank" rel="noopener"><b>{t//60}:{t%60:02d}</b><span>{n}</span></a></li>' for t,n in e['chapters'])
    return f'<p style="margin:16px 0 0;font-weight:700">فصول الحلقة</p><ol class="chs">{li}</ol>'
def _ytl(e): return f'<a class="ytl" href="{YT(e["yt"])}" target="_blank" rel="noopener">شاهد على يوتيوب</a>'
def pod_v(v):
    P=sorted(pod,key=lambda e:-e['no']); L=P[0]
    lead=head("pod","البودكاست","حوارات مع صنّاع العطر وأهله عن الصنعة والذاكرة، يقدّمها سلطان الشعيبي.")
    meta=lambda e: f'<p class="epno">الحلقة {e["no"]}، {dt(e["date"])}</p>'
    if v=='A':
        rest=''.join(f'<article>{_lyt(e)}{meta(e)}<h3>{e["title"]}</h3><p style="margin:0">{e["hook"]}</p>{_guest(e)}<details><summary>عن الحلقة ومحاورها</summary><p>{e["summary"]}</p>{_axes(e)}{_ch(e)}</details></article>' for e in P[1:])
        body=f'<section class="sec" style="padding-top:10px"><div class="wrap"><span class="cap" style="background:var(--d)">أحدث حلقة</span><div class="ep-feat" style="margin-top:18px">{_lyt(L)}<div>{meta(L)}<h2 class="h2" style="font-family:inherit;font-weight:700;font-size:clamp(22px,2.6vw,30px);line-height:1.5">{L["title"]}</h2><p class="ephook">{L["hook"]}</p><p>{L["summary"]}</p>{_guest(L)}{_axes(L)}{_ch(L)}<p style="margin-top:16px">{_ytl(L)}</p></div></div></div></section><section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">كل الحلقات</h2><div class="epgrid">{rest}</div></div></section>'
    elif v=='B':
        cards=''.join(f'<article>{_lyt(e)}{meta(e)}<h3>{e["title"]}</h3><p class="ephook" style="font-size:24px">{e["hook"]}</p>{_guest(e)}<p>{e["summary"]}</p>{_axes(e)}</article>' for e in P)
        body=f'<section class="sec" style="padding-top:10px"><div class="wrap"><div class="epgrid">{cards}</div></div></section>'
    else:
        rows=''.join(f'<article class="eprow"><a href="{YT(e["yt"])}" target="_blank" rel="noopener"><img src="{A}yt/{e["yt"]}.jpg" alt="{e["title"]}" loading="lazy"></a><div>{meta(e)}<h3>{e["title"]}</h3><p style="margin:0;color:var(--m)">{e["guest"]}، {e["role"]}</p><details><summary>عن الحلقة ومحاورها</summary><p class="ephook" style="font-size:22px">{e["hook"]}</p><p>{e["summary"]}</p>{_axes(e)}<p>{_ytl(e)}</p></details></div></article>' for e in P)
        body=f'<section class="sec" style="padding-top:10px"><div class="wrap">{rows}</div></section>'
    return buildx('podcast.html', PCSS+lead+body+PJS)

def body_html(b):
    out=''
    for blk in b:
        t=blk[0]
        if t=='p': out+=f'<p>{blk[1]}</p>'
        elif t=='h': out+=f'<h2 style="font-family:R,serif;font-weight:400;font-size:clamp(30px,3vw,40px);margin:40px 0 6px">{blk[1]}</h2>'
        elif t=='pull': out+=f'<p class="pull">{blk[1]}</p>'
        elif t=='box': out+=f'<div class="box"><b>{blk[1]}</b><p style="margin:6px 0 0;font-size:17px">{blk[2]}</p></div>'
        elif t=='stat': out+=f'<div class="stat"><b>{blk[1]}</b><span>{blk[2]}</span></div>'
        elif t=='timeline': out+='<ol class="tl">'+''.join(f'<li><b>{x.split(": ",1)[0]}</b>{x.split(": ",1)[1]}</li>' for x in blk[1].split('|'))+'</ol>'
    return out

def mom_page(m):
    src = ''.join((f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' if u else f'<li>{t}</li>') for t,u in m['sources'])
    main = f'''<article class="sec" style="padding-top:50px"><div class="wrap"><div class="art">
<a class="cap" href="moments.html" style="background:var(--o);color:var(--p);text-decoration:none">لحظات مفصلية</a>
<p class="kicker" style="margin-top:18px">{m["place"]} · الحلقة {m["no"]} · {m["kicker"]}</p>
<h1>{m["title"]}</h1><p class="dek">{m["dek"]}</p>
<div class="by"><span>نوتات</span><span>{dt(m["date"])}</span></div>
<figure><img src="{A}{m["img"]}" alt=""><figcaption>{m["cap"]}</figcaption></figure>
<div class="body">{body_html(m["body"])}</div>
{f'<h2 style="font-weight:700;font-size:20px;margin:40px 0 0">المصادر</h2>'+('<p class="meta">مراجع تؤكد معلومات الحلقة، أضيفت بعد النشر لأن المنشور ما ذكر مصادره.</p>' if m.get('sources_note') else '')+f'<ul class="src-list" style="columns:1">{src}</ul>' if src else '<p class="meta" style="margin-top:30px">لم تُذكر المصادر في منشور هذه الحلقة.</p>'}
<p style="margin-top:24px"><a class="ytl" href="{m["ig"]}" target="_blank" rel="noopener">الحلقة على إنستغرام</a></p>
<p class="meta" style="margin-top:24px">لحظات مفصلية: كل ثلاثاء لحظة غيّرت صناعة العطر والجمال والأزياء خلال المئة سنة الأخيرة.</p></div></div></article>'''
    return buildx('moments.html', main)

def mom_p():
    cards = ''.join(f'''<a class="mcard rv" href="{m["slug"]}.html"><img src="{A}{m["img"] if m["no"]!="1" else "ig/DgIdM7ZieES_0.jpg"}" alt=""><div class="in"><span class="meta" style="color:var(--b)">الحلقة {m["no"]} · {dt(m["date"])}</span><h3>{m["title"]}</h3><p style="margin:0">{m["dek"][:150]}…</p></div></a>''' for m in moms)
    main = head("mom","لحظات مفصلية","كل ثلاثاء لحظة غيّرت صناعة العطر والجمال والأزياء خلال المئة سنة الأخيرة، تنزل كأنها مقال صحفي.") + f'<section class="sec" style="padding-top:10px"><div class="wrap"><div class="mlist">{cards}</div></div></section>'
    return buildx('moments.html', main)

def about_p():
    inits = ''.join(f'''<a class="cover rv{' wbg' if bg=='--w' else ''}" href="{p}" style="background:var({bg});color:var({fg})"><p class="w" style="font-size:40px">{s}</p><p style="margin:0">{DESC[k]}</p></a>''' for k,n,s,p,bg,fg,img,c in INIT)
    vals = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in VALUES)
    soc = ''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in SOC)
    main = f'''<section class="phead"><div class="wrap"><span class="cap" style="background:var(--d)">عن نوتات</span><p class="w">نوتات</p><p class="en" style="font-size:22px;margin:0">NOTAT</p>
<p class="lead">نوتات منصة إعلامية معرفية تُعنى بثقافة العطور والعود، وتقدّم قصصها ومعارفها عبر اللقاءات والحوارات والأفلام الوثائقية.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><style>.avid{{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:36px;align-items:center}}.lyt{{position:relative;display:block;border-radius:22px;overflow:hidden;aspect-ratio:16/9;background:#000;cursor:pointer;border:0;padding:0;width:100%}}.lyt img{{width:100%;height:100%;object-fit:cover;display:block}}.lyt iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}.lyt .pb{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:68px;height:68px;border-radius:50%;background:rgba(244,237,228,.92);color:var(--o);display:grid;place-items:center;font-size:24px;box-shadow:0 6px 20px rgba(0,0,0,.3)}}@media(max-width:900px){{.avid{{grid-template-columns:minmax(0,1fr)}}}}</style><div class="avid"><button class="lyt" data-id="LrfB5lF7lUo" aria-label="تشغيل الفيديو التعريفي: خلف كل عطر حكاية"><img src="{A}yt/LrfB5lF7lUo.jpg" alt="" loading="lazy"><span class="pb" aria-hidden="true">▶</span></button><div><h2 class="h2">خلف كل عطر حكاية</h2><p class="lead">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها. حوارات وأفلام عن العطر وأصحابه: عطّارين، وورد، وعود، وبخور.</p><p><a href="https://www.youtube.com/watch?v=LrfB5lF7lUo">شاهد الفيديو على يوتيوب</a></p></div></div><script>document.querySelectorAll('.lyt').forEach(function(b){{b.addEventListener('click',function(){{if(b.querySelector('iframe'))return;var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1';i.allow='autoplay; encrypted-media; picture-in-picture';i.allowFullscreen=true;i.title=b.getAttribute('aria-label');b.appendChild(i);b.querySelector('.pb').remove()}},{{once:true}})}})</script></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap split"><div class="rv"><h2 class="h2">منصة نوتات</h2><p class="lead">نوتات هي منصة وثائقية إبداعية متخصصة في إنتاج المحتوى الثقافي والمعرفي، تسعى إلى تقديم قصص إنسانية ووثائقية ذات قيمة عالية، تستند إلى البحث والتوثيق، وتُقدَّم بأساليب بصرية معاصرة تجمع بين الجودة الفنية والعمق المعرفي.</p>
<h2 class="h2" style="margin-top:40px">هدفنا</h2><p class="lead">تؤمن المنصة بأن الفيلم الوثائقي ليس مجرد وسيلة لسرد الأحداث، بل أداة لحفظ الذاكرة، وإبراز الهوية، وتعزيز الحوار بين الثقافات، من خلال إنتاج أعمال تروي حكايات المكان والإنسان والتراث بروح إبداعية تلامس الجمهور محليًا وعالميًا.</p></div>
<img class="rv" src="{A}about_screening.jpg" alt="عرض فيلم ثقافة البخور والورد في عُمان في بيت السينما بالرياض" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">مبادرات نوتات</h2>
<div class="vals" style="margin-bottom:30px"><div><h3>مجتمع نوتات</h3><p>لقاءات تجمع المهتمين والمختصين في عالم العطور والعود، لتبادل المعرفة والتجارب.</p></div><div><h3>أفلام نوتات الوثائقية</h3><p>أعمال تستكشف ثقافة العطور وموروثها، وتوثّق قصصها وصلتها بالإنسان والمكان.</p></div><div><h3>بودكاست نوتات</h3><p>حوارات مع شخصيات وخبراء يشاركون تجاربهم ومعارفهم في عالم العطور.</p></div></div>
<p class="lead">وكل مبادرة لها صفحتها ولونها:</p><div class="grid6 g4">{inits}</div></div></section>

'''
    return buildx('about.html', main)


STORES=[("مانسارد","حي الربيع، الرياض","mansard","https://maps.app.goo.gl/7qxT75mFhvBbEBot7"),("غرناطة مول","الرياض","granada","https://maps.app.goo.gl/dAk36Z5KMkYPkkYW8"),("كابسول","حي الملقا، الرياض","capsule","https://maps.app.goo.gl/Dos9r1xWYrk5jC3q8"),("بارك أفنيو","الرياض","park-avenue","https://maps.app.goo.gl/YNz9JbReRoRZE7pQ6"),("لاسترادا","الرياض","la-strada","https://maps.app.goo.gl/ywm9nxDgvC8QvyX88")]
def lodore_p():
    st=''.join(f'<article class="store rv"><img src="{A}lodore/stores/{img}.jpg" alt="متجر لودوريه {n}" loading="lazy"><h3>لودوريه {n}</h3><p>{a}</p><a class="btn ghost" href="{u}" target="_blank" rel="noopener">الموقع على الخريطة</a></article>' for n,a,img,u in STORES)
    main=f"""<style>.stores{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:28px}}.store img{{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:22px;display:block}}.store h3{{font-weight:700;font-size:22px;margin:16px 0 4px}}.store p{{margin:0 0 12px;color:var(--m)}}@media(max-width:900px){{.stores{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}@media(max-width:560px){{.stores{{grid-template-columns:minmax(0,1fr)}}}}.lodlogos{{display:flex;flex-direction:column;align-items:center;gap:26px;padding:20px 0 10px}}.lodlogos img{{height:auto}}</style>
<section class="phead"><div class="wrap"><span class="cap" style="background:var(--d)">راعي نوتات</span><p class="w">نوتات برعاية لودوريه</p><p class="lead">تحمل نوتات حكاية العطر من أرضه إلى أهله، ولودوريه تدعم هذي الرحلة.</p></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap split"><div class="rv"><h2 class="h2">وجهة لعطور النيش</h2>
<p class="lead">لودوريه وجهة سعودية لعطور النيش، ما تصنع العطور، بل تختارها: عطور خاصة تُنتج بكميات محدودة ولا تُباع إلا في أماكن منتقاة، تنتقيها لودوريه بعناية لتناسب الذائقة الشرقية.</p>
<p class="lead">وفي متاجرها يلتقي الزائر بخبراء العطر، يتعرّف على المكوّنات وحكاية كل عطر، ويختار عطره باستشارة شخصية، وتوصل الطلبات بخدمة توصيل سريعة.</p>
<p class="lead">ومن الدور اللي تقدّمها: <span class="en">Nicolai</span>، <span class="en">Sospiro</span>، <span class="en">Jovoy</span>، <span class="en">Lorenzo Villoresi</span>، <span class="en">Rosendo Mateu</span>، <span class="en">Atelier des Ors</span>. وهي الوكيل الرسمي لـ <span class="en">Sospiro</span> في المملكة.</p>
<a class="btn" href="https://lodore.com" target="_blank" rel="noopener">زر موقع لودوريه</a></div>
<div class="lodlogos rv"><img src="{A}lodore/logotype-arabic-navy.png" alt="لودوريه" width="300" style="max-width:80%"><img src="{A}lodore/logotype-latin-navy.png" alt="L’Odore" width="220" style="max-width:60%"></div></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">فروع لودوريه في الرياض</h2><p class="lead">خمسة متاجر، وللطلب والتواصل: <a href="https://lodore.com" class="en">lodore.com</a>، <a href="tel:920035545" class="en">920035545</a></p>
<div class="stores">{st}</div><p class="meta" style="margin-top:22px">صور الفروع والتعريف مأخوذة بتصرّف من موقع لودوريه.</p></div></section>"""
    return buildx('lodore.html', main)

LXI={'tree':'<path d="M12 22v-7M12 15c-4 0-6-3-6-6a6 6 0 0 1 12 0c0 3-2 6-6 6z"/>',
'cut':'<path d="M4 20 20 4M14 4h6v6"/><path d="M6 12l6 6"/>',
'drop':'<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
'wood':'<path d="M4 15l9-9 7 3-9 9z"/><path d="M8 11l5 5"/>',
'soak':'<path d="M4 10h16l-2 10H6z"/><path d="M8 6c0-2 2-2 2-4M14 6c0-2 2-2 2-4"/>',
'still':'<path d="M6 21h8a4 4 0 0 0 0-8H6z"/><path d="M10 13V8h8l2 3"/><path d="M20 11v5"/>',
'whale':'<path d="M3 13c2-4 8-6 13-3l5-3-1 5c-2 5-10 7-15 4"/><circle cx="8" cy="12" r=".6"/>',
'mass':'<circle cx="12" cy="12" r="6"/><path d="M9 11c1-1 2-1 3 0M12 14c1 1 2 1 3 0"/>',
'wave':'<path d="M2 12c3-3 5 3 8 0s5 3 8 0 3 0 4 0M2 17c3-3 5 3 8 0s5 3 8 0"/>',
'shore':'<path d="M2 18h20M4 14c4-3 8-3 12 0"/><circle cx="17" cy="7" r="2.5"/>',
'shrub':'<path d="M12 21v-5M6 16c-2-3 0-7 3-6 0-3 6-3 6 0 3-1 5 3 3 6z"/>',
'pot':'<path d="M4 9h16v8a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z"/><path d="M9 5c0-1 1-2 1-3M14 5c0-1 1-2 1-3"/>',
'flask':'<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/><path d="M7 15h10"/>',
'flower':'<circle cx="12" cy="12" r="2"/><path d="M12 10c-2-5 2-7 0-7M14 12c5-2 7 2 7 0M12 14c2 5-2 7 0 7M10 12c-5 2-7-2-7 0"/>',
'pod':'<path d="M6 20C6 10 14 6 18 4c-1 6-5 14-12 16z"/><path d="M7 19c3-4 6-8 10-13"/>',
'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
'crystal':'<path d="M12 3l6 6-6 12-6-12z"/><path d="M6 9h12"/>'}
def lex_card(g):
    c=g['card']; ar=('data_en' not in os.environ.get('NOTAT_DATA',''))
    L=(lambda x,y: x if ar else y)
    import hashlib
    ic=lambda k:f'<svg viewBox="0 0 24 24" aria-hidden="true">{LXI.get(k,"")}</svg>'
    src_img=c['img']
    if os.path.exists(src_img): src_img+='?v='+hashlib.md5(open(src_img,'rb').read()).hexdigest()[:8]
    rows=[(L("الجزء المستخدم","Part used"),c.get('part')),(L("الموطن","Origin"),c.get('origin')),
          (L("السعر المرجعي (درجة أولى)","Reference price (top grade)"),(c['price']+f'<small>{L("موثوقية الرقم: ","Confidence: ")}{c["conf"]}</small>') if c.get('price') else None),
          (L("أهم الدول المنتجة","Main producing countries"),c.get('countries')),(L("أهم الشركات المنتجة","Main producing companies"),c.get('companies'))]
    dl=''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k,v in rows if v)
    steps=('<ol class="lxs" aria-label="'+L("رحلة المكوّن","From source to perfume")+'">'+''.join(f'<li>{ic(k)}<span>{t}</span></li>' for k,t in c['steps'])+'</ol>') if c.get('steps') else ''
    srcs=g['src']+[s for s in c.get('src',[]) if s not in g['src']]
    sl='، '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in srcs)
    ep=f'<p><a class="lxep" href="{c["ep"]}" target="_blank" rel="noopener">{L("شاهد حلقته في مكونات نوتات","Watch its Notat Ingredients episode")}</a></p>' if c.get('ep') else ''
    return (f'<article class="rv lxg" id="{g["id"]}"><figure><img src="{src_img}" alt="{g["t"]}" loading="lazy"></figure>'
            f'<div><h3>{g["t"]}</h3><p class="lat">{c.get("sci","")}</p><dl>{dl}</dl><p style="margin:12px 0 0">{g["d"]}</p>{steps}{ep}'
            f'<p class="meta">{L("المصادر: ","Sources: ")}{sl}</p></div></article>')
def lex_p(draft=False):
    G=[g for g in D('glossary') if bool(g.get('draft'))==draft or (draft and False)]
    T=[g for g in G if not g.get('card')]; I=[g for g in G if g.get('card')]
    idx=('<p class="lxh">مصطلحات</p>'+''.join(f'<a href="#{g["id"]}">{g["t"]}</a>' for g in T)+'<p class="lxh">مكوّنات</p>'+''.join(f'<a href="#{g["id"]}">{g["t"]}</a>' for g in I))
    def nm(g): return ('<span class="ar" lang="ar" dir="rtl">'+g["lat"].replace('نوتات','نو&#1578;ات')+'</span>') if re.search('[؀-ۿ]',g["lat"]) else ('<span class="en" dir="ltr">'+g["lat"]+'</span>')
    items=''.join(f'<article class="lx rv" id="{g["id"]}"><h2>{g["t"]} {nm(g)}</h2><p>{g["d"]}</p><p class="meta">المصدر: '+'، '.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in g["src"])+'</p></article>' for g in T)
    ings='<h2 class="h2" id="ingredients" style="margin:56px 0 8px">مكتبة المكوّنات</h2><p class="lead">لكل مكوّن اسمه العلمي والجزء اللي يُستخدم منه وموطنه وسعره المرجعي، من مراجع علمية.</p><div class="ing" style="margin-top:28px">'+''.join(lex_card(g) for g in I)+'</div>'
    css=('<style>.lxi{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 30px}.lxi a{min-height:44px;display:inline-flex;align-items:center;padding:0 16px;border:1.5px solid var(--o);border-radius:999px;text-decoration:none;color:inherit;font-weight:700}'
     '.lx{padding:26px 0;border-top:1px solid var(--line,rgba(0,0,0,.12));scroll-margin-top:96px}.lx h2{font-weight:700;font-size:26px;margin:0 0 8px;line-height:1.5}.lx h2 .ar,.lx h2 .en{font-weight:400;font-size:18px;color:var(--m);margin-inline-start:8px}.lx p{max-width:760px}'
     '.lxc{display:grid;grid-template-columns:1fr;gap:18px;margin:18px 0 6px;padding:18px;border:1.5px solid var(--o);border-radius:18px}'
     '.lxp{margin:0}.lxp img{width:100%;aspect-ratio:16/5;object-fit:cover;border-radius:12px;display:block}.lxp figcaption{font-size:12px;margin-top:6px;opacity:.75}.lxnp{min-height:90px;border:1.5px dashed var(--o);border-radius:12px;display:flex;align-items:center;justify-content:center;text-align:center;padding:16px;font-size:14px;opacity:.8}'
     '.lxs{list-style:none;padding:0;margin:0 0 16px;display:flex;gap:6px}.lxs li{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;font-size:13px;line-height:1.5;position:relative}'
     '.lxs svg{width:44px;height:44px;padding:9px;border:1.5px solid var(--o);border-radius:50%;fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}'
     '.lxf{margin:0;display:grid;gap:4px}.lxf dt{font-weight:700;margin-top:8px}.lxf dd{margin:0}.lxf small{display:block;font-size:12.5px;opacity:.75;margin-top:4px}'
     '.lxh{width:100%;margin:6px 0 0;font-weight:700;font-size:14px;opacity:.7}.lxg{scroll-margin-top:96px}.lxg figure{margin:0}.lxg figcaption{font-size:11.5px;opacity:.7;margin-top:6px}.lxg .lxs{margin:16px 0 0}.lxg .lxs svg{width:38px;height:38px;padding:7px}.lxg .lxs li{font-size:12px}.lxep{display:inline-flex;align-items:center;min-height:44px;font-weight:700}'
     '@media(max-width:700px){.lxg dl{grid-template-columns:minmax(0,1fr);gap:2px}.lxg dd{margin-bottom:8px}.lxs li{font-size:12px}.lxs svg{width:38px;height:38px;padding:7px}.lxc{padding:14px}.lxp img{aspect-ratio:16/9}}</style>')
    lead='<section class="phead"><div class="wrap"><span class="cap" style="background:var(--d)">نوتات</span><p class="w">معجم نوتات العطري</p><p class="lead">مصطلحات العطر وموادها بلغة بسيطة، وكل تعريف معه مصدره.</p></div></section>'
    return buildx('lexicon-draft.html' if draft else 'lexicon.html', css+(lead.replace('معجم نوتات العطري','مسودة: مكوّنات الشهر الجديدة') if draft else lead)+f'<section class="sec" style="padding-top:10px"><div class="wrap"><nav class="lxi" aria-label="المصطلحات">{idx}</nav>{items}{ings}</div></section>')

DESC={'lex':'مصطلحات العطر ومكوّناته، وكل تعريف بمصدره.','film':'أعمال تستكشف ثقافة العطور وموروثها.','pod':'حوارات مع شخصيات وخبراء في عالم العطور.','comm':'لقاءات تجمع المهتمين والمختصين في العطور والعود.','news':'أخبار قطاع العطور كل يوم، بمصدرها.','ing':'مقاطع قصيرة، كل مقطع قصة مكوّن.','bull':'تقرير قطاعي أسبوعي يصدر كل أحد.','mom':'كل ثلاثاء لحظة غيّرت صناعة العطر.','lisan':'الدليل التوليدي لألفاظ اللهجة النجدية المحكية.'}
FIX = """<style>
.fz{margin-top:44px;border-top:1px solid var(--line);padding-top:28px}
.fz a{text-decoration:none;color:inherit}
.fsoc{display:flex;flex-wrap:wrap;gap:12px;list-style:none;margin:0;padding:0}
.fA .fsoc a{display:grid;place-items:center;width:48px;height:48px;border-radius:999px;border:1.5px solid rgba(244,237,228,.45);transition:background .2s,color .2s,border-color .2s}
.fA .fsoc a:hover,.fA .fsoc a:focus-visible{background:var(--w);color:var(--k,#353524);border-color:var(--w)}
.fmail{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 20px;border-radius:999px;border:1.5px solid rgba(244,237,228,.45);font-weight:700}
.fbar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:18px}
.fmeta{margin-top:26px;padding-top:20px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px 24px;font-size:15px;opacity:.85}
.fmeta a{text-decoration:none}.fspon{display:inline-flex;align-items:center;gap:10px;min-height:44px;font-weight:700;opacity:1}.lchip{display:inline-flex;align-items:center;background:#fff;border-radius:999px;padding:6px 16px}.lchip img{height:26px;width:auto;display:block}
.fB .fsoc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.fB .fsoc a{display:flex;align-items:center;gap:10px;min-height:52px;padding:0 16px;border-radius:16px;background:rgba(244,237,228,.08);font-weight:700}
.fB .fsoc a:hover{background:rgba(244,237,228,.16)}
@media(max-width:600px){.fB .fsoc{grid-template-columns:repeat(2,minmax(0,1fr))}}
.fC .fsoc{gap:4px}.fC .fsoc a{display:grid;place-items:center;width:48px;height:48px;opacity:.85}.fC .fsoc a:hover{opacity:1}
.fC .spon{margin-top:26px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:18px 22px;border-radius:18px;background:rgba(244,237,228,.07)}
.fC .spon b{font-family:var(--font-latin);font-style:italic;font-size:22px;font-weight:600}
button,input,select,textarea{font:inherit}
.fcopy{display:inline-flex;flex-wrap:wrap;gap:4px 14px;align-items:center}
.meta+h1,.meta+h2,.meta+h3,.bmeta+h2,.bmeta+h3{margin-top:14px!important;line-height:1.55!important}.feat h2,.feat h3,.mcard h3{line-height:1.55!important}
.day{font-family:var(--font-body)!important;font-weight:700;font-size:24px!important}.day small{font-weight:400}
.nlead{grid-template-columns:minmax(0,420px) minmax(0,1fr)!important}.nlead img{aspect-ratio:auto!important;object-fit:contain;height:auto;border-radius:18px}
@media(max-width:900px){.nlead{grid-template-columns:minmax(0,1fr)!important}.nlead img{max-width:520px}}
.ndate{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:6px 0 18px}.ndate label{font-weight:700}.ndate input{min-height:48px;border-radius:999px;border:1.5px solid var(--o);background:var(--w);color:var(--o);padding:0 16px;font-size:16px}.ndate button{min-height:44px;border-radius:999px;border:1.5px solid var(--o);background:transparent;color:var(--o);padding:0 16px;font-weight:700;cursor:pointer}
.cover{border:1.5px solid var(--o)}
html[lang=en] .dnav ul{gap:9px!important}
.hlead{max-width:720px;margin:18px auto 0;text-align:center}.ipills{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:28px auto 0;max-width:900px}.ipill{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;font-weight:700;text-decoration:none;border:1.5px solid var(--o)}.ipill:hover{transform:translateY(-1px)}
.art .kicker{margin:0 0 22px!important}.art h1{line-height:1.45!important;margin-top:0}
@media(min-width:1500px){.dnav ul{gap:13px!important;flex-wrap:nowrap}.nav{gap:14px;flex-wrap:nowrap}.dnav{order:2;margin-inline-start:auto}.dnav a{white-space:nowrap}.lang{order:3}}
@media(max-width:600px){.nav{flex-wrap:nowrap;gap:10px}.nav>a:first-child svg{width:88px;height:auto}.lang{padding:0 12px;margin-inline-start:auto;font-size:14px}}
.c,.dstrip small{font-size:15px!important}
.s,.ncard .s{font-size:16px!important}
.dstrip{top:76px}
@media(max-width:1499px){.dstrip{top:var(--hh,64px)}}
header nav a,footer a,.src a,.refs a,.sources a{min-height:44px;display:inline-flex;align-items:center}
footer a{padding-inline:4px}
.dict .pos,.refs,.src,.meta{color:#353524}
summary:focus-visible{outline:3px solid var(--o);outline-offset:3px}
.phead .w,.phead h1.w{margin:30px 0 0;line-height:1.35;font-weight:inherit}
@media(max-width:720px){.tbl thead{display:none}.tbl,.tbl tbody,.tbl tr,.tbl td{display:block;width:100%}.tbl tr{border-bottom:1px solid var(--d);padding:14px 0}.tbl td{border:0;padding:4px 0}}
details.mnav{position:relative}
@media(max-width:1499px){details.mnav[open]>:not(summary){position:absolute;inset-inline-end:0;top:100%;z-index:6;background:var(--w);min-width:min(320px,92vw);box-shadow:0 12px 30px rgba(0,0,0,.18);padding:12px 18px}}
</style><script>addEventListener('DOMContentLoaded',function(){var h=document.querySelector('header');if(h)document.documentElement.style.setProperty('--hh',h.offsetHeight+'px')})</script>"""

pages = {"index.html":home(),"films.html":films_p(),"podcast.html":pod_v(os.environ.get("POD_V","A")),"community.html":comm_p(),"news.html":news_p(),
         "ingredients.html":ing_p(),"bulletin.html":bull_v(os.environ.get("BULL_V","A")),"moments.html":mom_p(),"lisan.html":lisan_p(),"about.html":about_p(),"lodore.html":lodore_p(),"lexicon.html":lex_p(),"lexicon-draft.html":lex_p(True)}
for m in moms: pages[m['slug']+'.html'] = mom_page(m)
for n,h in pages.items():
    h = h.replace('href="c.html"','href="index.html"').replace('href="c-lisan.html"','href="lisan.html"').replace('href="c-about.html"','href="about.html"').replace('href="c-ingredients.html"','href="ingredients.html"')
    if n!='news.html': h = h.replace(' · ','، ')
    h = h.replace('</head>', FIX+'</head>', 1)
    if '<section class="phead">' in h and '<h1' not in h: h = re.sub(r'<p class="w">(.*?)</p>', r'<h1 class="w">\1</h1>', h, count=1)
    h = h.replace('مساحة جيم','مساحة\u00a0جيم').replace('مساحة Gym','مساحة\u00a0Gym')
    (OUT/n).write_text(h, encoding='utf-8')
print('built', len(pages))
