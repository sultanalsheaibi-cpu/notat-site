"""Add the approved Notat «ن» tab icon links to every page (idempotent). python3 icon.py <repo>"""
import sys, glob, os
R = sys.argv[1]
T = '<!--ico--><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><!--/ico-->'
n = 0
for f in glob.glob(R + '/**/*.html', recursive=True):
    if '/.git/' in f: continue
    h = open(f, encoding='utf-8').read()
    if '<!--ico-->' in h or '</head>' not in h: continue
    open(f, 'w', encoding='utf-8').write(h.replace('</head>', T + '</head>', 1)); n += 1
print('icon', n)
