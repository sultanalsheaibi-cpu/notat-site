"""Standalone lexicon pages, named social accounts on About, llms.txt. Run before seo.py: python3 src/lex_pages.py <repo>"""
import re, sys, json, html, datetime
R=sys.argv[1]; B='https://notat.sa'
J=lambda p: json.load(open(f'{R}/{p}',encoding='utf8'))
X=J('data/lexicon_pages.json'); SRC=X.pop('_src'); rd=lambda p: open(f'{R}/{p}',encoding='utf8').read()
def wr(p,s):
    import os; os.makedirs(os.path.dirname(f'{R}/{p}') or '.',exist_ok=True); open(f'{R}/{p}','w',encoding='utf8').write(s)
CSS='''<style>.lp{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:52px;align-items:start}.lp img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:28px;display:block}
.lp h1{font-family:var(--font-display);font-weight:400;font-size:clamp(56px,8vw,108px);line-height:1.3;margin:14px 0 0}.lp .lat{font-family:var(--font-latin);font-style:italic;font-weight:600;font-size:22px;margin:0 0 20px}
.lp .def{font-size:clamp(19px,1.7vw,22px);line-height:1.75;margin:0 0 24px;max-width:62ch}.crumb{font-size:15px;margin:0}.crumb a{display:inline-flex;min-height:44px;align-items:center}
.cite{display:flex;flex-wrap:wrap;align-items:center;gap:12px}.btn{border:0;cursor:pointer}.cite [role=status]{font-weight:700}
.lpb{max-width:820px}.lpb h2{font-family:var(--font-display);font-weight:400;font-size:clamp(34px,4vw,48px);line-height:1.45;margin:56px 0 12px}.lpb h2:first-child{margin-top:0}.lpb p{font-size:18px;line-height:1.75;margin:0 0 16px;max-width:68ch}
.lpf{margin:0;display:grid;grid-template-columns:minmax(0,200px) minmax(0,1fr)}.lpf dt,.lpf dd{margin:0;padding:14px 0;border-top:1px solid var(--b)}.lpf dt{font-weight:700}.lpf small{display:block;font-size:14px;margin-top:6px}
main sup{font-size:12px;line-height:0}main sup a{text-decoration:none;padding:6px 3px;font-weight:700}.srcs li{scroll-margin-top:110px}.srcs li:target{background:var(--d)}.lpb h3{font-size:20px;margin:24px 0 6px;line-height:1.6}.rel{list-style:none;margin:0;padding:0}.rel a{display:block;padding:16px 0;border-top:1px solid var(--b);text-decoration:none;color:inherit}.rel b{display:block;font-size:19px}.rel a:hover b{text-decoration:underline}.srcs{margin:0;padding-inline-start:22px}.srcs li{margin:0 0 18px;overflow-wrap:anywhere}.srcs a{padding-block:7px}
.lpb a:focus-visible,.lp a:focus-visible,.btn:focus-visible{outline:3px solid var(--o);outline-offset:3px}
html[lang=en] .lp h1,html[lang=en] .lpb h2{font-family:var(--font-latin);font-style:italic;font-weight:600;line-height:1.15}html[lang=en] .lp .lat{font-family:var(--font-display);font-style:normal;font-weight:400;font-size:30px}html[lang=en] .lpb h2{margin-bottom:18px}html[lang=en] .lp h1{font-size:clamp(48px,6vw,76px)}
@media(max-width:800px){.lp{grid-template-columns:minmax(0,1fr);gap:28px}.lp figure{order:2}.lp img{aspect-ratio:4/5;max-height:none}.lpf{grid-template-columns:minmax(0,1fr)}.lpf dd{border:0;padding-top:0}.lpf dt{padding-bottom:2px}}</style>'''
# extra rules, only on deep pages (with sections)
CSS2='<style>.tl{grid-template-columns:minmax(0,130px) minmax(0,1fr)}.tl dt{color:var(--o);font-size:20px}.lpb dl+p{margin-top:20px}html[lang=ar] .lpb h2{padding-inline-start:10px}.lpc{grid-template-columns:minmax(0,1fr)}@media(max-width:800px){.tl{grid-template-columns:minmax(0,1fr)}}</style>'
JS='''<script>document.getElementById('cb').addEventListener('click',function(){var t=this.dataset.c,s=document.getElementById('cs'),ok=this.dataset.ok,no=this.dataset.no;function f(){s.textContent=no+' '+t}try{navigator.clipboard.writeText(t).then(function(){s.textContent=ok},f)}catch(e){f()}})</script>'''
AM='يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر'.split()
EM='January February March April May June July August September October November December'.split()
def fd(d,ar): y,m,k=map(int,d.split('-')); return f'{k} {(AM if ar else EM)[m-1]} {y}'
def page(i,lang):
    ar=lang=='ar'; L=lambda a,b:a if ar else b; base='' if ar else 'en/'
    g=next(x for x in J('data/glossary.json' if ar else 'data_en/glossary.json') if x['id']==i); c=g.get('card') or {}; kind=X[i].get('kind','natural'); x=X[i][lang]; d=X[i]['date']; deep=bool(x.get('secs')) or kind!='natural'
    h=rd(base+'lexicon.html'); h=re.sub(r'<!--seo-->.*?<!--/seo-->','',h,flags=re.S)
    a=h.index('<main>'); z=h.index('</main>')+7
    e=lambda s: html.escape(s,quote=True)
    u=f'{B}/{base}lexicon/{i}'
    K=X[i]['srcs']; N=0 if ar else 1
    def rf(t): return re.sub(r'\s*\[([a-z_0-9]+)\]',lambda m:(((chr(0x200f) if ar else '')+chr(0x2060)) if deep else '')+f'<sup><a href="#s-{m[1]}" aria-label="{L("المصدر","Source")} {K.index(m[1])+1}">{K.index(m[1])+1}</a></sup>',t)
    org=(X[i].get('origin') or ['',''])[N]; ol=X[i].get('olabel',['الموطن','Origin'])[N]
    rows=[] if kind=='concept' else [(w[N],rf(w[2+N])) for w in X[i]['rows']]+[(L('الرائحة','Scent'),rf(x['scent']))] if kind=='molecule' else [(L('الاسم العلمي','Scientific name'),f'<i lang="la" dir="ltr">{c["sci"]}</i>'),(L('الجزء المستخدم','Part used'),c['part']),*[(w[N],rf(w[2+N])) for w in X[i].get('rows') or []],(ol,rf(org)),
      (L('الرائحة','Scent'),rf(x['scent'])),(L('السعر المرجعي','Reference price'),rf(X[i]['price'][N]) if X[i].get('price') else None),(L('أكبر المصدّرين والمستوردين','Main exporters and importers'),rf(X[i]['trade'][N]) if X[i].get('trade') else None)]
    S=[(k,SRC[k][0] if ar or len(SRC[k])<3 else SRC[k][2],SRC[k][1]) for k in K]
    cite=re.sub(r'\s*\[[a-z_0-9]+\]','',x['short'])+'\n\n'+L(f'«{g["t"]}»، معجم نوتات العطري، نوتات، {fd(d,1)}، {u}',f'“{g["t"]}”, The Notat Fragrance Lexicon, Notat, {fd(d,0)}, {u}')
    ext=lambda q:' target="_blank" rel="noopener"' if q.startswith('http') else ''
    H=lambda t:f'<h2>{t}</h2>'; P=lambda ps:''.join(f'<p>{rf(p)}</p>' for p in ps)
    DL=lambda kd,r:f'<dl class="lpf{" tl" if kd=="tl" else ""}">'+''.join(f'<dt>{a}</dt><dd>{rf(b)}</dd>' for a,b in r)+'</dl>'
    SEC=lambda q:H(q[0])+P(q[1])+(DL(*q[2]) if len(q)>2 else '')
    m=(f'<main>{CSS}{CSS2 if deep else ""}<section class="phead"><div class="wrap"><p class="crumb"><a href="lexicon.html">{L("معجم نوتات العطري","The Notat Fragrance Lexicon")}</a></p><div class="lp{" lpc" if kind=="concept" and not X[i].get("img") else ""}"><div><h1>{g["t"]}</h1><p class="lat">{g["lat"]}</p><p class="def">{rf(x["short"])}</p>'
      f'<div class="cite"><button class="btn" id="cb" type="button" data-c="{e(cite)}" data-ok="{L("انتسخ التعريف والمصدر","Definition and source copied")}" data-no="{L("انسخه من هنا:","Copy it here:")}">{L("نسخ التعريف مع المصدر","Copy definition and source")}</button><span id="cs" role="status"></span></div></div>'
      +(f'<figure style="margin:0"><img src="{"" if ar else "../"}{c.get("img") or X[i].get("img")}" alt="{e(x["alt"])}"></figure>' if (kind!='concept' or X[i].get('img')) else '')+'</div></div></section>'
      f'<section class="sec" style="padding-top:30px"><div class="wrap"><div class="lpb">'+(''.join(SEC(q) for q in x['secs']) if kind=='concept' else H(L("بطاقة المكوّن","At a glance"))+'<dl class="lpf">'+''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k,v in rows if v)+'</dl>'
      +(''.join(SEC(q) for q in x['secs']) if x.get('secs') else H(L('عن المكوّن','About the ingredient'))+P(x['more'])+H(L('القصة والتاريخ','Story and history'))+P(x['story'])))+(f'<p style="background:var(--d);border-radius:18px;padding:16px 20px">{X[i]["disc"][N]}</p>' if X[i].get('disc') else '')+H(L('أسئلة شائعة','Common questions'))+''.join(f'<h3>{q}</h3><p>{rf(w)}</p>' for q,w in x['faq'])
      +H(L('من نوتات','From Notat'))+'<ul class="rel">'+''.join(f'<li><a href="{q}"{ext(q)}><span>{k}</span><b>{t}</b></a></li>' for k,t,q in x['rel'])+'</ul>'
      +H(L('المصادر','Sources'))+'<ol class="srcs">'+''.join(f'<li id="s-{k}"><a href="{q}" target="_blank" rel="noopener" dir="auto">{t}</a></li>' for k,t,q in S)+f'</ol><p style="margin-top:20px">{L("آخر تحديث","Last updated")}: <time datetime="{d}">{fd(d,ar)}</time></p></div></div></section>{JS}</main>')
    h=h[:a]+m+h[z:]
    h=h.replace('https://notat.sa/lexicon.html',f'{B}/lexicon/{i}').replace('https://notat.sa/en/lexicon.html',f'{B}/en/lexicon/{i}').replace(f"T='{L('/en','')}/lexicon.html'",f"T='{L('/en','')}/lexicon/{i}'")
    h=re.sub(r'(src|href)="(?!https?:|mailto:|tel:|#|/|data:)([^"]+)"',r'\1="../\2"',h); h=re.sub(r'url\((["\']?)(?:\./)?((?:\.\./)*assets/)',r'url(\1../\2',h)
    # language button must point to the same term
    h=re.sub(r'(<a class="lang" href=")[^"]+',r'\1'+(f'../en/lexicon/{i}' if ar else f'../../lexicon/{i}'),h)
    wr(f'{base}lexicon/{i}.html',h)
for i in X:
    X[i].setdefault('date',datetime.date.today().isoformat())
    for l in ('ar','en'): page(i,l)
json.dump({'_src':SRC,**X},open(f'{R}/data/lexicon_pages.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for lang,p in (('ar','lexicon.html'),('en','en/lexicon.html')):
    h=re.sub(r'<!--lp-->.*?<!--/lp-->','',rd(p),flags=re.S)
    for i in X:
        k=re.search(rf'class="(?:rv lxg|lx rv)" id="{i}"',h)
        if not k: continue  # the page is already the finished garden page (lexui.py), which links every entry itself
        k=k.start(); k=h.index('<p class="meta">',k)
        h=h[:k]+f'<!--lp--><p><a class="lxep" href="lexicon/{i}">{"الصفحة الكاملة" if lang=="ar" else "Full page"}</a></p><!--/lp-->'+h[k:]
    wr(p,h)
ACC=[('إنستغرام','Instagram','@notatpodcast','https://www.instagram.com/notatpodcast'),('X','X','@Notatpodcast','https://x.com/Notatpodcast'),('يوتيوب','YouTube','@NotatPodcast','https://www.youtube.com/@NotatPodcast'),('تيك توك','TikTok','@notat_podcast','https://www.tiktok.com/@notat_podcast'),('سناب شات','Snapchat','notatpodcast','https://www.snapchat.com/add/notatpodcast'),('لينكدإن','LinkedIn','نوتات Notat','https://www.linkedin.com/company/نوتات-notat')]
for k,p in enumerate(('about.html','en/about.html')):
    h=re.sub(r'<!--acc-->.*?<!--/acc-->','',rd(p),flags=re.S)
    s='<!--acc--><section class="sec" id="accounts"><style>.acc{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 32px}.acc a{display:block;padding:18px 0;border-top:1px solid var(--b);text-decoration:none;color:inherit}.acc b{display:block;font-size:19px}.acc a:hover b{text-decoration:underline}@media(max-width:800px){.acc{grid-template-columns:minmax(0,1fr)}}</style><div class="wrap"><h2 class="h2">'+('حسابات نوتات الرسمية','Notat’s official accounts')[k]+'</h2><ul class="acc">'+''.join(f'<li><a href="{a[3]}" target="_blank" rel="me noopener"><b>{a[k]}</b><bdi>{a[2]}</bdi></a></li>' for a in ACC)+'</ul></div></section><!--/acc-->'
    wr(p,h.replace('</main>',s+'</main>',1))
g=J('data/glossary.json'); f=J('data/films.json'); m=J('data/moments.json')
t=['# نوتات | Notat','','> نوتات منصة عطرية ثقافية تُعنى بثقافة العطور والعود. Notat is a cultural platform on fragrance and oud.','','## الأقسام | Sections']
t+=[f'- [{a}]({B}/{q}): {b}' for a,b,q in [('عن نوتات','About','about.html'),('معجم نوتات العطري','Fragrance lexicon, each definition with its source','lexicon.html'),('الأخبار','Daily news','news.html'),('النشرة الاقتصادية','Weekly sector bulletin','bulletin.html'),('البودكاست','Podcast','podcast.html'),('الأفلام الوثائقية','Documentaries','films.html'),('لسان معتسال','Spoken Najdi Arabic project','lisan/'),('English','English edition','en/')]]
t+=['','## المعجم | Lexicon']+[f'- [{y["t"]} ({y["lat"]})]({B}/lexicon'+(f'/{y["id"]})' if y['id'] in X else f'.html#{y["id"]})') for y in g if not y.get('draft')]
t+=['','## الأفلام | Films']+[f'- [{y["title"]} ({y["en"]})]({B}/films.html): {y["premiere"]}' for y in f]
t+=['','## المقالات | Articles']+[f'- [{y["title"]}]({B}/{y["slug"]}.html)' for y in m]
t+=['','## الحسابات الرسمية | Official accounts']+[f'- [{a[1]}]({a[3]})' for a in ACC]
wr('llms.txt','\n'.join(t)+'\n')
