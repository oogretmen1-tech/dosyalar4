import base64,os,re,json,sys
src=open('mat.py').read(); exec(src[:src.index("kt=lambda x:f'<div")]); exec("kt=lambda x:f'<div class=\"kt\">{x}</div>'")
exec(src[src.index("R=[('#ffe3e0'"):src.index("# 3. gun")])
ek=src[src.index("def yolu("):src.index("g4=y(")]; exec(ek)
exec(src[src.index("def sek("):src.index("g6=y(")]); exec(src[src.index("kd=lambda"):src.index("g9=y(")])
st=st+src[src.index('st+="""')+7:src.index('"""\nBL=')]
_u=u
import functools
@functools.lru_cache(None)
def u(n):
    f=f'n/{n}.webp'
    return 'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() if os.path.exists(f) else _u(n)
J=lambda f:'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
from metin2 import T
G=[(1,'25 Ocak Pazartesi','#0b6fc2','#cfe8ff'),(2,'26 Ocak Salı','#5a2fb8','#e6dbff'),(3,'27 Ocak Çarşamba','#0a7d78','#c9f3ec'),(4,'28 Ocak Perşembe','#d2470c','#ffe3b8'),(5,'29 Ocak Cuma','#b3167d','#ffd9ef'),(6,'1 Şubat Pazartesi','#257a22','#dbf5c6'),(7,'2 Şubat Salı','#c8102e','#ffe0dc'),(8,'3 Şubat Çarşamba','#a65a00','#ffedb0'),(9,'4 Şubat Perşembe','#1f5fb0','#d3e6ff'),(10,'5 Şubat Cuma','#7a1fa2','#f0dcff')]
IMZ='Dijital Öğretmen · Hasan Tutuş · dijitalogretmen.org'
ft=lambda n:f'<footer><span>{IMZ}</span><b>{n}</b></footer>'
ust=lambda g,b:f'<div class="ust"><b class="g">{g[0]}. gün</b><h1>{b}</h1><span class="t">{g[1]}</span></div>'
def sf(g,ic,n,cls=''): return f'<section class="a4 {cls}" style="--c:{g[2]};--k:{g[3]}"><div class="p">{ic}{ft(n)}</div></section>'
def sat(): return '<svg class="sat" viewBox="0 0 170 14.4" preserveAspectRatio="none"><rect x="0" y="7.2" width="170" height="6.9" fill="#d3ebfb"/><line x1="0" x2="170" y1=".3" y2=".3" stroke="#2f7fc1" stroke-width=".4"/><line x1="0" x2="170" y1="7.2" y2="7.2" stroke="#e0525a" stroke-width=".35"/><line x1="0" x2="170" y1="14.1" y2="14.1" stroke="#2f7fc1" stroke-width=".4"/></svg>'
def res(k,cls=''):
    f=f'r/{k}.jpg'; return f'<img class="rs {cls}" src="{J(f)}">' if os.path.exists(f) else f'<span class="rs bek {cls}">Resim gelecek</span>'
# --- okuma
def okuma(i):
    g=G[i];b,m,so=T[i]
    return sf(g,ust(g,b)+f'<div class="mt">{res(i+1)}<p>{m}</p></div><div class="ok"><b>Oku, boya.</b>'+''.join(f'<span><i></i>{x}</span>' for x in('1. okuma','2. okuma','3. okuma'))+'</div>'+y('Soruları yanıtla.')+''.join(f'<div class="sq"><p><b>{q}</b>{x}</p>{sat()}</div>' for q,x in enumerate(so,1)),3+4*i,'oku')
# --- hece
V='aeıioöuü'
RK=['#d9381e','#1f5fb0','#1c7a3c','#b85400','#6a35b0']
H=[(['n','t','l'],''),(['k','r','m'],''),(['s','y','d'],''),(['z','ç','b'],''),(['g','c','ş'],''),(['s','k','b'],'l'),(['d','k','s'],'r'),(['k','s','d'],'n'),(['k','d','b'],'z'),(['b','t','d'],'ş')]
W=['la-le na-ne ta-rak li-mon no-ta ta-til ley-lek ten-ce-re','ke-di ki-raz ma-sal re-sim ku-tu rad-yo mi-mar ke-le-bek','de-de si-mit sa-bun ya-tak yıl-dız dü-dük yu-mur-ta do-ma-tes','zey-tin çi-çek ba-lık zeb-ra çor-ba bu-lut çan-ta bi-le-zik','ge-mi ce-ket gü-neş şe-ker ge-ce şi-şe cüz-dan şem-si-ye','sal-ça ka-lem bal-kon sil-gi kol-ye bil-ye bul-gur böl-me-di','kar-tal der-gi ser-çe sür-gü kar-deş dört-lü kır-mı-zı ka-rın-ca','kan-tin san-dık din-le kan-ca san-dal son-ra din-len-me don-dur-ma','kaz-ma düz-gün buz-luk kız-gın diz-lik koz-mos düz-le-di be-zel-ye','baş-kan boş-luk taş-lık diş-çi kuş-lar kış-lık beş-te-ki dı-şa-rı']
def tablo(C,s,cls='ht'):
    h=''
    for q,c in enumerate(C):
        h+=''.join(f'<i style="--r:{RK[q%5]};background:{R[[0,1,3,2,4][q%5]][0]}"><em>{c}</em>{v}{s and f"<em>{s}</em>"}</i>' for v in V)
    return f'<div class="{cls}">{h}</div>'
def hece(i):
    g=G[i];C,s=H[i];w=''
    for x in W[i].split():
        p=x.split('-'); ren=['#1f5fb0','#d9381e','#14284a']
        w+=f'<div class="hk {"u" if len(p)>2 else ""}"><span>'+'<u>+</u>'.join(f'<b style="color:{ren[q]};border-color:{ren[q]}">{z}</b>' for q,z in enumerate(p))+'</span><strong>'+''.join(f'<span style="color:{ren[q]}">{z}</span>' for q,z in enumerate(p))+'</strong></div>'
    return sf(g,ust(g,'Hece Tablosu')+y('Heceleri oku, okuduğun kutuyu boya.'.replace('okuduğun kutuyu','okudukça'))+tablo(C,s)+y('Heceleri birleştir, kelimeyi oku.')+f'<div class="hl">{w}</div>'+y('Dört kelime seç, satırlara yaz.')+f'<div class="dk">{("<div>"+sat()+"</div>")*4}</div>',4+4*i,'hec')
# --- dikte
D=[('lale nar limon muz tren kedi',['Kedi masaya çıktı.','Tren yola çıktı.','Şule limon aldı.','Can iki nar yedi.']),
('araba balık çilek keçi masa elma',['Keçi elmayı yedi.','Masada çilek duruyor.','Kırmızı araba durdu.','Balık suda yüzüyor.']),
('güneş ayı kiraz gemi mum at',['Güneş erken doldu.','Ayı bal aradı.','Gemi limana girdi.','At çok su içti.']),
('üzüm bere yıldız inek süt arı',['İnek bize süt verir.','Arı çiçeğe kondu.','Can beresini taktı.','Yıldızlar ışıldıyor.']),
('ördek çatal makas armut gül ekmek',['Ördekler gölde yüzdü.','Annem gül kokladı.','Şule ekmek kesti.','Dedem armut topladı.']),
('şeker kazak tilki koyun ayna kayık',['Tilki çalıya saklandı.','Ninem bana kazak ördü.','Koyunlar çimende otladı.','Kayık yana yattı.']),
('bardak aslan mısır zebra terlik erik',['Aslan kralın tacını taktı.','Bardaktaki su bitti.','Can terliklerini arıyor.','Babam mısır kaynattı.']),
('otobüs martı sabun lamba taksi yatak',['Otobüs durakta bekledi.','Martı simidimi aldı.','Ellerimi sabunla yıkadım.','Lambayı Şule söndürdü.']),
('domates kelebek traktör kartal bisiklet şemsiye',['Kelebek burnuma kondu.','Dedem traktöre bindi.','Yazın bisiklet süreceğim.','Kartal gökte süzüldü.']),
('dondurma sandalye tencere yengeç kamyon koltuk',['Yengeç yan yan yürüdü.','Kamyon odun taşıdı.','Kedi koltukta uyudu.','Okullar yakında açılıyor.'])]
D[2][1][0]='Güneş bulutu araladı.';D[3][1][0]='İnek ota doydu.';D[3][1][1]='Arı bir güle kondu.';D[4][1][3]='Dedem armut soydu.';D[8][1][2]='Yazın bisiklet süreriz.';D[6][1][0]='Aslan aynaya kükredi.'
AD=lambda w:w.translate(str.maketrans('çğıöşü','cgiosu'))
def dikte(i):
    g=G[i];w,c=D[i];h=''
    for q,x in enumerate(w.split()):
        n=len(x); h+=f'<div class="gd" style="--c:{RK[q%5]};background:#fff"><img src="{u(AD(x))}"><div class="kl">'+'<i></i>'*n+'</div></div>'
    return sf(g,ust(g,'Dikte')+y('Resme bak, adını yaz. Her kutuya bir harf yaz.')+f'<div class="gdl">{h}</div>'+y('Dinle, satırlara yaz.')+'<div class="dk">'+''.join(f'<div><b>{q}</b>{sat()}</div>' for q in range(1,5))+'</div><div class="ve"><div class="vs"><b>Veliye not</b>Cümleleri siz okuyun, çocuğunuz dinleyip yazsın. Görmesin isterseniz kesik çizgiden arkaya katlayın.</div><ol>'+''.join(f'<li><b>{q}</b>{x}</li>' for q,x in enumerate(c,1))+'</ol></div>',5+4*i,'dik')
# --- matematik
def tane(n,a,i,ek='',mm=12.2):
    h=''.join(f'<img src="{u(n)}" style="grid-column:{k%10+1+(k%10>4)};grid-row:{k//10+1}">' for k in range(a))
    return f'<div class="s" style="background:{R[i][0]};border-color:{R[i][1]}"><div class="n">{h}</div><div class="kt" style="border-color:{R[i][1]}"></div></div>'
m1=y('Say, kaç tane olduğunu yaz.'.replace('kaç tane olduğunu','sayısını'))+'<div class="on">'
for q,(n,a) in enumerate([('elma',3),('balik',5),('yildiz',1),('muz',4),('kedi',2),('araba',7),('lale',6),('limon',9),('ari',8),('cilek',10)]):
    m1+=f'<div class="oc" style="background:{R[q%5][0]};--c:{R[q%5][1]}"><div class="o5">'+''.join(f'<img src="{u(n)}">' for _ in range(a))+f'</div><div class="kt"></div></div>'
m1+='</div>'+y('Sırayla say, boş kutulara yaz.')+serit('tren',[0,1,'',3,'',5],1)+serit('otobus',[5,'',7,'','',10],0)
m2=y('Önce 10 tane say, sonra kalanları ekle.')
for q,(n,a) in enumerate([('kiraz',13),('domates',16),('gemi',11),('kelebek',19)]): m2+=tane(n,a,q)
m2+=y('Sırayla say, boş kutulara yaz.')+serit('taksi',[10,11,'','',14,''],2)+serit('kayik',[15,'','',18,'',''],3)
def uclu(a,i,g_): return f'<div class="st u3" style="background:{R[i][0]};--c:{R[i][1]}">'+''.join(kt(x if k in g_ else '') for k,x in enumerate(a))+'</div>'
def iki(L,g_,bas,ac=0): return f'<div class="bsl">'+''.join(f'<span>{b}</span>' for b in bas*2)+'</div><div class="ik">'+''.join(uclu(a,(q+ac)%5,g_) for q,a in enumerate(L))+'</div>'
m3=y('Bir önceki ile bir sonraki sayıyı yaz.')+iki([(4,5,6),(8,9,10),(11,12,13),(14,15,16),(6,7,8),(18,19,20),(9,10,11),(16,17,18)],{1},['önce','sayı','sonra'])+y('Arada kalan sayıyı yaz.')+iki([(3,4,5),(12,13,14),(7,8,9),(17,18,19),(10,11,12),(15,16,17)],{0,2},['','arada',''],2)
def iku(n,a,b,i):
    k=lambda z:f'<div class="ob"><i></i><div class="o5">'+''.join(f'<img src="{u(n)}">' for _ in range(z))+'</div></div>'
    return f'<div class="kar" style="background:{R[i][0]};--c:{R[i][1]}">{k(a)}{k(b)}</div>'
m4=y('Hangisi daha çok? Karesini boya.')+iku('armut',7,4,0)+iku('koyun',5,8,1)+iku('gunes',9,10,2)+iku('ordek',6,3,3)+y('Küçükten büyüğe doğru sırala.')
for q,l in enumerate([(9,3,6),(12,20,15),(18,8,11)]): m4+=f'<div class="sr" style="background:{R[(q+2)%5][0]};--c:{R[(q+2)%5][1]}"><div class="vr">{"".join(f"<b>{x}</b>" for x in l)}</div><u>›</u>{kt("")*3}</div>'
gor={1,4,7,10,12,16,20,23,25,30,31,38,40,44,49,50,52,57,60,65,66,70,71,78,80,83,84,90,92,96,99,100}
m5=y("Boş yerleri doldur, 100'e kadar say.")+'<div class="yuz">'+''.join(f'<i style="background:{"#fff" if x not in gor else R[(x-1)//10%5][0]}">{x if x in gor else ""}</i>' for x in range(1,101))+'</div>'+y('Sayarak ilerle.')+serit('kamyon',[34,35,'','',''],0)+serit('traktor',[58,'','',61,''],2)+serit('bisiklet',[76,'',78,'',''],1)
m6=y('Kelebek onar onar uçuyor. Boş yerleri yaz.')+yolu(list(range(10,101,10)),{0,2,5,7,9},5,'kelebek','lale','#d2f5c0','#257a22',62)+y('Her kutuda 10 tane duruyor. Onar onar say, yaz.')
for q,(n,kc) in enumerate([('cilek',2),('kestane',4),('limon',3)]): m6+=grup(n,kc,10,5,6.2,q)
m6+=y('Onar onar geri say.')+serit('tilki',[100,90,'','',''],4)+serit('kedi',[60,'',40,'',''],3)
m7=y('Arı beşer beşer uçuyor. Boş yerleri yaz.')+yolu(list(range(5,101,5)),{0,2,4,7,9,10,13,16,19},5,'ari','gul','#ffe0dc','#c8102e',112)+y('Her kutuda 5 tane duruyor. Beşer beşer say, yaz.')
for q,(n,kc) in enumerate([('elma',4),('yildiz',6),('kiraz',2),('armut',5)]): m7+=grup(n,kc,5,3,6.3,q)
m8=y('Sıradaki resimleri çiz, sayılarını altına yaz.')+sek('yildiz',[1,2,3,4,5],2)+sek('cilek',[10,8,6,4,2],0)+sek('limon',[1,3,5,7,9],3)+y('Sayılar nasıl ilerliyor? Sen de ilerlet.')
for q,(n,l) in enumerate([('tren',[2,4,6,8,10,12]),('kayik',[20,18,16,14,12,10]),('otobus',[3,6,9,12,15,18])]): m8+=serit(n,bos(l,{0,1,2}),(q+1)%5)
m9=y('Kurdele kaç kare uzunlukta? Say, yaz.')
for q,(n,a_) in enumerate([('kd_mav',8),('kd_sar',12),('kd_kir',5),('kd_mor',13)]):
    m9+=f'<div class="s" style="background:{R[q][0]};border-color:{R[q][1]}"><div><img src="{kd(n)}" style="display:block;width:{a_*10}mm;height:9mm;border-radius:1.5mm"><div class="kr" style="grid-template-columns:repeat({a_},10mm)">'+'<i></i>'*a_+f'</div></div><div class="kt" style="border-color:{R[q][1]};height:19mm"></div></div>'
m9+=y('Kaç adım uzunlukta? Ölç, yaz.')
for q,(n,t) in enumerate([('koltuk','Koltuk'),('yatak','Yatak'),('masa','Masa')]): m9+=f'<div class="ev" style="background:{R[q+1][0]};--c:{R[q+1][1]}"><img src="{u(n)}"><b>{t}</b><div class="kt"></div><span>adım</span></div>'
m10=y('Ağır olanın karesini boya.')
for q,(a,b) in enumerate([('inek','ordek'),('kelebek','traktor'),('kamyon','elma')]):
    if q==3:a='bardak'
    m10+=f'<div class="ag" style="background:{R[q][0]};--c:{R[q][1]}"><i></i><img src="{u(a)}"><img src="{u(b)}"><i></i></div>'
m10+=y('Önce saymadan söyle, sonra say, yaz.')
for q,(n,a_) in enumerate([('kestane',12),('ordek',17),('domates',20)]):
    m10+=f'<div class="s tm" style="background:{R[q+2][0]};--c:{R[q+2][1]};border-color:{R[q+2][1]}"><div class="tn">'+f'<img src="{u(n)}">'*a_+'</div>'+''.join(f'<div class="tb"><span>{t}</span><div class="kt"></div></div>' for t in('Bence','Saydım'))+'</div>'
m10=m10.replace('Ağır olanın','Hangisi daha ağır? Ağır olanın')
MB=['Say, Yaz','Ondan Sonra','Önce, Sonra, Arada','Az mı, Çok mu',"100'e Kadar",'Onar Onar','Beşer Beşer','Sıradaki Ne','Uzun mu, Kısa mı','Ağır mı, Hafif mi']
MT=[m1,m2,m3,m4,m5,m6,m7,m8,m9,m10]
mat=lambda i:sf(G[i],ust(G[i],MB[i])+MT[i],6+4*i,'mat')
# --- buyuk hece tablosu, baklava, belge, kapak
g0=(0,'','#12305c','#ffe9a8')
buyuk=f'<section class="a4 byk" style="--c:#12305c;--k:#ffe9a8"><div class="p"><h1 style="text-align:center;font-size:44px">Hece Tablom</h1>'+y('Her gün bir sıra oku. Takılmadan okuyunca o sırayı boya.')+tablo(list('ntlkrmsydzçbgcş'),'','ht bt')+ft(2)+'</div></section>'
B=[(1,'Can|Can çıktı.|Can yokuşa çıktı.|Can kızakla yokuşa çıktı.|Can kırmızı kızakla yokuşa çıktı.'),(3,'Martı|Martı aldı.|Martı bereyi aldı.|Martı kırmızı bereyi aldı.|Martı birden kırmızı bereyi aldı.'),(8,"Ördek|Ördek yürüdü.|Ördek arkasından yürüdü.|Ördek Can'ın arkasından yürüdü.|Ördek usulca Can'ın arkasından yürüdü.")]
bk=''
for (k,c),(a,z) in zip(B,[('#d9381e','#ffe0dc'),('#1f5fb0','#cfe8ff'),('#1c7a3c','#dff5c4')]):
    l=c.split('|');l=l+l[-2::-1]
    bk+=f'<div class="bk" style="--c:{a};--k:{z}">{res(k)}<div class="bl9">'+''.join(f'<p class="{"tam" if j==4 else ""}">{x}</p>' for j,x in enumerate(l))+'</div><div class="uc">'+''.join(f'<i>{q}</i>' for q in(1,2,3))+'</div></div>'
bak=f'<section class="a4" style="--c:#b3167d;--k:#fff"><div class="p"><h1 style="text-align:center">Okuma Baklavası</h1>'+y('Yukarıdan aşağı üç kez oku, okudukça kareyi boya.'.replace('Yukarıdan aşağı','En üstten en alta'))+bk+ft(43)+'</div></section>'
qr='data:image/png;base64,'+base64.b64encode(open(I+'qr.png','rb').read()).decode()
bel=f'<section class="a4" style="--c:#1f5fb0;--k:#ffe9a8"><div class="p bl"><h2>Tatil Ödevim Bitti</h2>{res(11,"bi")}<div class="om"><img src="data:image/png;base64,{base64.b64encode(open("r/hasan.png","rb").read()).decode()}"><div class="bal"><b>Tebrikler.</b><p>Okudun, yazdın, saydın.<br>Çok güzel iş çıkardın.<br>Seninle gurur duyuyorum.<br>Okulda görüşelim.</p><em>Hasan Öğretmen</em></div></div><div class="al"><span>Adım, soyadım</span><i></i></div><div class="al"><span>En güzel günüm</span><i></i></div><div class="qr"><p>Değerli meslektaşım, bu ödevi sınıfınızda gönül rahatlığıyla kullanabilirsiniz. Sayfamı paylaşırsanız çok sevinirim. Kare kodu okutunca Instagram hesabım açılır.<br><b>Hasan Tutuş</b></p><img src="{qr}"></div>{ft(44)}</div></section>'
def yz(t,yy,b,f):
    o=f'x="105" y="{yy}" text-anchor="middle" font-size="{b}" font-weight="800" stroke-linejoin="round"'
    return f'<text {o} fill="#fff" stroke="#fff" stroke-width="6.4">{t}</text><text {o} fill="#12305c" stroke="#12305c" stroke-width="3.6">{t}</text><text {o} fill="{f}">{t}</text>'
kf='r/kapak.jpg'
kap=f'<section class="a4 kpk" style="padding:0;background:#18a8e8">'+(f'<img class="tum" src="{J(kf)}">' if os.path.exists(kf) else '<span class="kbek">Kapak resmi gelecek</span>')+f'<svg viewBox="0 0 210 297">{yz("Yarıyıl Tatili",29,24.5,"#ffd21f")}{yz("Ödevim",63.5,27,"#ff4b2e")}</svg><div class="e">'+''.join(f'<b style="background:{r}">{t}</b>' for t,r in[('1. Sınıf','#6a35b0'),('10 Gün','#d9381e'),("Ş Sesine Kadar",'#1c7a3c'),('30 Sayfa','#b85400')])+f'</div>'+f'<div class="im2"><span><i class="yv"><img class="hsn" src="data:image/png;base64,{base64.b64encode(open("r/hasan.png","rb").read()).decode()}"></i>{IMZ}</span></div></section>'
st+='''
.p{padding:4.5mm 7mm 4mm}.sat{flex:1;height:14.6mm;display:block;width:100%}footer{font-size:13px}.y{font-size:20.5px;padding:1mm 5mm}
.rs{display:flex;align-items:center;justify-content:center;background:#fff;color:var(--c);border:1mm solid var(--c);border-radius:5mm;font-size:18px;flex:none;object-fit:cover}
.mt{background:var(--k);border-radius:5mm;padding:3.5mm 5mm;font-size:23px;line-height:1.5}.mt .rs{float:right;width:74mm;height:74mm;margin:0 0 2mm 5mm}.mt::after{content:"";display:block;clear:both}
.ok{display:flex;justify-content:space-between;align-items:center;font-size:18px}.ok b{color:var(--c)}.ok span{display:flex;align-items:center;gap:2.5mm}.ok i{width:8mm;height:8mm;border-radius:1.5mm;border:.7mm solid #14284a;background:#fff}
.sq p{font-size:22px;display:flex;align-items:center;gap:3mm;margin-bottom:.8mm;line-height:1.2}.sq p b,.dk b{background:var(--c);color:#fff;border-radius:2.5mm;width:7.5mm;height:7.5mm;font-size:18px;display:flex;align-items:center;justify-content:center;flex:none}
.ht{display:grid;grid-template-columns:repeat(8,1fr);gap:2mm}.ht i{font-style:normal;height:20mm;border:.8mm solid var(--r);border-radius:3mm;display:flex;align-items:center;justify-content:center;font-size:36px;color:#14284a;font-weight:500}.ht em{font-style:normal;color:var(--r)}
.bt{gap:1.6mm}.bt i{height:14.6mm;font-size:32px}
.hl{display:grid;grid-template-columns:1fr 1fr;gap:2.6mm 4mm}.hk{display:flex;align-items:center;justify-content:space-between;background:var(--k);border-radius:4mm;padding:1.8mm 3.5mm}.hk>span{display:flex;align-items:center;gap:1.2mm}.hk>span b{border:.6mm solid;border-radius:2.5mm;background:#fff;font-size:23px;font-weight:500;padding:.6mm 2.2mm}.hk u{text-decoration:none;font-size:18px}.hk strong{font-size:26px;font-weight:600}.hk{min-width:0}.hk.u{padding:1.8mm 2.5mm}.hk.u>span{gap:.6mm}.hk.u>span b{font-size:19.5px;padding:.9mm 1.3mm}.hk.u u{font-size:14px}.hk.u strong{font-size:21.5px}
.dk{display:flex;flex-direction:column;gap:3mm}.dk div{display:flex;align-items:center;gap:3mm}
.gdl{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm}.gd{border:.9mm solid var(--c);border-radius:5mm;padding:2mm 1mm;display:flex;flex-direction:column;align-items:center;gap:2mm}.gd img{width:31mm;height:31mm;object-fit:contain;mix-blend-mode:multiply}.kl{display:flex}.kl i{width:6.6mm;height:10.5mm;border:.5mm solid #14284a;margin-left:-.5mm;background:linear-gradient(#fff 50%,#d3ebfb 50%)}
.ve{position:relative;display:flex;border-radius:4mm;background:var(--k);margin-top:3mm}.ve::before{content:"";position:absolute;left:0;right:0;top:-2.6mm;border-top:.5mm dashed #14284a}.vs{flex:none;width:62mm;background:var(--c);color:#fff;border-radius:4mm;padding:2mm 4mm;font-size:14.5px;line-height:1.35;display:flex;flex-direction:column;justify-content:center}.vs b{font-size:20px}.ve ol{list-style:none;flex:1;padding:1.8mm 5mm;display:flex;flex-direction:column;gap:.8mm}.ve li{font-size:20px;line-height:1.25;display:flex;align-items:center;gap:3mm}.ve li b{width:5.6mm;height:5.6mm;border-radius:1.5mm;background:var(--c);color:#fff;font-size:14px;display:flex;align-items:center;justify-content:center;flex:none}
.on{display:grid;grid-template-columns:1fr 1fr;gap:3mm}.oc{display:flex;align-items:center;justify-content:space-between;border:.8mm solid var(--c);border-radius:5mm;padding:2mm 3mm;height:33mm}.o5{display:grid;grid-template-columns:repeat(5,11mm);gap:1.5mm 0}.o5 img{width:10.4mm;height:12mm;object-fit:contain}.oc .kt{width:22mm;height:21mm}
img{mix-blend-mode:normal}.n img,.o5 img,.st img,.tn img,.gr img,.sk img,.ag img,.ev img,.yol img{mix-blend-mode:multiply}
.bsl{display:grid;grid-template-columns:repeat(3,1fr) repeat(3,1fr);font-size:17px;text-align:center;color:var(--c);font-weight:600;margin-bottom:-3mm}.ik{display:grid;grid-template-columns:1fr 1fr;gap:3mm}.u3{padding:2.4mm 3mm;gap:3mm}.u3 .kt{height:17mm}
.kar{display:grid;grid-template-columns:1fr 1fr;gap:5mm;border-radius:5mm;padding:2.4mm 4mm}.ob{background:#fff;border:.8mm solid var(--c);border-radius:4mm;display:flex;align-items:center;justify-content:space-between;padding:1.5mm 3mm;height:31mm}.ob i{width:11mm;height:11mm;border:1mm solid var(--c);border-radius:2mm;flex:none}.ag i{border-radius:2.5mm}
.sr{display:flex;align-items:center;gap:4mm;border-radius:5mm;padding:2mm 4mm}.vr{display:flex;gap:5mm;width:72mm;justify-content:space-around;font-size:33px}.vr b{font-weight:500}.sr u{text-decoration:none;color:var(--c);font-size:40px;font-weight:800}.sr .kt{flex:1;height:17mm}
.bk{background:var(--k);border-radius:6mm;display:flex;align-items:center;padding:2.5mm 4mm;gap:4mm;height:79mm}.bk .rs{width:54mm;height:54mm}.bl9{flex:1;text-align:center;font-size:18.5px;line-height:1.36}.bl9 p{white-space:nowrap}.bl9 .tam{color:var(--c);font-weight:700}.uc:has(>i){display:flex;flex-direction:column;gap:4mm;flex:none;padding:0}.uc>i{font-style:normal;width:10mm;height:10mm;border-radius:2mm;border:.7mm solid var(--c);background:#fff;color:var(--c);font-size:16px;display:flex;align-items:center;justify-content:center}
.bl{align-items:center}.bl>footer{align-self:stretch}.bl h2{font-size:54px;font-weight:800;color:#d9381e;margin-top:5mm}.bi{width:112mm;height:112mm}.bu{font-size:28px;line-height:1.5;text-align:center}.al{display:flex;align-items:flex-end;gap:4mm;width:160mm;font-size:22px}.al i{flex:1;border-bottom:.6mm solid #14284a}.qr{display:flex;align-items:center;gap:5mm;background:var(--k);border-radius:5mm;padding:3mm 5mm;width:172mm;font-size:16px;line-height:1.45}.qr p{flex:1}.qr img{width:27mm;height:27mm}
.kpk{position:relative}.kpk>.tum{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.kpk>svg{position:absolute;inset:0;width:210mm;height:297mm}.kbek{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-size:30px}.e{position:absolute;left:0;right:0;top:73.5mm;display:flex;justify-content:center;gap:2.5mm}.e b{color:#fff;font-size:21px;font-weight:700;border-radius:4mm;border:.8mm solid #fff;padding:1.3mm 3.6mm;white-space:nowrap}.im2{position:absolute;left:0;right:0;bottom:12mm;text-align:center}.im2 span{background:#12305c;color:#fff;border-radius:4mm;padding:1.6mm 6mm;font-size:15px;font-weight:600}
'''
json.dump([T,W,D,B],open('og.json','w'),ensure_ascii=False)
from dikte2 import DK
json.dump([T,[],DK,B],open('og.json','w'),ensure_ascii=False)
ftn=lambda h,n:re.sub(r'<b>\d+</b></footer>',f'<b>{n}</b></footer>',h)
def dikte2(i):
    g=G[i];b,c=DK[i];f=f'r/d{i+1}.jpg'
    im=f'<img class="dim" src="{J(f)}">' if os.path.exists(f) else '<span class="dim bek">Resim gelecek</span>'
    return f'<section class="a4 dk2" style="--c:{g[2]};--k:{g[3]}">{im}<div class="p">{ust(g,b)}<div class="di">Resme bak. Cümleleri dinle, satırlara yaz.</div><div class="dk">'+''.join(f'<div><b>{q}</b>{sat()}</div>' for q in range(1,5))+'</div><div class="di">Resmi sen de bir cümleyle anlat.</div><div class="dk"><div>'+sat()+'</div></div><div class="ve"><div class="vs"><b>Veliye not</b>Cümleleri siz okuyun, çocuğunuz dinleyip yazsın. Görmesin isterseniz kesik çizgiden arkaya katlayın.</div><ol>'+''.join(f'<li><b>{q}</b>{x}</li>' for q,x in enumerate(c,1))+f'</ol></div>{ft(0)}</div></section>'
MS={0:(0,m1),1:(2,m3),3:(3,m4),4:(4,m5),6:(6,m7),7:(5,m6),9:(7,m8)}
def mat2(i):
    k,ic=MS[i]; return sf(G[i],ust(G[i],MB[k])+ic,0,'mat')
st+=".bl h2{margin-top:1mm}.bl .bi{width:88mm;height:88mm}.om{position:relative;width:172mm;height:76mm;background:#18a8e8;border-radius:7mm;overflow:hidden;flex:none}.om>img{position:absolute;left:4mm;bottom:0;height:72mm}.bal{position:absolute;left:66mm;right:5mm;top:6mm;bottom:6mm;background:#fff;border-radius:6mm;display:flex;flex-direction:column;justify-content:center;padding:0 7mm;color:#14284a}.bal b{font-size:32px;color:#d9381e;line-height:1.2}.bal p{font-size:25px;line-height:1.45;white-space:nowrap}.bal em{font-style:normal;font-weight:700;font-size:20px;color:#1f5fb0;margin-top:1.5mm}"
st+=".im2{bottom:11mm}.im2 span{display:inline-block;position:relative;padding:1.9mm 8mm 1.9mm 21mm}.yv{position:absolute;left:-11mm;top:50%;margin-top:-15mm;width:30mm;height:30mm;border-radius:50%;overflow:hidden;border:1.2mm solid #fff;background:#ffd21f;box-shadow:0 .8mm 1.6mm #0005;box-sizing:border-box}.hsn{position:absolute;height:54mm;left:-4.9mm;top:.3mm;max-width:none;clip-path:polygon(0 0,70% 0,70% 44%,100% 44%,100% 100%,0 100%)}"
st+=".dk2{display:flex;flex-direction:column;gap:3.5mm}.dim{width:196mm;height:98mm;border-radius:6mm;border:1mm solid #fff;display:flex;align-items:center;justify-content:center;object-fit:cover;flex:none;background:#fff;color:var(--c);font-size:22px}.dk2 .p{flex:1;height:auto;min-height:0;padding:3mm 7mm 3mm}.di{font-size:21px;text-align:center;background:var(--k);border-radius:4mm;padding:1mm 0}.dk2 .dk{gap:2.6mm}.dk2 h1{font-size:33px}"
S=[kap,buyuk]
for i in range(10):
    S+=[okuma(i),dikte2(i)]
    if i==0:S+=[mat2(0),mat2(1)]
    if i==3:S+=[mat2(3),mat2(4)]
    if i==6:S+=[mat2(6),mat2(7)]
    if i==9:S+=[mat2(9)]
S+=[bel]
S=[S[0]]+[ftn(x,n) for n,x in enumerate(S[1:],2)];print('sayfa',len(S))
open('o2.html','w').write(f'<!DOCTYPE html><html lang="tr"><meta charset="utf-8"><style>{css}</style><style>{st}</style><body>{"".join(S)}</body></html>')
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-gpu']);g=br.new_page(viewport={'width':794,'height':1123})
    g.goto('file:///home/claude/t2/o2.html');g.wait_for_timeout(2500)
    print('tasma',g.evaluate("[...document.querySelectorAll('.p,.hk,.bl9,.bk,.ve ol,.oc,.ob,.gd,.s,.y')].filter(e=>e.scrollHeight-e.clientHeight>1||e.scrollWidth-e.clientWidth>1).map(e=>[[...document.querySelectorAll('.a4')].indexOf(e.closest('.a4'))+1,e.className,e.textContent.slice(0,25),e.scrollHeight-e.clientHeight,e.scrollWidth-e.clientWidth])"))
    print('bosluk mm',g.evaluate("[...document.querySelectorAll('.a4')].map((a,i)=>{const p=a.querySelector('.p');return p?[i+1,Math.round((p.clientHeight-[...p.children].reduce((t,e)=>t+e.offsetHeight,0))/3.78)]:0})"))
    g.pdf(path='Yariyil-Tatili-Odevim-S.pdf',prefer_css_page_size=True,print_background=True)
