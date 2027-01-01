import base64,os
from playwright.sync_api import sync_playwright
C=open('okul.css').read().split('*/',1)[1] if False else open('okul.css').read()
C=C[:C.rfind('}',0,C.rfind('font-family: OkulYazisi'))+1] if 'font-family: OkulYazisi' in C else C
u=lambda p:f'data:image/{"png" if p.endswith("png") else "jpeg"};base64,'+base64.b64encode(open(p,'rb').read()).decode()
P=lambda n:u(f'p/s-{n:02d}.png')
ZEM,KOYU='#d6146c','#5b0637'
ALT=f'<div class="a"><b>%s</b><span>@snfn_ogretmeni · dijitalogretmen.org</span></div>'
CSS=f'''{C}
*{{box-sizing:border-box;margin:0;padding:0;font-family:OkulYazisi!important}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:{ZEM}}}
.a{{position:absolute;left:0;right:0;bottom:0;height:104px;background:{KOYU};color:#fff;text-align:center;padding-top:9px}}.a b{{display:block;font-size:37px;font-weight:700;color:#ffe14a;line-height:1.25}}.a span{{font-size:26px;font-weight:600}}
svg{{position:absolute;inset:0}}'''
H=lambda b,ek='':f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}{ek}</style><body>{b}</body>'
def t(s,y,fs,ic,ls=0): return f'<text x="540" y="{y}" text-anchor="middle" font-size="{fs}" font-weight="800" letter-spacing="{ls}" fill="{ic}" stroke="{KOYU}" stroke-width="{fs*.15}" stroke-linejoin="round" paint-order="stroke" filter="url(#g)">{s}</text>'
def kapak():
    # zemin: iri, silik defter satırları
    z=''.join(f'<rect x="0" y="{y}" width="1080" height="46" fill="#fff" opacity=".09"/><path d="M0 {y-46}H1080M0 {y+46}H1080" stroke="#fff" stroke-width="3" opacity=".16"/><path d="M0 {y}H1080" stroke="#fff" stroke-width="3" stroke-dasharray="14 10" opacity=".16"/>' for y in range(70,1250,150))
    s=z+t('Harf Defterim',150,132,'#ffffff')+t('4. Ses Grubu',272,104,'#ffe14a')
    R=['#e8342f','#1f6fe0','#159a4c','#f07a00','#7a35d6'];k=''
    w,g=186,18;x0=(1080-5*w-4*g)/2
    for i,(h,r) in enumerate(zip(['Çç','Bb','Gg','Cc','Şş'],R)):
        x=x0+i*(w+g)
        k+=f'<g filter="url(#g)"><rect x="{x}" y="318" width="{w}" height="168" rx="22" fill="#fff"/></g><text x="{x+w/2}" y="437" text-anchor="middle" font-size="116" font-weight="800" fill="{r}">{h}</text>'
    im=''
    for n,cx,cy,h,a in [(3,245,945,500,-10),(27,835,945,500,10),(18,350,925,580,-5),(12,730,925,580,5),(9,540,905,650,0)]:
        im+=f'<img src="{P(n)}" style="position:absolute;height:{h}px;left:{cx-h*.3535:.0f}px;top:{cy-h/2:.0f}px;transform:rotate({a}deg);border-radius:10px;box-shadow:0 0 0 5px #ffe14a,0 10px 24px #2a0018bb">'
    pil=''.join(f'<span>{b}</span>' for b in ['1. Sınıf','33 Sayfa','PDF ve Word'])
    return H(f'<svg viewBox="0 0 1080 1350"><defs><filter id="g" x="-10%" y="-10%" width="120%" height="135%"><feDropShadow dx="0" dy="7" stdDeviation="6" flood-color="#2a0018" flood-opacity=".5"/></filter></defs>{s}{k}</svg>{im}<div class="i">{pil}</div>'+ALT%'PDF isteyen yorumlara PDF yazsın',
      f'.i{{position:absolute;left:0;right:0;top:506px;display:flex;justify-content:center;gap:16px;z-index:5}}.i span{{background:{KOYU};color:#fff;font-weight:700;font-size:31px;padding:5px 26px;border-radius:40px}}')
def tek(n): return H(f'<img src="{P(n)}" style="position:absolute;height:1290px;left:{540-1290*.35355:.0f}px;top:30px;border-radius:16px;box-shadow:0 8px 24px #2a0018aa">')
def son():
    g=''.join(f'<img src="{P(n)}">' for n in range(1,34))
    return H(f'<h2>Kaydet, zümrene gönder</h2><div class="h">{g}</div>'+ALT%'Takip et, yorumlara PDF yaz','h2{text-align:center;color:#ffe14a;font-size:64px;font-weight:800;padding-top:22px}.h{position:absolute;left:22px;right:22px;top:128px;height:1106px;display:flex;flex-wrap:wrap;justify-content:center;align-content:space-evenly;gap:0 14px}.h img{width:136px;border-radius:5px;display:block}')
L=[kapak()]+[tek(n) for n in(3,6,9,12,15,18,24,27)]+[son()]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-gpu']);pg=br.new_page(viewport={'width':1080,'height':1350})
    for i,h in enumerate(L,1):
        open('g.html','w').write(h);pg.goto('file://'+os.path.abspath('g.html'));pg.evaluate('Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]).then(()=>1)');pg.wait_for_timeout(300);pg.screenshot(path=f'o/{i:02d}.jpg',type='jpeg',quality=94)
