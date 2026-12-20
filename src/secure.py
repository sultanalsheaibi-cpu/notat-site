"""Protection that lives in the pages: allowed sources, referrer policy, and http -> https. Runs last."""
import os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else '.'
CSP = ("default-src 'self'; script-src 'self' 'unsafe-inline' https://static.cloudflareinsights.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; "
       "font-src 'self' data:; connect-src 'self' https://cloudflareinsights.com https://docs.google.com https://one.one.one.one; "
       "frame-src https://www.youtube.com https://www.youtube-nocookie.com; form-action 'self' https://docs.google.com; "
       "base-uri 'self'; object-src 'none'")
TAG = ('<!--sec--><meta http-equiv="Content-Security-Policy" content="' + CSP + '">'
       '<meta name="referrer" content="strict-origin-when-cross-origin">'
       "<script>if(location.protocol==='http:'&&/(^|\\.)notat\\.sa$/.test(location.hostname))location.replace('https:'+location.href.slice(5))</script><!--/sec-->")
n = 0; skip = []
for d, ds, fs in os.walk(R):
    ds[:] = [x for x in ds if x not in ('.git', 'src', 'data', 'data_en', 'assets')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); h = open(p, encoding='utf-8').read()
        g = re.sub(r'<!--sec-->.*?<!--/sec-->', '', h, flags=re.S)
        m = re.search(r'<meta charset=[^>]*>', g, re.I) or re.search(r'<head[^>]*>', g, re.I)
        if not m: skip.append(p); continue
        g = g[:m.end()] + TAG + g[m.end():]; n += 1
        if g != h: open(p, 'w', encoding='utf-8').write(g)
print('secure', n, 'pages', 'skipped', skip)
