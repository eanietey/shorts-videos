# ysi005: a ticking spy bass, alarms, one golden moment, a very big towel
A_=[[38,45,50,53],[38,45,50,53],[43,46,50,55],[41,45,48,53]];M_=[0,None,2,None,3,None,2,1,None,0,None,2,None,None,1,None]
def tick(t0,t1,st,g=.06):
    t=t0;i=0
    while t<t1:put(click(),t,g*(1 if i%2 else 1.4));t+=st;i+=1
def siren(t,d,g):
    x=tt(d);f=620+230*np.sign(np.sin(2*np.pi*1.7*x));put(filt(np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/SR)),200,2600)*np.minimum(x/.05,1)*np.minimum((d-x)/.1,1),t,g)
def boomS():x=tt(2.2);return np.tanh(2*(np.sin(2*np.pi*(34*x+90*(1-np.exp(-x*9))/9))*np.exp(-x*2)+filt(nz(2.2),0,1400)*np.exp(-x*3.2)*1.6))
b=e('h2',.03)
for i,m in enumerate((72,76,79,76)):put(chime(m,.8),.02+i*.2,.03)
put(buzz(),b,.22);put(stampS(),b,.4);siren(b+.05,.55,.07)
groove(a('h3',-.1),a('h4',-.15),.34,[[45,48,52,57],[43,47,50,55]],[0,2,3,2,0,2,3,None],1.2)
for i in range(9):put(pop_(.1),a('h3',.02+i*.16),.07,(-1)**i*.6)
siren(a('h3',.0),1.3,.022)
for i in range(3):put(boing(.3),a('h3b',.1+i*.3),.05,(-1)**i*.5)
groove(a('h4',-.1),a('a4',-.12),.44,A_,M_,1);tick(a('h4'),a('a4',-.1),.5,.035)
for i,m in enumerate((79,83,79)):put(chime(m,.5),a('h4',.85+i*.14),.03)
for k in('a1','a3','v1','v3','t3','e4'):put(filt(nz(.09),900,4000),a(k,-.10),.05);put(blip(1500),a(k,-.05),.04)
put(whoosh(.3,300,3000),a('a4',-.12),.12);put(click(),a('a4',.2),.16)
put(stampS(),a('a5',-.05),.3);put(thud(1),a('a5',-.05),.35)
for i,m in enumerate((57,56,55,54)):put(chime(m,1.2),a('a5',.15+i*.18),.05)
groove(a('b1',-.1),a('b4',-.1),.42,A_,M_,1)
for i in range(5):put(pop_(.15),a('b1',-.05+i*.07),.06)
for k,d,n in(('b1a',.25,72),('b1a',1.0,74),('b1b',.25,76),('b2',.2,79)):put(chime(n,.7),a(k,d),.055);put(click(),a(k,d),.14)
put(stampS(),a('b2',.4),.3);put(buzz(),a('b4',-.05),.15);put(stampS(),a('b4',-.05),.35)
x=tt(1.1);put(filt(nz(1.1),150,1800)*np.sin(np.pi*x/1.1),a('b4',.25),.09)
# the wires: only the clock
tick(a('w1',-.1),e('w2'),.5,.10);tick(a('w3'),e('w4'),.36,.10);tick(a('w5'),a('w7',-.3),.24,.10)
t=a('w1',-.1);i=0
while t<a('w7',-.4):bass([38,38,41,40][(i//4)%4],t,.06);t+=.5;i+=1
for k in('w1','w3','w5'):put(nm(filt(nz(.10),2500,9000))*np.exp(-tt(.10)*40),e(k,.0),.22);put(whoosh(.3,400,5000),e(k,.06),.10)
for k in('w2','w4'):put(buzz(),e(k,.02),.2);put(stampS(),e(k,.03),.3)
put(thud(1.2),e('w6',-.02),.3)
put(filt(nz(1.9),200,700)*np.sin(np.pi*tt(1.9)/1.9),a('w7',-.1),.05)
for i in range(3):put(boing(.3),a('w7',.35+i*.62),.045)
groove(a('g1',-.1),a('g5',-.15),.42,[[43,46,50,55],[41,45,48,53]],[0,None,1,2,None,1,0,None],1)
for i in range(5):put(blip(1750),a('g1',.1+i*.42),.03)
for i,m in enumerate((60,64,67,72)):put(chime(m,1.3),a('g3',-.05+i*.07),.05)
put(stampS(),a('g4',.57),.4);put(boing(.5),a('g4',.6),.07);put(blip(2200),a('g4',.75),.08)
put(click(),e('g5',-.06),.4);put(click(),e('g5',.02),.3)
put(stampS(),a('g6',-.06),.45);put(thud(1.4),a('g6',-.06),.4);put(buzz(),a('g6',-.05),.14);tick(a('g6'),a('v1',-.2),.18,.07)
# the vacuum comes
d=a('v4',-.1)-a('v1',-.1);x=tt(d);put(np.tanh(1.5*np.sin(2*np.pi*(70*x+22*x*x/d)))*.4*(x/d)**1.5+filt(nz(d),300,2600)*.5*(x/d)**2,a('v1',-.1),.13)
d=a('t1',-.12)-a('v4',-.1);x=tt(d);put((np.tanh(1.5*np.sin(2*np.pi*118*x))*.35+filt(nz(d),300,3000)*.5)*(.85+.15*np.sin(2*np.pi*2.2*x))*np.minimum((d-x)/.15,1),a('v4',-.1),.13)
put(stampS(),e('v4',-.08),.4)
# peace
for i,m in enumerate((60,64,67,71,74,79)):put(chime(m,2.2),a('t2',.62+i*.08),.05)
W_=[[48,52,55,59],[45,48,52,55],[41,45,48,52],[43,47,50,53]];t=a('t4',-.1);i=0
while t<a('t5',-.2):pluck(W_[(i//8)%4][[0,1,2,3,2,1,2,3][i%8]]+12,t,.045,4);t+=.25;i+=1
for d in(.55,1.65):put(chime(84,.6),a('t4',d),.06)
put(buzz(),a('t4',2.08),.07)
for i,m in enumerate((67,67,67,72,76,79)):put(chime(m,1.1),a('t5',-.08+[0,.12,.24,.36,.52,.68][i]),.07)
x=tt(1.9);put(filt(nz(1.9),700,5000)*(.5+.5*rng.random(int(1.9*SR)//900+1).repeat(900)[:len(x)])*np.sin(np.pi*x/1.9),a('t5',.1),.10)
for i in range(6):put(click(),a('t5',.1+i*.27),.14,(-1)**i*.6)
put(chime(76,.9),a('t6',-.05),.05)
put(buzz(),e('t7'),.18);tick(e('t7'),a('t8',-.1),.14,.10)
T_=e('t8',.48);x=tt(T_-a('t8'));put(np.sin(2*np.pi*(90*x+60*x*x))*(x/x[-1])**2,a('t8'),.10);tick(a('t8'),T_,.16,.11)
put(boomS(),T_,.55);put(punchS(),T_,.5)
for i in range(9):put(squelch(),T_+.35+i*.07,.06,(-1)**i*.5)
put(boing(.9),a('e1',.35),.07);put(boing(.6),a('e1',.8),.05)
x=tt(3);put(filt(nz(3),100,500)*np.sin(np.pi*x/3),a('e1',-.1),.05)
q=e('e3',.02);put(buzz(),q,.24);put(stampS(),q,.4);siren(q+.05,.45,.05);groove(a('e4',-.1),T['total']-.05,.34,A_,M_,1.1);siren(e('e5',.1),1.0,.05)
