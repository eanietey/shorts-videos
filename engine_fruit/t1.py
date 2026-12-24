import ctypes,numpy as np,cv2,time
R=ctypes.CDLL('./r.so').render
fp=ctypes.POINTER(ctypes.c_float)
def F(a):a=np.ascontiguousarray(a,np.float32);return a,a.ctypes.data_as(fp)
def ch(k,**o):
    P=np.zeros(48,np.float32);P[0]=k;P[14]=0;P[15]=.24;P[16]=.3;P[17]=P[18]=-1
    P[19:31]=[-1.15,-2.5,.1,-.75,-3.2,.75, 1.15,-2.5,.1,.75,-3.2,.75]
    P[32:38]=[.18,.30,.26,.85,.82,.74] if k==0 else [.05,.36,.38,1,1,1]
    for a,b in o.items():
        i=int(a[1:]);b=np.atleast_1d(b);P[i:i+len(b)]=b
    return P
def ren(cs,L,cam,W=720,H=1280,props=(),aa=1):
    out=np.zeros((H,W,4),np.float32);a,ap=F(np.stack(cs));p,pp=F(np.array(props if len(props) else [[0]*12]));l,lp=F(L);c,cp=F(cam)
    R(ap,len(cs),pp,len(props),lp,cp,W,H,0,0,W,H,aa,out.ctypes.data_as(fp));return out
if __name__=='__main__':
    warm=[-.6,.7,.75,1.35,1.02,.70, .8,.3,-.7,.45,.55,.8, .28,.25,.26,.16,.10,.08]
    ims=[]
    for c,l in ((ch(1,p5=.2,p10=.16,p14=.07,p16=.3),warm),(ch(0,p5=-.25,p10=.22,p14=.05,p16=.2,p25=[1.25,-2.3,.35],p28=[1.12,-.35,.35],p31=1),warm),(ch(2,p10=.1,p16=.8,p14=.06),warm)):
        t=time.time();o=ren([c],l,[0,-.55,9,3.0]);print(time.time()-t);bg=np.array([.10,.08,.07]);im=o[...,:3]+bg*(1-o[...,3:]);im=(np.clip(im/(im*.35+.85),0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1];ims.append(im)
    cv2.imwrite('t1.jpg',np.hstack(ims))
