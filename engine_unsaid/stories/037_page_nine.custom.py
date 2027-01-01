# film 037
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
def p_awake(c,u,t,at,d):
    floor(c,GY);H_=640;q=1.35;g=ss(q,q+.18,u);h=ss(q+.75,q+1.05,u);pk=max(0,math.sin(u*3.6+1.2)) if u<q else 1
    def who(): return P_(c,420,H_,A,t,look=mix(-.1,.85,pk),lookv=.15,smile=mix(mix(.05,.6,g),-.2,h),brow=mix(1.0,mix(2.1,.3,h),g),lids=.35*(1-g)+.5*h,blush=.9,drop=-.025*g*(1-h),hl=(-.13,.14),hr=(.13,.14),bl=-1,br=1)
    a=bedf(c,420,t,who);b=a['handl'];e=a['hand'];cover(c,(b[0]+e[0])/2,(b[1]+e[1])/2+4,.92,3.1416+.03*math.sin(t*3),['A','GOOD','BOOK']);hold2(c,a)
    tabl(c,770,1040,GY-330);z=6*math.sin(t*46)*g*(1-h)
    phs(c,900+z,GY-446,1.2,0,g,lambda:(rr(c,-30,-34,54,30,5),O(c,(1,1,1),4),rr(c,-26,-30,12,22,2),O(c,DEEP,2),txt(c,'low',0,30,30,INKL,1,'Uns Sans')) if g>.1 else None)
    if g>0: rays(c,900,GY-446,140,178,9,g*(1-h*.6),DEEP,9,-2.9,-.24)
def pagec(c,x,y,s,n,draw=None,col=(1,1,1),rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-150,-200,300,400,10);O(c,col,9)
    if draw: draw()
    else: [ln(c,[(-112,-140+i*42),(112-(i in(3,6))*70,-140+i*42)],8,SOFT) for i in range(7)]
    txt(c,n,0,174,58,DEEP,1,'Uns Sans');c.restore()
def cavei(c): c.new_path();c.move_to(-120,90);c.curve_to(-130,-60,-70,-150,0,-150);c.curve_to(80,-150,130,-50,120,90);c.close_path();O(c,PALE,8);c.new_path();c.move_to(-62,90);c.curve_to(-66,-30,-36,-70,2,-70);c.curve_to(44,-70,66,-20,62,90);c.close_path();O(c,INKL,5)
def h_page(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620
    def one():
        p=.5+.5*math.sin(u*2.6);n=1+int(5.99*ss(1.3,3.0,u)) if u>1.3 else 1;a=P_(c,230,H_,A,t,look=.2+.7*(p>.6),lookv=.2,smile=.05,brow=1.3,lids=.3,blush=.9,glowh=1,hl=(-.055,.33),hr=(.06,-.03),br=1)
        pagec(c,640,1010,1.25,'9',None,(1,1,1),.02*math.sin(t*2));y=850+((u*.9)%1)*330;ln(c,[(480,y),(520,y)],12,DEEP)
        for i in range(n): e=E_(1.3+i*.3 if i else 0,u);pop(c,900+(i%2)*104,830+(i//2)*130,e,lambda i=i:(ring(c,0,0,46,ROSE,6),txt(c,str(i+1),0,18,50,INKL,1,'Uns Sans')))
    def two():
        sitp(c,800,H_,A,t,-1,look=.6,lookv=.1,smile=-.05,brow=1.2,lids=.45,blush=1,glowh=1,hl=(.02,.20),hr=(.13,.06),bl=1,br=1)
        rr(c,420,GY-170,200,166,10);O(c,(1,1,1),8);rr(c,400,GY-226,240,62,30);O(c,ROSE,8);[dot(c,q,GY-195,9,DEEP) for q in(402,638)];c.save();c.translate(520,GY-236);c.rotate(1.5708);phs(c,0,0,.9);c.restore()
        txt(c,'?',300,1090+8*math.sin(t*3),170,DEEP,ss(l+.2,l+.5,u),'Uns Sans')
        m=l+3.3
        for i in range(4): pop(c,195+i*230,690,E_(l+1.9+i*.2,u)*.62*(1+(.12*ss(m,m+.3,u) if i==2 else 0)),lambda i=i:pagec(c,0,0,1,str(i+1),(lambda:cavei(c)) if i==2 and u>m else None,(1,1,1),.03*(-1)**i))
    seq(c,u,[l-.1],[one,two])
def foam(c,o,t,look):
    x,y=o['head'];r=o['r'];x+=look*.31*r;[ring(c,x+a*r,y+b*r,z*r*(1+.08*math.sin(t*9+i)),(1,1,1),4) for i,(a,b,z) in enumerate(((-.16,.58,.13),(.14,.60,.14),(0,.68,.15),(-.02,.50,.12)))]
def brush(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+3.05
    def zero():
        b=1+.07*math.sin(t*16);a=P_(c,400,H_,A,t,look=.75,lookv=-.1,smile=.1,brow=2,blush=1.2,glowh=1,lean=-.05,hl=(-.15,-.16),hr=(.055,.33),bl=-1)
        txt(c,'yes.',150,960,64,INKL,1,'Uns Sans');c.save();c.translate(785,900);c.scale(b,b);txt(c,'MAYBE',0,0,116,DEEP,1,'Uns Sans');c.restore();[bz(c,(1000-i*0+i*0,0),(0,0),(0,0),(0,0),.1) for i in()];rays(c,785,870,210,262,11,1,DEEP,8,-2.9,-.24)
    def one():   # the bath, at six
        clockf(c,250,740,110,6,0);c.save();c.rectangle(300,500,600,GY-800);c.clip();P_(c,600,H_,A,t,look=.1,smile=.55,brow=1.2,lids=1.2,blush=1.3,glowh=0,drop=.06,hl=(-.20,.19),hr=(.20,.19),bl=-1,br=1);c.restore()
        for i in range(9): ring(c,395+i*52,GY-322-10*math.sin(t*2+i)-(i%3)*14,38+(i%2)*12,(1,1,1),6)
        c.new_path();c.move_to(310,GY-310);c.line_to(900,GY-310);c.curve_to(900,GY-60,840,GY-30,760,GY-30);c.line_to(450,GY-30);c.curve_to(370,GY-30,310,GY-60,310,GY-310);c.close_path();O(c,(1,1,1),11);rr(c,290,GY-328,630,34,16);O(c,(1,1,1),9);[ln(c,[(X,GY-30),(X,GY-4)],22) for X in(460,750)];ln(c,[(940,GY-4),(940,GY-430),(880,GY-430),(880,GY-395)],16)
        for i in range(4): z=(t*.35+i*.27)%1;ring(c,420+i*125+14*math.sin(t*2+i),GY-380-300*z,12+i*3,(1,1,1),4)
    def two():   # the phone in the toothbrush glass
        w=.02*math.sin(t*20);a=P_(c,330,H_,A,t,look=.75,lookv=.1,smile=.1,brow=1.8,blush=1.1,glowh=1,hl=(-.055,.33),hr=(.145+w,-.10),br=1);foam(c,a,t,.75);x,y=a['hand'];hx,hy=a['head'];ln(c,[(x+22,y+4),(hx+34,hy+30)],11);fist(c,(x,y))
        rr(c,560,GY-300,440,70,26);O(c,(1,1,1),10);rr(c,730,GY-232,100,228,10);O(c,(1,1,1),9);ln(c,[(930,GY-300),(930,GY-400),(860,GY-400),(860,GY-370)],15)
        e=.5+.5*math.sin(t*2);phs(c,680,GY-440,1.25,.05,1,lambda:([ring(c,z*19,-16,15,(1,1,1),4) for z in(-1,1)],[dot(c,z*19-6,-16+3*math.sin(t*2),6) for z in(-1,1)],bz(c,(-12,20),(-5,28),(5,28),(12,20),5)))
        c.new_path();c.move_to(610,GY-400);c.line_to(750,GY-400);c.line_to(738,GY-302);c.line_to(622,GY-302);c.close_path();c.c.set_source_rgba(1,1,1,.82);c.c.fill_preserve();c.c.set_source_rgb(*INKL);c.set_line_width(8);c.c.stroke();rays(c,680,GY-470,140,172,7,1,DEEP,8,-2.7,-.44)
    def three():   # two notes, one puzzle
        v=ss(l+1.9,l+3.4,u)
        for i,(X,P) in enumerate(((290,G(0)),(790,G(1)))):
            s=mix(.62,(-.02,.64)[i],v);P_(c,X,H_*.94,P,t,look=0,smile=s,brow=1.3+.4*i*v,hl=(-.055,.33),hr=(.17,.02),br=1,blush=.9*(1-v*(1-i)));x,y=X+.17*H_*.94,GY-.70*H_*.94+.02*H_*.94;ring(c,x+4,y-34,36,ROSE,7);txt(c,'1',x+4,y-16,48,INKL,1,'Uns Sans');fist(c,(x,y+4))
            tag(c,X+10,665,('a clear note','a puzzling note')[i],E_(l+.3+i*.35,u),0,50,((1,1,1),ROSE)[i])
            n=4
            for j in range(n): on=1-(1-i)*ss(l+1.9+(n-1-j)*.35,l+2.15+(n-1-j)*.35,u);e=min(1,E_(l+.8+j*.1,u));heart(c,X-96+j*64,768,24*e,DEEP,on) if e>.05 and on>.02 else None
    seq(c,u,[k-.1,q-.15,l-.1],[zero,one,two,three])
def foxy(c,x,y,s,t):   # a sitting fox
    c.save();c.translate(x,y);c.scale(s,s);w=14*math.sin(t*2.4)
    c.new_path();c.move_to(40,-10);c.curve_to(150,10,210,-60,170+w,-190);c.curve_to(150+w,-150,100,-110,60,-90);c.close_path();O(c,ROSE,9);c.new_path();c.move_to(183+w*.8,-120);c.line_to(170+w,-190);c.curve_to(158+w,-166,140+w*.6,-150,128,-132);c.line_to(150,-116);c.close_path();O(c,(1,1,1),6)
    c.new_path();c.move_to(-60,0);c.curve_to(-76,-90,-44,-170,0,-170);c.curve_to(50,-170,86,-80,72,0);c.close_path();O(c,ROSE,9);c.new_path();c.move_to(-26,-4);c.curve_to(-36,-70,-20,-130,0,-140);c.curve_to(24,-120,30,-60,24,-4);c.close_path();O(c,(1,1,1),6)
    [(c.new_path(),c.move_to(q*84,-236),c.line_to(q*80,-326),c.line_to(q*22,-276),c.close_path(),O(c,ROSE,8)) for q in(-1,1)];c.new_path();c.move_to(-92,-240);c.curve_to(-60,-292,60,-292,92,-240);c.curve_to(60,-190,24,-160,0,-148);c.curve_to(-24,-160,-60,-190,-92,-240);c.close_path();O(c,ROSE,9)
    c.new_path();c.move_to(-82,-228);c.curve_to(-50,-214,-16,-210,0,-186);c.curve_to(16,-210,50,-214,82,-228);c.curve_to(56,-188,24,-162,0,-150);c.curve_to(-24,-162,-56,-188,-82,-228);c.close_path();O(c,(1,1,1),6);[dot(c,q*34,-234,8) for q in(-1,1)];dot(c,0,-160,12);c.restore()
def sunny(c,x,y,r,t): ring(c,x,y,r,ROSE,8);[ln(c,[(x+math.cos(i*.785+t*.3)*r*1.35,y+math.sin(i*.785+t*.3)*r*1.35),(x+math.cos(i*.785+t*.3)*r*1.7,y+math.sin(i*.785+t*.3)*r*1.7)],9,DEEP) for i in range(8)]
def star(c,x,y,r): ln(c,[(x-r,y),(x+r,y)],6);ln(c,[(x,y-r),(x,y+r)],6)
def sandw(c,x,y,s=1): c.save();c.translate(x,y);c.scale(s,s);rr(c,-62,-26,124,26,8);O(c,(1,1,1),6);rr(c,-66,-42,132,18,8);O(c,ROSE,5);c.new_path();c.move_to(-62,-42);c.curve_to(-60,-96,60,-96,62,-42);c.close_path();O(c,(1,1,1),6);c.restore()
def fox(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.85
    def one():
        sunny(c,210,690,58,t);tabl(c,420,960,GY-250);g=ss(k+.2,k+.6,u);a=P_(c,265,H_,A,t,look=.6,lookv=.3,smile=.1,brow=1.0,blush=.5,glowh=1,hl=(-.055,.33),hr=(.17,.06),br=1);x,y=a['hand'];sandw(c,x+46,y+20,.72);fist(c,(x,y))
        phs(c,760,GY-366,1.15);tx(c,690,800,'saw a fox',72,E_(k-.1,u) if k<1.9 else E_(.9,u),(1,1,1));txt(c,'12:30',395,712,60,INKL,ss(.3,.6,u),'Uns Sans') 
    def two():
        moon(c,900,690,62);[star(c,X,Y,13+4*math.sin(t*3+X)) for X,Y in((130,680),(470,640),(715,880),(1000,860),(610,850),(90,900))];foxy(c,770,GY-4,1.25,t)
        a=P_(c,270,H_,A,t,look=.6,lookv=-.3,smile=.5,brow=2,lids=.2,blush=1.6,glowh=0,tilt=.10,hl=(-.02,.08),hr=(.16,.08),bl=-1,br=1);x,y=a['hand'];ph(c,x+10,y-28,.14,.85);fist(c,(x,y));e=E_(q+.1,u)
        if e>.05: c.save();c.translate(440,760);c.scale(e,e);txt(c,'“saw a fox”',0,0,92,DEEP,1,'Uns Ital');c.restore()
    def three():
        a=P_(c,190,H_,A,t,look=.7,smile=.6,brow=2,blush=1.4,glowh=1,hl=(-.055,.33),hr=(.18,.0),br=1);x,y=a['hand'];phs(c,x+48,y-50,.95,.05,1,lambda:(c.save(),c.scale(.28,.28),foxy(c,-10,200,1,t),c.restore()));fist(c,(x+6,y))
        for i,(X,P) in enumerate(((560,F),(765,G(1)),(960,G(0)))): P_(c,X,H_*(1,1.03,.96)[i],P,t,look=-.6,smile=(.15,-.05,.0)[i],brow=(1.9,.9,1.5)[i],tilt=(.06,0,-.07)[i],blush=.3);tag(c,X,655+(i%2)*8,str(i+1),E_(l+.15+i*.28,u),0,58,(1,1,1) if i%2 else ROSE)
    seq(c,u,[q-.15,l-.1],[one,two,three])
def cave(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q1=k+.95;q2=k+2.25
    def zero():   # she plays both parts
        m=(math.sin(t*12)>0);a=P_(c,280,H_,A,t,look=.75,smile=.1,mouth_o=.5*m,brow=1.6,blush=1,glowh=1,hl=(-.055,.33),hr=(.28,.05),br=1);x,y=a['hand'];b_=.06*math.sin(t*6);c.save();c.translate(x,y);c.rotate(b_);ln(c,[(0,16),(0,-90)],11);c.translate(0,-80);rr(c,-82,-330,164,336,26);O(c,(1,1,1),7);c.scale(.48,.48);c.translate(0,-GY-4);person(c,0,GY,620,B,t,look=-.2,smile=.35,brow=1.4,hr=(.13,.05),br=1);c.restore();fist(c,(x,y))
        say(c,800,800,['hello,','I’m them.'],56,u,.55,1,-120)
    def one():
        tabl(c,500,960,GY-250);b=P_(c,730,H_,B,t,look=-.2,lookv=.3,smile=-.1,brow=.5,blush=.3,hl=(-.16,.05),hr=(.16,.05),bl=-1,br=1);rr(c,490,GY-252,480,26,8);O(c,(1,1,1),7)
        for s,X in((0,560),(1,900)):
            for j in range(9): e=E_(k-.1+j*.06,u,.2);e>.1 and (rr(c,X-70+((j*7)%5)*4,GY-252-(j+1)*26,140,24,4),O(c,(1,1,1) if j%3 else ROSE,5))
        a=P_(c,200,H_,A,t,look=.6,smile=.1,brow=1.5,blush=.8,glowh=1);tag(c,730,690,'busy?',E_(k+.1,u),-.04,64)
    def two():
        b=P_(c,740,H_,B,t,look=-.4,lookv=.4,smile=-.2,brow=.3,blush=.3,hl=(-.15,.10),hr=(.14,.16),bl=-1,br=1);x,y=b['handl'];phs(c,x-16,y-40,.72,-.08);fist(c,(x,y));x,y=b['hand'];bz(c,(x,y),(x+20,y+160),(x+110,y+40),(x+120,y+220),9);rr(c,x+96,y+214,46,60,8);O(c,(1,1,1),6);[ln(c,[(x+108+i*22,y+274),(x+108+i*22,y+296)],7) for i in(0,1)];fist(c,(x,y))
        P_(c,200,H_,A,t,look=.6,smile=.1,brow=1.8,blush=.8,glowh=1);tag(c,740,690,'no charger?',E_(q1+.05,u),.03,64)
    def three():
        c.new_path();c.move_to(330,GY-4);c.curve_to(330,GY-480,480,GY-780,700,GY-780);c.curve_to(930,GY-780,1050,GY-520,1050,GY-4);c.close_path();O(c,PALE,11);c.new_path();c.move_to(440,GY-4);c.curve_to(440,GY-400,550,GY-660,700,GY-660);c.curve_to(860,GY-660,950,GY-420,950,GY-4);c.close_path();O(c,(1,1,1),9)
        [(c.new_path(),c.move_to(X-26,Y),c.line_to(X,Y+92),c.line_to(X+26,Y),c.close_path(),O(c,PALE,6)) for X,Y in((590,GY-590),(800,GY-600))];b=P_(c,690,540,B,t,look=-.3,lookv=-.3,smile=-.05,brow=1.9,hl=(-.16,-.02),hr=(.055,.33),bl=-1);x,y=b['handl'];ph(c,x-4,y-28,-.1,.85);fist(c,(x,y))
        f=14*math.sin(t*14);c.save();c.translate(850+20*math.sin(t*2),GY-420);[(c.new_path(),c.move_to(0,0),c.curve_to(q*30,-34-f,q*60,-30-f,q*78,-4-f),c.curve_to(q*56,-8,q*40,0,q*34,16),c.curve_to(q*20,6,q*8,10,0,20),c.close_path(),O(c,INKL,3)) for q in(-1,1)];dot(c,0,0,15);c.restore()
        P_(c,175,H_,A,t,look=.65,smile=-.1,brow=2.1,blush=1,glowh=1);tag(c,700,655,'a cave?',E_(q2+.1,u),-.03,66)
    def four():
        st=math.sin(u*7)*.035;X=mix(470,560,ss(l,l+2.9,u));clockf(c,230,760,120,3,0);moon(c,900,700,56);b=P_(c,X,H_+20,B,t,look=.3,smile=.1,brow=.9,lids=.65,blush=.6,glowh=1,fl=-.042-st,fr=.042+st,hl=(-.12,.19),hr=(.12,.19),bl=-1,br=1);y=b['hand'][1];rr(c,X-96,y-80,192,120,8);O(c,ROSE,9);ln(c,[(X-96,y-40),(X+96,y-40)],5);hold2(c,b);tag(c,800,1040,'late shift',E_(l+.25,u),-.05,64,(1,1,1))
    seq(c,u,[k-.1,q1,q2-.05,l-.1],[zero,one,two,three,four])
def lunch(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        bedf(c,420,t,lambda:P_(c,420,640,B,t,look=.2,lids=1.0,smile=.35,brow=1.2,blush=1.0,hl=(-.16,.16),hr=(.055,.33),bl=-1))
        cloudq(c,800,760,370,310,E_(.35,u),-1.6,lambda:(c.save(),c.scale(.40,.40),c.translate(0,-GY+290),person(c,0,GY,640,A,t,look=-.2,smile=.6,brow=1.4,blush=1.2,glowh=0),c.restore(),heart(c,112,-40,30,DEEP)))
    def two():   # the day as four small pictures
        q=k+.95
        for i in range(4):
            e=E_(k-.1+i*.26,u)*(1+(.10*ss(q,q+.3,u) if i==3 else 0))
            def dr(i=i):
                rr(c,-200,-150,400,300,16);O(c,(1,1,1) if i<3 else ROSE,9)
                if i==0: cup(c,0,70,120,(1,1,1),1,t)
                elif i==1: rr(c,-130,-70,260,130,20);O(c,PALE,8);[(rr(c,-108+j*76,-48,60,52,6),O(c,(1,1,1),5)) for j in range(3)];[ring(c,z,62,24,INKL,4) for z in(-70,70)]
                elif i==2: c.new_path();c.move_to(-110,-10);c.line_to(110,-10);c.curve_to(100,70,50,84,0,84);c.curve_to(-50,84,-100,70,-110,-10);c.close_path();O(c,PALE,8);[bz(c,(z,-30),(z-14,-50),(z+14,-66),(z,-90),7,SOFT) for z in(-40,0,40)]
                else: c.save();c.rectangle(-190,-140,380,280);c.clip();c.scale(.95,.95);c.translate(0,-850);person(c,0,GY,620,A,t,look=0,smile=.62,brow=1.5,blush=1.3,glowh=1);c.restore()
            pop(c,305+(i%2)*470,790+(i//2)*360,e*.96,dr)
        if u>q: txt(c,'you',775,1350,60,DEEP,ss(q,q+.3,u),'Uns Sans')
    def three():
        sunny(c,540,690,64,t);TY=GY-250;tabl(c,350,730,TY);z=.02*math.sin(t*4);b=P_(c,860,H_,B,t,look=-.65,smile=.62,brow=1.4,blush=1.1,glowh=1,hl=(-.17,.04+z),hr=(.055,.33),bl=-1);a=P_(c,215,H_,A,t,look=.65,smile=.64,brow=1.5,blush=1.4,glowh=1,hl=(-.055,.33),hr=(.17,.04-z),br=1)
        for o,s in((a,1),(b,-1)): x,y=o['hand'] if s>0 else o['handl'];sandw(c,x+s*34,y+16,.66);fist(c,(x,y))
        cup(c,480,TY-2,56,(1,1,1),0,t);cup(c,610,TY-2,56,ROSE,0,t);txt(c,'12:30',540,870,60,INKL,ss(l+.2,l+.5,u),'Uns Sans')
    seq(c,u,[k-.1,l-.1],[one,two,three])
def pied(c,x,y,s=1,cut=0):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-130,-50);c.line_to(130,-50);c.line_to(96,0);c.line_to(-96,0);c.close_path();O(c,(1,1,1),8);c.new_path();c.move_to(-140,-50);c.curve_to(-110,-122,110,-122,140,-50);c.close_path();O(c,ROSE,8);[ln(c,[(z-10,-92),(z+10,-70)],7) for z in(-44,0,44)];c.restore()
def thumb(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-34,-4);c.curve_to(-10,-20,-6,-60,-2,-92);c.curve_to(30,-96,40,-60,28,-22);c.line_to(74,-22);c.curve_to(96,-18,92,2,82,8);c.curve_to(94,18,90,34,78,38);c.curve_to(86,50,80,64,68,66);c.curve_to(72,80,60,90,48,90);c.line_to(-4,90);c.line_to(-34,76);c.close_path();O(c,(1,1,1),8);rr(c,-78,-14,44,104,8);O(c,ROSE,8);c.restore()
def pie(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620;TY=GY-250
    def one():
        tabl(c,340,740,TY);f=P_(c,215,H_,F,t,look=.5,smile=.6,brow=1.5,blush=1,glowh=1,hl=(-.055,.33),hr=(.15,.10),br=1);x,y=f['hand'];ph(c,x+10,y-30,.12,.85);fist(c,(x,y));pied(c,560,TY-2,.95);[bz(c,(520+i*40,TY-122),(506+i*40,TY-146),(534+i*40,TY-160),(520+i*40,TY-184-6*math.sin(t*4+i)),7,SOFT) for i in range(3)]
        a=P_(c,900,H_,A,t,look=.55,lookv=.3,smile=-.05,brow=.9,blush=.5,glowh=1,hl=(-.055,.33),hr=(.10,.10),br=1);x,y=a['hand'];ph(c,x+8,y-30,.10,.85);fist(c,(x,y));e=E_(1.9,u)
        pop(c,585,672,e,lambda:(rr(c,-270,-84,540,160,50),O(c,ROSE,8),txt(c,'saved you some pie!',0,4,54,INKL,1,'Uns Sans'),txt(c,'12:04',0,54,38,INKL,1,'Uns Sans')))
    def two():
        tabl(c,370,660,TY);f=P_(c,235,H_,F,t,look=.5,lookv=.1,smile=-.1,brow=1.8,blush=.8,glowh=1,hl=(-.055,.33),hr=(.15,.10),br=1);x,y=f['hand'];ph(c,x+10,y-30,.12,.85);fist(c,(x,y));pied(c,520,TY-2,.85);e=E_(l+.45,u);a=P_(c,900,H_,A,t,look=.3*0-.5,lookv=.2,smile=-.1,brow=2,blush=1.5,glowh=1);e>.05 and thumb(c,545,800,1.25*e,-.06+.05*math.sin(t*3))
    seq(c,u,[l-.1],[one,two])
def kitchen(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=620
    def one():
        q=1.35;a=P_(c,210,H_,A,t,look=.55,smile=.35,brow=1.5,blush=1.3,glowh=1,hl=(-.055,.33),hr=(.14,.12),br=1);x,y=a['hand'];ph(c,x+10,y-30,.12,.85);fist(c,(x,y));g=ss(q+1.2,q+1.6,u);b=P_(c,880,H_,B,t,look=-.5,lookv=.1,smile=mix(.1,.64,g),brow=1.7,blush=mix(.4,1.5,g),glowh=1,hl=(-.14,.12),hr=(.055,.33),bl=-1);x,y=b['handl'];ph(c,x-10,y-30,-.12,.85);fist(c,(x,y))
        tx(c,520,650,'I like hearing from you.',56,E_(q-.1,u),ROSE);tx(c,570,772,'try me at lunch?',56,E_(q+1.05,u),ROSE);thread(c,a['heart'],b['heart'],80,g,t,n=g)
    def two():
        g=ss(k+.5,k+.95,u);rr(c,300,GY-330,740,40,8);O(c,(1,1,1),9);rr(c,330,GY-290,680,284,8);O(c,(1,1,1),9);ln(c,[(670,GY-290),(670,GY-8)],7);[dot(c,q,GY-160,11,DEEP) for q in(640,700)]
        rr(c,400,GY-400,290,68,16);O(c,(1,1,1),9);rr(c,416,GY-430,82,42,16);O(c,(1,1,1),6);c.save();c.translate(520,GY-420);c.rotate(1.5708);phs(c,0,0,.95,0,0,lambda:None);c.restore();rr(c,mix(700,500,g),GY-462,mix(20,200,g),96,24);O(c,ROSE,8)
        rr(c,840,GY-470,130,138,40);O(c,PALE,8);bz(c,(850,GY-440),(780,GY-470),(790,GY-400),(846,GY-380),9);bz(c,(870,GY-470),(880,GY-530),(930,GY-530),(940,GY-470),10)
        a=P_(c,180,H_,A,t,look=.6,lookv=.2,smile=.5,brow=1.4,lids=.2,blush=1.1,glowh=1,hl=(-.055,.33),hr=mix((.17,.02),(.10,-.02+.02*math.sin(t*10)),g),br=1);[txt(c,'z',560+i*44,870-i*52-8*math.sin(t*2+i),52+i*14,DEEP,ss(k+1.0+i*.2,k+1.2+i*.2,u),'Uns Sans') for i in range(3)]
    def three():
        TY=GY-250;tabl(c,350,730,TY);pied(c,540,TY-2,1.05);z=.015*math.sin(t*7);f=P_(c,870,H_,F,t,look=-.6,smile=.66,brow=1.6,blush=1.2,glowh=1,hl=(-.17,.0+z),hr=(.055,.33),bl=-1);a=P_(c,210,H_,A,t,look=.6,smile=.66,brow=1.6,blush=1.2,glowh=1,hl=(-.055,.33),hr=(.17,.0-z),br=1)
        for o in(a['hand'],f['handl']): x,y=o;ln(c,[(x,y+20),(x,y-76)],8);[ln(c,[(x-14+i*14,y-76),(x-14+i*14,y-108)],6) for i in range(3)];ln(c,[(x-14,y-76),(x+14,y-76)],7);fist(c,(x,y))
        heart(c,540,830,62*min(1.1,E_(l+.5,u)),ROSE);sunny(c,540,660,0.1,t) if 0 else None
    def four():
        a=bedf(c,540,t,lambda:P_(c,540,640,A,t,look=.05,lookv=.35,smile=.45,brow=1.4,lids=.3,blush=1.2,hl=(-.14,.15),hr=(.14,.15),bl=-1,br=1));b=a['handl'];e=a['hand'];cover(c,540,(b[1]+e[1])/2+6,1.0,.02*math.sin(t*2),['A','GOOD','BOOK']);hold2(c,a);g=E_(m+.35,u);pop(c,870,760,g,lambda:pagec(c,0,0,.52,'10',None,(1,1,1),.06));moon(c,170,700,54)
    seq(c,u,[k-.1,l-.1,m-.1],[one,two,three,four])

for _n in 'p_awake h_page brush fox cave lunch pie kitchen'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
