"""Internal links so search engines reach every page in two steps from the home page.
Adds a lexicon strip to home, news and ingredients, and a latest-pages list to home (AR + EN).
Run after pages_plus.py, before forms.py and seo.py: python3 src/links.py <repo>. Safe to run again."""
import re,os,sys,json
R=sys.argv[1]; J=lambda p: json.load(open(f'{R}/{p}',encoding='utf8'))
CSS=('<style>.lxg2{list-style:none;padding:0;margin:26px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:26px 18px}.lxg2 a{display:block;text-decoration:none;color:inherit}'
 '.lxg2 img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:18px;display:block}.lxg2 b{display:block;font-size:20px;margin:10px 0 0}.lxg2 a:hover b{text-decoration:underline}'
 '.lnew{list-style:none;padding:0;margin:30px 0 0;max-width:820px}.lnew a{display:block;border-top:1px solid var(--b);padding:14px 0;text-decoration:none;color:inherit}.lnew span{display:block;font-size:16px;color:var(--m)}.lnew b{font-size:20px}.lnew a:hover b{text-decoration:underline}'
 '.lkc{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:18px 0 0}.lkc a{min-height:44px;display:inline-flex;align-items:center;padding:0 16px;border:1.5px solid var(--o);border-radius:999px;text-decoration:none;color:inherit;font-weight:700}'
 '@media(max-width:800px){.lxg2{grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 10px}.lxg2 b{font-size:17px;margin-top:6px}.lxg2 img{border-radius:14px}}</style>')
for lang in ('ar','en'):
    ar=lang=='ar'; L=lambda a,b:a if ar else b; pre='' if ar else 'en/'; up='' if ar else '../'; d='data' if ar else 'data_en'
    G=[(x['id'],x['t'],x['card']['img']) for x in J(d+'/glossary.json') if os.path.exists(f'{R}/{pre}lexicon/{x["id"]}.html') and x.get('card')]
    chips='<ul class="lkc">'+''.join(f'<li><a href="lexicon/{i}">{t}</a></li>' for i,t,_ in G)+'</ul>'
    grid='<ul class="lxg2">'+''.join(f'<li><a href="lexicon/{i}"><img src="{up}{im}" alt="" loading="lazy" width="800" height="1000"><b>{t}</b></a></li>' for i,t,im in G[:8])+'</ul>'
    new=[]
    p=max(J(d+'/podcast.json'),key=lambda x:x['date']); new.append((L('من البودكاست','From the podcast'),p['title'],f'podcast/ep-{int(p["no"])}'))
    for f in J(d+'/films.json')[:2]: new.append((L('فيلم وثائقي','Documentary'),f['title'],f'films/{f["id"]}'))
    b=max(J(d+'/bulletin.json'),key=lambda x:x['no']); new.append((L('النشرة الاقتصادية، العدد ','Economic bulletin, issue ')+str(int(b['no'])),b['topic'],f'bulletin/{b["no"]}/'))
    new=[n for n in new if os.path.exists(f'{R}/{pre}{n[2]}'+('index.html' if n[2].endswith('/') else '.html'))]
    nl='<ul class="lnew">'+''.join(f'<li><a href="{u}"><span>{k}</span><b>{t}</b></a></li>' for k,t,u in new)+'</ul>'
    H=L('اقرأ في معجم نوتات','Read in the Notat lexicon')
    home=f'<!--lnk-->{CSS}<section class="sec" id="read" style="padding-top:0"><div class="wrap"><h2 class="h2">{H}</h2><p class="lead">{L("قصة كل مكوّن ومصادره، من العود إلى الفانيلا.","The story and sources of each ingredient, from oud to vanilla.")}</p>{grid}<p style="margin:26px 0 0"><a class="btn ghost" href="lexicon.html">{L("كل المعجم","The full lexicon")}</a></p>{nl}</div></section><!--/lnk-->'
    strip=f'<!--lnk-->{CSS}<section class="sec" id="read" style="padding-top:0"><div class="wrap"><h2 class="h2">{H}</h2>{chips}</div></section><!--/lnk-->'
    for pg,blk in (('index',home),('news',strip),('ingredients',strip)):
        fp=f'{R}/{pre}{pg}.html'; h=open(fp,encoding='utf8').read(); h=re.sub(r'<!--lnk-->.*?<!--/lnk-->','',h,flags=re.S)
        k=h.index('<section class="sec" id="lisan"') if pg=='index' else h.index('</main>')
        open(fp,'w',encoding='utf8').write(h[:k]+blk+h[k:])
print('links ok',len(G))
