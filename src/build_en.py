"""Build the English mirror into /home/claude/site2/en/ from data_en + a UI dictionary.
Fails loudly (lists strings) if any Arabic text is left outside the logo."""
import os, re, glob, subprocess, sys, json
SITE='/home/claude/site2'; RAW=SITE+'/en_raw'; OUT=SITE+'/en'
os.makedirs(RAW,exist_ok=True); os.makedirs(OUT,exist_ok=True)
env=dict(os.environ,NOTAT_DATA=SITE+'/data_en',NOTAT_OUT=RAW)
subprocess.run(['python3',SITE+'/build_site2.py'],env=env,check=True,capture_output=True)
T=json.load(open(SITE+'/en_dict.json',encoding='utf-8'))
MON={'يناير':'January','فبراير':'February','مارس':'March','أبريل':'April','مايو':'May','يونيو':'June','يوليو':'July','أغسطس':'August','سبتمبر':'September','أكتوبر':'October','نوفمبر':'November','ديسمبر':'December'}
EN_CSS='''<style>
html[lang=en] body{direction:ltr}
html[lang=en] .r,html[lang=en] .h2,html[lang=en] .hero .w,html[lang=en] .phead .w,html[lang=en] .cover .w,html[lang=en] .day,html[lang=en] .art h1,html[lang=en] .art .pull,html[lang=en] .q h2,html[lang=en] .ing h3,html[lang=en] .vals h3,html[lang=en] .feat h2,html[lang=en] .feat h3,html[lang=en] .mcard h3,html[lang=en] .dict .w,html[lang=en] .hero h1,html[lang=en] .hero .def,html[lang=en] .art h2,html[lang=en] .sh q,html[lang=en] footer .r{font-family:var(--font-latin)!important;font-style:italic;font-weight:600;letter-spacing:-.01em}
html[lang=en] .hero .w{font-size:clamp(72px,11vw,150px)}
html[lang=en] .phead .w{font-size:clamp(56px,8vw,112px)}
html[lang=en] .lat{direction:ltr;text-align:left!important}
html[lang=en] .ephook{font-family:var(--font-latin)!important;font-style:italic;font-weight:600}
html[lang=en] .hero .ar{font-family:var(--font-display);font-style:normal;font-size:clamp(40px,6vw,72px);margin:0}
</style>'''
def tr(h):
    h=h.replace('company/نوتات-notat','company/%D9%86%D9%88%D8%AA%D8%A7%D8%AA-notat')  # the dictionary must not turn the LinkedIn address into Notat-notat
    for a in sorted([k for k in T if k!="__keep__"],key=len,reverse=True):
        h=h.replace(a,T[a])
    for a,b in MON.items(): h=h.replace(a,b)
    return h
left={}
KEEPN={'lexicon','lexicon-draft','index','films','podcast','community','news','ingredients','bulletin','moments','about','lisan','lodore'}
for f in glob.glob(RAW+'/*.html'):
    if os.path.basename(f)[:-5] not in KEEPN and not os.path.basename(f).startswith('moment-'): continue
    n=os.path.basename(f); h=open(f,encoding='utf-8').read()
    h=h.replace('<html lang="ar" dir="rtl">','<html lang="en" dir="ltr">')
    h=tr(h)
    h=h.replace('</head>',EN_CSS+'</head>',1)
    h=re.sub(r'(src|href)="assets/',r'\1="../assets/',h)
    h=h.replace('url(./assets/','url(../assets/')
    # find leftovers (exclude svg logo and the Arabic word kept on purpose)
    chk=re.sub(r'<svg.*?</svg>','',h,flags=re.S); chk=re.sub(r'<(style|script)[^>]*>.*?</\1>','',chk,flags=re.S)
    chk=re.sub(r'<[^>]*class="ar"[^>]*>.*?</[^>]+>','',chk,flags=re.S)
    segs=set(re.findall(r'>([^<>]*[؀-ۿ][^<>]*)<',chk))|set(re.findall(r'="([^"]*[؀-ۿ][^"]*)"',chk))
    segs={s for s in segs if s.strip() and s.strip() not in KEEP} if (KEEP:=set(T.get('__keep__',[]))) else {s for s in segs if s.strip()}
    if segs: left[n]=sorted(segs)
    open(OUT+'/'+n,'w',encoding='utf-8').write(h)
if left:
    allv=sorted({s for v in left.values() for s in v}); print('UNTRANSLATED',len(allv)); print('\n'.join(allv[:200])); sys.exit(1)
print('english built',len(glob.glob(OUT+'/*.html')))
