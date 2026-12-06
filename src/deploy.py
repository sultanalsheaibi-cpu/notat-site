"""Copy the built site into the notat-site repo (GitHub Pages for notat.sa)."""
import re, glob, os, shutil, sys
SRC = '/home/claude/site2'; REPO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/notat-site'
PAGES = ['index','films','podcast','community','news','ingredients','bulletin','moments','about'] + sorted(os.path.basename(p)[:-5] for p in glob.glob(SRC + '/moment-*.html') if 'template' not in p)
refs = set()
for p in PAGES:
    h = open(f'{SRC}/{p}.html', encoding='utf-8').read()
    h = h.replace('href="lisan.html"', 'href="lisan/"')
    refs |= set(re.findall(r'(?:src|href)="(assets/[^"#?]+)"', h)) | set(re.findall(r"url\(\./(assets/[^)]+)\)", h))
    open(f'{REPO}/{p}.html', 'w', encoding='utf-8').write(h)
n = 0
for r in refs:
    s, d = f'{SRC}/{r}', f'{REPO}/{r}'
    if os.path.exists(s) and (not os.path.exists(d) or os.path.getsize(s) != os.path.getsize(d)):
        os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(s, d); n += 1
os.makedirs(f'{REPO}/src', exist_ok=True); os.makedirs(f'{REPO}/data', exist_ok=True)
for f in ['build2.py','build_c.py','build_site.py','build_site2.py','sync.py','shot_c.py','deploy.py']: shutil.copy2(f'{SRC}/{f}', f'{REPO}/src/{f}')
shutil.copy2('/home/claude/redesign/build.py', f'{REPO}/src/redesign_build.py')
for f in glob.glob(SRC + '/data/*.json'): shutil.copy2(f, f'{REPO}/data/')
missing = [r for r in refs if not os.path.exists(f'{SRC}/{r}')]
print('pages', len(PAGES), 'assets copied', n, 'missing', missing)
