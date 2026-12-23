"""Five original tunes for this channel. They take turns: film 1 uses tune 1, film 2 tune 2 ... film 6 tune 1 again.
All are composed and played here from scratch; nothing is sampled or licensed. Each is made to the exact length of the film."""
import numpy as np,random
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000
NAMES=['Almost Said','Second Glance','Read at 2am','Closer','Quiet Kind']
hz=lambda m:440*2**((m-69)/12)
n=lambda s:np.arange(int(s*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,fs=SR,output='sos'),x)
def keys(m,s=2.6): u=n(s);f=hz(m);return (np.sin(2*np.pi*f*u+1.1*np.exp(-u*5)*np.sin(2*np.pi*f*2*u))*np.exp(-u*1.7)+.18*np.sin(2*np.pi*f*3*u)*np.exp(-u*5))*(1-np.exp(-u*300))
def piano(m,s=4.2,soft=.75):   # a felt piano: warm, short on brightness, a little wood
    u=n(s);f=hz(m);x=np.zeros(len(u));r=np.random.default_rng(m)
    for k in range(1,9):
        fk=f*k*np.sqrt(1+.00035*k*k)
        if fk>7000: break
        x+=np.sin(2*np.pi*fk*u+r.uniform(0,.6))*np.exp(-u*(.75+.42*k)*(f/300)**.35)*k**-(1.25+soft)
    th=lp(r.normal(0,1,len(u)),500)*np.exp(-u*60)*.25
    return (x+th)*(1-np.exp(-u*220))*np.clip((s-u)/.25,0,1)
def pluck(m,s=2.4):   # a soft nylon string
    f=hz(m);P=SR/f;N=int(s*SR);k=int(P);r=np.random.default_rng(m*7);b=lp(r.uniform(-1,1,k*4),2600)[-k:];b-=b.mean();out=np.zeros(N);out[:k]=b;i=k
    while i<N:   # one string length at a time
        j=min(N,i+k);p=out[i-k:i-k+(j-i)];q=np.concatenate([[out[i-k-1] if i-k>0 else 0],p[:-1]]);out[i:j]=.996*(.5*p+.5*q);i=j
    u=n(s)[:N];tune=(k+.5)/P;x=np.interp(np.arange(N)*tune,np.arange(N),out,right=0);return x/abs(x).max()*np.clip((s-u)/.3,0,1)*np.clip(u/.002,0,1)
def strings(m,s,g=1.0):
    u=n(s);f=hz(m);x=0
    for d in(-.0042,-.0015,.0019,.0046):
        ph=np.cumsum(f*(1+d)*(1+.0022*np.sin(2*np.pi*4.7*u+d*900)*np.clip(u/1.2,0,1)))/SR;x=x+sum(np.sin(2*np.pi*ph*k)/k**1.35 for k in range(1,9) if f*k<6000)
    a=min(.9,s*.35);return lp(x,2300)*np.clip(u/a,0,1)**1.5*np.clip((s-u)/a,0,1)*.25
def bell(m,s=2.6): u=n(s);f=hz(m);return (np.sin(2*np.pi*f*u)*np.exp(-u*2.3)+.32*np.sin(2*np.pi*f*2.01*u)*np.exp(-u*4.2)+.10*np.sin(2*np.pi*f*4.02*u)*np.exp(-u*9))*(1-np.exp(-u*700))
def bass(m,s,d=.7): u=n(s);f=hz(m);return (np.sin(2*np.pi*f*u)+.22*np.sin(4*np.pi*f*u)*np.exp(-u*3))*np.clip(u/.03,0,1)*np.exp(-u*d)*np.clip((s-u)/.08,0,1)
def tune(k,D,start=5.5):
    """k = 1..5, D = length in seconds, start = when the light rhythm may enter. Returns left, right."""
    N=int(D*SR);L=np.zeros(N);R=np.zeros(N);rg=np.random.default_rng(3+k);rr=random.Random(5+k)
    def add(x,at,g,p=.5):
        i=int(at*SR)
        if i<0: x=x[-i:];i=0
        if i>=N or not len(x):return
        x=x[:N-i];L[i:i+len(x)]+=x*g*(1-p)*1.4;R[i:i+len(x)]+=x*g*p*1.4
    hum=lambda:rr.uniform(-.008,.014)
    def pad(ch,s0,s,g):
        for m in ch:
            u=n(s+1.2);en=np.clip(u/1.0,0,1)*np.clip((s+1.2-u)/1.2,0,1)
            for d,p in((-.7,.25),(.7,.75)): add(np.sin(2*np.pi*(hz(m)+d*.4)*u)*en,s0,g,p)
    lift=lambda s0:1+.35*(s0>D*.80)
    if k==1:   # warm electric keys, a very light tick
        bt=60/80;bar=4*bt;C=[(50,57,61,64,66),(47,54,57,61,64),(43,50,54,57,61),(45,52,57,59,64)]
        for b in range(int(D/bar)+1):
            c=C[b%4];s0=b*bar;g=lift(s0);pad(c[1:],s0,bar,.022*g);add(bass(c[0]-12,bar),s0,.13)
            for q,o in((0,1),(1.5,3),(2.5,2),(3.5,4)): add(keys(c[o]+12*(o>2)*(b%2)),s0+q*bt+hum(),.050*g,.35+.3*rr.random())
            if start<s0<D-6:
                for q in range(4): u=n(.09);add(rg.normal(0,1,len(u))*np.exp(-u*70),s0+(q+.5)*bt,.010,.62)
    if k==2:   # a slow, swung, late-evening beat
        bt=60/82;bar=4*bt;sw=.17;C=[(41,57,60,64,67),(40,55,59,62,67),(38,53,57,60,64),(36,55,59,62,64)];M=[[(1,72),(1.66,74),(2,76)],[(2,74),(3,71)],[(1,69),(1.66,72),(2,74)],[(0,76),(2.66,74),(3,72)],[(1,76),(1.66,79),(2,81)],[(2,79),(3,74)],[(1,72),(2,74),(2.66,76)],[(0,72)]]
        for b in range(int(D/bar)+1):
            c=C[b%4];s0=b*bar;g=lift(s0);pad(c[1:],s0,bar,.013*g)
            for q,v in((0,1),(2.5+sw*.5,.62)):
                for j,m in enumerate(c[1:]): add(keys(m,2.4),s0+q*bt+j*.012+hum(),.036*v*g,.30+.12*j)
            add(bass(c[0],bt*1.7,1.0),s0,.15);add(bass(c[0]+(7 if b%2 else 12),bt*.9,1.6),s0+2.66*bt,.085)
            if b>=2:
                for q,m in M[b%8]: add(keys(m,2.0),s0+q*bt+hum(),.050*g,.62)
            if start-2<s0<D-5:
                u=n(.30);kick=np.sin(2*np.pi*(48*u-2*np.exp(-u*28)))*np.exp(-u*12)
                for q in(0,2.66): add(kick,s0+q*bt,.16 if q==0 else .10)
                u=n(.22);sn=bp(rg.normal(0,1,len(u)),900,5200)*np.exp(-u*19)
                for q in(1,3): add(sn,s0+q*bt+.012,.055,.46)
                for q in range(8): u=n(.06);add(sosfilt(butter(2,6500,'high',fs=SR,output='sos'),rg.normal(0,1,len(u)))*np.exp(-u*85),s0+(q/2+(sw*.6 if q%2 else 0))*bt,.014*(1 if q%2 else .6),.64)
    if k==3:   # a lonely felt piano
        bt=60/68;bar=4*bt;C=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)];M=[[(0,76),(1.5,74),(2,72)],[(0,69),(2,72)],[(0,67),(1.5,72),(2,76)],[(0,74),(3,71)],[(0,76),(1.5,79),(2,76)],[(0,77),(2,76),(3,72)],[(0,74),(1,72)],[(0,71),(2,74)]]
        for b in range(int(D/bar)+1):
            c=C[b%4];s0=b*bar;g=lift(s0);add(piano(c[0],5),s0+hum(),.15);add(piano(c[0]+12 if c[0]<45 else c[0]+7,4),s0+2*bt+hum(),.055)
            for q,o in((.5,1),(1,2),(1.5,3),(2.5,2),(3,3),(3.5,1)): add(piano(c[o],3.4),s0+q*bt+hum(),.060*g*(1 if q in(1,3) else .8),.36+.05*o)
            for q,m in M[b%8]: add(piano(m,4.5,.55),s0+q*bt+hum(),.125*g,.58)
            if b>=2:
                for j,m in enumerate(c[1:]): add(strings(m,bar+.9),s0-.2,.040*g*(1 if b>=4 else .6),.25+.25*j)
    if k==4:   # a soft guitar that keeps moving forward
        bt=60/92;bar=4*bt;C=[(37,56,59,64,68),(45,57,61,64,68),(40,56,59,64,68),(35,54,59,63,66)];M=[[(0,76,4)],[(0,73,4)],[(0,71,2),(2,68,2)],[(0,66,4)],[(0,76,2),(2,80,2)],[(0,81,4)],[(0,80,2),(2,76,2)],[(0,78,4)]]
        for b in range(int(D/bar)+1):
            c=C[b%4];s0=b*bar;g=lift(s0);add(bass(c[0] if c[0]>=37 else c[0]+12,bar,.55),s0,.12);pad(c[1:],s0,bar,.012*g)
            for q,o in enumerate((1,3,2,4,3,2,4,3)): add(pluck(c[o]+(12 if q in(3,6) and b%2 else 0)),s0+q*bt/2+hum(),(.105 if q%4==0 else .080)*g,.40+.05*o)
            if b>=4:
                for q,m,l in M[b%8]: add(strings(m,l*bt+.7),s0+q*bt-.12,.085*g,.55);add(strings(m-12,l*bt+.7),s0+q*bt-.12,.050*g,.40)
            if start<s0<D-6:
                for q in range(8): u=n(.05);add(bp(rg.normal(0,1,len(u)),5000,12000)*np.exp(-u*80),s0+q*bt/2,.010 if q%2 else .018,.60)
    if k==5:   # a small music-box waltz
        bt=60/94;bar=3*bt;C=[(43,59,62,66),(40,59,62,67),(36,59,64,67),(38,57,62,66)];M=[[(0,74),(1,79),(2,78)],[(0,76),(2,71)],[(0,72),(1,76),(2,79)],[(0,78),(1,74)],[(0,83),(2,81)],[(0,79),(1,76)],[(0,76),(1,74),(2,72)],[(0,69),(2,74)]]
        for b in range(int(D/bar)+1):
            c=C[b%4];s0=b*bar;g=lift(s0);add(bass(c[0]+(12 if c[0]<38 else 0),bar,.9),s0,.12)
            for q in(1,2):
                for j,m in enumerate(c[1:]): add(piano(m,2.2),s0+q*bt+j*.008+hum(),.050*g,.30+.18*j)
            for q,m in M[b%8]: add(bell(m),s0+q*bt+hum(),.062*g,.60)
            if b>=4:
                for j,m in enumerate(c[1:]): add(strings(m,bar+.9),s0-.2,.050*g,.25+.25*j)
    # every tune sits at the same level, so the voice is equally clear on all of them
    q=sosfiltfilt(butter(1,[180,5000],'band',fs=SR,output='sos'),(L+R)/2);g=.030/np.sqrt((q**2).mean());return L*g,R*g
def pick(path):   # films take turns through the five tunes
    import re,os
    m=re.match(r'(\d+)',os.path.basename(path));return (int(m.group(1))-1)%5+1 if m else 1
