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
put(whoosh(.9,300,1500),at('dry',.1),.13); put(ding(76),at('dry',1.9),.05); bubs(at('dry',4.3),6,.05); 