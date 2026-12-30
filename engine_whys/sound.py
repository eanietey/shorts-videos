import numpy as np, soundfile as sf, json
SR=48000; T=json.load(open('time.json')); N=int(T['total']*SR); K={l['s']:l for l in T['lines']}; at=lambda k,u=0:max(0,K[k]['t']-.14)+u
rng=np.random.default_rng(4); L=np.zeros(N+SR*4); R=L.copy(); tt=lambda d:np.arange(int(d*SR))/SR
def put(x,t,g=1,p=0):
    i=int(t*SR); L[i:i+len(x)]+=x*g*(1-max(0,p)); R[i:i+len(x)]+=x*g*(1+min(0,p))
def lowp(x,f):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**4),len(x))
f0=lambda m:440*2**((m-69)/12)
# music: warm pad and soft plucks, D minor to F, 92 bpm
beat=60/92; bar=4*beat; ch=[[50,57,62,65,69],[46,58,62,65,70],[53,57,60,65,69],[48,55,60,64,67]]; t=0;b=0
mL=np.zeros(N+SR*6); mR=mL.copy()
def m(x,t,g,p=0):
    i=int(t*SR)
    if i+len(x)<len(mL): mL[i:i+len(x)]+=x*g*(1-max(0,p)); mR[i:i+len(x)]+=x*g*(1+min(0,p))
while t<T['total']:
    c=ch[b%4]; x=tt(bar*1.25); e=np.minimum(x/.5,1)*np.minimum((x[-1]-x)/.8,1)
    for j,n in enumerate(c): m(e*(np.sin(2*np.pi*f0(n)*x)+.35*np.sin(2*np.pi*f0(n)*1.004*x)+.18*np.sin(4*np.pi*f0(n)*x)),t,.028,(j-2)*.2)
    for j,s in enumerate([0,2,4,1,3,2,4,3]):
        x=tt(1.3); n=f0(c[s]+12); m(np.exp(-x*4.2)*(np.sin(2*np.pi*n*x)+.3*np.sin(4*np.pi*n*x)*np.exp(-x*6))*np.minimum(x/.004,1),t+j*beat/2,.05 if j%4 else .07,(-1)**j*.35)
    x=tt(.5)
    for j in(0,2): m(np.sin(2*np.pi*(48*x+18*(1-np.exp(-x*22))/22*3))*np.exp(-x*9),t+j*beat,.13)
    t+=bar;b+=1
E=np.ones(len(mL)); g=np.arange(len(mL))/SR
quiet=lambda a,b,v:np.clip(np.minimum((g-a)/.15,(b-g)/.5),0,1)*(1-v)
for a,b_,v in[(at('squeeze',5.6),at('squeeze',7.0),.4),(at('tire',0),at('tire',1.6),.35)]: E*=1-quiet(a,b_,v)
E*=np.clip((T['total']-g)/1.0,0,1); mL*=E; mR*=E
# effects
def whoosh(d=.6,lo=300,hi=3000,up=1):
    x=tt(d); n=rng.normal(0,1,len(x)); a=lowp(n,lo); b=lowp(n,hi); f=x/d if up else 1-x/d; y=a*(1-f)+b*f*.6; return y/np.abs(y).max()*np.sin(np.pi*x/d)**1.6
def hit(d=.9): x=tt(d); return np.sin(2*np.pi*(42*x+70*(1-np.exp(-x*18))/18))*np.exp(-x*5)+lowp(rng.normal(0,1,len(x)),1800)*np.exp(-x*26)*.8
def pop_(f=520): x=tt(.16); return np.sin(2*np.pi*(f*x+f*2.2*x*x*2))*np.exp(-x*26)
def zap(d=.5): x=tt(d); return np.sign(np.sin(2*np.pi*(90+60*np.sin(x*190))*x))*(rng.random(len(x)//400+1).repeat(400)[:len(x)]>.45)*np.exp(-x*5)*.5+rng.normal(0,.35,len(x))*np.exp(-x*9)
def ding(n=81): x=tt(1.4); return (np.sin(2*np.pi*f0(n)*x)+.4*np.sin(2*np.pi*f0(n)*2.76*x)*np.exp(-x*7))*np.exp(-x*3.4)
def heart(): x=tt(.5); p=lambda s:np.where(x>s,np.sin(2*np.pi*52*(x-s))*np.exp(-np.clip(x-s,0,9)*17),0); return p(0)+.7*p(.17)

def bubs(t,n,g=.06):
    for i in range(n): put(pop_(380+rng.random()*420),t+rng.random()*1.6,g*(.5+rng.random()),rng.uniform(-.5,.5))
G=lambda k,i,j=1:K[k]['gaps'][i][j]
put(whoosh(.5,300,2500),.0,.16); bubs(.2,9); 
for i in range(4): put(pop_(420*2**(i*2/12)),.75+i*.14,.11,(i-1.5)*.3)
put(whoosh(1.6,250,1200),at('wrong',1.2),.10); put(hit(.7),at('wrong',G('wrong',-1)+.1),.34)
put(ding(76),at('clue',.05),.07); bubs(at('clue',.6),7,.04); put(zap(.25),at('clue',G('clue',0)+.55),.09); put(ding(81),at('clue',G('clue',0)+1.05),.05)
put(whoosh(1.0,400,4000),at('nerve',G('nerve',0)-.3),.13); put(hit(.6),at('nerve',G('nerve',0)),.2)
bubs(at('pore',.7),10,.06); put(pop_(520),at('pore',1.0),.11); put(pop_(600),at('pore',3.2),.11); put(zap(.5),at('pore',G('pore',-1)),.08); put(ding(83),at('pore',G('pore',-1)+.05),.06)
put(whoosh(2.6,200,900,0),at('squeeze',1.8),.18); [put(heart(),at('squeeze',.1+i*.75),.32) for i in range(5)]; put(hit(.8),at('squeeze',G('squeeze',2)-.05),.38)
put(ding(69),at('tire',.1),.06); put(pop_(520),at('tire',G('tire',0)+.3),.13); put(whoosh(.7,300,2200),at('tire',G('tire',2,0)-1.2),.13); put(whoosh(2.4,900,5000),at('tire',G('tire',2)),.05)
n=0
while .7+(n+1)/3.0<4.2 and n<8: put(pop_(700+40*n),at('marble',.7+n/3.0+.2),.09,.4); n+=1
put(ding(79),at('marble',3.45),.06); put(pop_(560),at('argue',.02),.13,-.4); put(pop_(420),at('argue',.55),.13,.4); put(ding(70),at('argue',G('argue',0)+.1),.05)
g_=G('same',0); put(pop_(600),at('same',g_+.1),.11); put(whoosh(1.0,300,2000),at('same',g_+1.7),.11); put(ding(81),at('same',g_+2.6),.08); put(ding(86),at('same',g_+2.7),.05)
put(whoosh(.9,300,1500),at('dry',.1),.13); put(ding(76),at('dry',1.9),.05); bubs(at('dry',4.3),6,.05); F=K['follow']['t']; e=at('end')
put(whoosh(.36,400,3000),e+.03,.12); put(hit(.35),e+.4,.2); put(ding(74),e+.55,.05); put(ding(81),e+.63,.04)
put(pop_(520),F-.06,.13); put(pop_(760),F+.62,.13); put(ding(86),F+.64,.05)
v,_=sf.read('voice.wav'); v=v[:N]; v=np.pad(v,(0,N-len(v)))
env=np.sqrt(np.maximum(lowp(v**2,6),0)); duck=1-.45*np.clip(env/.06,0,1)
A=np.stack([v+L[:N]*.75+mL[:N]*duck*.8, v+R[:N]*.75+mR[:N]*duck*.8],1); A=np.tanh(A*1.15)/1.15
sf.write('mix.wav',A*.98/max(.98,np.abs(A).max()),SR)
