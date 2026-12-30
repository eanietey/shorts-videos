# film 054: two jackets, one in your size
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
def jacket(c,x,y,s,col,hang=1,a=1):   # neck at x,y
    c.save();c.translate(x,y);c.scale(s,s)
    if hang: bz(c,(0,-6),(0,-30),(26,-34),(14,-52),6);ln(c,[(-44,14),(0,-8),(44,14)],6)
    for q in(-1,1): c.new_path();c.move_to(q*40,8);c.line_to(q*74,30);c.line_to(q*92,186);c.line_to(q*62,192);c.line_to(q*46,80);c.close_path();O(c,col,7)
    c.new_path();c.move_to(-22,0);c.line_to(-58,18);c.line_to(-60,214);c.line_to(60,214);c.line_to(58,18);c.line_to(22,0);c.line_to(0,34);c.close_path();O(c,col,7);ln(c,[(0,34),(0,212)],5);[ (c.new_path(),c.arc(13,74+i*48,6,0,7),O(c,(1,1,1),3)) for i in range(3)];[ln(c,[(q*30-12,150),(q*30+12,150)],5) for q in(-1,1)];c.restore()
def worn(c,X,H,col,b,hem=.40):   # a jacket that is on someone
    s=GY-.70*H;W_=.125*H;c.new_path();c.move_to(X-20,s-2);c.line_to(X-.080*H,s+.05*H);c.line_to(X-W_,s+hem*H);c.line_to(X+W_,s+hem*H);c.line_to(X+.080*H,s+.05*H);c.line_to(X+20,s-2);c.close_path();O(c,col,7);ln(c,[(X,s+18),(X,s+hem*H-4)],5);[ (c.new_path(),c.arc(X+15,s+70+i*58,7,0,7),O(c,(1,1,1),3)) for i in range(3)]
def sleeve(c,X,H,hd,bend,col):
    s=(X,GY-.70*H+14);sg=1 if hd[0]>=0 else -1;p=bpts((X+sg*.06*H,s[1]+.02*H),(X+hd[0]*H,GY-.70*H+hd[1]*H),.17*H,bend,.4);ln(c,p[:-2],34);ln(c,p[:-2],23,col);fist(c,p[-1])
def empt(c,x,y,s,e=1):   # an unsaid thing: a speech bubble with nothing in it
    def f(): dash(c);rr(c,-62*s,-42*s,124*s,84*s,30*s);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(6);c.set_source_rgb(*DEEP);c.stroke();dash(c,0);heart(c,0,2,18*s,DEEP)
    pop(c,x,y,e,f)
def h_jackets(c,u,t,at,d):
    floor(c,GY);k=at(1);H_=640;on=ss(k+.2,k+.9,u);X=850;sh=(1-on)
    for i in range(7): y=600+i*110;q=((t*.9+i*.37)%1.3)-.15;x=1100-q*1000;(q>0) and i>0 and ln(c,curve((x,y),(x+130,y),-14,8,5,t),5,SOFT)
    b=P_(c,290,H_,B,t,look=.8,smile=.64,brow=.7,blush=.8,glowh=0,hl=(-.20,.06),hr=(.20,.06),bl=-1,br=1)
    worn(c,290,H_,PALE,b,.34) if 0 else None
    j=5*math.sin(t*42)*sh
    a=P_(c,X+j,H_,A,t,look=-.75,lookv=0,smile=mix(-.25,.62,on),brow=mix(.9,.6,on),blush=.9,glowh=0,hl=mix((-.06,.33),(-.055,.33),on),hr=(.055,.33))
    if on<.6:
        s=a['sh']
        for q in(-1,1): ln(c,bpts((s[0],s[1]+6),(s[0]+q*.075*H_,s[1]+.10*H_),.13*H_,q,.4),13);
        for q in(-1,1): fist(c,(s[0]+q*.075*H_,s[1]+.10*H_))
        [ln(c,[(a['head'][0]+q*(112+i*22),820+m) for m in(-26,-8,10,28)] and [(a['head'][0]+q*(100+i*20)+(6 if m%2 else -6),806+m*18) for m in range(5)],6,DEEP) for q in(-1,1) for i in(0,1)]
    y=b['hand'][1]+30;hx=b['handl'][0]
    jacket(c,hx-6,y+24,1.12,PALE);
    if on<1: jacket(c,mix(b['hand'][0]+34,X,on),mix(y+24,GY-.70*H_,on),mix(.98,1.02,on),DEEP,on<.1)
    else: jacket(c,X,GY-.70*H_,1.02,DEEP,0)
    fist(c,b['handl']);on<.2 and fist(c,b['hand'])
    say(c,770,722,['I’m not cold.'],54,u,-.4,1-ss(k-.1,k+.1,u),50)
    if u>k+1.7: [empt(c,540+(i-2)*178,628+(i%2)*12+4*math.sin(t*3+i),1.12,back(k+1.8+i*.15,k+2.15+i*.15,u)) for i in range(5)]
def pot(c,x,y,s,t,lid=0):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1): c.new_path();c.arc(q*150,-120,30,0,7);c.set_line_width(12);c.set_source_rgb(*INKL);c.stroke()
    c.new_path();c.move_to(-150,-190);c.line_to(150,-190);c.line_to(150,-40);c.curve_to(150,-10,130,0,110,0);c.line_to(-110,0);c.curve_to(-130,0,-150,-10,-150,-40);c.close_path();O(c,ROSE,8);rr(c,-164,-212,328,28,12);O(c,(1,1,1),7);heart(c,0,-96,44,DEEP);c.restore()
def villain(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-90,170);c.curve_to(-80,60,-40,50,0,56);c.curve_to(40,50,80,60,90,170);c.close_path();O(c,INKL,4);c.new_path();c.arc(0,0,62,0,7);O(c,(1,1,1),7);rr(c,-80,-62,160,16,6);O(c,INKL,2);rr(c,-50,-150,100,92,6);O(c,INKL,2);rr(c,-50,-88,100,16,2);O(c,DEEP,2)
    for q in(-1,1): ln(c,[(q*12,-14),(q*38,-28)],8);c.new_path();c.arc(q*24,-2,7,0,7);c.set_source_rgb(*INKL);c.fill();bz(c,(q*2,24),(q*22,16),(q*40,34+4*math.sin(t*6)),(q*58,8),9)
    bz(c,(-16,42),(-6,50),(8,50),(18,40),5);c.restore()
def goodpot(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;s1=ss(l-.3,l+.12,u)
    def one():
        g=ss(k+1.4,k+1.8,u)
        P_(c,215,H_,B,t,look=mix(.8,.5,g),lookv=-.35*g,smile=mix(.5,.05,ss(k+1,k+1.3,u)),brow=.8,blush=.5,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.05,.0),g),br=1)
        a=P_(c,860,H_,A,t,look=-.7,lookv=.5,smile=-.1,brow=.8,blush=.2,lids=.3,hl=(-.055,.33),hr=(.055,.33));x,y=a['hand'];c.new_path();c.arc(x+2,y+14,26,3.3,6.1);c.set_line_width(7);c.set_source_rgb(*INKL);c.stroke();rr(c,x-42,y+10,88,72,10);O(c,(1,1,1),6)
        say(c,860,715,['good.'],54,u,.5 if u<k-.1 else k+.9,1,0)
        e=back(k+1.5,k+1.95,u) if u>k+1.5 else 0
        def cl():
            rr(c,-215,-215,430,430,60);O(c,(1,1,1),7);villain(c,-20,10,.98,t);txt(c,'chapter 6',0,-165,1,INKL,0);c.save();c.translate(118,-150);c.rotate(.12);rr(c,-74,-34,148,64,8);O(c,ROSE,5);txt(c,'part 6',0,14,40,INKL,1,'Uns Sans');c.restore()
        if e>.03: [ (c.new_path(),c.arc(272+i*30,790+(-i)*14+30,9+i*4,0,7),O(c,(1,1,1),5)) for i in(1,2)];pop(c,530,850,e,cl)
    def two():
        TY=1120;dn=ss(l+.2,l+.75,u);h=math.exp(-(u-l-.75)*6) if u>l+.75 else 0;r=ss(l+1.3,l+1.8,u);T=TY-2
        b=P_(c,250,H_,B,t,look=.8,smile=.5,blush=.8,glowh=1,hl=(-.055,.33),hr=to(250,H_,(398,mix(1000,T,dn)-134)),br=1);tabl(c,350,790,TY)
        a=P_(c,915,H_,A,t,look=-.7,smile=mix(-.1,.62,r),brow=mix(.4,1,r),blush=mix(.2,.9,r),glowh=r,hl=(-.055,.33),hr=(.055,.33))
        y=mix(1000,T,dn);pot(c,570,y+0,1.12+.03*h,t);fist(c,(395,y-134))
        if h>.05: rays(c,570,T-120,230,290,9,min(1,h*1.4),DEEP,9,-2.9,-.24)
        if u>l+1.2: [ln(c,[(500+i*70+10*math.sin(j*.8+t*3+i),T-260-j*17) for j in range(8)],7,mix(PAPER,SOFT,r)) for i in range(3)]
    slide(c,-s1,one);slide(c,1-s1,two)
def chair_(c,x,f=1): ln(c,[(x-f*50,GY-330),(x-f*50,GY-4)],12);ln(c,[(x-f*50,GY-140),(x+f*54,GY-140),(x+f*54,GY-4)],12)
def winframe(c,x,y,w,h): rr(c,x,y,w,h,8);O(c,(1,1,1),9);ln(c,[(x+w/2,y+4),(x+w/2,y+h-4)],7);c.new_path();c.arc(x+w*.74,y+h*.26,28,0,7);O(c,ROSE,5);bz(c,(x+6,y+h*.8),(x+w*.3,y+h*.5),(x+w*.6,y+h*.95),(x+w-6,y+h*.66),6,SOFT)
def rtable(c,x,y,w=200): rr(c,x-w/2,y,w,20,8);O(c,(1,1,1),6);ln(c,[(x,y+20),(x,GY-6)],14);ln(c,[(x-50,GY-6),(x+50,GY-6)],12)
def candle(c,x,y,t): rr(c,x-9,y-54,18,54,3);O(c,(1,1,1),5);c.new_path();c.move_to(x,y-92+3*math.sin(t*9));c.curve_to(x+20,y-68,x+10,y-56,x,y-56);c.curve_to(x-10,y-56,x-20,y-68,x,y-92);c.close_path();O(c,DEEP,4)
def windowtable(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;s1=ss(l-.3,l+.12,u)
    def one():
        winframe(c,60,600,270,360);rtable(c,195,1180,190);candle(c,195,1178,t)
        rr(c,880,760,170,GY-764,6);O(c,(1,1,1),8);txt(c,'WC',965,860,62,INKL,1,'Uns Sans');c.new_path();c.arc(900,1090,9,0,7);O(c,INKL,2)
        g=ss(k+1.0,k+1.25,u)*(1-ss(k+2.0,k+2.25,u));n=ss(k+1.9,k+2.3,u)
        b=P_(c,690,H_,B,t,look=mix(-.7,-.8,n),smile=mix(.3,.6,n),brow=.8*n+.2,blush=.6,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.08,-.0),n*0),br=1)
        a=P_(c,470,H_,A,t,look=mix(.7,-.95,g),lookv=0,smile=mix(.3,.5,g),blush=.5,glowh=.6,hl=(-.055,.33),hr=(.055,.33))
        say(c,560,700,['either’s fine.'],54,u,.75 if u<k-.2 else -9,1-ss(k+.6,k+.8,u),-60)
        if g>0: x,y=a['head'];dash(c);ln(c,[(x-90,y+10),(mix(x-90,215,g),mix(y+10,1090,g))],8,DEEP);dash(c,0);txt(c,'1 sec',450,690,72,DEEP,g,'Uns Sans')
        if n>0: hx,hy=b['head'];rays(c,hx,hy,92,126,5,n*(1-ss(l-.4,l-.2,u)),DEEP,8,-2.3,-.8)
    def two():
        winframe(c,250,570,330,420);TY=1165;H2=640
        a=P_(c,215,H2,A,t,sit=1,look=.8,smile=.64,blush=.9,glowh=0,hl=(.05,.21),hr=(.12,.20),bl=1,br=1);chair_(c,205,1)
        b=flip(c,640,H2,B,t,sit=1,look=.7 if u<l+1.4 else -.3,smile=.5,brow=.9,blush=.9,glowh=1,hl=(.05,.23),hr=(.13,.22),bl=1,br=1);chair_(c,650,-1);rtable(c,425,TY,220);candle(c,425,TY-2,t)
        P_(c,930,H_,G(1),t,look=-.6,lookv=.3,smile=.1,brow=.9,hl=(-.10,.17),hr=(.055,.33),bl=-1);rr(c,836,958,66,86,5);O(c,(1,1,1),5);[ln(c,[(848,980+i*18),(890,980+i*18)],4,SOFT) for i in range(3)]
        w=ss(l+1.6,l+2.0,u);say(c,720,715,['it’s my knee.'],56,u,l+1.7,1,-70)
        if w>0: kx,ky=640-.19*H2,GY-.24*H2;c.save();c.translate(kx+14,ky);c.rotate(.1);rr(c,-34,-20,68,40,10);O(c,ROSE,5);ln(c,[(-12,0),(12,0)],5);ln(c,[(0,-12),(0,12)],5);c.restore();rays(c,kx+10,ky,46,72,5,w*(.6+.4*math.sin(t*8)),DEEP,7,-2.6,-.5)
    slide(c,-s1,one);slide(c,1-s1,two)
def heel(c,x,y,s,f=1):
    c.save();c.translate(x,y);c.scale(s*f,s);c.new_path();c.move_to(-62,-78);c.curve_to(-30,-60,10,-24,60,-22);c.curve_to(92,-20,96,0,84,0);c.line_to(30,0);c.curve_to(0,-6,-20,-30,-44,-36);c.line_to(-50,0);c.line_to(-62,0);c.line_to(-70,-60);c.close_path();O(c,DEEP,6);c.restore()
def penguin_(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);[ (c.new_path(),c.move_to(q*24-24,0),c.curve_to(q*24-20,-26,q*24+20,-26,q*24+28,0),c.close_path(),O(c,DEEP,5)) for q in(-1,1)]
    for q in(-1,1): c.new_path();c.move_to(q*66,-170);c.curve_to(q*104,-130,q*112,-90,q*104,-60);c.curve_to(q*84,-70,q*74,-90,q*66,-110);c.close_path();O(c,INKL,4)
    c.new_path();c.move_to(0,-272);c.curve_to(70,-272,62,-200,72,-160);c.curve_to(92,-80,80,-14,0,-14);c.curve_to(-80,-14,-92,-80,-72,-160);c.curve_to(-62,-200,-70,-272,0,-272);c.close_path();O(c,INKL,4)
    c.new_path();c.move_to(0,-176);c.curve_to(60,-176,62,-30,0,-28);c.curve_to(-62,-30,-60,-176,0,-176);c.close_path();O(c,(1,1,1),4)
    for q in(-1,1): c.new_path();c.arc(q*22,-222,15,0,7);O(c,(1,1,1),2);c.new_path();c.arc(q*22+4,-220,6,0,7);c.set_source_rgb(*INKL);c.fill()
    c.new_path();c.move_to(-14,-208);c.line_to(14,-208);c.line_to(0,-184);c.close_path();O(c,DEEP,4);c.restore()
def trainer(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-90,-30);c.line_to(-84,-110);c.curve_to(-50,-96,-40,-104,-24,-116);c.curve_to(10,-70,50,-64,84,-54);c.curve_to(104,-46,108,-36,106,-26);c.close_path();O(c,ROSE,7);rr(c,-100,-34,214,36,16);O(c,(1,1,1),7);[ln(c,[(-14+i*22,-88+i*14),(-30+i*22,-66+i*12)],6) for i in range(3)];c.restore()
def penguin(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;s1=ss(l-.3,l+.12,u)
    def one():
        w=ss(k+.9,k+1.2,u);z=math.sin(u*8);x0=mix(690,640,w);X=x0-60*max(0,u-k-1)*w*.6
        a=tip(c,X,.085*z*w,lambda:P_(c,X,H_,A,t,look=-.6,smile=mix(.45,.3,w),brow=1,blush=.7,glowh=0,hl=mix((-.055,.33),(-.15,.24),w),hr=mix((.055,.33),(.15,.24),w),bl=1,br=-1))
        for q in(-1,1): heel(c,X+q*.042*H_+q*14,GY-1-max(0,q*z)*14*w,.44,-1 if q<0 else 1)
        b=P_(c,mix(230,175,w),H_,B,t,look=.7,lookv=mix(.6,.3,w),smile=mix(.3,.1,w),brow=.8,blush=.4,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        e=1-ss(k-.25,k,u);pop(c,470,715,back(.4,.8,u)*e,lambda:(c.new_path(),c.arc(0,0,130,0,7),O(c,(1,1,1),8),heel(c,-14,44,1.15),[ln(c,[(78,-52+i*0),(92,-74)],6,DEEP) for i in(0,)],ln(c,[(60,-66),(62,-92)],6,DEEP),ln(c,[(92,-34),(116,-42)],6,DEEP)) )
        say(c,760,715,['no, they’re comfy.'] if u<k+.95 else ['so comfy.'],48,u,k+.05,1,-30)
        if w>0: XP=915-60*max(0,u-k-1)*.6;c.save();c.translate(XP+300*(1-w),GY);c.rotate(.12*z);penguin_(c,0,0,1.12,t);c.restore()
    def two():
        y=GY-.235*640;rr(c,120,y+8,640,26,8);O(c,PALE,7);[ln(c,[(q,y+34),(q,GY-4)],14) for q in(170,710)];rr(c,120,y-150,640,24,8);O(c,PALE,6);rr(c,120,y-90,640,24,8);O(c,PALE,6)
        r=ss(l+1.3,l+1.8,u)
        b=P_(c,260,640,B,t,sit=1,look=.6,lookv=0,smile=mix(-.3,.35,r),brow=1,mouth_o=.8*(1-r),blush=.7,glowh=1,hl=(.05,.21),hr=(.16,.24),bl=1,br=1)
        a=P_(c,540,640,A,t,sit=1,look=-.6,smile=.64,lids=.5*(1-r),blush=.9,glowh=0,hl=(.05,.21),hr=(.12,.20),bl=1,br=1);heel(c,760,GY-2,.62);heel(c,850,GY-2,.62)
        for q in(.19,.25): trainer(c,260+q*640+12,GY-2,.42)
        say(c,330,715,['ow. my feet.'],56,u,l+.1,1,-60)
        pop(c,905,790,back(l+2.1,l+2.5,u) if u>l+2.1 else 0,lambda:(c.new_path(),c.arc(0,0,140,0,7),O(c,(1,1,1),8),trainer(c,-4,44,1.0)))
    slide(c,-s1,one);slide(c,1-s1,two)
def chip(c,x,y,s,rot): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-15,-70,30,140,5);O(c,ROSE,6);ln(c,[(5,-56),(5,56)],4,DEEP);c.restore()
def lastchip(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;s1=ss(k-.3,k+.12,u);s2=ss(l-.3,l+.12,u);TY=1140
    def one():
        a=P_(c,300,H_,A,t,sit=1,look=.4,lookv=.6,smile=-.15,brow=.8,blush=.2,hl=(.05,.21),hr=(.12,.20),bl=1,br=1);b=flip(c,810,H_,B,t,sit=1,look=.8,lookv=.2,smile=.1,brow=.8,blush=.4,glowh=1,hl=(.05,.21),hr=(.12,.20),bl=1,br=1);chair_(c,290,1);chair_(c,820,-1)
        tabl(c,390,720,TY)
        for x in(480,640): c.save();c.translate(x,TY-8);c.scale(1,.2);c.new_path();c.arc(0,0,66,0,7);c.restore();O(c,(1,1,1),5)
        chip(c,480,TY-26,.5,1.4);rr(c,546,TY-92,34,90,8);O(c,DEEP,5);rr(c,554,TY-112,18,22,4);O(c,(1,1,1),4)
        if u>.6: x,y=b['head'];dash(c);z=ss(.6,1.2,u);ln(c,[(x-90,y+20),(mix(x-90,520,z),mix(y+20,TY-60,z))],7,DEEP);dash(c,0)
    def two():
        X,Y,R=540,960,330;c.new_path();c.arc(X,Y,R,0,7);O(c,(1,1,1),10);c.new_path();c.arc(X,Y,R*.72,0,7);O(c,(1,1,1),5)
        e=ss(k+.9,k+1.1,u);chip(c,X,Y+10,1.5*(1+.10*max(0,math.sin(t*5))*e),.5);[ (c.new_path(),c.arc(X-150+i*24,Y+110+(i%3)*14,5,0,7),c.set_source_rgb(*SOFT),c.fill()) for i in range(7)]
        rays(c,X,Y+10,150,205,14,e,DEEP,9,0,5.83)
        for q,s_ in((-1,'fork'),(1,'knife')): x=X+q*(R+70);ln(c,[(x,Y-60),(x,Y+230)],14);(ln(c,[(x-26,Y-190),(x-26,Y-90),(x+26,Y-90),(x+26,Y-190)],9),ln(c,[(x,Y-190),(x,Y-60)],9)) if q<0 else (c.new_path(),c.save(),c.translate(x,Y-130),c.scale(26,56),c.arc(0,0,1,0,7),c.restore(),O(c,(1,1,1),8))
        c.save();c.translate(X+215,Y-265);c.rotate(.1);pop(c,0,0,back(k+1.9,k+2.3,u) if u>k+1.9 else 0,lambda:(rr(c,-150,-50,300,100,12),O(c,ROSE,6),txt(c,'a first.',0,18,56,INKL,1,'Uns Ital')));c.restore()
    def three():
        ln(c,[(150,GY-4),(150,620)],14);ln(c,[(930,GY-4),(930,650)],12);rr(c,110,596,870,40,10);O(c,ROSE,8);c.new_path();c.arc(1000,730,50,0,7);O(c,(1,1,1),8);txt(c,'BUS',1000,746,40,DEEP,1,'Uns Sans');ln(c,[(1000,780),(1000,GY-4)],10)
        y=GY-.235*H_;rr(c,220,y+8,600,24,8);O(c,PALE,7);[ln(c,[(q,y+32),(q,GY-4)],14) for q in(270,770)]
        g=ss(l+1.6,l+2.0,u);r=ss(l+2.1,l+2.7,u)
        b=P_(c,340,H_,B,t,sit=1,look=.7,lookv=0,smile=mix(.05,.35,g),brow=.9,blush=.6,glowh=1,hl=(.05,.21),hr=(.12,.20),bl=1,br=1)
        a=P_(c,mix(600,560,r),H_,A,t,sit=1,look=mix(.2,-.6,g),lookv=.5*(1-g),smile=mix(-.25,.35,r),brow=.9,tilt=-.10*r,blush=mix(.2,.8,r),glowh=0,hl=(.05,.21),hr=(.12,.20),bl=1,br=1)
        say(c,430,755,['so. the chip.'],54,u,l+1.6,1,-70)
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
def thirdrow(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;s1=ss(l-.3,l+.12,u)
    def one():
        tw_=ss(k+1.7,k+2.0,u);n=ss(k-.1,k+.2,u)
        rr(c,440,640,250,330,6);O(c,(1,1,1),8);txt(c,'TONIGHT',565,712,48,DEEP,1,'Uns Sans');heart(c,565,800,50,DEEP);txt(c,'(a small thing)',565,900,32,INKL,1,'Uns Sans');txt(c,'19:00',565,945,40,INKL,1,'Uns Sans')
        a=P_(c,240,H_,A,t,look=.75,smile=.3,brow=1,blush=.7,hl=(-.055,.33),hr=mix((.055,.33),(.17+.02*math.sin(t*9),.08),n),br=1)
        P_(c,860,H_,B,t,look=-.7,smile=mix(.3,.55,tw_),brow=mix(.3,.9,tw_),blush=.6,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        say(c,250,715,['don’t come.'],48,u,.5,1-ss(k-.2,k,u),-10);say(c,250,715,['it’s small.'],50,u,k+.5,1,-10)
        if u>k+1.7: tx(c,250,590,'really small.',42,back(k+1.75,k+2.1,u),(1,1,1),-.03)
    def two():
        TY=1200;c.save()
        rr(c,-30,TY,300,GY-TY-2,4);O(c,PALE,8);cu=ss(l+.4,l+.9,u);H2=560
        c.save();c.translate(0,TY-GY);g=ss(l+1.2,l+1.6,u);P_(c,mix(60,150,cu),H2,A,t,look=.8,smile=mix(.0,.64,g),mouth_o=.8*cu*(1-g),brow=1,blush=.9,glowh=0,hl=(-.055,.33),hr=mix((.055,.33),(.04,-.0),g),br=1);c.restore()
        c.new_path();c.move_to(-30,560);c.line_to(96,560);[c.line_to(96-(i%2)*18,560+(i+1)*80) for i in range(8)];c.line_to(-30,1200);c.close_path();O(c,DEEP,7);[ln(c,[(20+i*34,566),(14+i*32,1190)],5) for i in range(2)];rr(c,-30,540,330,34,6);O(c,DEEP,7)
        for i,x in enumerate((400,580,800)):
            cl=.5+.5*math.sin(t*16)
            if i==2: up=ss(l+.2,l+.5,u);b=flip(c,x,H_,B,t,sit=1-up,look=.8,smile=.64,brow=.9,blush=1,glowh=1,hl=mix((.07,.05),(.12,.04),cl),hr=mix((.19,.05),(.13,.04),cl),bl=1,br=1)
            elif i==0: flip(c,x,570,G(1),t,sit=1,look=-.5 if u>l+1.4 else .7,smile=.0,brow=.8,hl=(.05,.21),hr=(.12,.2),bl=1,br=1)
            rr(c,x-6,GY-300+(40 if i else 0),64,298-(40 if i else 0),14);O(c,ROSE,7);txt(c,str(i+1),x+27,GY-190,56,INKL,1,'Uns Sans')
        if u>l+.3:
            hx,hy=800-.125*H_,GY-.66*H_;z=.6+.4*math.sin(t*16);[ln(c,[(hx+math.cos(a_)*34,hy+math.sin(a_)*34),(hx+math.cos(a_)*(44+20*z),hy+math.sin(a_)*(44+20*z))],7,DEEP) for a_ in(-2.8,-2.2,-1.6)]
        c.restore();e=back(l+1.9,l+2.3,u) if u>l+1.9 else 0;pop(c,500,640,e,lambda:(rr(c,-210,-56,420,112,14),O(c,(1,1,1),7),txt(c,'starts in 20 min',0,18,50,DEEP,1,'Uns Sans')))
        txt(c,'CLAP CLAP',860,705,46,INKL,ss(l+.6,l+.8,u),'Uns Sans')
    slide(c,-s1,one);slide(c,1-s1,two)
def bitcold(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=630;s1=ss(l-.3,l+.12,u);s2=ss(m-.3,m+.12,u)
    def one():
        g=ss(k-.05,k+.35,u);e=back(.5,.95,u)
        b=P_(c,250,H_,B,t,look=.8,smile=mix(-.1,.55,g),brow=mix(-.8,.6,g),lids=.9*(1-g),blush=.5,glowh=1,hl=mix((-.10,-.10),(-.055,.33),g),hr=mix((.10,-.10),(.15,.10),g),bl=-1,br=1)
        a=P_(c,830,H_,A,t,look=-.75,smile=mix(.05,.62,g),brow=.8*(1-g),blush=mix(.3,.8,g),glowh=g,hl=mix((-.055,.33),(-.15,.10),g),hr=(.055,.33),bl=-1)
        if g<1:
            x,y=b['head'];z=(t*1.1)%1;[ (c.new_path(),c.arc(x+20,y,110+((z+i/3)%1)*150,-.5,.5),c.set_line_width(7),c.set_source_rgb(*mix(DEEP,PAPER,(z+i/3)%1)),c.stroke()) for i in range(3)]
            L_=['tired?','hungry?','angry?','bees?'];i=int(u*1.25)%4;pop(c,300,665,e*(1-g),lambda:(cloudt(c,0,0,330,130,1,(1,1,1),-.2),txt(c,L_[i],0,16,54,INKL,1,'Uns Sans')))
        if g>0: say(c,300,715,['how are you?'],50,u,k,1,-40);say(c,790,715,['well…'],54,u,k+.55,1,30,ROSE);thread(c,b['heart'],a['heart'],60,g,t,n=g)
    def two():
        ln(c,[(330,GY-4),(330,640)],14);ln(c,[(980,GY-4),(980,640)],14);ln(c,[(310,640),(1000,640)],14)
        for i in range(8): e=back(l+.3+i*.16,l+.6+i*.16,u);r,q=divmod(i,4);y=694+r*290;(r==1 and i==4) and ln(c,[(330,930),(980,930)],12);pop(c,412+q*164,y,e,lambda:jacket(c,0,0,.86,(PALE,ROSE,(1,1,1),DEEP)[(i+r)%4]))
        P_(c,180,H_,B,t,look=mix(.8,-.1,ss(l+2.2,l+2.6,u)),smile=.6,brow=.8,blush=.8,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.16,.06),ss(l+.3,l+.6,u)),br=1)
    def three():
        sy=m+1.5;on=ss(m+2.5,m+3.0,u);X=790
        a=P_(c,X,H_,A,t,look=-.75,smile=mix(.05,.64,on),brow=.8,blush=mix(.6,1,on),glowh=1-on,hl=(-.055,.33),hr=(.055,.33))
        b=P_(c,mix(270,330,on),H_,B,t,look=.8,smile=mix(.2,.64,ss(sy,sy+.5,u)),brow=.9,blush=.9,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.22,.05),ss(sy+.3,sy+.7,u)*(1-on)),br=1)
        q=ss(sy+.4,sy+.8,u)
        if on>=1: jacket(c,X,GY-.70*H_,1,DEEP,0)
        elif q>.05: jacket(c,mix(b['hand'][0]+20,X,on),mix(b['hand'][1]+40,GY-.70*H_,on),q,DEEP,on<.1)
        say(c,700,715,['I am a bit cold.'],54,u,sy-.4,1,80,ROSE);thread(c,b['heart'],(X-40,a['heart'][1]),60,on,t,n=on)
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
for _n in 'h_jackets goodpot windowtable penguin lastchip thirdrow bitcold'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
