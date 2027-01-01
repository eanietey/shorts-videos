import numpy as np, soundfile as sf, json
SR=48000;T=json.load(open('time.json'));N=int(T['total']*SR);K={l['s']:l for l in T['lines']};rng=np.random.default_rng(3)
L=np.zeros(N+SR*5);R=L.copy();tt=lambda d:np.arange(int(d*SR))/SR;a=lambda k,u=0:max(0,K[k]['t']+u);e=lambda k,u=0:K[k]['t']+K[k]['d']+u
def put(x,t,g=1,p=0):
    i=int(t*SR);n=min(len(x),len(L)-i);L[i:i+n]+=x[:n]*g*(1-max(0,p));R[i:i+n]+=x[:n]*g*(1+min(0,p))
def filt(x,lo=0,hi=20000):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);H=1/(1+(q/hi)**6)
    if lo:H*=1/(1+(lo/np.maximum(q,1e-6))**6)
    return np.fft.irfft(X*H,len(x))
nz=lambda d:rng.normal(0,1,int(d*SR));f0=lambda m:440*2**((m-69)/12);nm=lambda x:x/np.abs(x).max()
click=lambda:nm(filt(nz(.05),900,5000)*np.exp(-tt(.05)*70))
def squelch():x=tt(.13);return nm(filt(nz(.13),700,3800))*np.exp(-x*16)
def chime(m,d=1.6):x=tt(d);return (np.sin(2*np.pi*f0(m)*x)+.25*np.sin(4*np.pi*f0(m)*x))*np.exp(-x*2.6)*np.minimum(x/.006,1)
def buzz():x=tt(.38);return np.tanh(3*np.sin(2*np.pi*118*x))*np.exp(-x*3)*np.minimum((.38-x)/.04,1)
def blip(f=1250):x=tt(.13);return np.sin(2*np.pi*f*x)*np.exp(-x*20)
def thud(d=1.2):x=tt(d);return np.sin(2*np.pi*(36*x+60*(1-np.exp(-x*16))/16))*np.exp(-x*4)+filt(nz(d),0,900)*np.exp(-x*9)*1.5
def stampS():x=tt(.3);return np.sin(2*np.pi*(70*x+90*(1-np.exp(-x*40))/40))*np.exp(-x*15)+filt(nz(.3),0,2500)*np.exp(-x*45)
def whoosh(d,lo=300,hi=2600):x=tt(d);return nm(filt(nz(d),lo,hi)*np.sin(np.pi*x/d)**2)
def crunch():
    y=np.zeros(int(.26*SR))
    for i in range(9):
        j=int(rng.random()*.19*SR);z=filt(nz(.03),1400,8000)*np.exp(-tt(.03)*120);y[j:j+len(z)]+=z*rng.uniform(.4,1)
    return nm(y)
# engine hum while they are in the air
tl=K['lost']['t']-.1; x=np.arange(int(tl*SR))/SR; h=filt(rng.normal(0,1,len(x)),0,240); h=h/h.std()*.6+np.sin(2*np.pi*62*x)*.5+np.sin(2*np.pi*93.3*x)*.25
sp=np.interp(x,[0,a('alt'),tl],[1,1,2.1]); put(h*sp*np.minimum(x/.4,1),0,.022)
xx=np.linspace(0,1,int((tl-a('alt',.4))*SR)); fr=np.interp(xx,[0,1],[900,300]); put(np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(xx*4,1),a('alt',.4),.014)
# documentary music: slow pulse and a low string pad in A minor; stops at the crash, comes back softer in F major
mL=np.zeros(N+SR*6)
def mu(x,t,g):
    i=int(t*SR);n=min(len(x),len(mL)-i)
    if n>0:mL[i:i+n]+=x[:n]*g
def pad(c,t,d,g):
    x=tt(d+.8);E=np.minimum(x/.6,1)*np.minimum((d+.8-x)/.8,1)
    for n in c:
        f=f0(n);mu(E*sum(np.sin(2*np.pi*f*q*x*(1+.0015*s))/q**1.6 for q in(1,2,3,4)for s in(-1,1)),t,g)
def pluck(n,t,g):x=tt(.5);mu(np.sin(2*np.pi*f0(n)*x+1.2*np.sin(2*np.pi*f0(n)*2*x)*np.exp(-x*14))*np.exp(-x*9)*np.minimum(x/.003,1),t,g)
b=.5;t=0;i=0;P=[[45,52,57,60],[41,48,57,60],[43,50,55,59],[40,47,56,59]]
while t<tl-.3:
    pad(P[i%4],t,min(4*b,tl-t),.012)
    for j in range(8):
        if t+j*b/2<tl-.2:pluck(P[i%4][[0,2,1,2,3,2,1,2][j]]+12,t+j*b/2,.045 if j%2==0 else .026)
    t+=4*b;i+=1
t=K['sink']['t']-.3;i=0;Q=[[41,53,57,60],[45,52,60,64],[46,53,58,62],[48,52,55,64]]
while t<T['total']-.2:
    d=min(4*b,T['total']-t)
    if not(K['rem']['t']-.6<t+d and t<K['know']['t']+.3):
        pad(Q[i%4],t,d,.009)
    for j,q in enumerate([1,2,3,2]):
        if t+j*b<T['total']-.6 and not(K['rem']['t']-.5<t+j*b<e('know',.2)):pluck(Q[i%4][q]+12,t+j*b,.05)
    t+=4*b;i+=1
# effects
put(whoosh(.5,300,3000),0,.10)
sc=a('crash',-.16);put(stampS(),sc,.30);put(whoosh(e('crash',.12)-sc,200,3200),sc,.20)
for j_ in range(6):x=tt(.2);put(np.tanh(2*np.sin(2*np.pi*(880 if j_%2 else 660)*x))*np.minimum(x/.01,1)*np.minimum((.2-x)/.02,1),sc+.05+j_*.27,.03)
put(thud(),e('crash',.10),.5);put(crunch(),e('crash',.10),.16)
for l in T['lines']:
    if l['w']in'MW' and l['s'] not in('rem','evil','pay','star','serv','card','know'):put(squelch(),max(0,l['t']-.09),.05);put(click(),l['t']+l['d']-.03,.045)
put(whoosh(.5),a('notfine',.15),.09);put(buzz(),a('notfine',.45),.075)
for k in('pizza','sushi','taco','burger'):put(blip(1500),a(k,-.03),.09)
for k in('p2','s2','t2'):put(stampS(),a(k,.16),.24);put(buzz(),a(k,.14),.05)
put(stampS(),a('ify',.16),.18)
for k_ in('fine','nothun'):
    for r_ in(-.2,K[k_]['d']*.62-.42):
        for j in range(16):put(click(),a(k_,r_+j*.045),.05*rng.uniform(.6,1),rng.uniform(-.4,.4))
    put(stampS(),a(k_,K[k_]['d']*.66),.22)
for r_,n in((-.3,16),(K['expert']['g']-.45,18)):
    for j in range(n):put(click(),a('expert',r_-.18+j*.048),.05*rng.uniform(.6,1),rng.uniform(-.4,.4))
put(stampS(),a('expert',K['expert']['g']+.12),.22);put(whoosh(2.6,120,700),a('alt',.2),.16)
t=a('low',-.05);j=0
while t<tl-.05:
    x=tt(.2);put(np.tanh(2*np.sin(2*np.pi*(880 if j%2 else 660)*x))*np.minimum(x/.01,1)*np.minimum((.2-x)/.02,1),t,.022);t+=.27;j+=1
for i in range(3):put(whoosh(.35,500,3000),a('low',i*.1),.07)
put(thud(),tl,.62);put(nm(filt(nz(1.7),600,6000))*np.exp(-tt(1.7)*2.2)*(rng.random(int(1.7*SR)//300+1).repeat(300)[:int(1.7*SR)]>.35),tl+.05,.06)
x=tt(.9);put(np.sin(2*np.pi*1000*x)*np.minimum(x/.01,1)*np.minimum((.9-x)/.03,1),e('lost',-.1),.014)
for u in(.15,.55,1.1,1.75,2.3,2.75):put(crunch(),a('sink',u+.05),.13,(-1)**int(u*4)*.4)
put(whoosh(.45),a('phone',-.12),.12);put(chime(84,.7),a('tue',.02),.07);put(stampS(),a('tue',1.92),.2);put(blip(780),a('thumb',.57),.14);put(blip(1040),a('thumb',.64),.12)
put(crunch(),a('rem',-.36),.15);put(whoosh(.4),a('cause',-.14),.1)
for i in range(3):put(click(),a('cause',.08+i*.1),.08)
put(stampS(),a('cause',K['cause']['g']+.04),.42);put(thud(.6),a('cause',K['cause']['g']+.04),.16);put(blip(700),a('send',.27),.10);put(chime(77,1.3),a('send',1.5),.05);put(chime(81,1.3),a('send',1.62),.05)
v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];en=np.sqrt(np.maximum(filt(v**2,0,6),0));dk=1-.5*np.clip(en/.06,0,1);fo=np.clip((T['total']-np.arange(N)/SR)/.5,0,1)
A=np.stack([v+L[:N]*.8+mL[:N]*dk*fo,v+R[:N]*.8+mL[:N]*dk*fo],1);A=np.tanh(A*1.15)/1.15;sf.write('mix.wav',A*.98/max(.98,np.abs(A).max()),SR)
print('music/voice',round(float(np.sqrt(np.mean((mL[:N]*dk)**2))/np.sqrt(np.mean(v[np.abs(v)>.02]**2))),3))
