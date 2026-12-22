"""Segmenter shared by extract and build. Works on the raw HTML string so everything that is not text stays byte-identical."""
import re, html
TOK = re.compile(r'<!--.*?-->|<(script|style|svg)\b.*?</\1\s*>|<[^>]+>', re.S | re.I)
INL = {'b','strong','em','i','a','q','cite','span','sub','abbr','small','bdi'}
ATTR = re.compile(r'(\s(?:alt|title|aria-label|placeholder|data-label|data-ok|data-no)=")([^"]*)(")')
L = re.compile(r'[A-Za-z]')
WJ='\u2060'
def norm(s): return re.sub(r'\s+', ' ', html.unescape(s)).strip().strip(WJ).strip()
def tokens(h):
    p = 0
    for m in TOK.finditer(h):
        if m.start() > p: yield 't', h[p:m.start()]
        x = m.group(0); g = re.match(r'</?\s*([a-zA-Z0-9]+)', x)
        yield ('x' if x.startswith('<!--') or m.group(1) or not g else 'g'), x
        p = m.end()
    if p < len(h): yield 't', h[p:]
def name(x): return re.match(r'</?\s*([a-zA-Z0-9]+)', x).group(1).lower()
def run_key(run):
    """mixed run -> (key, tags) or None when it is not one sentence with balanced inline tags"""
    st, n, out, tags, direct = [], 0, [], {}, False
    for k, x in run:
        if k == 't':
            out.append(html.unescape(x)); direct |= (not st and bool(L.search(html.unescape(x))))
        elif x.startswith('</'):
            if not st or st[-1][1] != name(x): return None
            i = st.pop()[0]; out.append(f'</{i}>'); tags[f'</{i}>'] = x
        else:
            n += 1; st.append((n, name(x))); out.append(f'<{n}>'); tags[f'<{n}>'] = x
    if st or not direct or not n: return None
    return re.sub(r'\s+', ' ', ''.join(out)).strip().strip(WJ).strip(), tags
def esc(s): return s.replace('&', '&amp;')
def walk(h, tr):
    """rebuild h, replacing each segment by tr(key) (None = leave as is)"""
    out, run = [], []
    MISS=getattr(tr,'miss',False)
    def attrs(x):
        def f(m):
            k = norm(m[2])
            if not L.search(k): return m[0]
            v = tr(k); return m[0] if v is None else m[1] + html.escape(v, quote=True).replace('&#x27;', "'") + m[3]
        return ATTR.sub(f, x)
    def text(x):
        k = norm(x)
        if not L.search(k): return tr.num(x) if hasattr(tr,'num') and re.search(r'\d[.,%]', k) else x
        v = tr(k)
        if v is None: return x
        W=' \t\r\n'+WJ; a = x[:len(x)-len(x.lstrip(W))]; b = x[len(x.rstrip(W)):]
        return a + html.escape(v, quote=False) + b
    def flush():
        if not run: return
        # leading/trailing whitespace is kept outside
        r = run_key(run)
        if r and L.search(r[0]):
            v = tr(r[0])
            if MISS:
                out.extend(attrs(x) if k!='t' else x for k,x in run); run.clear(); return
            if v is not None:
                src = ''.join(x for _, x in run)
                parts = re.split(r'(</?\d+>)', v)
                s = ''.join(attrs(r[1][p]) if p in r[1] else html.escape(p, quote=False) for p in parts)
                W=' \t\r\n'+WJ; out.append(src[:len(src)-len(src.lstrip(W))] + s + src[len(src.rstrip(W)):]); run.clear(); return
        for k, x in run: out.append(text(x) if k == 't' else attrs(x))
        run.clear()
    for k, x in tokens(h):
        if k == 't': run.append((k, x))
        elif k == 'g' and name(x) in INL: run.append((k, x))
        else:
            flush(); out.append(attrs(x) if k == 'g' else x)
    flush(); return ''.join(out)
