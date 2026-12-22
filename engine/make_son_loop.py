"""Builds son_loop.wav: the Smarty or Not tune as a seamless 8-bar loop (108 BPM). Run once; makers loop the file."""
import numpy as np, wave
sr=44100; BPM=108; bt=60/BPM; bar=4*bt; NB=8; LEN=int(round(NB*bar*sr)); TAIL=int(2*sr)
out=np.zeros(LEN+TAIL); rng=np.random.default_rng(3)
def hz(m): return 440*2**((m-69)/12)
def put(a,s,v=1): b=min(len(out),a+len(s)); out[a:b]+=v*s[:b-a]
def pluck(t0,m,v=.2,dur=.9):
    x=np.arange(int(dur*sr))/sr; f=hz(m); s=sum((1/h**1.8)*np.exp(-x*(5+3*h))*np.sin(2*np.pi*f*h*x) for h in range(1,7))
    put(int(t0*sr),s*np.clip(x/.005,0,1),v)
def keys(t0,m,v=.06,dur=2.4):
    x=np.arange(int(dur*sr))/sr; f=hz(m); s=sum((1/h**2)*np.exp(-x*(1.5+h))*(np.sin(2*np.pi*f*h*x)+.5*np.sin(2*np.pi*f*h*1.002*x)) for h in range(1,5))
    put(int(t0*sr),s*np.clip(x/.01,0,1)*np.clip((dur-x)/.2,0,1),v)
def bass(t0,m,v=.32,dur=.4):
    x=np.arange(int(dur*sr))/sr; f=hz(m)
    put(int(t0*sr),(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2*f*x))*np.exp(-x*5)*np.clip(x/.01,0,1)*np.clip((dur-x)/.05,0,1),v)
def kick(t0,v=.6):
    x=np.arange(int(.3*sr))/sr; put(int(t0*sr),np.sin(2*np.pi*(50*x+70*(1-np.exp(-x*35))/35))*np.exp(-x*12),v)
LP=np.ones(14)/14
def snap(t0,v=.13):
    k=int(.09*sr); x=np.arange(k)/sr; nz=np.convolve(rng.standard_normal(k),LP,'same')
    put(int(t0*sr),nz*np.exp(-x*60)+.3*np.sin(2*np.pi*1100*x)*np.exp(-x*80),v)
prog=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]
hook=[[(0,76),(.5,79),(1.5,76),(2,74),(3,72),(3.5,74)],[(0,76),(.5,74),(1.5,72),(2,69),(3,72)]]
hook2=[[(0,76),(.5,79),(1.5,81),(2,79),(3,76),(3.5,74)],[(0,72),(.5,74),(1.5,76),(2.5,72)]]
for i in range(NB):
    s0=i*bar; root,ch=prog[i%4]
    for k,m in enumerate(ch): keys(s0+k*.02,m)
    for b_,m in (hook if i<4 else hook2)[i%2]: pluck(s0+b_*bt,m,.17)
    for k in range(4):
        t=s0+k*bt; kick(t,.6 if k%2==0 else .45)
        if k%2==1: snap(t,.15); [snap(t+d,.036) for d in (0,.012,.024)]
        bass(t,root,.32); bass(t+bt*.5,root+12 if k==3 else root,.22)
        if k in (1,3): snap(t+bt*.5,.05)
out[:TAIL]+=out[LEN:LEN+TAIL]; out=out[:LEN]          # fold the ring-out back to the start: seamless loop
k=int(.14*sr); out=out+np.roll(out,k)*.15
out=np.tanh(out/np.max(np.abs(out))*1.6)/np.tanh(1.6)*.85
with wave.open('son_loop.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype('<i2').tobytes())
print('son_loop.wav', LEN/sr, 's')
