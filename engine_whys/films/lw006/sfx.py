
bell=lambda n,g=1:(lambda x:g*(np.sin(2*np.pi*f0(n)*x)+.45*np.sin(4*np.pi*f0(n)*x)*np.exp(-x*5)+.2*np.sin(2*np.pi*f0(n)*5.4*x)*np.exp(-x*16))*np.exp(-x*5)*np.minimum(x/.003,1))(tt(.9))
riff=[74,77,81,77,79,76,74,72]
def loopy(t,n,g,st=.16,lo=0):
    for i in range(n): put(bell(riff[i%8]-lo),t+i*st,g,(-1)**i*.35)
put(hit(.5),0,.2); loopy(.02,11,.07); put(whoosh(.9,300,2500),.05,.06)
g=G('loop',0)+.14; [put(whoosh(.13,2500,8000,i%2),at('loop',.1+i*.17),.05) for i in range(8)]; put(hit(.3),at('loop',g),.15); loopy(at('loop',g),16,.07)
g=G('you',0)+.14; put(whoosh(.5,300,2200),at('you',g-.3),.12); [put(pop_(420+45*i),at('you',g-.1+i*.06),.09,(i%3-1)*.4) for i in range(10)]; loopy(at('you',g+.9),14,.06); put(ding(81),at('you',g+.9),.05)
g=G('worm',0)+.14; put(whoosh(.45,300,2500),at('worm',.35),.13); put(pop_(640),at('worm',.75),.16); put(hit(.5),at('worm',g+.3),.3); put(pop_(300),at('worm',g+.3),.12)
g=G('mute',0)+.14; loopy(at('mute',.05),int((g+.25)/.16),.09); put(hit(.8),at('mute',g+.35),.3); [put(ding(50+(i%4)*5),at('mute',g+.85+i*.05),.03,(-1)**i*.5) for i in range(6)]
g=G('fill',0)+.14; put(whoosh(.8,250,1600),at('fill',.9),.13); loopy(at('fill',1.2),22,.055,.16,12)
a=G('idle',0)+.04; b=G('idle',1)+.06; d=G('idle',2)+.06; put(whoosh(1.3,200,900),at('idle',.0),.1); put(pop_(600),at('idle',1.45),.14); put(ding(76),at('idle',1.5),.04); [put(hit(.35),at('idle',u),.2) for u in(a,b,d)]; put(lowp(rng.normal(0,1,int(.8*SR)),5000)*np.hanning(int(.8*SR)),at('idle',a),.06); put(lowp(rng.normal(0,1,int(.8*SR)),160)*np.hanning(int(.8*SR))*3,at('idle',b),.09); bubs(at('idle',d),9,.08); [put(ding(88+i*3),at('idle',d+.2+i*.25),.03) for i in range(3)]
g=G('sticky',0)+.14; [put(pop_(230+40*(i%3)),at('sticky',.2+i*.3),.13,(i%3-1)*.4) for i in range(4)]; put(whoosh(.5,400,4000),at('sticky',g-.2),.14); [put(pop_(300 if i%2 else 380),at('sticky',g+i*.165),.07,(-1)**i*.3) for i in range(13)]
g=G('shape',-1)+.14; TW=[0,0,7,7,9,9,7,5,5,4,4,2,2,0]; [put(bell(72+n),at('shape',.12+i*.178),.13,(i/13-.5)*.8) for i,n in enumerate(TW)]; put(whoosh(.35,300,3000),at('shape',g+.25),.12); put(bell(88),at('shape',g+.4),.13,.4); put(pop_(900),at('shape',g+.4),.1,.4)
g=G('why',0)+.14; loopy(at('why',0),16,.05); [put(pop_(420+90*i),at('why',g+.2+i*.07),.13,(i-1)*.5) for i in range(3)]
e=K['full']['d']-.55; loopy(at('full',.1),int(e/.16),.06); put(hit(.4),at('full',e),.22); put(pop_(700),at('full',e),.14); [put(ding(n),at('full',e+.05+i*.07),.05) for i,n in enumerate((74,78,81,86))]
g=G('gum',0)+.14; e=K['gum']['d']-1.05; [put(pop_(260+30*(i%2)),at('gum',.3+i*.39),.08) for i in range(3)]; put(whoosh(e-g,200,1500),at('gum',g),.08); [put(pop_(760+120*i),at('gum',e+.05+i*.16),.2,(i-1)*.5) for i in range(3)]
g=G('mouth',-1)-.06; loopy(at('mouth',0),int(g/.16),.065); put(hit(.3),at('mouth',g),.14); [put(pop_(230+50*(i%2)),at('mouth',g+.1+i*.35),.12) for i in range(4)]
put(zap(.9),at('last',.3),.02); [put(pop_(200),at('last',.3+i*.16),.07,(-1)**i*.3) for i in range(7)]
put(hit(.8),at('last',1.5),.3); put(whoosh(.5,500,6000),at('last',1.42),.16); q=1.62
for n,l in((72,.75),(72,.25),(74,1),(72,1),(77,1),(76,1.6)): put(bell(n,1.2),at('last',q),.16); put(bell(n-12),at('last',q),.07); q+=l*.3
