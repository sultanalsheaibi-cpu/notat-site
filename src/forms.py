"""Working forms on every page: posts to the private Google Form in Sultan's account (ids in data/forms.json; a form kind missing there is left untouched).
Run after every page is built, before seo.py: python3 src/forms.py <repo>"""
import re,os,sys,json,glob
R=sys.argv[1]; J=lambda p: json.load(open(f'{R}/{p}',encoding='utf8')); rd=lambda p: open(f'{R}/{p}',encoding='utf8').read()
def wr(p,s): open(f'{R}/{p}','w',encoding='utf8').write(s)
# ---- forms: every email form posts to the private Google Form in Sultan's account; the memory question to its own form
F=J('data/forms.json')
def forms(path):
    h=rd(path); ar='lang="ar"' in h[:400]; L=lambda a,b:a if ar else b
    h=re.sub(r'<!--nl-->.*?<!--/nl-->','',h,flags=re.S); k=[0]
    def sub(m):
        tag,body=m[1],m[2]; em='type="email"' in body; k[0]+=1
        kind='mail' if em else 'ans'
        if not F.get(kind): return m[0]
        tag=re.sub(r' onsubmit="[^"]*"| data-nl="[^"]*"| novalidate| method="[^"]*"| action="[^"]*"| target="[^"]*"','',tag); body=re.sub(r' name="(email|answer|entry\.\d+)"| required| maxlength="\d+"| autocomplete="email"','',body)
        body=re.sub(r'<input id="(\w+)"',(r'<input id="\1" name="'+F['mail']['f']+r'" required autocomplete="email" maxlength="254"' if em else r'<input id="\1" name="'+F.get('ans',{}).get('f','')+r'" required maxlength="300"'),body,count=1)
        if 'flex-wrap' not in tag: tag=tag.replace('display:flex','display:flex;flex-wrap:wrap')
        body=body.replace('style="flex:1;min-height','style="flex:1 1 180px;min-width:0;min-height')
        if not em: body=re.sub(r'<button class="btn"(?: style="[^"]*")?','<button class="btn" style="justify-content:center;border:0"',body)
        hp='<!--nl--><input name="site" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;width:1px;height:1px;opacity:0;pointer-events:none"><!--/nl-->'
        n=(L('نرسل لك جديد نوتات من حلقات وأفلام ولقاءات ونشرة. بريدك محفوظ في حساب نوتات عند Google، ونستخدمه لهذا الغرض فقط. تقدر تلغي اشتراكك أي وقت برسالة إلى ','We send you new episodes, films, gatherings and the bulletin. Your email is kept in Notat’s Google account and used only for this. Unsubscribe any time by writing to ')+'<a href="mailto:s@notat.sa" style="color:inherit">s@notat.sa</a>.') if em else L('ممكن ننشر ذكرتك في محتوى نوتات بدون اسمك، فلا تكتب فيها أسماء أو أرقام.','We may publish your memory in Notat’s content without your name, so please leave out names and numbers.')
        return f'<form{tag} data-nl="{kind}" method="post" action="https://docs.google.com/forms/d/e/{F[kind]["id"]}/formResponse" target="_blank" novalidate>{body}{hp}</form><!--nl--><p style="font-size:14px;line-height:1.7;margin:10px 0 0">{n}</p><p role="status" data-nls style="font-weight:700;margin:6px 0 0;min-height:1.6em"></p><!--/nl-->'
    h=re.sub(r'<form([^>]*(?:onsubmit="event\.preventDefault\(\)"|data-nl=)[^>]*)>(.*?)</form>',sub,h,flags=re.S)
    if k[0]:
        T=dict(bad=L('تأكد من كتابة البريد بشكل صحيح.','Please check the email address.'),empty=L('اكتب ذكرتك أولًا.','Write your memory first.'),wait=L('لحظة…','One moment…'),ok=L('انرسل طلبك، حياك الله في نوتات. إذا ما وصلك جديدنا، راسلنا على s@notat.sa.','Your request was sent. Welcome to Notat. If our news does not reach you, write to s@notat.sa.'),ok2=L('انرسلت ذكرتك، شكرًا لك.','Your memory was sent. Thank you.'),err=L('ما قدرنا نحفظه. جرّب مرة ثانية أو راسلنا على s@notat.sa.','We could not save it. Try again or write to s@notat.sa.'))
        js="<!--nl--><script>(function(){var F=%s,T=%s;document.querySelectorAll('form[data-nl]').forEach(function(f){f.addEventListener('submit',function(v){v.preventDefault();var k=f.dataset.nl,c=F[k],i=f.querySelector('input[id]'),b=f.querySelector('button'),s=f.parentNode.querySelector('[data-nls]'),x=i.value.trim();function say(t){s.textContent=t}if(k==='mail'&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(x)){say(T.bad);i.setAttribute('aria-invalid','true');i.focus();return}if(!x){say(T.empty);i.focus();return}i.removeAttribute('aria-invalid');if(f.querySelector('[name=site]').value)return;var d=new URLSearchParams();d.append(c.f,x);d.append(c.lang,document.documentElement.lang);d.append(c.page,location.pathname);b.disabled=true;say(T.wait);fetch('https://docs.google.com/forms/d/e/'+c.id+'/formResponse',{method:'POST',mode:'no-cors',body:d}).then(function(){say(k==='mail'?T.ok:T.ok2);f.reset();b.disabled=false},function(){say(T.err);b.disabled=false})})})})();</script><!--/nl-->"%(json.dumps(F,ensure_ascii=False),json.dumps(T,ensure_ascii=False))
        h=h.replace('</body>',js+'</body>',1)
    wr(path,h); return k[0]
c=0
for p in glob.glob(R+'/**/*.html',recursive=True):
    q=os.path.relpath(p,R)
    if q.startswith('src/'): continue
    c+=forms(q)
print('forms wired:',c)
