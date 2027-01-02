"""Last pass on the finished lexicon pages (ar, en, fr, es). Run after localize.py: python3 src/lexplus.py <repo>. Safe to run again.
Speed (lighter texture, the WOFF2 fonts that speed.py already made, hero preload), clean entry addresses without .html,
card names as h3 under one h2 with the live counts, no "no results" line in Google snippets, oud page <-> oud price index,
and search-<lang>-lite.json: the site search without the page texts, loaded first."""
import re, os, sys, glob, json, hashlib
R = sys.argv[1] if len(sys.argv) > 1 else '.'
rd = lambda p: open(f'{R}/{p}', encoding='utf-8').read()
T = {'ar': ('كل المعجم', 'في المعجم الآن {a} {A} ({n} طبيعي و{m} {M})، ومعها {t} {W}.'),
     'en': ('The full lexicon', 'The lexicon now holds {a} fragrance materials ({n} natural ingredients and {m} aroma molecules), plus {t} terms.'),
     'fr': ('Tout le lexique', 'Le lexique compte aujourd’hui {a} ingrédients de parfumerie ({n} naturels et {m} molécules odorantes), plus {t} termes.'),
     'es': ('Todo el glosario', 'El glosario reúne hoy {a} ingredientes de perfumería ({n} naturales y {m} moléculas aromáticas), además de {t} términos.')}
def texture():  # the paper texture in 32 tones: a fifth of the weight, same look at the 20% strength the pages use
    src = f'{R}/assets/texture.png'; out = 'assets/fast/texture-32-' + hashlib.md5(open(src, 'rb').read()).hexdigest()[:6] + '.png'
    if not os.path.exists(f'{R}/{out}'):
        try: from PIL import Image
        except ImportError: old = sorted(glob.glob(f'{R}/assets/fast/texture-32-*.png')); return os.path.relpath(old[-1], R) if old else None
        Image.open(src).quantize(32, method=Image.Quantize.FASTOCTREE).save(f'{R}/{out}', 'PNG', optimize=True)
    return out
tex = texture()
fonts = {f'assets/fonts/{n}.ttf': f'assets/fast/{n}.woff2' for n in ('ruqaa', 'fr400', 'fr700') if os.path.exists(f'{R}/assets/fast/{n}.woff2')}
ar = lambda n, one, many: many if 3 <= n % 100 <= 10 else one  # Arabic counts: 305 مكوّنات, 311 مكوّن
def fast(h):
    if tex: h = h.replace('assets/texture.png', tex)
    for a, b in fonts.items(): h = h.replace(a, b)
    return h
def links(h, d):  # d: folder of the page's language; old in-page anchors and .html addresses go to the entry's own address
    ok = lambda i: os.path.exists(f'{R}/{d}lexicon/{i}.html')
    h = re.sub(r'href="((?:\.\./)*)lexicon\.html#([\w-]+)"', lambda m: f'href="{m[1]}lexicon/{m[2]}"' if ok(m[2]) else m[0], h)
    return re.sub(r'href="((?:\.\./)*(?:lexicon/)?)([\w-]+)\.html"', lambda m: f'href="{m[1]}{m[2]}"' if m[1].endswith('lexicon/') and ok(m[2]) else m[0], h)
def entry_links(h, d): return re.sub(r'href="([\w-]+)\.html"', lambda m: f'href="{m[1]}"' if os.path.exists(f'{R}/{d}lexicon/{m[1]}.html') else m[0], h)
def hub(h, l):
    up = '' if l == 'ar' else '../'
    h = h.replace('.ldc h2{', '.ldc h3{').replace('.ldc a:hover h2{', '.ldc a:hover h3{')
    a = h.index('<ul class="ldcs">'); b = h.index('<p class="lxno"', a); c = h[a:b].replace('<h2>', '<h3>').replace('</h2>', '</h3>')
    h = h[:a] + c + h[b:]
    if '<!--lxall-->' not in h:
        k = re.findall(r'<li class="ldc[^>]*? data-k="(\w+)"', c); n, m = k.count('natural'), k.count('molecule'); t = len(k) - n - m
        s = f'<!--lxall--><style>.lxq .lxall{{display:none}}</style><div class="lxall"><h2 class="gt" style="margin-top:44px">{T[l][0]}</h2><p style="margin:0">{T[l][1].format(a=n + m, n=n, m=m, t=t, A=ar(n + m, 'مكوّن عطري', 'مكوّنات عطرية'), M=ar(m, 'جزيء عطري', 'جزيئات عطرية'), W=ar(t, 'مصطلح', 'مصطلحات'))}</p></div>'
        i = h.index('<div class="lxgo"'); h = h[:i] + s + h[i:]
    h = h.replace('<p class="lxno" hidden>', '<p class="lxno" data-nosnippet hidden>')
    if 'rel="preload" as="image"' not in h and os.path.exists(f'{R}/assets/garden/m.webp'):
        h = h.replace('<meta charset="utf-8">', f'<meta charset="utf-8"><link rel="preload" as="image" fetchpriority="high" media="(max-width:720px)" href="{up}assets/garden/m.webp">', 1)
    h = re.sub(r'<a class="gd" id="gday".*?</a>', lambda m: m[0] if 'loading=' in m[0] else m[0].replace('<img ', '<img loading="lazy" ', 1), h, count=1, flags=re.S)
    if '/*late*/' not in h:  # the big picture first; the paper texture and the drawing behind a card right after it
        late = []
        def lazy(m):
            if m[0] not in late: late.append(m[0])
            return f'var(--l{late.index(m[0])},none)'
        h = re.sub(r'url\((?:\./|(?:\.\./)*)assets/(?:fast/texture-[\w-]+\.png|garden/pomegranate\.webp)\)', lazy, h)
        js = '<script>/*late*/(function(){var d=document.documentElement,i=document.querySelector(".gx picture img"),n=0;function f(){if(n++)return;' + ''.join(f'd.style.setProperty("--l{k}","{u}");' for k, u in enumerate(late)) + '}if(!i||i.naturalWidth)f();else{i.onload=i.onerror=f;setTimeout(f,4000)}})()</script>'
        h = h.replace('</body>', js + '</body>', 1)
    # the long data list for search engines goes to the end of the page, so the picture starts earlier
    j = re.search(r'<script type="application/ld\+json">.*?</script>', h[:h.index('<body')], re.S)
    if j: h = h.replace(j[0], '', 1).replace('</body>', j[0] + '</body>', 1)
    return h
def oud(h, d):  # "from Notat" list on the two oud pages
    if not os.path.exists(f'{R}/{d}oud-index.html') or 'oud-index.html"><span>' in h: return h
    x = rd(d + 'oud-index.html'); t = re.search(r'<h1[^>]*>(.*?)</h1>', x, re.S)[1]; s = re.search(r'<ul class="rel"><li><a href="bulletin\.html"><span>(.*?)</span>', x)
    return h.replace('<ul class="rel">', f'<ul class="rel"><li><a href="../oud-index.html"><span>{s[1] if s else "Notat"}</span><b>{t}</b></a></li>', 1)
n = 0
for l in ('ar', 'en', 'fr', 'es'):
    d = '' if l == 'ar' else l + '/'
    for p in [d + 'lexicon.html', d + 'blend.html', d + 'taste.html', d + 'oud-index.html'] + sorted(os.path.relpath(q, R) for q in glob.glob(f'{R}/{d}lexicon/*.html')):
        if not os.path.exists(f'{R}/{p}'): continue
        h = g = rd(p)
        g = links(fast(g), d)
        if 'lexicon/' in p: g = entry_links(g, d)
        if p == d + 'lexicon.html': g = hub(g, l)
        if p in (d + 'lexicon/oud.html', d + 'lexicon/oud-oil.html'): g = oud(g, d)
        if g != h: open(f'{R}/{p}', 'w', encoding='utf-8').write(g); n += 1
    f = f'search-{l}.json'
    if os.path.exists(f'{R}/{f}'):
        I = json.loads(rd(f)); open(f'{R}/search-{l}-lite.json', 'w', encoding='utf-8').write(json.dumps([{k: v for k, v in o.items() if k != 'x'} for o in I], ensure_ascii=False, separators=(',', ':')))
print('lexplus', n, 'pages')
# the related entries list on every entry page
if os.path.exists(f'{R}/src/lexnear.py'):
    import subprocess as _s; _s.run([sys.executable, f'{R}/src/lexnear.py', R], check=True)
# account links check: a batch that changes them must not be published
import subprocess as _sp
if os.path.exists(f'{R}/src/soclinks.py') and _sp.run([sys.executable, f'{R}/src/soclinks.py', R]).returncode: sys.exit(1)
