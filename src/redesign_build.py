import re, pathlib
src = pathlib.Path('/home/claude/site2/notat_logo_source.html').read_text(encoding='utf-8')
logo_dark = re.search(r'<svg role="img".*?</svg>', src, re.S).group(0)
paths = re.search(r'<g fill="#353524">(.*?)</g>', logo_dark, re.S).group(1)
def logo(color, w):
    h = round(w * 136 / 320)
    return f'<svg role="img" aria-label="نوتات" viewBox="0 0 320 136" width="{w}" height="{h}" style="display:block"><g fill="{color}">{paths}</g></svg>'
footer = re.search(r'<footer id="contact">.*?</footer>', src, re.S).group(0)

BASE = """
@font-face{font-family:R;src:url(./assets/fonts/ruqaa.ttf);font-display:swap}
@font-face{font-family:F;src:url(./assets/fonts/fr400.ttf);font-weight:400;font-display:swap}
@font-face{font-family:F;src:url(./assets/fonts/fr700.ttf);font-weight:700;font-display:swap}
@font-face{font-family:C;src:url(./assets/fonts/crimson-text-latin-600-italic.woff2);font-style:italic;font-weight:600;font-display:swap}
:root{--o:#353524;--w:#F4EDE4;--b:#BAB5A0;--d:#E2D9C9;--m:#6B6A55;--p:#F2A97E;--k:#E7B7C2;--line:#55543F;--ink-black:#000000;--font-display:R,serif;--font-body:F,sans-serif;--font-latin:C,serif}
html,body{overflow-x:clip}
a:focus-visible,button:focus-visible,input:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--p);outline-offset:3px;box-shadow:0 0 0 6px var(--o);border-radius:6px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
*{box-sizing:border-box}
body{margin:0;background:var(--w);color:var(--o);font-family:F,sans-serif;line-height:1.7}
body::after{content:"";position:fixed;inset:0;pointer-events:none;background:url(./assets/texture.png);background-size:600px;opacity:.2;mix-blend-mode:multiply;z-index:20}
footer{position:relative} footer::before{content:"";position:absolute;inset:0;background:url(./assets/texture.png);background-size:600px;filter:invert(1);mix-blend-mode:screen;opacity:.12;pointer-events:none}
a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 28px}
.r{font-family:R,serif;font-weight:400}
.en{font-family:C,serif;font-style:italic;font-weight:600}
.dia{width:11px;height:11px;border-radius:2px;background:currentColor;transform:rotate(45deg);flex:none;display:inline-block}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 26px;border-radius:999px;background:var(--o);color:var(--w);text-decoration:none;font-weight:700;font-size:17px}
.btn.ghost{background:transparent;color:var(--o);border:1.5px solid var(--o)}
.btn.light{background:var(--w);color:var(--o)}
.btn.lghost{background:transparent;color:var(--w);border:1.5px solid var(--w)}
footer{background:var(--o);color:var(--w);padding:56px 0 40px}
footer .row{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:flex-end}
header{position:sticky;top:0;z-index:5}
.nav{display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:76px;flex-wrap:wrap}
.nav ul{list-style:none;margin:0;padding:0;display:flex;gap:26px;flex-wrap:wrap;font-weight:700;font-size:17px}
.nav a{text-decoration:none}
@media (max-width:720px){.nav ul{gap:14px;font-size:15px}.wrap{padding:0 20px}}
"""

NAV = '<nav aria-label="القائمة الرئيسية"><ul><li><a href="#about">عن نوتات</a></li><li><a href="#tracks">المسارات</a></li><li><a href="#products">المنتجات</a></li><li><a href="#contact">تواصل</a></li></ul></nav>'

import re as _re
def _fix(html):
    head, sep, rest = html.partition("--font-latin:C,serif}")
    rest = rest.replace("#6B6A55","var(--m)").replace("#55543F","var(--line)")
    rest = rest.replace('fill="#353524"','style="fill:var(--o)"').replace('fill="#F4EDE4"','style="fill:var(--w)"')
    rest = _re.sub(r"rgba\(53,53,36,(\.?\d*)\)", lambda m: f"color-mix(in srgb,var(--o) {round(float(m.group(1))*100)}%,transparent)", rest)
    rest = _re.sub(r"rgba\(244,237,228,(\.?\d*)\)", lambda m: f"color-mix(in srgb,var(--w) {round(float(m.group(1))*100)}%,transparent)", rest)
    rest = _re.sub(r"rgba\(0,0,0,(\.?\d*)\)", lambda m: f"color-mix(in srgb,var(--ink-black) {round(float(m.group(1))*100)}%,transparent)", rest)
    rest = _re.sub(r"font-family:F,sans-serif|font-family:F(?=[;}\s\"])", "font-family:var(--font-body)", rest)
    rest = _re.sub(r"font-family:R,serif|font-family:R(?=[;}\s\"])", "font-family:var(--font-display)", rest)
    rest = _re.sub(r"font-family:C,serif|font-family:C(?=[;}\s\"])", "font-family:var(--font-latin)", rest)
    return head + sep + rest

def page(title_suffix, css, header, main):
    return _fix(page_raw(title_suffix, css, header, main))

def page_raw(title_suffix, css, header, main):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>نوتات · منصة عطرية ثقافية سعودية</title>
<meta name="description" content="نوتات منصة عطرية سعودية: مجتمع، أفلام وثائقية، بودكاست، وأخبار القطاع. خلف كل عطر حكاية.">
<style>{BASE}{css}</style></head><body>
{header}
<main>{main}</main>
{footer}
</body></html>"""

TRACKS = [("01","مجتمع","ملتقى يجمع قادة قطاع العطور وصنّاعه."),
          ("02","أفلام وثائقية","عن المكوّنات وأرضها والناس اللي يزرعونها ويقطفونها."),
          ("03","بودكاست","حوارات مع صنّاع العطر عن الصنعة والذاكرة."),
          ("04","أخبار","أخبار قطاع العطور، بمصدرها.")]
VALUES = [("الصدق","نقول اللي نعرفه، والرواية تنكتب بـ«يُقال»، والتخمين ما يدخل النص."),
          ("الحسّ","نوصف الرائحة بمفردات دقيقة، مو بصفات عامة."),
          ("الوقار","الناس بكرامة، والتصميم هادئ وواثق، بدون مبالغة.")]
ING = [("ورد طائفي","Taif Rose","assets/rose-grid.jpg","موطنه: الطائف"),
       ("عود","Oud","assets/oud.jpg","موطنه: جنوب شرق آسيا"),
       ("لبان","Frankincense","assets/luban.jpg","موطنه: جنوب الجزيرة العربية")]
STATS = [("+53 ألف","صفحة من 182 مصدرًا"),("نحو 7 آلاف","ساعة صوت ومرئي"),("نحو 9 ملايين","كلمة (تقديرًا)")]
LISAN_P = "مدوّنة لغوية ومعجم توليدي يحفظ الكلمة النجدية مثل ما نطقها أهلها، بشاهدها ومصدرها، ويعلّم الآلة كيف تفهمها."

# ---------------- A: تحريري هادئ ----------------
cssA = """
header{background:rgba(244,237,228,.95);border-bottom:1px solid var(--b);backdrop-filter:blur(6px)}
.meta{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:14px;color:var(--m);border-bottom:1px solid var(--b);padding:14px 0}
.sec{padding:96px 0;border-top:1px solid var(--b)}
.shead{display:grid;grid-template-columns:90px 1fr;gap:24px;align-items:baseline;margin-bottom:44px}
.num{font-family:F;font-weight:700;font-size:15px;color:var(--m);border-top:2px solid var(--o);padding-top:10px}
.shead h2{font-size:clamp(30px,4vw,46px);line-height:1.3;margin:0}
.shead .lab{font-size:15px;font-weight:700;color:var(--m);display:block;margin-bottom:6px}
.cap{display:flex;justify-content:space-between;gap:10px;font-size:15px;padding-top:12px;border-top:1px solid var(--b);margin-top:14px}
.cap b{font-size:18px}
.idx{list-style:none;margin:0;padding:0}
.idx li{display:grid;grid-template-columns:70px 1fr 1.3fr 40px;gap:20px;align-items:center;padding:26px 0;border-bottom:1px solid var(--b)}
.idx li:first-child{border-top:1px solid var(--o)}
.idx .n{font-weight:700;color:var(--m)}
.idx h3{margin:0;font-size:28px}
.idx p{margin:0;color:var(--m);font-size:17px}
@media (max-width:720px){.sec{padding:64px 0}.shead{grid-template-columns:1fr;gap:8px}.idx li{grid-template-columns:44px 1fr;gap:6px 14px}.idx li p{grid-column:2}.idx li .ar{display:none}}
"""
headerA = f'<header><div class="wrap nav"><a href="./" aria-label="نوتات، الصفحة الرئيسية">{logo("#353524",104)}</a>{NAV}</div></header>'
ingA = "".join(f'<figure style="margin:0"><div style="aspect-ratio:4/5;border-radius:24px;background:url({img}) center/cover"></div><figcaption class="cap"><b>{n}</b><span style="color:var(--m)">{o}</span></figcaption></figure>' for n,e,img,o in ING)
tracksA = "".join(f'<li><span class="n">{n}</span><h3>{t}</h3><p>{d}</p><span class="ar" aria-hidden="true" style="font-size:22px">←</span></li>' for n,t,d in TRACKS)
valsA = "".join(f'<div style="padding:22px 0;border-top:1px solid var(--b)"><b style="font-size:21px">{t}</b><div style="color:var(--m);font-size:17px">{d}</div></div>' for t,d in VALUES)
statsA = "".join(f'<div style="border-top:2px solid var(--o);padding-top:10px"><div style="font-size:28px;font-weight:700">{a}</div><div style="font-size:14px;color:var(--m)">{b}</div></div>' for a,b in STATS)
mainA = f"""
<div class="wrap"><div class="meta"><span>منصة عطرية ثقافية سعودية</span><span class="en" dir="ltr">NOTAT · Behind every scent, a story</span></div></div>
<section style="padding:56px 0 96px"><div class="wrap">
<h1 class="r" style="font-size:clamp(44px,7.4vw,104px);line-height:1.35;margin:0 0 28px;max-width:1000px">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:28px 56px;align-items:end;margin-bottom:40px">
<p style="font-size:clamp(18px,2.1vw,21px);color:var(--m);margin:0;max-width:560px">نوتات تصوّر الرائحة قبل ما تصير عطر: الأرض اللي تطلع منها، واليد اللي تصنعها، والأثر اللي تتركه في الناس.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:flex-end"><a class="btn" href="#tracks">اكتشف المسارات</a><a class="btn ghost" href="lisan/">لسان معتسال</a></div></div>
<figure style="margin:0"><div style="height:clamp(280px,40vw,540px);border-radius:28px;background:url(assets/rose-field.jpg) center 40%/cover"></div>
<figcaption class="cap"><b>ورد طائفي</b><span style="color:var(--m)">من الأرض إلى العطر</span></figcaption></figure>
</div></section>
<section id="about" class="sec"><div class="wrap">
<div class="shead"><span class="num">01</span><div><span class="lab">عن نوتات</span><h2>منصة تجمع العطر وأهله وحكايته</h2></div></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px 72px">
<p style="font-size:20px;margin:0">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس.</p>
<div>{valsA}</div></div></div></section>
<section class="sec"><div class="wrap">
<div class="shead"><span class="num">02</span><div><span class="lab">نوتة القلب</span><h2>من المكوّن تبدأ الحكاية</h2></div></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px">{ingA}</div></div></section>
<section id="tracks" class="sec"><div class="wrap">
<div class="shead"><span class="num">03</span><div><span class="lab">المسارات</span><h2>أربعة مسارات، وهوية وحدة</h2></div></div>
<ul class="idx">{tracksA}</ul>
<div style="margin-top:40px;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:28px;align-items:center">
<div style="aspect-ratio:16/10;border-radius:24px;background:url(assets/oud.jpg) center/cover"></div>
<div><span style="font-size:15px;font-weight:700;color:var(--m)">سلسلة</span><div class="r" style="font-size:52px;line-height:1.5">الأنف والعطر</div><p style="color:var(--m);font-size:17px;margin:0 0 18px">حلقات بودكاست نوتات مع صنّاع العطر.</p><a class="btn" href="https://notatpodcast.com">بودكاست نوتات</a></div></div>
</div></section>
<section id="products" class="sec"><div class="wrap">
<div class="shead"><span class="num">04</span><div><span class="lab">المنتجات</span><h2>منتجات نوتات</h2></div></div>
<article style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px 72px;align-items:center">
<div style="display:flex;flex-direction:column;gap:14px"><span style="font-size:15px;font-weight:700;color:var(--m)">المنتج الأول · قريبًا</span>
<h3 class="r" style="font-size:clamp(52px,6.4vw,84px);line-height:1.3;margin:0">لسان معتسال</h3>
<p style="margin:0;font-size:20px;font-weight:700">الدليل التوليدي لألفاظ اللهجة النجدية المحكية</p>
<p style="margin:0;color:var(--m);font-size:17px">{LISAN_P}</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:10px 0">{statsA}</div>
<div><a class="btn" href="lisan/">صفحة المشروع</a></div></div>
<div style="background:var(--d);border-radius:28px;display:flex;align-items:center;justify-content:center;padding:40px"><img src="assets/lisan-card.png" alt="كرت مشروع لسان معتسال" style="width:100%;max-width:320px;height:auto;border-radius:14px;box-shadow:0 20px 40px rgba(53,53,36,.18)"></div>
</article><p style="font-size:15px;color:var(--m);margin-top:24px">منتجات أخرى قيد الإعداد.</p></div></section>
"""

# ---------------- B: المكوّن بطل ----------------
cssB = """
header{background:var(--o);color:var(--w)}
.hero{position:relative;min-height:min(88svh,820px);display:flex;align-items:flex-end;color:var(--w);background:linear-gradient(to top,rgba(53,53,36,.92),rgba(53,53,36,.25) 60%,rgba(53,53,36,.4)),url(assets/hail.jpg) center/cover}
.sec{padding:96px 0}
.lab{font-size:15px;font-weight:700;opacity:.75}
h2{font-size:clamp(30px,4vw,46px);line-height:1.3;margin:10px 0 18px}
.ing{position:relative;border-radius:28px;overflow:hidden;aspect-ratio:3/4;color:var(--w);display:flex;flex-direction:column;justify-content:space-between;padding:22px}
.ing::before{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(53,53,36,.85),rgba(53,53,36,0) 55%)}
.ing>*{position:relative}
.ing .o{align-self:flex-start;background:rgba(244,237,228,.92);color:var(--o);border-radius:999px;padding:4px 14px;font-size:14px;font-weight:700}
.ing .nm{font-family:R;font-size:clamp(52px,6vw,76px);line-height:1.3}
.step{border-top:1px solid rgba(244,237,228,.35);padding-top:18px}
.step .n{font-weight:700;opacity:.7}
.step h3{font-family:R;font-weight:400;font-size:44px;line-height:1.4;margin:4px 0 6px}
@media (max-width:720px){.sec{padding:64px 0}}
"""
headerB = f'<header><div class="wrap nav"><a href="./" aria-label="نوتات، الصفحة الرئيسية">{logo("#F4EDE4",104)}</a>{NAV}</div></header>'
ingB = "".join(f'<figure class="ing" style="margin:0;background:url({img}) center/cover"><span class="o">{o}</span><figcaption><div class="nm">{n}</div><div class="en" dir="ltr" style="font-size:20px;opacity:.85;text-align:right">{e}</div></figcaption></figure>' for n,e,img,o in ING)
stepsB = "".join(f'<div class="step"><span class="n">{n}</span><h3>{t}</h3><p style="margin:0;opacity:.8;font-size:17px">{d}</p></div>' for n,t,d in [("01","الأرض","وين ينبت المكوّن، ومين يزرعه، ومتى يُقطف."),("02","اليد","الصنعة: التقطير والخلط والصبر اللي ما يبان في القارورة."),("03","الأثر","الذاكرة اللي يتركها العطر في الناس والمكان.")])
tracksB = "".join(f'<article style="background:var(--w);border-radius:24px;padding:26px;display:flex;flex-direction:column;gap:8px"><span style="font-weight:700;color:var(--m)">{n}</span><h3 style="margin:0;font-size:26px">{t}</h3><p style="margin:0;color:var(--m);font-size:17px">{d}</p></article>' for n,t,d in TRACKS)
statsB = "".join(f'<div><div style="font-size:28px;font-weight:700">{a}</div><div style="font-size:14px;opacity:.75">{b}</div></div>' for a,b in STATS)
valsB = "".join(f'<div style="display:flex;gap:14px;align-items:flex-start"><span class="dia" style="margin-top:12px;color:var(--o)"></span><div><b style="font-size:20px">{t}</b><div style="color:var(--m)">{d}</div></div></div>' for t,d in VALUES)
mainB = f"""
<section class="hero"><div class="wrap" style="padding-bottom:64px;padding-top:120px;width:100%">
<span style="display:inline-block;border:1.5px solid var(--w);border-radius:999px;padding:6px 18px;font-size:15px;font-weight:700">منصة عطرية ثقافية سعودية</span>
<h1 class="r" style="font-size:clamp(46px,8vw,112px);line-height:1.3;margin:22px 0 14px;max-width:980px">من الأرض إلى الأثر</h1>
<p style="font-size:clamp(18px,2.2vw,22px);max-width:620px;margin:0 0 30px;opacity:.92">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها: الأرض اللي يطلع منها المكوّن، واليد اللي تصنعه، والأثر اللي يتركه في الناس.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn light" href="#ingredients">ابدأ من المكوّن</a><a class="btn lghost" href="lisan/">لسان معتسال</a></div>
<div style="margin-top:40px;font-size:13px;opacity:.7">صحراء حائل · تصوير رباح الشمري (Unsplash)</div>
</div></section>
<section id="ingredients" class="sec"><div class="wrap">
<div class="lab">نوتة القلب</div><h2>المكوّن بطل الحكاية</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px">{ingB}</div></div></section>
<section class="sec" style="background:var(--o);color:var(--w)"><div class="wrap">
<div class="lab">رحلة كل حكاية</div><h2>ثلاث محطات نتبعها في كل عمل</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px">{stepsB}</div></div></section>
<section id="about" class="sec"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:48px">
<div><div class="lab">عن نوتات</div><h2>منصة تجمع العطر وأهله وحكايته</h2><p style="font-size:19px;margin:0">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس.</p></div>
<div style="display:flex;flex-direction:column;gap:20px;padding-top:30px">{valsB}</div></div></section>
<section id="tracks" class="sec" style="background:var(--d)"><div class="wrap">
<div class="lab">المسارات</div><h2>أربعة مسارات، وهوية وحدة</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px">{tracksB}</div>
<div style="margin-top:18px;border-radius:28px;min-height:320px;background:linear-gradient(to left,rgba(53,53,36,.85),rgba(53,53,36,.1)),url(assets/oud.jpg) center/cover;color:var(--w);padding:40px 34px;display:flex;flex-direction:column;justify-content:center;gap:10px">
<div class="lab">سلسلة</div><div class="r" style="font-size:clamp(44px,5vw,64px);line-height:1.4">الأنف والعطر</div><a class="btn light" href="https://notatpodcast.com" style="align-self:flex-start">بودكاست نوتات</a></div>
</div></section>
<section id="products" class="sec" style="background:var(--p)"><div class="wrap">
<div class="lab">المنتجات</div><h2>منتجات نوتات</h2>
<article style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px;align-items:center">
<div style="display:flex;flex-direction:column;gap:14px"><span style="align-self:flex-start;background:var(--o);color:var(--w);border-radius:999px;padding:4px 14px;font-size:14px;font-weight:700">المنتج الأول · قريبًا</span>
<h3 class="r" style="font-size:clamp(52px,6.4vw,84px);line-height:1.3;margin:0">لسان معتسال</h3>
<p style="margin:0;font-size:20px;font-weight:700">الدليل التوليدي لألفاظ اللهجة النجدية المحكية</p>
<p style="margin:0;opacity:.85;font-size:17px">{LISAN_P}</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:10px 0">{statsB}</div>
<div><a class="btn" href="lisan/">صفحة المشروع</a></div></div>
<div style="display:flex;justify-content:center"><img src="assets/lisan-card.png" alt="كرت مشروع لسان معتسال" style="width:100%;max-width:320px;height:auto;border-radius:14px;box-shadow:0 24px 50px rgba(0,0,0,.35)"></div>
</article><p style="font-size:15px;opacity:.7;margin-top:24px">منتجات أخرى قيد الإعداد.</p></div></section>
"""

# ---------------- C: سلاسل وكلمة ----------------
cssC = """
header{background:var(--p);border-bottom:1.5px solid var(--o)}
.sec{padding:88px 0}
.lab{font-size:15px;font-weight:700}
h2{font-size:clamp(30px,4vw,46px);line-height:1.3;margin:10px 0 22px}
.tag{display:inline-flex;align-items:center;gap:8px;background:var(--o);color:var(--w);border-radius:999px;padding:5px 14px;font-size:14px;font-weight:700}
.card{border-radius:28px;padding:28px;position:relative;overflow:hidden}
.ser{border-radius:28px;padding:26px;min-height:250px;display:flex;flex-direction:column;justify-content:space-between;gap:16px}
.ser .no{font-family:F;font-weight:700;font-size:44px;line-height:1}
.ingc{position:relative;border-radius:28px;overflow:hidden;aspect-ratio:1/1;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--w)}
.ingc::before{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(53,53,36,.6),rgba(53,53,36,.25) 75%)}
.ingc>*{position:relative}
@media (max-width:720px){.sec{padding:60px 0}}
"""
headerC = f'<header><div class="wrap nav"><a href="./" aria-label="نوتات، الصفحة الرئيسية">{logo("#353524",104)}</a>{NAV}</div></header>'
serC = "".join(f'<article class="ser" style="background:{bg}"><div style="display:flex;justify-content:space-between;align-items:flex-start"><span class="no">{n}</span><span class="dia" style="color:var(--o)"></span></div><div><h3 style="margin:0 0 6px;font-size:28px">{t}</h3><p style="margin:0;font-size:17px;opacity:.85">{d}</p></div></article>' for (n,t,d),bg in zip(TRACKS,["var(--p)","var(--k)","var(--b)","var(--w);border:1.5px solid var(--o)"]))
ingC = "".join(f'<figure class="ingc" style="margin:0;background:url({img}) center/cover"><figcaption><div style="font-size:14px;font-weight:700;opacity:.9">مكونات نوتات · {i:02d}</div><div class="r" style="font-size:clamp(56px,6.5vw,84px);line-height:1.3">{n}</div><div style="font-size:15px;opacity:.9">{o}</div></figcaption></figure>' for i,(n,e,img,o) in enumerate(ING,1))
statsC = "".join(f'<div style="background:var(--w);border-radius:20px;padding:16px"><div style="font-size:26px;font-weight:700">{a}</div><div style="font-size:14px;color:var(--m)">{b}</div></div>' for a,b in STATS)
valsC = "".join(f'<div class="card" style="background:var(--w);padding:22px"><span class="dia" style="color:var(--p)"></span><b style="display:block;font-size:22px;margin-top:8px">{t}</b><div style="color:var(--m);font-size:16px">{d}</div></div>' for t,d in VALUES)
mainC = f"""
<section style="background:var(--p);padding:64px 0 88px;position:relative;overflow:hidden">
<div aria-hidden="true" style="position:absolute;width:420px;height:420px;border-radius:50%;background:var(--k);bottom:-220px;left:-140px"></div>
<div class="wrap" style="position:relative;display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:40px;align-items:center">
<div><span class="tag">منصة عطرية ثقافية سعودية</span>
<h1 class="r" style="font-size:clamp(46px,7vw,92px);line-height:1.4;margin:22px 0 14px">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p style="font-size:clamp(18px,2.2vw,21px);max-width:540px;margin:0 0 28px">نوتات تصوّر الرائحة قبل ما تصير عطر: الأرض اللي تطلع منها، واليد اللي تصنعها، والأثر اللي تتركه في الناس.</p>
<div style="display:flex;gap:14px;flex-wrap:wrap"><a class="btn" href="#tracks">اكتشف المسارات</a><a class="btn ghost" href="lisan/">لسان معتسال</a></div></div>
<div class="card" style="background:var(--o);color:var(--w);padding:34px;min-height:420px;display:flex;flex-direction:column;justify-content:space-between">
<div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap"><span style="font-weight:700;font-size:15px">كلمة من لسان معتسال</span><span style="font-weight:700;font-size:15px;opacity:.75"><span dir="ltr">№ 001</span> · مثال للقالب</span></div>
<div><div class="r" style="font-size:clamp(84px,11vw,140px);line-height:1.2">الحين</div><div style="font-size:20px;margin-top:6px">ظرف زمان: الآن، في هذا الوقت.</div></div>
<a class="btn light" href="lisan/" style="align-self:flex-start">تعرّف على المشروع</a></div>
</div></section>
<section id="about" class="sec"><div class="wrap">
<div class="lab">عن نوتات</div><h2>منصة تجمع العطر وأهله وحكايته</h2>
<p style="font-size:20px;max-width:820px;margin:0 0 30px">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px">{valsC}</div></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap">
<div class="lab">مكونات نوتات</div><h2>كل حلقة اسمها اسم المكوّن</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px">{ingC}</div></div></section>
<section id="tracks" class="sec"><div class="wrap">
<div class="lab">المسارات</div><h2>أربعة مسارات، وهوية وحدة</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px">{serC}</div></div></section>
<section class="sec" style="background:var(--k)"><div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:32px;align-items:center">
<div><div class="lab">سؤال الأسبوع</div><div class="r" style="font-size:clamp(44px,6vw,76px);line-height:1.4;margin:10px 0">وش أول رائحة تتذكرها من بيتكم؟</div>
<p style="font-size:18px;margin:0 0 20px">نجمع الإجابات ونرويها في حلقات «الأنف والعطر».</p>
<a class="btn" href="mailto:s@notat.sa?subject=%D8%B3%D8%A4%D8%A7%D9%84%20%D8%A7%D9%84%D8%A3%D8%B3%D8%A8%D9%88%D8%B9">شاركنا ذكراك</a></div>
<div style="border-radius:28px;aspect-ratio:4/3;background:url(assets/oud.jpg) center/cover"></div></div></section>
<section id="products" class="sec" style="background:var(--d)"><div class="wrap">
<div class="lab">المنتجات</div><h2>منتجات نوتات</h2>
<article style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:40px;align-items:center">
<div style="display:flex;flex-direction:column;gap:14px"><span style="align-self:flex-start;background:var(--o);color:var(--w);border-radius:999px;padding:4px 14px;font-size:14px;font-weight:700">المنتج الأول · قريبًا</span>
<h3 class="r" style="font-size:clamp(52px,6.4vw,84px);line-height:1.3;margin:0">لسان معتسال</h3>
<p style="margin:0;font-size:20px;font-weight:700">الدليل التوليدي لألفاظ اللهجة النجدية المحكية</p>
<p style="margin:0;color:var(--m);font-size:17px">{LISAN_P}</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:10px 0;color:var(--o)">{statsC}</div>
<div><a class="btn" href="lisan/">صفحة المشروع</a></div></div>
<div style="display:flex;justify-content:center"><img src="assets/lisan-card.png" alt="كرت مشروع لسان معتسال" style="width:100%;max-width:320px;height:auto;border-radius:14px;box-shadow:0 24px 50px rgba(0,0,0,.35)"></div>
</article></div></section>
"""

for name, css, hdr, main in [("a",cssA,headerA,mainA),("b",cssB,headerB,mainB),("c",cssC,headerC,mainC)]:
    pathlib.Path(f'/home/claude/redesign/{name}.html').write_text(page(name,css,hdr,main),encoding='utf-8')
print("ok")
