# film 038: the magnifying glass, the ukulele, the tent and the olive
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
def dot(c,x,y,r,col=INKL): c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*col);c.fill()
def ring(c,x,y,r,col=(1,1,1),w=7): c.new_path();c.arc(x,y,r,0,7);O(c,col,w)
def hold2(c,o): [fist(c,o[k]) for k in('hand','handl')]
def phs(c,x,y,s,rot=0,lit=0,draw=None):   # a phone standing up, seen from the front; 104 x 190
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-52,-95,104,190,18);O(c,(1,1,1),8);rr(c,-42,-80,84,150,8);O(c,ROSE if lit else PALE,4)
    if draw: draw()
    c.restore()
def cover(c,x,y,s,rot,rows):   # a book held up, its cover to us
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-98,-72,196,146,8);O(c,(1,1,1),7);rr(c,-106,-78,104,150,8);O(c,ROSE,7);rr(c,2,-78,104,150,8);O(c,ROSE,7);ln(c,[(0,-78),(0,72)],7);rr(c,16,-52,76,86,5);O(c,(1,1,1),4);[txt(c,r,54,-22+i*28,24,INKL,1,'Uns Sans') for i,r in enumerate(rows)];c.restore()
def bedf(c,x,t,f):   # a bed seen from its foot; f draws the person
    rr(c,x-270,GY-600,540,596,40);O(c,(1,1,1),10);rr(c,x-205,GY-560,410,210,60);O(c,(1,1,1),8);c.save();c.rectangle(x-400,300,800,GY-400);c.clip();o=f();c.restore();rr(c,x-300,GY-318,600,310,36);O(c,PALE,10);rr(c,x-300,GY-318,600,74,30);O(c,(1,1,1),9);[heart(c,x-200+i*133,GY-130+(i%2)*44,20,DEEP) for i in range(4)];return o
def digi(c,x,y,s,w=230): rr(c,x-w/2,y-112,w,108,18);O(c,(1,1,1),8);txt(c,s,x,y-34,70,DEEP,1,'Uns Sans');[ln(c,[(x+q,y-4),(x+q,y+2)],16) for q in(-60,60)]
def glass(c,x,y,r,ang,draw=None,z=1.9,tx=None,ty=None,L_=150):   # a magnifying glass; draw = what it makes bigger; gives back the grip
    hx,hy=x+math.cos(ang)*(r+L_),y+math.sin(ang)*(r+L_);ln(c,[(x+math.cos(ang)*r,y+math.sin(ang)*r),(hx,hy)],24);ln(c,[(x+math.cos(ang)*(r+40),y+math.sin(ang)*(r+40)),(hx,hy)],12,DEEP)
    c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(1,1,1);c.c.set_source_rgb(1,1,1);c.c.fill()
    if draw: c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();c.translate(x,y);c.scale(z,z);c.translate(-(tx if tx is not None else x),-(ty if ty is not None else y));draw();c.restore()
    c.new_path();c.arc(x,y,r,0,7);c.c.set_source_rgb(*INKL);c.c.set_line_width(17);c.c.stroke();c.new_path();c.arc(x,y,r-22,3.5,4.3);c.c.set_source_rgb(*SOFT);c.c.set_line_width(7);c.c.stroke()
    return hx-math.cos(ang)*50,hy-math.sin(ang)*50
def uku(c,x,y,rot,s=1):   # a ukulele; x,y = the sound hole
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,40,-13,190,26,4);O(c,(1,1,1),6);rr(c,222,-22,56,44,8);O(c,DEEP,6);[dot(c,236+i*26,q*30,7) for i in(0,1) for q in(-1,1)]
    c.new_path();c.move_to(-88,0);c.curve_to(-92,-74,-16,-76,-2,-44);c.curve_to(10,-58,66,-54,64,0);c.curve_to(66,54,10,58,-2,44);c.curve_to(-16,76,-92,74,-88,0);c.close_path();O(c,ROSE,8);dot(c,0,0,19);ln(c,[(-54,-20),(-54,20)],8);[ln(c,[(-54,q),(226,q)],2.5) for q in(-6,0,6)];c.restore()
def note(c,x,y,s,a=1):
    if a>.05: txt(c,'♪',x,y,s,DEEP,a,'DejaVu Sans')
def player(c,x,H_,t,f=1,**k):   # B with the ukulele
    st=.02*math.sin(t*13);b=P_(c,x,H_,B,t,hl=(-.08,.19+st),hr=(.20,.10),bl=-1,br=1,tilt=.05*math.sin(t*3.2),**k);s=b['sh'];uku(c,s[0]-.01*H_,s[1]+.20*H_,-.42,.80)
    over(c,b,x,H_,(-.02,.21+st),-1);over(c,b,x,H_,(.205,.10),1);return b
def notes(c,x,y,t,n=3,s=70): 
    for i in range(n): e=(t*.55+i/n)%1;note(c,x+70*math.sin(i*2.1+t)+i*36,y-e*190,s,math.sin(e*3.14))
def p_glass(c,u,t,at,d):
    floor(c,GY);H_=640;q=ss(1.25,1.75,u);bx=735;hd=(bx,GY-.858*H_);ch=(bx+2,GY-.635*H_)
    def who(): return P_(c,bx,H_,B,t,look=-.35,lookv=.1,smile=.62,brow=1.5,blush=1.2,glowh=1)
    who();X=345;w=10*math.sin(t*3.4);gx,gy=mix(bx-6,bx-4,q)+w,mix(hd[1]+6,ch[1]+4,q)+6*math.sin(t*2.3)
    a0=P_(c,X,H_,A,t,look=.8,lookv=mix(-.05,.2,q),smile=-.12,brow=.25,lids=.25,blush=.8,glowh=1,lean=.10,hl=(-.055,.33),hr=(.20,.1),br=1) if 0 else None
    g=glass(c,gx,gy,138,mix(2.55,2.88,q),who,2.0,mix(bx,bx+2,q),mix(hd[1]+8,ch[1],q),150);q>.5 and heart(c,gx,gy+4,(62+7*max(0,math.sin(t*6))**3)*ss(.5,1,q),DEEP)
    a=P_(c,X,H_,A,t,look=.85,lookv=mix(-.05,.2,q),smile=-.15,brow=.2,lids=.2,blush=.9,glowh=1,lean=.09,hl=(-.055,.33),hr=(0,0) if 0 else ((g[0]-(X+math.sin(.09)*.295*H_))/H_,(g[1]-(GY-.699*H_))/H_),br=1)
    fist(c,a['hand'],15);e=ss(.3,.6,u);[txt(c,'?',175+i*62,760-i*46+8*math.sin(t*4+i),110-i*14,DEEP,ss(.1+i*.3,.35+i*.3,u),'Uns Sans') for i in(0,1)]
def bowl1(c,x,y,s,t,ol=1,b=0):   # the wonky bowl
    if s<.05: return
    c.save();c.translate(x,y);c.rotate(.05);c.scale(s,s);c.new_path();c.move_to(-120,-104);c.curve_to(-116,-30,-60,0,-40,0);c.line_to(46,0);c.curve_to(80,-4,126,-50,116,-124);c.curve_to(70,-100,30,-122,-20,-104);c.curve_to(-60,-94,-90,-116,-120,-104);c.close_path();O(c,(1,1,1),9)
    bz(c,(-106,-70),(-50,-46),(50,-84),(112,-76),9,DEEP);bz(c,(-84,-36),(-30,-16),(40,-50),(92,-38),7,ROSE)
    if ol: 
        y_=-142-b;c.save();c.translate(-4,y_);c.rotate(-.3);c.scale(1.3,1);c.new_path();c.arc(0,0,31,0,7);c.restore();O(c,DEEP,8);dot(c,26,y_-8,8)
    c.restore()
def h_seven(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;r1=1.85
    def one():
        clockf(c,250,765,128,7,0) if u>.75 else clockf(c,250,765,128,6,mix(52,60,ss(0,.75,u)));TY=GY-250;tabl(c,390,790,TY);r=ss(r1,r1+.15,u);z=7*math.sin(t*46)*r
        phs(c,590+z,TY-128,1.35,.03*math.sin(t*40)*r,r,lambda:(c.save(),c.rectangle(-40,-78,80,146),c.clip(),c.scale(.30,.30),c.translate(0,-GY+560),person(c,0,GY,620,B,t,look=0,smile=.62,brow=1.5,blush=1.2),c.restore()) if r>.3 else None)
        rays(c,590,TY-128,160,206,9,r,DEEP,9,-2.9,-.24);a=P_(c,930,H_,A,t,look=-.8,lookv=.1,smile=mix(-.1,.2,r),brow=mix(.3,2.1,r),blush=.9,glowh=1,hl=(-.12,.10),hr=(.055,.33),bl=-1);x,y=a['handl'];glass(c,x-10,y-84,46,1.45,None,L_=70);fist(c,(x,y))
    def two():
        player(c,690,H_+20,t,look=-.3,smile=.66,brow=1.7,blush=1.2);notes(c,840,800,t,3,96);a=P_(c,235,H_,A,t,look=.6,smile=.12,brow=.6,lids=.15,blush=.9,glowh=1,tilt=-.06,hl=(-.055,.33),hr=(.055,.33));[bz(c,(430+i*34,870-i*16),(450+i*34,905),(450+i*34,945),(430+i*34,980+i*16),8,SOFT) for i in(0,1)]
    def three():
        q=l+1.55;tabl(c,250,830,GY-240);bowl1(c,540,GY-244,1.9*E_(l+.1,u),t,1,16*abs(math.sin(max(0,u-q)*5))*(1-ss(q,q+1.2,u)) if u>q else 0)
        for i in range(5): on=(i==3)*ss(q-.2,q+.1,u);pop(c,240+i*150,690,E_(l+.2+i*.14,u)*(1+.35*on),lambda i=i:(ring(c,0,0,48,DEEP if (i==3 and on>.5) else ROSE,7),txt(c,str(i+1),0,20,56,INKL,1,'Uns Sans')))
    seq(c,u,[k-.1,l-.1],[one,two,three])
def board(c,x0,y0,w,h): rr(c,x0,y0,w,h,14);O(c,PALE,11);[ln(c,[(x0+w*q,y0+h),(x0+w*q+(q-.5)*60,GY-4)],13) for q in(.15,.85)]
def pinm(c,x,y,s,size,e,rot,col=(1,1,1)): tx(c,x,y,s,size,e,col,rot);e>.5 and ring(c,x,y-size*.95,11,DEEP,4)
def bookh(c,x,y,s,rot,name):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-112,-76,112,152,6);O(c,ROSE,8);rr(c,0,-76,112,152,6);O(c,ROSE,8);ln(c,[(0,-76),(0,76)],7);txt(c,name,56,14,40,INKL,1,'Uns Sans');c.restore()
def ruler(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600
    def none():
        board(c,360,640,600,420);[(ring(c,X,Y,11,DEEP,4)) for X,Y in((470,730),(660,800),(850,720))];[c.save(),dash(c),ln(c,[(470,730),(660,800),(850,720)],5,DEEP),dash(c,0),c.restore()]
        txt(c,'nothing',660,960,76,SOFT,ss(.9,1.2,u),'Uns Ital');P_(c,190,H_,F,t,look=.6,lookv=-.3,smile=-.1,brow=2.0,blush=.4,hl=(-.15,.13),hr=(.15,.13),bl=-1,br=1)
    def full():
        board(c,330,640,680,470);pinm(c,680,750,'okay.',104,1,-.02,ROSE);pinm(c,590,1010,'ha ha',62,1,-.06);ln(c,[(650,835),(592,945)],5,DEEP)
        q=ss(k+1.15,k+1.5,u);rx=mix(530,680,q);ry=870;c.save();c.translate(rx,ry);rr(c,-215,-26,430,52,5);O(c,(1,1,1),7);[ln(c,[(-195+i*26,-24),(-195+i*26,-24+(26 if i%5==0 else 14))],4) for i in range(16)];c.restore()
        f=P_(c,mix(200,290,q),H_,F,t,look=.8,lookv=-.1,smile=-.05,brow=.3,lids=.1,blush=.5,hl=(-.055,.33),hr=(.25,.03),br=1);x,y=f['hand'];ln(c,[(x,y),(rx-205,ry+10)],12);fist(c,(rx-205,ry+10))
        g=P_(c,985,H_*.93,G(1),t,look=-.7,lookv=-.2,smile=-.05,brow=.9,hl=(-.055,.33),hr=(.055,.33));P_(c,845,H_*.9,G(0),t,look=-.3,lookv=-.2,smile=.0,brow=1.6)
    def club():
        for i,(X,P) in enumerate(((200,F),(540,G(1)),(880,G(0)))):
            s=(1,1,-1)[i];o=sitp(c,X-10*s,H_,P,t,s,look=.25,lookv=.55 if i!=1 else -.1,smile=(.35,-.12,.3)[i],brow=(1.3,.7,1.5)[i],lids=(.1,.45,.1)[i],blush=.4,hl=(-.007,.042),hr=(.2,.042),bl=1,br=1);hx=X+s*48;bookh(c,hx,GY-335,.72,.03*math.sin(t*2+i),str(i+1));[fist(c,(hx+q*62,GY-296)) for q in(-1,1)]
        tag(c,540,672,'book club',E_(l+1.2,u),-.03,74)
    seq(c,u,[k-.1,l-.1],[none,full,club])
def storm(c,x,y,s,t):
    c.save();c.translate(x+3*math.sin(t*20),y);c.scale(s,s);c.new_path();c.move_to(-120,40);c.curve_to(-190,40,-180,-50,-112,-44);c.curve_to(-100,-120,0,-130,30,-72);c.curve_to(80,-110,150,-70,128,-22);c.curve_to(190,-14,180,42,126,40);c.close_path();O(c,PALE,9)
    if (t*1.3)%1<.6: c.new_path();c.move_to(6,46);c.line_to(-34,104);c.line_to(-2,100);c.line_to(-22,154);c.line_to(40,84);c.line_to(8,88);c.line_to(34,46);c.close_path();O(c,DEEP,6)
    c.restore()
def printer(c,u,t,at,d):
    floor(c,GY);k=at(1);H_=620;q=k+1.95
    def one():
        w=ss(0,.9,u) if u<1 else 1;st=math.sin(u*9)*(1-ss(.8,1.0,u));X=mix(900,690,w);b=P_(c,X,H_,B,t,look=-.5,lookv=.2,smile=-.3,brow=-.9,blush=.4,fl=-.042-.04*st,fr=.042+.04*st)
        storm(c,X-4,668,.92,t);z=.10*math.sin(t*3);e=E_(1.1,u)
        if e>.05: bz(c,(X+110,690),(X+190,700),(X+205,740),(X+205,800),5);c.save();c.translate(X+205,786);c.rotate(z);c.scale(e,e);rr(c,-100,0,200,120,12);O(c,ROSE,7);dot(c,0,18,7);txt(c,'printer',0,78,52,INKL,1,'Uns Sans');c.restore()
        g=ss(k+1.0,k+1.3,u);P_(c,235,H_,A,t,look=.75,smile=mix(-.05,.35,g),brow=1.8,blush=.7,glowh=1);say(c,425,760,['it’s not you.'],58,u,k+.95,1,90)
    def two():
        TY=GY-230;tabl(c,300,760,TY);j=5*math.sin(t*40);X=530+j;c.new_path();c.move_to(X-110,TY-190);c.line_to(X-86,TY-330);c.line_to(X+100,TY-330);c.line_to(X+110,TY-190);c.close_path();O(c,(1,1,1),7)
        rr(c,X-170,TY-200,340,150,18);O(c,PALE,10);rr(c,X-170,TY-60,340,58,10);O(c,(1,1,1),9);rr(c,X+56,TY-176,90,44,8);O(c,ROSE,5);dot(c,X+82,TY-154,6);dot(c,X+120,TY-154,6);ln(c,[(X+70,TY-166),(X+90,TY-162)],5);ln(c,[(X+132,TY-166),(X+112,TY-162)],5)
        for i in range(5):
            e=(t*.7+i/5)%1;an=-2.6+i*.52;x=530+math.cos(an)*330*e;y=TY-250+math.sin(an)*300*e+260*e*e;e<.9 and (c.save(),c.translate(x,y),c.rotate(e*5+i),rr(c,-38,-50,76,100,5),O(c,(1,1,1),6),ln(c,[(-22,-20),(22,-20)],5,SOFT),ln(c,[(-22,4),(10,4)],5,SOFT),c.restore())
        tag(c,530,662,'paper jam',E_(q+.15,u),-.03,68);P_(c,885,H_,B,t,look=-.7,lookv=.2,smile=-.28,brow=-.9,blush=.7,hl=(-.15,.12),hr=(.15,.12),bl=-1,br=1);P_(c,160,H_,A,t,look=.65,lookv=.1,smile=.4,brow=1.6,blush=.9,glowh=1)
    seq(c,u,[q-.15],[one,two])
def star(c,x,y,r): ln(c,[(x-r,y),(x+r,y)],6);ln(c,[(x,y-r),(x,y+r)],6)
def tentd(c,x,s,lean,t,up=1):
    c.save();c.translate(x,GY-2);c.transform(_RC.Matrix(s,0,-lean*s,s,0,0));c.new_path();c.move_to(-300,0);c.line_to(0,-430*up);c.line_to(300,0);c.close_path();O(c,ROSE,10);c.new_path();c.move_to(-100,0);c.curve_to(-60,-150,-20,-260,0,-430*up);c.curve_to(20,-260,60,-150,100,0);c.close_path();O(c,(1,1,1),8);ln(c,[(0,-430*up),(0,-476*up)],12);c.restore()
def case(c,x,y,s,t,lab): c.save();c.translate(x,y);c.scale(s,s);bz(c,(-44,-196),(-44,-244),(44,-244),(44,-196),13);rr(c,-150,-196,300,192,20);O(c,(1,1,1),10);[ln(c,[(q,-194),(q,-6)],8) for q in(-104,104)];rr(c,-88,-136,176,70,8);O(c,ROSE,6);txt(c,lab,0,-88,41,INKL,1,'Uns Sans');c.restore()
def scrib(c,x,y,s,t,tail):   # cross words, no letters
    def f():
        rr(c,-95,-66,190,120,40);O(c,(1,1,1),7);P=[(-60+i*7,-6+22*math.sin(i*1.9+int(t*7)*.9)) for i in range(18)];ln(c,P,7,DEEP)
    pop(c,x,y,s,f)
def tent(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.45
    def pair(mood,lk):
        a=P_(c,195,H_,A,t,look=.75*lk,lookv=.0,smile=mood,brow=-.7 if mood<0 else 1,blush=.9,glowh=1,hl=(-.055,.33),hr=(.20,.13+.01*math.sin(t*8)),br=1);b=P_(c,885,H_,B,t,look=-.75*lk,smile=mood,brow=-.7 if mood<0 else 1,blush=.8,glowh=1,hl=(-.20,.13-.01*math.sin(t*8)),hr=(.055,.33),bl=-1);return a,b
    def one():
        h=.22+.05*math.sin(t*5);c.new_path();c.move_to(290,GY-4);c.curve_to(340,GY-150,440,GY-90,500,GY-190+10*math.sin(t*6));c.curve_to(580,GY-90,690,GY-170,790,GY-4);c.close_path();O(c,ROSE,10)
        a,b=pair(-.3,1);ln(c,[a['hand'],b['handl']],13);ln(c,[(470,GY-60),(430,GY-300)],13);ln(c,[(600,GY-50),(690,GY-250)],13);fist(c,a['hand']);fist(c,b['handl'])
        e=1+.06*math.sin(t*6);scrib(c,345,720,E_(.25,u)*e,t,0);scrib(c,650,690,E_(.7,u)*e,t+1,0)
    def two():
        g=ss(q+.2,q+.5,u);case(c,540,GY,1.25,t,'Portugal');a=P_(c,190,H_,A,t,look=.8*math.cos(0) if g<.5 else -.7,lookv=.3 if g<.5 else -.3,smile=-.05,brow=mix(1.9,1.2,g),blush=.8,glowh=1);b=P_(c,890,H_,B,t,look=-.8 if g<.5 else .7,lookv=.3 if g<.5 else -.3,smile=-.05,brow=mix(1.9,1.2,g),blush=.8,glowh=1)
        if g>0: [note(c,X+i*44,720-i*40-8*math.sin(t*4),60,g) for X in(60,930) for i in(0,1)]
        txt(c,'…',540,1000,130,DEEP,ss(q-.9,q-.6,u),'Uns Sans')
    def three():
        g=ss(l+1.1,l+1.6,u);tentd(c,500,1.35,.16+.01*math.sin(t*1.6),t);rr(c,410,GY-118,360,34,15);O(c,PALE,8);[ln(c,[(X,GY-84),(X,GY-4)],14) for X in(450,730)]
        a=P_(c,490,H_*.86,A,t,sit=1,look=.3,smile=.55,brow=1.4,lids=.15,blush=1.2,glowh=1,lean=mix(0,.20,g),hl=(.03,.19),hr=(.10,.17),bl=1,br=1);b=P_(c,mix(715,672,g),H_*.90,B,t,sit=1,look=-.3*0+.2,smile=.55,brow=1.4,lids=.15,blush=1.1,glowh=1,lean=mix(0,.16,g),hl=(.03,.19),hr=(.10,.17),bl=1,br=1);moon(c,190,700,54);[star(c,X,Y,12) for X,Y in((320,640),(930,700),(840,640))]
        heart(c,860,830+8*math.sin(t*3),34*g+.1,DEEP)
    seq(c,u,[k-.1,l-.1],[one,two,three])
def jig(c,x,y,s,col,rot=0):   # one jigsaw piece
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-50,-50);c.line_to(-16,-50);c.curve_to(-30,-84,30,-84,16,-50);c.line_to(50,-50);c.line_to(50,-16);c.curve_to(84,-30,84,30,50,16);c.line_to(50,50);c.line_to(16,50);c.curve_to(26,22,-26,22,-16,50);c.line_to(-50,50);c.line_to(-50,16);c.curve_to(-22,26,-22,-26,-50,-16);c.close_path();O(c,col,6);c.restore()
def olive(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610;q=k+2.0;m=l+1.95
    def one():
        st=math.sin(u*8)*.05;X=mix(470,290,ss(.2,2.0,u));door_(c,60,200,590);w=.03*math.sin(t*9);a=P_(c,X,H_,A,t,look=.5,smile=.6,brow=1.5,blush=1.1,glowh=1,fl=-.042-st,fr=.042+st,hl=(-.055,.33),hr=(.16,-.12+w),br=1);b=P_(c,820,H_,B,t,look=-.6,smile=.6,brow=1.5,blush=1.0,glowh=1,hl=(-.16,-.12-w),hr=(.055,.33),bl=-1);thread(c,a['heart'],b['heart'],60,1,t);say(c,690,720,['have fun!'],64,u,.9,1,60,ROSE)
    def two():
        ln(c,[(540,620),(540,GY-6)],7,SOFT);z=6*math.sin(t*17)
        a=P_(c,205,H_,A,t,look=.55,lookv=.45,smile=.1,brow=2,blush=.9,glowh=1,hl=(.06,.20),hr=(.20,.16),bl=1,br=1);[dot(c,*p,9,DEEP) for p in((180,880),(232,1000),(150,1120))]
        c.new_path();c.move_to(290+z,GY-286);c.curve_to(300-z,GY-380,290+z,GY-420,330+z,GY-430);c.curve_to(400+z,GY-440,440-z,GY-400,430+z,GY-286);c.close_path();O(c,ROSE,9);[ln(c,[(304+z,GY-320-i*36),(422-z*.5,GY-326-i*36)],5,DEEP) for i in range(3)];rr(c,262,GY-288,200,24,8);O(c,(1,1,1),7);ln(c,[(362,GY-264),(362,GY-70)],14);rr(c,280,GY-76,164,70,14);O(c,PALE,8);fist(c,(298+z,GY-372));[dot(c,362+130*math.cos(i*1.3+t*5)*.9,GY-400-90*abs(math.sin(i*2+t*4)),8,DEEP) for i in range(5)];x=a['sh'];
        TY=GY-250;X=800;b=P_(c,X+95,H_,B,t,look=-.5,lookv=.35,smile=.1,brow=1.1,blush=.7,glowh=1,hl=(-.16,.07),hr=(.055,.33),bl=-1);tabl(c,580,860,TY);x,y=b['handl'];[jig(c,640+i*67,TY-38,.66,(ROSE,(1,1,1),PALE)[i]) for i in range(3) if i!=2 or 1];jig(c,x-26,y-34+5*math.sin(t*3),.66,DEEP,.3);fist(c,(x,y))
        e=E_(q,u);pop(c,540,690,e,lambda:(rr(c,-170,-80,340,150,16),O(c,(1,1,1),9),ln(c,[(0,-78),(0,68)],6),txt(c,'0',-85,38,110,DEEP,1,'Uns Sans'),txt(c,'0',85,38,110,DEEP,1,'Uns Sans')))
    def three():
        a=P_(c,230,H_,A,t,look=.6,smile=.5,brow=1.9,blush=1.3,glowh=1,hl=(.02,.10),hr=(.24,.06),bl=1,br=1);x,y=a['hand'];bowl1(c,600,1080,2.0*E_(l+.05,u),t,ss(l+.8,l+.85,u)>.5,mix(75,0,ss(l+.8,l+1.15,u)**2))
        rays(c,600,930,260,320,9,ss(l+1.2,l+1.45,u),DEEP,9,-2.8,-.35)
    def four():
        rr(c,560,840,470,30,6);O(c,(1,1,1),9);[ln(c,[(X,868),(X,930),(X-30,868)],8) for X in(640,970)];bowl1(c,790,838,1.15,t);rays(c,790,740,150,196,9,ss(m+.3,m+.6,u),DEEP,9,-2.9,-.24)
        for i in range(6): rr(c,700+(i*37)%50,GY-34-i*34,230,32,5);O(c,(ROSE,(1,1,1),PALE)[i%3],6)
        b=P_(c,440,H_,B,t,look=.5,lookv=-.5,smile=.66,brow=1.8,blush=1.2,glowh=1);a=P_(c,180,H_,A,t,look=.6,lookv=-.4,smile=.66,brow=1.8,blush=1.6,glowh=1,hl=(-.055,.33),hr=(.055,.33));thread(c,a['heart'],b['heart'],40,1,t)
    seq(c,u,[k-.1,l-.1,m-.1],[one,two,three,four])
def goat(c,x,y,s,t):
    c.save();c.translate(x,y);c.rotate(.04*math.sin(t*2));c.scale(s,s);[(c.new_path(),c.move_to(q*26,-92),c.curve_to(q*40,-150,q*84,-170,q*104,-150),c.curve_to(q*84,-140,q*66,-120,q*58,-80),c.close_path(),O(c,PALE,7)) for q in(-1,1)];[(c.new_path(),c.move_to(q*62,-62),c.curve_to(q*120,-80,q*150,-40,q*136,-20),c.curve_to(q*110,-20,q*80,-24,q*60,-34),c.close_path(),O(c,ROSE,7)) for q in(-1,1)]
    c.new_path();c.move_to(-70,-60);c.curve_to(-60,-116,60,-116,70,-60);c.curve_to(66,10,52,70,34,92);c.curve_to(14,106,-14,106,-34,92);c.curve_to(-52,70,-66,10,-70,-60);c.close_path();O(c,(1,1,1),8);c.new_path();c.move_to(-16,100);c.line_to(0,150);c.line_to(16,100);c.close_path();O(c,(1,1,1),6);[dot(c,q*34,-34,9) for q in(-1,1)];[dot(c,q*12,52,5) for q in(-1,1)];j=8*math.sin(t*9);bz(c,(-20,76),(-6,84+j*.4),(10,84-j*.4),(22,74),6);c.restore()
def bed2(c,t,f):
    rr(c,130,GY-600,820,596,44);O(c,(1,1,1),10);[(rr(c,X,GY-545,330,190,60),O(c,(1,1,1),8)) for X in(190,560)];c.save();c.rectangle(0,300,1080,GY-610);c.clip();o=f();c.restore();rr(c,100,GY-312,880,304,36);O(c,PALE,10);rr(c,100,GY-312,880,74,30);O(c,(1,1,1),9);[heart(c,190+i*140,GY-128+(i%2)*44,20,DEEP) for i in range(6)];return o
def midsent(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;z=k+1.75
    def one():
        g=ss(z-.5,z+.2,u);h=ss(.5,1.6,u)*.35;talk=(1-g)*(.35+.35*(math.sin(t*13)>0))*(u>k-.1)
        bed2(c,t,lambda:(P_(c,360,H_,A,t,look=.35,smile=.3,brow=1.5,lids=mix(h,1.25,g),blush=1.2,tilt=.16*g,mouth_o=talk),P_(c,725,H_,B,t,look=-.6,smile=mix(.25,-.02,g),brow=mix(1.3,2.3,g),blush=.7)))
        say(c,400,740,['so I opened','the door…'],54,u,k-.05,1-ss(z-.55,z-.45,u),-40,ROSE);say(c,420,735,['and there was a…'],54,u,z-.5,1,-40,ROSE)
        [txt(c,'z',240-i*48,790-i*48-8*math.sin(t*2+i),54+i*16,DEEP,ss(z+.1+i*.15,z+.3+i*.15,u),'Uns Sans') for i in range(3)]
    def two():
        q=l+1.35;e=ss(q,q+.2,u);TY=GY-250;rr(c,400,650,290,290,10);O(c,(1,1,1),11);c.save();c.rectangle(408,658,274,274);c.clip();goat(c,545,mix(1100,850,ss(q+.2,q+.6,u)),1.0,t);c.restore();rr(c,385,934,320,22,6);O(c,(1,1,1),7)
        tabl(c,330,760,TY);rr(c,420,TY-176,112,174,8);O(c,ROSE,8);txt(c,'oats',476,TY-80,46,INKL,1,'Uns Sans');cup(c,620,TY-2,76,(1,1,1),0,t)
        a=P_(c,205,H_,A,t,look=.6,smile=.3,brow=1.5,lids=.35*(1-e),blush=1.1,glowh=1);P_(c,mix(895,875,e),H_,B,t,look=-.75,smile=.1,mouth_o=.9*e,brow=mix(1.5,2.5,e),blush=.9,glowh=1,lean=-.07*e,hl=mix((-.055,.33),(-.17,.12),e),hr=(.055,.33),bl=-1);say(c,845,725,['a WHAT?'],62,u,q,1,30,ROSE)
    seq(c,u,[l-.1],[one,two])
def uke(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=620;q=3.15
    def one():
        e=ss(q,q+.5,u);sp_=t*7 if u<q else q*7+(t-u+q)*7*0;wx,wy,R=800,1010,170;an=u*5.5 if u<q else q*5.5+1.2*(1-math.exp(-(u-q)*3))
        ln(c,[(wx-130,GY-6),(wx,wy),(wx+130,GY-6)],14);c.new_path();c.arc(wx,wy,R,0,7);O(c,(1,1,1),13);[ln(c,[(wx+math.cos(an+i*.5236)*R*.86,wy+math.sin(an+i*.5236)*R*.86),(wx+math.cos(an+i*.5236)*R,wy+math.sin(an+i*.5236)*R)],8) for i in range(12)]
        y=wy+62+(5*abs(math.sin(u*14)) if u<q else 8);f=math.sin(u*14)*(u<q);[ln(c,[(wx+s*16,y+22),(wx+s*16+s*f*36,wy+R-16)],9) for s in(-1,1)];heart(c,wx,y-14,72,DEEP);[dot(c,wx+s*18,y-26,7) for s in(-1,1)];bz(c,(wx-14,y),(wx-6,y+(8 if u<q else -8)),(wx+6,y+(8 if u<q else -8)),(wx+14,y),5)
        if e>0: tag(c,wx,760,'phew',e,-.06,66,(1,1,1))
        else: [ln(c,[(wx-R-30-i*6,wy-60+i*50),(wx-R-76-i*6,wy-60+i*50)],8,SOFT) for i in range(3)]
        h=.17;a=P_(c,190,H_,A,t,look=.55,smile=.6,brow=1.5,blush=1.3,glowh=1,tilt=.06,hl=(-.055,.33),hr=(h,.25),br=1);b=P_(c,410,H_,B,t,look=-.55,smile=.6,brow=1.5,blush=1.2,glowh=1,tilt=-.06,hl=(-h,.25),hr=(.055,.33),bl=-1);x=300;heart(c,x,720+8*math.sin(t*3),44,DEEP)
    def two():
        r=k+1.35
        if u<r+.1: 
            f=ss(k+.75,k+1.25,u);P_(c,280,H_,B,t,look=.6,smile=.1,brow=1.9,blush=.8,glowh=1);c.save();c.translate(700,GY-4);c.rotate(1.45*f*f);ln(c,[(0,0),(0,-330)],16);rr(c,-130,-540,260,220,16);O(c,ROSE,10);txt(c,'1',0,-378,170,INKL,1,'Uns Sans');c.restore()
    def twob():
        r=k+1.35;p=ss(r,r+.5,u);a=P_(c,540,H_+50,A,t,look=0,smile=0,mouth_o=.35,brow=2.4,blush=.1,glowh=1,hl=(-.13,.24),hr=(.13,.24),bl=-1,br=1);x,y=a['head'];R=a['r']
        for s in(-1,1): rx=R*(.16+.15*p+.015*math.sin(t*9));c.new_path();c.arc(x+s*R*.66,y+R*.52,rx,0,7);O(c,ROSE,7)
        rays(c,x,y,R+66,R+110,11,p,SOFT,8,-3.0,-.14)
    def three():
        g=ss(l+.9,l+1.3,u);s_=l+1.75;TY=GY-250;tabl(c,400,680,TY);b=P_(c,870,H_,B,t,look=-.7,smile=mix(.3,.66,ss(s_+.6,s_+1,u)),brow=1.5,blush=mix(.5,1.6,ss(s_+.6,s_+1,u)),glowh=1)
        pd=ss(l+.9,l+1.25,u);a=P_(c,215,H_,A,t,look=.75,smile=mix(-.05,.55,pd),brow=mix(.4,1.5,pd),blush=1.2,glowh=1,hl=(-.055,.33),hr=mix((.15,.02),mix((.24,.13),(.10,.20),ss(l+1.3,l+1.6,u)),pd),br=1);x,y=a['hand']
        if pd<.98: glass(c,mix(x+46,540,pd),mix(y-100,TY-60,pd),62,mix(1.9,2.9,pd),None,L_=80)
        else: c.save();c.translate(545,TY-18);c.scale(1,.34);glass(c,0,0,66,3.0,None,L_=80);c.restore()
        say(c,420,725,['I like how','easy this is.'],58,u,s_,1,-110,ROSE);thread(c,a['heart'],b['heart'],50,ss(s_+.6,s_+1,u),t)
    def four():
        player(c,590,H_+10,t,look=-.4,smile=.66,brow=1.8,blush=1.3);notes(c,730,770,t,3,92);a=sitp(c,215,H_,A,t,1,look=.5,smile=.64,brow=1.5,lids=.1,blush=1.5,glowh=1,tilt=.06+.06*math.sin(t*3.2),hl=(.03,.19),hr=(.10,.17),bl=1,br=1)
        ln(c,[(930,GY-6),(930,GY-300)],11);[ln(c,[(930,GY-40),(930+s*50,GY-6)],9) for s in(-1,1)];e=E_(m+.9,u)
        rr(c,832,GY-470,200,230,8);O(c,(1,1,1),8);[(txt(c,str(i+1),858,GY-410+i*62,44,DEEP,1,'Uns Sans'),note(c,905,GY-408+i*62,50),note(c,955,GY-408+i*62,50)) for i in range(3) if u>m+1.0+i*.25 or i==0]
    seq(c,u,[k-.1,k+1.25,l-.1,m-.1],[one,two,twob,three,four])
for _n in 'p_glass h_seven ruler printer tent olive midsent uke'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
