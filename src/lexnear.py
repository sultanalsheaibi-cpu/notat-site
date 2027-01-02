"""«قريب منه» on every lexicon page (ar, en, fr, es): 4 to 6 other entries, each with a short reason taken from our own data.
Order of reasons: a molecule both pages list, then shared scent family and place in the perfume. Never "goes with" or "substitute for".
lexplus.py runs it on every build; safe to run again. Sources of a reason: data/lex_profiles (mols) and data/lex_facets.json.
Every entry gets at least MIN_IN links from other pages' lists. Usage: python3 src/lexnear.py <repo>"""
import re, os, sys, glob, json, collections, math, html
R = sys.argv[1] if len(sys.argv) > 1 else '.'
LO, HI, MIN_IN, MAX_IN = 4, 6, 2, 12
T = {'ar': dict(h='قريب منه', both='يجمعهم {}', has='جزيء {} موجود هنا', inn='جزيء موجود في {}', fam='نفس العائلة: {}', role='نفس المكان في العطر: {}', j='، ', a=' و', t1='مصطلح ثاني عن بناء العطر', t2='مصطلح ثاني عن العطور'),
     'en': dict(h='Related in the lexicon', both='Molecules in common: {}', both1='Molecule in common: {}', has='Contains: {}', inn='Molecule found in: {}', fam='Same family: {}', fam2='Same families: {}', role='Same notes: {}', j=', ', a=', ', t1='Another term about how a perfume is built', t2='Another perfume term'),
     'fr': dict(h='À voir aussi dans le lexique', both='Molécules en commun : {}', both1='Molécule en commun : {}', has='Contient : {}', inn='Molécule présente dans : {}', fam='Même famille : {}', fam2='Mêmes familles : {}', role='Même place dans le parfum : {}', j=', ', a=', ', t1='Un autre terme sur la construction du parfum', t2='Un autre terme de parfumerie'),
     'es': dict(h='Relacionados en el glosario', both='Moléculas en común: {}', both1='Molécula en común: {}', has='Contiene: {}', inn='Molécula presente en: {}', fam='Misma familia: {}', fam2='Mismas familias: {}', role='Mismo lugar en el perfume: {}', j=', ', a=', ', t1='Otro término sobre la construcción del perfume', t2='Otro término de perfumería')}
TERMS = {'t1': ['notes', 'pyramid', 'accord', 'families', 'fougere', 'chypre'], 't2': ['mukhammaria', 'mukhallat', 'aging', 'sillage', 'concentration', 'niche']}
# one molecule written in several ways
ALIAS = {'transanethole': 'anethole', '18cineole': 'eucalyptol', 'betamyrcene': 'myrcene', 'alphathujone': 'thujone', 'delta3carene': '3carene', 'phenylethylalcohol': 'phenethylalcohol',
         'mintcarvone': 'carvone', 'carawaycarvone': 'carvone', 'pentadecanolide': 'exaltolide', 'methylbetaorcinolcarboxylate': 'evernyl'}
# listed on the page, but the page itself says it is hardly there, comes from burning, or comes from another part; and ambrettolide, where the two pages draw two isomers
SKIP = {('ho-wood', 'camphor'), ('oud', 'benzaldehyde'), ('pine', 'vanillin'), ('ambrette', 'ambrettolide'),
        ('honey', 'phenylacetaldehyde'),  # smelled in mead, not in honey
        ('yarrow', 'chamazulene'),  # measured in its relatives
        ('carnation', 'isoeugenol'),  # not in the absolute
        ('vanilla', 'guaiacol')}  # true, but it only led to tars
MIRROR = {'spearmint': {'caraway', 'dill', 'palo-santo'}}  # the other form of carvone, with another smell
# names as they stand inside a sentence; the rest come from the pages
NAME = {'ar': {'methylisoeugenol': 'ميثيل أيزوأوجينول', 'betaionone': 'بيتا أيونون'},
        'en': {'thujone': 'thujone', 'zalphasantalol': 'alpha-santalol', 'alphasantalol': 'alpha-santalol'},
        'fr': {'thujone': 'thuyone', 'alphasantalol': 'alpha-santalol'},
        'es': {'thujone': 'tuyona', 'alphasantalol': 'alfa-santalol', 'betahimachalene': 'beta-himacaleno', 'patchoulol': 'pachulol'}}
FEM = {'fr': {'fruité': 'fruitée', 'floral': 'florale', 'vert': 'verte', 'herbacé': 'herbacée', 'épicé': 'épicée', 'boisé': 'boisée', 'terreux': 'terreuse', 'balsamique, résineux': 'balsamique', 'sucré': 'sucrée', 'fumé': 'fumée', 'animal': 'animale', 'marin': 'marine', 'musqué': 'musquée'},
       'es': {'cítrico': 'cítrica', 'afrutado': 'afrutada', 'especiado': 'especiada', 'amaderado': 'amaderada', 'terroso': 'terrosa', 'balsámico, resinoso': 'balsámica', 'dulce': 'dulce', 'ahumado': 'ahumada', 'marino': 'marina', 'almizclado': 'almizclada'},
       'en': {'balsamic, resinous': 'balsamic'}}
def key(n):
    k = re.sub(r'\(.*?\)', '', n.lower())
    for a, b in (('α', 'alpha'), ('β', 'beta'), ('γ', 'gamma'), ('δ', 'delta')): k = k.replace(a, b)
    k = re.sub(r'[^a-z0-9]', '', k); return ALIAS.get(k, k)
bare = lambda x: re.sub(r'\s+\(.*?\)', '', x).strip()  # without the second name in brackets
rd = lambda p: open(f'{R}/{p}', encoding='utf-8').read()
F = json.loads(rd('data/lex_facets.json'))['items']
ids = sorted(os.path.basename(p)[:-5] for p in glob.glob(f'{R}/lexicon/*.html'))
ids = [i for i in ids if all(os.path.exists(f'{R}/{l}/lexicon/{i}.html') for l in ('en', 'fr', 'es'))]
term = {i: g for g, v in TERMS.items() for i in v if i in ids}
ing = [i for i in ids if i not in term and F.get(i, {}).get('kind') in ('natural', 'molecule')]
mol = {}  # entry -> {molecule key: its place in the page's list}
for i in ing:
    f = f'data/lex_profiles/{i}.json'; mol[i] = {}
    if os.path.exists(f'{R}/{f}'):
        for n, m in enumerate(json.loads(rd(f)).get('mols') or []):
            k = key(m['n'][1])
            if '(synthetic' not in m['n'][1] and (i, k) not in SKIP: mol[i].setdefault(k, n)
nat = lambda i: F[i]['kind'] == 'natural'
def names(x):  # a name and the other names in its brackets
    return {key(y) for y in [x] + re.findall(r'\(([^)]*)\)', x)} - {''}
page = {}  # molecule key -> its own entry, only when the entry bears that molecule's name: Clearwood lists patchoulol but is not patchoulol
for i in ing:
    if nat(i) or not os.path.exists(f'{R}/data/lex_profiles/{i}.json'): continue
    own = names(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', rd(f'en/lexicon/{i}.html'), re.S)[1])) | {key(i.replace('-', ''))}
    for m in json.loads(rd(f'data/lex_profiles/{i}.json')).get('mols') or []:
        if key(m['n'][1]) in mol[i] and names(m['n'][1]) & own: page.setdefault(key(m['n'][1]), i)
df = collections.Counter(k for i in ing for k in mol[i])
OLD = re.compile(r'<!--near-->.*?<!--/near-->', re.S)
ar = {i: OLD.sub('', rd(f'lexicon/{i}.html')) for i in ids}
def common(a, b):
    return set() if b in MIRROR.get(a, ()) or a in MIRROR.get(b, ()) else set(mol[a]) & set(mol[b])
def body(i):  # entries the visitor already gets in "From Notat"
    m = re.search(r'<ul class="rel">.*?</ul>', ar[i], re.S)
    return set(re.findall(r'href="(?:\.\./lexicon/)?([\w-]+)"', m[0])) if m else set()
have = {i: body(i) for i in ids}
linked = collections.Counter(b for v in have.values() for b in v)
def score(a, b):
    A, B = F[a], F[b]; s = 0
    c = common(a, b)
    if c: s += 10 + sum(6 * math.log(len(ing) / df[k]) / (1 + .25 * (mol[a][k] + mol[b][k])) for k in c) / 3
    fa, fb = set(A['fam']), set(B['fam']); f = len(fa & fb) / max(1, len(fa | fb)); r = len(set(A['role']) & set(B['role'])) / max(1, len(set(A['role']) | set(B['role'])))
    if fa & fb: s += 4 * f + 1.5 * r + (.5 if A['kind'] == B['kind'] else 0) + (2.5 if A['fam'][:1] == B['fam'][:1] else 0)
    return s
S = {a: sorted(((score(a, b), b) for b in ing if b != a and b not in have[a]), key=lambda x: (-x[0], x[1])) for a in ing}
S = {a: [(s, b) for s, b in v if s > 0] for a, v in S.items()}
pick = {i: [] for i in ids}; into = collections.Counter()
for n in range(HI):  # one choice per page per round, so no entry takes all the links
    for a in sorted(ing, key=lambda i: (len(S[i]), i)):
        if len(pick[a]) > n: continue
        mols = sum(not nat(x) for x in pick[a]) if nat(a) else 0
        c = [(s - .35 * into[b], b) for s, b in S[a] if b not in pick[a] and into[b] < MAX_IN and not (nat(a) and not nat(b) and mols >= 3)]
        if c: s, b = max(c, key=lambda x: (x[0], x[1])); pick[a].append(b); into[b] += 1
for b in sorted(ing):  # an entry with too few links takes the place of the weakest choice on its nearest pages
    for s, a in S[b]:
        if into[b] + linked[b] >= MIN_IN: break
        if b in pick[a] or b in have[a]: continue
        w = [x for x in pick[a] if into[x] > MIN_IN and not (nat(a) != nat(x) and common(a, x))]  # never the molecule's own page or a source of it
        if len(pick[a]) < HI: pick[a].append(b); into[b] += 1
        elif w: x = min(w, key=lambda x: (score(a, x), x)); pick[a][pick[a].index(x)] = b; into[x] -= 1; into[b] += 1
for a in ing: pick[a].sort(key=lambda b: (-score(a, b), b))
for a, g in term.items():
    pick[a] = [b for b in TERMS[g] if b != a and b in ids and b not in have[a]]
    if len(pick[a]) < LO: pick[a] += [b for b in TERMS['t2' if g == 't1' else 't1'] if b in ids and b not in have[a]][:LO - len(pick[a])]
    for b in pick[a]: into[b] += 1
CSS = '<style>.near{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));column-gap:28px}.near a{display:flex;gap:14px;align-items:center;min-height:44px;padding:12px 0;border-top:1px solid var(--b);color:inherit;text-decoration:none}.near img{flex:none;width:64px;height:80px;object-fit:cover;border-radius:12px}.near b{display:block;font-size:19px;line-height:1.5}.near span{display:block;font-size:16px;line-height:1.6}.near a:hover b{text-decoration:underline}</style>'
done = 0
for l in ('ar', 'en', 'fr', 'es'):
    d = '' if l == 'ar' else l + '/'; t = T[l]; hub = rd(d + 'lexicon.html')
    lab = {(g, v): html.unescape(x) for g, v, x in re.findall(r'data-g="([fr])" data-v="(\w+)" data-l="([^"]+)"', hub)}
    P = {i: OLD.sub('', rd(f'{d}lexicon/{i}.html')) for i in ids}
    name = {i: re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', P[i], re.S)[1]).strip() for i in ids}
    mn = collections.defaultdict(collections.Counter)
    for i in ing:  # molecule names as the page itself writes them
        f = f'data/lex_profiles/{i}.json'
        if not os.path.exists(f'{R}/{f}'): continue
        ms = json.loads(rd(f)).get('mols') or []; c = re.findall(r'<figcaption><b>(.*?)</b><i dir="ltr"', P[i], re.S)
        if len(c) == len(ms):
            for m, x in zip(ms, c): mn[key(m['n'][1])][bare(x)] += 1
    def nm(k):  # one spelling per molecule
        if k in NAME[l]: return NAME[l][k]
        x = bare(name[page[k]]) if k in page else max(mn[k].items(), key=lambda x: (x[1], x[0]))[0]
        if l == 'ar' or x in ('Evernyl', 'Furaneol', 'Furanéol'): return x
        for g, v in (('α', ('alpha', 'alfa')), ('β', ('bêta' if l == 'fr' else 'beta',) * 2), ('δ', ('delta',) * 2)): x = x.replace(g, v[l == 'es'])
        x = re.sub(r'^\(Z\)-', '', x); return re.sub(r'(?<=-)[A-Z](?=[a-zéè]{3})', lambda m: m[0].lower(), x[0].lower() + x[1:])
    def why(a, b):
        if a in term: return t[term[b]]
        c = sorted(common(a, b), key=lambda k: (mol[a][k] + mol[b][k], k))[:2]
        if c:
            if any(page.get(k) == b for k in c) and nat(a): return t['inn'].format(name[a])
            if any(page.get(k) == a for k in c) and nat(b): return t['has'].format(nm(c[0]))
            return (t['both1'] if len(c) == 1 and 'both1' in t else t['both']).format(t['a'].join(nm(k) for k in c))
        f = [x for x in F[a]['fam'] if x in F[b]['fam']][:2]; r = [x for x in F[a]['role'] if x in F[b]['role']]
        low = (lambda x: x) if l == 'ar' else str.lower
        rl = lambda x: re.sub(r'^(note de |nota de )| note$', '', low(lab['r', x]))
        f = [FEM.get(l, {}).get(low(lab['f', x]), low(lab['f', x])) for x in f]; s = (t.get('fam2', t['fam']) if len(f) > 1 else t['fam']).format(t['a'].join(f))
        return s + ('<br>' + t['role'].format(t['a'].join(rl(x) for x in r)) if r else '')
    for a in ids:
        h = P[a]; px = re.search(r'src="((?:\.\./)+)assets/lex/', h)
        if not px or len(pick[a]) < 1: continue
        def li(b):
            im = next((f'assets/lex/t/{b}-{w}.webp' for w in (240, 480) if os.path.exists(f'{R}/assets/lex/t/{b}-{w}.webp')), f'assets/lex/{b}.jpg')
            return f'<li><a href="{b}"><img src="{px[1]}{im}" alt="" loading="lazy" decoding="async" width="64" height="80"><div><b>{name[b]}</b><span>{why(a, b)}</span></div></a></li>'
        s = f'<!--near-->{CSS}<h2 id="near">{t["h"]}</h2><ul class="near">{"".join(map(li, pick[a]))}</ul><!--/near-->'
        k = h.find('<section class="pfg">')
        if k < 0: m = re.search(r'<ul class="rel">.*?</ul>', h, re.S); k = m.end() if m else h.find('<h2 id="pf-src">')
        if k < 0: print('lexnear: no place on', d + a); continue
        g = h[:k] + s + h[k:]
        if g != rd(f'{d}lexicon/{a}.html'): open(f'{R}/{d}lexicon/{a}.html', 'w', encoding='utf-8').write(g); done += 1
few = [i for i in ids if len(pick[i]) < LO]; low = [i for i in ids if into[i] + linked[i] < MIN_IN]
print('lexnear', done, 'pages,', len(ids), 'entries; under', LO, 'links:', few, '; under', MIN_IN, 'incoming:', low)
if '--dump' in sys.argv: json.dump({'pick': pick, 'into': into, 'page': page, 'shared': {a: {b: sorted(common(a, b)) for b in pick[a]} for a in ing}}, open('/tmp/near.json', 'w'))
