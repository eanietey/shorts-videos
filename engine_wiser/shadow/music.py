import numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
import json;sr=48000;D=json.load(open('end.json'));N=int(D*sr);t=np.arange(N)/sr;rg=np.random.default_rng(3)
f=lambda m:440*2**((m-69)/12);L=np.zeros(N);R=np.zeros(N)
CH=[(38,50,57,62,65),(46,53,58,62,65),(41,53,57,60,65),(45,52,57,61,64)]
seg=5.0
for i in range(int(D//5)+1):
    s0=i*seg;env=np.clip((t-s0+1.2)/2.2,0,1)*np.clip((s0+seg+1.4-t)/2.4,0,1);env=env**1.5
    for m in CH[i%4]:
        for d,ch in((-.4,L),(.4,R)):
            w=f(m)+d*.35;ch+=env*(np.sin(2*np.pi*w*t+m)+.28*np.sin(4*np.pi*w*t)+.1*np.sin(6*np.pi*w*t))*(.05 if m>50 else .085)
def key(m,a,p):
    k=int(a*sr);n=min(int(4.5*sr),N-k);
    if n<=0:return
    u=np.arange(n)/sr;x=sum(g*np.sin(2*np.pi*f(m)*h*u)*np.exp(-u*(1.1+.8*h)) for h,g in((1,1),(2,.34),(3,.1),(4,.04)))*(1-np.exp(-u*160))
    L[k:k+n]+=x*.15*(1-p);R[k:k+n]+=x*.15*p
for i,seq in enumerate([(77,74),(74,70),(72,69),(73,76),(77,81),(74,70),(72,77),(76,73),(74,69)]):
    for j,m in enumerate(seq): key(m,i*seg+.4+j*2.3,.35+.3*j)
key(77,D-2.6,.5);key(74,D-2.2,.4)
ir=rg.normal(0,1,(int(2.8*sr),2))*np.exp(-np.arange(int(2.8*sr))/sr*2.1)[:,None];ir/=np.sqrt((ir**2).sum(0))
m=np.stack([L,R],1);wet=np.stack([fftconvolve(m[:,c],ir[:,c])[:N] for c in(0,1)],1);m=m*.7+wet*.45
m=sosfilt(butter(2,3800,fs=sr,output='sos'),m,axis=0)
v,r=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];v=sosfilt(butter(2,70,'high',fs=sr,output='sos'),v)
v/=abs(v).max();vr=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
e=np.convolve(abs(v),np.ones(12000)/12000,'same');duck=1-.45*np.clip(e/.06,0,1)
m/=abs(m).max();x=v[:,None]*.8+vr*.035+m*.30*duck[:,None]
fd=np.clip((D-t)/1.6,0,1)*np.clip(t/.05,0,1);x*=fd[:,None];sf.write('mix.wav',x/abs(x).max()*.89,sr)
