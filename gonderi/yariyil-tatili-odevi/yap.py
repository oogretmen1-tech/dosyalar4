import random
from playwright.sync_api import sync_playwright
css=open('../okul.css').read(); N='#0b2a6b'; random.seed(4)
base=f'''{css}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden}}
.k{{width:1080px;height:1350px;position:relative;overflow:hidden;text-align:center;color:#fff}}
.b{{position:relative;font-weight:800;-webkit-text-stroke:24px {N};paint-order:stroke fill;line-height:1.08;filter:drop-shadow(0 8px 0 {N})}}
.sar{{color:#ffe11f}}.alt{{position:absolute;left:0;right:0;bottom:0;height:78px;background:{N};display:flex;flex-direction:column;justify-content:center;font-weight:600;font-size:29px}}
.alt b{{font-size:42px;color:#ffe11f;line-height:1.2;font-weight:700}}
.et{{display:inline-block;color:#fff;font-weight:700;font-size:33px;border-radius:99px;padding:9px 28px;margin:0 6px;border:5px solid #fff}}
.sf{{position:absolute;border-radius:14px;box-shadow:0 12px 34px rgba(0,20,60,.5);border:7px solid #fff}}'''
def kar(h): return f'<svg style="position:absolute;inset:0" width=1080 height=1350>'+''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,h)}" r="{random.choice([4,6,8,11])}" fill="#fff" opacity="{random.choice([.55,.8,.95])}"/>' for _ in range(75))+'</svg>'
tepe='<svg style="position:absolute;left:0;bottom:0" width=1080 height=430><path d="M0 170 Q260 40 560 150 T1080 90 V430 H0Z" fill="#cfe8ff"/><path d="M0 250 Q330 130 640 240 T1080 200 V430 H0Z" fill="#fff"/></svg>'
def zem(a,b): return f'background:linear-gradient({a},{b})'
imza='<div class=alt>@snfn_ogretmeni · dijitalogretmen.org</div>'
alt='<div class=alt style="height:136px"><b>PDF isteyen yorumlara PDF yazsın</b>@snfn_ogretmeni · dijitalogretmen.org</div>'
P=lambda n:f'o-{n:02d}.jpg'
def say(n,ust,a,b,fs=74): return f'<div class=k style="{zem(a,b)}">{kar(1000)}{tepe}<div class=b style="font-size:{fs}px;padding-top:{30+(74-fs)//2}px">{ust}</div><img class=sf src="{P(n)}" style="width:770px;left:155px;top:146px">{imza}</div>'
et=''.join(f'<span class=et style="background:{c}">{t}</span>' for t,c in(('10 Gün','#d9281e'),('44 Sayfa','#6a2bd9'),('29 Harf','#118a3e'),('1. Sınıf','#d95a00')))
K=[]
K.append(f'''<div class=k style="background:#2aa5ee"><img src="ayi.jpg" style="position:absolute;left:0;width:1080px;top:AYIpx"><div style="position:absolute;inset:0 0 auto 0;height:520px;background:linear-gradient(#1480d8 35%,rgba(20,128,216,0))"></div>
<div class=b style="font-size:84px;padding-top:36px">Yarıyıl tatili ödevi</div><div class=b style="font-size:112px"><span class=sar>Bas, dağıt, hazır!</span></div><div style="position:relative;margin-top:26px">{et}</div>{alt}</div>''')
dort=''.join(f'<img src="{P(n)}" style="width:386px;border-radius:12px;border:6px solid #fff;box-shadow:0 8px 24px rgba(0,20,60,.45)">' for n in(2,3,4,5))
K.append(f'''<div class=k style="{zem('#c2185b','#f0458a')}">{kar(1000)}{tepe}<div class=b style="font-size:84px;padding-top:22px">Her gün <span class=sar>4 sayfa</span></div><div style="position:absolute;top:140px;left:136px;right:136px;display:grid;grid-template-columns:386px 386px;justify-content:space-between;row-gap:16px">{dort}</div>{imza}</div>'''.replace('386px','376px'))
K.append(say(14,'Okuma ve anlama','#0a4fb5','#2f8df0'))
K.append(say(40,'Resimli dikte','#00707f','#13b0b8'))
K.append(say(12,'Her gün matematik','#5320b8','#8a55f0'))
K.append(say(8,'Saymak oyun gibi','#0f7a38','#35b862'))
K.append(say(34,'Hayat Bilgisi de içinde','#c94a00','#ff8a2a'))
K.append(say(22,'Hafta sonu okuma baklavası','#b0124f','#ee3f80',64))
hep=''.join(f'<img src="{P(n)}" style="width:118px;border-radius:5px;border:2px solid #fff">' for n in range(2,44))
K.append(f'''<div class=k style="{zem('#0a4fb5','#2f8df0')}">{kar(1000)}{tepe}<div class=b style="font-size:84px;padding-top:24px">Hepsi <span class=sar>tek ödevde</span></div><div style="position:absolute;top:158px;left:36px;right:36px;display:grid;grid-template-columns:repeat(7,136px);justify-content:space-between;row-gap:3px">{hep}</div>{imza}</div>'''.replace('width:118px','width:118px;justify-self:center'))
def sr(a,b): return f'<div style="background:#fff;color:{N};border-radius:26px;padding:16px 20px;font-size:43px;font-weight:600;margin-top:17px;box-shadow:0 7px 0 rgba(0,20,60,.3)"><b style="font-weight:800;color:#d9281e">{a}</b> {b}</div>'
K.append(f'''<div class=k style="{zem('#5320b8','#8a55f0')}">{kar(1000)}{tepe}<div class=b style="font-size:79px;padding-top:44px">Siz tatilde<br><span class=sar>ödev veriyor musunuz?</span></div>
<img class=sf src="{P(44)}" style="width:400px;left:340px;top:270px"><div style="position:absolute;left:60px;right:60px;top:838px">{sr('Yoruma yazın,','evet mi, hayır mı?')}{sr('Kaydedin,','karne günü lazım olacak.')}{sr('Zümrenize gönderin,','birlikte basın.')}</div>{alt}</div>''')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':1080,'height':1350})
    for i,k in enumerate(K,1):
        open('x.html','w').write(f'<meta charset=utf-8><style>{base}</style>{k.replace("AYI","26")}');g.goto('file:///home/claude/cikti/o/x.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(350);g.screenshot(path=f'../tatil-odevi-gonderi-{i:02d}.jpg',type='jpeg',quality=93)
