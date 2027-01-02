"""«ركّب عطرك» as an arc, in four languages (chosen by the founder, 2 Jan 2027).
Usage: python3 src/blend_arc.py [out_dir]   (default: the repo itself)
Names, families and scent lines come from the published lexicon pages, so a new ingredient appears once its page and data/lex_blend.json entry exist."""
import re, json, html, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else R
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
STAR = {'top': 'bergamot neroli cardamom mandarin lavender mint basil pink-pepper lemon orange grapefruit ginger rosemary juniper mastic yuzu anise citron bitter-orange pine',
 'heart': 'rose jasmine saffron luban sambac orange-blossom tuberose geranium cinnamon narcissus ylang clove nutmeg magnolia osmanthus chamomile carnation rose-damask champaca blue-lotus',
 'base': 'oud-oil sandal patchouli vetiver musk benzoin myrrh cedar-virginia tonka labdanum iris oakmoss cocoa opoponax civet styrax tolu-balsam guaiac tobacco honey'}
FAM = {'citrus': ('حمضي', 'Citrus', 'Agrumes', 'Cítrico'), 'fruit': ('فاكهي', 'Fruity', 'Fruité', 'Afrutado'), 'floral': ('زهري', 'Floral', 'Floral', 'Floral'), 'green': ('أخضر', 'Green', 'Vert', 'Verde'),
 'herbal': ('عشبي', 'Herbal', 'Herbacé', 'Herbal'), 'spice': ('تابلي', 'Spicy', 'Épicé', 'Especiado'), 'woody': ('خشبي', 'Woody', 'Boisé', 'Amaderado'), 'earthy': ('ترابي', 'Earthy', 'Terreux', 'Terroso'),
 'balsamic': ('بلسمي وراتنجي', 'Balsamic, resinous', 'Balsamique, résineux', 'Balsámico, resinoso'), 'gourmand': ('حلو', 'Sweet', 'Sucré', 'Dulce'), 'smoky': ('دخاني', 'Smoky', 'Fumé', 'Ahumado'),
 'animal': ('حيواني', 'Animalic', 'Animal', 'Animal'), 'marine': ('بحري', 'Marine', 'Marin', 'Marino'), 'musk': ('مسكي', 'Musky', 'Musqué', 'Almizclado')}
DT = {'ar': 'الرائحة', 'en': 'Scent', 'fr': 'Odeur', 'es': 'Olor'}
# Lines rewritten by hand where the card line is long, names a maker, or uses بهار (founder's rule: توابل / تابلي).
OWN = json.loads(rd('data/blend_lines.json'))
CUT = {'ar': r'(?:،\s*|\s+)(حسب|على كلام|على وصف|بوصف|عند)\s.*$', 'en': r'(?:,\s*|\s+)(says|say|according to|as described by|in the words of|by the account of|as \w+ describes)\s.*$', 'fr': r'(?:\s*,\s*|\s+)(selon|d’après|décrit par)\s.*$', 'es': r'(?:,\s*|\s+)(según|descrito por)\s.*$'}  # whole words only
def text(t):
    t = re.sub(r'<sup\b.*?</sup>', '', t, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', '', t))
    return re.sub(r'\s+', ' ', re.sub(r'[\u200e\u200f\u2060]', '', t)).strip()
def spice(t):
    for o, n in (('بهارية', 'تابلية'), ('بهارات', 'توابل'), ('بهاري', 'تابلي'), ('بهار', 'توابل')): t = t.replace(o, n)
    return t
def line(i, l, page):
    if i in OWN[l]: return OWN[l][i]
    m = re.search(rf'<dt>{DT[l]}</dt><dd>(.*?)</dd>', page, re.S); assert m, (l, i)
    t = re.sub(r'\s*\([^)]*\)$', '', text(m.group(1))); t = re.sub(CUT[l], '', t).strip(' ،.,;')
    return spice(t) if l == 'ar' else t
UI = {
'ar': dict(title='ركّب عطرك | معجم نوتات العطري', desc='لفّ القوس واختر مكوّنات الافتتاحية والقلب والقاعدة، وسمّ عطرك، واحفظ بطاقته.', h='ركّب عطرك', T=['الافتتاحية', 'القلب', 'القاعدة'], add=['أضفه للافتتاحية', 'أضفه للقلب', 'أضفه للقاعدة'],
 next='كمّل: ', see='شوف عطرك', rm='شيله', spin='لفّ القوس', find='ابحث', more='اقرأ عنه', one='تقدر تضيف واحد بعد، أو كمّل.', onfam='القوس على عائلة: ', prev='المكوّن السابق', nxt='المكوّن التالي', items='المكوّنات', layers='طبقات العطر',
 ph='اكتب اسم مكوّن', close='إغلاق', pick='أو اختر عائلة ونعرضها لك على القوس', none='ما لقينا هالاسم. جرّب كلمة ثانية أو عائلة.', known='المشهورة', name='سمّ عطرك', eg='مثلًا: صباح الهدا', mine='عطري', save='احفظ البطاقة أو شاركها', edit='عدّل الاختيار', again='ابدأ من جديد', bad='ما انحفظت الصورة. جرّب مرة ثانية.', done='انحفظت الصورة.', alt='بطاقة عطرك',
 note='تجربة للمتعة، مو وصفة للخلط. والزيوت المركّزة ممكن تأذي الجلد.', nos='هذي الصفحة تحتاج جافاسكربت. وتقدر تقرأ عن المكوّنات هنا:', y=' و'),
'en': dict(title='Compose your perfume | The Notat Fragrance Lexicon', desc='Spin the arc, choose opening, heart and base ingredients, name your perfume and save its card.', h='Compose your perfume', T=['Opening', 'Heart', 'Base'], add=['Add to the opening', 'Add to the heart', 'Add to the base'],
 next='Next: ', see='See your perfume', rm='Remove', spin='Spin the arc', find='Search', more='Read more', one='Add one more, or carry on.', onfam='On the arc: ', prev='Previous ingredient', nxt='Next ingredient', items='Ingredients', layers='Perfume layers',
 ph='Type an ingredient', close='Close', pick='Or choose a family to see it on the arc', none='No such name here. Try another word or a family.', known='Best known', name='Name your perfume', eg='For example: Hada Morning', mine='My perfume', save='Save or share the card', edit='Edit', again='Start again', bad='The picture was not saved. Please try again.', done='Picture saved.', alt='Your perfume card',
 note='For fun, not a formula to mix. Concentrated oils can harm the skin.', nos='This page needs JavaScript. You can read about the ingredients here:', y=' & '),
'fr': dict(title='Composez votre parfum | Lexique du parfum Notat', desc='Faites tourner l’arc, choisissez les ingrédients de tête, de cœur et de fond, nommez votre parfum et enregistrez sa carte.', h='Composez votre parfum', T=['Tête', 'Cœur', 'Fond'], add=['Ajouter en tête', 'Ajouter en cœur', 'Ajouter en fond'],
 next='Suite : ', see='Voir votre parfum', rm='Retirer', spin='Tourner l’arc', find='Chercher', more='Détails', one='Ajoutez-en un autre, ou continuez.', onfam='Sur l’arc : ', prev='Ingrédient précédent', nxt='Ingrédient suivant', items='Ingrédients', layers='Étages du parfum',
 ph='Nom d’un ingrédient', close='Fermer', pick='Ou choisissez une famille à afficher sur l’arc', none='Aucun résultat. Essayez un autre mot ou une famille.', known='Les plus connus', name='Nommez votre parfum', eg='Par exemple : Matin d’Al-Hada', mine='Mon parfum', save='Enregistrer ou partager', edit='Modifier', again='Recommencer', bad='L’image n’a pas été enregistrée. Veuillez réessayer.', done='Image enregistrée.', alt='Carte de votre parfum',
 note='Pour le plaisir : ce n’est pas une formule à mélanger. Les huiles concentrées peuvent abîmer la peau.', nos='Cette page a besoin de JavaScript. Les ingrédients sont présentés ici :', y=' et '),
'es': dict(title='Compón tu perfume | Glosario del perfume de Notat', desc='Gira el arco, elige los ingredientes de salida, corazón y fondo, ponle nombre a tu perfume y guarda su tarjeta.', h='Compón tu perfume', T=['Salida', 'Corazón', 'Fondo'], add=['Añadir a la salida', 'Añadir al corazón', 'Añadir al fondo'],
 next='Sigue: ', see='Ver tu perfume', rm='Quitar', spin='Girar el arco', find='Buscar', more='Leer más', one='Añade otro o continúa.', onfam='En el arco: ', prev='Ingrediente anterior', nxt='Ingrediente siguiente', items='Ingredientes', layers='Capas del perfume',
 ph='Nombre de un ingrediente', close='Cerrar', pick='O elige una familia para verla en el arco', none='Sin resultados. Prueba con otra palabra o una familia.', known='Los más conocidos', name='Ponle nombre a tu perfume', eg='Por ejemplo: Mañana de Al-Hada', mine='Mi perfume', save='Guardar o compartir', edit='Cambiar', again='Reiniciar', bad='La imagen no se guardó. Inténtalo de nuevo.', done='Imagen guardada.', alt='Tarjeta de tu perfume',
 note='Es un juego, no una fórmula para mezclar. Los aceites concentrados pueden dañar la piel.', nos='Esta página necesita JavaScript. Puedes leer sobre los ingredientes aquí:', y=' y ')}
LS = ['ar', 'en', 'fr', 'es']; url = lambda l: f'https://notat.sa/{"" if l == "ar" else l + "/"}blend.html'
BL = json.loads(rd('data/lex_blend.json')); FI = json.loads(rd('data/lex_facets.json'))['items']
def shell(l):
    d = '' if l == 'ar' else l + '/'; s = rd(d + 'lexicon.html'); head, rest = s[:s.find('</head>')], s[s.find('</head>'):]
    u = UI[l]; e = html.escape
    for p in (r'<title>.*?</title>', r'<meta name="(?:description|keywords|robots)"[^>]*>', r'<meta property="og:[^"]*"[^>]*>', r'<meta name="twitter:[^"]*"[^>]*>', r'<link rel="(?:canonical|alternate)"[^>]*>', r'<script type="application/ld\+json">.*?</script>'): head = re.sub(p, '', head, flags=re.S)
    head = re.sub(r'<style>(?=\.lxi\{).*?</style>', '', head, flags=re.S).replace('lexicon.html', 'blend.html')
    meta = f'<title>{e(u["title"])}</title><meta name="description" content="{e(u["desc"])}"><link rel="canonical" href="{url(l)}">' + ''.join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">' for x in LS) + f'<link rel="alternate" hreflang="x-default" href="{url("en")}"><meta property="og:title" content="{e(u["title"])}"><meta property="og:description" content="{e(u["desc"])}"><meta property="og:url" content="{url(l)}">'
    head = re.sub(r'(<meta name="viewport"[^>]*>)', lambda m: m.group(1) + meta, head, count=1)
    top = rest[:rest.find('<main')]
    top = re.sub(r'<details class="lm">.*?</details>', lambda m: m.group(0).replace('lexicon.html', 'blend.html'), top, flags=re.S)
    foot = re.search(r'<footer.*?</footer>', rest, re.S).group(0); tail = ''.join(m.group(0) for m in re.finditer(r'<script[^>]*>.*?</script>', rest, re.S) if 'data-nl]' in m.group(0) or 'assets/search.js' in m.group(0))
    return head + top, foot + tail + '</body></html>'
def page(l):
    N = LS.index(l); d = '' if l == 'ar' else l + '/'; up = '' if l == 'ar' else '../'; u = UI[l]; e = html.escape; A = []
    for x in BL:
        i = x['id']; f = os.path.join(R, d, 'lexicon', i + '.html')
        if not os.path.exists(f): continue
        s = open(f, encoding='utf-8').read(); k = x.get('fam') or FI[i]['fam']; t = text(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
        A.append(dict(i=i, t=t, l=x['layer'], d=line(i, l, s), f=[FAM[z][N] for z in k]))
    ids = {a['i']: a for a in A}; star = [i for z in STAR.values() for i in z.split() if i in ids]
    for i in star: ids[i]['s'] = 1
    A = [ids[i] for i in star] + [a for a in A if 's' not in a]
    top, tail = shell(l); m = rd('src/blend_arc.html')
    nos = '<noscript><p>' + e(u['nos']) + '</p><p>' + ' · '.join(f'<a href="lexicon/{a["i"]}.html">{e(a["t"])}</a>' for a in A) + '</p></noscript>'
    logo = re.search(r'<svg role="img" aria-label="[^"]*" viewBox="0 0 320 136".*?</svg>', top, re.S).group(0)
    m = re.sub(r'\{\{(\w+)\}\}', lambda z: e(u[z.group(1)]), m).replace('%%NOS%%', nos).replace('%%UP%%', up)
    m = m.replace('%%UI%%', json.dumps({k: u[k] for k in ('T', 'add', 'next', 'see', 'rm', 'one', 'onfam', 'none', 'known', 'mine', 'bad', 'done', 'y', 'more', 'alt')}, ensure_ascii=False)).replace('%%LOGO%%', json.dumps(re.findall(r'<path[^>]* d="([^"]+)"', logo) or re.findall(r'd="([^"]+)"', logo)))
    m = m.replace('%%DATA%%', json.dumps(A, ensure_ascii=False).replace('<', '\\u003c').replace('}, {', '},\n{'))
    os.makedirs(os.path.join(OUT, d), exist_ok=True); open(os.path.join(OUT, d, 'blend.html'), 'w', encoding='utf-8').write(top + m + tail); return A
if __name__ == '__main__':
    for l in LS:
        A = page(l); print(l, len(A), 'longest:', max(len(a['d']) for a in A))
        for a in A:
            if len(a['d']) > 78: print('  LONG', a['i'], a['d'])
