import pathlib, re
src = pathlib.Path('/home/claude/site2/build2.py').read_text(encoding='utf-8')
src = src.split("for name, fn in")[0]
exec(src)

# ---------- shared ----------
PAGES = [("عن نوتات","c-about.html"),("مكونات نوتات","c-ingredients.html"),("لسان معتسال","c-lisan.html"),
         ("أفلام نوتات","c-films.html"),("بودكاست نوتات","c-podcast.html"),("تواصل","#contact")]
def navc(cur=""):
    li = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for t,h in PAGES)
    return f'''<div class="wrap nav"><a href="c.html" aria-label="نوتات، الرئيسية">{logo("#353524",104)}</a>
<nav class="dnav" aria-label="القائمة الرئيسية"><ul>{li}</ul></nav>
<details class="mnav"><summary aria-label="فتح القائمة"><span class="bars" aria-hidden="true"></span>القائمة</summary><nav aria-label="القائمة على الجوال"><ul>{li}</ul></nav></details></div>'''

# series = one colour each
SER = {"ing":("مكونات نوتات","--o","--w","c-ingredients.html"),
       "lisan":("لسان معتسال","--p","--o","c-lisan.html"),
       "film":("أفلام نوتات","--k","--o","c-films.html"),
       "pod":("بودكاست نوتات","--b","--o","c-podcast.html")}
COVERS = [("ing","ورد","pat_rose.jpg","مكوّن 01"),("ing","لبان","pat_luban.jpg","مكوّن 02"),("ing","عود","pat_oud.jpg","مكوّن 03"),
          ("lisan","السوالف","najd_door.jpg","كلمة"),("film","الهدا","distill.jpg","قريبًا"),("pod","المبخرة","mabkhara.jpg","قريبًا")]

# botanical facts, each from a cited scientific / reference source (see c-ingredients sources list)
ING = [("ورد طائفي","Rosa × damascena","pat_rose.jpg","البتلات","الطائف","زهرة وردية شبه مزدوجة، بتلاتها متموّجة، ومنها ماء الورد ودهنه."),
       ("عود","Aquilaria spp.","pat_oud.jpg","خشب القلب المتشبّع بالراتنج","جنوب شرق آسيا","الخشب السليم فاتح وبلا رائحة، ولمّا تُصاب الشجرة يغمق ويثقل بالراتنج."),
       ("لبان","Boswellia sacra","pat_luban.jpg","الراتنج الصمغي","جنوب الجزيرة العربية","يسيل من جرح اللحاء حليبيًا ثم يتصلّب دموعًا صفراء فاتحة."),
       ("صندل","Santalum album","ing_sandal.jpg","خشب القلب","الهند وإندونيسيا","خشب القلب أصفر مائل للبني وقوي الرائحة، والخشب الخارجي أبيض بلا رائحة."),
       ("باتشولي","Pogostemon cablin","ing_patchouli.jpg","الأوراق المجففة في الظل","جنوب شرق آسيا","عشبة من فصيلة النعناع، يُقطّر الدهن من أوراقها بعد تجفيفها."),
       ("نارنج","Citrus × aurantium","ing_narenj_blossom.jpg","الزهر الأبيض","موطنه جنوب شرق آسيا، ويُزرع في المتوسط","زهر أبيض بخمس بتلات وأسدية صفراء، ومنه يُقطّر النيرولي."),
       ("فيتيفر","Chrysopogon zizanioides","ing_vetiver.jpg","الجذور","الهند، ويُزرع في هايتي","عشبة جذورها ليفية طويلة، رائحتها ترابية خشبية."),
       ("فانيلا","Vanilla planifolia","ing_vanilla.jpg","القرون المعالَجة","أصلها المكسيك","القرن الطازج بلا رائحة، والمعالجة تحوّله بنيًا غامقًا وتطلع رائحته.")]
SOURCES = [("Kew · Plants of the World Online (الأسماء العلمية)","https://powo.science.kew.org"),
           ("RHS: Rosa × damascena","https://www.rhs.org.uk/plants/33926/rosa-x-damascena-(d)/details"),
           ("TRAFFIC: Agarwood use and trade","https://www.traffic.org/site/assets/files/9731/agarwood-use-and-trade-and-cites-implementation.pdf"),
           ("PMC: Boswellia sacra resin","https://pmc.ncbi.nlm.nih.gov/articles/PMC6005567"),
           ("IWST India: Sandalwood properties","https://iwst.icfre.gov.in/database/SIS/properties.html"),
           ("PMC: Pogostemon cablin","https://pmc.ncbi.nlm.nih.gov/articles/PMC6272783/"),
           ("JIRCAS: Citrus aurantium","https://www.jircas.go.jp/en/database/thaivege/029"),
           ("NParks Singapore: Chrysopogon zizanioides","https://nparks.gov.sg/florafaunaweb/flora/3/6/3668"),
           ("Britannica: Vanilla","https://www.britannica.com/plant/vanilla")]

ENTRY = {"w":"السوالف","pos":"اسم، مفردها السالفة، والفعل: سولف يسولف",
         "def":"«القصص السالفة التي يتنادمون بها»","src":"ابن عقيل الظاهري، ديوان الشعر العامي بلهجة أهل نجد، ج4، ص 150",
         "sh":[("اوجات السوالف والمثايل تقدم ⁂ ما حاسها ابن فلان عجل الكلام","ديوان الشعر العامي بلهجة أهل نجد، ج4، ص 150"),
               ("فى مجلس والربع ربع أرجالى ⁂ والسالفة وان جات ماحد شقلها","عبدالله اللويحان، روائع من الشعر النبطي، ص 168"),
               ("وسولف مع الحضار بالليل واغني ⁂ وراع الطلب يبحث ويلقى مطاليبه","مبارك السبيعي، فن المحاورة في الشعر العربي، ج1، ص 29")]}

CSS = COMMON + '''
header{background:var(--w);border-bottom:1px solid var(--d)}
.nav ul a[aria-current]{text-decoration:underline;text-underline-offset:8px;text-decoration-thickness:2px}
.mnav{display:none}
.mnav summary{list-style:none;cursor:pointer;display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 18px;border:1.5px solid var(--o);border-radius:999px;font-weight:700}
.mnav summary::-webkit-details-marker{display:none}
.bars{width:18px;height:12px;border-top:2px solid currentColor;border-bottom:2px solid currentColor;position:relative}
.bars::after{content:"";position:absolute;inset:3px 0 auto;border-top:2px solid currentColor}
.mnav ul{list-style:none;margin:12px 0 8px;padding:0;display:grid;gap:4px;font-weight:700;font-size:18px}
.mnav ul a{display:block;padding:10px 0;min-height:44px}
@media (max-width:820px){.dnav{display:none}.mnav{display:block}.mnav[open]{width:100%}.mnav[open] summary{float:left}}
.hero{padding:64px 0 96px;text-align:center}
.hero .w{font-family:R,serif;font-size:clamp(96px,16vw,220px);line-height:1.15;margin:22px 0 0}
.hero .pos{font-weight:700;color:var(--m);font-size:16px;margin:0}
.hero .def{font-family:R,serif;font-size:clamp(26px,3vw,36px);margin:14px 0 4px}
.hero .src{font-size:15px;color:var(--m);margin:0}
.hero h1{font-family:R,serif;font-weight:400;font-size:clamp(26px,3vw,38px);margin:40px auto 0;max-width:28ch;border-top:1px solid var(--b);padding-top:30px}
.legend{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}
.legend a{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;font-weight:700;font-size:15px;text-decoration:none}
.grid6{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:34px}
.cover{border-radius:28px;padding:22px;display:flex;flex-direction:column;gap:16px;text-decoration:none;position:relative;overflow:hidden}
.cover::after{content:"";position:absolute;inset:0;background:url(./assets/texture.png);background-size:600px;opacity:.16;mix-blend-mode:multiply;pointer-events:none}
.cover img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:20px}
.cover .w{font-family:R,serif;font-size:56px;line-height:1.2;margin:0}
.cover .top{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:15px;gap:10px}
.cover:focus-visible{outline:3px solid var(--o);outline-offset:4px}
.q{background:var(--k);color:var(--o);text-align:center}
.q h2{font-family:R,serif;font-weight:400;font-size:clamp(40px,5.6vw,76px);line-height:1.45;margin:0 auto;max-width:18ch}
.q form{display:flex;gap:10px;max-width:620px;margin:34px auto 0}
.q input{flex:1;min-height:52px;border-radius:999px;border:1.5px solid var(--o);background:var(--w);padding:0 20px;font:inherit;color:var(--o)}
.split{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}
.phead{padding:64px 0 40px}
.phead .w{font-family:R,serif;font-size:clamp(64px,10vw,140px);line-height:1.2;margin:16px 0 0}
.ing{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}
.ing article{display:grid;grid-template-columns:minmax(0,180px) minmax(0,1fr);gap:22px;align-items:start;border-top:2px solid var(--o);padding-top:22px}
.ing img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:24px}
.ing h3{font-family:R,serif;font-weight:400;font-size:40px;line-height:1.3;margin:0}
.ing .lat{font-family:C,serif;font-style:italic;font-weight:600;font-size:19px;margin:0 0 10px;direction:ltr;text-align:right}
.ing dl{margin:0;display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 12px;font-size:15px}
.ing dt{font-weight:700}.ing dd{margin:0}
.src-list{font-size:15px;color:var(--m);columns:2;gap:40px;padding-inline-start:20px}
.src-list a{overflow-wrap:anywhere}
.sh{list-style:none;padding:0;margin:26px 0 0;display:grid;gap:22px}
.sh li{border-inline-start:3px solid var(--p);padding-inline-start:18px}
.sh q{font-family:R,serif;font-size:clamp(22px,2.4vw,30px);quotes:none;display:block;line-height:1.6}
.sh small{color:var(--m);font-size:15px}
.soon{background:var(--d);border-radius:28px;padding:40px;text-align:center}
.vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin-top:30px}
.vals div{border-top:2px solid var(--o);padding-top:16px}
.vals h3{font-family:R,serif;font-weight:400;font-size:34px;margin:0}
@media (max-width:900px){.grid6{grid-template-columns:repeat(2,minmax(0,1fr))}.split,.ing{grid-template-columns:minmax(0,1fr)}.vals{grid-template-columns:minmax(0,1fr)}.src-list{columns:1}}
@media (max-width:560px){.grid6{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin-inline:-20px;padding:0 20px 10px;scrollbar-width:none}
 .grid6 .cover{flex:0 0 80%;scroll-snap-align:center}.q form{flex-direction:column}
 .ing article{grid-template-columns:minmax(0,120px) minmax(0,1fr);gap:16px}.ing h3{font-size:32px}.soon{padding:28px 20px}}
.js .rv{opacity:0;transform:translateY(18px);transition:opacity .33s ease-out,transform .33s ease-out}
.js .rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.js .rv{opacity:1;transform:none;transition:none}}
'''
JS = '''<script>document.documentElement.classList.add('js');
(function(){var els=document.querySelectorAll('.rv');if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
els.forEach(function(e){io.observe(e)})})();</script>'''

def cover(k,w,img,lab):
    s,bg,fg,href = SER[k]
    return f'<a class="cover rv" href="{href}" style="background:var({bg});color:var({fg})"><div class="top"><span>{s}</span><span class="cap" style="background:var(--w);color:var(--o)">{lab}</span></div><img src="{A}{img}" alt=""><p class="w">{w}</p></a>'
def legend():
    return '<div class="legend">'+''.join(f'<a href="{h}" style="background:var({bg});color:var({fg})">{s}</a>' for s,bg,fg,h in SER.values())+'</div>'
def build(cur, main):
    h = page_raw('', CSS, f'<header>{navc(cur)}</header>', main)
    h = finish(h).replace('</body>', JS+'</body>')
    return h
def soon_form(id_):
    return f'<form onsubmit="event.preventDefault()" style="display:flex;gap:10px;max-width:520px;margin:22px auto 0;flex-wrap:wrap;justify-content:center"><label class="sr" for="{id_}">بريدك</label><input id="{id_}" type="email" placeholder="بريدك الإلكتروني" style="flex:1;min-width:220px;min-height:48px;border-radius:999px;border:1.5px solid var(--o);background:var(--w);padding:0 18px;font:inherit;color:var(--o)"><button class="btn" type="submit">بلّغني</button></form>'

# ---------- home ----------
def home():
    e = ENTRY
    tracks = '، '.join(t for _,t,_ in TRACKS)
    main = f'''
<section class="hero"><div class="wrap"><span class="cap" style="background:var(--d)"><span class="dia" style="color:var(--p)"></span>كلمة من لسان معتسال</span>
<p class="w">{e["w"]}</p><p class="pos">{e["pos"]}</p><p class="def">{e["def"]}</p><p class="src">{e["src"]}</p>
<h1>خلف كل عطر حكاية، وفي نوتات نلتقي بأصحابها.</h1>
<p style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap;justify-content:center"><a class="btn" href="#series">تصفّح السلاسل</a><a class="btn ghost" href="c-lisan.html">لسان معتسال</a></p></div></section>
<section class="sec" id="series" style="padding-top:10px"><div class="wrap"><span class="cap" style="background:var(--d)">السلاسل</span><h2 class="h2" style="margin-top:14px">كلمة، وصورة، ورقم حلقة</h2><p class="lead">{tracks}، ومعها سلسلة «الأنف والعطر». كل سلسلة لها لونها.</p>{legend()}
<div class="grid6">{''.join(cover(*c) for c in COVERS)}</div></div></section>
<div id="ingredients">{index_html()}</div>
<section class="sec" id="lisan" style="background:var(--d)"><div class="wrap split"><div class="rv"><span class="cap" style="background:var(--o);color:var(--w)">منتجنا الأول · قريبًا</span><div style="margin-top:26px">{LISAN_DICT.replace("مدخل من المعجم · مثال توضيحي","نوتات · المنتج الأول")}</div>{stats_html()}<p style="margin-top:30px"><a class="btn" href="c-lisan.html">صفحة المشروع</a></p></div><img class="rv" src="{A}nafud.jpg" alt="كثبان النفود وقت الغروب" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec q"><div class="wrap"><span class="cap" style="background:var(--w)">السؤال الكبير</span><h2 style="margin-top:20px">وش أول ذكرى عطرية في طفولتك؟</h2><form onsubmit="event.preventDefault()"><label class="sr" for="ans">جوابك</label><input id="ans" placeholder="اكتب ذكرتك بكلمتين"><button class="btn" type="submit">شاركها</button></form></div></section>
<section class="sec" id="about"><div class="wrap" style="max-width:900px"><span class="cap" style="background:var(--d)">عن نوتات</span><h2 class="h2" style="margin-top:14px">منصة تجمع العطر وأهله وحكايته</h2><p class="lead">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس.</p><p><a class="btn ghost" href="c-about.html">اعرف أكثر</a></p></div></section>'''
    return build('', main)

def phead(k, word, lead):
    s,bg,fg,_ = SER[k] if k else ("نوتات","--d","--o","")
    return f'<section class="phead"><div class="wrap"><span class="cap" style="background:var({bg});color:var({fg})">{s}</span><p class="w">{word}</p><p class="lead">{lead}</p></div></section>'

def ingredients():
    arts = ''.join(f'''<article class="rv"><img src="{A}{img}" alt="{n}"><div><span class="cap" style="background:var(--o);color:var(--w)">مكوّن {i+1:02d}</span><h3 style="margin-top:10px">{n}</h3><p class="lat">{lat}</p>
<dl><dt>الجزء المستخدم</dt><dd>{part}</dd><dt>الموطن</dt><dd>{org}</dd></dl><p style="margin:10px 0 0">{d}</p></div></article>''' for i,(n,lat,img,part,org,d) in enumerate(ING))
    src = ''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in SOURCES)
    main = phead("ing","المكوّنات","ثمانية مكوّنات نبدأ منها. لكل مكوّن اسمه العلمي والجزء اللي يُستخدم منه، والقائمة تكبر مع كل حلقة.") + f'''
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="ing">{arts}</div>
<div style="margin-top:70px"><h2 style="font-weight:700;font-size:20px;margin:0">المراجع العلمية</h2><ol class="src-list">{src}</ol>
<p style="font-size:15px;color:var(--m)">الصور مولّدة بالذكاء الاصطناعي ومراجَعة على وصف هذه المراجع. الأفلام والصور الحقيقية للمكوّنات قريبًا.</p></div></div></section>'''
    return build('c-ingredients.html', main)

def lisan():
    e = ENTRY
    sh = ''.join(f'<li><q>{t}</q><small>{s}</small></li>' for t,s in e["sh"])
    main = phead("lisan","لسان معتسال","الدليل التوليدي لألفاظ اللهجة النجدية المحكية: يحفظ الكلمة النجدية مثل ما نطقها أهلها، ويعلّم الآلة كيف تفهمها. كل لفظ معه شاهده ومصدره.") + f'''
<section class="sec" style="padding-top:10px"><div class="wrap split"><div class="rv"><span class="cap" style="background:var(--p)">مدخل من المدوّنة</span>
<div class="dict" style="margin-top:22px"><div class="w">{e["w"]}</div><p class="pos" style="margin:0">{e["pos"]}</p><p class="lead" style="margin:10px 0 0">{e["def"]}<br><small style="color:var(--m);font-size:15px">{e["src"]}</small></p></div>
<h2 style="font-weight:700;font-size:20px;margin:34px 0 0">الشواهد</h2><ul class="sh">{sh}</ul>
<p style="font-size:15px;color:var(--m);margin-top:22px">النصوص منقولة حرفيًا كما طُبعت في مصادرها.</p></div>
<img class="rv" src="{A}najd_door.jpg" alt="باب نجدي خشبي في جدار طين" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><span class="cap" style="background:var(--w)">المسار</span><h2 class="h2" style="margin-top:14px">من المصدر إلى الأداة</h2>{stats_html()}<p style="font-size:15px;color:var(--m);margin-top:20px">الأرقام المسبوقة بـ«نحو» تقديرية.</p>
<div class="soon" style="margin-top:40px;background:var(--w)"><p class="r" style="font-size:34px;margin:0">كن أول من يجرّب لسان معتسال</p>{soon_form("ml")}</div></div></section>'''
    return build('c-lisan.html', main)

def soon_page(k, word, lead, img, alt, cur, fid):
    main = phead(k, word, lead) + f'''
<section class="sec" style="padding-top:10px"><div class="wrap split"><img class="rv" src="{A}{img}" alt="{alt}" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%">
<div class="soon rv"><span class="cap" style="background:var(--w)">قريبًا</span><p class="r" style="font-size:40px;margin:16px 0 0">أول الحلقات في الطريق</p><p>سجّل بريدك ونبلّغك لا نزلت.</p>{soon_form(fid)}</div></div></section>'''
    return build(cur, main)

def about():
    tr = ''.join(f'<div><span class="cap" style="background:var(--d)">{n}</span><h3 style="margin-top:10px">{t}</h3><p>{d}</p></div>' for n,t,d in TRACKS)
    vals = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t,d in VALUES)
    main = phead(None,"عن نوتات","منصة عطرية سعودية تجمع العطر وأهله وحكايته.") + f'''
<section class="sec" style="padding-top:10px"><div class="wrap split"><div class="rv"><p class="lead">نوتات منصة عطرية سعودية تجمع أربعة مسارات تحت هوية وحدة، ومعها سلسلة «الأنف والعطر». ومن الثقافة اللي تحيط بالعطر، تبني نوتات منتجات معرفية تحفظ الذاكرة وتخدم الناس، أولها لسان معتسال.</p></div>
<img class="rv" src="{A}hands_vial.jpg" alt="يدان تمسكان قارورة دهن" style="border-radius:28px;aspect-ratio:4/5;object-fit:cover;width:100%"></div></section>
<section class="sec" style="background:var(--d)"><div class="wrap"><h2 class="h2">المسارات</h2><div class="vals">{tr}</div></div></section>
<section class="sec"><div class="wrap"><h2 class="h2">قيمنا</h2><div class="vals">{vals}</div></div></section>'''
    return build('c-about.html', main)

pages = {"c.html":home(),"c-ingredients.html":ingredients(),"c-lisan.html":lisan(),
         "c-films.html":soon_page("film","أفلام","أفلام وثائقية عن المكوّنات وأرضها، والناس اللي يزرعونها ويقطفونها.","distill.jpg","قدور تقطير الورد النحاسية في معمل تقليدي","c-films.html","mf"),
         "c-podcast.html":soon_page("pod","بودكاست","حوارات مع صنّاع العطر عن الصنعة والذاكرة.","mabkhara.jpg","مبخرة خشبية فيها جمر وعود","c-podcast.html","mp"),
         "c-about.html":about()}
for n,h in pages.items(): (OUT/n).write_text(h, encoding='utf-8')
print('built', len(pages))
