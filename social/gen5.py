import base64, pathlib
from playwright.sync_api import sync_playwright
F='node_modules/@fontsource/'
def b64(p): return base64.b64encode(open(F+p,'rb').read()).decode()
fonts=f"""@font-face{{font-family:T;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-500-normal.woff2')})}}
@font-face{{font-family:T;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-800-normal.woff2')})}}
@font-face{{font-family:L;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-latin-800-normal.woff2')})}}
@font-face{{font-family:M;font-weight:700;src:url(data:font/woff2;base64,{b64('el-messiri/files/el-messiri-arabic-700-normal.woff2')})}}"""
INK='#0F3D3E'; SAND='#F2E8CF'; MUS='#E9B44C'; DEEP='#082627'
POSTS=[
 dict(n=29,lay='a',tag='للمولات والفنادق',h='درج المفقودات عندكم<br>مو حل.',b='الغرض داخل الدرج ما يشوفه صاحبه.<br>سجّله في ضالّتي بصورة ووصف قصير،<br>وصاحبه يلقاه من جواله.'),
 dict(n=30,lay='b',tag='للمستشفيات',h='تخيّل زائر يرجع<br>للمستشفى ثلاث مرات<br>عشان يسأل عن نظارته.',b='بضالّتي يبحث من جواله،<br>ويعرف إن غرضه عندكم قبل ما يجي.'),
 dict(n=31,lay='c',tag='كيف يشتغل؟',h='وش يصير للغرض<br>بعد ما يُسجَّل؟',steps=['الموظف يصوّره ويكتب وصف قصير','صاحبه يبحث بالمدينة والمكان','يجاوب سؤال تحقق','يستلم غرضه بأمان']),
 dict(n=32,lay='a',tag='للأمانات والبلديات',h='مفقودات الحدائق<br>والممشى تستاهل نظام.',b='سجّلوا الموجودات، والزائر يبحث من جواله.<br>للجهات الحكومية 999 ريال شهريًا،<br>وأول شهر مجاني بدون بطاقة.'),
 dict(n=33,lay='b',tag='رأي',h='المفقودات<br>خدمة عملاء،<br>مو مخزن.',b='الجهة اللي ترجّع للناس أغراضهم بسرعة<br>يتذكرونها. ضالّتي يخلّيها أسهل.'),
 dict(n=34,lay='c',tag='للجامعات والمدارس',h='«عندنا شاحن أسود…<br>متأكد إنه حقك؟»',steps=['سؤال تحقق يحسم الاستلام','رقم الموظف يبقى مخفي','سجل لكل غرض انسلّم']),
 dict(n=35,lay='a',tag='لمنشآت المواسم والفعاليات',h='زحمة الموسم<br>= مفقودات أكثر.',b='الزوار من كل مكان، وضالّتي بـ14 لغة.<br>سجّل الموجودات، وكل زائر يبحث بلغته.'),
]
CSS=fonts+f"""*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1080px;font-family:T;direction:rtl;overflow:hidden}}
.s{{position:relative;overflow:hidden;width:1080px;height:1080px;padding:96px 92px;display:flex;flex-direction:column}}
.tag{{display:inline-block;font-weight:800;font-size:34px;padding:10px 26px;border-radius:40px;align-self:flex-start}}
h1{{font-family:M;font-weight:700;line-height:1.28;margin-top:54px}}
p{{font-size:40px;line-height:1.6;margin-top:40px}}
.ft{{position:relative;z-index:2;margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}}
.brand{{font-family:M;font-size:54px}} .url{{font-family:L,T;font-size:38px;direction:ltr;font-weight:800}}
ol{{list-style:none;margin-top:50px;display:flex;flex-direction:column;gap:22px}}
li{{font-size:40px;display:flex;align-items:center;gap:26px}}
li b{{font-family:M;font-size:40px;width:70px;height:70px;border-radius:50%;display:grid;place-items:center;flex:none}}
"""
def html(p):
    if p['lay']=='a':
        st=f"background:{SAND};color:{INK}"; tag=f"background:{INK};color:{SAND}"; acc=INK
        deco=f'<div style="position:absolute;left:-170px;bottom:260px;width:400px;height:400px;border-radius:50%;border:46px solid {MUS}"></div>'
        body=f'<h1 style="font-size:92px">{p["h"]}</h1><p>{p["b"]}</p>'
    elif p['lay']=='b':
        st=f"background:{INK};color:{SAND}"; tag=f"background:{MUS};color:{DEEP}"; acc=MUS
        deco=f'<div style="position:absolute;left:0;bottom:0;width:100%;height:22px;background:{MUS}"></div><div style="position:absolute;left:-180px;top:300px;width:520px;height:520px;border-radius:50%;border:3px solid {MUS};opacity:.5"></div><div style="position:absolute;left:-120px;top:360px;width:400px;height:400px;border-radius:50%;border:3px solid {MUS};opacity:.3"></div>'
        body=f'<h1 style="font-size:84px;color:#fff">{p["h"]}</h1><p style="color:{SAND}">{p["b"]}</p>'
    else:
        st=f"background:linear-gradient(160deg,{SAND} 0 62%,{MUS} 62% 100%);color:{INK}"; tag=f"background:{INK};color:{SAND}"; acc=INK
        deco=''
        li=''.join(f'<li><b style="background:{INK};color:{SAND}">{i+1}</b>{t}</li>' for i,t in enumerate(p['steps']))
        body=f'<h1 style="font-size:80px">{p["h"]}</h1><ol>{li}</ol>'
    return f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=s style="{st}">{deco}<span class=tag style="{tag}">{p["tag"]}</span>{body}<div class=ft><span class=brand style="color:{acc}">ضالّتي للمفقودات</span><span class=url>dhallati.com</span></div></div></body></html>'
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1080})
    for p in POSTS:
        pg.set_content(html(p)); pg.wait_for_timeout(300); pg.screenshot(path=f"post{p['n']}.jpg",type='jpeg',quality=92)
    b.close()
print('done')
