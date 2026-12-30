# film 019: the sofa, the banana and the duck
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
def trainer(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-90,-30);c.line_to(-84,-110);c.curve_to(-50,-96,-40,-104,-24,-116);c.curve_to(10,-70,50,-64,84,-54);c.curve_to(104,-46,108,-36,106,-26);c.close_path();O(c,ROSE,7);rr(c,-100,-34,214,36,16);O(c,(1,1,1),7);[ln(c,[(-14+i*22,-88+i*14),(-30+i*22,-66+i*12)],6) for i in range(3)];c.restore()

def umb(c,x,y,s,rot=0,op=1):   # x,y = the hand on the stick
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ln(c,[(0,60),(0,-250)],8);bz(c,(0,60),(0,92),(-34,92),(-34,64),8)
    if op: 
        c.new_path();c.move_to(-190,-150);c.curve_to(-170,-330,170,-330,190,-150)
        for i in range(4): a=190-i*95;c.curve_to(a-20,-182,a-75,-182,a-95,-150)
        c.close_path();O(c,DEEP,7);bz(c,(-95,-150),(-80,-220),(-40,-270),(0,-284),5);bz(c,(95,-150),(80,-220),(40,-270),(0,-284),5);ln(c,[(0,-284),(0,-306)],8)
    else: c.new_path();c.move_to(-10,-262);c.line_to(10,-262);c.line_to(34,-40);c.line_to(-34,-40);c.close_path();O(c,DEEP,7);ln(c,[(-28,-90),(28,-90)],5)
    c.restore()
def duck_(c,x,y,s,t,f=1,feet=1):
    c.save();c.translate(x,y+4*math.sin(t*4));c.scale(s*f,s)
    if feet: [ln(c,[(q,-14),(q,0),(q+20,0)],7,DEEP) for q in(-20,22)]
    c.new_path();c.move_to(-120,-104);c.curve_to(-96,-92,-60,-96,-20,-92);c.curve_to(30,-90,20,-120,30,-150);c.curve_to(40,-206,116,-206,120,-150);c.curve_to(122,-112,94,-106,96,-70);c.curve_to(98,-10,30,-10,-10,-12);c.curve_to(-76,-14,-112,-40,-120,-104);c.close_path();O(c,(1,1,1),7)
    c.new_path();c.move_to(116,-160);c.curve_to(150,-160,168,-148,170,-140);c.curve_to(150,-130,130,-130,114,-134);c.close_path();O(c,ROSE,6)
    c.new_path();c.arc(86,-158,7,0,7);c.set_source_rgb(*INKL);c.fill();bz(c,(-60,-70),(-50,-30),(10,-30),(24,-66),6);c.restore()
def key_(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ln(c,[(26,0),(110,0)],13);ln(c,[(84,0),(84,26)],11);ln(c,[(106,0),(106,30)],11);c.new_path();c.arc(0,0,30,0,7);O(c,DEEP,8);c.new_path();c.arc(0,0,11,0,7);O(c,(1,1,1),5);c.restore()
def door_(c,x,w=210,h=560): rr(c,x,GY-h,w,h,6);O(c,(1,1,1),9);rr(c,x+30,GY-h+40,w-60,h*.34,6);O(c,(1,1,1),5);rr(c,x+30,GY-h*.52,w-60,h*.40,6);O(c,(1,1,1),5);c.new_path();c.arc(x+28,GY-h*.56,10,0,7);O(c,DEEP,4)
def rain(c,t,x0,x1,y0,y1,a=1,n=26):
    for i in range(n): x=x0+(i*.618%1)*(x1-x0);y=y0+((i*.37+t*1.5)%1)*(y1-y0);ln(c,[(x,y),(x-8,y+38)],6,mix(PAPER,SOFT,a))
def tag(c,x,y,s,e,rot=-.06,size=52,col=ROSE):
    w=tw(c,s,size,'Uns Sans')+60;pop(c,x,y,e,lambda:(rr(c,-w/2,-size*.9,w,size*1.8,12),O(c,col,6),txt(c,s,0,size*.34,size,INKL,1,'Uns Sans')),rot)
def E_(a,u,w=.4): return back(a,a+w,u) if u>a else 0
def h_sofa(c,u,t,at,d):
    floor(c,GY);k=at(1);on=ss(k-.15,k+.3,u);H_=440
    if on<1:
        for i in range(6): ln(c,[(-20+i*190+ -40*(u%1)*0,GY-0),(-20+i*190,GY-0)],1)
        z=math.sin(t*9);fl=min(4,1+int(max(0,u+.1)/.42));X=400+z*7
        c.save();c.translate(X,GY-424);c.rotate(.04*z);c.scale(.92,.92);c.translate(-400,-GY);sofa(c,190,610,620);c.restore()
        b=P_(c,X,H_,B,t,look=.1,lookv=-.2,smile=-.35,brow=.9,lids=.25,blush=1,glowh=0,hl=(-.21,-.245+.01*z),hr=(.21,-.245-.01*z),bl=-1,br=1)
        [ln(c,[(b['head'][0]+q*(80+i*14),b['head'][1]-20+i*34),(b['head'][0]+q*(104+i*14),b['head'][1]-34+i*34)],7,DEEP) for q in(-1,1) for i in(0,1)]
        g=ss(1.5,2.0,u);a=P_(c,860,600,A,t,look=-.7,lookv=-.15,smile=mix(.3,.62,g),brow=.8,blush=.5,glowh=0,hl=mix((-.055,.33),(-.20,.03),g),hr=(.055,.33),bl=-1)
        if g>.1: x,y=a['handl'];banana(c,x-20,y-6,1.15*g,-.5)
        rr(c,56,1000,120,150,10);O(c,(1,1,1),7);txt(c,'floor',116,1040,34,INKL,1,'Uns Sans');txt(c,str(fl),116,1122,84,DEEP,1,'Uns Sans')
    else:
        sofa(c,150,620,620);b=P_(c,390,620,B,t,sit=1,look=.5,smile=.5,lids=.35,blush=1,glowh=1,hl=(-.05,.21),hr=(.15,.03),bl=1,br=1);banana(c,b['hand'][0]+4,b['hand'][1]-24,1,-.9)
        P_(c,850,620,A,t,look=-.7,smile=.62,brow=.8,blush=.7,glowh=0,hl=(-.055,.33),hr=(.055,.33))
        for i in range(5):
            e=E_(k+.35+i*.17,u);last=i==4
            def f(i=i,last=last):
                w=1+(.08*math.sin(t*7) if last and u>k+2.4 else 0);c.scale(w,w);rr(c,-70,-70,140,140,18);O(c,ROSE if last else (1,1,1),7)
                if last: txt(c,'?',0,32,96,INKL,1,'Uns Sans')
                else: heart(c,0,2,40,DEEP)
            pop(c,190+i*175,650,e,f)
def banana(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-70,-30);c.curve_to(-50,40,40,50,82,-14);c.curve_to(70,-20,66,-22,62,-26);c.curve_to(30,8,-20,6,-48,-38);c.close_path();O(c,ROSE,6);ln(c,[(74,-20),(88,-38)],9);c.restore()
def sparekey(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;s1=ss(k-.3,k+.12,u)
    def one():
        b=P_(c,330,H_,B,t,look=.6,lookv=.1,smile=.55,brow=.6,blush=.7,glowh=1,hl=(-.055,.33),hr=(.17,-.03),br=1);x,y=b['hand']
        key_(c,x+14,y-30,1.0,.9+.1*math.sin(t*4))
        rr(c,600,690,340,330,20);O(c,(1,1,1),8)
        for i in range(3): X=670+i*100;ln(c,[(X,740),(X,762)],8);c.new_path();c.arc(X,764,9,0,7);O(c,INKL,2)
        key_(c,670,800,.62,1.57);pop(c,770,800,E_(.55,u),lambda:key_(c,0,0,.9,1.57));key_(c,870,800,.62,1.57);tag(c,770,962,'yours',E_(.9,u),-.04,44)
    def two():
        ar=ss(l-.1,l+.55,u);sh=ss(l+1.2,l+1.6,u);door_(c,800);rain(c,t,20,760,560,GY-30,1,18)
        X=mix(-160,270,ar);j=4*math.sin(t*40)*(1-sh)
        a=P_(c,640+j,H_,A,t,look=mix(-.2,-.75,ar),smile=mix(-.3,.62,ar),brow=.9,blush=.6,glowh=0,hl=mix((-.05,.12),(-.055,.33),ar),hr=mix((.05,.12),(.055,.33),ar),bl=-1,br=1)
        for q in(-1,1):
            x=640+j+q*.042*H_+q*12
            if sh<.5: rr(c,x-24,GY-26,52,24,11);O(c,ROSE,5);ln(c,[(x-10,GY-25),(x-10,GY-3)],4,DEEP);ln(c,[(x+4,GY-25),(x+4,GY-3)],4,DEEP)
            else: trainer(c,x,GY-2,.42)
        tag(c,250,660,'March',E_(k+.7,u)*(1-ss(l-.3,l,u)),-.08,60)
        b=P_(c,X,H_,B,t,look=.8,smile=.55,brow=.7,blush=.8,glowh=1,hl=(-.16,.04),hr=mix((.16,.10),(.055,.33),sh),bl=-1,br=1)
        x,y=b['handl'];key_(c,x-6,y-34,.85,-1.3)
        if sh<1: x,y=b['hand'];group(c,1-sh,lambda:(trainer(c,x+20,y+58,.5),trainer(c,x+52,y+80,.5)))
    slide(c,-s1,one);slide(c,1-s1,two)
def boss(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;y=GY-.235*H_;rr(c,130,y+8,820,26,8);O(c,PALE,7);[ln(c,[(q,y+34),(q,GY-4)],14) for q in(190,890)];rr(c,130,y-130,820,24,8);O(c,PALE,6)
    talk=u<l-.1;g=ss(l+.15,l+.5,u)
    a=P_(c,310,H_,A,t,sit=1,look=.7,smile=.1,brow=-.6*(1-g)+.4*g,mouth_o=(.5+.5*math.sin(t*14)) if talk else 0,blush=.8,glowh=0,hl=(.05,.21),hr=(.17+.02*math.sin(t*7),.04+.03*math.sin(t*9)) if talk else (.12,.20),bl=1,br=1)
    b=flip(c,770,H_,B,t,sit=1,look=.75,smile=mix(.3,-.05,g),brow=mix(.5,1.1,g),mouth_o=.9*g,blush=.7,glowh=1,hl=(.05,.21),hr=mix((.12,.20),(.085,-.03),g),bl=1,br=1)
    if g<.5:
        say(c,350,700,['so my boss…'],54,u,.35 if u<k-.2 else -9,1-ss(l-.1,l+.1,u),-60)
        n=int(min(11,max(0,(u-k-.4)/(max(.8,l-k-1.0))*11)))
        for i in range(n):
            q,r=divmod(i,5);X=640+q*120
            ln(c,[(X+r*20,640),(X+r*20,730)],9,DEEP) if r<4 else ln(c,[(X-12,724),(X+74,646)],9,DEEP)
    say(c,700,700,['he didn’t.'],62,u,l+.75,1,60,ROSE)
    if u>l+.75: hx,hy=b['head'];rays(c,hx,hy,96,130,6,ss(l+.75,l+1,u),DEEP,8,-2.5,-.6)
def umbrella(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;s1=ss(l-.3,l+.12,u)
    def one():
        g=ss(k-.1,k+.5,u);X=mix(300,150,ss(k+.8,k+2.6,u));rain(c,t,20,1060,600,GY-20,1,30)
        c.save();c.new_path();c.move_to(570,860);c.line_to(1010,860);c.line_to(1000,GY-3);c.line_to(590,GY-3);c.close_path();c.set_source_rgb(*PAPER);c.fill();c.restore()
        a=P_(c,740,H_,A,t,look=-.6,smile=.55,brow=.6,blush=.8,glowh=0,hl=(-.055,.33),hr=mix((.055,.33),(.075,.03),g),br=1)
        b=P_(c,X,H_,B,t,look=.7,smile=.5,lids=.2*g,brow=.7,blush=.7,glowh=1,hl=(-.055,.33),hr=mix((.10,.03),(.055,.33),g),br=1)
        x,y=(b['hand'][0]*(1-g)+a['hand'][0]*g,b['hand'][1]*(1-g)+a['hand'][1]*g);umb(c,x,y,1.0)
        g>.5 and over(c,a,740,H_,(.075,.03),1)
        if g>.5: hx,hy=b['head'];[ln(c,[(hx+q,hy+46+((t*2+i*.3)%1)*60),(hx+q,hy+66+((t*2+i*.3)%1)*60)],7,DEEP) for i,q in enumerate((-88,90,-100,104))]
        say(c,330,700,['it’s only drizzle.'],52,u,k+1.1,1,-60)
    def two():
        door_(c,90,230,600);rr(c,430,GY-190,130,188,12);O(c,(1,1,1),7);ln(c,[(438,GY-60),(552,GY-60)],5,SOFT);r=1+.05*math.sin(t*5);c.save();c.rectangle(300,500,400,GY-190-496);c.clip();umb(c,495,GY-150,1.12,.07,0);c.restore()
        umb_y=GY-420;a=P_(c,810,H_+20,A,t,look=mix(-.7,.3,ss(l+1.7,l+2.1,u)),lookv=mix(.2,-.4,ss(l+1.7,l+2.1,u)),smile=mix(-.05,.25,ss(l+1.7,l+2.1,u)),brow=.9,blush=1,glowh=0,hl=(-.055,.33),hr=(.055,.33))
        rays(c,495,umb_y,90,140,7,ss(l+.3,l+.7,u),DEEP,9,-2.7,-.44)
        tag(c,495,690,'since May',E_(l+.7,u),-.05,54)
    slide(c,-s1,one);slide(c,1-s1,two)
def duck(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;s1=ss(l-.3,l+.12,u)
    def one():
        a=P_(c,230,H_,A,t,look=.6,lookv=.2,smile=mix(-.25,.45,ss(k+.6,k+1.1,u)),brow=mix(-.3,.9,ss(.6,.9,u)),blush=.6,glowh=0,hl=(-.055,.33),hr=(.13,.05),br=1);ph(c,a['hand'][0]+6,a['hand'][1]-34,.1)
        X,Y,W2,H2=460,590,500,720;rr(c,X,Y,W2,H2,56);O(c,(1,1,1),11);rr(c,X+190,Y+24,120,16,8);O(c,PALE,3)
        def pic(): rr(c,-190,-190,380,380,22);O(c,PALE,6);c.save();c.rectangle(-184,-184,368,368);c.clip();ln(c,[(-190,110),(190,110)],6,SOFT);duck_(c,-20,140,1.35,t,1,0);[bz(c,(-180+i*130,150),(-150+i*130,136),(-120+i*130,164),(-90+i*130,150),6,SOFT) for i in range(3)];c.restore()
        pop(c,X+W2/2,Y+290,E_(.45,u),pic)
        e=E_(k+.35,u);pop(c,X+W2/2,Y+590,e,lambda:(rr(c,-190,-46,380,92,46),O(c,(1,1,1),6),txt(c,'no words',0,16,46,SOFT,1,'Uns Ital')))
        tag(c,230,665,'April',E_(k+1.7,u),-.07,56)
    def two():
        for i,(n,q) in enumerate((('Tue',250),('Wed',640))):
            def cal(i=i,n=n):
                rr(c,-165,-170,330,350,18);O(c,(1,1,1),8);c.save();rr(c,-165,-170,330,350,18);c.clip();c.new_path();c.rectangle(-165,-170,330,82);O(c,ROSE if i else PALE,6);c.restore();txt(c,n,0,-112,54,INKL,1,'Uns Sans')
                if i: duck_(c,-14,140,1.0,t)
                else: cloudt(c,0,-10,220,100,1,PALE,-.2);[ln(c,[(-60+j*40,76+((t*1.6+j*.3)%1)*40),(-66+j*40,104+((t*1.6+j*.3)%1)*40)],7,SOFT) for j in range(4)]
            pop(c,q,740,E_(l+.15+i*.65,u),cal)
        g=ss(l+1.7,l+2.2,u);a=P_(c,360,430,A,t,look=.5,lookv=-.3,smile=mix(.05,.64,g),brow=.9,blush=mix(.4,1,g),glowh=g,hl=(-.055,.33),hr=mix((.055,.33),(.03,.06),g),br=1)
        g2=ss(l+1.9,l+2.5,u);duck_(c,mix(1250,760,g2),GY-2,1.15,t,-1)
    slide(c,-s1,one);slide(c,1-s1,two)
def sister(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;e=ss(.4,1.1,u);w=ss(l+.1,l+.5,u)
    b=P_(c,190,H_,B,t,look=.5,lookv=.1,smile=mix(-.1,.2,w),brow=.9,blush=.5,glowh=1,hl=(-.055,.33),hr=(.085,-.075),br=1);ph(c,b['hand'][0]+4,b['hand'][1]-12,.12,.9)
    f=P_(c,890,H_,F,t,look=-.5,smile=mix(.2,.5,w),brow=.7,blush=.5,glowh=0,hl=(-.085,-.075),hr=mix((.055,.33),(-.02,-.02),0),bl=-1);ph(c,f['handl'][0]-4,f['handl'][1]-12,-.12,.9)
    p=curve((b['head'][0]+90,b['head'][1]-60),(f['head'][0]-90,f['head'][1]-60),-70,30,6,t);n=max(2,int(31*e));dash(c);ln(c,p[:n],8,DEEP);dash(c,0)
    a=P_(c,540+30*math.sin(t*.8),500,A,t,look=.2*math.sin(t*.8),lookv=.2,smile=.55,blush=.7,glowh=0,hl=(-.055,.33),hr=(.07,.04),br=1);x,y=a['hand'];rr(c,x-26,y-40,54,54,10);O(c,ROSE,6);c.new_path();c.arc(x+36,y-14,14,-1.4,1.4);c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke()
    say(c,310,690,['is she OK?','really?'],50,u,k+1.1,1-ss(l-.2,l,u),-50);say(c,380,700,['don’t say I asked.'],52,u,l+.05,1,-70,ROSE)
def sendit(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);n=at(4);H_=630;s1=ss(k-.3,k+.12,u);s2=ss(l-.3,l+.12,u);s3=ss(n-.3,n+.12,u)
    def one():
        for i,(nm,x,s,q) in enumerate((('your guess',310,72,.5),('how it felt',740,175,2.0))):
            pop(c,x,980,E_(q,u,.55)*(1+.03*math.sin(t*5+i)),lambda s=s,i=i:heart(c,0,0,s,DEEP if i else ROSE));txt(c,nm,x,1290,54,INKL,ss(q,q+.3,u),'Uns Sans')
        rays(c,740,980,215,262,13,ss(2.4,2.8,u),DEEP,9,0,5.8)
    def two():
        for i in range(4): duck_(c,-190+i*(255+(i==3)*20)+min(2.2,u-k)*70,GY-2,(1.4,.9,.9,.9)[3-i],t+i*.4)
        P_(c,540,H_,G(1),t,look=.3,smile=.6,blush=.5,hl=(-.16,.02),hr=(.16,.02),bl=-1,br=1) if 0 else None
        tag(c,540,760,'just likes ducks',E_(k+1.3,u),-.04,62)
    def three():
        g=ss(m+.2,m+.7,u);a=P_(c,240,H_,A,t,look=.4,lookv=.35*(1-g),smile=mix(.2,.62,g),brow=.8,blush=.9,glowh=1,hl=(-.055,.33),hr=(.13,.06),br=1);ph(c,a['hand'][0]+6,a['hand'][1]-34,.1)
        r=ss(m+1.3,m+1.8,u);b=P_(c,850,H_,B,t,look=-.6*r,lookv=.3*(1-r),smile=mix(.05,.64,r),brow=mix(.3,1,r),blush=mix(.3,1,r),glowh=r,hl=(-.13,.06),hr=(.055,.33),bl=-1);ph(c,b['handl'][0]-6,b['handl'][1]-34,-.1)
        if u<m: q=1+int(t*3)%3;tx(c,540,760,'.'*q if q else '',84,E_(l+.5,u),(1,1,1))
        else: tx(c,540,mix(760,600,g),'still thinking',58,E_(m+.05,u),ROSE);tx(c,540,mix(860,704,g),'about that sofa',58,E_(m+.5,u),ROSE);tx(c,540,808,'thank you',58,E_(m+1.5,u),ROSE)
        thread(c,a['heart'],b['heart'],70,r,t,n=r)
    def four():
        g=ss(n+.35,n+.9,u);a=P_(c,360,H_,A,t,look=.7,smile=.6,brow=.9,blush=1,glowh=1,hl=(-.055,.33),hr=mix((.10,.12),(.20,.04),g),br=1)
        b=P_(c,770,H_,B,t,look=-.7,smile=.64,brow=mix(.5,1.1,g),blush=1,glowh=1,hl=mix((-.055,.33),(-.17,.04),g),hr=(.055,.33),bl=-1);umb(c,a['hand'][0]+8,a['hand'][1]+10,.95,0,0);over(c,a,360,H_,mix((.10,.12),(.20,.04),g),1)
        rays(c,a['hand'][0]+8,a['hand'][1]-140,130,175,9,ss(n+.8,n+1.2,u),DEEP,9,-3.0,-.14)
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0 and s3<1: slide(c,1-s2-s3,three)
    if s3>0: slide(c,1-s3,four)
for _n in 'h_sofa sparekey boss umbrella duck sister sendit'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
