"""Full pages for selected news (Arabic + English) from data/stories.json, plus links from news.html.
Run after pages_plus.py and links.py, before forms.py and seo.py: python3 src/stories.py <repo>. Safe to run again."""
import re,os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
R=sys.argv[1]
if os.path.exists(f'{R}/data/stories.json'):
    ns={'__file__':os.path.dirname(os.path.abspath(__file__))+'/pages_plus.py'}
    src=open(ns['__file__'],encoding='utf8').read(); exec(src[:src.index("PAGES=[]")],ns)   # helpers only: CSS, shell, fd, rel
    shell,fd,rel=ns['shell'],ns['fd'],ns['rel']; S=json.load(open(f'{R}/data/stories.json',encoding='utf8'))
    for N,lang in enumerate(('ar','en')):
        ar=lang=='ar'; L=lambda a,b:a if ar else b; pre='' if ar else 'en/'; up='' if ar else '../'
        for s in S:
            K=[]
            def rf(t):
                def f(m):
                    if m[1] not in K: K.append(m[1])
                    return ('&rlm;' if ar else '')+f'&#8288;<sup><a href="#s-{m[1]}" aria-label="{L("المصدر","Source")} {K.index(m[1])+1}">{K.index(m[1])+1}</a></sup>'
                return re.sub(r'\s*\[([a-z_0-9]+)\]',f,t)
            m=(f'<section class="phead"><div class="wrap pph"><p class="crumb"><a href="news.html">{L("أخبار نوتات","Notat News")}</a></p><h1>{s["title"][N]}</h1><p class="meta">{fd(s["date"],ar)}، {L("فريق أبحاث نوتات","")}</p><p class="def">{rf(s["lead"][N])}</p></div></section>'
               '<section class="sec" style="padding-top:30px"><div class="wrap"><div class="lpb">')
            if not ar: m=m.replace(f'{fd(s["date"],ar)}، ',f'{fd(s["date"],ar)}, Notat Research Team')
            for h,a,b in s['secs']: m+=f'<h2>{h[N]}</h2>'+''.join(f'<p>{rf(x)}</p>' for x in (a if ar else b))
            m+=f'<h2>{L("المصادر","Sources")}</h2><ol class="src">'+''.join(f'<li id="s-{k}"><a href="{s["src"][k][1]}">{s["src"][k][0]}</a></li>' for k in K+[k for k in s['src'] if k not in K])+'</ol>'
            o=[x for x in S if x['id']!=s['id']][:2]
            m+=rel([(L('من المعجم','From the lexicon'),t[N],q) for q,t in s['rel']]+[(L('خبر موسّع','In depth'),x['title'][N],'news/'+x['id']) for x in o]+[(L('كل الأخبار','All news'),L('أخبار نوتات','Notat News'),'news.html')],ar)+'</div></div></section>'
            shell('news',lang,f'{pre}news/{s["id"]}.html',f'news/{s["id"]}',m,s['title'][N])
        fp=f'{R}/{pre}news.html'; h=open(fp,encoding='utf8').read(); h=re.sub(r'<!--sty-->.*?<!--/sty-->','',h,flags=re.S)
        box='<!--sty--><section class="sec" id="depth" style="padding:0 0 40px"><div class="wrap"><h2 class="h2">'+L('أخبار موسّعة','In depth')+'</h2><ul style="list-style:none;padding:0;margin:14px 0 0;max-width:820px">'+''.join(f'<li><a href="news/{s["id"]}" style="display:block;border-top:1px solid var(--b);padding:14px 0;text-decoration:none;color:inherit;font-weight:700;font-size:20px">{s["title"][N]}</a></li>' for s in S)+'</ul></div></section><!--/sty-->'
        k=h.index('</section>',h.index('<section class="phead"'))+10; open(fp,'w',encoding='utf8').write(h[:k]+box+h[k:])
    print('stories ok',len(S))
