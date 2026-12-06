import pathlib, re
src_lines = pathlib.Path('/home/claude/redesign/build.py').read_text(encoding='utf-8').split('\n')[:79]
exec('\n'.join(src_lines))  # BASE, logo(), _fix, TRACKS, VALUES, STATS
BASE = BASE.replace('body::after{content:"";position:fixed;inset:0;','body{position:relative}\nbody::after{content:"";position:absolute;inset:0;') + '\nbody::before{content:"";position:absolute;inset:0;pointer-events:none;background:url(./assets/texture.png);background-size:600px;filter:invert(1);opacity:.14;mix-blend-mode:screen;z-index:21}\n'

STATS = [("+53 ألف","صفحة من 182 مصدرًا"),("نحو 7 آلاف","ساعة صوت ومرئي"),("نحو 9 ملايين","كلمة (تقديرًا)")]
import os
OUT = pathlib.Path(os.environ.get('NOTAT_OUT','/home/claude/site2'))
A = 'assets/'
NAVITEMS = [("عن نوتات","#about"),("مكونات نوتات","#ingredients"),("لسان معتسال","#lisan"),("المسارات","#tracks"),("تواصل","#contact")]
def nav(dark=False):
    li = ''.join(f'<li><a href="{h}">{t}</a></li>' for t,h in NAVITEMS)
    return f'<div class="wrap nav"><a href="#" aria-label="نوتات، الرئيسية">{logo("#F4EDE4" if dark else "#353524",104)}</a><nav aria-label="القائمة الرئيسية"><ul>{li}</ul></nav></div>'

FOOT = f'''<footer id="contact"><div class="wrap">
<div class="row"><div>{logo("#F4EDE4",150)}<p class="r" style="font-size:26px;margin:18px 0 0">خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</p></div>
<div style="min-width:260px"><p style="font-weight:700;margin:0 0 8px">القائمة البريدية</p><p style="margin:0 0 12px;opacity:.85">حكايات العطر وأخبار نوتات في بريدك · قريبًا</p>
<form onsubmit="event.preventDefault()" style="display:flex;gap:8px"><label class="sr" for="em">بريدك</label><input id="em" type="email" placeholder="بريدك الإلكتروني" style="flex:1;min-height:48px;border-radius:999px;border:1.5px solid var(--w);background:transparent;color:var(--w);padding:0 18px;font:inherit"><button class="btn light" type="submit">اشترك</button></form></div></div>
<div class="row" style="margin-top:44px;border-top:1px solid var(--line);padding-top:22px;font-size:15px"><ul style="list-style:none;margin:0;padding:0;display:flex;gap:18px;flex-wrap:wrap"><li>s@notat.sa</li><li>إنستغرام</li><li>X</li><li>يوتيوب</li><li>سناب</li><li>تيك توك</li><li>لنكدإن</li></ul><span>© 2026 نوتات <span aria-hidden="true">·</span> منصة عطرية ثقافية سعودية</span></div>
</div></footer>'''


INGS = [("ورد طائفي","الطائف","pat_rose.jpg"),("عود","جنوب شرق آسيا","pat_oud.jpg"),("لبان","جنوب الجزيرة العربية","pat_luban.jpg"),
        ("صندل","الهند وإندونيسيا","ing_sandal.jpg"),("باتشولي","جنوب شرق آسيا","ing_patchouli.jpg"),("نارنج","جنوب شرق آسيا والمتوسط","ing_narenj_blossom.jpg"),
        ("فيتيفر","الهند وهايتي","ing_vetiver.jpg"),("فانيلا","المكسيك أصلًا","ing_vanilla.jpg")]
INDEX_CSS = """.idx{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;margin-top:40px}
.idx figure{margin:0}.idx img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:28px}
.idx .n{font-family:R,serif;font-size:34px;margin:12px 0 0;line-height:1.3}.idx .o{font-size:15px;color:var(--m);font-weight:700}
@media (max-width:900px){.idx{grid-template-columns:repeat(2,minmax(0,1fr))}}"""
def index_html(title="فهرس المكوّنات", sub="ثمانية مكوّنات نبدأ منها، والقائمة تكبر مع كل حلقة."):
    cards=''.join(f'<figure><img src="{A}{img}" alt="{n}"><figcaption><p class="n">{n}</p><span class="o">{o}</span></figcaption></figure>' for n,o,img in INGS)
    return f'<section class="sec" style="padding-top:40px"><div class="wrap"><span class="cap" style="background:var(--d)">المكوّنات</span><h2 class="h2" style="margin-top:14px">{title}</h2><p class="lead">{sub}</p><div class="idx">{cards}</div></div></section>'

COMMON = '''.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
img{display:block;max-width:100%}
.cap{display:inline-flex;align-items:center;gap:10px;padding:6px 16px;border-radius:999px;font-size:15px;font-weight:700}
.sec{padding:110px 0}
.h2{font-family:R,serif;font-weight:400;font-size:clamp(40px,5vw,64px);line-height:1.45;margin:0}
.lead{font-size:clamp(18px,1.6vw,21px);max-width:62ch}
.dict{border-top:2px solid var(--o);padding-top:22px}
.dict .w{font-family:R,serif;font-size:clamp(56px,7vw,96px);line-height:1.3}
.dict .pos{font-size:15px;color:var(--m);font-weight:700}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:34px}
.stats b{display:block;white-space:nowrap;font-size:clamp(26px,3vw,38px)}
@media (max-width:720px){.sec{padding:72px 0}.stats{grid-template-columns:minmax(0,1fr)}}
'''+INDEX_CSS+'''
'''

LISAN_DICT = '''<div class="dict"><div class="pos">مدخل من المعجم · مثال توضيحي</div>
<div class="w">لسان معتسال</div>
<p class="lead" style="margin:6px 0 0">الدليل التوليدي لألفاظ اللهجة النجدية المحكية: مدوّنة لغوية ومعجم توليدي يحفظ الكلمة النجدية مثل ما نطقها أهلها، بشاهدها ومصدرها، ويعلّم الآلة كيف تفهمها.</p></div>'''
def stats_html():
    return '<div class="stats">'+''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in STATS)+'</div><p style="font-size:15px;color:var(--m);margin-top:14px">المنجز حتى الآن: نحو 10,400 صفحة منسوخة. والأرقام المسبوقة بـ«نحو» تقديرية.</p>'

# ---------------- Direction A: المتحف (archive / magazine) ----------------
CSS_A = COMMON + '''
header{background:var(--w)} .nav{border-bottom:1px solid var(--b)}
.hero{padding:56px 0 90px}
.hero .grid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:end}
.hero h1{font-family:R,serif;font-weight:400;font-size:clamp(46px,6vw,84px);line-height:1.4;margin:22px 0 18px}
.hero figure{margin:0}.hero img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:28px}
figcaption{font-size:14px;color:var(--m);margin-top:10px}
.def{background:var(--d);padding:64px 0}
.def p{font-family:R,serif;font-size:clamp(30px,3.6vw,48px);line-height:1.6;margin:0;max-width:24ch}
.mag{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:28px;margin-top:44px}
.mag .side{display:grid;gap:28px}
.story img{width:100%;object-fit:cover;border-radius:28px}
.story .big{aspect-ratio:4/5}.story .sm{aspect-ratio:16/10}
.story h3{font-family:R,serif;font-weight:400;font-size:34px;margin:16px 0 4px}
.story p{margin:0;color:var(--m)}
.bw img{filter:grayscale(1) contrast(1.05)}
.tracks{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:40px;border-top:2px solid var(--o)}
.tracks div{padding:22px 18px 0 18px;border-left:1px solid var(--b)} .tracks div:last-child{border-left:0}
.tracks b{font-size:15px;color:var(--m)} .tracks h3{font-family:R,serif;font-weight:400;font-size:32px;margin:6px 0}
.lisan{background:var(--o);color:var(--w)} .lisan .dict{border-color:var(--w)} .lisan .pos{color:var(--b)}
.vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:36px}
.vals h3{font-family:R,serif;font-weight:400;font-size:34px;margin:0 0 6px}
@media (max-width:900px){.hero .grid,.mag{grid-template-columns:minmax(0,1fr)}.tracks,.vals{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.tracks,.vals{grid-template-columns:minmax(0,1fr)}.tracks div{border-left:0;border-bottom:1px solid var(--b);padding:18px 0}}
'''
def dir_a():
    tracks = ''.join(f'<div><b>{n}</b><h3>{t}</h3><p>{d}</p></div>' for n,t,d in TRACKS)
    vals = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in VALUES)
    main = f'''
<section class="hero"><div class="wrap grid">
<div><span class="cap" style="background:var(--d)"><span class="dia" style="color:var(--p)"></span>منصة عطرية ثقافية سعودية</span>
<h1>خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p class="lead">نوتات تصوّر الرائحة قبل ما تصير عطر: الأرض اللي تطلع منها، واليد اللي تصنعها، والأثر اللي تتركه في الناس.</p>
<p style="margin-top:28px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#ingredients">اكتشف الحكايات</a><a class="btn ghost" href="#lisan">لسان معتسال</a></p></div>
<figure><img src="{A}hero_rose.jpg" alt="سلال ورد طائفي في مدرجات الهدا عند الفجر"><figcaption>ورد طائفي · الهدا</figcaption></figure>
</div></section>
<section class="def" id="about"><div class="wrap"><p>الأرض اللي يطلع منها العطر، واليد اللي تصنعه، والأثر اللي يتركه في الناس.</p></div></section>
<section class="sec" id="ingredients"><div class="wrap">
<span class="cap" style="background:var(--d)">نوتة القلب</span><h2 class="h2" style="margin-top:14px">من المكوّن تبدأ الحكاية</h2>
<div class="mag">
<article class="story"><img class="big" src="{A}hero_oud.jpg" alt="يدان تكسران قطع العود بجانب مبخرة"><h3>عود</h3><p>اليد اللي تكسره، والجمر اللي يكشفه.</p></article>
<div class="side">
<article class="story"><img class="sm" src="{A}distill.jpg" alt="قدور تقطير ماء الورد في الطائف"><h3>ورد طائفي</h3><p>من المدرجات إلى القدور.</p></article>
<article class="story"><img class="sm" src="{A}hero_luban.jpg" alt="دموع اللبان على ورق"><h3>لبان</h3><p>دمعة الشجرة، ودخان المجالس.</p></article>
</div></div></div></section>
{index_html()}
<section class="sec lisan" id="lisan"><div class="wrap" style="display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:center">
<div><span class="cap" style="background:var(--w);color:var(--o)">منتجنا الأول · قريبًا</span><div style="margin-top:26px">{LISAN_DICT}</div>{stats_html()}<p style="margin-top:30px"><a class="btn light" href="lisan/">صفحة المشروع</a></p></div>
<figure class="bw" style="margin:0"><img src="{A}nafud.jpg" alt="كثبان النفود وقت الغروب" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></figure>
</div></section>
<section class="sec" id="tracks"><div class="wrap"><span class="cap" style="background:var(--d)">المسارات</span><h2 class="h2" style="margin-top:14px">أربعة مسارات، وهوية وحدة</h2><div class="tracks">{tracks}</div></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">قيمنا</h2><div class="vals">{vals}</div></div></section>
'''
    return page_raw('', CSS_A, f'<header>{nav()}</header>', main)

# ---------------- Direction B: المكوّن بطل الحكاية ----------------
CSS_B = COMMON + '''
header{position:absolute;inset:0 0 auto 0;color:var(--w)}
.hero{position:relative;height:100svh;min-height:620px;color:var(--w);display:flex;align-items:flex-end}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,color-mix(in srgb,var(--o) 82%,transparent),transparent 62%),linear-gradient(to bottom,color-mix(in srgb,var(--o) 70%,transparent),transparent 22%)}
.hero .in{position:relative;z-index:1;padding-bottom:72px}
.hero .word{font-family:R,serif;font-size:clamp(110px,18vw,250px);line-height:1;margin:0}
.hero .orig{font-weight:700;letter-spacing:.02em}
.hero h1{font-family:R,serif;font-weight:400;font-size:clamp(26px,3vw,38px);margin:14px 0 0;max-width:30ch}
.band{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:84svh}
.band img{width:100%;height:100%;object-fit:cover}
.band .txt{display:flex;flex-direction:column;justify-content:center;padding:64px clamp(28px,6vw,96px)}
.band .word{font-family:R,serif;font-size:clamp(80px,11vw,150px);line-height:1.1;margin:0}
.band.rev .txt{order:-1}
.apricot{background:var(--p);color:var(--o)}
.tr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:40px}
.tr div{background:var(--d);border-radius:28px;padding:28px}
.tr h3{font-family:R,serif;font-weight:400;font-size:32px;margin:8px 0}
.about{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:center}
.about img{border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%}
@media (max-width:900px){.band,.about{grid-template-columns:minmax(0,1fr)}.band{min-height:auto}.band img{aspect-ratio:4/3;height:auto}.band.rev .txt{order:0}.tr{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.tr{grid-template-columns:minmax(0,1fr)}}
'''
def dir_b():
    tr = ''.join(f'<div><b>{n}</b><h3>{t}</h3><p style="margin:0">{d}</p></div>' for n,t,d in TRACKS)
    def band(word, orig, line, img, alt, rev, bg):
        return f'<section class="band{" rev" if rev else ""}" style="background:var({bg})"><img src="{A}{img}" alt="{alt}"><div class="txt"><span class="cap" style="background:var(--w);align-self:flex-start">{orig}</span><p class="word">{word}</p><p class="lead">{line}</p></div></section>'
    main = f'''
<section class="hero"><img src="{A}hero_rose.jpg" alt="سلال ورد طائفي في مدرجات الهدا"><div class="wrap in">
<span class="orig">الطائف · الهدا</span><p class="word">ورد</p>
<h1>خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p style="margin-top:26px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn light" href="#ingredients">ابدأ من المكوّن</a><a class="btn lghost" href="#lisan">لسان معتسال</a></p></div></section>
<div id="ingredients">
{band("عود","جنوب شرق آسيا","اليد اللي تكسره، والجمر اللي يكشفه. من الغابة إلى المبخرة.","hero_oud.jpg","يدان تكسران قطع العود بجانب مبخرة",False,"--d")}
{band("لبان","جنوب الجزيرة العربية","دمعة الشجرة، ودخان المجالس. رائحة عبرت طرق القوافل.","hero_luban.jpg","دموع اللبان على ورق",True,"--w")}
{band("ورد","الطائف","من المدرجات إلى قدور التقطير، موسم كل سنة.","distill.jpg","قدور تقطير ماء الورد",False,"--d")}
</div>
{index_html()}
<section class="sec apricot" id="lisan"><div class="wrap" style="max-width:980px"><span class="cap" style="background:var(--o);color:var(--w)">منتجنا الأول · قريبًا</span><div style="margin-top:26px">{LISAN_DICT}</div>{stats_html()}<p style="margin-top:30px"><a class="btn" href="lisan/">صفحة المشروع</a></p></div></section>
<section class="sec" id="about"><div class="wrap about"><img src="{A}hands_vial.jpg" alt="يد تمسك قارورة زيت ورد"><div><span class="cap" style="background:var(--d)">عن نوتات</span><h2 class="h2" style="margin-top:14px">منصة تجمع العطر وأهله وحكايته</h2><p class="lead">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس.</p></div></div></section>
<section class="sec" id="tracks" style="padding-top:0"><div class="wrap"><h2 class="h2">أربعة مسارات، وهوية وحدة</h2><div class="tr">{tr}</div></div></section>
'''
    return page_raw('', CSS_B, f'<header>{nav(dark=True)}</header>', main)

# ---------------- Direction C: السلاسل (series system) ----------------
SERIES = [("مكونات نوتات","ورد","pat_rose.jpg","--o","--w","الحلقة 01"),
          ("مكونات نوتات","لبان","pat_luban.jpg","--d","--o","الحلقة 02"),
          ("مكونات نوتات","عود","pat_oud.jpg","--b","--o","الحلقة 03"),
          ("لسان معتسال","معتسال","najd_door.jpg","--p","--o","كلمة"),
          ("أفلام نوتات","الهدا","distill.jpg","--k","--o","فيلم"),
          ("بودكاست نوتات","المبخرة","mabkhara.jpg","--o","--w","حلقة")]
CSS_C = COMMON + '''
header{background:var(--w)}
.hero{padding:70px 0 100px;text-align:center}
.hero .w{font-family:R,serif;font-size:clamp(110px,17vw,230px);line-height:1.1;margin:28px 0 0}
.hero .gl{font-size:17px;color:var(--m);margin:4px 0 0}
.hero h1{font-family:R,serif;font-weight:400;font-size:clamp(28px,3.2vw,42px);margin:36px auto 0;max-width:28ch}
.grid6{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:40px}
.cover{border-radius:28px;padding:22px;display:flex;flex-direction:column;gap:16px;min-height:100%}
.cover img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:20px}
.cover .w{font-family:R,serif;font-size:56px;line-height:1.2;margin:0}
.cover .top{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:15px}
.q{background:var(--k);color:var(--o);text-align:center}
.q h2{font-family:R,serif;font-weight:400;font-size:clamp(40px,5.6vw,76px);line-height:1.45;margin:0 auto;max-width:18ch}
.q form{display:flex;gap:10px;max-width:620px;margin:34px auto 0}
.q input{flex:1;min-height:52px;border-radius:999px;border:1.5px solid var(--o);background:var(--w);padding:0 20px;font:inherit;color:var(--o)}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}
@media (max-width:900px){.grid6{grid-template-columns:repeat(2,minmax(0,1fr))}.split{grid-template-columns:minmax(0,1fr)}}
@media (max-width:560px){.grid6{grid-template-columns:minmax(0,1fr)}.q form{flex-direction:column}}
'''
def dir_c():
    covers = ''.join(f'<article class="cover" style="background:var({bg});color:var({fg})"><div class="top"><span>{s}</span><span class="cap" style="background:var(--w);color:var(--o)">{n}</span></div><img src="{A}{img}" alt=""><p class="w">{w}</p></article>' for s,w,img,bg,fg,n in SERIES)
    tracks = '، '.join(t for _,t,_ in TRACKS)
    main = f'''
<section class="hero"><div class="wrap"><span class="cap" style="background:var(--d)"><span class="dia" style="color:var(--p)"></span>كلمة من لسان معتسال · مثال توضيحي</span>
<p class="w">معتسال</p><p class="gl">[معنى الكلمة وشاهدها ومصدرها من المعجم]</p>
<h1>خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn" href="#series">تصفّح السلاسل</a><a class="btn ghost" href="#lisan">لسان معتسال</a></p></div></section>
<section class="sec" id="series" style="padding-top:20px"><div class="wrap"><span class="cap" style="background:var(--d)">السلاسل</span><h2 class="h2" style="margin-top:14px">كلمة، وصورة، ورقم حلقة</h2><p class="lead">{tracks}، ومعها سلسلة «الأنف والعطر».</p><div class="grid6">{covers}</div></div></section>
<div id="ingredients">{index_html()}</div>
<section class="sec" id="lisan" style="background:var(--d)"><div class="wrap split"><div><span class="cap" style="background:var(--o);color:var(--w)">منتجنا الأول · قريبًا</span><div style="margin-top:26px">{LISAN_DICT}</div>{stats_html()}<p style="margin-top:30px"><a class="btn" href="lisan/">صفحة المشروع</a></p></div><img src="{A}nafud.jpg" alt="كثبان النفود وقت الغروب" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec q"><div class="wrap"><span class="cap" style="background:var(--w)">السؤال الكبير</span><h2 style="margin-top:20px">وش أول ذكرى عطرية في طفولتك؟</h2><form onsubmit="event.preventDefault()"><label class="sr" for="ans">جوابك</label><input id="ans" placeholder="اكتب ذكرتك بكلمتين"><button class="btn" type="submit">شاركها</button></form></div></section>
<section class="sec" id="about"><div class="wrap" style="max-width:900px"><span class="cap" style="background:var(--d)">عن نوتات</span><h2 class="h2" style="margin-top:14px">منصة تجمع العطر وأهله وحكايته</h2><p class="lead">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس.</p></div></section>
'''
    return page_raw('', CSS_C, f'<header>{nav()}</header>', main)

def finish(h):
    h = h.replace(re.search(r'<footer id="contact">.*?</footer>', h, re.S).group(0), FOOT) if '<footer id="contact">' in h else h.replace('</main>', '</main>'+FOOT, 1)
    return _fix(h)

for name, fn in [('a', dir_a), ('b', dir_b), ('c', dir_c)]:
    (OUT/f'{name}.html').write_text(finish(fn()), encoding='utf-8')
print('built')
