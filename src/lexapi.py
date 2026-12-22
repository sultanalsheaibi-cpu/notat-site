"""Builds the lexicon as data, apart from any page design: api/v1/*.json.
Usage: lexapi.py OUTDIR   (not called by deploy.py; opening it to others is the founder's decision)
Rules: ids and numbers in data/lex_ids.json are never changed or reused; fields are only added inside v1; a removed or renamed field means v2."""
import json,os,sys,re,datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=sys.argv[1]; B='https://notat.sa/'
J=lambda p,d=None:json.load(open(f'{R}/{p}')) if os.path.exists(f'{R}/{p}') else d
F=J('data/lex_facets.json'); A={g['id']:g for g in J('data/glossary.json')}; E={g['id']:g for g in J('data_en/glossary.json')}
reg=J('data/lex_ids.json',{})
for i in A:
    if i not in reg: reg[i]=f'NL-{max([int(v[3:]) for v in reg.values()] or [0])+1:05d}'
json.dump(reg,open(f'{R}/data/lex_ids.json','w'),indent=1)
X=J('data/lexicon_pages.json',{}); KS=X.get('_src',{})
two=lambda t:{'ar':t[0] or None,'en':t[1] or None} if t and any(t) else None
clean=lambda t:re.sub(r'\s*\[[a-z0-9_]+\]','',t).strip()
KEYS=('id','number','type','name','scientific_name','part_used','summary','definition','definition_sources','url','kind','families','roles','extraction','regions','origin','image','sketch','videos','profile','reference_price','price_note','updated')
def wr(p,d):
    p=f'{OUT}/v1/{p}'; os.makedirs(os.path.dirname(p),exist_ok=True); json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
def entry(i):
    a,e,f=A[i],E.get(i,{}),F['items'].get(i,{}); p=J(f'data/lex_profiles/{i}.json'); ing=bool(f.get('kind'))
    page=lambda l:B+l+(f'lexicon/{i}.html' if os.path.exists(f'{R}/{l}lexicon/{i}.html') else f'lexicon.html#{i}')
    d={'id':i,'number':reg[i],'type':'ingredient' if ing else 'concept','name':{'ar':a['t'],'en':e.get('t')},'summary':{'ar':a['d'],'en':e.get('d')},'url':{'ar':page(''),'en':page('en/')},
       }
    x=X.get(i) or {}; ca,ce=a.get('card') or {},e.get('card') or {}
    if x.get('ar',{}).get('short'):
        ks=list(dict.fromkeys(re.findall(r'\[([a-z0-9_]+)\]',x['ar']['short'])))
        d['definition']={l:clean(x[l]['short']) for l in('ar','en')}; d['definition_sources']=[{'title':KS[k][0],'url':KS[k][1]} for k in ks if k in KS]
    else: d['definition']=d['summary']; d['definition_sources']=[{'title':t,'url':u} for t,u in a.get('src',[])]
    d['updated']=x.get('date') or '2026-12-20'; mol=F['items'].get(i,{}).get('kind')=='molecule'; d['scientific_name']=None if mol else ca.get('sci') or None; d['part_used']=None if mol else two([ca.get('part'),ce.get('part')])
    if ing: d.update(kind=f['kind'],families=f.get('fam',[]),roles=f.get('role',[]),extraction=f.get('ext',[]),regions=f.get('reg',[]),origin=two(f.get('land')),
       image=B+a['card']['img'] if a.get('card') else None, sketch=f'{B}assets/sketch/{i}.webp' if os.path.exists(f'{R}/assets/sketch/{i}.webp') else None, videos=[{'id':v,'url':'https://www.youtube.com/watch?v='+v,'title':{'ar':t,'en':None}} for v,t in f.get('film',[])])
    if p:
        d['profile']={'form':two(p['form']),'layers':{k:two(v) for k,v in (p.get('layers') or {}).items()} or None,'lasting':two(p.get('lasting')),'scent_part':{'name':two(p['part']['t']),'note':two(p['part']['d'])} if p.get('part') else None,
          'molecules':[{'name':two(m['n']),'formula':m['f'],'smiles':m.get('smiles'),'note':two(m['d'])} for m in p.get('mols') or []],'safety':two(p.get('safety')),'sources':[{'n':n+1,'title':s[0],'url':s[1]} for n,s in enumerate(p['src'])]}
        q=p.get('price'); d['reference_price']={'figure':q['fig'],'unit':two(q['unit']),'basis':two(q['basis']),'trade':two(q.get('trade')),'last_reviewed':q['date']} if q else None
        if not q: d['price_note']={'ar':'المادة محمية أو من حيوان، فما نعرض لها سعر.','en':'Protected or animal material, so no price is shown.'} if i in('oud','oud-oil','musk','ambergris') else {'ar':'ما لقينا سعر معلن لعبوة كيلو.','en':'We found no listed price for a 1 kg pack.'}
    return {k:d.get(k,[] if k in('families','roles','extraction','regions','videos') else None) for k in KEYS}
al=[entry(i) for i in A]; now=max(d['updated'] for d in al)
for d in al: wr(f'entries/{d["id"]}.json',d)
wr('index.json',{'name':{'ar':'معجم نوتات العطري','en':'The Notat Fragrance Lexicon'},'version':'1.1','updated':now,'license':None,'documentation':B+'api/v1/README.md','home':B+'lexicon.html','attribution':{'ar':'المصدر: معجم نوتات العطري، notat.sa','en':'Source: The Notat Fragrance Lexicon, notat.sa'},'count':len(al),
  'entries':[{k:d.get(k) for k in ('id','number','type','name','scientific_name','kind','families','roles','image','url','updated')}|{'data':f'{B}api/v1/entries/{d["id"]}.json'} for d in al]})
wr('vocabulary.json',{k:[{'id':i,'name':two(t)} for i,t in F[k].items()] for k in ('families','roles','extraction','regions')})
T={'type':['object','null'],'properties':{'ar':{'type':['string','null']},'en':{'type':['string','null']}},'required':['ar','en']}; U={'type':['string','null'],'format':'uri'}; W=lambda k:{'type':'array','items':{'enum':list(F[k])}}
N=lambda o:{**o,'type':[o['type'],'null']}
SRC={'type':'array','items':{'type':'object','required':['title','url'],'properties':{'n':{'type':'integer'},'title':{'type':'string'},'url':{'type':'string','format':'uri'}}}}
MOL={'type':'array','items':{'type':'object','required':['name','formula'],'properties':{'name':T,'formula':{'type':'string'},'smiles':{'type':['string','null']},'note':T}}}
PRO={'type':['object','null'],'properties':{'form':T,'layers':{'type':['object','null'],'properties':{k:T for k in('top','heart','base')}},'lasting':T,'scent_part':{'type':['object','null'],'properties':{'name':T,'note':T}},'molecules':MOL,'safety':T,'sources':SRC}}
PRI={'type':['object','null'],'required':['figure','unit','basis','last_reviewed'],'properties':{'figure':{'type':'string'},'unit':T,'basis':T,'trade':T,'last_reviewed':{'type':'string','format':'date'}}}
VID={'type':'array','items':{'type':'object','required':['id','url','title'],'properties':{'id':{'type':'string'},'url':{'type':'string','format':'uri'},'title':T}}}
DT={'type':'string','format':'date'}; ST={'type':['string','null']}; IMG=U
S={'$schema':'https://json-schema.org/draft/2020-12/schema','$id':B+'api/v1/schema.json','title':'Notat lexicon entry','type':'object','required':list(KEYS),'additionalProperties':True,
 'properties':{'id':{'type':'string','pattern':'^[a-z0-9-]+$'},'number':{'type':'string','pattern':'^NL-[0-9]{5}$'},'type':{'enum':['ingredient','concept']},'name':T,'scientific_name':ST,'part_used':T,'summary':T,'definition':T,'definition_sources':SRC,'url':T,'kind':{'enum':['natural','synthetic','molecule',None]},'families':W('families'),'roles':W('roles'),'extraction':W('extraction'),'regions':W('regions'),'origin':T,'image':IMG,'sketch':IMG,'videos':VID,'profile':PRO,'reference_price':PRI,'price_note':T,'updated':DT}}
wr('schema.json',S)
g=lambda d,s,p=[]:{'get':{'summary':d,'parameters':p,'responses':{'200':{'description':'OK','content':{'application/json':{'schema':s}}}}}}
wr('openapi.json',{'openapi':'3.1.0','info':{'title':'Notat Fragrance Lexicon','version':'1.1'},'servers':[{'url':B+'api/v1'}],'paths':{'/index.json':g('Every entry, short form',{'type':'object'}),'/vocabulary.json':g('Families, roles, extraction and regions',{'type':'object'}),'/entries/{id}.json':g('One full entry',{'$ref':'schema.json'},[{'name':'id','in':'path','required':True,'schema':{'type':'string'}}])}})
open(f'{OUT}/v1/README.md','w').write('''# Notat Fragrance Lexicon, data v1

- `index.json`: every entry, short form. `entries/{id}.json`: one full entry. `vocabulary.json`: names of families, roles, extraction methods and regions. `schema.json`: JSON Schema. `openapi.json`: OpenAPI 3.1.
- Every text is `{"ar": ..., "en": ...}`. A value we do not have is `null`; a list we do not have is `[]`. Every key is always present.
- `id` and `number` (NL-00001) never change and are never reused. Use `number` as your key.
- `definition` is the text on the lexicon page. `summary` is the shorter line on the card.
- `[2]` inside a profile or price text means the source whose `n` is 2 in `profile.sources`.
- `reference_price` is an example of a listed price per kilo on the date in `last_reviewed`. It is not the market price. When it is `null`, `price_note` says why.
- `safety` describes published rules. It is not medical or legal advice.
- `updated` is the date the content last changed. Fields may be added inside v1; removing or renaming a field means v2.
- `license` is `null`: terms of use are not decided yet, so do not reuse the text or pictures without written permission from Notat.

## Changes
- 1.1 (2026-12-22): page definitions, `summary`, `scientific_name`, `part_used`, `price_note`, `updated` per entry, full schema, this file. `latin` removed before the first release.
- 1.0 (2026-12-22): first internal version, never released.
''')
import jsonschema
v=jsonschema.Draft202012Validator(S); bad=[(d['id'],e.message[:120]) for d in al for e in v.iter_errors(d)]
print('lexapi:',len(al),'entries,',sum(bool(d['profile']) for d in al),'profiles, schema errors:',bad)
