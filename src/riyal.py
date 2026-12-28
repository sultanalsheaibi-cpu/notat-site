"""Official Saudi riyal symbol (Saudi Central Bank guideline: symbol to the left of the figure, with a space, at the height of the text) and US dollar equivalents on the English pages.
Runs by itself at the end of localize.py, and alone: python3 src/riyal.py <repo>. Safe to run again. undo() gives localize.py the English text back before it makes the French and Spanish pages.
Symbol in key figures and price lists; sentences keep the words. Dollar: fixed rate SAR 3.75."""
import re, os, sys, glob
P = 'M750,1119C730,1163,716,1211,711,1262L1136,1172C1156,1127,1169,1079,1174,1028ZM1136,901C1156,857,1169,809,1174,758L843,828V693L1136,631C1156,587,1169,538,1174,488L843,558V72C793,100,748,138,711,183V586L579,614V6C528,34,483,72,447,117V642L151,705C131,750,117,798,112,849L447,777V948L88,1024C68,1068,55,1117,50,1167L425,1088C456,1081,482,1063,499,1038L568,936C575,926,579,913,579,899V749L711,721V992Z'
NB = '\u00a0'
def svg(l): return f'<svg class="sar" viewBox="50 6 1124 1256" role="img" aria-hidden="true" style="height:.74em;width:auto;display:inline-block;vertical-align:-.05em;fill:currentColor"><path d="{P}"/></svg>'
SV = r'<svg class="sar".*?</svg>'
def usd(n, u=''):
    v = float(n.replace(',', '')) / 3.75
    if u == 'bn' and v < 1: v *= 1000; u = 'm'
    s = f'{v:,.2f}' if v < 10 else f'{v:,.1f}' if v < 100 and u else f'{v:,.0f}'
    return 'US$' + (s.rstrip('0').rstrip('.') if '.' in s else s) + u
AMT = re.compile(r'(\()?SAR (\d+(?:,\d{3})*(?:\.\d+)?)(bn|m)?(?![a-z])(?![\d.,]*\d)(?! and \d)(?! \()(?!<span class="usd">)')
def prose(h): return AMT.sub(lambda m: m[0] + (f'<span class="usd">, {usd(m[2], m[3] or "")}</span>' if m[1] else f'<span class="usd"> ({usd(m[2], m[3] or "")})</span>'), h)
def undo(h):
    h = re.sub(r'<(span|small) class="usd"[^>]*>.*?</\1>', '', h, flags=re.S)
    h = re.sub(r'(<div class="oxm"><b>)' + SV + NB + r'([\d,]+)(</b> <span>)per', r'\1\2\3SAR per', h, flags=re.S)
    return re.sub(SV + NB, 'SAR ', h, flags=re.S)
def kpi(l, x):  # one figure: 903.6 مليون ريال | SAR 903.6m | 903,6 M SAR
    if 'class="sar"' in x: return x
    if l == 'ar': return re.sub(r'(\d[\d.,]* (?:مليون|مليار)) ريال', lambda m: m[1] + NB + svg(l), x)
    if l == 'en': return re.sub(r'SAR (\d[\d.,]*(?:bn|m)?)', lambda m: svg(l) + NB + m[1], x)
    return re.sub(r'(\d[\d.,]*(?:[ \u00a0]Md?)?)[ \u00a0]SAR', lambda m: svg(l) + NB + m[1], x)
def fix(l, k, h):
    if 'bulletin' in k: h = re.sub(r'(notat-06\.pdf|cover-06(?:-en)?\.jpg)(?=")', r'\1?v=2', h)  # new files of 28 Dec 2026 under the same names
    if l == 'en': h = undo(h)
    if k == 'oud-index.html':
        if l == 'ar': h = re.sub(r'(<div class="oxm"><b>[\d,]+</b> <span>)ريال ', lambda m: m[1] + svg(l) + ' ', h)
        else:
            w = 'SAR per ' if l == 'en' else 'SAR '
            def row(m):
                d = f'<small class="usd" style="font-size:.85em"> · {usd(m[2])}</small>' if l == 'en' else ''
                return m[1] + svg(l) + NB + m[2] + m[3] + ('per ' if l == 'en' else '') + m[4] + d
            h = re.sub(r'(<div class="oxm"><b>)([\d.,\u00a0]+)(</b> <span>)' + w + r'(.*?</span>)', row, h)
    else:
        a, b = ('<dl class="ppk">', '</dl>') if 'bulletin/' in k else ('<div class="bk">', '<h3')
        i = h.find(a); j = h.find(b, i)
        if i < 0: return h
        def one(m):
            y = kpi(l, m[2])
            if l == 'en':
                g = re.search(r'SAR (\d[\d.,]*?)(bn|m)?$', m[2])
                if g: return m[1] + y + m[3] + f'<small class="usd" style="display:block;font-weight:400;font-size:16px;line-height:1.6">{usd(g[1], g[2] or "")}</small>'
            return m[1] + y + m[3]
        t = 'bdi' if 'bulletin/' in k else 'b'
        h = h[:i] + re.sub(rf'(<{t}>)([^<]*)(</{t}>)', one, h[i:j]) + h[j:]
    if l == 'en':
        i = h.find('<main'); j = h.find('</main>'); b = h[i:j]
        if k == 'bulletin.html':  # latest issue only
            q = b.find('class="feat-b"'); z = b.find('</ul>', q); b = b[:q] + prose(b[q:z]) + b[z:]
        else: b = re.sub(r'(<script\b.*?</script>|<button\b[^>]*>|data-c="[^"]*")|([^<]+(?=<))', lambda m: m[1] or prose(m[2]), b, flags=re.S)
        h = h[:i] + b + h[j:]
    return h
def run(R):
    n = 0
    for l, d in (('ar', ''), ('en', 'en/'), ('fr', 'fr/'), ('es', 'es/')):
        for k in ['bulletin.html', 'oud-index.html'] + sorted(f'bulletin/{os.path.basename(x)}/index.html' for x in glob.glob(f'{R}/{d}bulletin/[0-9]*') if int(os.path.basename(x)) >= 6):
            p = f'{R}/{d}{k}'
            if not os.path.exists(p): continue
            h = open(p, encoding='utf-8').read(); g = fix(l, k, h)
            if g != h: open(p, 'w', encoding='utf-8').write(g); n += 1
    return n
if __name__ == '__main__': print('riyal symbol', run(sys.argv[1] if len(sys.argv) > 1 else '.'), 'pages changed')
