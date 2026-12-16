"""Automatic checks before any review: python3 src/lex_check.py <repo>. Exits 1 on failure."""
import json,re,sys,os
R=sys.argv[1]; X=json.load(open(R+'/data/lexicon_pages.json',encoding='utf8')); S=X.pop('_src'); bad=[]
BAN=['كمان','اطرش','بروحه','بروحها','طاح','يعملها','فخم','رائع']
for i,x in X.items():
    for l in('ar','en'):
        v=x[l]; n=len(re.sub(r'\[.*?\]','',v['short']).split())
        if not 40<=n<=60: bad.append(f'{i}/{l}: definition {n} words')
        T=[v['short'],*[x[k][l=='en'] for k in('origin','price','trade') if x.get(k)],*v['more'],*v['story'],*(a for _,a in v['faq']),v['scent']]; J=' '.join([v['short'],*T,v['title'],v['desc']])
        for b in BAN:
            if re.search(rf'(?<!\w){b}(?!\w)',J): bad.append(f'{i}/{l}: banned {b}')
        for t in T:
            if not re.search(r'\[[a-z_0-9]+\]',t): bad.append(f'{i}/{l}: no source: {t[:50]}')
        sent=[re.sub(r'\[.*?\]','',s).strip() for t in T for s in re.split(r'[.؟]',t)]; sent=[s for s in sent if len(s)>25]
        if len(sent)!=len(set(sent)): bad.append(f'{i}/{l}: repeated sentence')
        if len(v['desc'])>165: bad.append(f'{i}/{l}: description {len(v["desc"])} chars')
        if not os.path.exists(f'{R}/{"" if l=="ar" else "en/"}lexicon/{i}.html'): bad.append(f'{i}/{l}: page missing')
    a,e=x['ar'],x['en']
    for k in('more','story','faq','rel'):
        if len(a[k])!=len(e[k]): bad.append(f'{i}: {k} count differs')
    num=lambda v:sorted(re.findall(r'\d[\d,.]*\d|\d{2,}',' '.join([v['short'],*v['more'],*v['story'],*(q[1] for q in v['faq'])])))
    cit=lambda v:re.findall(r'\[([a-z_0-9]+)\]',' '.join([*v['more'],*v['story'],*(q[1] for q in v['faq'])]))
    if cit(a)!=cit(e): bad.append(f'{i}: citations differ')
    if set(num(a))^set(num(e)): print('note numbers',i,set(num(a))^set(num(e)))
    used=set(cit(a))|set(re.findall(r'\[([a-z_0-9]+)\]',a['scent']+x['origin'][0]+(x.get('price') or [''])[0]))
    if set(x['srcs'])-used: bad.append(f'{i}: unused sources {set(x["srcs"])-used}')
print('\n'.join(bad) or 'ALL CHECKS PASS'); sys.exit(bool(bad))
