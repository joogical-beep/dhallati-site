import base64, json, subprocess, sys, os
from playwright.sync_api import sync_playwright
F='node_modules/@fontsource/'
def b64(p): return base64.b64encode(open(F+p,'rb').read()).decode()
fonts=f"""@font-face{{font-family:T;font-weight:500;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-500-normal.woff2')})}}
@font-face{{font-family:T;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-800-normal.woff2')})}}
@font-face{{font-family:L;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-latin-800-normal.woff2')})}}
@font-face{{font-family:K;font-weight:700;src:url(data:font/woff2;base64,{b64('reem-kufi/files/reem-kufi-arabic-700-normal.woff2')})}}"""
INK='#1D2B53'; PAPER='#EEF2F7'; SAF='#F2A541'; DEEP='#10182F'
S=json.load(open(sys.argv[1]))
FPS=24; DUR=sum(s['d'] for s in S['scenes'])+3.0
CSS=fonts+f"""*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;font-family:T;direction:rtl;background:{S['bg']}}}
#bar{{position:absolute;right:0;top:0;width:28px;height:1920px;background:{SAF}}}
.sc{{position:absolute;left:110px;right:130px;top:560px;opacity:0}}
.big{{font-family:K;font-weight:700;font-size:118px;line-height:1.28;color:{S['fg']}}}
.sm{{font-weight:800;font-size:60px;line-height:1.5;color:{SAF};margin-top:40px}}
.tag{{position:absolute;right:130px;top:330px;font-weight:800;font-size:44px;color:{SAF};border-bottom:7px solid {SAF};padding-bottom:10px}}
#cta{{position:absolute;left:110px;right:130px;top:620px;opacity:0;text-align:center}}
#cta .b{{font-family:K;font-size:150px;color:{S['fg']}}}
#cta .u{{font-family:L;font-weight:800;font-size:70px;color:{SAF};direction:ltr;margin-top:30px}}
#cta .s{{font-weight:800;font-size:58px;color:{S['fg']};margin-top:46px;opacity:.85}}
#dot{{position:absolute;left:110px;top:330px;width:150px;height:150px;border-radius:0 0 0 150px;background:{SAF}}}
"""
body='<div id=bar></div><div id=dot></div>'+(f'<div class=tag>{S["tag"]}</div>' if S.get('tag') else '')
for i,s in enumerate(S['scenes']):
    body+=f'<div class=sc id=s{i}><div class=big>{s["h"]}</div>'+(f'<div class=sm>{s["s"]}</div>' if s.get('s') else '')+'</div>'
body+=f'<div id=cta><div class=b>ضالّتي</div><div class=u>dhallati.com</div><div class=s>{S["cta"]}</div></div>'
starts=[];t=0
for s in S['scenes']: starts.append((t,s['d'])); t+=s['d']
js=f"""const ST={json.dumps(starts)};const CT={t};
function ease(x){{return 1-Math.pow(1-x,3)}}
function setT(t){{ST.forEach((a,i)=>{{const e=document.getElementById('s'+i);let o=0,y=60;const u=t-a[0];
 if(u>=0&&u<a[1]){{const i1=Math.min(1,u/0.45),o1=Math.min(1,(a[1]-u)/0.35);o=Math.min(ease(i1),o1);y=60*(1-ease(i1));}}
 e.style.opacity=o;e.style.transform='translateY('+y+'px)';}});
 const c=document.getElementById('cta');const u=t-CT;if(u>=0){{const k=ease(Math.min(1,u/0.6));c.style.opacity=k;c.style.transform='scale('+(0.92+0.08*k)+')';}}
}}"""
html=f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}<script>{js}</script></body></html>'
out=S['out']; os.makedirs('fr',exist_ok=True)
for f in os.listdir('fr'): os.remove('fr/'+f)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html); pg.wait_for_timeout(500)
    n=int(DUR*FPS)
    for k in range(n):
        pg.evaluate(f'setT({k/FPS})'); pg.screenshot(path=f'fr/{k:04d}.jpg',type='jpeg',quality=88)
    b.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i','fr/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],check=True)
print(out, n)
