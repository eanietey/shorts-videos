def growl(d=1.2,f=62,g=1):
    x=tt(d); w=f*(1+.25*np.sin(2*np.pi*1.7*x)+.12*np.sin(2*np.pi*5.3*x+1)); ph=2*np.pi*np.cumsum(w)/SR
    y=(np.sin(ph)+.6*np.sin(2*ph+.5)+.45*np.sin(3*ph)+.3*np.sin(5*ph))*(.55+.45*np.sin(2*np.pi*(13+5*np.sin(x*4))*x))
    y+=.5*lowp(rng.normal(0,1,len(x)),420)*(.5+.5*np.sin(2*np.pi*19*x)); return y/np.abs(y).max()*np.sin(np.pi*np.clip(x/d,0,1))**.7*g
put(hit(.5),.0,.2); put(growl(1.5,70),.05,.14)
g=G('quiet',0)+.14; put(ding(74),at('quiet',.3),.04); put(growl(1.5,64),at('quiet',g+1.05),.34); put(hit(.5),at('quiet',g+1.05),.18); bubs(at('quiet',g+1.2),6,.07)
g=G('wrong',0)+.14; put(pop_(520),at('wrong',.72),.14,.3); put(whoosh(.5,300,2200),at('wrong',g-.2),.12); [put(pop_(300+40*(i%4)),at('wrong',g-.05+i*.07),.07,(i%5-2)*.2) for i in range(7)]; put(growl(1.1,58),at('wrong',g+.9),.3)
put(whoosh(1.5,250,1500),at('tube',.0),.12); put(ding(76),at('tube',G('tube',0)+.2),.05); bubs(at('tube',1.9),14,.08); put(pop_(480),at('tube',K['tube']['d']-1.25),.12,-.3); put(pop_(640),at('tube',K['tube']['d']-.65),.12,.3)
g=G('squeeze',0)+.14; p=g+1.25; [put(whoosh(.7,200,900,i%2),at('squeeze',.2+i*.75),.09) for i in range(4)]; bubs(at('squeeze',.3),16,.09); bubs(at('squeeze',g),12,.09); put(hit(.5),at('squeeze',p),.2); [put(ding(50+(i%3)*4),at('squeeze',p+.1+i*.28),.07,(-1)**i*.4) for i in range(5)]
g=G('where',0)+.14; put(growl(.9,72),at('where',.2),.16); put(whoosh(.5,300,2000),at('where',g+.5),.11); put(growl(1.3,60),at('where',g+.95),.22); put(ding(79),at('where',g+.8),.05)
g=G('loud',0)+.14; put(pop_(420),at('loud',.1),.11,-.4); put(pop_(560),at('loud',.3),.11,.4); put(growl(1.0,66),at('loud',.7),.14,.4); put(growl(1.3,62),at('loud',g+.2),.3,.4); put(lowp(growl(.9,62),160),at('loud',g+1.0),.12,-.5)
g=G('sweep',1)+.14; put(hit(.3),at('sweep',.05),.2); put(ding(72),at('sweep',.35),.05); [put(whoosh(.34,900,5000,i%2),at('sweep',g+.1+i*.36),.13,-.4+i*.12) for i in range(8)]; [put(ding(84+i*3),at('sweep',g+.9+i*.4),.03,-.3) for i in range(4)]
g=G('again',0)+.14; [put(pop_(900 if i%2 else 700),at('again',.3+i*.25),.06) for i in range(9)]; put(ding(69),at('again',2.35),.07); put(whoosh(.4,300,2500),at('again',g-.15),.11); put(ding(76),at('again',g+.25),.06); [put(whoosh(.3,900,4500,i%2),at('again',g+.3+i*.42),.07,.4) for i in range(4)]
put(pop_(540),at('brain',.9),.12,.3); [put(pop_(620+60*(i%3)),at('brain',.3+i*.45),.06,(.5-i*.1)) for i in range(9)]; put(ding(66),at('brain',K['brain']['d']-.55),.08); put(pop_(440),at('brain',K['brain']['d']-.55),.12)
g=G('name',0)+.14; put(ding(69),at('name',.2),.06); put(growl(1.6,46),at('name',g-.1),.3); put(hit(.9),at('name',g-.1),.34); put(ding(74),at('name',g+1.5),.06)
put(ding(78),at('safe',.5),.06); [put(heart(),at('safe',.15+i*.8),.2) for i in range(2)]; put(whoosh(.4,300,2000),at('safe',G('safe',0)),.1); put(ding(71),at('safe',G('safe',0)+1.1),.06)
g=G('last',0)+.14; put(ding(67),at('last',.85),.06); put(whoosh(.45,300,2600),at('last',g-.1),.14); put(hit(.4),at('last',g+.2),.16); bubs(at('last',g+.2),8,.06); [put(whoosh(.3,900,4500,i%2),at('last',g+.3+i*.42),.07,(i%3-1)*.4) for i in range(5)]
