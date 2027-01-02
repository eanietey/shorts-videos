bell=lambda n,g=1:(lambda x:g*(np.sin(2*np.pi*f0(n)*x)+.45*np.sin(4*np.pi*f0(n)*x)*np.exp(-x*5))*np.exp(-x*4.5)*np.minimum(x/.003,1))(tt(1.0))
def rise(t,ns,g,st=.07):
    for i,n in enumerate(ns): put(bell(n),t+i*st,g,(-1)**i*.35)
def shiver(t,n,g=.05):
    for i in range(n): put(pop_(700+900*i/n),t+i*.035,g,(i/n-.5)*1.2)
def choir_(t,d,ns,g):
    x=tt(d); e=np.minimum(x/.25,1)*np.minimum((d-x)/.35,1)
    for j,n in enumerate(ns):
        v=1+.006*np.sin(2*np.pi*5.2*x+j); p=2*np.pi*f0(n)*np.cumsum(v)/SR
        put(e*(np.sin(p)+.5*np.sin(2*p)+.28*np.sin(3*p)+.12*np.sin(4*p)),t,g,(j/(len(ns)-1)-.5)*1.2)
def siren(t,d,g):
    x=tt(d); p=2*np.pi*np.cumsum(620+190*np.sign(np.sin(2*np.pi*2.6*x)))/SR; put(lowp(np.sin(p)+.3*np.sin(3*p),2600)*np.minimum(x/.03,1)*np.minimum((d-x)/.1,1),t,g)
put(hit(.5),0,.2); rise(.05,[62,65,69,74,77,81],.08); shiver(.15,24,.05); put(whoosh(.9,300,3000),.05,.08)
g=G('feel',0)-.11; put(lowp(rng.normal(0,1,int(2*SR)),150)*np.hanning(int(2*SR))*3,at('feel',0),.07); rise(at('feel',.3),[74,77,81,77,79,76,74],.05,.2); put(hit(.9),at('feel',g),.4); choir_(at('feel',g),1.5,[62,69,74,77],.03); shiver(at('feel',G('feel',-1)-.1),26,.06)
g=G('wrong',0)+.04; put(whoosh(.6,250,1800),at('wrong',.1),.12); put(ding(81),at('wrong',.3),.05); [put(pop_(460+90*i),at('wrong',g+.08+i*.09),.16,(i-1)*.5) for i in range(3)]; put(pop_(300),at('wrong',g+1.0),.12)
g=G('muscle',0)+.14; put(pop_(560),at('muscle',.3),.1,.3); put(pop_(480),at('muscle',.9),.12,.3); put(whoosh(.7,200,1500),at('muscle',g),.16); put(hit(.4),at('muscle',g+.5),.25); put(ding(79),at('muscle',g+.8),.05,-.3)
put(whoosh(1.6,250,1500),at('fur',0),.08); put(ding(76),at('fur',1.55),.05); put(hit(.7),at('fur',3.5),.3); put(whoosh(.35,800,6000),at('fur',3.45),.2); [put(pop_(900+70*i),at('fur',3.6+i*.03),.06,(-1)**i*.5) for i in range(8)]
g=G('guess',0)+.04; h=G('guess',-2)+.04; put(rng.normal(0,1,2400)*np.exp(-np.arange(2400)/500),at('guess',.55),.1); put(rng.normal(0,1,2400)*np.exp(-np.arange(2400)/500),at('guess',g+.45),.1); put(ding(74),at('guess',g+.2),.05); put(whoosh(.5,300,2500),at('guess',h-.2),.13); rise(at('guess',h+.2),[74,78,81,86,81,78,74,78,81],.045,.22)
g=G('choir',0)+.06; h=G('choir',1)+.09; [put(hit(.2),at('choir',.05+i*.24),.12,(-1)**i*.3) for i in range(4)]; choir_(at('choir',.5),h-.5,[57,62,65,69,74,77],.03); put(hit(.6),at('choir',g+.05),.35); siren(at('choir',h),2.4,.045); put(hit(.9),at('choir',h),.35)
g=G('relief',-1)+.02; h=G('relief',0)+.04; put(pop_(900),at('relief',.15),.08); put(ding(69),at('relief',h+.1),.06); put(pop_(520),at('relief',h+.3),.12,.4); put(hit(.6),at('relief',g),.3); rise(at('relief',g+.05),[74,78,81,86,90,86,81,86],.07,.12)
g=G('scan',0)+.04; h=G('scan',1)+.04; put(whoosh(1.9,150,700),at('scan',.1),.1); [put(pop_(220),at('scan',.3+i*.3),.07,.3) for i in range(9)]; put(whoosh(.5,300,2600),at('scan',g-.2),.12); put(hit(.8),at('scan',h),.32); rise(at('scan',h+.05),[69,74,77,81,86,89],.07); bubs(at('scan',h+.3),14,.07)
g=G('before',-1)+.04; [put(pop_(330+12*i),at('before',.1+i*.16),.07,(i/20-.5)*.8) for i in range(int(g/.16))]; put(ding(79),at('before',1.1),.05); put(ding(86),at('before',g+.05),.07); put(whoosh(.6,300,4000),at('before',g+.1),.14)
g=G('who',0)+.04; h=G('who',-1)-.01; shiver(at('who',.05),12,.05); put(pop_(260),at('who',.6),.13,.5); put(pop_(420),at('who',g+.15),.12); put(whoosh(.5,300,2500),at('who',h-.2),.14); rise(at('who',h+.1),[62,69,74,77,81],.05,.1)
g=G('try',0)+.04; put(hit(.35),at('try',.62),.35); put(pop_(380),at('try',.65),.16); rise(at('try',.7),[62,69,74,77,81,86,89],.07,.1); shiver(at('try',g+.1),24,.055); [put(pop_(500+90*i),at('try',g+.28+i*.1),.14,(i-1)*.4) for i in range(3)]
