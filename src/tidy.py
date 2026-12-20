"""Valid order: every <style> block lives in <head>, in the same order it had on the page, so the cascade does not change."""
import os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else '.'
LINK = {'index.html': ('<a class="btn ghost" href="about.html">اعرف أكثر</a>', '<a class="btn ghost" href="about.html">تعرّف على نوتات</a>'),
        'en/index.html': ('<a class="btn ghost" href="about.html">Learn more</a>', '<a class="btn ghost" href="about.html">About Notat</a>')}
n = 0
for d, ds, fs in os.walk(R):
    ds[:] = [x for x in ds if x not in ('.git', 'src', 'data', 'data_en', 'assets')]
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(d, f); h = open(p, encoding='utf-8').read(); b = re.search(r'<body[\s>]', h)
        if not b: continue
        head, body = h[:b.start()], h[b.start():]
        st = re.findall(r'<style[^>]*>.*?</style>', body, re.S)
        if st:
            new = []
            for x in st:  # a rebuilt page brings its styles again: keep one copy
                if x not in head and x not in new: new.append(x)
            body = re.sub(r'<style[^>]*>.*?</style>\n?', '', body, flags=re.S)
            head = head.replace('</head>', ''.join(new) + '</head>', 1)
        g = head + body; r = os.path.relpath(p, R)
        if r in LINK: g = g.replace(*LINK[r])
        if g != h: open(p, 'w', encoding='utf-8').write(g); n += 1
print('tidy', n, 'pages')
