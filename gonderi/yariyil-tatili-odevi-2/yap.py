import random,sys
from playwright.sync_api import sync_playwright
css=open('okul.css').read(); N='#0b2a6b'; random.seed(8)
base=f'''{css}*{{margin:0;box-sizing:border-box;font-family:OkulYazisi}}body{{width:1080px;height:1350px;overflow:hidden}}
.k{{width:1080px;height:1350px;position:relative;overflow:hidden;text-align:center;color:#fff}}
.b{{position:relative;font-weight:800;-webkit-text-stroke:24px {N};paint-order:stroke fill;line-height:1.1;filter:drop-shadow(0 8px 0 {N})}}
.sar{{color:#ffe11f}}.alt{{position:absolute;left:0;right:0;bottom:0;height:78px;background:{N};display:flex;flex-direction:column;justify-content:center;font-weight:600;font-size:29px}}
.alt b{{font-size:42px;color:#ffe11f;line-height:1.2;font-weight:700}}
.et{{position:absolute;color:#fff;font-weight:700;font-size:37px;border-radius:99px;padding:9px 0;width:300px;border:5px solid #fff;box-shadow:0 6px 0 #0b2a6b55}}
.sf{{position:absolute;border-radius:14px;box-shadow:0 12px 34px rgba(0,20,60,.5);border:7px solid #fff}}'''
def kar(h): return '<svg style="position:absolute;inset:0" width=1080 height=1350>'+''.join(f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(0,h)}" r="{random.choice([4,6,8,11])}" fill="#fff" opacity="{random.choice([.5,.75,.9])}"/>' for _ in range(60))+'</svg>'
tepe='<svg style="position:absolute;left:0;bottom:0" width=1080 height=430><path d="M0 170 Q260 40 560 150 T1080 90 V430 H0Z" fill="#cfe8ff"/><path d="M0 250 Q330 130 640 240 T1080 200 V430 H0Z" fill="#fff"/></svg>'
def T(*L): return '<svg style="position:absolute;inset:0;filter:drop-shadow(0 8px 0 '+N+')" width=1080 height=1350>'+''.join(f'<text x=540 y={y} text-anchor=middle font-size={f} font-weight=800 fill=#fff stroke="{N}" stroke-width=24 stroke-linejoin=round style="paint-order:stroke">{t}</text>' for t,y,f in L)+'</svg>'
SR=lambda t:f'<tspan fill="#ffe11f">{t}</tspan>'
zem=lambda a,b:f'background:linear-gradient({a},{b})'
imza='<div class=alt>@snfn_ogretmeni · dijitalogretmen.org</div>'
alt='<div class=alt style="height:136px"><b>PDF isteyen yorumlara PDF yazsın</b>@snfn_ogretmeni · dijitalogretmen.org</div>'
P=lambda n:f'p/s-{n:02d}.jpg'
say=lambda n,u,a,b:f'<div class=k style="{zem(a,b)}">{kar(1000)}{tepe}{T((u,98,72))}<img class=sf src="{P(n)}" style="width:770px;left:155px;top:146px">{imza}</div>'
et=''.join(f'<span class=et style="background:{c};{k}:26px;top:{y}px">{t}</span>' for t,c,k,y in(('1. Sınıf','#118a3e','left',352),('10 Gün','#d9281e','left',446),('30 Sayfa','#c94a00','right',352),('PDF ve Word','#6a2bd9','right',446)))
K=[f'''<div class=k style="background:#08b7e2"><img src="kapak.jpg" style="position:absolute;left:0;width:1080px;top:-128px">{T(("Harfler bitmedi mi?",120,96),(SR("Ş’ye kadar tatil ödevi"),236,90))}{et}{alt}</div>''',
say(2,'Tek sayfada bütün heceler','#0b3c8c','#2f8df0'),
say(7,'Kısa ve eğlenceli metinler','#4a1fb0','#8a55f0'),
say(18,'Resme bak, dinle, yaz','#0f7a38','#35b862'),
say(27,'Oku, soruları yanıtla','#7a1fa8','#b45be8'),
say(10,'Her gün bir resimli dikte','#00707f','#13b0b8'),
say(21,'Matematik de içinde','#b3122f','#f0455f'),
say(14,'100’e kadar sayıyoruz','#a8127a','#ee3fb0')]
hep=''.join(f'<img src="{P(n)}" style="width:160px;border-radius:6px;border:2px solid #fff">' for n in range(1,31))
K.append(f'''<div class=k style="{zem('#0a4fb5','#2f8df0')}">{kar(1000)}{tepe}{T(("30 sayfanın "+SR("hepsi"),92,78))}<div style="position:absolute;top:130px;left:26px;right:26px;display:grid;grid-template-columns:repeat(6,160px);justify-content:space-between;row-gap:2px">{hep}</div>{imza}</div>'''.replace('width:160px;border','height:225px;width:auto;justify-self:center;border'))
sr=lambda a,b:f'<div style="background:#fff;color:{N};border-radius:26px;padding:13px 20px;font-size:41px;font-weight:600;margin-top:15px;box-shadow:0 7px 0 rgba(0,20,60,.3)"><b style="font-weight:800;color:#d9281e">{a}</b> {b}</div>'
K.append(f'''<div class=k style="{zem('#00707f','#13b0b8')}">{kar(1000)}{tepe}{T(("Siz "+SR("hangi seste"),112,84),("kaldınız?",208,84))}
<img class=sf src="{P(30)}" style="width:430px;left:325px;top:262px"><div style="position:absolute;left:60px;right:60px;top:884px">{sr('Yoruma yazın,','birlikte görelim.')}{sr('Kaydedin,','karne günü lazım olacak.')}{sr('Zümrenize gönderin,','birlikte basın.')}</div>{alt}</div>''')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':1080,'height':1350})
    for i,k in enumerate(K,1):
        open('x.html','w').write(f'<meta charset=utf-8><style>{base}</style>{k}');g.goto('file:///home/claude/g2/x.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(500);g.screenshot(path=f'{i:02d}.jpg',type='jpeg',quality=93)
