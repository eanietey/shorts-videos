# ysi003: a light hallway tune, then a desert one, tuned low for the lab, warm at the end
A_=[[50,54,57,61],[47,50,54,57],[43,47,50,54],[45,49,52,55]];M_=[0,None,2,None,3,2,None,1,0,None,2,3,None,2,None,None]
D_=[[45,46,49,52],[45,48,50,53],[43,46,50,53],[45,46,49,52]];MD=[0,1,2,None,1,0,None,3,2,1,None,0,1,None,2,None]
z=e('h2',.04)
groove(0,z,.42,A_,M_,1)
groove(a('h3',-.1),a('s4',-.15),.48,D_,MD,1)
t=a('s4')
while t<a('s5',-.15):pluck(69,t,.03,12);t+=.22
groove(a('f0',-.1),a('f3',-.1),.44,A_,M_,.9)
groove(a('c0',-.1),a('d0',-.2),.52,[[38,45,50,53],[36,43,48,51]],[0,None,None,2,None,1,None,None],1)
t=a('d0');i=0
while t<a('l0',-.1):pluck([57,60,64,67,64,60][i%6]+12,t,.028,7);t+=.24;i+=1
t=a('l0')
while t<a('l1',-.55):bass(38,t,.06);hat_(t+.15,.015);t+=.30
groove(a('p1',-.1),a('q5',-.15),.40,A_,M_,1.05)
groove(a('r1',-.1),a('r4',-.15),.34,[[45,49,52,55],[50,54,57,61]],[0,2,3,2,None,1,3,None],1.1)
t=a('r4');i=0
while t<a('e1',-.25):pluck([50,57,62,66,69,66,62,57][i%8]+(0 if i<16 else 0),t,.045,4);t+=.27;i+=1
groove(a('e1',-.1),T['total']-.05,.42,A_,M_,1.05)
# effects
for i in range(3):put(flip(),.1+i*.22,.08,-.4)
put(whoosh(.18,400,5000),z-.05,.15);put(thud(.8),z+.06,.5);put(stampS(),z+.06,.4)
for i in range(14):put(click(),z+.14+i*.035,.06)
put(whoosh(.7,300,3500),z+.1,.16)
put(thud(.5),a('h3',.1),.2);put(chime(57,1.6),a('h3',-.05),.06)
for i in range(4):put(chime(91+i*2,.5),a('h4',-.05+i*.07),.03,.3)
for i in range(3):put(flip(),a('h5',i*.22),.16)
for i in range(6):put(crunch(),a('s0',.1+i*.38),.07,(-1)**i*.5)
for k,m in(('s1',72),('s2',76),('s3',79)):
    put(whoosh(.45,250,2000),a(k,-.3),.14);put(thud(.4),a(k,.05),.22)
    for i in range(4):put(click(),a(k,.2+i*.07),.10)
    put(chime(m,.8),a(k,.18),.05)
put(boing(.6),a('s4',.02),.09);put(stampS(),a('s5',-.04),.2);put(whoosh(.3),a('s5',.2),.08,-.6)
for i in range(5):put(squelch(),a('f1',.15+i*.12),.10)
put(blip(900),a('f0',.1),.07);put(boing(.5),a('f3',.02),.08)
for k in('c1','c2'):
    for i in range(7):put(filt(nz(.10),1200,5000)*np.exp(-tt(.10)*18),a(k,.05+i*.16),.05,(-1)**i*.3)
put(thud(.6),a('c0',-.1),.22);put(thud(.5),a('c4',-.05),.3);put(crunch(),a('c4',-.05),.08)
for i in range(16):put(blip(700+i*70),a('d0',.1+i*.075),.035)
for i,m in enumerate((72,76,79,84)):put(chime(m,1.0),a('d1',.05+i*.08),.05)
put(whoosh(.35),a('d2',-.12),.10);put(pop_(.4),a('d2',.55),.06)
for i in range(4):put(crunch(),a('d3',.05+i*.25),.10)
q=a('l1',-.12);i=0;t=a('l0',.3)
while t<q-.1:put(filt(nz(.2),1500,7000)*np.sin(np.pi*tt(.2)/.2),t,.035,(-1)**i*.5);t+=.24;i+=1
put(whoosh(.3,400,5000),q-.15,.14);put(stampS(),q+.18,.45);put(buzz(),q+.18,.18);put(thud(.8),q+.18,.3)
put(pop_(.4),a('p2',.28),.07);put(boing(.7),a('p3',.05),.10)
put(flip(),a('q1',.05),.25);put(flip(),a('q2',-.05),.3);put(chime(84,1),a('q2',.15),.06);put(stampS(),a('q2',.48),.35)
for i in range(4):put(blip(500+i*140),a('q3',.0+i*.1),.05)
put(buzz(),a('q3',.45),.08)
x=tt(.9);put(np.sin(2*np.pi*(520*x-170*x*x))*np.exp(-x*1.5)*(1+.3*np.sin(50*x)),a('q6',.1),.05);put(pop_(.4),a('q6',-.05),.07);put(stampS(),a('q8',.14),.35)
put(whoosh(.25),a('q5',.0),.10);put(pop_(.3),a('q5',.45),.07)
for i in range(12):put(click(),a('r1',.03+i*.055),.09)
put(bell(1.2),a('r1',.75),.08)
for i in range(6):put(thud(.25),a('r1',.2+i*.33),.14,(-1)**i*.4)
put(whoosh(.3),a('r2',-.15),.14);put(stampS(),a('r3',.0),.25)
for i in range(5):put(click(),a('r4',.1+i*.25),.07)
put(whoosh(.9,300,3000),a('r4',1.1),.16)
for i,m in enumerate((74,78,81,86)):put(chime(m,1.5),a('r5',.05+i*.12),.05)
put(thud(.4),a('r5',.45),.18);put(stampS(),a('r5',1.53),.35)
put(whoosh(.4),a('e1',-.15),.12);put(pop_(.4),a('e1',.9),.06)
