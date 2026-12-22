"""Page speed (home and the heaviest pages): lighter WebP copies, WOFF2 fonts, lazy loading. Originals stay untouched."""
import re, os, sys, hashlib
R = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = 'assets/fast'; os.makedirs(f'{R}/{OUT}', exist_ok=True)
def webp(src, w, q):
    s = f'{R}/{src}'; k = hashlib.md5(open(s, 'rb').read()).hexdigest()[:6]  # new photo, new file name
    d = f'{OUT}/' + re.sub(r'\W+', '-', src[len('assets/'):].rsplit('.', 1)[0]) + f'-{w}-{k}.webp'; t = f'{R}/{d}'
    if not os.path.exists(t):
        try: from PIL import Image
        except ImportError: print('speed: no Pillow, original kept', src); return src
        im = Image.open(s); im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(t, 'WEBP', quality=q, method=6, alpha_quality=60)
    return d
def font(src):
    d = f'{OUT}/' + os.path.basename(src)[:-4] + '.woff2'
    if not os.path.exists(f'{R}/{d}'):
        try:
            from fontTools.ttLib import TTFont; import brotli
        except ImportError: print('speed: no fonttools, original kept', src); return src
        f = TTFont(f'{R}/{src}'); f.flavor = 'woff2'; f.save(f'{R}/{d}')
    return d
PAGES = ['index.html', 'films.html', 'about.html', 'ingredients.html', 'moments.html', 'podcast.html', 'moment-04.html', 'lodore/index.html', 'podcast/ep-1.html']
for page in [p for b in PAGES for p in (b, 'en/' + b.replace('/index.html', '.html').replace('lodore.html', 'lodore.html'))] :
    if not os.path.exists(f'{R}/{page}'): continue
    h = open(f'{R}/{page}', encoding='utf-8').read(); n = [1 if 'fetchpriority="high"' in h else 0]
    def img(m):
        tag = m.group(0); s = re.search(r'src="((?:\.\./)*|\./|/)(assets/[^"]+\.(?:jpg|jpeg|png))"', tag)
        if not s or '/fast/' in tag or 'lodore' in tag or not os.path.exists(f'{R}/{s[2]}'): return tag
        n[0] += 1; big = n[0] == 1
        tag = tag.replace(s[0], f'src="{s[1]}{webp(s[2], 1400 if big else 800, 80)}"')
        if big: return tag.replace('<img', '<img fetchpriority="high"', 1)
        return tag if 'loading=' in tag else tag.replace('<img', '<img loading="lazy" decoding="async"', 1)
    h = re.sub(r'<img[^>]*>', img, h)
    h = re.sub(r'url\((["\']?)((?:\.\./)*|\./)(assets/texture\.png)\1\)', lambda m: f'url({m[2]}{webp(m[3], 600, 70)})', h)
    def f(m): n2 = font(m[2]); return m[0] if n2 == m[2] else m[0].replace(m[2], n2).replace('truetype', 'woff2')
    h = re.sub(r'url\(["\']?((?:\.\./)*|\./)(assets/fonts/[^)"\']+\.ttf)["\']?\)(\s*format\([^)]*\))?', f, h)
    open(f'{R}/{page}', 'w', encoding='utf-8').write(h); print(page, n[0], 'images')
