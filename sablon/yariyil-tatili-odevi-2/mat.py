import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
css=open('/root/k/dosyalar2/gorseller/meb-harf-tablosu/okul-yazisi.css').read()
I='/home/claude/dosyalar3/sablon/canli-set/im/'
import numpy as np,functools
def delik(im):
    a=np.asarray(im).copy(); l,k=nd.label((a[...,:3].min(-1)>238)&(a[...,3]>20))
    for i in range(1,k+1):
        m=l==i
        if m.sum()>a.shape[0]*a.shape[1]*.004: a[nd.binary_dilation(m,iterations=2),3]=0
    return Image.fromarray(a)
from scipy import ndimage as nd
def temiz(im):
    a=np.asarray(im).copy()
    if (a[0,:,3]<20).any() or (a[-1,:,3]<20).any(): return im
    w=a[...,:3].min(-1)>238; l,n=nd.label(w); k=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    m=nd.binary_erosion(~np.isin(l,list(k)),iterations=1); a[...,3]=m*255; return Image.fromarray(a)
@functools.lru_cache(None)
def u(n):
    im=Image.open(('/root/t/' if n.endswith('_t') else I)+n+'.png').convert('RGBA'); im=temiz(im) if n!='d_sandalye' else delik(im);im=im.crop(im.getbbox()); im.thumbnail((420,420),Image.LANCZOS); b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
st='''*{box-sizing:border-box;margin:0;padding:0}@page{size:A4;margin:0}.a4{width:210mm;height:297mm;background:var(--c);padding:7mm;color:#14284a;overflow:hidden}
.p{height:100%;background:#fff;border-radius:6mm;padding:5mm 7mm 6mm;display:flex;flex-direction:column;justify-content:space-between}
.ust{display:grid;grid-template-columns:1fr auto 1fr;align-items:center}.g{justify-self:start;background:var(--c);color:#fff;font-size:22px;border-radius:4mm;padding:1mm 5mm}h1{font-size:36px;font-weight:800;color:var(--c);line-height:1.1}.t{justify-self:end;font-size:16px}
.y{background:var(--c);color:#fff;border-radius:4mm;font-size:21px;padding:1.2mm 5mm}
.kt{border:.9mm solid var(--c);border-radius:3mm;background:#fff;display:flex;align-items:center;justify-content:center;font-size:36px}
.r7{display:grid;grid-template-columns:repeat(7,1fr);gap:2.5mm;background:var(--k);border-radius:5mm;padding:3mm}.r7 .kt{height:16mm}
.s{display:flex;align-items:center;justify-content:space-between;border-radius:5mm;padding:2mm 4mm;border:.8mm solid}.s .kt{width:27mm;height:22mm;border-width:1mm}
.n{display:grid;grid-template-columns:repeat(5,13.2mm) 3.5mm repeat(5,13.2mm);gap:1.6mm 0}.n img{width:12.2mm;height:12.6mm;object-fit:contain;justify-self:center}
.yol{position:relative;height:122mm;border-radius:5mm;background:#bfeaa0}.yol svg{position:absolute;inset:0;width:100%;height:100%}.yol b{position:absolute;width:22mm;height:22mm;margin:-11mm;border-radius:50%;background:#fff;border:1.2mm solid #14284a;display:flex;align-items:center;justify-content:center;font-size:37px;font-weight:400}.yol img{position:absolute;object-fit:contain}
.st{display:flex;align-items:center;gap:4mm;border-radius:5mm;padding:2.6mm 4mm}.st img{width:20mm;height:20mm;object-fit:contain}.st .kt{flex:1;height:20mm}
footer{display:flex;justify-content:space-between;font-size:13px}'''
def sayfa(no,bas,tarih,c,k,ic,sf): return f'<section class="a4" style="--c:{c};--k:{k}"><div class="p"><div class="ust"><b class="g">{no}. gün</b><h1>{bas}</h1><span class="t">{tarih}</span></div>{ic}<footer><span>Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org</span><b>{sf}</b></footer></div></section>'
kt=lambda x:f'<div class="kt">{x}</div>'
ver={0,1,4,7,10,12,15,18,20}
a='<p class="y">Eksik sayıları yaz.</p><div class="r7">'+''.join(kt(i if i in ver else '') for i in range(21))+'</div><p class="y">Say, sayısını kutuya yaz.</p>'
C=[('d_elma',12,'#ffe3e0','#d9381e'),('d_top',15,'#dcecff','#1f5fb0'),('d_muz',11,'#fff3bf','#b85400'),('d_cilek',18,'#d9f5d6','#1c7a3c'),('fl',20,'#ecdffc','#6a35b0')]
for n,s,b,r in C:
    src=u(n); h=''
    for i in range(s):
        kol=i%10; h+=f'<img src="{src}" style="grid-column:{kol+1+(kol>4)};grid-row:{i//10+1}">'
    a+=f'<div class="s" style="background:{b};border-color:{r}"><div class="n">{h}</div><div class="kt" style="border-color:{r}"></div></div>'
P=[];W,H=182,122
xs=[36,65.5,95,124.5,154];ys=[16,46,76,106]
for r in range(4):
    for x in (xs if r%2==0 else xs[::-1]): P.append((x,ys[r]))
d='M'+' '.join(f'{x},{y}' for x,y in P[:5])+f' C176,{ys[0]} 176,{ys[1]} {P[5][0]},{ys[1]} L'+' '.join(f'{x},{y}' for x,y in P[6:10])+f' C14,{ys[1]} 14,{ys[2]} {P[10][0]},{ys[2]} L'+' '.join(f'{x},{y}' for x,y in P[11:15])+f' C176,{ys[2]} 176,{ys[3]} {P[15][0]},{ys[3]} L'+' '.join(f'{x},{y}' for x,y in P[16:20])
goster={20,19,16,14,11,9,6,4,1}
yol=f'<div class="yol"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="none"><path d="{d}" fill="none" stroke="#fff" stroke-width="12" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#c98a3a" stroke-width="9" stroke-linejoin="round"/></svg>'
yol+=''.join(f'<b style="left:{x/W*100}%;top:{y/H*100}%">{20-i if 20-i in goster else ""}</b>' for i,(x,y) in enumerate(P))
yol+=f'<img src="{u("d_tavsan")}" style="left:1mm;top:3mm;width:23mm;height:26mm"><img src="{u("d_havuc_t")}" style="left:2mm;bottom:3mm;width:21mm;height:25mm"></div>'
b='<p class="y">Tavşan havuca gidiyor. 20\'den geriye say, boş yerleri yaz.</p>'+yol+'<p class="y">Geriye doğru say, eksik sayıları yaz.</p>'
for n,z,bg,r in [('d_ucurtma',[18,'','',15,''],'#ffe3e0','#d9381e'),('d_kopek',[14,'',12,'',''],'#fff3bf','#b85400'),('d_ucak',[11,'','','',7],'#dcecff','#1f5fb0'),('d_kedi',['',5,'',3,''],'#ecdffc','#6a35b0')]:
    b+=f'<div class="st" style="background:{bg};--c:{r}"><img src="{u(n)}">'+''.join(kt(x) for x in z)+'</div>'
import os

R=[('#ffe3e0','#d9381e'),('#dcecff','#1f5fb0'),('#fff3bf','#b85400'),('#d9f5d6','#1c7a3c'),('#ecdffc','#6a35b0')]
y=lambda t:f'<p class="y">{t}</p>'
def serit(n,z,i): return f'<div class="st" style="background:{R[i][0]};--c:{R[i][1]}"><img src="{u(n)}">'+''.join(kt(x) for x in z)+'</div>'
def bos(l,acik): return [x if i in acik else '' for i,x in enumerate(l)]
# 3. gun
gor={1,2,3,10,11,15,20,24,27,30,32,36,40,43,48,50,51,55,59,60,64,67,70,73,76,80,82,85,90,91,98,100}
g3=y("Boş yerleri doldur, 1'den 100'e kadar say.")+'<div class="yuz">'+''.join(f'<i style="background:{"#fff" if x not in gor else R[(x-1)//10%5][0]}">{x if x in gor else ""}</i>' for x in range(1,101))+'</div>'+y('Sayarak devam et.')
for q,(n,l) in enumerate([('d_kedi',range(27,32)),('d_ucak',range(45,50)),('d_kopek',range(68,73))]): g3+=serit(n,bos(list(l),{0,1} if q%2==0 else {0,3}),q)
# 4. gun: onar
def yolu(l,acik,kol,sol,sag,zemin,renk,yuk):
    sat=len(l)//kol; W,H=182,yuk; dy=H/sat; xs=[36+i*(118/(kol-1)) for i in range(kol)]; P=[]
    for r in range(sat): P+=[(x,dy*(r+.5)) for x in (xs if r%2==0 else xs[::-1])]
    d=f'M{P[0][0]},{P[0][1]}'
    for i in range(1,len(P)):
        a_,b_=P[i-1],P[i]
        if a_[1]==b_[1]: d+=f' L{b_[0]},{b_[1]}'
        else:
            k_=177 if a_[0]>90 else 13; d+=f' C{k_},{a_[1]} {k_},{b_[1]} {b_[0]},{b_[1]}'
    h=f'<div class="yol" style="height:{H}mm;background:{zemin}"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="none"><path d="{d}" fill="none" stroke="#fff" stroke-width="12"/><path d="{d}" fill="none" stroke="{renk}" stroke-width="9"/></svg>'
    h+=''.join(f'<b style="left:{x/W*100}%;top:{yy/H*100}%">{v if i in acik else ""}</b>' for i,((x,yy),v) in enumerate(zip(P,l)))
    son='left:2mm' if P[-1][0]<90 else 'right:1mm'
    return h+f'<img src="{u(sol)}" style="left:1.5mm;top:{dy/2-12}mm;width:22mm;height:24mm"><img src="{u(sag)}" style="{son};bottom:{dy/2-11}mm;width:21mm;height:22mm"></div>'
def grup(n,kac,adet,kol,mm,i):
    one=f'<div class="gr" style="grid-template-columns:repeat({kol},{mm}mm);border-color:{R[i][1]}">'+f'<img src="{u(n)}" style="width:{mm-.5}mm;height:{mm-.2}mm">'*adet+'</div>'
    return f'<div class="s" style="background:{R[i][0]};border-color:{R[i][1]}"><div class="gs">{one*kac}</div><div class="kt" style="border-color:{R[i][1]}"></div></div>'
g4=y("Arı gibi onar onar uç. Boş yerleri yaz.".replace('Arı gibi onar onar uç','Uçak onar onar ilerliyor'))+yolu(list(range(10,101,10)),{0,1,4,7,9},5,'d_ucak','d_cadir','#bfe3ff','#1f5fb0',62)+y('Her kutuda 10 tane var. Onar onar say, yaz.')
for q,(n,kc) in enumerate([('d_cilek',3),('d_top',4),('d_elma',2)]): g4+=grup(n,kc,10,5,6.2,q)
g4+=y('Onar onar devam et.')+serit('d_kedi',[30,40,'','',''],4)+serit('d_kopek',['',60,'',80,''],3)
g5=y('Köpek topa gidiyor. Beşer beşer say, boş yerleri yaz.')+yolu(list(range(5,101,5)),{0,1,3,6,9,11,14,17,19},5,'d_kopek','d_top','#ffd3e2','#c2185b',112)+y('Her kutuda 5 tane var. Beşer beşer say, yaz.')
for q,(n,kc) in enumerate([('d_elma',3),('fl',5),('d_cilek',4),('d_havuc_t',6)]): g5+=grup(n,kc,5,3,6.3,q)
# 6. gun: sekil oruntusu
def sek(n,l,i):
    h=''
    for q,v in enumerate(l):
        ic=f'<img src="{u(n)}">'*v if q<3 else ''
        h+=f'<div class="se"><div class="kt sk">{ic}</div><div class="kt sn">{v if q<2 else ""}</div></div>'
    return f'<div class="so" style="background:{R[i][0]};--c:{R[i][1]}">{h}</div>'
g6=y('Örüntüye bak. Sıradaki şekilleri çiz, sayılarını altına yaz.')+sek('fl',[1,2,3,4,5],4)+sek('d_top',[2,4,6,8,10],1)+sek('d_cilek',[5,4,3,2,1],0)+sek('d_elma',[1,3,5,7,9],2)+sek('d_muz',[10,8,6,4,2],3)
g7=y('Sayılar artıyor. Örüntüyü devam ettir.')
A=[('d_tavsan',[2,4,6,8,10,12]),('d_kedi',[1,3,5,7,9,11]),('d_kopek',[3,6,9,12,15,18]),('d_ayi',[10,11,12,13,14,15])]
B=[('d_at',[20,18,16,14,12,10]),('d_keci',[15,13,11,9,7,5]),('d_ucurtma',[18,15,12,9,6,3]),('d_ucak',[20,19,18,17,16,15])]
for q,(n,l) in enumerate(A): g7+=serit(n,bos(l,{0,1,2}),q)
g7+=y('Sayılar azalıyor. Örüntüyü devam ettir.')
for q,(n,l) in enumerate(B): g7+=serit(n,bos(l,{0,1,2}),(q+2)%5)
# 8. gun: tahmin
g8='<div class="or"><div class="n">'+f'<img src="{u("d_cilek")}">'*0+''.join(f'<img src="{u("d_cilek")}" style="grid-column:{i+1+(i>4)}">' for i in range(10))+'</div><b>10 tane</b></div>'+y('Önce saymadan tahmin et, sonra say.')
for q,(n,a_) in enumerate([('d_elma',9),('d_top',14),('d_muz',18),('d_havuc_t',12),('fl',20)]):
    g8+=f'<div class="s tm" style="background:{R[q][0]};--c:{R[q][1]};border-color:{R[q][1]}"><div class="tn">'+f'<img src="{u(n)}">'*a_+'</div>'+''.join(f'<div class="tb"><span>{t}</span><div class="kt"></div></div>' for t in('Tahminim','Saydım'))+'</div>'
# 9. gun: uzunluk
kd=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open(I+n+'.jpg','rb').read()).decode()
g9=y('Kurdele kaç kare uzunluğunda? Say, yaz.')
for q,(n,a_) in enumerate([('kd_kir',7),('kd_mav',11),('kd_sar',4),('kd_yes',13),('kd_mor',9)]):
    g9+=f'<div class="s" style="background:{R[q][0]};border-color:{R[q][1]}"><div><img src="{kd(n)}" style="display:block;width:{a_*10}mm;height:9mm;border-radius:1.5mm"><div class="kr" style="grid-template-columns:repeat({a_},10mm)">'+'<i></i>'*a_+f'</div></div><div class="kt" style="border-color:{R[q][1]};height:19mm"></div></div>'
g9+=y('Evde karışınla ölç, sayısını yaz.')
for q,(n,t) in enumerate([('d_masa','Masa'),('d_sandalye','Sandalye'),('d_canta','Çanta')]): g9+=f'<div class="ev" style="background:{R[q+1][0]};--c:{R[q+1][1]}"><img src="{u(n)}"><b>{t}</b><div class="kt"></div><span>karış</span></div>'
# 10. gun
g10=y('Hangisi daha ağır? Dairesini boya.')
for q,(p_,r_) in enumerate([('d_at','d_kedi'),('d_elma','d_masa'),('d_kalem','d_canta'),('d_ayi','d_tavsan')]): g10+=f'<div class="ag" style="background:{R[q][0]};--c:{R[q][1]}"><i></i><img src="{u(p_)}"><img src="{u(r_)}"><i></i></div>'
g10+=y('En hafiften en ağıra 1, 2, 3 yaz.')
for q,l in enumerate([('d_sandalye','d_kalem','d_at'),('d_elma','d_ucak','d_kopek'),('d_ayi','d_cilek','d_kedi')]): g10+=f'<div class="uc" style="background:{R[(q+4)%5][0]};--c:{R[(q+4)%5][1]}">'+''.join(f'<div><img src="{u(n)}"><div class="kt"></div></div>' for n in l)+'</div>'
st+="""
.yuz{display:grid;grid-template-columns:repeat(10,1fr);gap:1mm;background:var(--c);padding:1.6mm;border-radius:4mm}.yuz i{font-style:normal;height:13.6mm;border-radius:2mm;display:flex;align-items:center;justify-content:center;font-size:27px}
.gs{display:flex;gap:2mm}.gr{display:grid;gap:.4mm 0;border:.5mm solid;border-radius:2mm;background:#fff;padding:.8mm;justify-items:center;align-content:center}.gr img{object-fit:contain}
.so{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;border-radius:5mm;padding:3mm}.sk{height:27mm;flex-wrap:wrap;gap:.6mm;padding:1mm;align-content:center}  .sk img{width:6.7mm;height:7.6mm;object-fit:contain}.sn{height:12.5mm;margin-top:1.6mm;font-size:29px}
.or{display:flex;align-items:center;justify-content:space-between;background:var(--k);border-radius:5mm;padding:2.5mm 4mm}.or b{font-size:27px;font-weight:700;color:var(--c)}
.tn{display:grid;grid-template-columns:repeat(10,10.7mm);gap:1.6mm 0;flex:none}.tn img{width:10.2mm;height:11.4mm;object-fit:contain}.s.tm{height:36mm}.tb{text-align:center;font-size:16px}.s.tm .kt{width:25mm;height:20mm;border-color:var(--c)}
.kr{display:grid}.kr i{height:10mm;border:.5mm solid #14284a;background:#fff;margin-right:-.5mm}
.ev{display:flex;align-items:center;gap:6mm;border-radius:5mm;padding:2mm 6mm;font-size:25px}.ev img{width:27mm;height:21mm;object-fit:contain}.ev b{flex:1;font-weight:400}.ev .kt{width:30mm;height:18mm}
.ag{display:grid;grid-template-columns:18mm 1fr 1fr 18mm;align-items:center;justify-items:center;border-radius:5mm;padding:1.5mm 4mm}.ag img{height:28mm;width:40mm;object-fit:contain}.ag i{width:14mm;height:14mm;border-radius:50%;border:1mm solid var(--c);background:#fff}
.uc{display:grid;grid-template-columns:repeat(3,1fr);border-radius:5mm;padding:1.5mm 3mm}.uc div{display:flex;align-items:center;justify-content:center;gap:3mm}.uc img{width:27mm;height:25mm;object-fit:contain}.uc .kt{width:17mm;height:17mm}
"""
BL=[('Say, Yaz','25 Ocak Pazartesi','#d9381e','#ffe9a8',a),("20'den Geriye",'26 Ocak Salı','#1c7a3c','#dff5c4',b),("100'e Kadar",'27 Ocak Çarşamba','#1f5fb0','#cfe8ff',g3),('Onar Onar','28 Ocak Perşembe','#6a35b0','#ffe3b0',g4),('Beşer Beşer','29 Ocak Cuma','#c2185b','#ffe08a',g5),('Şekil Örüntüsü','1 Şubat Pazartesi','#0b7a83','#ffe9a8',g6),('Sayı Örüntüsü','2 Şubat Salı','#b85400','#ffe3b0',g7),('Tahmin Et, Say','3 Şubat Çarşamba','#5b7a00','#ffe9a8',g8),('Kaç Tane Uzunlukta'.replace('Kaç Tane Uzunlukta','Uzunluk Ölçme'),'4 Şubat Perşembe','#3a47b0','#ffe3b0',g9),('Ağır mı, Hafif mi','5 Şubat Cuma','#0f7299','#ffe9a8',g10)]
h=''.join(sayfa(n,t,d_,c_,k_,ic,4*n+(n>5)) for n,(t,d_,c_,k_,ic) in enumerate(BL,1))
open('mat.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{h}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':794,'height':1123},device_scale_factor=2)
    g.goto('file:///root/t/mat.html');g.wait_for_timeout(1000)
    print(g.evaluate("[...document.querySelectorAll('.p')].map(e=>[e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    g.pdf(path='matematik.pdf',prefer_css_page_size=True,print_background=True)
    g.add_style_tag(content='.a4{margin-bottom:20px}')
    for i,e in enumerate(g.locator('.a4').all()): e.screenshot(path=f'son/matematik-{i+1:02d}-gun.png')
