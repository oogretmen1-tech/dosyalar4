import subprocess,os,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
s=open('canli2.py').read(); exec(s[:s.index("canli('/mnt")])
if not os.path.exists('r/d10.jpg') or not os.path.exists('r/d9.jpg') or 1:
    im=Image.open('/mnt/user-data/uploads/9b1ffd04-image.jpg').convert('RGB')
    for n,(y0,y1) in {9:(0,501),10:(523,1024)}.items():
        c=im.crop((0,y0,1024,y1));W=2*c.height;x=(1024-W)//2;c=c.crop((x,0,x+W,c.height));c.save('/tmp/c.png');canli('/tmp/c.png','/tmp/d.png')
        subprocess.run(['convert','/tmp/d.png','-filter','Lanczos','-resize','1800x900!','-unsharp','0x1.2+0.6','-quality','91',f'r/d{n}.jpg'],check=True)
im=Image.open('/mnt/user-data/uploads/4f3c9de4-image.jpg').convert('RGB');a=np.asarray(im).astype(float)
bg=np.median(a[:60,:60].reshape(-1,3),0);d=np.abs(a-bg).sum(-1);print('zemin',bg)
# zemin: kenara bağlı yeşil
g=(a[...,1]-np.maximum(a[...,0],a[...,2]));ys=(g>70)&(d<110);l,k=nd.label(ys);b=set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0};z=np.isin(l,list(b))
for i in range(1,k+1):
    m=l==i
    if i not in b and m.sum()>150:print('ic bosluk',i,m.sum(),nd.center_of_mass(m))
al=1-nd.binary_dilation(z,iterations=1).astype(float);al=nd.gaussian_filter(al,.8);al=np.clip((al-.25)/.6,0,1)
# kenarda yeşil sızıntıyı al
kn=nd.binary_dilation(z,iterations=14)&~z; mx=np.maximum(a[...,0],a[...,2]);a[...,1]=np.where(kn,np.minimum(a[...,1],mx),a[...,1])
# eldiven
h=np.asarray(Image.fromarray(a.astype('uint8')).convert('HSV')).astype(float);H=h[...,0]*360/255;S=h[...,1]/255;V=h[...,2]/255
mv=(H>205)&(H<250)&(S>.28)
yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
sag=(xx>640)&(yy>295)&(yy<515)
sol=(xx>222)&(xx<388)&(yy>880)&(yy<1025)&~((yy<905)&(xx<312))
el=mv&(sag|sol);el=nd.binary_closing(el,iterations=1);w=nd.gaussian_filter(el.astype(float),.7)[...,None]
L=(a@[.3,.59,.11]);kah=np.stack([L*1.30,L*.80,L*.60],-1)
# eldiven boyama kapali
o=Image.fromarray(np.dstack([a,al*255]).clip(0,255).astype('uint8'),'RGBA');o=o.crop(o.getbbox());o=o.resize((o.width*2,o.height*2),Image.LANCZOS)
# beyaz çıkartma kenarı
p=26;t=Image.new('RGBA',(o.width+2*p,o.height+p),(0,0,0,0));t.paste(o,(p,p));m=np.asarray(t)[...,3]>128
r=nd.distance_transform_edt(~m);kz=np.clip(p-4-r,0,1)*255;f=Image.fromarray(np.dstack([np.full(m.shape+(3,),255),kz]).astype('uint8'),'RGBA')
f.alpha_composite(t);f.save('r/hasan.png');print(f.size)
c=Image.new('RGB',f.size,(60,160,220));c.paste(f,(0,0),f);c.resize((f.width//2,f.height//2)).save('hk.jpg')
