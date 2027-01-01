from PIL import Image,ImageFilter
import numpy as np
from scipy import ndimage as nd
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def canli(src,dst):
    im=Image.open(src).convert('RGB'); a=np.asarray(im.convert('HSV')).astype(float)/255; h,s,v=a[...,0]*360,a[...,1],a[...,2]
    white=(s<.05)&(v>.97)
    skin=sm(h,8,14)*(1-sm(h,30,35))*sm(v,.78,.88)*sm(s,.24,.32)*(1-sm(s,.5,.62))
    bej=sm(h,30,36)*(1-sm(h,58,66))*sm(v,.75,.88)*sm(s,.07,.14)*(1-sm(s,.5,.7))
    g=1.42*(1-skin)+1.06*skin+.75*bej
    s2=np.clip(s*np.where(s<.05,1,g),0,1); s2=np.where(s2>.86,.86+.14*np.tanh((s2-.86)/.14),s2)
    v2=np.clip(v+.42*(v-.52)*v*(1-v)*2,0,1)
    h2=np.where((h>30)&(h<62),h+4*bej,h)
    o=Image.fromarray((np.stack([(h2/360)%1,s2,v2],-1)*255).round().astype('uint8'),'HSV').convert('RGB'); o.save(dst)
canli('/mnt/user-data/uploads/527801c8-image.jpg','hb1.png'); canli('/mnt/user-data/uploads/e03c7020-image.jpg','ok1.png')
