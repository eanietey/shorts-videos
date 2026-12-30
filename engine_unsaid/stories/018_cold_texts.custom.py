# film 018: that K was typed with a nose
def O(c,col=(1,1,1),w=5): c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INKL);c.set_line_width(w);c.set_line_join(1);c.stroke()
def ln(c,p,w=5,col=INKL): c.new_path();[c.line_to(*z) for z in p];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
def say(c,x,y,rows,size,u,q,out=1,tail=0,col=(1,1,1)):
    if u>q-.05 and out>0: bubble(c,x,y,rows,size,(1,.97,.95) if col!=ROSE else GOLD,PLUM,out,tail,s=back(q,q+.35,u))
def curve(p,q,sag,n=16,wob=0,t=0): return [(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n+sag*4*(i/n)*(1-i/n)+wob*math.sin(i*.8+t*5)*math.sin(i/n*3.14)) for i in range(n+1)]
def rays(c,x,y,r0,r1,n,e,col=DEEP,w=7,a0=-3.0,a1=-.14):
    if e<=0.02: return
    for i in range(n): an=a0+(a1-a0)*i/(n-1);ln(c,[(x+math.cos(an)*r0,y+math.sin(an)*r0),(x+math.cos(an)*(r0+(r1-r0)*e),y+math.sin(an)*(r0+(r1-r0)*e))],w,col)
def fist(c,p,r=13): c.new_path();c.arc(p[0],p[1],r,0,7);c.set_source_rgb(*INKL);c.fill()
def flip(c,x,h,P,t,**k):   # the same person, mirrored: sits facing left
    c.save();c.translate(2*x,0);c.scale(-1,1);o=P_(c,x,h,P,t,**k);c.restore();return {a:((2*x-b[0],b[1]) if isinstance(b,tuple) else b) for a,b in o.items()}
def group(c,a,f):
    if a>.01: c.push_group();f();c.pop_group_to_source();c.paint_with_alpha(min(1,a))
def tip(c,x,an,f):   # the whole body tilts around the feet
    c.save();c.translate(x,GY);c.rotate(an);c.translate(-x,-GY);o=f();c.restore();s,k=math.sin(an),math.cos(an);return {a:((x+(b[0]-x)*k-(b[1]-GY)*s,GY+(b[0]-x)*s+(b[1]-GY)*k) if isinstance(b,tuple) else b) for a,b in o.items()}
def bz(c,p0,p1,p2,p3,w,col=INKL): c.new_path();c.move_to(*p0);c.curve_to(*p1,*p2,*p3);c.set_line_width(w);c.set_line_cap(1);c.set_source_rgb(*col);c.stroke()
def dash(c,on=1): c.set_dash([14,12] if on else [])
def tabl(c,x0,x1,y,cl=(1,1,1)): rr(c,x0,y,x1-x0,24,8);O(c,cl,7);[ln(c,[(q,y+24),(q,GY-4)],14) for q in(x0+46,x1-46)]
def clockf(c,x,y,r,h,m):
    c.new_path();c.arc(x,y,r,0,7);O(c,(1,1,1),8)
    for i in range(12): z=i*.5236;ln(c,[(x+math.cos(z)*r*.82,y+math.sin(z)*r*.82),(x+math.cos(z)*r*.92,y+math.sin(z)*r*.92)],5)
    z=-1.5708+m/60*6.2832;ln(c,[(x,y),(x+math.cos(z)*r*.72,y+math.sin(z)*r*.72)],8,DEEP);z=-1.5708+(h+m/60)/12*6.2832;ln(c,[(x,y),(x+math.cos(z)*r*.46,y+math.sin(z)*r*.46)],10)
def wing(c,x,y,s,t,a=1):   # a small kindness, trying to leave unnoticed
    for q in(-1,1): c.save();c.translate(x+q*s*.5,y-s*.1);c.rotate(q*(.4+.35*math.sin(t*22)));c.scale(q*s*.95,s*.42);c.new_path();c.arc(.55,0,.6,0,7);c.restore();O(c,(1,1,1),4)
    heart(c,x,y,s,DEEP,a)
def to(x,h,p,sit=0): return ((p[0]-x)/h,(p[1]-(GY-(.70-.165*sit)*h))/h)
def pop(c,x,y,e,f,rot=0):
    if e>.03: c.save();c.translate(x,y);c.rotate(rot);c.scale(e,e);f();c.restore()
def sofa(c,x0,x1,H_=620):
    y=GY-.235*H_;rr(c,x0,y-190,x1-x0,230,34);O(c,PALE,7);rr(c,x0-20,y+4,x1-x0+40,96,24);O(c,(1,1,1),7);[ln(c,[(q,y+100),(q,GY-4)],14) for q in(x0+20,x1-20)];[(rr(c,q,y-76,54,180,24),O(c,(1,1,1),7)) for q in(x0-44,x1-10)]
def slide(c,s,f):
    if abs(s)<.999: c.save();c.translate(1150*s,0);f();c.restore()
def over(c,b,x,H,hd,bend=1):   # an arm drawn again, in front of what it holds
    s=b['sh'];p=bpts(s,(s[0]+hd[0]*H,s[1]+hd[1]*H),.17*H,bend,.40);ln(c,p,.0205*H);fist(c,p[-1]);return p
def tx(c,x,y,s,size,e=1,col=ROSE,rot=0):   # one chat bubble, centred
    if e<=.03: return
    w=tw(c,s,size,'Uns Sans')+size*1.2;h=size*1.7
    def f():
        rr(c,-w/2,-h/2,w,h,h*.42);O(c,col,6);txt(c,s,0,size*.34,size,INKL,1,'Uns Sans')
    pop(c,x,y,e,f,rot)
def ph(c,x,y,rot=0,s=1): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-26,-48,52,96,10);O(c,(1,1,1),6);ln(c,[(-8,36),(8,36)],5);c.restore()
def sack(c,x,y,w,h):   # a paper shopping bag, bottom at y
    ln(c,[(x+w*.22,y-h+20),(x+w*.42,y-h-120)],34);ln(c,[(x+w*.22,y-h+20),(x+w*.42,y-h-120)],23,ROSE)   # baguette
    [ln(c,[(x+w*.30+i*10,y-h-40-i*26),(x+w*.38+i*10,y-h-32-i*26)],5) for i in range(3)]
    c.new_path();c.move_to(x-w/2,y);c.line_to(x-w/2,y-h);[c.line_to(x-w/2+w*(i+1)/8,y-h+(14 if i%2==0 else 0)) for i in range(8)];c.line_to(x+w/2,y);c.close_path();O(c,(1,1,1),7);heart(c,x+4,y-h*.40,24,DEEP)
def carrier(c,x,y,s,t,k=0):   # a thin bag hanging from an arm
    c.save();c.translate(x,y);c.rotate(.06*math.sin(t*3+k));c.scale(s,s);bz(c,(-34,64),(-30,0),(30,0),(34,64),7);c.new_path();c.move_to(-52,60);c.line_to(52,60);c.curve_to(70,130,66,190,48,214);c.line_to(-48,214);c.curve_to(-66,190,-70,130,-52,60);c.close_path();O(c,ROSE if k else PALE,7);c.restore()
def h_nose(c,u,t,at,d):
    floor(c,GY);k=at(1);H_=640;pk=0
    for q in(.30,1.0,1.9): pk=max(pk,1-min(1,abs(u-q)/.2))
    n=ss(k,k+.3,u);wb=.012*math.sin(t*4)
    X=250;b=P_(c,X,H_,B,t,look=.75,lookv=.35,smile=.12+.4*n,brow=.6,blush=.9,glowh=0,tilt=.02+.10*pk+wb,hl=(.09,.24),hr=(.17,.19),bl=1,br=1)
    hx,hy=b['head'];nx,ny=hx+b['r']*.98,hy+16
    sack(c,X+118,1150,178,240)
    ph(c,X+150+5*pk,868,.10+.10*pk,1.15)
    c.new_path();c.save();c.translate(nx+6,ny);c.scale(26,15);c.arc(0,0,1,0,7);c.restore();O(c,(1,1,1),6)
    if pk>.3: rays(c,X+150,868,74,104,5,pk,DEEP,7,-1.3,1.0)
    p=over(c,b,X,H_,(.27,.22),1);carrier(c,p[18][0],p[18][1],.92,t,0);s=b['sh'];p=over(c,b,X,H_,(-.06,.25),-1);carrier(c,p[-1][0],p[-1][1]-6,.92,t,1)
    a=P_(c,850,H_,A,t,look=-.6,lookv=.55,smile=mix(-.4,.1,n),brow=mix(-.6,.5,n),blush=.2,hl=(-.12,.13),bl=-1,hr=(.055,.33));x,y=a['handl'];ph(c,x-6,y-36,-.12,.95);fist(c,(x,y))
    if u<k+.3:
        e=1-ss(k-.1,k+.2,u);group(c,e,lambda:tx(c,690,690,'K.',84,1+.16*pk,ROSE,.03*math.sin(t*3)))
        if u>1.0: z=(u-1.95)/.5
    if u>k+1.9:
        q=ss(k+3.2,k+3.7,u)
        for i,(s_,x_) in enumerate((('here.',134),('call me.',362),('no.',566),('done.',744),('seen.',940))):
            e=back(k+1.95+i*.13,k+2.3+i*.13,u);tx(c,x_,636+(i%2)*14,s_,46,e,(1,1,1))
            if q>0: heart(c,x_+8,708+(i%2)*14+4*math.sin(t*4+i),22*q,DEEP)
def carhere(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;inn=back(l+1.9,l+2.3,u) if u>l+1.9 else 0;w=ss(l,l+.5,u)
    # house door behind
    for i in range(26): x=(i*173+30*math.sin(t+i))%1080;y=570+(i*97+t*110)%810;c.new_path();c.arc(x,y,6+i%3*2,0,7);O(c,(1,1,1),3)
    c.new_path();c.move_to(250,1075);c.curve_to(270,900,300,775,350,752);c.line_to(730,752);c.curve_to(780,775,810,900,830,1075);c.close_path();O(c,(1,1,1),9)
    c.save();c.new_path();c.move_to(276,1070);c.curve_to(290,910,320,800,362,780);c.line_to(718,780);c.curve_to(760,800,790,910,804,1070);c.close_path();c.clip()
    rr(c,330,880,170,260,34);O(c,mix((1,1,1),ROSE,w),7);rr(c,368,826,94,66,20);O(c,mix((1,1,1),ROSE,w),7)
    if w>0 and inn<.5: [ln(c,[(375+i*40+8*math.sin(j*.9+t*4+i),1030-j*22) for j in range(9)],7,mix(PAPER,DEEP,w)) for i in range(3)]
    c.translate(0,66)
    if inn>0: c.save();c.translate(0,-120*(1-inn));a=P_(c,412,H_,A,t,look=.7,smile=.64,blush=1,glowh=1,shadow=0);c.restore()
    tap=max(0,math.sin(u*9))*(k<u<l)
    b=P_(c,672,H_,B,t,look=mix(mix(-.3,.5,.5+.5*math.sin(u*1.3)),-.75,w),smile=mix(.3,.62,w),brow=.4,blush=.7,glowh=1,hl=(-.06,.15-.02*tap),hr=(.10,.15),bl=-1,br=1)
    c.restore()
    c.new_path();c.save();c.translate(672,1075);c.scale(86,50);c.arc(0,0,1,3.1416,6.2832);c.restore();c.set_line_width(12);c.set_source_rgb(*INKL);c.stroke()
    [ (rr(c,q-44,1290,88,98,18),O(c,INKL,4)) for q in(290,790)]
    rr(c,190,1070,700,252,60);O(c,ROSE,9)
    for q in(-1,1): c.new_path();c.arc(540+q*254,1176,52,0,7);O(c,(1,1,1),8);(k<u) and rays(c,540+q*254,1176,66,86,6,.6+.4*math.sin(t*6),DEEP,6,.4,2.7)
    [ln(c,[(400,1130+i*24),(680,1130+i*24)],7) for i in range(3)];rr(c,420,1226,240,68,10);O(c,(1,1,1),6);txt(c,'H3R3',540,1277,50,INKL,1,'Uns Sans')
    sn=ss(k,k+3,u)*34;c.new_path();c.move_to(344,752);c.curve_to(400,752-sn*1.6,680,752-sn*1.6,736,752);c.close_path();(sn>3) and O(c,(1,1,1),6)
    tx(c,540,640,'here.',84,back(.25,.6,u)*(1-ss(k-.2,k+.1,u)),(1,1,1))
    if u>k: pop(c,400,630,back(k+.1,k+.4,u)*(1-ss(l-.3,l,u)),lambda:clockf(c,0,0,72,7,mix(0,10,ss(k+.4,k+2.4,u))));txt(c,'10 min',620,655,74,DEEP,ss(k+1.6,k+2,u)*(1-ss(l-.3,l,u)),'Uns Sans')
    if u>l: pop(c,540,640,back(l+.1,l+.45,u),lambda:(rr(c,-190,-52,380,104,20),O(c,(1,1,1),6),txt(c,'heater: max',0,18,54,DEEP,1,'Uns Sans')))
def spud(c,x,y,s,t,face=1,hair=1,sm=.5):
    c.save();c.translate(x,y);c.scale(s,s)
    if hair: c.new_path();c.move_to(0,-112);c.curve_to(90,-116,112,-50,110,10);c.curve_to(110,30,112,44,104,56);c.line_to(-104,56);c.curve_to(-114,40,-112,0,-108,-20);c.curve_to(-100,-90,-50,-114,0,-112);c.close_path();O(c,INKL,4)
    c.new_path();c.move_to(-60,-70);c.curve_to(-10,-104,66,-84,82,-26);c.curve_to(96,30,74,96,10,98);c.curve_to(-54,102,-92,54,-84,2);c.curve_to(-82,-30,-78,-54,-60,-70);c.close_path();O(c,ROSE,8)
    [ (c.new_path(),c.arc(a,b,5,0,7),c.set_source_rgb(*DEEP),c.fill()) for a,b in((-60,30),(52,58),(60,-20),(-20,76))]
    if hair: c.new_path();c.move_to(-88,6);c.curve_to(-70,-40,-20,-52,4,-88);c.curve_to(26,-50,70,-40,90,4);c.curve_to(92,-60,50,-108,0,-108);c.curve_to(-60,-108,-94,-60,-88,6);c.close_path();O(c,INKL,3)
    for q in(-1,1): c.new_path();c.arc(q*28,2,9,0,7);c.set_source_rgb(*INKL);c.fill()
    bz(c,(-26,34),(-12,54),(12,54),(26,34),7);c.restore()
def potato(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=640;s1=ss(l-.3,l+.12,u);s2=ss(m-.3,m+.12,u)
    def one():
        g=ss(k-.05,k+.3,u);dr=ss(k+1.0,k+1.7,u);X=330;j=.005*math.sin(t*34)*g
        [ (rr(c,X+q*27-13+(q>0)*2,GY-92,26,88,8),O(c,ROSE,6),[ln(c,[(X+q*27-12,GY-70+i*24),(X+q*27+12,GY-70+i*24)],5) for i in range(3)]) for q in()]
        a=P_(c,X,H_,A,t,look=.6,lookv=.4*(1-g),smile=mix(0,-.5,g),brow=1,mouth_o=.9*g*(1-0*dr),blush=.2,drop=j,hl=mix((-.055,.33),(-.13,-.02),g),hr=mix((.13,.14),(.115,-.08),g),bl=-1,br=1)
        x,y=a['hand'];ph(c,x+4,y-(36*(1-g)),.1,.95);fist(c,(x,y))
        for q in(-1,1): fx=X+q*.042*H_;rr(c,fx-15,GY-84,30,78,8);O(c,ROSE,6);[ln(c,[(fx-13,GY-66+i*22),(fx+13,GY-66+i*22)],5) for i in range(3)]
        if u<k+.05: tx(c,700,720,'call me.',84,back(.25,.6,u)*(1-ss(k-.2,k+.05,u)),(1,1,1),-.03)
        else:
            tx(c,730,690,'hello?? HELLO??',56,back(k+.15,k+.5,u),(1,1,1),.03)
            hy=mix(a['heart'][1],GY-44,dr);hx=mix(a['heart'][0],X+.042*H_,dr)+90*math.sin(dr*3.14)
            dash(c);dr>.05 and ln(c,[(mix(a['heart'][0],X+.042*H_,i/14*dr)+90*math.sin(i/14*dr*3.14),mix(a['heart'][1],GY-44,i/14*dr)) for i in range(15)],6,DEEP);dash(c,0);heart(c,hx,hy,34*(1+.15*math.sin(t*22)),DEEP)
            if dr>.9: rays(c,X+27,GY-44,56,88,5,ss(k+1.65,k+1.8,u),DEEP,8,-1.1,.0)
    def two():
        e=back(l+.2,l+.6,u);g=ss(l+1.6,l+2.0,u)
        b=P_(c,270,H_,B,t,look=.8,smile=.64,brow=.8,blush=.8,glowh=1,hl=(-.055,.33),hr=mix((.10,.25),(.27,.075),e),br=1);x,y=b['hand'];spud(c,x+34,y-84,.86*max(.05,min(1,e)),t);fist(c,(x,y))
        a=P_(c,820,H_,A,t,look=-.7,smile=mix(-.35,.35,ss(l+2.4,l+2.8,u)),brow=mix(.9,-.2,g),blush=mix(.1,.8,g),hl=(-.055,.33),hr=(.055,.33))
        say(c,360,665,['it’s you.'],60,u,l+1.5,1,-90,ROSE)
        if g>0: [ln(c,[(620,810+q),(690,810+q)],12) for q in(0,34)]
    def three():
        rr(c,330,590,420,470,10);O(c,(1,1,1),10);ln(c,[(540,594),(540,1056)],8);ln(c,[(334,800),(746,800)],8)
        c.new_path();c.arc(640,690,34,0,7);O(c,ROSE,5);rays(c,640,690,46,62,9,1,DEEP,6,0,5.6)
        rr(c,290,1056,500,34,8);O(c,(1,1,1),8);c.new_path();c.move_to(420,1054);c.curve_to(396,1000,430,996,540,1004);c.curve_to(650,996,684,1000,660,1054);c.close_path();O(c,PALE,7)
        spud(c,540,912+4*math.sin(t*2),1.05,t)
        c.save();c.translate(540,1094);c.rotate(.03*math.sin(t*2.4)*1);e=back(m+1.5,m+1.9,u) if u>m+1.5 else 0
        if e>.03: c.scale(e,e);ln(c,[(-90,0),(-120,44)],5);ln(c,[(90,0),(120,44)],5);rr(c,-170,44,340,96,10);O(c,(1,1,1),7);txt(c,'NO PEELING',0,112,54,DEEP,1,'Uns Sans')
        c.restore()
        P_(c,165,610,B,t,look=.6,smile=.5,blush=.8,glowh=1,hl=(-.055,.33),hr=(.055,.33));P_(c,915,610,A,t,look=-.6,smile=.6,blush=.8,glowh=1,hl=(-.055,.33),hr=(.055,.33))
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
def crispbag(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-70,-100);[c.line_to(-70+i*14,-100+(10 if i%2 else 0)) for i in range(11)];c.curve_to(58,-40,62,40,70,100);[c.line_to(70-i*14,100-(10 if i%2 else 0)) for i in range(11)];c.curve_to(-60,40,-58,-40,-70,-100);c.close_path();O(c,DEEP,7);rr(c,-48,-50,96,54,10);O(c,(1,1,1),5);txt(c,'crisps',0,-12,32,INKL,1,'Uns Sans');heart(c,0,48,20,ROSE);c.restore()
def jar(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-54,-150,108,150,16);O(c,(1,1,1),7);rr(c,-48,-104,96,98,12);O(c,PALE,3);[ (c.new_path(),c.arc(-34+(i*23)%72,-20-(i*37)%72,6,0,7),c.set_source_rgb(*SOFT),c.fill()) for i in range(11)];rr(c,-60,-176,120,30,8);O(c,INKL,3);rr(c,-50,-84,100,42,4);O(c,(1,1,1),4);txt(c,'lentils',0,-54,29,INKL,1,'Uns Sans');c.restore()
def crisps(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;s1=ss(l-.3,l+.12,u)
    def one():
        n=u>k+1.75;X,Y=700,900;rr(c,X-250,Y-310,500,640,50);O(c,(1,1,1),11);rr(c,X-60,Y-290,120,22,11);O(c,INKL,2)
        e=1
        if e>.03: pop(c,X+30,Y-140,e,lambda:(rr(c,-190,-78,380,156,34),O(c,ROSE,6),txt(c,'should I bring',0,-10,48,INKL,1,'Uns Sans'),txt(c,'anything?',0,46,48,INKL,1,'Uns Sans')))
        tx(c,X-120,Y+40,'no.',92*(1+.22*max(0,1-abs(u-k-1.9)/.25)),back(.45,.8,u),PALE)
        g=ss(k+1.75,k+2.1,u) if u>k-.1 else ss(.6,.8,u);w=ss(k+.2,k+.5,u)*(1-g)
        a=P_(c,235,H_,A,t,look=.7,lookv=.1,smile=mix(.5,-.4,g) if u>k-.2 else -.2,brow=mix(.3,.9,g),blush=.3,hl=(-.055,.33),hr=(.13,.14),br=1);x,y=a['hand'];ph(c,x+4,y-36,.1,.95);fist(c,(x,y))
        say(c,250,720,['charming.'],50,u,k+2.2,1,-10)
    def two():
        x0,x1=440,1010;p=ss(l+.7,l+1.3,u);j=ss(l+1.7,l+2.7,u);cr=ss(l+3.5,l+4.2,u);bk=ss(l+4.6,l+4.8,u)
        rr(c,x0,600,x1-x0,GY-604,10);O(c,(1,1,1),10);[(rr(c,x0+10,y,x1-x0-20,20,5),O(c,PALE,6)) for y in(1000,1210)]
        [cup(c,520+i*90,1206,72,((1,1,1),ROSE)[i%2],0,t) for i in range(5)];rr(c,520,1290,180,96,10);O(c,PALE,6);rr(c,760,1262,150,124,10);O(c,(1,1,1),6)
        reach=(1-p)*1.0+cr*(1-bk)
        sx=270;hnd=mix((.20,.12),(.33,.02),p) if u<l+1.4 else mix((.055,.33),(.30,.03),cr*(1-bk));hnd=mix(hnd,(.055,.33),ss(l+1.35,l+1.6,u)*(1-ss(l+3.3,l+3.4,u))) if u<l+3.4 else hnd
        b=P_(c,mix(230,sx,p),H_,B,t,look=mix(.8,-.5,j*(1-ss(l+3.2,l+3.5,u))),smile=mix(.4,-.1,bk),brow=.8,blush=.8,glowh=1,hl=(-.055,.33),hr=hnd,br=1);x,y=b['hand']
        bx,by=(mix(x+40,660,p),mix(y-30,880,p)) if u<l+1.4 else (660,880)
        crispbag(c,bx,by,mix(.8,1.0,p),.05*math.sin(t*3)*(1-p))
        c.save();c.rectangle(x0+8,560,x1-x0-16,500);c.clip();[jar(c,mix(1300,520+i*140,ss(l+1.6+i*.18,l+2.1+i*.18,u)),998,1.0) for i in range(4)];c.restore()
        if u>l+1.2 or p<1: over(c,b,sx,H_,((x-b['sh'][0])/H_,(y-b['sh'][1])/H_),1)
        if cr>.2 and bk<1: rays(c,x+6,y,30,58,5,cr*(1-bk),DEEP,7,-1.1,1.1)
        say(c,300,700,['no. they’re','not for me.'],48,u,l+4.7,1,-20)
    slide(c,-s1,one);slide(c,1-s1,two)
def screw(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-11,-18);c.line_to(11,-18);c.line_to(9,40);c.line_to(0,62);c.line_to(-9,40);c.close_path();O(c,(1,1,1),5);[ln(c,[(-13,-2+i*15),(13,-9+i*15)],5) for i in range(4)];c.new_path();c.arc(0,-20,26,3.1416,6.2832);c.close_path();O(c,DEEP,5);c.restore()
def wardrobe(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;x0,x1=370,750;y0=760;wb=ss(l+1.9,l+2.4,u);ti=.028*wb+.006*math.sin(t*5)*wb
    c.save();c.translate(x1,GY);c.rotate(ti);c.translate(-x1,-GY)
    if u<k-.0:   # flat pack
        rr(c,390,GY-96,360,92,8);O(c,PALE,8);rr(c,410,GY-184,320,88,8);O(c,(1,1,1),8);txt(c,'some assembly',570,GY-126,40,INKL,1,'Uns Sans');txt(c,'1,204 parts',570,GY-36,44,DEEP,1,'Uns Sans')
    else:
        P=[(x0,y0,30,GY-y0-8,0),(x1-30,y0,30,GY-y0-8,1),(x0-14,y0-26,x1-x0+28,34,2),(x0,GY-60,x1-x0,52,3)]
        e=back(k+.35,k+.8,u);(e>.5) and (rr(c,x0+10,y0+4,x1-x0-20,GY-y0-40,4),O(c,PALE,5))
        for i,(x,y,w,h,q) in enumerate(P):
            z=ss(k+.0+i*.14,k+.45+i*.14,u);c.save();c.translate((1-z)*(750,600,700,800)[i],0);rr(c,x,y,w,h,5);O(c,(1,1,1),7);c.restore()
        op=ss(l+2.3,l+2.9,u)
        z=back(k+1.1,k+1.5,u)
        if op>0: ln(c,[(x0+34,y0+60),(560,y0+60)],8);[ (bz(c,(430+i*56,y0+60),(420+i*56,y0+80),(420+i*56,y0+90),(432+i*56,y0+96),5),c.new_path(),c.move_to(432+i*56,y0+94),c.line_to(462+i*56,y0+330),c.line_to(402+i*56,y0+330),c.close_path(),O(c,(ROSE,(1,1,1))[i%2],6)) for i in range(2)]
        if z>.03:
            for q in(0,1):
                X=x0+32 if q==0 else 562;w=166;c.save()
                if q==0: c.translate(X,0);c.scale(max(.03,z)*(1-.55*op),1);c.translate(-X,0)
                else: c.translate(X+w,0);c.scale(max(.03,z),1);c.translate(-X-w,0)
                rr(c,X,y0+14,w,GY-y0-78,5);O(c,ROSE if q else ROSE,7);c.new_path();c.arc(X+(w-26 if q==0 else 26),1090,10,0,7);O(c,(1,1,1),5);c.restore()
    c.restore()
    dn=ss(k+1.3,k+1.7,u);lk=ss(l+.9,l+1.2,u)
    b=P_(c,190,H_,B,t,look=mix(.7,-.8,lk),lookv=-.5*lk,smile=mix(mix(.1,.64,dn),.0,lk),mouth_o=.45*lk,brow=mix(.5,.9,lk),blush=.7,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.15,.02),dn*(1-lk)),br=1)
    if dn*(1-lk)>.3: x,y=b['hand'];ln(c,[(x,y+6),(x,y-34)],20);ln(c,[(x,y+6),(x,y-34)],10,DEEP);ln(c,[(x,y-34),(x,y-84)],8);fist(c,(x,y))
    a=ss(k+1.3,k+1.8,u)
    if a>0: P_(c,mix(1200,905,a),H_,A,t,look=mix(-.7,-.8,lk),lookv=0,smile=mix(.62,.1,lk),brow=mix(.8,-.4,lk) ,mouth_o=0,blush=.7,glowh=1-lk,hl=(-.055,.33),hr=(.055,.33))
    tx(c,570,690 if u<k else 660,'done.',84,back(.25,.6,u)*(1-ss(k-.2,k,u)),(1,1,1),.02)
    if u>l:
        def z(): c.new_path();c.arc(0,0,92,0,7);O(c,(1,1,1),8);screw(c,-32,-8,1,-.25);screw(c,34,-4,1,.3)
        pop(c,560,632,back(l+.1,l+.45,u),z)
    if lk>.5: [txt(c,'♪',110+i*46,740-((t*.7+i/2)%1)*110,54,DEEP,math.sin(((t*.7+i/2)%1)*3.14),'DejaVu Sans') for i in(0,1)]
def seenbed(c,u,t,at,d):
    k=at(1);l=at(2);H_=640;s1=ss(k-.3,k+.12,u);s2=ss(l-.3,l+.12,u)
    def one():
        floor(c,GY);X,Y=700,930;rr(c,X-240,Y-320,480,650,50);O(c,(1,1,1),11);rr(c,X-60,Y-300,120,22,11);O(c,INKL,2)
        tx(c,X+60,Y-180,'how was it?',50,1,ROSE);tx(c,X+40,Y-70,'tell me all',50,1,ROSE);e=ss(1.3,1.6,u);txt(c,'seen',X+150,Y+30,60*(1+.25*(1-e)),DEEP,e,'Uns Sans')
        a=P_(c,230,H_,A,t,look=.7,lookv=.2,smile=-.3*e+.1,brow=.8,blush=.3,hl=(-.055,.33),hr=(.13,.14),br=1);x,y=a['hand'];ph(c,x+4,y-36,.1,.95);fist(c,(x,y))
    def two():
        f=ss(k+1.9,k+2.3,u);sl=ss(k+1.2,k+1.8,u)
        c.save();c.translate(-60,0);rr(c,220,600,640,790,40);O(c,(1,1,1),10);rr(c,200,560,680,90,24);O(c,PALE,9);rr(c,330,700,420,230,60);O(c,(1,1,1),8)
        b=P_(c,540,H_,B,t,look=.0,lookv=.5*(1-sl),smile=.25,lids=0 if sl<.5 else 1,blush=.8,glowh=0,tilt=.12*sl,hl=mix((-.05,.12),(-.16,.20),sl),hr=mix((.04,.12),(.17,.14),f),bl=-1,br=1)
        if f<1: ph(c,540,mix(b['hand'][1]-44,b['head'][1]+4,f) if f>0 else b['hand'][1]-44,0,1.15)
        else: hx,hy=b['head'];ph(c,hx+4,hy+14,1.35+.02*math.sin(t*2),1.25)
        br=5*math.sin(t*2);c.new_path();c.move_to(232,1080);c.curve_to(400,1056-br,680,1056-br,848,1080);c.line_to(848,1350);c.curve_to(848,1376,836,1380,820,1380);c.line_to(260,1380);c.curve_to(244,1380,232,1376,232,1350);c.close_path();O(c,ROSE,8);bz(c,(232,1130),(400,1106-br,)[0:2],(680,1106-br),(848,1130),6);[heart(c,330+(i%4)*140,1200+(i//4)*90,20,DEEP) for i in range(8)]
        if sl>.5: [txt(c,'z',700+i*46,730-i*52+6*math.sin(t*2+i),(50,66,84)[i],INKL,ss(k+1.8+i*.25,k+2.1+i*.25,u),'Uns Ital') for i in range(3)]
        rr(c,905,980,150,100,14);O(c,(1,1,1),7);txt(c,'11:00',980,1048,48,DEEP,1,'Uns Sans');ln(c,[(890,1086),(1070,1086)],12);c.restore()
    def three():
        floor(c,GY);X,Y,W_,H2=390,980,520,800;rr(c,X-W_/2,Y-H2/2,W_,H2,50);O(c,(1,1,1),11);c.save();rr(c,X-W_/2+14,Y-H2/2+14,W_-28,H2-28,40);c.clip()
        go=ss(l+1.4,l+4.2,u);c.translate(0,-300*ss(l+.4,l+1.9,u));y=Y-H2/2+70;rr(c,X-W_/2+34,y-34,W_-68,1040,30);O(c,ROSE,6)
        for p,s_ in enumerate(('It was SO good.','Ok so first,','And then guess')):
            txt(c,s_,X-W_/2+60,y+20,42,INKL,1,'Uns Sans','l')
            for i in range(3): ln(c,[(X-W_/2+62,y+54+i*34),(X-W_/2+(400,420,300)[i],y+54+i*34)],8,SOFT if 0 else INKL)
            y+=172
        txt(c,'anyway I',X-W_/2+60,y+10,42,INKL,1,'Uns Sans','l');y+=58;n=int(80*go);r=0
        while n>0: q=min(16,n);txt(c,'g'*q,X-W_/2+60,y+r*52,41,DEEP,1,'Uns Sans','l');n-=q;r+=1
        c.restore()
        a=P_(c,830,H_,A,t,look=-.7,lookv=.2,smile=mix(.2,.64,go),brow=.6,blush=mix(.4,1,go),glowh=go,hl=(-.055,.33),hr=mix((.055,.33),(.04,-.0),go),br=1)
        pop(c,840,665,back(l+2.9,l+3.3,u),lambda:txt(c,'× 80',0,20,96,DEEP,1,'Uns Sans'))
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
def env(c,x,y,s,ok,e):
    c.save();c.translate(x,y);c.scale(max(.03,s*e),max(.03,s*e));rr(c,-70,-46,140,92,8);O(c,ROSE if ok else (1,1,1),6);ln(c,[(-66,-40),(0,14),(66,-40)],6);c.restore()
def howmany(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=630;s1=ss(l-.3,l+.12,u);s2=ss(m-.3,m+.12,u)
    def one():
        a=P_(c,200,H_,A,t,look=.7,lookv=-.1,smile=mix(-.1,.5,ss(k,k+.3,u)),brow=.8,blush=.4,hl=(-.055,.33),hr=mix((.055,.33),(.13,.02),ss(k,k+.4,u)),br=1)
        def bar(y,v,lab,num,e,col):
            txt(c,lab,400,y-22,50,INKL,min(1,e*2),'Uns Sans','l');rr(c,400,y,560,92,20);O(c,(1,1,1),7)
            if e>0: rr(c,404,y+4,max(40,552*v*e),84,17);O(c,col,5);txt(c,num,404+552*v*e-70,y+64,56,INKL,ss(.7,1,e),'Uns Sans')
        for i in range(3): env(c,470+i*200,650,1,i%2,back(.1+i*.1,.45+i*.1,u))
        txt(c,'?',470,672,0.1,INKL,0)
        bar(840,.56,'got the tone right','56%',ss(2.0,3.2,u),ROSE);(u>k-.2) and bar(1060,.90,'thought they did','90%',ss(k+.2,k+1.3,u),DEEP)
    def two():
        x=mix(520,640,.5+.5*math.sin(u*2.2));rr(c,480,1210,420,176,10);O(c,(1,1,1),8);txt(c,'“K.”',690,1160,300,INKL,1,'Uns Serif');txt(c,'just a K',690,1320,64,DEEP,ss(l+1.9,l+2.3,u),'Uns Ital')
        a=P_(c,250,H_,A,t,look=.8,lookv=.0,smile=.0,brow=-.5,blush=.3,hl=(-.055,.33),hr=(.24,.03),br=1);x,y=a['hand'];ln(c,[(x,y),(x+50,y-60)],16);c.new_path();c.arc(x+100,y-120,76,0,7);c.set_line_width(12);c.set_source_rgb(*INKL);c.stroke();fist(c,(x,y))
        bz(c,(x+58,y-140),(x+70,y-170),(x+84,y-176),(x+100,y-178),6,SOFT)
    def three():
        r=ss(m+.2,m+.6,u);g=ss(m+2.7,m+3.1,u)
        a=P_(c,235,H_,A,t,look=.8,smile=mix(.2,.64,g),blush=mix(.4,1,g),glowh=1,hl=(-.055,.33),hr=mix((.13,.14),(.115,-.08),r),br=1);x,y=a['hand'];ph(c,x+4,y-36*(1-r),.1,.95);fist(c,(x,y))
        X=790;b=P_(c,X,H_,B,t,look=-.8,smile=mix(.3,.64,g),brow=.8,blush=1,glowh=1,hl=(-.24,.11),hr=(.24,.11),bl=-1,br=1);ph(c,b['head'][0]-86,b['head'][1]+18,.25,.9)
        for q in(-1,1):
            p=over(c,b,X,H_,(q*.24,.11),q)
            for j,i in enumerate((21,37)): carrier(c,p[i][0]+q*j*6,p[i][1]-4,.78,t+i,(j+q)%2)
        say(c,330,700,['how many bags?'],54,u,m+2.0,1,-60,ROSE);say(c,800,700,['…nine.'],58,u,m+2.8,1,0);thread(c,a['heart'],b['heart'],70,g,t,n=g)
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
for _n in 'h_nose carhere potato crisps wardrobe seenbed howmany'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
