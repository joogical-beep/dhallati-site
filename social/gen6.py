import base64
from playwright.sync_api import sync_playwright
F='node_modules/@fontsource/'
def b64(p): return base64.b64encode(open(F+p,'rb').read()).decode()
fonts=f"""@font-face{{font-family:T;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-500-normal.woff2')})}}
@font-face{{font-family:T;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-800-normal.woff2')})}}
@font-face{{font-family:L;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-latin-800-normal.woff2')})}}
@font-face{{font-family:K;font-weight:700;src:url(data:font/woff2;base64,{b64('reem-kufi/files/reem-kufi-arabic-700-normal.woff2')})}}"""
INK='#1D2B53'; PAPER='#EEF2F7'; SAF='#F2A541'; DEEP='#10182F'
P=[
 dict(n=36,lay='d',tag='للمطارات والمحطات',h='المسافر طار…<br>وغرضه بقي في الصالة.',b='سجّلوه في ضالّتي بصورة،<br>وصاحبه يبحث عنه من أي مدينة.'),
 dict(n=37,lay='e',tag='للمحاكم ومراكز الخدمة',h='قاعة الانتظار تفضى،<br>والمفقودات تبقى.',b='كل غرض يتسجّل بصورة،<br>وصاحبه يلقاه من جواله ويستلمه بأمان.'),
 dict(n=38,lay='f',tag='للمطاعم والكافيهات',h='«نسيت جوالها<br>على الطاولة وطلعت»',b='الكاشير يسجّله في ثواني،<br>وهي تلقاه من البيت.'),
 dict(n=39,lay='d',tag='ابدأ اليوم',h='منشأتك جاهزة<br>بثلاث خطوات',steps=['سجّل منشأتك من <span style="font-family:L;direction:ltr">dhallati.com</span>','صوّر أول غرض موجود','يوصل لصاحبه من جواله']),
 dict(n=40,lay='e',tag='للجامعات',h='الطالب ما عنده وقت<br>يدوّر مكتب المفقودات.',b='يبحث من جواله بين المحاضرات،<br>ويستلم بعد سؤال تحقق.'),
 dict(n=41,lay='f',tag='للفنادق',h='«الضيف رجع بلده…<br>وساعته عندكم»',b='يبحث عنها من أي مكان،<br>والتطبيق بـ14 لغة.'),
 dict(n=42,lay='d',tag='للأمانات والبلديات',h='مكتب المفقودات عندكم…<br>هل يعرف عنه أحد؟',b='ضالّتي يخلّي الموجودات قابلة للبحث من الجوال.<br>للجهات الحكومية 999 ريال شهريًا،<br>وأول شهر مجاني.'),
]
CSS=fonts+f"""*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1080px;font-family:T;direction:rtl;overflow:hidden}}
.s{{position:relative;overflow:hidden;width:1080px;height:1080px;display:flex;flex-direction:column;padding:100px 96px}}
.tag{{font-weight:800;font-size:36px;letter-spacing:0;align-self:flex-start;padding:8px 0;border-bottom:6px solid {SAF}}}
h1{{font-family:K;font-weight:700;line-height:1.3;margin-top:60px}}
p{{font-size:40px;line-height:1.6;margin-top:44px}}
.ft{{position:relative;z-index:2;margin-top:auto;display:flex;justify-content:space-between;align-items:center}}
.brand{{font-family:K;font-size:50px}} .url{{font-family:L,T;font-weight:800;font-size:38px;direction:ltr}}
ol{{list-style:none;margin-top:56px;display:flex;flex-direction:column;gap:30px}}
li{{font-size:42px;display:flex;gap:28px;align-items:center}} li b{{font-family:L,K;font-size:44px;color:{SAF};width:56px}}
"""
def html(p):
    if p['lay']=='d':
        st=f"background:{PAPER};color:{INK};border-right:34px solid {INK}"; acc=INK
        deco=f'<div style="position:absolute;left:96px;top:100px;width:120px;height:120px;background:{SAF};border-radius:0 0 0 120px"></div>'
        body=f'<h1 style="font-size:86px">{p["h"]}</h1>'+(f'<ol>'+''.join(f'<li><b>{i+1}</b><span>{t}</span></li>' for i,t in enumerate(p["steps"]))+'</ol>' if 'steps' in p else f'<p>{p["b"]}</p>')
    elif p['lay']=='e':
        st=f"background:linear-gradient(180deg,{INK} 0 58%,{PAPER} 58% 100%);color:#fff"; acc=INK
        deco=''
        body=f'<h1 style="font-size:84px;color:#fff">{p["h"]}</h1><p style="color:{DEEP};position:absolute;top:690px;right:96px">{p["b"]}</p>'
    else:
        st=f"background:{DEEP};color:{PAPER}"; acc=SAF
        deco=f'<div style="position:absolute;left:70px;bottom:150px;font-family:K;font-size:360px;line-height:1;color:{SAF};opacity:.15">»</div>'
        body=f'<h1 style="font-size:88px;color:{PAPER}">{p["h"]}</h1><p style="color:{SAF}">{p["b"]}</p>'
    tagc = SAF if p['lay']=='f' else (PAPER if p['lay']=='e' else INK)
    urlc = PAPER if p['lay']=='f' else INK
    return f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=s style="{st}">{deco}<span class=tag style="color:{tagc}">{p["tag"]}</span>{body}<div class=ft><span class=brand style="color:{acc}">ضالّتي للمفقودات</span><span class=url style="color:{urlc}">dhallati.com</span></div></div></body></html>'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1080})
    for p in P:
        pg.set_content(html(p)); pg.wait_for_timeout(300); pg.screenshot(path=f"post{p['n']}.jpg",type='jpeg',quality=92)
    b.close()
from PIL import Image
ims=[Image.open(f'post{n}.jpg').resize((360,360)) for n in range(36,43)]
c=Image.new('RGB',(1440,720),'white')
for i,im in enumerate(ims): c.paste(im,((i%4)*360,(i//4)*360))
c.save('sheet6.jpg'); print('ok')
