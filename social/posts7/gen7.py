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
 dict(n=43,lay='g',tag='للمستشفيات',h='المريض طلع…<br>ونظارته بقيت في الغرفة.',b='التمريض يسجّلها بصورة،<br>وأهله يلقونها من الجوال.'),
 dict(n=44,lay='h',tag='للمولات',h='٤ طوابق…<br>وين أدوّر محفظتي؟',b='ضالّتي يجمع موجودات المول في مكان واحد،<br>يبحث عنها صاحبها من بيته.'),
 dict(n=45,lay='i',tag='للمدارس',h='«جاكيت ولدي<br>ضاع في المدرسة»',b='المدرسة تسجّل الموجودات بصورة،<br>والأهل يلقونها بدون اتصالات.'),
 dict(n=46,lay='g',tag='للحدائق والفعاليات',h='الفعالية خلصت…<br>والمفاتيح ضاعت بالزحمة.',b='المنظّمون يسجّلونها في ثواني،<br>وصاحبها يستلمها بعد سؤال تحقق.'),
 dict(n=47,lay='h',tag='للأندية الرياضية',h='سمّاعاتك في<br>غرفة التبديل؟',b='النادي يسجّلها بصورة،<br>وتلقاها من جوالك قبل ترجع.'),
 dict(n=48,lay='i',tag='للمترو والنقل',h='«نسيت شنطتي<br>في المقصورة»',b='كل الموجودات قابلة للبحث من الجوال،<br>والتطبيق بـ14 لغة.'),
 dict(n=49,lay='g',tag='للمنشآت',h='أول شهر مجاني.<br>بدون بطاقة.',b='للمنشآت الخاصة 299 ريال شهريًا بعده،<br>والإلغاء متى ما تبي.'),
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
    if p['lay']=='g':
        st=f"background:{PAPER};color:{INK}"; acc=INK
        deco=f'<div style="position:absolute;left:0;right:0;bottom:0;height:22px;background:{SAF}"></div><div style="position:absolute;left:96px;top:96px;width:150px;height:150px;border:18px solid {INK};border-radius:50%"></div>'
        body=f'<h1 style="font-size:84px">{p["h"]}</h1><p style="color:{INK};opacity:.85">{p["b"]}</p>'
        tagc=INK; urlc=INK
    elif p['lay']=='h':
        st=f"background:{SAF};color:{DEEP}"; acc=DEEP
        deco=f'<div style="position:absolute;right:0;top:0;width:340px;height:340px;background:{DEEP};border-radius:0 0 0 340px;opacity:.12"></div>'
        body=f'<h1 style="font-size:92px;color:{DEEP}">{p["h"]}</h1><p style="color:{DEEP}">{p["b"]}</p>'
        tagc=DEEP; urlc=DEEP
    else:
        st=f"background:linear-gradient(90deg,{PAPER} 0 30%,{INK} 30% 100%);color:{PAPER}"; acc=SAF
        deco=f'<div style="position:absolute;left:70px;top:420px;font-family:K;font-size:300px;line-height:1;color:{INK}">«</div>'
        body=f'<h1 style="font-size:82px;color:{PAPER};margin-right:0;margin-left:300px">{p["h"]}</h1><p style="color:{SAF};margin-left:300px">{p["b"]}</p>'
        tagc=SAF; urlc=INK
    return f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=s style="{st}">{deco}<span class=tag style="color:{tagc};border-color:{acc if p["lay"]!="i" else SAF}">{p["tag"]}</span>{body}<div class=ft><span class=brand style="color:{acc}">ضالّتي للمفقودات</span><span class=url style="color:{urlc}">dhallati.com</span></div></div></body></html>'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1080})
    for p in P:
        pg.set_content(html(p)); pg.wait_for_timeout(300); pg.screenshot(path=f"post{p['n']}.jpg",type='jpeg',quality=92)
    b.close()
from PIL import Image
ims=[Image.open(f'post{n}.jpg').resize((360,360)) for n in range(43,50)]
c=Image.new('RGB',(1440,720),'white')
for i,im in enumerate(ims): c.paste(im,((i%4)*360,(i//4)*360))
c.save('sheet7.jpg'); print('ok')
