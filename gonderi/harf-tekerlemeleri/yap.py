import json,math
from playwright.sync_api import sync_playwright
css=open('../okul.css').read()
T={x['harf']:x for x in json.load(open('t.json'))}
M='#3d1590'
def isin(a,b,cy=50):
    return f'background:repeating-conic-gradient(from 0deg at 50% {cy}%,{a} 0 9deg,{b} 9deg 18deg)'
base=f'''{css}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden}}
.k{{width:1080px;height:1350px;position:relative;overflow:hidden;text-align:center;color:#fff}}
.b{{font-weight:800;-webkit-text-stroke:26px {M};paint-order:stroke fill;line-height:1.08;filter:drop-shadow(0 9px 0 {M})}}
.sar{{color:#ffe11f}}
.alt{{position:absolute;left:0;right:0;bottom:0;height:136px;background:{M};display:flex;flex-direction:column;justify-content:center;font-weight:700}}
.alt b{{font-size:42px;color:#ffe11f;line-height:1.2}}.alt span{{font-size:29px;font-weight:600}}
.kart{{position:absolute;background:#fff;border-radius:38px;box-shadow:0 14px 0 rgba(30,5,80,.45)}}
.et{{display:inline-block;background:#fff;color:{M};font-weight:700;font-size:34px;border-radius:99px;padding:10px 32px;margin:0 8px}}
.sf{{position:absolute;border-radius:14px;box-shadow:0 10px 34px rgba(20,0,60,.55);border:7px solid #fff}}'''
alt='<div class=alt><b>PDF isteyen yorumlara PDF yazsın</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div>'
imza=f'<div class=alt style="height:78px"><span>@snfn_ogretmeni · dijitalogretmen.org</span></div>'
K=[]
def sat(h): return ''.join(f'<div>{s}</div>' for s in T[h]['satir'])
# 1 meydan okuma
K.append(f'''<div class=k style="{isin('#e0147a','#f02c8f',56)}"><div class=b style="font-size:117px;padding-top:38px">Takılmadan<br><span class=sar>okuyabilir misiniz?</span></div>
<div class=kart style="left:70px;right:70px;top:800px;height:388px;padding-top:58px;color:#1b1147;font-weight:600;font-size:56px;line-height:1.36">{sat('ö')}</div><img class=sf src="g3-o2.jpg" style="width:560px;left:260px;top:286px;border-width:10px;border-radius:38px">{alt}</div>'''.replace('font-size:117px','font-size:97px'))
# 2 kapak
yel=''.join(f'<img class=sf src="p{n}.jpg" style="width:430px;left:325px;top:470px;transform-origin:50% 120%;transform:rotate({r}deg)">' for n,r in(('07',-24),('10',24),('05',-13),('09',13)))
K.append(f'''<div class=k style="{isin('#0a7f86','#0f959d',62)}"><div class=b style="font-size:104px;padding-top:44px">Hiç duyulmamış<br><span class=sar>29 tekerleme</span></div>
<div style="margin-top:26px"><span class=et>1. Sınıf</span><span class=et>29 Harf</span><span class=et>13 Sayfa</span></div>{yel}<img class=sf src="p01.jpg" style="width:590px;left:245px;top:418px">{imza}</div>''')
# 3-5 seviye kareleri
def sev(no,ad,h,res,a,b,pos='center'):
    d=''.join(f'<i style="display:inline-block;width:44px;height:44px;border-radius:50%;margin:0 7px;border:6px solid #fff;background:{"#ffe11f" if i<no else "transparent"}"></i>' for i in range(3))
    return f'''<div class=k style="{isin(a,b,45)}"><div class=b style="font-size:104px;padding-top:26px">{ad}</div><div style="margin-top:12px">{d}</div>
<div class=kart style="left:60px;right:60px;top:800px;height:436px;padding-top:54px"></div><img class=sf src="{res}" style="width:610px;left:235px;top:226px;border-width:10px;border-radius:38px">
<div style="position:absolute;left:60px;right:60px;top:842px"><div style="color:{a};font-weight:800;font-size:54px;line-height:1.3">{T[h]['ad']}</div><div style="color:#1b1147;font-weight:600;font-size:56px;line-height:1.33">{sat(h)}</div></div>{imza}</div>'''
K.append(sev(1,'Isınma turu','ç','g4-c2.jpg','#118a3e','#17a34a'))
K.append(sev(2,'Dil hızlanıyor','z','g3-z.jpg','#d94f00','#f06a0a'))
K.append(sev(3,'Dil dolaştı','j','g4-j.jpg','#5a22c4','#6c33dc'))
# 6-8 sayfalar
def say(n,ust,a,b): return f'''<div class=k style="{isin(a,b,55)}"><div class=b style="font-size:72px;padding-top:30px;-webkit-text-stroke-width:20px">{ust}</div><img class=sf src="p{n}.jpg" style="width:766px;left:157px;top:146px">{imza}</div>'''
K.append(say('04','Her sayfada 3 harf','#0060c8','#0d74e0'))
K.append(say('10','Üç kez oku, daireyi boya','#0a7f86','#0f959d'))
K.append(say('12','Çocuk kendi tekerlemesini yazıyor','#c01266','#e0147a').replace('font-size:72px','font-size:54px').replace('padding-top:30px','padding-top:38px'))
# 9 hepsi
ic=''.join(f'<img src="p{i:02d}.jpg" style="width:232px;border-radius:9px;border:4px solid #fff">' for i in range(2,14))
K.append(f'''<div class=k style="{isin('#118a3e','#17a34a')}"><div class=b style="font-size:84px;padding-top:20px">Hepsi tek kitapçıkta</div><div style="position:absolute;top:140px;left:36px;right:36px;display:grid;grid-template-columns:repeat(4,232px);justify-content:space-between;row-gap:30px">{ic}</div>{imza}</div>''')
# 10 cagri
res=''.join(f'<div style="aspect-ratio:1;border-radius:24px;border:7px solid #fff;background:url({r}) center/cover"></div>' for r in('g1-t.jpg','g2-r.jpg','g3-y.jpg','g4-v.jpg'))
def sr(a,b): return f'<div style="background:#fff;color:{M};border-radius:26px;padding:24px 20px;font-size:47px;font-weight:600;margin-top:24px"><b style="font-weight:800;color:#d0106e">{a}</b> {b}</div>'
K.append(f'''<div class=k style="{isin('#e0147a','#f02c8f',40)}"><div class=b style="font-size:92px;padding-top:40px">Hangisinde<br><span class=sar>diliniz dolaştı?</span></div>
<div style="position:absolute;left:60px;right:60px;top:310px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">{res}</div>
<div style="position:absolute;left:60px;right:60px;top:588px">{sr('Yoruma yazın,','hangi harf zorladı?')}{sr('Kaydedin,','tatilde lazım olacak.')}{sr('Zümrenize gönderin,','birlikte okuyun.')}{sr('Takip edin,','yenileri geliyor.')}</div>{alt}</div>''')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':1080,'height':1350})
    for i,k in enumerate(K,1):
        open('x.html','w').write(f'<meta charset=utf-8><style>{base}</style>{k}');g.goto('file:///home/claude/cikti/g/x.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(350);g.screenshot(path=f'../tekerleme-gonderi-{i:02d}.jpg',type='jpeg',quality=93)
