import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
J=json.load(open('t.json'));LN=J['L'];T=J['T']+.25;SR=48000;N=int(T*SR);t=np.arange(N)/SR;r=np.random.default_rng(4)
A=lambda i:LN[i]['a'];B=lambda i:LN[i]['b']
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);v=np.pad(v,(0,max(0,N-len(v))))[:N];v=sosfilt(butter(2,80,'high',fs=SR,output='sos'),v);ph=np.zeros(N)
def win(a,b,f=.05):return np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1)
tel=sosfilt(butter(2,[420,3200],'band',fs=SR,output='sos'),v)*1.25   # heard down the line when we see the other end: a light touch only
m=np.zeros((N+SR*8,2));hz=lambda k:440*2**((k-69)/12)
def put(x,at,g,p=.5):
    i=int(at*SR)
    if 0<=i<N:m[i:i+len(x),0]+=(x*g*(1-p)*1.4)[:len(m)-i];m[i:i+len(x),1]+=(x*g*p*1.4)[:len(m)-i]
def pno(k,s=3.4,b=1.):
    u=np.arange(int(s*SR))/SR;f=hz(k);x=0
    for h in range(1,8):x=x+np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*u+h)*np.exp(-u*(.9+.55*h)*(f/260)**.35)*(.9**h)/h**(1.55-.35*b)
    n=r.normal(0,1,len(u))*np.exp(-u*90)*.03;return (x+n)*(1-np.exp(-u*420))*np.clip((s-u)/.4,0,1)
def pad(ks,s):
    u=np.arange(int(s*SR))/SR;x=0
    for k in ks:
        for d in(-.06,.05,.11):
            f=hz(k+d);vb=1+.0018*np.sin(2*np.pi*4.7*u+k);ph_=2*np.pi*np.cumsum(f*vb)/SR;x=x+sum(np.sin(ph_*h)*(.62**h) for h in range(1,6))
    return x/len(ks)*np.clip(u/1.1,0,1)*np.clip((s-u)/1.2,0,1)
CH=[(45,[57,60,64,69]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])];bar=3.36
MEL=[76,None,72,74, 72,None,69,None, 67,None,72,76, 74,None,71,None]
q=A(6)+1.2;sil=(q,A(8)-.3);x=0;b=0
while x<T-1.5:
    lo,ks=CH[b%4];quiet=sil[0]-.6<x<sil[1]-.8;big=x>A(17)-.5;mid=A(12)-1<x
    if not quiet:
        put(pno(lo,5,.3),x,.16);put(pno(lo+12,4,.3),x+.01,.07)
        pat=[0,1,2,3,2,1] if not big else [0,1,2,3,2,3,2,1]
        for i,j in enumerate(pat):put(pno(ks[j],3,.35),x+bar*i/len(pat)+r.uniform(0,.015),(.075 if not big else .095)*(1.1 if i==0 else .9),.35+.08*j)
        if mid or b in(2,3):
            for i in range(4):
                k=MEL[(b%4)*4+i]
                if k:put(pno(k,3.4,.7),x+bar*i/4,.085 if not big else .12,.6)
    put(pad([lo+12,ks[1],ks[2]]+([ks[3]+12] if big else []),bar+1.3),max(0,x-.3),(.030 if not mid else .044) if not big else .070,.5);x+=bar;b+=1
put(pno(45,5,.3),T-1.9,.0)
m=m[:N];ir=r.normal(0,1,(int(2.6*SR),2))*np.exp(-np.arange(int(2.6*SR))/SR*2.5)[:,None];ir=sosfilt(butter(1,4200,fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));rev=lambda z,g:g*np.stack([fftconvolve(z[:,i],ir[:,i])[:N] for i in(0,1)],1)
m=m+rev(m,.42);m/=np.sqrt((m**2).mean())
fx=np.zeros((N,2))
def add(x,at,g,p=.5):
    i=int(at*SR)
    if 0<=i<N:x=x[:N-i];fx[i:i+len(x),0]+=x*g*(1-p)*1.4;fx[i:i+len(x),1]+=x*g*p*1.4
def ring(s=.42):u=np.arange(int(s*SR))/SR;return (np.sin(2*np.pi*400*u)+np.sin(2*np.pi*450*u)+.4*np.sin(2*np.pi*1350*u))*np.clip(u/.01,0,1)*np.clip((s-u)/.02,0,1)
add(ring(.36),B(0)+.02,.05);add(np.r_[ring(.22)],B(0)+.40-.02,.0)
def tick():u=np.arange(int(.05*SR))/SR;return np.sin(2*np.pi*2100*u)*np.exp(-u*130)+.5*np.sin(2*np.pi*900*u)*np.exp(-u*90)
x=A(6)-.1
while x<A(7)-.3:add(tick(),x,.10,.4);x+=.5
rn=r.normal(0,1,(N,2));rn=sosfilt(butter(2,[500,7000],'band',fs=SR,output='sos'),rn,axis=0);rl=sosfilt(butter(1,260,fs=SR,output='sos'),r.normal(0,1,(N,2)),axis=0)
g=.0055*win(A(7)-.4,A(20)-.2,.5)+.010*win(A(7)-.3,A(8)-.35,.3);fx+=rn*g[:,None]+rl*g[:,None]*2.2
def knock():u=np.arange(int(.14*SR))/SR;return np.sin(2*np.pi*(190*u-300*u*u))*np.exp(-u*34)+r.normal(0,.3,len(u))*np.exp(-u*110)
for d in(1.55,1.75,1.95):add(knock(),A(7)+d+.35,.30,.55)
u=np.arange(int(.5*SR))/SR;add(sosfilt(butter(2,[200,900],'band',fs=SR,output='sos'),r.normal(0,1,len(u)))*np.sin(np.pi*u/.5)**2,A(8)-.55,.16)
add(pno(88,3,.6),A(20)-.3,.05,.7)
e=np.convolve(abs(v),np.ones(12000)/12000,'same');duck=1-.45*np.clip(e/.035,0,1);v2=np.stack([v,v],1);v2=v2+rev(v2,.05)
o=v2*1.0+m*.030*duck[:,None]+fx*.55;o*=np.clip((T-t)/.7,0,1)[:,None];o/=abs(o).max()/.93;o=np.tanh(o*1.25)/np.tanh(1.25)*.95;sf.write('mix.wav',o,SR);print('T',T)
