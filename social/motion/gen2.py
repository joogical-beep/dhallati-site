import base64, json, subprocess, sys, os
from playwright.sync_api import sync_playwright
F='node_modules/@fontsource/'
def b64(p): return base64.b64encode(open(F+p,'rb').read()).decode()
fonts=f"""@font-face{{font-family:T;font-weight:500;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-500-normal.woff2')})}}
@font-face{{font-family:T;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-arabic-800-normal.woff2')})}}
@font-face{{font-family:L;font-weight:800;src:url(data:font/woff2;base64,{b64('tajawal/files/tajawal-latin-800-normal.woff2')})}}
@font-face{{font-family:K;font-weight:700;src:url(data:font/woff2;base64,{b64('reem-kufi/files/reem-kufi-arabic-700-normal.woff2')})}}"""
S=json.load(open(sys.argv[1]))
BG,FG,AC,CARD=S['bg'],S['fg'],S['ac'],S.get('card','#FFFFFF')
I={
'bag':'<svg viewBox="0 0 100 100"><rect x="18" y="30" width="64" height="58" rx="10" fill="{c}"/><rect x="36" y="14" width="28" height="22" rx="6" fill="none" stroke="{c}" stroke-width="7"/><rect x="18" y="52" width="64" height="7" fill="rgba(0,0,0,.18)"/><circle cx="30" cy="90" r="5" fill="{c}"/><circle cx="70" cy="90" r="5" fill="{c}"/></svg>',
'wallet':'<svg viewBox="0 0 100 100"><rect x="10" y="26" width="80" height="54" rx="10" fill="{c}"/><rect x="58" y="42" width="32" height="22" rx="6" fill="rgba(0,0,0,.22)"/><circle cx="70" cy="53" r="5" fill="#fff"/><path d="M18 26 L64 12 L70 26" fill="{c}" opacity=".7"/></svg>',
'glasses':'<svg viewBox="0 0 100 100"><circle cx="28" cy="55" r="18" fill="none" stroke="{c}" stroke-width="8"/><circle cx="72" cy="55" r="18" fill="none" stroke="{c}" stroke-width="8"/><path d="M46 52 Q50 46 54 52" fill="none" stroke="{c}" stroke-width="7"/><path d="M10 50 L4 36" stroke="{c}" stroke-width="7" stroke-linecap="round"/><path d="M90 50 L96 36" stroke="{c}" stroke-width="7" stroke-linecap="round"/></svg>',
'laptop':'<svg viewBox="0 0 100 100"><rect x="18" y="22" width="64" height="44" rx="6" fill="{c}"/><rect x="25" y="29" width="50" height="30" rx="3" fill="rgba(255,255,255,.35)"/><path d="M6 72 H94 L88 82 H12 Z" fill="{c}"/></svg>',
'keys':'<svg viewBox="0 0 100 100"><circle cx="34" cy="38" r="20" fill="none" stroke="{c}" stroke-width="9"/><path d="M48 52 L84 88" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M70 74 L80 64 M78 82 L88 72" stroke="{c}" stroke-width="8" stroke-linecap="round"/></svg>',
'charger':'<svg viewBox="0 0 100 100"><rect x="30" y="14" width="40" height="40" rx="8" fill="{c}"/><rect x="38" y="4" width="6" height="12" fill="{c}"/><rect x="56" y="4" width="6" height="12" fill="{c}"/><path d="M50 54 C50 80 20 70 24 92" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"/></svg>',
'box':'<svg viewBox="0 0 100 100"><path d="M10 36 L50 18 L90 36 L90 80 L50 96 L10 80 Z" fill="{c}"/><path d="M10 36 L50 54 L90 36 M50 54 V96" fill="none" stroke="rgba(0,0,0,.2)" stroke-width="5"/></svg>',
'book':'<svg viewBox="0 0 100 100"><path d="M12 20 H46 Q50 20 50 26 V88 Q50 82 44 82 H12 Z" fill="{c}"/><path d="M88 20 H54 Q50 20 50 26 V88 Q50 82 56 82 H88 Z" fill="{c}" opacity=".75"/></svg>',
}
def ic(n,c,size): return f'<div style="width:{size}px;height:{size}px">'+I[n].format(c=c)+'</div>'
words=S['hook'].split(' ')
hook=''.join(f'<span class=w id=w{i}>{w}</span> ' for i,w in enumerate(words))
cards=''
for i,r in enumerate(S['results']):
    hl=' hl' if i==S.get('hit',1) else ''
    cards+=f'<div class="card{hl}" id=c{i}><div class=ci>{ic(r[0],AC if hl else '#1D2B53',86)}</div><div><div class=ct>{r[1]}</div><div class=cs>{r[2]}</div></div></div>'
CSS=fonts+f"""*{{margin:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;margin:0}}body{{font-family:T;direction:ltr;background:{BG};position:relative}}#W{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;direction:rtl}}
.blob{{position:absolute;border-radius:50%;background:{AC};opacity:.16}}
#tag{{position:absolute;right:110px;top:250px;font-weight:800;font-size:44px;color:{AC};border-bottom:7px solid {AC};padding-bottom:8px}}
#obj{{position:absolute;left:50%;top:430px;margin-left:-190px}}
#hook{{position:absolute;left:60px;right:80px;top:900px;font-family:K;font-size:92px;line-height:1.35;color:{FG};text-align:center}}
.w{{display:inline-block;opacity:0}}
#phone{{position:absolute;left:190px;width:700px;height:1240px;top:2100px;border-radius:90px;background:#0F1626;padding:34px}}
#scr{{width:100%;height:100%;border-radius:64px;background:#F5F7FB;overflow:hidden;position:relative;padding:60px 44px}}
#app{{font-family:K;font-size:62px;color:#1D2B53;text-align:center;margin-bottom:34px}}
#sb{{height:110px;border-radius:55px;background:#fff;border:4px solid {AC};display:flex;align-items:center;padding:0 36px;font-weight:800;font-size:40px;color:#1D2B53;gap:18px;white-space:nowrap;overflow:hidden}}
#cur{{display:inline-block;width:5px;height:54px;background:{AC}}}
.card{{display:flex;gap:28px;align-items:center;background:#fff;border-radius:40px;padding:30px 32px;margin-top:30px;box-shadow:0 10px 30px rgba(16,24,47,.10);opacity:0;border:4px solid transparent}}
.card.hl{{border-color:{AC}}}
.ci{{width:120px;height:120px;border-radius:30px;background:#EEF2F7;display:flex;align-items:center;justify-content:center;flex:none}}
.ct{{font-weight:800;font-size:46px;color:#1D2B53}}.cs{{font-weight:500;font-size:36px;color:#6A7390;margin-top:6px}}
#ver{{position:absolute;inset:0;background:rgba(16,24,47,.55);opacity:0;display:flex;align-items:center;justify-content:center}}
#vb{{width:560px;background:#fff;border-radius:50px;padding:50px 40px;text-align:center}}
#vq{{font-weight:800;font-size:44px;color:#1D2B53;line-height:1.5}}
#va{{margin:30px auto 0;display:inline-block;background:#EEF2F7;border-radius:40px;padding:18px 40px;font-weight:800;font-size:44px;color:#1D2B53;opacity:0}}
#ok{{width:190px;height:190px;border-radius:50%;background:#2BB673;margin:36px auto 0;display:flex;align-items:center;justify-content:center;transform:scale(0)}}
#okt{{font-weight:800;font-size:46px;color:#2BB673;margin-top:20px;opacity:0}}
#ben{{position:absolute;left:90px;right:110px;top:640px;text-align:center;opacity:0}}
#ben .a{{font-family:K;font-size:108px;line-height:1.32;color:{FG}}}
#ben .b{{font-weight:800;font-size:60px;line-height:1.5;color:{AC};margin-top:40px}}
#cta{{position:absolute;left:90px;right:110px;top:700px;text-align:center;opacity:0}}
#cta .l{{font-family:K;font-size:190px;color:{FG}}}#cta .s{{font-weight:800;font-size:62px;color:{FG};margin-top:30px}}
#cta .u{{font-family:L;font-weight:800;font-size:72px;color:{AC};direction:ltr;margin-top:40px}}
.burst{{position:absolute;width:26px;height:26px;border-radius:50%;background:{AC};opacity:0}}
"""
blobs=''.join(f'<div class=blob id=b{i} style="width:{w}px;height:{w}px;left:{x}px;top:{y}px"></div>' for i,(w,x,y) in enumerate([(520,-160,-120),(380,760,1500),(260,820,180)]))
bursts=''.join(f'<div class=burst id=p{i}></div>' for i in range(10))
body=f"""{blobs}<div id=tag>{S['tag']}</div><div id=obj>{ic(S['icon'],AC,380)}</div><div id=hook>{hook}</div>
<div id=phone><div id=scr><div id=app>ضالّتي</div><div id=sb><svg width=54 height=54 viewBox="0 0 24 24"><circle cx=10 cy=10 r=7 fill=none stroke="#1D2B53" stroke-width=2.6 /><path d="M15 15 L21 21" stroke="#1D2B53" stroke-width=2.6 stroke-linecap=round /></svg><span id=q></span><span id=cur></span></div>{cards}
<div id=ver><div id=vb><div id=vq>{S['vq']}</div><div id=va>{S['va']}</div><div id=ok><svg width=110 height=110 viewBox="0 0 24 24"><path d="M5 12.5 L10 17 L19 7" fill=none stroke="#fff" stroke-width=3.2 stroke-linecap=round stroke-linejoin=round /></svg></div><div id=okt>{S.get('okt','تم التحقق، استلمها')}</div></div></div></div></div>
{bursts}<div id=ben><div class=a>{S['ben_a']}</div><div class=b>{S['ben_b']}</div></div>
<div id=cta><div class=l>ضالّتي</div><div class=s>{S['cta']}</div><div class=u>dhallati.com</div></div>"""
js=f"""const Q={json.dumps(S['query'])};const NW={len(words)};const NR={len(S['results'])};
const E=x=>1-Math.pow(1-Math.max(0,Math.min(1,x)),3);const B=x=>{{x=Math.max(0,Math.min(1,x));const c1=1.7,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}};
const $=id=>document.getElementById(id);
function setT(t){{
 [0,1,2].forEach(i=>{{$('b'+i).style.transform=`translate(${{Math.sin(t*0.7+i*2)*40}}px,${{Math.cos(t*0.5+i)*50}}px)`}});
 // hook 0-2.6
 const o=$('obj');const d=B(t/0.7);const sh=t>0.7&&t<1.2?Math.sin(t*60)*10*(1.2-t)*2:0;
 o.style.transform=`translateY(${{(1-d)*-700}}px) rotate(${{sh}}deg) scale(${{t<2.6?1:1-E((t-2.6)/0.4)}})`;o.style.opacity=t<2.9?1:0;
 for(let i=0;i<NW;i++){{const u=t-0.5-i*0.16;const w=$('w'+i);w.style.opacity=u>0?(t<2.7?1:Math.max(0,1-(t-2.7)/0.3)):0;w.style.transform=`scale(${{u>0?B(u/0.35):0.4}})`}}
 $('tag').style.opacity=t<2.8?E(t/0.4):Math.max(0,1-(t-2.8)/0.3);
 // phone 2.9-8.6
 const p=$('phone');const pu=t-2.9;const pd=t-8.4;p.style.top=(pu<0?2100:(2100-(2100-360)*E(pu/0.6)))+(pd>0?1800*E(pd/0.5):0)+'px';
 const ty=Math.max(0,Math.min(Q.length,Math.floor((t-3.6)*14)));$('q').textContent=Q.slice(0,ty);$('cur').style.opacity=(Math.floor(t*3)%2)?1:0.2;
 for(let i=0;i<NR;i++){{const u=t-4.9-i*0.25;const c=$('c'+i);c.style.opacity=u>0?1:0;c.style.transform=`translateX(${{u>0?(1-E(u/0.4))*-500:-500}}px)`}}
 const hl=document.querySelector('.card.hl');if(hl){{const u=t-5.9;hl.style.transform+=u>0?` scale(${{1+0.06*Math.sin(Math.min(1,u/0.5)*Math.PI)}})`:''}}
 const v=$('ver');const vu=t-6.4;v.style.opacity=vu>0?E(vu/0.3):0;$('va').style.opacity=t>6.9?E((t-6.9)/0.3):0;
 $('ok').style.transform=`scale(${{t>7.4?B((t-7.4)/0.45):0}})`;$('okt').style.opacity=t>7.7?E((t-7.7)/0.3):0;
 for(let i=0;i<10;i++){{const u=t-7.5;const e=$('p'+i);const a=i/10*Math.PI*2;const r=u>0?E(u/0.6)*260:0;e.style.left=(540+Math.cos(a)*r)+'px';e.style.top=(1300+Math.sin(a)*r)+'px';e.style.opacity=u>0&&u<0.9?1-u/0.9:0}}
 // benefit 8.9-11.6
 const bn=$('ben');const bu=t-8.9;bn.style.opacity=bu>0?(t<11.4?E(bu/0.4):Math.max(0,1-(t-11.4)/0.3)):0;bn.style.transform=`translateY(${{bu>0?(1-E(bu/0.5))*80:80}}px)`;
 // cta 11.7-14.5
 const c=$('cta');const cu=t-11.7;c.style.opacity=cu>0?E(cu/0.5):0;c.style.transform=`scale(${{cu>0?0.85+0.15*B(cu/0.6):0.85}})`;
}}"""
html=f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div id=W>{body}</div><script>{js}</script></body></html>'
out=S['out']; fr='fr_'+out.split('.')[0]; os.makedirs(fr,exist_ok=True)
for f in os.listdir(fr): os.remove(fr+'/'+f)
FPS=24; DUR=14.5
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.set_content(html); pg.wait_for_timeout(500)
    n=int(DUR*FPS)
    for k in range(n):
        pg.evaluate(f'setT({k/FPS})'); pg.screenshot(path=f'{fr}/{k:04d}.jpg',type='jpeg',quality=88)
    b.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{fr}/%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True)
print(out, n)
