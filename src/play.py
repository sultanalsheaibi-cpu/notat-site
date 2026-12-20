"""Notat play mark: Najdi triangles gathered into an arrow (founder's choice, 20 Dec 2026). Replaces the generic ▶ everywhere."""
import os, re, sys
from urllib.parse import quote
R = sys.argv[1] if len(sys.argv) > 1 else '.'
def mark(n, g, cls, ns=False):
    u, w = 10, 9; d = ''
    for k in range(n):
        for j in range(n - k):
            x, y = k * (w + g), (j + k / 2) * (u + g); d += f'M{x:g} {y:g}l{w} {u/2:g}l-{w} {u/2:g}z'
    return (f'<svg {"xmlns=%shttp://www.w3.org/2000/svg%s " % (chr(34), chr(34)) if ns else ""}class="{cls}" viewBox="0 0 {n*w+(n-1)*g:g} {n*u+(n-1)*g:g}" aria-hidden="true" focusable="false"><path d="{d}"/></svg>')
BIG, SM = mark(3, 1.2, 'npb'), mark(2, 2, 'nps')
MASK = 'url("data:image/svg+xml,' + quote(mark(2, 2, 'm', True)) + '")'
CSS = ('<style>/*nplay*/.npb,.nps{fill:currentColor;display:block;flex:none}.npb{height:25px;width:auto}.nps{height:18px;width:auto}'
 'button.lyt .pb.pb{left:8px;top:auto;bottom:8px;transform:none;width:46px;height:46px;border-radius:14px;background:var(--w);color:var(--o);box-shadow:none;padding-left:4px}'
 'button.lyt:focus-visible{outline:3px solid var(--o);outline-offset:3px}a.tm{gap:9px}'
 'a .play.play::before{border:0;transform:none;width:17px;height:18px;background:currentColor;-webkit-mask-image:M;mask-image:M;-webkit-mask-position:center;mask-position:center;-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}'
 '@media(min-width:900px){button.lyt .pb.pb{left:14px;bottom:14px;width:60px;height:60px;border-radius:17px}.npb{height:33px}}</style>').replace('image:M', 'image:' + MASK)
n = 0
for d, ds, fs in os.walk(R):
    ds[:] = [x for x in ds if x not in ('.git', 'src', 'data', 'data_en', 'assets')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); h = g = open(p, encoding='utf-8').read()
        g = re.sub(r'<style>/\*nplay\*/.*?</style>', '', g, flags=re.S)
        g = re.sub(r'(<span class="pb"[^>]*>)\s*▶', lambda m: m[1] + BIG, g)
        g = re.sub(r'(<a class="tm"[^>]*>)\s*▶\s*', lambda m: m[1] + SM, g)
        if 'class="npb"' in g or 'class="nps"' in g or 'class="play"' in g: g = g.replace('</head>', CSS + '</head>', 1); n += 1
        if g != h: open(p, 'w', encoding='utf-8').write(g)
print('play mark', n, 'pages')
