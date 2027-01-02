bl=lambda n:(lambda x:(np.sin(2*np.pi*f0(n)*x)+.4*np.sin(4*np.pi*f0(n)*x)*np.exp(-x*6))*np.exp(-x*5)*np.minimum(x/.003,1))(tt(.9))
tick=lambda f=2400:(lambda x:np.sin(2*np.pi*f*x)*np.exp(-x*160)+lowp(rng.normal(0,1,len(x)),5000)*np.exp(-x*240)*.5)(tt(.06))
def ticks(t,d,g=.07,st=.5):
    for i in range(int(d/st)): put(tick(2400 if i%2 else 1800),t+i*st,g,(-1)**i*.25)
def rise(t,ns,g=.07,st=.07):
    for i,n in enumerate(ns): put(bl(n),t+i*st,g,(-1)**i*.35)
def ring(t,d,g=.06):
    x=tt(d); a=.5+.5*np.sign(np.sin(2*np.pi*22*x)); put(lowp(a,300)*(np.sin(2*np.pi*1870*x)+.6*np.sin(2*np.pi*2490*x))*np.minimum((d-x)/.08,1),t,g)
put(hit(.5),0,.2); ticks(.1,2,.1,.25); put(pop_(640),.28,.16); rise(.3,[69,74,81],.06)
b=G('feel',0)-.06; a=b-1.5; put(ding(62),at('feel',.1),.04); [put(pop_(520+120*i),at('feel',a+i*.05),.2,(-1)**i*.4) for i in range(2)]; put(whoosh(.4,300,3000),at('feel',b-.15),.15); put(hit(.5),at('feel',b+.15),.22); ticks(at('feel',b+.5),1.8,.1,.25)
g=G('wrong',0)+.04; rise(at('wrong',.2),[74,78,81,86,90,93],.05,.08); put(whoosh(.35,300,2500),at('wrong',g-.15),.13); [put(pop_(330),at('wrong',g+.24+i*.967),.16,-.3) for i in range(3)]
g=G('clock',0)+.04; put(whoosh(1.6,200,1600),at('clock',.5),.1); rise(at('clock',.6),[74,81],.07); ticks(at('clock',.9),1.5,.08,.25); put(pop_(480),at('clock',g+.1),.15,-.4); put(pop_(620),at('clock',g+.65),.13,.4)
g=G('learn',0)+.04; [put(ding(69+2*i),at('learn',i*.62+.1),.05,(i-2)*.2) for i in range(5)]; put(whoosh(.4,300,2500),at('learn',g-.15),.13); [put(rng.normal(0,1,3600)*np.hanning(3600),at('learn',g+.6+i*.2),.04,.4) for i in range(3)]
g=G('warm',0)+.04; h=K['warm']['d']*.66; put(ding(76),at('warm',.5),.05); put(whoosh(1.2,300,1500,0),at('warm',g+.2),.14); bubs(at('warm',g+.2),9,.08); put(whoosh(1.3,200,2200),at('warm',h),.16); rise(at('warm',h+.2),[62,65,69,74,77],.06,.14)
g=G('study',0)+.04; put(ding(70),at('study',.2),.06); [put(pop_(420+70*i),at('study',.12+i*.12),.11,(i-1)*.5) for i in range(3)]; put(whoosh(.4,300,2500),at('study',g-.15),.13); put(pop_(560),at('study',g+1.15),.16)
g=G('rise',0)+.04; [put(heart(),at('rise',.1+i*.8),.22) for i in range(4)]; bubs(at('rise',.6),12,.07); put(whoosh(.9,250,3500),at('rise',g),.16); rise(at('rise',g+.3),[69,74,77,81,86],.07,.09)
g=G('fool',0)+.04; h=g+.75; put(pop_(560),at('fool',.12),.14); put(whoosh(.4,300,2000),at('fool',K['fool']['d']*.27+.2),.13,.4); ring(at('fool',g-.1),.85,.05); put(hit(.7),at('fool',g-.1),.35); put(whoosh(.5,300,1500,0),at('fool',h-.05),.12); put(ding(57),at('fool',h+.3),.07)
D_=K['count']['d']; [put(bl(69),at('count',i*D_*.24),.13) for i in range(2)]; put(lowp(rng.normal(0,1,int(1.7*SR)),420)*np.hanning(int(1.7*SR))**.5*3,at('count',D_*.62),.11); put(whoosh(1.3,200,2500),at('count',D_*.7),.15)
a=G('doubt',0)+.04; b=G('doubt',1)+.04; put(pop_(500),at('doubt',.4),.11); put(hit(.5),at('doubt',a),.28); put(pop_(640),at('doubt',a+.2),.16,-.5); put(pop_(360),at('doubt',a+.55),.16,.5); put(whoosh(.5,300,2000),at('doubt',b-.2),.12); rise(at('doubt',b+1.2),[62,68,74,80],.07,.13)
put(pop_(420),at('worry',.2),.12); ticks(at('worry',.3),2.4,.07,.2); put(whoosh(1.5,200,900),at('worry',.8),.09,.4); put(pop_(700),at('worry',K['worry']['d']*.52),.12,-.5)
a=G('try',0)+.04; h=G('try',-1)+.04; put(hit(.4),at('try',.05),.2); rise(at('try',.1),[69,74,78],.06); [put(pop_(440+45*i),at('try',a+.2+q*.75+i*.09),.08,(q-.5)*.6) for q in range(2) for i in range(7)]; put(whoosh(.4,300,2500),at('try',h-.15),.13); rise(at('try',h+.15),[74,78,81,86],.07)
