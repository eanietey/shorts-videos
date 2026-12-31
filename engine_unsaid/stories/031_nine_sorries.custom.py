# film 031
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
def door_(c,x,w=210,h=560): rr(c,x,GY-h,w,h,6);O(c,(1,1,1),9);rr(c,x+30,GY-h+40,w-60,h*.34,6);O(c,(1,1,1),5);rr(c,x+30,GY-h*.52,w-60,h*.40,6);O(c,(1,1,1),5);c.new_path();c.arc(x+28,GY-h*.56,10,0,7);O(c,DEEP,4)
def rain(c,t,x0,x1,y0,y1,a=1,n=26):
    for i in range(n): x=x0+(i*.618%1)*(x1-x0);y=y0+((i*.37+t*1.5)%1)*(y1-y0);ln(c,[(x,y),(x-8,y+38)],6,mix(PAPER,SOFT,a))
def tag(c,x,y,s,e,rot=-.06,size=52,col=ROSE):
    w=tw(c,s,size,'Uns Sans')+60;pop(c,x,y,e,lambda:(rr(c,-w/2,-size*.9,w,size*1.8,12),O(c,col,6),txt(c,s,0,size*.34,size,INKL,1,'Uns Sans')),rot)
def E_(a,u,w=.4): return back(a,a+w,u) if u>a else 0
def hat(c,b,col=ROSE,sc=1,ang=0):   # a paper party hat on a head
    x,y=b['head'];r=b['r'];c.save();c.translate(x,y);c.rotate(ang);c.scale(r*sc,r*sc);c.new_path();c.move_to(-.52,-.86);c.line_to(0,-1.95);c.line_to(.52,-.86);c.curve_to(.2,-.74,-.2,-.74,-.52,-.86);c.close_path();c.restore();O(c,col,6)
    c.save();c.translate(x,y);c.rotate(ang);c.scale(r*sc,r*sc);c.new_path();c.arc(0,-2.0,.17,0,7);c.restore();O(c,DEEP,4)
def seq(c,u,cuts,fs):   # small pictures that slide in after each other; cuts = when each new one starts
    s=[1]+[ss(q-.3,q+.12,u) for q in cuts]+[0]
    for i,f in enumerate(fs):
        if s[i]>0 and s[i+1]<1: slide(c,1-s[i]-s[i+1],f)
def boom(c,x,y,r,e,n=12,col=DEEP):   # one firework
    if 0<e<1: q=1-(1-e)**2;rays(c,x,y,r*q*.45,r*q,n,1,mix(col,PAPER,ss(.65,1,e)),8,0,6.2832*(1-1/n))
def cloudq(c,x,y,w,h,e,side,draw):   # a thought, with its small bubbles
    def f():
        rr(c,-w/2,-h/2,w,h,h*.40);O(c,(1,1,1),7);[(c.new_path(),c.arc(side*w*.12*(1-i*.5),h/2+26+i*34,16-i*6,0,7),O(c,(1,1,1),5)) for i in(0,1)];draw()
    pop(c,x,y,e,f)
def sitp(c,x,H,P,t,f=1,**k):
    rr(c,x-60,GY-.235*H+8,120,24,8);O(c,PALE,7);[ln(c,[(x+q*46,GY-.235*H+32),(x+q*46,GY-4)],13) for q in(-1,1)];o=(P_ if f>0 else flip)(c,x,H,P,t,sit=1,**k);return o
def mask(c,b):   # a sleeping mask pushed up on the forehead
    x,y=b['head'];r=b['r'];c.save();c.translate(x,y);c.scale(r,r);c.new_path();c.move_to(-.80,-.50);c.curve_to(-.4,-.82,.4,-.82,.80,-.50);c.curve_to(.62,-.12,.18,-.18,0,-.36);c.curve_to(-.18,-.18,-.62,-.12,-.80,-.50);c.close_path();c.restore();O(c,ROSE,5)
def bunny(c,x,y,s,f=1):   # one rabbit slipper
    c.save();c.translate(x,y);c.scale(s*f,s)
    for q in(0,1): c.save();c.translate(26+q*16,-44);c.rotate(-.35+q*.45);c.scale(9,30);c.new_path();c.arc(0,-.8,1,0,7);c.restore();O(c,ROSE,4)
    c.new_path();c.move_to(-34,0);c.curve_to(-40,-40,-6,-52,24,-48);c.curve_to(66,-44,72,-10,66,0);c.close_path();O(c,(1,1,1),6);c.new_path();c.arc(48,-26,4.5,0,7);c.set_source_rgb(*INKL);c.fill();c.restore()
def dotsd(c,X,H,n=9,sit=0):   # hearts printed on the pyjamas
    for i in range(n): r=i//3;q=i%3-1;heart(c,X+q*(26+r*9)+(8 if r%2 else 0),GY-(.60-.165*sit)*H+r*46,9,DEEP)
def sorry_(c,x,y,e,i,t,a=1,rot=0):
    def f(): rr(c,-88,-42,176,84,34);O(c,ROSE if i%3==0 else (1,1,1),6);txt(c,'sorry',0,17,52,INKL,1,'Uns Sans')
    pop(c,x,y,e,f,rot)
SPOT=[(545,-46),(735,-46),(925,-46),(565,-134),(755,-134),(940,-134),(645,-222),(835,-222),(740,-310)]
def mug(c,x,y,s,t,st=1): cup(c,x,y,s,(.97,.95,.99),st,t)
def p_sorry(c,u,t,at,d):   # one cup of coffee on top of nine sorries
    floor(c,GY);H_=640;X=250
    n=0
    for i,(x,y) in enumerate(SPOT):
        q=-.75+i*.33;e=E_(q,u,.25);
        if u>q: n+=1
        dr=(1-min(1,max(0,(u-q)/.25)))*-120;sorry_(c,x,GY+y+dr,e,i,t,1,.05*math.sin(i*2.3)+.012*math.sin(t*9+i))
    top=[0,-88,-88,-88,-88,-176,-176,-264,-264,-352][min(9,n)];w=.07*math.sin(t*8)
    cx,cy=740,GY-92-88*(ss(.10,.32,u)+ss(1.09,1.31,u)+ss(1.75,1.97,u));c.save();c.translate(cx,cy);c.rotate(w);mug(c,0,0,96,t);c.restore()
    b=P_(c,X,H_,A,t,look=.75,lookv=.35,smile=-.25,brow=1.4,blush=.9,glowh=1,hl=(-.055,.33),hr=(.15,.11+.008*math.sin(t*24)),br=1);x,y=b['hand'];ph(c,x+14,y-34,.15,1.05);fist(c,(x,y))
def h_pyj(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620
    def one():
        g=ss(2.0,2.5,u);sofa(c,470,960,H_)
        f=flip(c,740,H_,F,t,sit=1,look=.7,lookv=.1,smile=.62,brow=1.1,blush=.9,glowh=1,hl=(.05,.21),hr=(.14,-.02+.02*math.sin(t*8)),bl=1,br=1);dotsd(c,740,H_,6,1);mask(c,f)
        for q in(0,1): bunny(c,600-q*44+q*4,GY-2,.95,-1)
        x,y=f['hand'];ph(c,x-6,y-34,-.1,.95);fist(c,(x,y))
        a=P_(c,215,H_,A,t,look=.7,lookv=.2*(1-g),smile=mix(-.25,.55,g),brow=mix(1.4,.9,g),blush=.9,glowh=1,hl=(-.055,.33),hr=(.15,.12),br=1);x,y=a['hand'];ph(c,x+14,y-34,.15,1);fist(c,(x,y))
        say(c,600,740,['oh, thank','GOODNESS'],64,u,.55,1,110,ROSE)
    def two():
        a=P_(c,330,H_,A,t,look=.6,smile=.6,brow=1,blush=.9,glowh=1,hl=(-.055,.33),hr=(.15,.16),br=1);f=P_(c,750,H_,F,t,look=-.6,smile=.62,brow=1,blush=.9,glowh=1,hl=(-.15,.16),hr=(.055,.33),bl=-1);dotsd(c,750,H_);mask(c,f)
        [bunny(c,750+q*36-(0 if q>0 else 10),GY-2,.9,q) for q in(-1,1)];thread(c,a['heart'],f['heart'],70,1,t,n=ss(l+.2,l+1.2,u))
        m=l+3.1
        for i in range(5):
            hush=ss(m,m+.4,u) if i==2 else 0;y=640
            def f_(i=i):
                c.new_path();c.arc(0,0,56,0,7);O(c,mix(ROSE,(1,1,1),hush) if hush<1 else (1,1,1),7);txt(c,str(i+1),0,23,62,INKL,1,'Uns Sans')
            pop(c,190+i*175,y,E_(l+.3+i*.18,u)*(1+.12*hush),f_)
        if u>m+.3: tag(c,540,772,'shh',E_(m+.3,u),-.05,52,(1,1,1))
    seq(c,u,[l-.1],[one,two])
def goose_(c,x,y,s,t,f=1,shoe=1,run=1):
    z=math.sin(t*13)*run;c.save();c.translate(x,y);c.scale(s*f,s)
    for q in(-1,1): fx=q*20+q*z*36;ln(c,[(q*16,-92),(fx,-6),(fx+26,-4)],10,DEEP)
    c.save();c.translate(0,-6*abs(z));c.new_path();c.move_to(-150,-196);c.curve_to(-110,-180,-90,-214,-30,-216);c.curve_to(30,-220,58,-236,62,-300);c.curve_to(64,-340,66,-372,74,-396);c.curve_to(90,-440,156,-430,156,-388);c.curve_to(156,-364,130,-356,122,-340);c.curve_to(112,-290,126,-240,112,-170);c.curve_to(98,-100,30,-82,-30,-84);c.curve_to(-90,-88,-126,-130,-150,-196);c.close_path();O(c,(1,1,1),8)
    w=.25*math.sin(t*15)*run;c.save();c.translate(20,-176);c.rotate(w);c.new_path();c.move_to(20,-14);c.curve_to(-30,-50,-90,-40,-130,-24);c.curve_to(-90,20,-20,40,20,-14);c.close_path();O(c,PALE,6);c.restore()
    c.new_path();c.move_to(150,-402);c.line_to(204,-384);c.line_to(150,-368);c.close_path();O(c,ROSE,6);c.new_path();c.arc(118,-398,8,0,7);c.set_source_rgb(*INKL);c.fill();ln(c,[(98,-420),(130,-412)],7)
    if shoe: c.save();c.translate(196,-352);c.rotate(.5+.12*z);snk(c,0,0,.95);c.restore()
    c.restore();c.restore()
def snk(c,x,y,s,f=1):   # a trainer with its laces hanging
    c.save();c.translate(x,y);c.scale(s*f,s);c.new_path();c.move_to(-60,30);c.line_to(-60,-34);c.curve_to(-40,-22,-26,-26,-14,-36);c.curve_to(10,-6,60,-8,72,30);c.close_path();O(c,DEEP,6);rr(c,-66,24,144,18,8);O(c,(1,1,1),5);[ln(c,[(-4+i*17,-20+i*12),(-20+i*17,-4+i*10)],5,PAPER) for i in range(3)];c.restore()
def goose(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;g0=k+1.75
    def one():
        cr=ss(k+.1,k+.5,u);a=P_(c,270,H_,A,t,look=.7,smile=mix(.25,-.1,cr),brow=1,blush=.6,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.15,.10),ss(.6,1,u)),br=1);f=P_(c,820,H_,F,t,look=-.7,smile=.3,brow=mix(.6,1.3,cr),blush=.5,glowh=1)
        def pc():   # the postcard version
            rr(c,-210,-140,420,280,12);O(c,(1,1,1),8);c.new_path();c.arc(142,-78,36,0,7);O(c,ROSE,6);c.new_path();c.move_to(-206,40);[c.line_to(-206+i*20.6,40+10*math.sin(i*.9+t*2)) for i in range(21)];c.line_to(206,136);c.line_to(-206,136);c.close_path();O(c,PALE,5);txt(c,'lovely!',-60,0,74,INKL,1,'Uns Ital')
            if cr>0: ln(c,[(-180,110),(mix(-180,180,cr),mix(110,-110,cr))],16,DEEP)
        pop(c,545,672,E_(.15,u)*.84,pc,-.05)
    def two():
        q=ss(g0-.1,l,u);v=u-g0;gx=mix(520,760,q);goose_(c,gx,GY-2,1.02,t,1)
        z=math.sin(t*11);X=mix(130,290,q);a=P_(c,X,H_*.98,A,t,look=.8,smile=-.1,mouth_o=1.3,brow=1.5,blush=.8,glowh=0,lean=.14,fl=-.05-.11*z,fr=.05+.11*z,hl=(-.12,.12+.04*z),hr=(.26,-.03+.03*z),bl=-1,br=1)
        [ln(c,[(gx-240-i*20,GY-150-i*70),(gx-190-i*20,GY-150-i*70)],7,SOFT) for i in range(3)]
        for i in range(4): e=(t*1.4+i/4)%1;c.new_path();c.arc(gx-120-120*e,GY-16-46*e,16*(1-e)+2,0,7);O(c,(1,1,1),4)
        tag(c,800,610,'honk',E_(g0+.6,u)*(1+.05*math.sin(t*16)),-.08,66,(1,1,1))
    def three():
        z=math.sin(t*12);sofa(c,520,980,H_);f=flip(c,780,H_,F,t,sit=1,look=.7,smile=.66,brow=1.2,blush=1,glowh=1,tilt=.06*z,hl=(.05,.21),hr=(.13,.03+.02*z),bl=1,br=1)
        a=P_(c,270,H_,A,t,look=.65,smile=.1,mouth_o=1.2+.5*z,brow=1.4,blush=1,glowh=1,lean=.10,hl=(-.27,-.04+.07*z),hr=(.27,-.04+.07*z),bl=-1,br=1,fl=-.10,fr=.08)
        say(c,360,690,['HONK'],70,u,l+1.2,1,-60);say(c,770,690,['again!'],66,u,l+.35,1,40,ROSE)
    seq(c,u,[g0-.1,l-.05],[one,two,three])
def cardig(c,x,y,s,hole=0,patch=0,rot=0,flap=0):   # held up by the shoulders, sleeves out
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for q in(-1,1):
        c.save();c.translate(q*78,18);c.rotate(-q*(.62+flap));c.new_path();c.move_to(-34*1,-6);c.line_to(34,-6);c.line_to(30,186);c.line_to(-30,186);c.close_path();O(c,ROSE,8);rr(c,-36,180,72,30,8);O(c,(1,1,1),6)
        if q>0:
            if hole>.05 and patch<.5: c.save();c.translate(0,98);c.scale(1,1.2);c.new_path();[c.line_to(math.cos(i*.5236)*(22+(i%2)*6)*hole,math.sin(i*.5236)*(22+(i%2)*6)*hole) for i in range(12)];c.close_path();c.restore();O(c,INKL,3)
            if patch>.02: c.save();c.translate(0,98);c.scale(patch,patch);c.new_path();c.arc(0,0,42,0,7);O(c,(1,1,1),7);heart(c,0,4,30,DEEP);[ln(c,[(math.cos(i*.7854)*34,math.sin(i*.7854)*34),(math.cos(i*.7854)*50,math.sin(i*.7854)*50)],5) for i in range(8)];c.restore()
        c.restore()
    c.new_path();c.move_to(-40,-10);c.curve_to(-70,-8,-100,0,-108,24);c.line_to(-100,262);c.line_to(100,262);c.line_to(108,24);c.curve_to(100,0,70,-8,40,-10);c.line_to(0,92);c.close_path();O(c,ROSE,8);ln(c,[(0,92),(0,262)],6);rr(c,-104,250,208,28,8);O(c,(1,1,1),6);[(c.new_path(),c.arc(17,126+i*46,8,0,7),O(c,(1,1,1),4)) for i in range(3)];c.restore()
def cardi(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610;p=k+2.75
    sd=ss(k+.1,k+1.0,u);bk=ss(p-.2,p+.7,u);pt=E_(p-.45,u,.35);bo=ss(l,l+.5,u)
    x=mix(mix(420,660,sd),420,bk);x=mix(x,540,bo);y=GY-430-70*math.sin(math.pi*sd)-70*math.sin(math.pi*bk)+6*math.sin(t*2)
    Xa,Xf=mix(165,190,bo),mix(915,890,bo)
    fr_=lambda X,P,g,look:P_(c,X,H_,P,t,look=look,smile=mix(.25,.62,g),brow=mix(.7,1.2,bo),blush=.7,glowh=1,hl=(-.055,.33) if look>0 else to(X,H_,(max(X-190,x+215*.86),GY-330)),hr=(.055,.33) if look<0 else to(X,H_,(min(X+190,x-215*.86),GY-330)),br=1,bl=-1)
    a=fr_(Xa,A,bk,.75);f=fr_(Xf,F,ss(k+.9,k+1.3,u),-.75)
    cardig(c,x,y,1.02,1,pt,.04*math.sin(t*2.3),.05*math.sin(t*3)+.10*bo)
    if u<k: rays(c,x,y+110,250,290,8,ss(.5,1,u)*0,DEEP)
    z=E_(k+.2,u)*(1-ss(p-.5,p-.3,u));tag(c,540,660,'one hole',z,-.04,56,(1,1,1));tag(c,540,660,'one patch',E_(p-.1,u)*(1-ss(l-.15,l+.05,u)),.04,58)
    if bo>0:
        for X,s in((230,-1),(850,1)): say(c,X,690,['yours?'],56,u,l+.25+(.35 if s>0 else 0),1,-40*s,ROSE if s>0 else (1,1,1))
    if u<k: thread(c,a['heart'],f['heart'],-60,1,t,n=ss(.2,1.2,u)) if 0 else None
def cowp(c,x,y,s,t,ch=0):
    c.save();c.translate(x,y);c.scale(s,s);[ln(c,[(q,-90),(q,0)],15) for q in(-96,-58,66,102)];bz(c,(-128,-190),(-170,-170),(-156,-110),(-166+8*math.sin(t*4),-80),7);rr(c,-130,-216,262,140,50);O(c,(1,1,1),8)
    for a,b,r in((-70,-176,30),(20,-120,26),(64,-186,22)): c.save();c.translate(a,b);c.scale(1.35,.9);c.new_path();c.arc(0,0,r,0,7);c.restore();O(c,INKL,3)
    c.save();c.translate(170,-222);c.rotate(.05*math.sin(t*5));[(c.new_path(),c.move_to(q*36,-34),c.curve_to(q*60,-50,q*84,-40,q*86,-22),c.curve_to(q*66,-14,q*48,-14,q*36,-20),c.close_path(),O(c,PALE,5)) for q in(-1,1)];rr(c,-44,-54,88,104,38);O(c,(1,1,1),7);rr(c,-52,14,104,56,28);O(c,ROSE,7);[(c.new_path(),c.arc(q*18,40,5,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];[(c.new_path(),c.arc(q*20,-12,7,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];c.restore();c.restore()
def wheel_(c,x,y,r,t,v=6): c.new_path();c.arc(x,y,r,0,7);O(c,INKL,4);c.new_path();c.arc(x,y,r*.52,0,7);O(c,(1,1,1),4);[ln(c,[(x,y),(x+math.cos(t*v+i*2.094)*r*.48,y+math.sin(t*v+i*2.094)*r*.48)],6) for i in range(3)]
def carp(c,t,g=0,talk=0,cowd=0,sm=.3):   # a big friendly car with two people in it
    j=3*math.sin(t*14);c.save();c.translate(0,j);H_=560;up=78
    c.new_path();c.move_to(140,GY-300);c.curve_to(190,GY-520,230,GY-596,330,GY-600);c.line_to(690,GY-600);c.curve_to(790,GY-596,850,GY-480,890,GY-300);c.close_path();O(c,(1,1,1),10);ln(c,[(530,GY-598),(530,GY-300)],8)
    c.save();c.translate(0,-up);f=P_(c,665,H_,F,t,sit=1,look=mix(.65,.2,talk),smile=sm,brow=.8,blush=.7,glowh=1,hl=(.05,.21),hr=(.18,.13),bl=1,br=1);a=P_(c,375,H_,A,t,sit=1,look=mix(.55,-.2,cowd),smile=sm,brow=.8,blush=.7,glowh=1,hl=(.05,.21),hr=(.10,.21),bl=1,br=1);c.restore()
    c.new_path();c.move_to(70,GY-70);c.line_to(76,GY-250);c.curve_to(80,GY-296,120,GY-306,160,GY-306);c.line_to(870,GY-306);c.curve_to(960,GY-296,1010,GY-250,1012,GY-190);c.line_to(1012,GY-70);c.close_path();O(c,ROSE,10);ln(c,[(530,GY-300),(530,GY-76)],6);[(rr(c,q,GY-240,56,16,7),O(c,(1,1,1),5)) for q in(200,570)];c.new_path();c.arc(980,GY-190,24,0,7);O(c,(1,1,1),6);c.restore()
    for x in(260,830): wheel_(c,x,GY-72,74,t)
    return a,f
def cow(c,u,t,at,d):
    k=at(1);l=at(2);m=at(3);floor(c,GY);say_=k+2.2
    def road(v=1):
        for i in range(7): x=(i*200-t*260)%1400-160;ln(c,[(x,GY-6),(x,GY-150)],9,SOFT)
        for y in(GY-120,GY-70): ln(c,[(-50,y),(1130,y)],5,SOFT)
        for i in range(4): x=(i*340-t*70)%1360-140;c.new_path();c.arc(x,GY-420,64,0,7);O(c,(1,1,1),6);ln(c,[(x,GY-356),(x,GY-160)],9)
    def one():
        road();carp(c,t,talk=ss(say_-.1,say_+.2,u),sm=.35)
        n=int(ss(k,k+1.2,u)*120);z=ss(k-.1,k+.1,u)*(1-ss(say_-.3,say_-.1,u));tag(c,540,650,'%d:%02d'%(n//60,n%60),z,0,70,(1,1,1))
    def oneb():   # the cow, not very interested
        v=(u-k-1.6)*60;c.save();c.translate(560+v,GY-300);c.scale(.42,.42);c.translate(-540,-GY);carp(c,t,talk=1,sm=.5);c.restore();ln(c,[(-50,GY-296),(1130,GY-296)],6);[ln(c,[(q*190-60,GY-296),(q*190-60,GY-350)],8,SOFT) for q in range(7)]
        cowp(c,330,GY-10,1.75,t);[ln(c,[(q-14,GY-34-h_),(q,GY-4),(q+14,GY-38)],7,SOFT) for q,h_ in((60,6),(690,10),(800,0),(930,8),(1010,2))]
        say(c,690+v,790,['cow.'],78,u,say_+.05,1,10,ROSE)
    def two():   # two strangers in a lift
        rr(c,190,560,700,GY-562,8);O(c,(1,1,1),10);rr(c,470,580,140,60,10);O(c,INKL,3);n=9-int((u-l)*1.1);c.save();txt(c,str(max(1,n)),540,628,50,(1,1,1),1,'Uns Sans');c.restore();c.save();c.select_font_face('Uns Sans');c.restore()
        for X,q,G_ in((360,1,G(0)),(720,-1,G(1))):
            b=P_(c,X,560,G_,t,look=-q*.55+.2*math.sin(t*1.7+q),lookv=-.7,smile=-.15,brow=1.2,blush=.0);x,y=b['head']
            for i in range(2): e=(t*.6+i*.5+q*.2)%1;c.new_path();yy=y-40+120*e;xx=x-q*84;c.move_to(xx,yy-22);c.curve_to(xx+18,yy,xx+12,yy+14,xx,yy+14);c.curve_to(xx-12,yy+14,xx-18,yy,xx,yy-22);c.close_path();O(c,(1,1,1),5)
        def dd(): rr(c,-110,-52,220,104,50);O(c,PALE,7);[(c.new_path(),c.arc(-50+i*50,0,12,0,7),c.set_source_rgb(*INKL),c.fill()) for i in range(3)]
        pop(c,540,770,E_(l+.4,u)*(1+.05*math.sin(t*9)),dd)
    def three():
        road();a,f=carp(c,t,sm=.6);heart(c,540,690+8*math.sin(t*3),56*ss(m+.4,m+.8,u)+.1,ROSE)
    seq(c,u,[k+1.9,l,m-.15],[one,oneb,two,three])
def spid(c,x,y,s,t,hat_=0):
    c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):
        for i in range(4): z=5*math.sin(t*7+i+q);ln(c,[(q*30,-46+i*12),(q*(74+i*6),-92+i*30+z),(q*(96+i*3),-34+i*18*.6+z)],7)
    c.new_path();c.arc(0,-40,42,0,7);O(c,INKL,3)
    for q in(-1,1): c.new_path();c.arc(q*15,-48,12,0,7);O(c,(1,1,1),2);c.new_path();c.arc(q*15,-46,5,0,7);c.set_source_rgb(*INKL);c.fill()
    c.save();bz(c,(-12,-24),(-4,-16),(4,-16),(12,-24),4,(1,1,1));c.restore();c.restore()
def spider(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;en=k+.1
    def one():
        br=ss(k+1.2,k+1.6,u)
        z=math.sin(t*7);f=P_(c,560,H_,F,t,look=.5,smile=.1,mouth_o=1.1+.4*z,brow=1.4,blush=.9,glowh=1,hl=(-.26,-.10+.03*z),hr=(.26,-.10-.03*z),bl=-1,br=1)
        for i,(X,q) in enumerate(((800,G(0)),(965,G(4)))): P_(c,X,H_*(.97+.06*i),q,t,look=-.7,smile=.2,mouth_o=.8*br,brow=1.4,blush=.5,hl=(-.055,.33),hr=(.055,.33))
        # A comes in on the left
        e=ss(en,en+.7,u);st=math.sin(u*11)*.03*(1-ss(en+.6,en+.8,u))*(u>en)
        rr(c,28,GY-600,216,598,6);O(c,PALE,9)
        a=P_(c,mix(-140,170,e),H_*.97,A,t,look=.75,smile=mix(.1,.45,br),brow=1.3,blush=mix(.4,1.3,br),glowh=1,fl=-.042-st,fr=.042+st)
        def im():   # what they are picturing
            rr(c,-330,-150,660,250,100);O(c,(1,1,1),8);[(c.new_path(),c.arc(40,120,13,0,7),O(c,(1,1,1),5)) for i in(0,)];c.save();rr(c,-326,-146,652,242,96);c.clip();spid(c,130,100,2.15,t)
            c.restore();X,Y=-160,70;c.save();c.translate(X,Y-0);c.scale(.36,.36);c.translate(0,-GY);person(c,0,GY,560,A,t,look=.8,smile=.4,brow=-.5,hl=(-.055,.33),hr=(.24,-.02),br=1);c.restore();ln(c,[(X+44,Y-124),(X+92,Y-168)],8,DEEP);[star_(c,X-90+i*30,Y-150+(i%2)*26,13) for i in range(2)]
        pop(c,610,648,E_(.6,u,.5)*.93,im)
    def two():
        x,y=700,GY-6;c.new_path();c.move_to(x-150,y-380);c.line_to(x+150,y-380);c.line_to(x+124,y);c.line_to(x-124,y);c.close_path();O(c,(1,1,1),9);
        c.save();c.translate(0,0);spid(c,x+40*math.sin(t*1.5),y-4,.34,t);c.restore();ln(c,[(x-112,y-340),(x-100,y-160)],7,SOFT)
        a=P_(c,250,H_,A,t,look=.75,lookv=.45,smile=.05,brow=1.5,blush=1,glowh=1,lean=-.06,hl=(-.10,.20),hr=(.16,.08+.008*math.sin(t*25)),br=1,bl=-1);X,Y=a['hand'];c.new_path();c.arc(X+20,Y+4,96,0,7);O(c,PALE,9);c.new_path();c.arc(X+20,Y+4,20,0,7);O(c,ROSE,6)
        e=E_(l+.8,u);tag(c,x,GY-520,'actual size',e,-.04,58);e>.5 and (ln(c,[(x,GY-460),(x+10,GY-90)],7,DEEP),ln(c,[(x-14,GY-122),(x+10,GY-90),(x+30,GY-124)],7,DEEP))
    seq(c,u,[l-.05],[one,two])
def star_(c,x,y,r): c.new_path();[c.line_to(x+math.sin(i*.6283)*(r if i%2==0 else r*.45),y-math.cos(i*.6283)*(r if i%2==0 else r*.45)) for i in range(10)];c.close_path();O(c,DEEP,3)
def lighter(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=660;X=540;q=l+.75;dn=ss(q,q+.28,u);bo=.018*math.sin((u-q)*16)*math.exp(-max(0,u-q-.25)*5)*(u>q+.25);up=(1-dn)*(.115+.004*math.sin(t*20))+bo
    en=ss(.0,.7,u)
    # the hall mirror
    rr(c,250,548,580,GY-560,150);O(c,(1,1,1),12);rr(c,274,572,532,GY-608,130);O(c,(1,1,1),5);[ln(c,[(730+i*30,640+i*20),(660+i*30,760+i*20)],7,SOFT) for i in(0,1)]
    # keys on a hook, a little table
    ln(c,[(120,800),(120,840)],10);[(ln(c,[(120+z*8,862),(120+z*24,950)],10,DEEP),ln(c,[(120+z*24,948),(120+z*24+18,944)],9,DEEP),ln(c,[(120+z*20,926),(120+z*20+18,922)],9,DEEP)) for z in(-1,1)];c.new_path();c.arc(120,846,20,0,7);O(c,(1,1,1),6)
    rr(c,880,GY-250,170,20,6);O(c,(1,1,1),7);[ln(c,[(z,GY-230),(z,GY-4)],12) for z in(900,1030)];c.new_path();c.move_to(930,GY-252);c.line_to(918,GY-340);c.line_to(1012,GY-340);c.line_to(1000,GY-252);c.close_path();O(c,ROSE,7);[bz(c,(965,GY-340),(965+z*20,GY-380),(965+z*50,GY-400),(965+z*56,GY-440+4*math.sin(t*2+z)),7) for z in(-1,0,1)]
    a=P_(c,X,H_,A,t,look=.15*math.sin(t*1.1),smile=mix(-.02,.6,ss(q,q+.5,u)),lids=mix(.25,.0,dn)+.9*(1 if q<u<q+.0 else 0),brow=mix(.2,.9,dn),blush=mix(.3,.9,dn),glowh=.01,hl=(-.05,.30),hr=(.05,.30))
    s=GY-.70*H_;y0=s+.045*H_-up*H_;W_=.150*H_
    for z in(-1,1): c.new_path();c.move_to(X+z*W_*.72,y0+4);c.curve_to(X+z*W_*1.10,y0+6,X+z*W_*1.22,y0+40,X+z*W_*1.26,y0+90);c.line_to(X+z*W_*1.34,s+.30*H_);c.line_to(X+z*W_*.86,s+.31*H_);c.line_to(X+z*W_*.66,s+.12*H_);c.close_path();O(c,PALE,8);fist(c,(X+z*W_*1.10,s+.33*H_),14)
    c.new_path();c.move_to(X-22,s-2);c.curve_to(X-60,y0-16,X-W_*.7,y0-6,X-W_*.98,y0+26);c.line_to(X-W_*.98,s+.44*H_);c.line_to(X+W_*.98,s+.44*H_);c.line_to(X+W_*.98,y0+26);c.curve_to(X+W_*.7,y0-6,X+60,y0-16,X+22,s-2);c.close_path();O(c,(1,1,1),8);ln(c,[(X,s+4),(X,s+.44*H_)],6);[(c.new_path(),c.arc(X+20,s+80+i*62,9,0,7),O(c,INKL,2)) for i in range(3)];heart(c,X-48,s+.13*H_,26,DEEP)
    if dn>.6:
        e=ss(q+.2,q+.6,u);[(ln(c,[(X+z*(W_*1.15),y0-70),(X+z*(W_*1.15),y0-24)],10,DEEP),ln(c,[(X+z*(W_*1.15)-15,y0-42),(X+z*(W_*1.15),y0-22),(X+z*(W_*1.15)+15,y0-42)],10,DEEP)) for z in(-1,1)] if e>.3 else None
        for i in range(6): v=(u-q)*.8;v<1.2 and (c.new_path(),c.arc(X+(i-2.5)*70,GY-20-50*math.sin(min(1,v)*3.14)*(1+i%2),9*max(.1,1-v*.8),0,7),O(c,(1,1,1),3))
    tag(c,850,650,'since March',E_(l+1.9,u),.05,50)
def plenty(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610
    def one():   # the bus stop
        ln(c,[(890,GY-4),(890,GY-620)],14);rr(c,810,GY-700,160,110,14);O(c,ROSE,8);txt(c,'BUS',890,GY-628,58,INKL,1,'Uns Sans')
        P_(c,190,H_,G(1),t,look=.7,smile=.0,brow=1.3);b=P_(c,500,H_,B,t,look=.2,smile=.62,brow=1,blush=1,glowh=0,hl=(-.13,.16),hr=(.055,.33),bl=-1);mask(c,b)
        X=500;s=GY-.70*H_;W_=.115*H_;c.new_path();c.move_to(X-20,s);c.line_to(X-.09*H_,s+.04*H_);c.line_to(X-W_,s+.36*H_);c.line_to(X+W_,s+.36*H_);c.line_to(X+.09*H_,s+.04*H_);c.line_to(X+20,s);c.close_path();O(c,(1,1,1),7);[ln(c,[(X+q*26,s+30),(X+q*32,s+.35*H_)],7,DEEP) for q in(-2,-1,0,1,2)]
        over(c,b,X,H_,(-.13,.16),-1);x,y=b['handl'];c.save();c.translate(x-20,y+40);c.scale(.9,.9);[(c.new_path(),c.arc(q*26,-58,15,0,7),O(c,ROSE,5)) for q in(-1,1)];c.save();c.scale(1,1.15);c.new_path();c.arc(0,22,38,0,7);c.restore();O(c,ROSE,6);c.new_path();c.arc(0,-34,36,0,7);O(c,ROSE,6);[(c.new_path(),c.arc(q*13,-38,4.5,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];c.restore();fist(c,(x,y))
        [bunny(c,X+q*36,GY-2,.9,q) for q in(-1,1)]
    def two():
        g=ss(k+2.5,k+3.0,u);a=P_(c,280,H_,A,t,look=.7,smile=mix(.3,.6,g),brow=1,blush=1,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.16,.12),ss(k+.6,k+1,u)),br=1);f=P_(c,800,H_,F,t,look=-.7,smile=mix(.2,.64,g),brow=mix(.8,1.3,g),blush=mix(.3,1.2,g),glowh=1,hl=mix((-.055,.33),(-.02,.085),g),bl=-1,hr=(.055,.33))
        say(c,430,740,['you’re so easy','to be around.'],60,u,k+1.7,1,-70,ROSE);thread(c,a['heart'],f['heart'],110,g,t,n=g)
    def three():
        q=l+1.55;a=P_(c,200,H_,A,t,look=.7,smile=mix(.0,.62,ss(q,q+.5,u)),brow=1,blush=.9,glowh=1,hl=(-.055,.33),hr=(.055,.33));f=P_(c,890,H_,F,t,look=-.7,smile=.6,brow=1,blush=.9,glowh=1,hl=(-.055,.33),hr=(.055,.33));mask(c,f);dotsd(c,890,H_);[bunny(c,890+z*36,GY-2,.85,z) for z in(-1,1)]
        for i in range(8):   # eight of them float away
            x,y=((445,-46),(640,-46),(450,-134),(640,-134),(450,-222),(640,-222),(450,-310),(640,-310))[i];e=ss(q-.35+i*.07,q+.55+i*.07,u);yy=GY+y-900*e*e
            if yy>560: sorry_(c,x+30*math.sin(e*5+i),yy,(1-ss(.55,.9,e))*.98,i+1,t,1,.05*math.sin(i*2.3)+.3*e*math.sin(i))
        s=ss(q+.2,q+.7,u);y=mix(GY-400,GY-46,s);sorry_(c,545,y,1+.18*s,0,t);c.save();c.translate(545,y-50-4*s);c.rotate(.05*math.sin(t*7)*(1-s));mug(c,0,0,100,t);c.restore();rays(c,545,GY-90,170,210,9,ss(q+.8,q+1.1,u),DEEP,9,-2.95,-.19)
        tag(c,545,690,'one is plenty',E_(q+.85,u),-.04,60)
    seq(c,u,[k-.1,l-.1],[one,two,three])
for _n in 'p_sorry h_pyj goose cardi cow spider lighter plenty'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
