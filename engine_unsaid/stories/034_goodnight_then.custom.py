# film 034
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
def jar(c,x,y,s,t=0,lid=1):   # a jar of pickles, y = its bottom
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-62,-150,124,150,24);O(c,ROSE,8)
def cloud_(c,x,y,w,h,e,side,draw): cloudq(c,x,y,w,h,e,side,draw)
def hugmini(c,t,s=.27):   # two tiny people in a hug
    c.save();c.scale(s,s);c.translate(0,-GY+300);hug(c,0,560,t);c.restore()
def hug(c,x,h,t,e=1,gl=1):   # a real hug: close, arms around
    d=mix(150,62,e);b=P_(c,x+d,h,B,t,look=-.6,smile=.6,lids=1.2*e,brow=1.1,blush=1.4,glowh=0,tilt=-.13*e,hr=(.055,.33),hl=mix((-.055,.33),(-.24,.12),e),bl=-1)
    a=P_(c,x-d,h*.97,A,t,look=.6,smile=.62,lids=1.2*e,brow=1.1,blush=1.5,glowh=0,tilt=.13*e,hl=(-.055,.33),hr=mix((.055,.33),(.24,.04),e),br=1)
    if e>.5: over(c,a,x-d,h*.97,(.24,.04),1);over(c,b,x+d,h,(-.24,.12),-1)
    return a,b
def lampf(c,x): ln(c,[(x,GY-4),(x,GY-470)],12);rr(c,x-50,GY-24,100,20,8);O(c,(1,1,1),6);c.new_path();c.move_to(x-44,GY-560);c.line_to(x+44,GY-560);c.line_to(x+82,GY-450);c.line_to(x-82,GY-450);c.close_path();O(c,ROSE,8)
def stairs(c,x,n=5,w=74,h=56,f=1):   # going up to the right
    c.new_path();c.move_to(x,GY-4)
    for i in range(n): c.line_to(x+f*i*w,GY-4-(i+1)*h);c.line_to(x+f*(i+1)*w,GY-4-(i+1)*h)
    c.line_to(x+f*n*w,GY-4);c.close_path();O(c,(1,1,1),9)
def p_night(c,u,t,at,d):   # arms open, then the arms drop
    floor(c,GY);H_=600;g=ss(1.0,1.5,u);o=1-g
    lampf(c,975);b=P_(c,800,H_,B,t,look=-.75,smile=mix(.35,.05,g),brow=mix(1.2,1.8,g),blush=1,glowh=1,hl=mix((-.13,.08),(-.055,.33),g),hr=(.055,.33),bl=-1)
    z=.02*math.sin(t*10)*o;a=P_(c,455,H_,A,t,look=mix(.75,-.7,g),smile=mix(.5,-.2,g),brow=mix(1.5,.3,g),blush=1.4,glowh=1,hl=mix((-.14,.02+z),(-.055,.33),g),hr=mix((.20,-.02-z),(.055,.33),g),bl=-1,br=1)
    cloud_(c,190,760,250,230,E_(-.4,u)*(1-ss(.95,1.2,u)),1,lambda:hugmini(c,t,.30));say(c,520,745,['goodnight, then.'],52,u,1.15,1,-50)
    if g>0: heart(c,645,1020,60*(1-.25*g),ROSE);bz(c,(649,995),(633,1012),(661,1024),(643,1050),6) if g>.6 else None
    else: heart(c,645,1020,60*(1+.06*math.sin(t*9)),ROSE)
def h_loud(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620;q=1.35
    def one():
        sh=ss(q,q+.25,u);j=6*math.sin(t*46)*sh*(1-ss(q+.9,q+1.3,u));y=GY-200+j
        rr(c,120,GY-420,44,416,14);O(c,(1,1,1),9);rr(c,930,GY-300,40,296,14);O(c,(1,1,1),9);rr(c,150,GY-190,790,110,16);O(c,(1,1,1),9)
        rr(c,176,GY-268,230,92,40);O(c,(1,1,1),8)   # pillow
        c.save();c.translate(850,y-28);c.rotate(-math.pi/2);c.translate(0,-GY);person(c,0,GY,600,A,t,look=.15,lookv=-.2,smile=-.25,brow=.1,blush=1.2,glowh=0);c.restore()
        c.new_path();c.move_to(420,GY-130);c.curve_to(420,y-110,470,y-120,560,y-104);c.curve_to(700,y-100,840,y-128,934,y-84);c.line_to(948,GY-60);c.line_to(420,GY-60);c.close_path();O(c,ROSE,10);[bz(c,(520+i*130,GY-100),(540+i*130,GY-150),(530+i*130,GY-190),(570+i*130,GY-230),6,DEEP) for i in range(3)]
        rays(c,290,y-60,190,250+14*math.sin(t*20),11,sh,DEEP,10,-3.0,-.14);tag(c,640,GY-520,'STILL.',E_(.45,u),-.05,70,(1,1,1));tag(c,640,GY-520,'VERY STILL.',E_(q,u)*(1+.05*math.sin(t*22)*(1-ss(q+1,q+1.3,u))),.04,82)
    def two():
        w=.012*math.sin(t*22);a=P_(c,540,H_,A,t,look=.05,lookv=.05,smile=-.15,brow=1.6,blush=1.2,glowh=1,hl=(-.13+w,.18),hr=(.13+w,.18),bl=-1,br=1)
        c.save();c.new_path();pts=[(330,GY-4),(318,GY-470),(360,GY-640),(470,GY-690),(640,GY-676),(735,GY-610),(764,GY-420),(752,GY-4)];[c.line_to(*p) for p in pts];c.close_path();c.c.set_source_rgba(.90,.90,.92,.42);c.c.fill();c.restore();ln(c,pts+[pts[0]],10)
        [ln(c,p,7,SOFT) for p in([(380,GY-560),(380,GY-430)],[(412,GY-580),(412,GY-500)],[(700,GY-230),(700,GY-110)],[(672,GY-190),(672,GY-120)])];[(c.new_path(),c.move_to(X-14,GY-60*0-4),c.line_to(X,GY+0),c.line_to(X+14,GY-4)) for X in(1,)];c.new_path()
        [ (lambda k_:(c.new_path(),c.arc(X,GY-300+k_*260,8*(1-k_*.3),0,7),O(c,(1,1,1),4)))((t*.5+X*.37)%1) for X in(318+452,304)]
        for i,(x,y) in enumerate(((165,760),(165,1010),(915,760),(915,1010))):
            g=ss(l+4.0,l+4.3,u) if i==3 else 0;e=E_(l+2.0+i*.25,u)*(1+g*(.18+.05*math.sin(t*9)));pop(c,x,y,e,lambda i=i:(c.new_path(),c.arc(0,0,74,0,7),O(c,ROSE if i<3 or g<.5 else (1,1,1),8),txt(c,str(i+1),0,28,80,INKL,1,'Uns Sans')))
    seq(c,u,[l-.1],[one,two])
def kitty(c,x,y,s,t,f=1,walk=0,look=0):
    c.save();c.translate(x,y);c.scale(s*f,s);z=16*math.sin(t*12)*walk
    bz(c,(-120,-110),(-210,-120),(-200+14*math.sin(t*3),-230),(-160+22*math.sin(t*3),-270),20);[ln(c,[(q,-60),(q+(z if i%2 else -z),-8)],20) for i,q in enumerate((-96,-62,50,84))]
    rr(c,-130,-150,250,110,54);O(c,PALE,9);[ln(c,[(-60+i*36,-146),(-56+i*36,-112)],8) for i in range(3)]
    c.save();c.translate(130,-190);[(c.new_path(),c.move_to(q*66,-26),c.line_to(q*58,-96),c.line_to(q*14,-58),c.close_path(),O(c,PALE,8)) for q in(-1,1)];c.new_path();c.arc(0,0,68,0,7);O(c,PALE,8);[(c.new_path(),c.arc(q*24+8,-8,8,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];c.new_path();c.move_to(0,12);c.line_to(16,12);c.line_to(8,22);c.close_path();O(c,DEEP,3);ln(c,[(-8,34),(8,28),(24,34)],5);[ln(c,[(q*44+8,16+j*12),(q*84+8,10+j*18)],4) for q in(-1,1) for j in(0,1)];c.restore();c.restore()
def cat(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=620;q=k+1.75
    def zero():
        w=.02*math.sin(t*14);a=P_(c,250,H_,A,t,look=.7,smile=-.05,brow=1.9,blush=1.5,glowh=1,hl=(-.02,.10+w),hr=(.04,.10+w),bl=-1,br=1);b=P_(c,850,H_,B,t,look=-.2,lookv=.4,smile=.2,brow=1,blush=.7,glowh=1,hl=(-.02,.19),hr=(.10,.17),bl=-1);rr(c,800,GY-430,130,92,8);O(c,(1,1,1),7);ln(c,[(865,GY-430),(865,GY-338)],5)
        dash(c);ln(c,[(340,GY-330),(740,GY-330)],8,SOFT);dash(c,0);txt(c,'4 metres',540,GY-360,52,INKL,1,'Uns Sans')
    def one():
        W_=['Can','I','have','a','hug?'];X=[185,340,520,690,880]
        for i,w in enumerate(W_): tag(c,X[i],690+(i%2)*26,w,E_(k+.05+i*.2,u),.05*(-1)**i,62,ROSE if i==4 else (1,1,1))
        a=P_(c,540,H_*.9,A,t,look=.1,lookv=-.5,smile=.05,brow=1.8,blush=1.5,glowh=1);tag(c,850,1080,'5 words',E_(k+1.2,u),-.05,58,(1,1,1))
        ln(c,[(0,0)],1,PAPER)
    def two():
        g=ss(q+1.05,q+1.35,u);a=P_(c,270,H_,A,t,look=.65,lookv=.4,smile=mix(.45,-.15,g),brow=1.7,blush=1.4,glowh=1,hl=mix((-.05,.16),(-.055,.33),g),hr=mix((.20,.04),(.055,.33),g),br=1);x=mix(720,1330,ss(q+1.15,q+2.1,u));kitty(c,x,GY-4,1.15,t,-1 if g<.5 else 1,g)
        say(c,400,745,['can I have','a hug?'],56,u,q+.15,1-ss(q+1.0,q+1.2,u),-90);u<q+1.1 and say(c,770,980,['…'],70,u,q+.75,1,-60)
        if u>q+1.5: [(c.new_path(),c.arc(700+i*66,GY+36+(i%2)*20,9,0,7),c.set_source_rgb(*SOFT),c.fill()) for i in range(6)]
    def three():
        for i,(X,s,n) in enumerate(((290,'offered',6),(790,'asked',4))):
            e=ss(l+.3+i*1.2,l+1.0+i*1.2,u);tag(c,X,(GY-455,GY-335)[i],s,E_(l+.2+i*1.2,u),0,56,ROSE if i==0 else (1,1,1))
            for j in range(n): v=E_(l+.3+i*1.2+j*.12,u);pop(c,X+(-62 if j%2==0 else 62),GY-70-(j//2)*124,v,lambda:(rr(c,-54,-54,108,108,22),O(c,(1,1,1),7),heart(c,0,6,34,DEEP)))
        g=ss(m+.2,m+.7,u)
        if g>0:   # an umbrella-less shelter: a shield against a no
            c.save();c.translate(790,GY-560);c.scale(max(.02,g),max(.02,g));c.new_path();c.move_to(-90,-120);c.curve_to(-40,-120,-20,-140,0,-160);c.curve_to(20,-140,40,-120,90,-120);c.curve_to(96,0,60,70,0,110);c.curve_to(-60,70,-96,0,-90,-120);c.close_path();O(c,PALE,9);txt(c,'no',0,6,70,DEEP,1,'Uns Sans');c.restore()
    seq(c,u,[k-.1,q-.05,l-.1],[zero,one,two,three])
def fridge_(c,x,open_=0,hum=0):
    rr(c,x-150,GY-690,300,680,28);O(c,(1,1,1),10);ln(c,[(x-150,GY-450),(x+150,GY-450)],8);ln(c,[(x-116,GY-600),(x-116,GY-500)],14);ln(c,[(x-116,GY-400),(x-116,GY-260)],14);rr(c,x-10,GY-620,100,80,6);O(c,ROSE,5);heart(c,x+40,GY-580,18,(1,1,1));[ln(c,[(x+z,GY-10),(x+z,GY-4)],22) for z in(-100,100)]
def toast_(c,x,y,e,t):
    rr(c,x-120,y-150,240,146,34);O(c,(1,1,1),9);[(rr(c,x+z-34,y-150-60*e,68,70,16),O(c,ROSE,7)) for z in(-46,46)] if e>.02 else None;rr(c,x-120,y-128,240,124,34);O(c,(1,1,1),9);ln(c,[(x+136,y-90),(x+136,y-50)],16);[(c.new_path(),c.arc(x+q*24,y-66,6,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)]
def sigh(c,x,y,e,f=1):
    if 0<e<1: a=math.sin(e*math.pi);[bz(c,(x+f*40*i*0,y+i*26),(x+f*60,y-26+i*26),(x+f*110,y+26+i*26),(x+f*(120+110*e),y+i*26),9*a+.5,SOFT) for i in(-1,0,1)]
def fridge2(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.55
    def zero():
        a=P_(c,270,H_,A,t,look=.6,smile=-.15,brow=.8,blush=1.2,glowh=1,hl=(.05,.10),hr=(-.05,.12),bl=-1,br=1);b=P_(c,840,H_,B,t,look=-.6,smile=.1,brow=1.9,blush=.6,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        def dr(): txt(c,'guess.',0,24,70,DEEP,1,'Uns Sans')
        cloud_(c,390,640,300,130,E_(.3,u),-1,dr);[txt(c,'?',790+i*56,720-14*math.sin(t*4+i),70+i*8,INKL,min(1,E_(.7+i*.15,u)),'Uns Sans') for i in range(3)]
    def one():
        tabl(c,520,930,GY-250);toast_(c,725,GY-250,ss(k+.7,k+.8,u)*(1-.3*ss(k+.8,k+1.0,u)),t);a=P_(c,300,H_,A,t,look=.7,lookv=.2,smile=-.25,mouth_o=.5*(k+.25<u<k+1.2),brow=.6,blush=1.1,glowh=1);sigh(c,390,870,(u-k-.2)/1.1);say(c,380,725,['haaah.'],64,u,k+.3,1,-50)
    def two():
        fridge_(c,790);a=P_(c,300,H_,A,t,look=.7,smile=-.3,mouth_o=.6*(q+.2<u<q+1.4),brow=.6,blush=1.1,glowh=1,lean=.05);sigh(c,400,870,(u-q-.1)/1.3);say(c,350,725,['HAAAAH.'],66,u,q+.15,1,-50)
    def three():
        fridge_(c,700);g=ss(l+1.0,l+1.4,u);a=P_(c,190,H_,A,t,look=.65,smile=-.3,brow=-.1,blush=1.3,glowh=1,hl=(.05,.10),hr=(-.05,.12),bl=-1,br=1);b=P_(c,455,H_,B,t,look=.75,smile=.05,brow=1.6,blush=.7,glowh=1,lean=.08,hl=(-.055,.33),hr=(.17,-.02),br=1)
        x,y=b['hand'];c.new_path();c.arc(x+30,y,34,0,7);O(c,ROSE,8);bz(c,(x-2,y+6),(x-60,y+80),(b['head'][0]+40,b['head'][1]+130),(b['head'][0]+62,b['head'][1]+12),7);fist(c,(b['head'][0]+62,b['head'][1]+10),12);fist(c,(x-2,y+2))
        say(c,440,675,['I hear it too.'],56,u,l+.9,1,-20)
        if u>l+.4: rays(c,x+30,y,48,74,5,.5+.5*math.sin(t*12),DEEP,7,-1.2,1.2)
    seq(c,u,[k-.1,q-.05,l-.1],[zero,one,two,three])
def bikeL(c,x,y,s,rot,t):   # a small bike
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for X in(-110,110): c.new_path();c.arc(X,-70,66,0,7);c.set_source_rgb(*INKL);c.set_line_width(12);c.stroke();[ln(c,[(X,-70),(X+math.cos(i*.785+t)*60,-70+math.sin(i*.785+t)*60)],4,SOFT) for i in range(8)]
    ln(c,[(-110,-70),(-50,-170),(80,-170),(0,-70),(-110,-70)],12,DEEP);ln(c,[(0,-70),(-60,-196)],12,DEEP);ln(c,[(110,-70),(76,-210),(44,-220)],12,DEEP);rr(c,-98,-212,76,20,10);O(c,INKL,3);c.restore()
def plaster(c,x,y,s,rot): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-60,-20,120,40,20);O(c,ROSE,6);rr(c,-20,-20,40,40,4);O(c,(1,1,1),5);c.restore()
def bike(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);q=k+1.35;q2=k+2.5;H_=620;h=400
    def zero():
        a=P_(c,800,H_,A,t,look=-.7,lookv=.2,smile=.1,brow=1.5,blush=1,glowh=1);kid=P_(c,300,h,A,t,look=.6,smile=.6,brow=1.3,blush=1.3,glowh=1,hr=(.16,-.12+.03*math.sin(t*9)),br=1);tag(c,300,850,'aged 6',E_(.35,u),-.05,56);tag(c,800,690,'now',E_(.6,u),.05,56,(1,1,1))
    def one():
        f=ss(k+.5,k+.8,u);x=mix(240,520,ss(k-.2,k+.7,u))
        if f<.5: bikeL(c,x,GY-4,1,0,t*6);c.save();c.translate(x-40,-128);P_(c,0,h,A,t,sit=1,look=.7,smile=.6,brow=1.4,blush=1,glowh=1,hl=(.12,.08),hr=(.22,.10),bl=1,br=1,shadow=0);c.restore()
        else: bikeL(c,330,GY-62,1,-.45,.4);P_(c,690,h,A,t,sit=1,look=-.3,smile=-.3,brow=1.9,blush=1.4,glowh=1,hl=(.03,.18),hr=(.16,.20),bl=1,br=1);rays(c,570,GY-40,80,140,6,ss(k+.7,k+.9,u),DEEP,9,-2.1,-1.0)
    def two():
        cl=ss(q2-.05,q2+.15,u);z=.035*math.sin(t*24)*cl
        for i,(X,P) in enumerate(((130,G(0)),(335,G(1)),(950,G(2)))): P_(c,X,560,P,t,look=(.6,.5,-.6)[i],lookv=.3,smile=.6,brow=1.3,blush=.6,hl=mix((-.055,.33),(.02-z,.13),cl),hr=mix((.055,.33),(.08+z,.13),cl),bl=-1,br=1);rays(c,X+22,GY-.70*560+66,40,66,5,cl*(math.sin(t*24)<0),DEEP,6,-2.6,-.5)
        a=P_(c,640,h,A,t,look=.05,smile=.35,brow=1.9,blush=1.4,glowh=1,hl=(-.055,.33),hr=(.055,.33),lean=-.05*math.sin(t*3));plaster(c,652,GY-62,.42,.1) if 0 else None;x=640+.045*h;c.new_path();c.arc(x,GY-80,13,0,7);O(c,DEEP,5);rays(c,x,GY-80,22,44,6,.6+.4*math.sin(t*8),DEEP,6,-1.2,1.2)
        say(c,640,890,['didn’t hurt!'],56,u,q+.1,1,10)
    def three():
        a=P_(c,400,H_,A,t,look=.2,smile=.12,brow=1.8,blush=1.2,glowh=1,hl=(-.055,.33),hr=(.055,.33));e=l+.2
        say(c,300,745,['didn’t hurt!'],54,u,l+.1,1-ss(l+1.4,l+1.6,u),60);say(c,360,745,['ow.'],78,u,l+1.65,1,30,ROSE)
        for i,(x,y,s,r_) in enumerate(((730,760,1.5,-.2),(850,930,1.5,.25),(700,1090,1.5,.1),(880,1240,1.5,-.15))): pop(c,x,y,E_(l+1.7+i*.18,u),lambda s=s:plaster(c,0,0,s,0),r_)
    seq(c,u,[k-.15,q-.05,l-.1],[zero,one,two,three])
def grump(c,x,y,r,s=1):   # a cross face on a stick
    c.save();c.translate(x,y);c.scale(s,s);ln(c,[(0,r*.9),(0,r*2.4)],13);c.new_path();c.arc(0,0,r,0,7);O(c,(1,1,1),9);[(c.new_path(),c.arc(q*r*.36,-r*.05,r*.11,0,7),c.set_source_rgb(*INKL),c.fill(),ln(c,[(q*r*.14,-r*.26),(q*r*.62,-r*.48)],9)) for q in(-1,1)];bz(c,(-r*.36,r*.52),(-r*.2,r*.24),(r*.2,r*.24),(r*.36,r*.52),9);c.restore()
def mask2(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.45
    def zero():
        e=ss(.5,.9,u);hy=GY-.86*H_;hx=540;x2=mix(790,hx,e);yy=mix(960,hy,e);hd=to(540,H_,(x2,yy+165));hd=(hd[0],min(.27,hd[1]));a=P_(c,540,H_,A,t,look=0,smile=.1,brow=1.5,blush=1.2,glowh=1,hl=(-.055,.33),hr=hd,br=1);hx,hy=a['head'];grump(c,mix(790,hx,e),mix(960,hy,e),88);over(c,a,540,H_,hd,1)
    def one():
        v=ss(k,k+1.3,u);clockf(c,790,800,130,1+7*v,0) ;tabl(c,520,960,GY-230);cup(c,740,GY-232,70,ROSE,0,t);a=sitp(c,300,H_,A,t,look=.5,smile=-.35,brow=-.6,blush=1.1,glowh=1,hl=(.05,.12),hr=(-.02,.14),bl=-1,br=1);tag(c,790,1020,'since lunch',E_(k+.7,u),-.04,54,(1,1,1))
    def two():
        a=P_(c,540,H_,A,t,look=.3*math.sin(t*2),lookv=-.5,smile=-.05,brow=1.9,blush=1.2,glowh=1,hl=(-.055,.33),hr=(.07,-.03),br=1);L_=['1. the mug','2. the …','3.'];rr(c,722,700,310,330,10);O(c,(1,1,1),8);txt(c,'reasons',877,764,52,INKL,1,'Uns Sans');ln(c,[(766,784),(964,784)],6,DEEP);[txt(c,s,756,850+i*66,48,INKL,min(1,E_(q+.1+i*.25,u)),'Uns Sans','l') for i,s in enumerate(L_)];[txt(c,'?',250+i*70,720-10*math.sin(t*4+i),84,DEEP,min(1,E_(q+.4+i*.15,u)),'Uns Sans') for i in range(2)]
    def three():
        g=ss(l+.4,l+.9,u)*(1-ss(l+1.65,l+1.85,u));hx=330;hy=GY-.86*H_;x=mix(hx,hx+165,g);y=mix(hy,hy+30,g);hd=to(330,H_,(x,y+165));a=P_(c,330,H_,A,t,look=.4,smile=.45,brow=1.6,blush=1.5,glowh=1,hl=(-.055,.33),hr=hd,br=1);grump(c,x,y,88);over(c,a,330,H_,hd,1)
        w=ss(l+1.4,l+1.7,u);b=P_(c,860,H_,B,t,look=mix(.6,-.7,w),smile=.1,brow=1.9,blush=.7,glowh=1);say(c,790,735,['are you…','smiling?'],54,u,l+1.6,1,60)
    seq(c,u,[k-.1,q-.05,l-.1],[zero,one,two,three])
def fort(c,u,t,at,d):   # a cushion wall: nothing gets in
    floor(c,GY);k=at(1);l=at(2);H_=600
    b=ss(l+1.2,l+1.8,u);P_(c,240,H_,A,t,look=.6,lookv=.0,smile=mix(mix(.35,.55,ss(k+.8,k+1.1,u)),-.25,b),brow=mix(1,1.9,b),blush=1.2,glowh=1)
    for r_ in range(6):
        for j in range(2 if r_%2 else 1):
            e=E_(.05+r_*.13,u);x=520+((-72 if j==0 else 72) if r_%2 else 0);y=GY-50-r_*88;pop(c,x,y,e,lambda r_=r_,j=j:(rr(c,-(68 if r_%2 else 140),-44,(136 if r_%2 else 280),86,26),O(c,ROSE if (r_+j)%2 else (1,1,1),8)),.02*math.sin(r_*3))
    def fly(s0,draw):
        v=(u-s0)/1.3
        if 0<v: h_=.45;x=mix(1000,690,min(1,v/h_)) if v<h_ else mix(690,860,min(1,(v-h_)/.55));y=mix(860,900,min(1,v/h_)) if v<h_ else 900+(GY-90-900)*min(1,(v-h_)/.55)**2;c.save();c.translate(x,y);c.rotate(0 if v<h_ else .5*min(1,(v-h_)/.55));draw();c.restore();h_<v<h_+.35 and rays(c,640,900,40,90,6,1,DEEP,9,-1.4,1.4)
    if u<l-.05: fly(k+.0,lambda:(rr(c,-90,-64,180,128,50),O(c,PALE,8),txt(c,'no',0,26,80,INKL,1,'Uns Sans')))
    if u>l-.1:
        c.save();c.translate(975,GY-54);c.rotate(.5);rr(c,-60,-42,120,84,34);O(c,PALE,7);txt(c,'no',0,17,54,INKL,1,'Uns Sans');c.restore()
        fly(l+.05,lambda:(rr(c,-122,-122,244,236,80),O(c,(1,1,1),8),hugmini(c,t,.31)))
def comehere(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=620
    def one():
        rr(c,250,GY-250,360,250,60);O(c,ROSE,9);rr(c,250-30,GY-150,80,146,30);O(c,ROSE,8);P_(c,430,H_,A,t,sit=1,look=.3,lookv=.5,smile=.5,brow=1,blush=1,glowh=1,hl=(.05,.17),hr=(.15,.15),bl=1,br=1);c.new_path();c.move_to(480,GY-262);c.line_to(560,GY-290);c.line_to(640,GY-262);c.line_to(640,GY-342);c.line_to(560,GY-370);c.line_to(480,GY-342);c.close_path();O(c,(1,1,1),7);ln(c,[(560,GY-290),(560,GY-370)],6);lampf(c,860);tag(c,540,660,'do not disturb',E_(.6,u),-.03,56,(1,1,1));tag(c,860,GY+66,'also fine',E_(1.9,u),.03,50)
    def two():
        stairs(c,1000,6,92,74,-1);v=ss(k+.5,k+2.5,u);i=v*5;s=int(i);f=i-s;x=mix(505,1010,v);y=(5-s-(ss(.5,1,f)))*74+74;y=max(0,y-0);z=math.sin(t*9)*.03*(0<v<1)
        c.save();c.translate(0,-y);P_(c,x-10,480,A,t,look=.7,lookv=.2,smile=.25,brow=1.7,blush=1.3,glowh=1,fl=-.042-z,fr=.042+z);c.restore()
    def three():
        fridge_(c,860);r=.12*math.sin(t*9);b=P_(c,560,H_,B,t,look=.7,lookv=.1,smile=-.05,brow=1.8,blush=.7,glowh=1,hl=(-.055,.33),hr=(.20,.05),br=1);x,y=b['hand'];spann(c,x+10,y-10,.55,.9+r);fist(c,(x,y));[pop(c,X,GY-26,E_(l+.2+i*.12,u),lambda i=i:[lambda:(c.new_path(),c.arc(0,0,22,0,7),O(c,(1,1,1),7),c.new_path(),c.arc(0,0,8,0,7),O(c,PALE,4)),lambda:(rr(c,-34,-60,68,82,6),O(c,ROSE,6)),lambda:(rr(c,-12,-26,24,48,4),O(c,PALE,5))][i%3]()) for i,X in enumerate((170,270,360,440))];tag(c,330,690,'hour two',E_(l+.35,u),-.05,60)
    def spann(c,x,y,s,rot):
        c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-20,-190,40,260,14);O(c,PALE,8);c.new_path();c.move_to(-34,-170);c.curve_to(-92,-200,-92,-290,-40,-316);c.line_to(-40,-246);c.line_to(0,-222);c.line_to(40,-246);c.line_to(40,-316);c.curve_to(92,-290,92,-200,34,-170);c.close_path();O(c,PALE,8);c.restore()
    def four():
        q=m+1.75;e=ss(q,q+.6,u);fridge_(c,895)
        a,b=hug(c,440,H_,t,e) if e>0 else (P_(c,290,H_*.97,A,t,look=.65,smile=.2,brow=1.8,blush=1.5,glowh=1,hr=mix((.055,.33),(.15,.08),ss(m+1.2,m+1.6,u)),br=1),P_(c,590,H_,B,t,look=-.65,smile=mix(.05,.5,ss(m+.8,m+1.3,u)),brow=1.7,blush=1,glowh=1))
        say(c,330,720,['I meant,','come here.'],56,u,m+1.3,1-ss(q+.3,q+.55,u),-40,ROSE)
        g=ss(q+.5,q+.9,u);[heart(c,440+z*x_,y_-10*math.sin(t*3+x_),s*g,DEEP) for z,x_,y_,s in((-1,190,790,34),(1,200,760,40),(-1,60,690,30),(1,70,670,46))]
    seq(c,u,[k-.1,l-.1,m-.1],[one,two,three,four])
for _n in 'p_night h_loud cat fridge2 bike mask2 fort comehere'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
