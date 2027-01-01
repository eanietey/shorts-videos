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
def boing(d=.8):x=tt(d);return np.sin(2*np.pi*(170*x+3*np.sin(2*np.pi*10*x)*np.exp(-x*3)))*np.exp(-x*5)
def punchS():x=tt(.28);return np.sin(2*np.pi*(58*x+120*(1-np.exp(-x*45))/45))*np.exp(-x*14)*1.1+filt(nz(.28),300,4500)*np.exp(-x*38)*.9
def bell(d=1.5):x=tt(d);return sum(np.sin(2*np.pi*f*x)*np.exp(-x*q)*g for f,q,g in((1180,3,1),(1763,4.5,.6),(2490,7,.4),(590,2.6,.4)))*np.minimum(x/.002,1)
def pop_(d=.5):x=tt(d);return filt(nz(d),200,7000)*np.exp(-x*9)*(rng.random(int(d*SR)//200+1).repeat(200)[:int(d*SR)]>.5)
def flip():x=tt(.09);return nm(filt(nz(.09),700,6000)*np.exp(-x*60))
mL=np.zeros(N+SR*6)
def mu(x,t,g):
    i=int(t*SR);n=min(len(x),len(mL)-i)
    if n>0:mL[i:i+n]+=x[:n]*g
def pluck(n,t,g,q=9):x=tt(.6);mu(np.sin(2*np.pi*f0(n)*x+1.1*np.sin(2*np.pi*f0(n)*2*x)*np.exp(-x*14))*np.exp(-x*q)*np.minimum(x/.003,1),t,g)
def bass(n,t,g):x=tt(.34);mu(np.tanh(1.6*np.sin(2*np.pi*f0(n)*x))*np.exp(-x*6)*np.minimum(x/.004,1),t,g)
def hat_(t,g):x=tt(.05);mu(nm(filt(nz(.05),6000,16000))*np.exp(-x*80),t,g)
def kick(t,g):x=tt(.2);mu(np.sin(2*np.pi*(48*x+70*(1-np.exp(-x*40))/40))*np.exp(-x*15),t,g)
def groove(t0,t1,b,C,mel,g=1,drum=1):
    t=t0;i=0
    while t<t1-.05:
        ch=C[(i//8)%len(C)]
        if i%4==0:bass(ch[0]-12,t,.07*g)
        if drum and i%4==0:kick(t,.10*g)
        if drum and i%2==1:hat_(t,.018*g)
        if mel[i%len(mel)]is not None:pluck(ch[mel[i%len(mel)]%len(ch)]+12+12*(mel[i%len(mel)]//len(ch)),t,.05*g)
        t+=b/2;i+=1
A_=[[48,52,55,60],[45,48,52,57],[41,45,48,53],[43,47,50,55]];M_=[0,None,2,3,None,2,1,None,0,2,None,3,4,None,3,2]
groove(.0,a('h3',-.1),.44,A_,M_,1);groove(a('h4',-.1),a('b1',-.15),.46,A_,M_,1)
B_=[[45,48,52,59],[41,45,48,55]];t=a('b1');i=0
while t<a('x0',-.3):pluck(B_[(i//8)%2][[0,2,3,2,1,2,3,2][i%8]]+12,t,.030,5);t+=.36;i+=1
groove(a('x1',-.1),e('x6',-.1),.36,[[45,48,52,57],[41,45,48,53],[43,47,50,55],[40,44,47,52]],[0,0,2,None,3,2,None,1],1.15)
t=a('n1');i=0
while t<a('n5',-.2):pluck([[41,45,48,52],[43,47,50,53]][(i//8)%2][[0,1,2,3,2,1,2,3][i%8]]+12,t,.036,5);t+=.30;i+=1
groove(a('n5',-.1),e('e1'),.42,A_,M_,.9);groove(a('e2',-.1),T['total']-.1,.44,A_,M_,1.05)
# effects
for i in range(4):put(whoosh(.5,500,5000),.15+i*.6,.035,(-1)**i*.5);put(pop_(.5),.55+i*.6,.05,(-1)**i*.5)
n_=e('h2');
for i in range(11):put(click(),n_*i/11.02,.05)
put(buzz(),e('h2',-.02),.20);put(stampS(),e('h2',-.02),.34)
put(whoosh(.45),a('h3',-.15),.14);put(thud(.5),a('h3',.2),.16);put(flip(),a('h3',.28),.25);put(flip(),a('h3',.46),.3)
put(chime(79,.9),a('h3b',.25),.07);put(chime(84,1.1),a('h3b',.37),.07)
for k in('h4','r1','r2','r3','r4'):put(whoosh(.35,300,3000),a(k,-.18),.12);put(click(),a(k,.12),.12)
for k in('r1w','r2m','r4m'):
    pass
for k in('r1w','r2w','r4w'):put(buzz(),e(k,.06),.13);put(stampS(),e(k,.08),.34)
put(boing(.6),a('r4',1.05),.12)
for i in range(7):put(click(),a('b1',.2+i*1.0),.03)
put(blip(1500),a('b7',.1),.06);put(blip(1900),a('b7',.25),.05)
put(whoosh(.5),a('x0',-.15),.12)
for i in range(3):put(bell(1.2),a('x0',K['x0']['d']+.02+i*.13),.06)
for i,k in enumerate(['x1','x2','x3','x4','x7','x8','x5']):put(whoosh(.16,500,4000),e(k,-.22),.13);put(punchS(),e(k,-.10),.36,(-1)**i*.25)
put(whoosh(.2,400,4000),e('x6',-.26),.16);put(punchS(),e('x6',-.10),.5);put(thud(.8),e('x6',.28),.34)
for i in range(3):put(bell(1.3),e('x6',.30+i*.14),.06)
for i in range(3):put(bell(1.0),a('x4n',-.02+i*.12),.035)
put(whoosh(.4,800,5000),a('n1',-.1),.10)
for i in range(3):put(nm(filt(nz(.28),2500,9000))*np.sin(np.pi*tt(.28)/.28),a('n1',.5+i*.12),.03)
put(chime(81,.8),a('n2',K['n2']['d']*.62),.06);put(boing(.5),a('n4',.0),.07)
f1=a('n5',K['n5']['g']);put(flip(),f1,.3);put(flip(),f1+.2,.3)
for i,m in enumerate((72,76,79,84)):put(chime(m,1.0),f1+.1+i*.08,.05)
put(pop_(.6),f1+.1,.08)
bz=e('e1');put(buzz(),bz,.24);put(buzz(),bz+.40,.16);put(stampS(),bz+.02,.4);put(thud(.7),bz,.3)
put(whoosh(.4),a('e2',-.15),.12);put(blip(900),a('e2',1.1),.09);put(pop_(.5),a('e2',.3),.05,.4)
v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];en=np.sqrt(np.maximum(filt(v**2,0,6),0));dk=1-.5*np.clip(en/.06,0,1);fo=np.clip((T['total']-np.arange(N)/SR)/.5,0,1)
A=np.stack([v+L[:N]*.8+mL[:N]*dk*fo,v+R[:N]*.8+mL[:N]*dk*fo],1);A=np.tanh(A*1.15)/1.15;sf.write('mix.wav',A*.98/max(.98,np.abs(A).max()),SR)
print('music/voice',round(float(np.sqrt(np.mean((mL[:N]*dk)**2))/np.sqrt(np.mean(v[np.abs(v)>.02]**2))),3))
