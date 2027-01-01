A_=[[48,52,55,60],[45,48,52,57],[41,45,48,53],[43,47,50,55]];M_=[0,None,2,3,None,2,1,None,0,2,None,3,4,None,3,2]
groove(.0,a('h3',-.1),.44,A_,M_,1);groove(a('h4',-.1),a('b1',-.15),.46,A_,M_,1)
B_=[[45,48,52,59],[41,45,48,55]];t=a('b1');i=0
while t<a('x0',-.3):pluck(B_[(i//8)%2][[0,2,3,2,1,2,3,2][i%8]]+12,t,.030,5);t+=.36;i+=1
groove(a('x1',-.1),e('x6',-.1),.36,[[45,48,52,57],[41,45,48,53],[43,47,50,55],[40,44,47,52]],[0,0,2,None,3,2,None,1],1.15)
t=a('n1');i=0
while t<a('n5',-.2):pluck([[41,45,48,52],[43,47,50,53]][(i//8)%2][[0,1,2,3,2,1,2,3][i%8]]+12,t,.036,5);t+=.30;i+=1
groove(a('n5',-.1),e('e1'),.42,A_,M_,.9);groove(a('e2',-.1),T['total']-.1,.44,A_,M_,1.05)
# effects
for i in range(4):put(whoosh(.5,500,5000),.15+i*.6,.035,(-1)**i*.5);put(pop_(.5),.55+i*.6,.05,(-1)**i*.5)
n_=e('h2');
for i in range(11):put(click(),n_*i/11.02,.05)
put(buzz(),e('h2',-.02),.20);put(stampS(),e('h2',-.02),.34)
put(whoosh(.45),a('h3',-.15),.14);put(thud(.5),a('h3',.2),.16);put(flip(),a('h3',.28),.25);put(flip(),a('h3',.46),.3)
put(chime(79,.9),a('h3b',.25),.07);put(chime(84,1.1),a('h3b',.37),.07)
for k in('h4','r1','r2','r3','r4'):put(whoosh(.35,300,3000),a(k,-.18),.12);put(click(),a(k,.12),.12)
for k in('r1w','r2m','r4m'):
    pass
for k in('r1w','r2w','r4w'):put(buzz(),e(k,.06),.13);put(stampS(),e(k,.08),.34)
put(boing(.6),a('r4',1.05),.12)
for i in range(7):put(click(),a('b1',.2+i*1.0),.03)
put(blip(1500),a('b7',.1),.06);put(blip(1900),a('b7',.25),.05)
put(whoosh(.5),a('x0',-.15),.12)
for i in range(3):put(bell(1.2),a('x0',K['x0']['d']+.02+i*.13),.06)
for i,k in enumerate(['x1','x2','x3','x4','x7','x8','x5']):put(whoosh(.16,500,4000),e(k,-.22),.13);put(punchS(),e(k,-.10),.36,(-1)**i*.25)
put(whoosh(.2,400,4000),e('x6',-.26),.16);put(punchS(),e('x6',-.10),.5);put(thud(.8),e('x6',.28),.34)
for i in range(3):put(bell(1.3),e('x6',.30+i*.14),.06)
for i in range(3):put(bell(1.0),a('x4n',-.02+i*.12),.035)
put(whoosh(.4,800,5000),a('n1',-.1),.10)
for i in range(3):put(nm(filt(nz(.28),2500,9000))*np.sin(np.pi*tt(.28)/.28),a('n1',.5+i*.12),.03)
put(chime(81,.8),a('n2',K['n2']['d']*.62),.06);put(boing(.5),a('n4',.0),.07)
f1=a('n5',K['n5']['g']);put(flip(),f1,.3);put(flip(),f1+.2,.3)
for i,m in enumerate((72,76,79,84)):put(chime(m,1.0),f1+.1+i*.08,.05)
put(pop_(.6),f1+.1,.08)
bz=e('e1');put(buzz(),bz,.24);put(buzz(),bz+.40,.16);put(stampS(),bz+.02,.4);put(thud(.7),bz,.3)
put(whoosh(.4),a('e2',-.15),.12);put(blip(900),a('e2',1.1),.09);put(pop_(.5),a('e2',.3),.05,.4)
