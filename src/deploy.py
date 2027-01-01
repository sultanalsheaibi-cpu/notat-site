"""Copy the built site into the notat-site repo (GitHub Pages for notat.sa)."""
import re, glob, os, shutil, sys
SRC = '/home/claude/site2'; REPO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/notat-site'
PAGES = ['lexicon', 'lexicon-draft', 'index','films','podcast','community','news','ingredients','bulletin','moments','about'] + sorted(os.path.basename(p)[:-5] for p in glob.glob(SRC + '/moment-*.html') if 'template' not in p)
import subprocess
subprocess.run(['python3', SRC + '/build_en.py'], check=True)
TCSS = '<style>.lang{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;margin-inline-start:14px;border:1.5px solid currentColor;border-radius:999px;font-size:15px;font-weight:700;text-decoration:none;color:inherit;white-space:nowrap}.lang:hover{background:var(--o);color:#fff;border-color:var(--o)}</style>'
DETECT_T = "<script>(function(){try{var L='%s',T='%s';if(/bot|crawl|spider|slurp|lighthouse|inspectiontool/i.test(navigator.userAgent))return;var c=localStorage.getItem('notat-lang');if(c){if(c!==L)location.replace(T+location.search+location.hash);return}var l=(navigator.languages||[navigator.language||'']).join(',').toLowerCase();if(L==='ar'&&/(^|,)ar/.test(l))return;var A=',SA,AE,KW,QA,BH,OM,YE,IQ,JO,SY,LB,PS,EG,SD,LY,TN,DZ,MA,MR,SO,DJ,KM,';function go(w){if(w!==L)location.replace(T+location.search+location.hash)}var k=sessionStorage.getItem('notat-geo');if(k){go(k);return}var done=0,t=setTimeout(function(){if(done)return;done=1;var l=(navigator.languages||[navigator.language||'']).join(',').toLowerCase();go(/(^|,)ar/.test(l)?'ar':'en')},2500);fetch('https://one.one.one.one/cdn-cgi/trace').then(function(r){return r.text()}).then(function(x){if(done)return;done=1;clearTimeout(t);var m=x.match(/loc=([A-Z]{2})/);var w=m&&A.indexOf(','+m[1]+',')>-1?'ar':'en';sessionStorage.setItem('notat-geo',w);go(w)}).catch(function(){})}catch(e){}})();</script>"
def toggle(h, page, lang):
    ar_url = 'https://notat.sa/' + (page + '/' if page in ('lisan','lodore') else ('' if page == 'index' else page + '.html'))
    en_url = 'https://notat.sa/en/' + ('' if page == 'index' else page + '.html')
    alt = f'<link rel="alternate" hreflang="ar" href="{ar_url}"><link rel="alternate" hreflang="en" href="{en_url}"><link rel="alternate" hreflang="x-default" href="{en_url}">'
    if lang == 'ar':
        btn = f'<a class="lang" href="{"../" if page in ("lisan","lodore") else ""}en/{page}.html" hreflang="en" lang="en" onclick="try{{localStorage.setItem(\'notat-lang\',\'en\')}}catch(e){{}}">English</a>'
        head = alt + TCSS + DETECT_T % ('ar', '/en/' + ('index.html' if page == 'index' else page + '.html'))
    else:
        tgt = f'../{page}/' if page in ('lisan','lodore') else '../' + ('' if page == 'index' else page + '.html')
        btn = f'<a class="lang" href="{tgt}" hreflang="ar" lang="ar" dir="rtl" onclick="try{{localStorage.setItem(\'notat-lang\',\'ar\')}}catch(e){{}}">عربي</a>'
        head = alt + TCSS + DETECT_T % ('en', '/' + (page + '/' if page in ('lisan','lodore') else ('' if page == 'index' else page + '.html')))
    h = h.replace('</head>', head + '</head>', 1)
    i = h.find('</svg></a>', h.find('<header'))
    if i < 0: i = h.find('</a>', h.find('<header')); j = i + 4
    else: j = i + 10
    return h[:j] + btn + h[j:]
refs = set()
os.makedirs(f'{REPO}/en', exist_ok=True)
for p in PAGES + ['lisan','lodore']:
    e = open(f'{SRC}/en/{p}.html', encoding='utf-8').read()
    refs |= set(re.findall(r'(?:src|href)="\.\./(assets/[^"#?]+)"', e))
    open(f'{REPO}/en/{p}.html', 'w', encoding='utf-8').write(toggle(e, p, 'en'))
lh = open(f'{SRC}/lodore.html', encoding='utf-8').read().replace('href="lisan.html"', 'href="../lisan/"')
refs |= set(re.findall(r'(?:src|href)="(assets/[^"#?]+)"', lh))
lh = re.sub(r'(src|href)="(?!https?:|mailto:|tel:|#|/|\.\./)([^"]+)"', r'\1="../\2"', lh)
lh = lh.replace('url(./assets/', 'url(../assets/'); refs |= set(re.findall(r'url\(\.\./(assets/[^)]+)\)', lh))
os.makedirs(f'{REPO}/lodore', exist_ok=True); open(f'{REPO}/lodore/index.html', 'w', encoding='utf-8').write(toggle(lh, 'lodore', 'ar'))
for pg in ('lisan',):
    lh = open(f'{SRC}/{pg}.html', encoding='utf-8').read()
    refs |= set(re.findall(r'(?:src|href)="(assets/[^"#?]+)"', lh)) | set(re.findall(r"url\(\./(assets/[^)]+)\)", lh))
    lh = re.sub(r'(src|href)="(?!https?:|mailto:|tel:|#|/|\.\./)([^"]+)"', r'\1="../\2"', lh).replace('url(./assets/', 'url(../assets/')
    lh = lh.replace('href="../lisan.html"', 'href="./"')
    open(f'{REPO}/{pg}/index.html', 'w', encoding='utf-8').write(toggle(lh, pg, 'ar'))
for p in PAGES:
    h = open(f'{SRC}/{p}.html', encoding='utf-8').read()
    h = h.replace('href="lisan.html"', 'href="lisan/"')
    h = toggle(h, p, 'ar')
    refs |= set(re.findall(r'(?:src|href)="(assets/[^"#?]+)"', h)) | set(re.findall(r"url\(\./(assets/[^)]+)\)", h))
    open(f'{REPO}/{p}.html', 'w', encoding='utf-8').write(h)
import json
refs |= {f'assets/yt/{c["yt"]}.jpg' for q in ('podcast', 'films') for p in json.load(open(f'{SRC}/data/{q}.json', encoding='utf-8')) for c in p.get('clips', [])}  # covers of episode and film clips
n = 0
for r in refs:
    s, d = f'{SRC}/{r}', f'{REPO}/{r}'
    if os.path.exists(s) and (not os.path.exists(d) or os.path.getsize(s) != os.path.getsize(d)):
        os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(s, d); n += 1
os.makedirs(f'{REPO}/src', exist_ok=True); os.makedirs(f'{REPO}/data', exist_ok=True)
for f in ['build2.py','build_c.py','build_site.py','build_site2.py','build_en.py','en_dict.json','sync.py','shot_c.py','deploy.py','seo.py','lex_pages.py','lex_check.py','editorial.py','pages_plus.py','oud_index.py','links.py','stories.py','forms.py','speed.py','play.py','tidy.py','secure.py','icon.py']:
    if os.path.exists(f'{SRC}/{f}'): shutil.copy2(f'{SRC}/{f}', f'{REPO}/src/{f}')
shutil.copy2('/home/claude/redesign/build.py', f'{REPO}/src/redesign_build.py'); shutil.copy2(SRC + '/notat_logo_source.txt', f'{REPO}/src/notat_logo_source.txt')
if os.path.exists(f'{REPO}/src/notat_logo_source.html'): os.remove(f'{REPO}/src/notat_logo_source.html')
for f in glob.glob(SRC + '/data/*.json'): shutil.copy2(f, f'{REPO}/data/')
os.makedirs(f'{REPO}/data_en', exist_ok=True)
for f in glob.glob(SRC + '/data_en/*.json'): shutil.copy2(f, f'{REPO}/data_en/')
missing = [r for r in refs if not os.path.exists(f'{SRC}/{r}')]
print('pages', len(PAGES), 'assets copied', n, 'missing', missing)

subprocess.run(['python3', SRC + '/lex_pages.py', REPO], check=True)
subprocess.run(['python3', SRC + '/lex_check.py', REPO], check=True)
subprocess.run(['python3', SRC + '/editorial.py', REPO], check=True)
subprocess.run(['python3', SRC + '/pages_plus.py', REPO], check=True)
subprocess.run(['python3', f'{REPO}/src/oud_index.py', REPO], check=True)
subprocess.run(['python3', SRC + '/links.py', REPO], check=True)
subprocess.run(['python3', SRC + '/stories.py', REPO], check=True)
subprocess.run(['python3', SRC + '/forms.py', REPO], check=True)
if os.path.exists(f'{REPO}/src/cmark.py'): subprocess.run(['python3', f'{REPO}/src/cmark.py', REPO], check=True)  # © NOTAT on every lexicon picture (Sultan, 1 Jan 2027)
subprocess.run(['python3', SRC + '/seo.py', REPO], check=True)
if os.path.exists(f'{REPO}/src/cmark.py'): subprocess.run(['python3', f'{REPO}/src/cmark.py', REPO], check=True)  # © NOTAT on every lexicon picture (Sultan, 1 Jan 2027)
subprocess.run(['python3', REPO + '/src/lexui.py', REPO], check=True)  # lexicon garden, games, profiles, site search
subprocess.run(['python3', SRC + '/speed.py', REPO], check=True)
subprocess.run(['python3', SRC + '/play.py', REPO], check=True)
subprocess.run(['python3', SRC + '/tidy.py', REPO], check=True)
subprocess.run(['python3', SRC + '/secure.py', REPO], check=True)
subprocess.run(['python3', SRC + '/icon.py', REPO], check=True)
# French and Spanish mirrors, language menu, sitemap. Missing translations stop only these two languages, never the Arabic and English pages.
if os.path.exists(f'{REPO}/src/localize.py'): subprocess.run(['python3', f'{REPO}/src/localize.py', REPO] + [x for x in sys.argv[2:] if x == '--reviewed'])  # --reviewed: only after the second reviewer has read to_review.json; localize.py can't run by itself once lexplus.py has changed the pages
# last pass on the finished lexicon pages in the four languages: speed, clean links, headings, light search index
if os.path.exists(f'{REPO}/src/lexplus.py'): subprocess.run(['python3', f'{REPO}/src/lexplus.py', REPO])
# Notat's own account links must be right on every page; a wrong one stops the run before publishing
if os.path.exists(f'{REPO}/src/soclinks.py'): subprocess.run(['python3', f'{REPO}/src/soclinks.py', REPO], check=True)
