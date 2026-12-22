"""Editorial policy page (Arabic + English), built on the About shell, linked from About. Run after lex_pages.py, before seo.py: python3 src/editorial.py <repo>
Text approved by Sultan 19 Dec 2026. Add a line to the corrections log (both languages) for every factual correction or withdrawal."""
import re,sys,os
R=sys.argv[1]
css=re.search(r"CSS='''(.*?)'''",open(os.path.dirname(os.path.abspath(__file__))+'/lex_pages.py',encoding='utf8').read(),re.S)[1]
css=css.replace('</style>','.todo{background:var(--p);border-radius:6px;padding:1px 8px;font-weight:700}.lpb ul.pl{margin:0 0 16px;padding-inline-start:22px;max-width:68ch}.lpb ul.pl li{font-size:18px;line-height:1.75;margin:0 0 8px}.toc{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:26px 0 0}.toc a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1.5px solid var(--o);border-radius:999px;text-decoration:none;color:inherit;font-weight:700;font-size:15px}.lpb section{scroll-margin-top:96px}.lpb section+section{margin-top:56px}.lpb section h2:first-child{margin-top:0}.todo{-webkit-box-decoration-break:clone;box-decoration-break:clone}.log{list-style:none;margin:0;padding:0}.log li{border-top:1px solid var(--b);padding:14px 0;font-size:18px;line-height:1.75}.log time{display:block;font-weight:700}</style>')
S=[
('who','من المسؤول','المسؤولية',[
 'نوتات منصة ثقافية سعودية، ما تهدف للربح، وتهتم بثقافة العطور والعود. أسسها سلطان الشعيبي، وهو المسؤول عن كل ما يُنشر فيها.','فريق التحرير هو فريق نوتات وفريق أبحاث نوتات.',
 'الأخبار والمعجم والنشرة تنزل باسم «نوتات» بدون اسم كاتب. وإذا كان للمادة كاتب أو ضيف، نذكر اسمه فيها.']),
('money','من يموّل نوتات','التمويل',[
 'ترعى نوتات شركة لودوريه، وهي وجهة لعطور النيش. ويظهر اسمها راعيًا في أسفل كل صفحة، ولها <a href="lodore/">صفحة تعريف في الموقع</a>.',
 'دور لودوريه رعاية فقط، وما لها علاقة بالمحتوى. ولازم تعرف أن سلطان الشعيبي هو مؤسس نوتات ومؤسس لودوريه.',
 'إذا كانت لودوريه موضوعًا لخبر أو مقال، نذكر داخله أنها راعية نوتات وأن المؤسس واحد.','وممكن تمر في أخبارنا علامات موجودة عند لودوريه. وجودها هناك ما هو سبب لاختيار الخبر.',
 'ما ناخذ مقابلًا على نشر خبر أو إخفائه. وأي مادة مدفوعة نكتب في أولها «محتوى إعلاني».']),
('news','كيف نختار الأخبار','الأخبار',[
 'نتابع مصادر قطاع العطور والعود والتجميل والأزياء كل يوم، ونختار بأربعة أسئلة:',
 ['هل يهم القارئ في السعودية والخليج؟','هل له أثر فعلي في القطاع؟','هل هو جديد؟','هل يضيف معرفة أكثر من الترويج لمنتج؟'],
 'نذكر مصدر كل خبر في نصه أو تحته. وإذا كان المصدر بيانًا من الشركة نفسها، نذكر ذلك في نص الخبر أو تحته. وصور الشركات نذكر مصدرها.','الخبر ينقل ما حصل بدون رأي. وتعليق سلطان الشعيبي على الأخبار ينشره في حساباته الشخصية باسمه.','النشرة الاقتصادية للمعرفة، وليست نصيحة استثمارية.']),
('facts','كيف نتحقق','التحقق',[
 'نبحث عن المصدر الأصلي أولًا: الدراسة، أو الجهة الرسمية، أو الشركة. وإذا ما وصلنا له، نعتمد على وسيلة إعلامية معروفة ونذكر اسمها.',
 ['كل فقرة في صفحات المعجم الكاملة لها رقم مصدر يفتح لك المرجع.','إذا اختلفت المصادر الموثوقة في رقم، نذكر الاختلاف أو نترك الرقم.','الحكايات المتوارثة نكتبها بصيغة «يُقال»، وما نقدّمها كحقيقة.','ما ننشر نصائح علاجية.']]),
('ai','كيف نستخدم الذكاء الاصطناعي','الذكاء الاصطناعي',[
 'نستخدم أدوات الذكاء الاصطناعي في رصد الأخبار، والبحث، وكتابة المسودات ومراجعتها، والترجمة إلى الإنجليزية والفرنسية والإسبانية، وإعداد بعض الصور التوضيحية.',
 'يعتمد سلطان الشعيبي أخبار اليوم وصفحات المعجم الكاملة قبل نشرها، وبعدها ينقل الموقع الأخبار من حسابات نوتات آليًا كل ليلة. أما مقالات «لحظات مفصلية» فتنزل آليًا بعد مراجعة بأدوات الذكاء الاصطناعي، بدون مراجعة بشرية لكل مقال.','المسؤولية على نوتات في كل الأحوال، ونصحح الخطأ بنفس الطريقة أيًا كان سببه.',
 'ممنوع عندنا نستخدم هذي الأدوات في اختلاق تصريح أو مصدر أو شخص. وإذا اكتشفنا شيئًا من هذا، نسحب المادة ونكتب السبب.']),
('privacy','خصوصيتك','الخصوصية',[
 'إذا اشتركت في القائمة البريدية، نحفظ بريدك ولغة الصفحة والصفحة اللي اشتركت منها، في حساب نوتات عند Google. نستخدم البريد لإرسال جديد نوتات فقط، وما نبيعه ولا نعطيه لأحد.',
 'وإذا شاركت ذكرى عطرية، نحفظ النص بدون اسم ولا بريد، وممكن ننشره في محتوى نوتات.',
 'تبي نحذف بريدك أو مشاركتك؟ أرسل إلى <a href="mailto:s@notat.sa">s@notat.sa</a> ونحذفها.']),
('fix','كيف نصحّح أخطاءنا','التصحيح',[
 'إذا لقيت خطأ، أرسل رابط الصفحة والمعلومة الصحيحة ومصدرها إلى <a href="mailto:s@notat.sa">s@notat.sa</a>. نراجع البريد كل يوم، ونهدف نرد عليك خلال ثلاثة أيام عمل.',
 ['الخطأ الإملائي نصححه مباشرة.','الخطأ في المعلومة نصححه، ونسجّل وش تغيّر ومتى في السجل تحت.','إذا سحبنا مادة بسبب خطأ فيها، نكتب السبب في السجل.'],
 '@LOG']),
]
EN=[
('who','Who is responsible','Responsibility',['Notat is a Saudi cultural platform about fragrance and oud. It does not operate for profit. It was founded by Sultan Alsheaibi, who is responsible for everything it publishes.','The editorial team is the Notat team and the Notat Research team.','News, the lexicon and the bulletin run under the name Notat, without a byline. Where a piece has a named author or guest, we name them in it.']),
('money','Who funds Notat','Funding',['Notat is sponsored by L’Odore, a destination for niche perfumes. Its name appears as sponsor at the foot of every page, and it has <a href="lodore.html">its own page on this site</a>.','L’Odore’s role is sponsorship only; it has no part in the content. You should also know that Sultan Alsheaibi founded both Notat and L’Odore.','When L’Odore is the subject of a story, we say in it that L’Odore sponsors Notat and that the two share a founder.','Brands carried by L’Odore may appear in our news. Being carried there is not a reason for choosing a story.','We take no payment to publish a story or to withhold one. Any paid piece opens with the words “Sponsored content”.']),
('news','How we choose news','News',['We follow fragrance, oud, beauty and fashion sources every day and choose stories with four questions:',['Does it matter to readers in Saudi Arabia and the Gulf?','Does it have a real effect on the sector?','Is it new?','Does it add knowledge more than it promotes a product?'],'We name the source of every story in its text or beneath it. When the source is the company itself, we say so. Company photographs carry a credit.','News reports what happened, without opinion. Sultan Alsheaibi publishes his commentary on the news on his personal accounts, under his own name.','The economic bulletin is for information and is not investment advice.']),
('facts','How we check facts','Checking',['We look for the original source first: the study, the official body or the company. If we cannot reach it, we rely on a recognised news outlet and name it.',['Every paragraph in our full lexicon pages carries a source number that opens the reference.','When reliable sources disagree on a figure, we say so or leave the figure out.','Traditional stories are told as stories, not presented as fact.','We do not publish treatment advice.']]),
('ai','How we use AI','AI',['We use AI tools to monitor news, research, draft and review text, translate into English, French and Spanish, and prepare some illustrative images.','Sultan Alsheaibi approves each day’s news and the full lexicon pages before they are published; the site then copies the news from Notat’s accounts automatically every night. “Defining Moments” articles are published automatically after review by AI tools, without human review of each article.','Notat is responsible in every case, and we correct an error the same way whatever caused it.','Using these tools to invent a quote, a source or a person is forbidden. If we find that this has happened, we withdraw the piece and state the reason.']),
('privacy','Your privacy','Privacy',[
 'If you join the mailing list, we keep your email, the page language and the page you joined from, in Notat’s Google account. We use the email only to send you Notat’s news. We do not sell it or give it to anyone.',
 'If you share a scent memory, we keep the text without a name or email, and may publish it in Notat’s content.',
 'To have your email or memory deleted, write to <a href="mailto:s@notat.sa">s@notat.sa</a> and we will delete it.']),
('fix','How we correct errors','Corrections',['If you find an error, send the page link, the correct information and its source to <a href="mailto:s@notat.sa">s@notat.sa</a>. We check this inbox daily and aim to reply within three working days.',['Spelling mistakes are fixed straight away.','Factual errors are fixed, and the log below records what changed and when.','If we withdraw a piece because of an error, the log states why.'],'@LOG']),
]
def body(b):
    if b=='@LOG' and not AR: return '<h3>Corrections log</h3><ol class="log"><li><time datetime="2026-12-19">19 December 2026</time>Notat lexicon, “Oud”: we corrected the authors of the agarwood trade study to Lai et al., and removed the reference price because it came from a single site that does not specify the product type.</li></ol>'
    if b=='@LOG': return '<h3>سجل التصحيحات</h3><ol class="log"><li><time datetime="2026-12-19">19 ديسمبر 2026</time>معجم نوتات، «العود»: صححنا اسم الباحثين في دراسة تجارة العود إلى Lai وزملائه، وحذفنا السعر المرجعي لأن مصدره موقع واحد ما يحدد نوع المنتج.</li></ol>'
    if isinstance(b,list): return '<ul class="pl">'+''.join(f'<li>{x}</li>' for x in b)+'</ul>'
    return f'<p>{b}</p>'
SA=S
for AR in (True,False):
    S=SA if AR else EN; L=lambda a,b:a if AR else b; b='' if AR else 'en/'
    m=f'<main>{css}<section class="phead"><div class="wrap"><p class="crumb"><a href="about.html">{L('عن نوتات','About Notat')}</a></p><div class="lp" style="display:block"><h1>{L('سياسة التحرير','Editorial policy')}</h1><p class="def" style="margin-top:20px">{L('هنا تعرف من المسؤول عن محتوى نوتات، ومن يموّله، وكيف نختار ونتحقق، وكيف تبلغنا عن خطأ.','Who is responsible for Notat’s content, who funds it, how we choose and check it, and how to tell us about an error.')}</p><ul class="toc">'+''.join(f'<li><a href="#{i}">{n}</a></li>' for i,_,n,_ in S)+'</ul></div></div></section><section class="sec" style="padding-top:20px"><div class="wrap"><div class="lpb">'+''.join(f'<section id="{i}"><h2{" style=margin-top:0" if k==0 else ""}>{t}</h2>'+''.join(map(body,b))+'</section>' for k,(i,t,n,b) in enumerate(S))+L('<p style="margin-top:48px">آخر تحديث: <time datetime="2026-12-19">19 ديسمبر 2026</time>. نراجع هذي الصفحة كل ستة أشهر، والمراجعة الجاية في يونيو 2027.</p>','<p style="margin-top:48px">Last updated: <time datetime="2026-12-19">19 December 2026</time>. We review this page every six months; the next review is in June 2027.</p>')+'</div></div></section></main>'
    A=open(f'{R}/{b}about.html',encoding='utf8').read()
    A=re.sub(r'<!--ed-->.*?<!--/ed-->','',A,flags=re.S)
    h=re.sub(r'<!--seo-->.*?<!--/seo-->','',A,flags=re.S); h=h[:h.index('<main>')]+m+h[h.index('</main>')+7:]
    h=h.replace('https://notat.sa/about.html','https://notat.sa/editorial.html').replace('https://notat.sa/en/about.html','https://notat.sa/en/editorial.html').replace("T='/en/about.html'","T='/en/editorial.html'").replace("T='/about.html'","T='/editorial.html'")
    h=re.sub(r'(<a class="lang" href=")[^"]+',r'\1'+L('en/editorial.html','../editorial.html'),h); h=re.sub(r' aria-current="?page"?','',h)
    open(f'{R}/{b}editorial.html','w',encoding='utf8').write(h)
    link='<!--ed--><section class="sec" style="padding-top:0"><div class="wrap"><h2 class="h2">'+L('سياسة التحرير','Editorial policy')+'</h2><p class="lead">'+L('من المسؤول عن محتوى نوتات، ومن يموّله، وكيف نتحقق ونصحّح.','Who is responsible for Notat’s content, who funds it, and how we check and correct it.')+'</p><p><a class="btn" href="editorial.html">'+L('اقرأ سياسة التحرير','Read the editorial policy')+'</a></p></div></section><!--/ed-->'
    open(f'{R}/{b}about.html','w',encoding='utf8').write(A.replace('</main>',link+'</main>',1))
p=R+'/llms.txt'
if os.path.exists(p):
    t=open(p,encoding='utf8').read(); ln='- [سياسة التحرير](https://notat.sa/editorial.html): Editorial policy, funding, AI use and corrections'
    if ln not in t: open(p,'w',encoding='utf8').write(t.replace('\n- [English]','\n'+ln+'\n- [English]',1))
print('editorial ok')
