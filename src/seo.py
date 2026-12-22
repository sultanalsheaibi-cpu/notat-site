"""SEO post-processing for notat.sa: per-page title/description, canonical, Open Graph, Twitter, JSON-LD, sitemap.xml, robots.txt.
Run after deploy: python3 seo.py <repo>"""
import os, re, sys, json, html, datetime
from PIL import Image
REPO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/notat-site'
B = 'https://notat.sa'
J = lambda p: json.load(open(f'{REPO}/{p}', encoding='utf-8'))
os.makedirs(f'{REPO}/assets/og', exist_ok=True)
def og_img(src, name, top=False, inset=0.0):
    if src and not src.startswith('assets/'): src = 'assets/' + src
    out = f'{REPO}/assets/og/{name}.jpg'
    if not os.path.exists(f'{REPO}/{src}'): return None
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(f'{REPO}/{src}'):
        im = Image.open(f'{REPO}/{src}').convert('RGB'); W, H = im.size
        if inset: im = im.crop((int(W*inset), int(H*inset), int(W*(1-inset)), int(H*(1-inset)))); W, H = im.size
        r = 1200/630
        if W/H > r: w = int(H*r); im = im.crop(((W-w)//2, 0, (W-w)//2+w, H))
        else: h = int(W/r); im = im.crop((0, 0 if top else (H-h)//3, W, (0 if top else (H-h)//3)+h))
        im.resize((1200, 630), Image.LANCZOS).save(out, quality=84, optimize=True, progressive=True)
    return f'{B}/assets/og/{name}.jpg'
# page: (ar title, ar desc, en title, en desc, image)
P = {
 'index': ('نوتات | منصة عطرية ثقافية', 'نوتات منصة إعلامية معرفية تُعنى بثقافة العطور والعود: لقاءات مجتمع، وأفلام وثائقية، وبودكاست، وأخبار يومية، ونشرة اقتصادية، ولسان معتسال.', 'Notat | A cultural fragrance platform', 'Notat is a knowledge media platform devoted to the culture of fragrance and oud: community gatherings, documentaries, a podcast, daily news, an economic bulletin and Lisan Mutasal.', 'assets/hero_oud.jpg'),
 'about': ('عن نوتات | من نحن وأهدافنا ومبادراتنا', 'تعرّف على نوتات: منصة وثائقية إبداعية للمحتوى الثقافي والمعرفي عن العطور والعود، وأهدافها، والمبادرات التي تقع تحتها.', 'About Notat | Who we are, our aim and initiatives', 'Meet Notat: a creative documentary platform for cultural content on fragrance and oud, its aim and the initiatives under it.', 'assets/about_screening.jpg'),
 'community': ('مجتمع نوتات | لقاءات العطور والعود', 'لقاءات مجتمع نوتات تجمع المهتمين والمختصين في العطور والعود: الضيوف، ومحاور كل لقاء، وصوره، وحجز اللقاء القادم.', 'Notat Community | Fragrance and oud gatherings', 'Notat Community gatherings bring together fragrance and oud enthusiasts and specialists: guests, topics, photos and booking for the next gathering.', None),
 'films': ('الأفلام الوثائقية | نوتات', 'أفلام نوتات الوثائقية عن ثقافة العطور وموروثها: رجال الورد، وثقافة البخور والورد في عُمان.', 'Documentaries | Notat', 'Notat documentaries on fragrance culture and heritage: The Rosemen, and incense and rose culture in Oman.', 'assets/rosemen/poster.jpg'),
 'podcast': ('بودكاست نوتات | حوارات مع صنّاع العطر', 'حلقات بودكاست نوتات مع صنّاع العطر وأهله، يقدّمها سلطان الشعيبي: الضيوف، ومحاور كل حلقة، وفصولها بالأوقات.', 'Notat Podcast | Conversations with fragrance makers', 'Notat Podcast episodes with fragrance makers, presented by Sultan Alsheaibi: guests, topics and timestamped chapters.', None),
 'lexicon': ('معجم نوتات العطري | مصطلحات العطر ومكوّناته', 'معجم عربي لمصطلحات العطر ومكوّناته: العود والعنبر واللابدنوم والورد الطائفي وغيرها، بالاسم العلمي والموطن والسعر المرجعي ومصادر علمية.', 'Notat Fragrance Lexicon | Perfume terms and ingredients', 'An Arabic-English lexicon of perfume terms and ingredients: oud, ambergris, labdanum, Taif rose and more, with scientific names, origins, reference prices and scholarly sources.', 'assets/lex/oud.jpg'),
 'ingredients': ('سلسلة مكونات عطرية | نوتات', 'مقاطع قصيرة تحكي قصة كل مكوّن عطري من أرضه: اللابدنوم، والنارنج، والتونكا، والفانيلا، والباتشولي.', 'Fragrance Ingredients | Notat', 'Short films telling the story of each fragrance ingredient from its land: Taif rose, oud, frankincense and more, with scientific ingredient cards.', 'assets/rose-field.jpg'),
 'news': ('أخبار العطور والتجميل اليومية | نوتات', 'أخبار يومية عن قطاع العطور والتجميل والأزياء ترصد أبرز النتائج والصفقات من مصادرها.', 'Daily fragrance and beauty news | Notat', 'Daily news on the fragrance, beauty and fashion industry, tracking the key results and deals from their sources.', None),
 'bulletin': ('النشرة الاقتصادية «نوتات للأبحاث» | قطاع العطور والتجميل', 'تقرير قطاعي أسبوعي كل أحد عن العطور والتجميل والأزياء في المنطقة: أحدث الأرقام من إفصاحات الشركات والبيانات وتقارير بيوت الاستثمار، بالعربي والإنجليزي.', 'Notat Research economic bulletin | Fragrance and beauty sector', 'A weekly sector report every Sunday on fragrance, beauty and fashion in the region: the latest figures from company disclosures, data and investment-house reports, in Arabic and English.', 'assets/bulletin/cover-03.jpg'),
 'moments': ('لحظات مفصلية | مقالات نوتات', 'كل ثلاثاء لحظة غيّرت صناعة العطر والجمال والأزياء خلال المئة سنة الأخيرة، في مقال صحفي.', 'Defining Moments | Notat articles', 'Every Tuesday, a moment that changed the fragrance, beauty and fashion industry over the past hundred years, told as a feature article.', None),
 'lisan': ('لسان معتسال | الدليل التوليدي لألفاظ اللهجة النجدية', 'لسان معتسال: مدوّنة ومعجم توليدي يحفظ ألفاظ اللهجة النجدية المحكية بشواهدها ومصادرها، أول منتجات نوتات.', 'Lisan Mutasal | The generative guide to spoken Najdi Arabic', 'Lisan Mutasal: a corpus and generative dictionary preserving spoken Najdi Arabic with attestations and sources, Notat’s first product.', 'assets/najd_door.jpg'),
 'lodore': ('لودوريه | راعي نوتات ووجهة عطور النيش', 'لودوريه وجهة سعودية لعطور النيش وراعي منصة نوتات: نبذة عنها وفروعها الخمسة في الرياض.', 'L’Odore | Notat’s sponsor and niche fragrance destination', 'L’Odore is a Saudi destination for niche fragrance and the sponsor of Notat: about L’Odore and its five stores in Riyadh.', 'assets/lodore/stores/mansard.jpg'),
}
P['editorial'] = ('سياسة التحرير | نوتات', 'من المسؤول عن محتوى نوتات، ومن يموّله، وكيف نختار الأخبار ونتحقق منها، وكيف نستخدم الذكاء الاصطناعي، وكيف نصحّح أخطاءنا.', 'Editorial Policy | Notat', 'Who is responsible for Notat’s content, who funds it, how we choose and check news, how we use AI, and how we correct errors.', None)
P['oud-index'] = ('مؤشر أسعار العود في السعودية: الخشب بالدرجة والدهن بالمنشأ | نوتات', 'كم سعر العود في السعودية؟ السعر الأوسط لأوقية خشب العود حسب النوع والدرجة، ولتولة دهن العود حسب المنشأ، من رصد نوتات لأسعار المتاجر الإلكترونية، مع طريقة الحساب.', 'Oud prices in Saudi Arabia: wood by grade, oil by origin | Notat', 'How much does oud cost in Saudi Arabia? Median prices per ounce of oud wood by type and grade and per tola of oud oil by origin, from Notat’s survey of online shops.', 'assets/lex/oud.jpg')
pod = J('data/podcast.json'); pod_en = J('data_en/podcast.json')
P['podcast'] = P['podcast'][:4] + (f'assets/yt/{sorted(pod, key=lambda e: -e.get("no", 0))[0]["yt"]}.jpg',)
mom = J('data/moments.json'); mom_en = {m['slug']: m for m in J('data_en/moments.json')}
for m in mom:
    e = mom_en.get(m['slug'], m)
    P[m['slug']] = (f'{m["title"]} | لحظات مفصلية', m.get('dek') or m['title'], f'{e["title"]} | Defining Moments', e.get('dek') or e['title'], m.get('img'))
LP = J('data/lexicon_pages.json') if os.path.exists(f'{REPO}/data/lexicon_pages.json') else {}
GL = {l: {g['id']: g for g in J(p) if not g.get('draft')} for l, p in (('ar', 'data/glossary.json'), ('en', 'data_en/glossary.json'))}
LSRC = LP.pop('_src', {})
for i in LP:
    a, b = GL['ar'][i], GL['en'][i]
    P['lexicon/' + i] = (LP[i]['ar']['title'], LP[i]['ar']['desc'], LP[i]['en']['title'], LP[i]['en']['desc'], (a.get('card') or {}).get('img') if LP[i].get('kind') != 'concept' else LP[i].get('img'))
# episode, film and issue pages (pages_plus.py)
TX = J('data/episodes_text.json') if os.path.exists(f'{REPO}/data/episodes_text.json') else {'pod': {}, 'film': {}}
BT = J('data/bulletin_text.json') if os.path.exists(f'{REPO}/data/bulletin_text.json') else {}
def cut(t, n=160):
    t = re.sub(r'<[^>]+>', '', t)
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip('،,.') + '…'
PLUS = {}
FI = {l: {f['id']: f for f in J(p)} for l, p in (('ar', 'data/films.json'), ('en', 'data_en/films.json'))}
BU = {l: {b['no']: b for b in J(p)} for l, p in (('ar', 'data/bulletin.json'), ('en', 'data_en/bulletin.json'))}
PO = {l: {int(e['no']): e for e in J(p)} for l, p in (('ar', 'data/podcast.json'), ('en', 'data_en/podcast.json'))}
for n, a in PO['ar'].items():
    b = PO['en'].get(n, a); t = TX['pod'].get(str(n)); k = f'podcast/ep-{n}'; PLUS[k] = ('ep', n)
    P[k] = (t['title'][0] if t and t.get('title') else f'{a["title"]} | بودكاست نوتات', cut(t['lead'][0] if t else a['summary']), t['title'][1] if t and t.get('title') else f'{b["title"]} | Notat Podcast', cut(t['lead'][1] if t else b['summary']), f'assets/yt/{a["yt"]}.jpg')
for i, a in FI['ar'].items():
    b = FI['en'].get(i, a); t = TX['film'].get(i); k = f'films/{i}'; PLUS[k] = ('film', i)
    P[k] = (f'{a["title"]} | فيلم وثائقي من نوتات', cut(t['lead'][0] if t else a['about'][0]), f'{b["title"]} | A Notat Documentary', cut(t['lead'][1] if t else b['about'][0]), 'assets/' + a['poster'].replace('assets/', ''))
for i, a in BU['ar'].items():
    b = BU['en'].get(i, a); t = BT.get(i); k = f'bulletin/{i}'; PLUS[k] = ('issue', i)
    im = f'assets/bulletin/og-{i}.jpg' if os.path.exists(f'{REPO}/assets/bulletin/og-{i}.jpg') else a['cover']
    P[k] = (t['title'][0] if t and t.get('title') else cut(a['topic'], 62) + f' | نشرة نوتات {i}', cut(t['lead'][0] if t else a['topic']), t['title'][1] if t and t.get('title') else cut(b['topic'], 62) + f' | Notat Bulletin {i}', cut(t['lead'][1] if t else b['topic']), im)
NW = {s['id']: s for s in J('data/stories.json')} if os.path.exists(f'{REPO}/data/stories.json') else {}
for i, s in NW.items():
    k = f'news/{i}'; PLUS[k] = ('story', i); P[k] = (s['title'][0], s['desc'][0], s['title'][1], s['desc'][1], f'assets/ig/{s["card"]}.jpg')
def url(page, lang):
    if page in PLUS: return f'{B}/' + ('' if lang == 'ar' else 'en/') + page + ('/' if PLUS[page][0] == 'issue' else '')
    if page.startswith('lexicon/'): return f'{B}/' + ('' if lang == 'ar' else 'en/') + page
    if lang == 'ar': return f'{B}/' + ('' if page == 'index' else (page + '/' if page in ('lisan', 'lodore') else page + '.html'))
    return f'{B}/en/' + ('' if page == 'index' else page + '.html')
ORG = {"@type": "Organization", "@id": B + "/#org", "name": "نوتات", "alternateName": "Notat", "url": B + "/", "logo": B + "/assets/og/index.jpg", "email": "s@notat.sa", "publishingPrinciples": B + "/editorial.html", "correctionsPolicy": B + "/editorial.html#fix", "ownershipFundingInfo": B + "/editorial.html#money", "founder": {"@type": "Person", "name": "سلطان الشعيبي", "alternateName": "Sultan Alsheaibi"},
       "sameAs": ["https://www.instagram.com/notatpodcast", "https://x.com/Notatpodcast", "https://www.youtube.com/@NotatPodcast", "https://www.tiktok.com/@notat_podcast", "https://www.snapchat.com/add/notatpodcast", "https://www.linkedin.com/company/نوتات-notat"],
       "sponsor": {"@type": "Organization", "name": "L’Odore", "url": "https://lodore.com"}}
def ld(page, lang, title, desc, img):
    g = [ORG]
    if page == 'index': g.append({"@type": "WebSite", "@id": B + "/#site", "url": B + "/", "name": "نوتات" if lang == 'ar' else "Notat", "inLanguage": lang, "publisher": {"@id": B + "/#org"}})
    if page == 'podcast':
        eps = pod if lang == 'ar' else pod_en
        g.append({"@type": "PodcastSeries", "name": "بودكاست نوتات" if lang == 'ar' else "Notat Podcast", "url": url(page, lang), "inLanguage": "ar", "author": {"@type": "Person", "name": "سلطان الشعيبي" if lang == 'ar' else "Sultan Alsheaibi"}, "publisher": {"@id": B + "/#org"}})
        for e in eps:
            g.append({"@type": "VideoObject", "name": e.get('title', ''), "description": e.get('summary', ''), "thumbnailUrl": f"{B}/assets/yt/{e['yt']}.jpg", "uploadDate": e['date'], "embedUrl": f"https://www.youtube.com/embed/{e['yt']}", "contentUrl": f"https://www.youtube.com/watch?v={e['yt']}", "inLanguage": "ar",
                      "hasPart": [{"@type": "Clip", "name": n, "startOffset": t, "url": f"https://www.youtube.com/watch?v={e['yt']}&t={t}s"} for t, n in e.get('chapters', [])]})
    if page.startswith('moment-'):
        m = next(x for x in mom if x['slug'] == page)
        g.append({"@type": "Article", "headline": title.split(' | ')[0], "description": desc, "datePublished": m['date'], "inLanguage": lang, "image": img, "author": {"@id": B + "/#org"}, "publisher": {"@id": B + "/#org"}, "mainEntityOfPage": url(page, lang)})
    SET = {"@type": "DefinedTermSet", "@id": url('lexicon', lang) + '#set', "name": "معجم نوتات العطري" if lang == 'ar' else "The Notat Fragrance Lexicon", "url": url('lexicon', lang), "inLanguage": lang, "publisher": {"@id": B + "/#org"}}
    term = lambda g: {"@type": "DefinedTerm", "name": g['t'], "alternateName": g['lat'], "description": re.sub(r'\s*\[[a-z_0-9]+\]', '', LP[g['id']][lang]['short']) if g['id'] in LP else g['d'], "url": url('lexicon/' + g['id'], lang) if g['id'] in LP else url('lexicon', lang) + '#' + g['id'], "inDefinedTermSet": {"@id": url('lexicon', lang) + '#set'}}
    if page == 'lexicon': g.append({**SET, "hasDefinedTerm": [term(x) for x in GL[lang].values()]})
    if page.startswith('lexicon/'): g += [SET, {"@type": "WebPage", "@id": url(page, lang), "url": url(page, lang), "name": title, "inLanguage": lang, "dateModified": LP[page[8:]]['date'], "publisher": {"@id": B + "/#org"}, "citation": [LSRC[k][1] for k in LP[page[8:]]['srcs']], "mainEntity": {**term(GL[lang][page[8:]]), "inLanguage": lang, "image": img}}]
    if page == 'oud-index':
        ox = J('data/oud_index.json')
        g.append({"@type": "Dataset", "@id": url(page, lang) + '#data', "name": "مؤشر نوتات لأسعار العود" if lang == 'ar' else "Notat Oud Price Index", "description": desc, "url": url(page, lang), "inLanguage": lang, "creator": {"@id": B + "/#org"}, "publisher": {"@id": B + "/#org"}, "datePublished": ox['date'], "dateModified": ox['date'], "temporalCoverage": ox['date'], "spatialCoverage": "Saudi Arabia", "isAccessibleForFree": True, "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": f"{B}/assets/data/notat-oud-index-{ox['date']}.csv"}})
    if page in PLUS:
        kd, i = PLUS[page]
        if kd == 'ep':
            e = PO[lang].get(i) or PO['ar'][i]
            g.append({"@type": "PodcastEpisode", "name": e['title'], "episodeNumber": i, "datePublished": e['date'], "description": desc, "url": url(page, lang), "inLanguage": "ar", **({"actor": {"@type": "Person", "name": e['guest']}} if i != 1 else {}), "partOfSeries": {"@type": "PodcastSeries", "name": "بودكاست نوتات" if lang == 'ar' else "Notat Podcast", "url": url('podcast', lang)}})
            g.append({"@type": "VideoObject", "name": e['title'], "description": desc, "thumbnailUrl": f"{B}/assets/yt/{e['yt']}.jpg", "uploadDate": e['date'], "embedUrl": f"https://www.youtube.com/embed/{e['yt']}", "contentUrl": f"https://www.youtube.com/watch?v={e['yt']}", "inLanguage": "ar", "hasPart": [{"@type": "Clip", "name": n, "startOffset": t, "url": f"https://www.youtube.com/watch?v={e['yt']}&t={t}s"} for t, n in e.get('chapters', [])]})
        if kd == 'film':
            f = FI[lang].get(i) or FI['ar'][i]
            g.append({"@type": "Movie", "name": f['title'], "alternateName": f['en'], "description": f['about'][0], "image": f"{B}/assets/{f['poster'].replace('assets/', '')}", "genre": "Documentary", "url": url(page, lang), "productionCompany": {"@id": B + "/#org"}, **({"sameAs": f"https://www.youtube.com/watch?v={f['yt']}"} if f.get('yt') else {})})
        if kd == 'story':
            s = NW[i]; g.append({"@type": "NewsArticle", "headline": title, "description": desc, "datePublished": s['date'], "inLanguage": lang, "image": img, "author": {"@id": B + "/#org"}, "publisher": {"@id": B + "/#org"}, "mainEntityOfPage": url(page, lang), "citation": [x[1] for x in s['src'].values()]})
        if kd == 'issue':
            b = BU[lang].get(i) or BU['ar'][i]
            g.append({"@type": "Report", "headline": b['topic'], "description": desc, "datePublished": b['date'], "inLanguage": lang, "image": img, "url": url(page, lang), "author": {"@id": B + "/#org"}, "publisher": {"@id": B + "/#org"}, "encoding": {"@type": "MediaObject", "contentUrl": f"{B}/{b['pdf']}", "encodingFormat": "application/pdf"}})
    if page == 'podcast':
        for e in (pod if lang == 'ar' else pod_en):
            g.append({"@type": "PodcastEpisode", "name": e['title'], "episodeNumber": int(e['no']), "datePublished": e['date'], "description": e.get('summary', ''), "url": f"https://www.youtube.com/watch?v={e['yt']}", "inLanguage": "ar", "partOfSeries": {"@type": "PodcastSeries", "name": "بودكاست نوتات" if lang == 'ar' else "Notat Podcast", "url": url('podcast', lang)}})
    if page == 'films':
        for f in J('data/films.json' if lang == 'ar' else 'data_en/films.json'):
            g.append({"@type": "Movie", "name": f['title'], "alternateName": f['en'], "description": f['about'][0], "image": f"{B}/assets/{f['poster']}", "genre": "Documentary", "productionCompany": {"@id": B + "/#org"}, **({"sameAs": f"https://www.youtube.com/watch?v={f['yt']}"} if f.get('yt') else {})})
    if page == 'community':
        for c in J('data/community.json' if lang == 'ar' else 'data_en/community.json'):
            if c.get('book_url') and c.get('upcoming', True) and c.get('iso'):
                g.append({"@type": "Event", "name": c.get('title', ''), "startDate": c['iso'], "url": c['book_url'], "organizer": {"@id": B + "/#org"}})
    g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "نوتات" if lang == 'ar' else "Notat", "item": url('index', lang)}] + ([] if page == 'index' else [{"@type": "ListItem", "position": 2, "name": title.split(' | ')[0], "item": url(page, lang)}] if not page.startswith("lexicon/") and page not in PLUS else [{"@type": "ListItem", "position": 2, "name": P[page.split("/")[0]][0 if lang == "ar" else 2].split(" | ")[0], "item": url(page.split("/")[0], lang)}, {"@type": "ListItem", "position": 3, "name": title.split(" | ")[0], "item": url(page, lang)}] if page in PLUS else [{"@type": "ListItem", "position": 2, "name": "معجم نوتات العطري" if lang == "ar" else "The Notat Fragrance Lexicon", "item": url("lexicon", lang)}, {"@type": "ListItem", "position": 3, "name": GL[lang][page[8:]]["t"], "item": url(page, lang)}])})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace('</', '<\\/') + '</script>'
def files():
    for f in sorted(os.listdir(REPO)):
        if f.endswith('.html'): yield f[:-5], 'ar', f'{REPO}/{f}'
    for d in ('lisan', 'lodore'):
        if os.path.exists(f'{REPO}/{d}/index.html'): yield d, 'ar', f'{REPO}/{d}/index.html'
    for f in sorted(os.listdir(f'{REPO}/en')):
        if f.endswith('.html'): yield f[:-5], 'en', f'{REPO}/en/{f}'
    for i in LP:
        yield 'lexicon/' + i, 'ar', f'{REPO}/lexicon/{i}.html'; yield 'lexicon/' + i, 'en', f'{REPO}/en/lexicon/{i}.html'
    for k, (kd, i) in PLUS.items():
        for l, b in (('ar', ''), ('en', 'en/')):
            f = f'{REPO}/{b}{k}' + ('/index.html' if kd == 'issue' else '.html')
            if os.path.exists(f): yield k, l, f
urls = []
# real lastmod: changes only when the visible content of a page changes
import hashlib
LMF = f'{REPO}/data/lastmod.json'; LM = json.load(open(LMF)) if os.path.exists(LMF) else {}
today = datetime.date.today().isoformat()
def stamp(key, h):
    m = re.sub(r'<!--.*?-->|\?v=[0-9a-f]+', '', h[h.find('<main'):h.find('</main>')], flags=re.S); k = hashlib.md5(m.encode()).hexdigest()
    if LM.get(key, [None])[0] != k: LM[key] = [k, today]
PREVIEW = {'lexicon-draft'}  # unpublished drafts: reachable by link, not indexed, not in sitemap
for page, lang, path in files():
    if page in PREVIEW:
        h = open(path, encoding='utf-8').read()
        if 'noindex' not in h: h = h.replace('</head>', '<meta name="robots" content="noindex,nofollow"></head>', 1)
        open(path, 'w', encoding='utf-8').write(h); continue
    if page not in P: continue
    at, ad, et, ed, im = P[page]
    t, d = (at, ad) if lang == 'ar' else (et, ed)
    OPT = {'bulletin': dict(top=True), 'moment-02': dict(top=True), 'moment-01': dict(inset=0.04)}
    NOFACE = {'moment-03', 'moment-05'}  # public-figure photo: use the site image instead
    img = og_img(im, page.replace('/', '-'), **OPT.get(page, {})) if im and page not in NOFACE else None
    if not img: img = og_img(P['index'][4], 'index')
    h = open(path, encoding='utf-8').read()
    h = re.sub(r'<!--seo-->.*?<!--/seo-->', '', h, flags=re.S)
    h = re.sub(r'<title>.*?</title>', f'<title>{html.escape(t, quote=False)}</title>', h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description"[^>]*>', '', h)
    e = lambda s: html.escape(s, quote=True)
    u = url(page, lang)
    tags = (f'<!--seo--><meta name="google-site-verification" content="-yba9xJloX-1cRwaU9yO8TT7yGmUGPwt4bfQi8bwmEU"><meta name="description" content="{e(d)}"><link rel="canonical" href="{u}">'
            f'<meta property="og:type" content="{"article" if page.startswith("moment-") else "website"}"><meta property="og:site_name" content="{"نوتات" if lang == "ar" else "Notat"}">'
            f'<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="{u}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:locale" content="{"ar_SA" if lang == "ar" else "en_US"}"><meta property="og:locale:alternate" content="{"en_US" if lang == "ar" else "ar_SA"}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@Notatpodcast"><meta name="twitter:title" content="{e(t)}"><meta name="twitter:description" content="{e(d)}"><meta name="twitter:image" content="{img}">'
            f'<meta name="robots" content="index,follow,max-image-preview:large">' + ld(page, lang, t, d, img) + '<!--/seo-->')
    h = h.replace('</head>', tags + '</head>', 1)
    open(path, 'w', encoding='utf-8').write(h); stamp(f'{page}|{lang}', h)
    if lang == 'ar': urls.append(page)
json.dump(LM, open(LMF, 'w'), indent=0, sort_keys=True)
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for page in urls:
    for lang in ('ar', 'en'):
        sm.append(f'<url><loc>{url(page, lang)}</loc><lastmod>{LM[f'{page}|{lang}'][1]}</lastmod><xhtml:link rel="alternate" hreflang="ar" href="{url(page, "ar")}"/><xhtml:link rel="alternate" hreflang="en" href="{url(page, "en")}"/><xhtml:link rel="alternate" hreflang="x-default" href="{url(page, "en")}"/></url>')
for f in sorted([] if any(v[0] == 'issue' for v in PLUS.values()) else os.listdir(f'{REPO}/bulletin') if os.path.isdir(f'{REPO}/bulletin') else []):
    iss = next((b for b in J('data/bulletin.json') if b['no'] == f), None)
    if iss: sm.append(f'<url><loc>{B}/bulletin/{f}/</loc><lastmod>{iss["date"]}</lastmod></url>')
sm.append('</urlset>')
open(f'{REPO}/sitemap.xml', 'w').write('\n'.join(sm))
open(f'{REPO}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /data/\nDisallow: /data_en/\n\nSitemap: {B}/sitemap.xml\n')
print('seo ok', len(urls), 'pages x2')
