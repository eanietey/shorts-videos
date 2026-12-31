put(hit(.5),.0,.2); [put(pop_(560+70*(i%4)),.15+i*.24,.05,(-1)**i*.4) for i in range(8)]
g=G('cringe',0); put(pop_(640),at('cringe',.3),.12); put(whoosh(.4,300,2200),at('cringe',g-.1),.13); put(ding(74),at('cringe',g+.45),.05,.3)
put(hit(.5),at('truth',.05),.22); [put(pop_(460+80*i),at('truth',G('truth',0)+.4+i*.3),.13,(-.4,.4,0)[i]) for i in range(3)]
g=G('two',1); put(whoosh(.8,400,3000),at('two',g+.5),.12,.4); put(whoosh(.7,200,1200),at('two',g+1.2),.14); put(pop_(620),at('two',g+.8),.1,.4); put(pop_(480),at('two',g+1.4),.1)
put(whoosh(1.2,700,4500),at('air',.1),.09,-.3); put(ding(76),at('air',G('air',0)),.06,.3)
g=G('bone',0); put(hit(.7),at('bone',.9),.25); [put(hit(.25),at('bone',g+i*.17),.12,(-1)**i*.3) for i in range(9)]; put(whoosh(.8,250,1600),at('bone',g+1.6),.13); put(ding(81),at('bone',g+2.1),.06)
put(whoosh(.9,120,600),at('deep',.9),.2); put(hit(1.0),at('deep',1.7),.3); g=G('deep',1); put(hit(.6),at('deep',g-.05),.28); [put(ding(n),at('deep',g+.5+i*.16),.045,(i-1)*.4) for i,n in enumerate((62,65,69))]
put(whoosh(.6,500,3500),at('phone',.2),.09,-.3); [put(pop_(300),at('phone',.8+i*.44),.12,-.2) for i in range(3)]; g=G('phone',0); put(whoosh(.8,700,6000),at('phone',g+.9),.12); put(ding(93),at('phone',g+1.6),.04)
g=G('new',0); put(pop_(520),at('new',g+.25),.13); put(whoosh(.45,300,2500),at('new',G('new',-1)),.13,.3); put(pop_(420),at('new',G('new',-1)+.5),.13,.4)
[put(pop_(440+40*i),at('study',.05+i*.07),.07,(i%3-1)*.4) for i in range(9)]; g=G('study',-1); put(whoosh(.6,300,2000),at('study',g+.9),.12); put(ding(79),at('study',g+1.3),.06)
put(whoosh(.5,250,1500),at('nice',.45),.12,-.3); put(heart(),at('nice',.8),.3,-.2); put(pop_(520),at('nice',1.4),.1,.4); put(ding(81),at('nice',G('nice',-1)+.2),.06); put(ding(86),at('nice',G('nice',-1)+.32),.05)
put(whoosh(.5,200,1500,0),at('try',.2),.13); a_=.95; b_=G('try',-1); x=tt(b_-a_+.5); put((np.sin(2*np.pi*110*x+.25*np.sin(2*np.pi*5*x))+.5*np.sin(2*np.pi*220*x))*np.sin(np.pi*x/x[-1])**.6,at('try',a_),.07); put(hit(.9),at('try',G('try',0)+.1),.25)
