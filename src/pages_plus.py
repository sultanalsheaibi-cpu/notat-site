"""Podcast episode pages, film pages, bulletin issue pages (Arabic + English), and working forms on every page.
Run after editorial.py, before seo.py: python3 src/pages_plus.py <repo>
Texts: data/episodes_text.json, data/bulletin_text.json. A new episode or issue without a text still gets a short page from podcast.json / bulletin.json."""
import re,os,sys,json,html,glob
R=sys.argv[1]; J=lambda p: json.load(open(f'{R}/{p}',encoding='utf8')); rd=lambda p: open(f'{R}/{p}',encoding='utf8').read()
def wr(p,s): os.makedirs(os.path.dirname(f'{R}/{p}') or '.',exist_ok=True); open(f'{R}/{p}','w',encoding='utf8').write(s)
src=open(os.path.dirname(os.path.abspath(__file__))+'/lex_pages.py',encoding='utf8').read()
CSS=re.search(r"CSS='''(.*?)'''",src,re.S)[1].replace('</style>','''.ppv{margin:26px 0 0;max-width:820px}.lyt{position:relative;display:block;border-radius:22px;overflow:hidden;aspect-ratio:16/9;background:#000;cursor:pointer;border:0;padding:0;width:100%}.lyt img{width:100%;height:100%;object-fit:cover;display:block}.lyt iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.lyt .pb{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:68px;height:68px;border-radius:50%;background:var(--w);color:var(--o);display:grid;place-items:center;font-size:24px}
.pph h1{font-family:var(--font-display);font-weight:400;font-size:clamp(40px,6vw,72px);line-height:1.4;margin:10px 0 8px;max-width:18ch}.pph .meta{font-size:16px;margin:0 0 14px}.pph .def{font-size:clamp(19px,1.7vw,22px);line-height:1.75;max-width:62ch;margin:0}
html[lang=en] .pph h1{font-family:var(--font-latin);font-style:italic;font-weight:600;line-height:1.15}
.note{background:var(--d);border-radius:18px;padding:16px 20px;font-size:17px;line-height:1.75;max-width:68ch;margin:0 0 8px}.tm{display:inline-flex;align-items:center;min-height:44px;font-weight:700;direction:ltr}
.lpb ul.pl{margin:0 0 16px;padding-inline-start:22px;max-width:68ch}.lpb ul.pl li{font-size:18px;line-height:1.75;margin:0 0 8px}.ppg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0 0 8px}.ppg img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:16px;display:block}
.ppk{margin:0 0 8px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px}.ppk div{border-top:1px solid var(--b);padding:14px 0}.ppk dt{font-size:16px}.ppk dd{margin:2px 0 0;font-weight:700;font-size:24px}.ppb{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 0}.pphead2{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:44px;align-items:start}.pphead2 img{width:100%;border-radius:14px;display:block}
/*clips*/.clips{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:22px;margin:0 0 8px}.clips .lyt{aspect-ratio:9/16}.clips h3{margin:12px 0 4px}.clips p{margin:0}
@media(max-width:800px){.ppg{grid-template-columns:repeat(2,minmax(0,1fr))}.pphead2{grid-template-columns:minmax(0,1fr)}.pphead2 img{max-width:200px}.pph h1{max-width:none}}@media(max-width:420px){.ppk{grid-template-columns:minmax(0,1fr)}}</style>''')
AM='يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()
EM='January February March April May June July August September October November December'.split()
def fd(d,ar): y,m,k=map(int,d.split('-')); return f'{k} {(AM if ar else EM)[m-1]} {y}'
e=lambda s: html.escape(str(s),quote=True)
def mmss(t): return f'{t//60}:{t%60:02d}' if t<3600 else f'{t//3600}:{t%3600//60:02d}:{t%60:02d}'
def shell(base_page,lang,path,url,main,title):
    """path: output file under the repo; url: site path without language prefix"""
    ar=lang=='ar'; h=rd(('' if ar else 'en/')+base_page+'.html'); h=re.sub(r'<!--seo-->.*?<!--/seo-->','',h,flags=re.S)
    a=h.index('<main>'); z=h.index('</main>')+7; h=h[:a]+f'<main>{CSS}{main}</main>'+h[z:]
    B='https://notat.sa'
    h=h.replace(f'{B}/{base_page}.html',f'{B}/{url}').replace(f'{B}/en/{base_page}.html',f'{B}/en/{url}')
    o='/en' if ar else ''; h=h.replace(f"T='{o}/{base_page}.html'",f"T='{o}/{url}'")
    h=re.sub(r'(<a class="lang" href=")[^"]+',r'\1'+(f'/en/{url}' if ar else f'/{url}'),h)
    up='../'*(path.count('/')-(0 if ar else 1))
    h=re.sub(r'(src|href)="(?!https?:|mailto:|tel:|#|/|data:)([^"]+)"',lambda m:f'{m[1]}="{up}{m[2]}"',h); h=re.sub(r'url\((["\']?)(?:\./)?((?:\.\./)*assets/)',lambda m:f'url({m[1]}{up}{m[2]}',h)
    if 'data-id=' in main and '.lyt' not in re.sub(re.escape(CSS),'',h).split('<script')[-1]:
        h=h.replace('</body>',"<script>document.querySelectorAll('.lyt[data-id]').forEach(function(b){b.addEventListener('click',function(){if(b.querySelector('iframe'))return;var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+b.dataset.id+'?autoplay=1';f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.title=b.getAttribute('aria-label')||'';b.appendChild(f)})})</script></body>",1)
    wr(path,h)
P_=lambda t:f'<p>{t}</p>'; A=lambda ar:'' if ar else '../'
def link(i,u,pre,txt,short): return f'<!--{pre}--><p style="margin:12px 0 0"><a class="ytl" href="{u}">{txt}</a></p><!--/{pre}-->'
rel=lambda rows,ar:'<h2>'+('من نوتات' if ar else 'From Notat')+'</h2><ul class="rel">'+''.join(f'<li><a href="{q}"><span>{k}</span><b>{t}</b></a></li>' for k,t,q in rows if not q.startswith('lexicon/') or os.path.exists(f'{R}/{q}.html'))+'</ul>'
vid=lambda yt,img,lab,ar:f'<div class="ppv"><button class="lyt" type="button" data-id="{yt}" aria-label="{e(lab)}"><img src="{A(ar)}{img}" alt=""><span class="pb" aria-hidden="true">▶</span></button></div>'
TX=J('data/episodes_text.json') if os.path.exists(f'{R}/data/episodes_text.json') else dict(pod={},film={})
PAGES=[]
for N,lang in enumerate(('ar','en')):
    ar=lang=='ar'; L=lambda a,b:a if ar else b; d='data' if ar else 'data_en'; pre='' if ar else 'en/'
    # ---- podcast
    for p in J(d+'/podcast.json'):
        n=int(p['no']); t=TX['pod'].get(str(n)); yt=f'https://www.youtube.com/watch?v={p["yt"]}'
        lead=t['lead'][N] if t else p.get('summary','')
        m=(f'<section class="phead"><div class="wrap pph"><p class="crumb"><a href="podcast.html">{L("بودكاست نوتات","Notat Podcast")}</a></p><h1>{p["title"]}</h1><p class="meta">{L("الحلقة","Episode")} {n}، {fd(p["date"],1)}، {L("مع","with")} {p["guest"]}</p>'.replace('، ', '، ' if ar else ', ').replace(fd(p["date"],1),fd(p["date"],ar))+f'<p class="def">{lead}</p>{vid(p["yt"],"assets/yt/"+p["yt"]+".jpg",L("تشغيل الحلقة","Play the episode")+": "+p["title"],ar)}</div></section>'
           f'<section class="sec" style="padding-top:30px"><div class="wrap"><div class="lpb">')
        if t and t.get('note'): m+=f'<p class="note">{t["note"][N]}</p>'
        if t: m+=f'<h2>{L("أهم ثلاث أفكار","Three ideas to take away")}</h2><ul class="pl">'+''.join(f'<li>{x}</li>' for x in t['take'][N])+'</ul>'
        if p.get('clips'):  # shorts cut from this episode
            m+=f'<h2>{L("مقاطع من الحلقة","Clips from the episode")}</h2><div class="clips">'+''.join(f'<div><button class="lyt" type="button" data-id="{c["yt"]}" aria-label="{e(L("تشغيل المقطع","Play the clip")+": "+c["title"])}"><img src="{A(ar)}assets/yt/{c["yt"]}.jpg" alt="" loading="lazy"><span class="pb" aria-hidden="true">▶</span></button><h3>{c["title"]}</h3><p>{c["hook"]}</p>'+(f'<p><a class="tm" href="{yt}&amp;t={c["t"]}s" target="_blank" rel="noopener" aria-label="{L("شاهد من الدقيقة","Watch from")} {mmss(c["t"])}">▶ {mmss(c["t"])}</a></p>' if c.get('t') else '')+'</div>' for c in p['clips'])+'</div>'
        m+=f'<h2>{L("ملخص الحلقة","What the episode covers") if t else L("فصول الحلقة","Chapters")}</h2>'+(f'<p>{L("هذا ملخص كتبه فريق نوتات، مو نصًا حرفيًا. الآراء لأصحابها، والوقت عند كل فصل يفتح لك الحلقة من مكانه.","This is a summary written by the Notat team, not a word-for-word transcript. Opinions belong to the speakers, and each time opens the episode at that point. The conversation is in Arabic.")}</p>' if t else '')
        S={c[0]:c[N+1] for c in t['ch']} if t else {}
        if set(S)-{c[0] for c in p.get('chapters',[])}: print('WARNING chapter times changed, text not shown: ep',n,sorted(set(S)-{c[0] for c in p.get('chapters',[])}))
        for s,name in p.get('chapters',[]): m+=f'<h3>{name}</h3>'+(P_(S[s]) if s in S else '')+f'<p style="margin:0"><a class="tm" href="{yt}&amp;t={s}s" target="_blank" rel="noopener" aria-label="{L("شاهد من الدقيقة","Watch from")} {mmss(s)}">▶ {mmss(s)}</a></p>'
        R_=[((r[0],r[2]) if ar else (r[1],r[3]))+(r[4],) for r in (t or {}).get('rel',[])]
        m+=rel(R_+[(L('كل الحلقات','All episodes'),L('بودكاست نوتات','Notat Podcast'),'podcast.html')],ar)+'</div></div></section>'
        shell('podcast',lang,f'{pre}podcast/ep-{n}.html',f'podcast/ep-{n}',m,p['title']); 
    # ---- films
    for f in J(d+'/films.json'):
        t=TX['film'].get(f['id']); about=f['about']; st=f['stills'][:6]
        pst=f['poster'] if f['poster'].startswith('assets') else 'assets/'+f['poster']
        m=(f'<section class="phead"><div class="wrap pph"><p class="crumb"><a href="films.html">{L("أفلام نوتات الوثائقية","Notat documentaries")}</a></p>')
        head=f'<h1>{f["title"]}</h1><p class="meta">{f["premiere"].replace(" · ",L("، ",", "))}</p><p class="def">{t["lead"][N] if t else f["tag"] or about[0]}</p>'
        if f.get('yt'): m+=head+vid(f['yt'],pst,L("تشغيل الفيلم","Play the film")+": "+f["title"],ar)
        else: m+=f'<div class="pphead2"><div>{head}</div><img src="{A(ar)}{pst}" alt="{L("ملصق فيلم","Poster of")} {e(f["title"])}"></div>'
        m+=f'</div></section><section class="sec" style="padding-top:30px"><div class="wrap"><div class="lpb"><h2>{L("عن الفيلم","About the film")}</h2>'+''.join(map(P_,about))
        if t:
            m+=f'<h2>{L("الفيلم بالكتابة","The film in writing")}</h2><p>{L("ملخص كتبه فريق نوتات لمحطات الفيلم.","A summary of the film’s stops, written by the Notat team. The film is in Arabic.")}</p>'+''.join(f'<h3>{s[N]}</h3><p>{s[N+2]}</p>' for s in t['sec'])
        if f.get('clips'):  # shorts cut from this film
            m+=f'<h2>{L("مقاطع من الفيلم","Clips from the film")}</h2><div class="clips">'+''.join(f'<div><button class="lyt" type="button" data-id="{c["yt"]}" aria-label="{e(L("تشغيل المقطع","Play the clip")+": "+c["title"])}"><img src="{A(ar)}assets/yt/{c["yt"]}.jpg" alt="" loading="lazy"><span class="pb" aria-hidden="true">▶</span></button><h3>{c["title"]}</h3><p>{c["hook"]}</p>'+(f'<p><a class="tm" href="https://www.youtube.com/watch?v={f["yt"]}&amp;t={c["t"]}s" target="_blank" rel="noopener" aria-label="{L("شاهد من الدقيقة","Watch from")} {mmss(c["t"])}">▶ {mmss(c["t"])}</a></p>' if c.get('t') else '')+'</div>' for c in f['clips'])+'</div>'
        m+=f'<h2>{L("لقطات من الفيلم","Stills")}</h2><div class="ppg">'+''.join(f'<img src="{A(ar)}{s if s.startswith("assets") else "assets/"+s}" alt="{L("لقطة من فيلم","Still from")} {e(f["title"])}" loading="lazy">' for s in st)+'</div>'
        R_=[((r[0],r[2]) if ar else (r[1],r[3]))+(r[4],) for r in (t or {}).get('rel',[['من المعجم','From the lexicon','الورد الطائفي','Taif rose','lexicon/rose'],['بودكاست نوتات','Notat Podcast','بتلة من السعودية إلى العالم','Batlah, from Saudi Arabia to the world','podcast/ep-5']])]
        m+=rel(R_+[(L('كل الأفلام','All films'),L('أفلام نوتات الوثائقية','Notat documentaries'),'films.html')],ar)+'</div></div></section>'
        shell('films',lang,f'{pre}films/{f["id"]}.html',f'films/{f["id"]}',m,f['title'])
    # ---- bulletin
    BT=J('data/bulletin_text.json') if os.path.exists(f'{R}/data/bulletin_text.json') else {}
    for b in J(d+'/bulletin.json'):
        t=BT.get(b['no']); cov=f'assets/bulletin/cover-{b["no"]}'+('' if ar or not os.path.exists(f'{R}/assets/bulletin/cover-{b["no"]}-en.jpg') else '-en')+'.jpg'
        m=(f'<section class="phead"><div class="wrap pph"><p class="crumb"><a href="bulletin.html">{L("النشرة الاقتصادية","Economic bulletin")}</a></p><div class="pphead2"><div><h1 style="font-size:clamp(32px,4.4vw,54px);max-width:none">{b["topic"]}</h1><p class="meta">{L("العدد","Issue")} {b["no"]}{L("، ",", ")}{fd(b["date"],ar)}{L("، إعداد نوتات للأبحاث",", prepared by Notat Research")}</p>'
           f'<p class="def">{t["lead"][N] if t else b["outlook"]}</p><p class="ppb"><a class="btn" href="{A(ar)}{b["pdf"]}" download>{L("تحميل العدد كامل PDF","Download the full issue (PDF)")}</a></p></div><img src="{A(ar)}{cov}" alt="{L("غلاف العدد","Cover of issue")} {b["no"]}"></div></div></section>'
           f'<section class="sec" style="padding-top:30px"><div class="wrap"><div class="lpb"><h2>{L("أرقام العدد","The numbers")}</h2><dl class="ppk">'+''.join(f'<div><dt>{k[0]}</dt><dd><bdi>{k[1]}</bdi>{(" <small style=\"display:block;font-weight:400;font-size:16px;line-height:1.6\">"+k[2]+"</small>" if len(k[2] or "")>9 else " <small><bdi>"+k[2]+"</bdi></small>") if len(k)>2 and re.search(r"[0-9]",k[2] or "") else ""}</dd></div>' for k in b['kpis'])+'</dl>')
        if t:
            m+=''.join(f'<h2>{s[N]}</h2>'+''.join(map(P_,s[N+2])) for s in t['sec'])+(f'<h2>{L("رأي نوتات","The Notat view")}</h2><p>{t["view"][N]}</p>' if t.get('view') else '')
        else: m+=f'<h2>{L("أبرز النقاط","Key points")}</h2><ul class="pl">'+''.join(f'<li>{x}</li>' for x in b['points'])+'</ul>'
        m+=(f'<h2>{L("المصادر والإفصاح","Sources and disclosure")}</h2><p>{L("هذي الصفحة ملخص للعدد. ومصدر كل رقم وجدوله موجودان داخل ملف PDF، مع درجة موثوقيته: رسمي، أو بيوت أبحاث، أو صحافة. وإذا اختلفت الصفحة عن الملف، فالمعتمد هو النسخة العربية من الملف.","This page is a summary of the issue. The source of every figure, with its table and reliability tag (official, research house or press), is in the PDF. If this page and the file differ, the Arabic edition of the file prevails.")}</p>'
            f'<p class="note">{L("نوتات غير مرخصة من هيئة السوق المالية. المحتوى للمعلومات فقط، وليست توصية بشراء أو بيع أي ورقة مالية. والسوق الموازية نمو للمستثمرين المؤهلين فقط.","Notat is not licensed by the Saudi Capital Market Authority. This is information only and not a recommendation to buy or sell any security. The parallel market, Nomu, is for qualified investors only.")}</p>')
        m+=rel([(L('كل الأعداد','All issues'),L('النشرة الاقتصادية','Economic bulletin'),'bulletin.html'),(L('أخبار نوتات','Notat news'),L('أخبار العطور والتجميل اليومية','Daily fragrance and beauty news'),'news.html')],ar)+'</div></div></section>'
        shell('bulletin',lang,f'{pre}bulletin/{b["no"]}/index.html',f'bulletin/{b["no"]}/',m,b['topic'])
# ---- links from the listing pages (rebuilt each run)
def clean(h,k): return re.sub(rf'<!--{k}-->.*?<!--/{k}-->','',h,flags=re.S)
for N,pre in enumerate(('','en/')):
    ar=N==0
    h=clean(rd(pre+'podcast.html'),'pp')
    for p in J(('data' if ar else 'data_en')+'/podcast.json'):
        n=int(p['no']); k=h.find(f'data-id="{p["yt"]}"'); e_=h.find('</article>',k); y=h.find('<details',k,e_ if e_>0 else None)
        if y<0: y=h.rfind('watch?v='+p['yt']+'"'); y=h.index('</p>',y)+4 if y>0 else -1
        z=y if k>0 else -1
        s=f'<!--pp--><p style="margin:6px 0 0"><a class="ytl" href="podcast/ep-{n}">{"اقرأ ملخص الحلقة" if ar else "Read the episode summary"}</a></p><!--/pp-->'
        if z>0: h=h[:z]+s+h[z:]
        else: print('podcast link not placed',n,pre)
    wr(pre+'podcast.html',h)
    h=clean(rd(pre+'films.html'),'pp')
    for f in J(('data' if ar else 'data_en')+'/films.json'):
        k=h.index(f'id="{f["id"]}"'); z=h.index('<h3',k)
        z=h.rfind('</div></div>',k,z)
        h=h[:z]+f'<!--pp--><p style="margin:14px 0 0"><a class="ytl" href="films/{f["id"]}">{"صفحة الفيلم" if ar else "Film page"}</a></p><!--/pp-->'+h[z:]
    wr(pre+'films.html',h)
    h=clean(rd(pre+'bulletin.html'),'pp')
    for b in J(('data' if ar else 'data_en')+'/bulletin.json'):
        s=f'<!--pp--> <a class="ytl" style="margin-inline-start:12px" href="bulletin/{b["no"]}/">{"اقرأ العدد" if ar else "Read the issue"}</a><!--/pp-->'
        out='';i=0;c=0
        for mm in re.finditer(r'<a class="btn[^"]*"[^>]*notat-'+b['no']+r'\.pdf[^>]*>.*?</a>',h): out+=h[i:mm.end()]+s; i=mm.end(); c+=1
        h=out+h[i:]
        if not c: print('bulletin link not placed',b['no'],pre)
    wr(pre+'bulletin.html',h)
# llms.txt
t=re.sub(r'\n## الحلقات.*?(?=\n## |\Z)','',rd('llms.txt'),flags=re.S); t=re.sub(r'\n## أعداد النشرة.*?(?=\n## |\Z)','',t,flags=re.S).rstrip()
t+='\n\n## الحلقات | Episodes\n'+'\n'.join(f'- [{p["title"]}](https://notat.sa/podcast/ep-{int(p["no"])}): {p["guest"]}' for p in J('data/podcast.json'))+'\n\n## أعداد النشرة | Bulletin issues\n'+'\n'.join(f'- [{b["no"]}: {b["topic"]}](https://notat.sa/bulletin/{b["no"]}/)' for b in J('data/bulletin.json'))+'\n'
for f in J('data/films.json'): t=re.sub(r'(- \['+re.escape(f['title'])+r'[^\]]*\]\()https://notat.sa/films[^)]*',r'\1https://notat.sa/films/'+f['id'],t)
wr('llms.txt',t)
print('pages_plus ok')
