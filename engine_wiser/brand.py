import film as F,cairocffi as C,math,cv2,numpy as np
from film import *
def grain(path,s,w,h,g=4):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4)[:,:,:3].astype(np.float32);r=np.random.default_rng(2).normal(0,g,(h,w,1));cv2.imwrite(path,np.clip(a+r,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,93])
N=1000
s=C.ImageSurface(C.FORMAT_RGB24,N,N);c=C.Context(s);c.set_source_rgb(.02,.026,.045);c.paint();glow(c,500,520,760,(.10,.17,.32),1)
glow(c,640,470,520,AM,.85);glow(c,650,450,260,(1,.82,.52),.6)
x,y,z=400,150,560
head(c,x,y,z);c.set_source_rgb(.012,.015,.025);c.fill();rim(c,x,y,z,1,1);rim(c,x,y,z,1,1)
flame(c,372,470,150,.4)   # the light inside the head
grain('logo.jpg',s,N,N,3)
W2,H2=2560,1440
s=C.ImageSurface(C.FORMAT_RGB24,W2,H2);c=C.Context(s);c.set_source_rgb(.018,.024,.042);c.paint();glow(c,1280,720,1700,(.09,.15,.28),1)
glow(c,1280,760,900,AM,.42);
for x,f in((330,1),(2230,-1)):
    head(c,x,330,900,f);c.set_source_rgb(*INK);c.fill();rim(c,x,330,900,f,1)
txt(c,"THE WISER DARK",1280,735,132,CW,1,'Wise Cor',track=14)
c.set_source_rgba(*AM,.9);c.rectangle(1190,775,180,4);c.fill()
txt(c,"Psychology, philosophy and old wisdom",1280,852,54,(.93,.80,.62),1,'Wise Ital')
flame(c,1280,600,46,.4)
grain('banner.jpg',s,W2,H2,3)
