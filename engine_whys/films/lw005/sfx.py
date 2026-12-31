put(whoosh(.5,300,2200),.0,.12); put(hit(.5),.05,.2); put(pop_(420),.75,.12,.3); put(ding(70),1.05,.05)
g=G('stand',0)+.1; f=G('stand',1)+.75
[put(pop_(210+20*(i%2)),at('stand',g+.2+i*.34),.12,-.5+i*.2) for i in range(5)]; put(hit(.7),at('stand',f+.05),.32); put(ding(64),at('stand',f+.15),.05); put(whoosh(.5,500,2600),at('stand',f+.4),.07,.4); put(pop_(760),at('stand',f+.95),.1)
put(whoosh(.6,250,1300),at('drawer',.35),.14); put(hit(.3),at('drawer',.98),.14); put(pop_(540),at('drawer',G('drawer',0)+.4),.13,.3)
put(ding(62),at('wrong',.9),.06); g=G('wrong',0)+.1; put(whoosh(.4,300,2500),at('wrong',g),.12); [put(ding(n),at('wrong',g+.75+i*.24),.035,.4) for i,n in enumerate((81,84,83,86))]
g=G('study',0)+.14; put(pop_(600),at('study',g+.35),.12,-.4); put(hit(.3),at('study',g+.85),.15); g=G('study',1)+.14; [put(ding(76+i*4),at('study',g+.05+i*.1),.05) for i in range(4)]
g=G('result',0)+.14; put(whoosh(1.6,250,1100),at('result',.1),.07); put(hit(.4),at('result',g),.2); put(zap(.4),at('result',g+.45),.05); put(pop_(330),at('result',G('result',1)+.7),.13,.3); put(ding(61),at('result',G('result',1)+1.35),.06)
put(whoosh(1.8,300,1500),at('cut',.3),.07); put(ding(76),at('cut',2.0),.05); g=K['cut']['d']-.25; put(whoosh(.35,300,2600),at('cut',g-.33),.1); put(hit(.5),at('cut',g),.42); put(pop_(900),at('cut',g),.2)
[put(hit(.3),at('pack',a+.55),.16,p) for a,p in((.1,-.3),(.5,.3),(.9,-.1))]; g=G('pack',0)+.14; put(ding(83),at('pack',g),.06); put(whoosh(.6,1500,300,0),at('pack',g+1.75),.1); put(hit(.35),at('pack',g+2.4),.2); put(whoosh(.45,400,3200),at('pack',K['pack']['d']-.35),.1)
[put(pop_(210+20*(i%2)),at('back',.2+i*.3),.1,.4-i*.25) for i in range(4)]; g=G('back',0)+.14; [put(pop_(420+70*i),at('back',g+.5+i*.15),.1,.1*i) for i in range(3)]; put(ding(60),at('back',K['back']['d']-.35),.07); put(hit(.4),at('back',K['back']['d']-.35),.18)
put(whoosh(1.6,250,1200),at('same',.2),.08); put(pop_(300),at('same',G('same',1)+.24),.12); g=G('same',2)+.1; [put(pop_(480+70*i),at('same',g+.35+i*.3),.13,(i-2)*.25) for i in range(5)]
put(pop_(520),at('busy',.55),.12,.3); g=G('busy',1)+.14; put(whoosh(.5,300,2000),at('busy',g-.25),.11); put(pop_(640),at('busy',g+.4),.12); [put(pop_(560+60*(i%4)),at('busy',g+.7+i*.16),.05,(-1)**i*.4) for i in range(7)]
[put(pop_(210+20*(i%2)),at('try',.25+i*.34),.1) for i in range(7)]; g=G('try',0)+.14; [put(ding(76+i*5),at('try',a),.08,(i-1)*.5) for i,a in enumerate((g,g+.62,G('try',-1)+.14))]
