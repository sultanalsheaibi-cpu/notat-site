"""Daily sync for the Notat site.
Usage:
  python3 sync.py youtube                 # fetch YouTube RSS (free), add new videos
  python3 sync.py instagram <posts.json>  # merge Apify instagram-post-scraper items (fields: shortCode,timestamp,type,caption,displayUrl,url)
Prints a JSON report of what was added and what needs a human/agent pass (headline + category for news,
transcription for لحظات مفصلية, details for مجتمع نوتات).
"""
import json, re, sys, os, subprocess, urllib.request, xml.etree.ElementTree as ET
ROOT = '/home/claude/site2'
DATA = ROOT + '/data/'
def load(n): return json.load(open(DATA + n + '.json', encoding='utf-8'))
def save(n, d): json.dump(d, open(DATA + n + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def get(url, path):
    subprocess.run(['curl', '-s', '-L', '-m', '40', '-o', path, url])
    return os.path.exists(path) and os.path.getsize(path) > 3000
report = {"added": [], "needs_review": []}
NCATS = ["عطور","عطور النيش","مكونات وأنظمة","صفقات واستثمار","تجزئة وأسواق","تجميل وعناية","أزياء ومجوهرات"]

def youtube():
    xmls = subprocess.run(['curl','-s','-m','30','https://www.youtube.com/feeds/videos.xml?channel_id=UC2W9IeZlASVnotS00S5lF2g'],capture_output=True).stdout
    ns = {'a':'http://www.w3.org/2005/Atom','yt':'http://www.youtube.com/xml/schemas/2015','m':'http://search.yahoo.com/mrss/'}
    r = ET.fromstring(xmls)
    pod, films, ing = load('podcast'), load('films'), load('ingredients')
    known = {p['yt'] for p in pod} | {c['yt'] for p in pod for c in p.get('clips', [])} | {f.get('yt') for f in films} | {c['yt'] for f in films for c in f.get('clips', [])} | {i.get('yt') for i in ing} | {c['yt'] for i in ing for c in i.get('clips', [])}
    try: known |= set(load('yt_placed'))  # videos placed elsewhere on the site (e.g. about.html)
    except FileNotFoundError: pass
    for e in r.findall('a:entry', ns):
        vid = e.find('yt:videoId', ns).text
        if vid in known: continue
        title = e.find('a:title', ns).text; date = e.find('a:published', ns).text[:10]
        desc = e.find('m:group/m:description', ns).text or ''
        get(f'https://i.ytimg.com/vi/{vid}/maxresdefault.jpg', f'{ROOT}/assets/yt/{vid}.jpg') or get(f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg', f'{ROOT}/assets/yt/{vid}.jpg')
        ar = [p.strip() for p in desc.split('\n\n') if re.search('[؀-ۿ]', p[:20]) and 'اشتركوا' not in p and 'حقوق' not in p and not p.strip().startswith('#')]
        flat = (title + ' ' + desc).replace('_', ' ')
        short = '/shorts/' in e.find('a:link', ns).get('href', '')
        kind = 'ingredients' if 'مكونات نوتات' in flat else 'clip' if short else ('films' if ('وثائقي' in desc or 'فيلم' in title) else 'podcast')
        item = dict(yt=vid, date=date, title=title, desc=ar[:3])
        if kind == 'clip':  # a short cut from an episode goes on that episode's page (Sultan, 22 Dec 2026), never as an episode of its own
            ep = next((p for p in pod + films if p.get('yt') and p['yt'] in desc), None)  # an episode, or a film (clip shown on the film page)
            if not ep:
                report['needs_review'].append({'type': 'clip', 'yt': vid, 'title': title, 'desc': desc, 'what': 'مقطع قصير بدون رابط حلقته: اعرف الحلقة من الوصف وأضفه في clips داخلها في data/podcast.json، وإلا data/pending.json'}); continue
            m = re.search(re.escape(ep['yt']) + r'\S*?[?&]t=(\d+)', desc)
            c = dict(yt=vid, date=date, title=title, hook=(ar[0] if ar else ''), t=int(m[1]) if m else None)
            get(f'https://i.ytimg.com/vi/{vid}/oardefault.jpg', f'{ROOT}/assets/yt/{vid}.jpg')  # upright cover
            ep.setdefault('clips', []).insert(0, c)
            report['added'].append({'type': 'clip', 'episode': ep.get('no') or 'film ' + ep['id'], **c}); report['needs_review'].append({'type': 'clip', 'yt': vid, 'what': 'أضف المقطع بنفس الحقول مترجمًا في clips لنفس الحلقة في data_en/podcast.json، أو لنفس الفيلم في data_en/films.json'}); continue
        if kind == 'podcast':
            pod.insert(0, dict(yt=vid, date=date, guest=title, bio='', topic=(ar[0] if ar else title), review=True))
        elif kind == 'films':
            films.insert(0, dict(id=vid, status='out', yt=vid, title=title, en='', tag='', place='', premiere='', poster=f'yt/{vid}.jpg', stills=[], about=ar[:3], review=True))
        else:
            ing.insert(0, dict(yt=vid, img=f'yt/{vid}.jpg', date=date, label='', name=title, lat='', place='', hook='', note=(ar[0] if ar else ''), src=[], review=True))
        report['added'].append({'type': kind, **item}); report['needs_review'].append({'type': kind, 'yt': vid, 'what': 'اسم الضيف ونبذته وموضوع الحلقة (أو بيانات الفيلم/المكوّن) من الوصف'})
    save('podcast', pod); save('films', films); save('ingredients', ing)

def classify(c):
    if 'لحظات مفصلية' in c: return 'moment'
    if 'مجتمع نوتات' in c: return 'community'
    if 'مكونات_نوتات' in c or 'مكونات نوتات' in c: return 'ingredient'
    if 'نشرة' in c or 'نوتات للأبحاث' in c: return 'bulletin'
    bad = ['اقتباسات_عطرية','الأنف والعطر','يوتيوب','الرابط في البايو','لقاء']
    if any(b in c for b in bad): return 'other'
    return 'news' if (re.search(r'[A-Za-z]{4,}.*\.', c) and len(c) > 200) else 'other'

def instagram(path):
    raw = json.load(open(path, encoding='utf-8'))
    if isinstance(raw, dict) and 'contents' in raw: raw = json.loads(raw['contents'][0]['text'])
    news = load('news'); known = {n['id'] for n in news}
    seen = set(json.load(open(DATA + 'ig_seen.json'))) if os.path.exists(DATA + 'ig_seen.json') else set(known)
    new_news = []
    for p in sorted(raw, key=lambda x: x['timestamp']):
        sc = p['shortCode']
        if sc in known or sc in seen: continue
        seen.add(sc)
        c = p.get('caption') or ''; k = classify(c)
        if k == 'news' and p['type'] == 'Image':
            get(p['displayUrl'], f'{ROOT}/assets/ig/{sc}.jpg')
            paras = [x.strip() for x in c.split('\n\n') if x.strip()]
            ar = [x for x in paras if re.search('[؀-ۿ]', x[:30]) and not x.startswith(('#','المصدر','المصادر','الصورة'))]
            src = next((x for x in c.split('\n') if x.startswith(('المصدر','المصادر'))), '')
            src = re.sub(r'\s*·?\s*#.*$', '', src).strip()
            title = ''
            if ar and len(ar[0]) < 90 and not ar[0].endswith('.') and '\n' not in ar[0]:
                title = ar[0]; ar = ar[1:]
            elif ar and '\n' in ar[0] and len(ar[0].split('\n')[0]) < 90:
                title, rest = ar[0].split('\n', 1); ar[0] = rest.strip(); title = title.strip()
            n = dict(id=sc, date=p['timestamp'][:10], title=title, body=ar, src=src, img='', cat='', url=p['url'], review=True)
            new_news.append(n)
            report['needs_review'].append({'type': 'news', 'id': sc, 'what': 'تصنيف فقط من: ' + '، '.join(NCATS) + ' (النص والعنوان يبقون بصياغة المنشور كما هو)', 'lead': (ar[0][:200] if ar else '')})
        elif k in ('moment', 'community', 'ingredient', 'bulletin'):
            report['needs_review'].append({'type': k, 'id': sc, 'url': p['url'], 'date': p['timestamp'][:10], 'caption': c[:400]})
    news = sorted(new_news + news, key=lambda n: n['date'], reverse=True)
    save('news', news); json.dump(sorted(seen), open(DATA + 'ig_seen.json', 'w'))
    report['added'] += [{'type': 'news', 'id': n['id']} for n in new_news]

if __name__ == '__main__':
    if sys.argv[1] == 'youtube': youtube()
    elif sys.argv[1] == 'instagram': instagram(sys.argv[2])
    print(json.dumps(report, ensure_ascii=False, indent=1))
