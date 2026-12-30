put(hit(.5),.0,.2); put(zap(1.6),.15,.045); [put(pop_(700+60*(i%3)),.2+i*.16,.05,(i%3-1)*.4) for i in range(9)]
g=G('feel',0); put(zap(.5),at('feel',g-.05),.07); [put(pop_(520+80*(i%4)),at('feel',g+.5+i*.2),.08,(-1)**i*.4) for i in range(8)]
g=G('mirror',0); put(whoosh(.5,300,2500),at('mirror',g-.2),.14); put(ding(79),at('mirror',g+.35),.05)
g=G('muscle',0); put(whoosh(1.0,250,1500),at('muscle',g+.2),.13); put(hit(.5),at('muscle',g+1.2),.2)
g=G('nerve',0); [put(ding(74),at('nerve',.2+i*1.05),.04) for i in range(2)]; put(zap(1.8),at('nerve',g+1.0),.12); put(hit(.7),at('nerve',g+1.0),.3)
put(pop_(480),at('tiny',.3),.12); put(zap(1.4),at('tiny',.9),.04); put(ding(67),at('tiny',G('tiny',0)+.6),.05)
put(pop_(600),at('one',.6),.1,-.4); put(pop_(520),at('one',.9),.1,.4)
g=G('one',-1) if G('one',-1)>1.5 else 2; [put(pop_(480+50*i),at('one',g+i*.22),.1,(i-1.5)*.3) for i in range(4)]
put(ding(76),at('name',.3),.06); put(whoosh(1.4,250,1200),at('name',G('name',0)),.13)
put(ding(69),at('why',G('why',0)),.06); [put(pop_(500+90*i),at('why',G('why',-1)+.1+i*.34),.14,(i-1)*.5) for i in range(3)]
[put(hit(.5),at('trig',u),.28) for u in(.0,.58,G('trig',-1))]
put(whoosh(1.2,200,900,0),at('calm',.7),.13); put(ding(72),at('calm',1.1),.05)
[put(whoosh(.8,300,1500,k),at('rest',u),.09) for u,k in((.15,0),(.75,1),(1.5,0))]; put(ding(81),at('rest',2.3),.06)
put(ding(78),at('safe',.35),.06); put(ding(70),at('safe',G('safe',0)+.5),.07)
