import numpy as np, wave, sys
sys.path.insert(0,'.')
import levels_maker as L
sr=44100; n=int(sr*L.DUR); out=np.zeros(n); rng=np.random.default_rng(3)
def hz(m): return 440*2**((m-69)/12)
def put(a,sig,v=1):
    if a>=n or a<0: return
    b=min(n,a+len(sig)); out[a:b]+=v*sig[:b-a]
def pluck(t0,m,v=.2,dur=.9):
    x=np.arange(int(dur*sr))/sr; f=hz(m); s=np.zeros_like(x)
    for h in range(1,7): s+=(1/h**1.8)*np.exp(-x*(5+3*h))*np.sin(2*np.pi*f*h*x)
    s*=np.clip(x/.005,0,1); put(int(t0*sr),s,v)
def keys(t0,m,v=.07,dur=1.8):
    x=np.arange(int(dur*sr))/sr; f=hz(m); s=np.zeros_like(x)
    for h in range(1,5): s+=(1/h**2)*np.exp(-x*(1.5+h))*(np.sin(2*np.pi*f*h*x)+.5*np.sin(2*np.pi*f*h*1.002*x))
    s*=np.clip(x/.01,0,1)*np.clip((dur-x)/.2,0,1); put(int(t0*sr),s,v)
def bass(t0,m,v=.34,dur=.4):
    x=np.arange(int(dur*sr))/sr; f=hz(m)
    s=(np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2*f*x))*np.exp(-x*5)*np.clip(x/.01,0,1)*np.clip((dur-x)/.05,0,1); put(int(t0*sr),s,v)
def kick(t0,v=.6):
    x=np.arange(int(.3*sr))/sr; put(int(t0*sr),np.sin(2*np.pi*(50*x+70*(1-np.exp(-x*35))/35))*np.exp(-x*12),v)
LP=np.ones(14)/14
def snap(t0,v=.13):
    k=int(.09*sr); x=np.arange(k)/sr; nz=np.convolve(rng.standard_normal(k),LP,'same')
    put(int(t0*sr),nz*np.exp(-x*60)+.3*np.sin(2*np.pi*1100*x)*np.exp(-x*80),v)
def clap(t0,v=.10):
    for d in (0,.012,.024): snap(t0+d,v*.6)
BPM=108; bt=60/BPM; bar=4*bt
prog=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])]          # C G Am F
hook=[[(0,76),(.5,79),(1.5,76),(2,74),(3,72),(3.5,74)],                        # 2-bar original hook
      [(0,76),(.5,74),(1.5,72),(2,69),(3,72)]]
hook2=[[(0,76),(.5,79),(1.5,81),(2,79),(3,76),(3.5,74)],[(0,72),(.5,74),(1.5,76),(2.5,72)]]
L6a=L.STARTS[5]+L.CD0; L6b=L.STARTS[5]+L.CD1L
nb=int(L.DUR/bar)+1
for i in range(nb):
    s0=i*bar
    if s0>=L.DUR: break
    root,ch=prog[i%4]; pre=s0<L.INTRO-.05; calm=L6a<=s0+bar*.5<L6b
    for k,m in enumerate(ch): keys(s0+k*.02,m,.06 if not calm else .08,bar*1.1)
    ph=(hook if (i//4)%2==0 else hook2)[i%2]
    for b_,m in ph: pluck(s0+b_*bt,m,.17 if not calm else .12)
    if pre or calm:
        if calm: kick(s0,.35); kick(s0+2*bt,.35)     # heartbeat under the genius timer
        continue
    for k in range(4):
        t=s0+k*bt
        kick(t,.6 if k%2==0 else .45)
        if k%2==1: snap(t,.15); clap(t,.06)
        bass(t,root,.32); bass(t+bt*.5,root+12 if k==3 else root,.22)
        if k in (1,3): snap(t+bt*.5,.05)
# the drop: little riser into Level 1
x=np.arange(int(1.2*sr))/sr; put(int((L.INTRO-1.2)*sr),np.sin(2*np.pi*(150+250*x**2)*x)*(x/1.2)**2*.12)
for qi in range(6):
    b=L.STARTS[qi]; c1=L.CD1L if qi==5 else L.CD1
    for dt,m in [(0,72),(.06,76),(.12,79)]: pluck(b+c1+dt,m,.12)
fi=int(.3*sr); fo=int(1.2*sr); out[:fi]*=np.linspace(0,1,fi); out[-fo:]*=np.linspace(1,0,fo)
k=int(.14*sr); e2=np.zeros(n); e2[k:]=out[:-k]*.15; out=out+e2
out=np.tanh(out/np.max(np.abs(out))*1.6)/np.tanh(1.6)*.85
with wave.open('sfx_viral.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out*32767).astype('<i2').tobytes())
print('ok')
