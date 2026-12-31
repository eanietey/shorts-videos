# film 032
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
    for i,(a,b,r) in enumerate(((-26,-60,.1),(8,-52,-.08),(36,-66,.14))): c.save();c.translate(a,b+3*math.sin(t*2+i));c.rotate(r);rr(c,-15,-44,30,88,15);O(c,(1,1,1),6);[(c.new_path(),c.arc(q*5,-22+i_*20,3,0,7),c.set_source_rgb(*INKL),c.fill()) for i_,q in enumerate((-1,1,-1))];c.restore()
    if lid: rr(c,-68,-182,136,38,10);O(c,(1,1,1),8)
    c.restore()
def gherkin(c,x,y,s,rot=0): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-15,-50,30,100,15);O(c,ROSE,6);[(c.new_path(),c.arc(q*5,-26+i*24,3,0,7),c.set_source_rgb(*INKL),c.fill()) for i,q in enumerate((-1,1,-1))];c.restore()
def fridge(c,x0,w,h,op,inside):   # opens towards the right
    y=GY-h;rr(c,x0,y,w,h-16,26);O(c,(1,1,1),10);[ln(c,[(q,GY-16),(q,GY-4)],20) for q in(x0+50,x0+w-50)]
    if op>.03:
        c.save();rr(c,x0+24,y+24,w-48,h-70,14);c.new_path() if 0 else None;c.set_source_rgb(*PALE);O(c,PALE,6);inside();c.restore()
    dw=w*(1-op) if op<1 else 0
    if op<.97: rr(c,x0+w*op if 0 else x0,y,max(4,w*(1-op)),h-16,min(26,max(2,w*(1-op)*.4)));O(c,(1,1,1),10);op<.4 and (ln(c,[(x0+34*(1-op),y+150),(x0+34*(1-op),y+320)],14),ln(c,[(x0,y+h*.0+110),(x0+w*(1-op),y+110)],6) if 0 else None)
    if op>.03: d=150*op;c.new_path();c.move_to(x0,y+6);c.line_to(x0-d,y+34);c.line_to(x0-d,GY-2);c.line_to(x0,GY-22);c.close_path();O(c,(1,1,1),9);ln(c,[(x0-d+22,y+170),(x0-d+22,y+330)],12)
def lab(c,x,y,s,t,rot,col=ROSE):   # a luggage label on a string
    c.save();c.translate(x,y);c.rotate(rot);c.new_path();c.move_to(-230,0);c.line_to(-170,-72);c.line_to(220,-72);c.line_to(220,72);c.line_to(-170,72);c.close_path();O(c,col,9);c.new_path();c.arc(-176,0,15,0,7);O(c,(1,1,1),6);txt(c,s,26,28,84,INKL,1,'Uns Sans');c.restore()
def p_label(c,u,t,at,d):   # two people, one label that can't decide
    floor(c,GY);H_=640;W_=['friends?','dates?','more?','???'];q=(u+.12)/.52;i=min(3,int(q));f=(q-i) if q<4 else 1;sq=max(.06,abs(math.cos(min(1,f*3)*math.pi))) if (f<.33 and i<=3) else 1
    b=P_(c,205,H_,B,t,look=.7,lookv=-.3,smile=mix(.2,-.12,ss(1.2,1.8,u)),brow=1.4,blush=.8,glowh=1,hl=(-.055,.33),hr=(.14,.15),br=1);a=P_(c,875,H_,A,t,look=-.6+.9*(math.sin(t*2.2)>.3),lookv=.2,smile=.35,brow=1,blush=1,glowh=1,hl=(-.14,.15),hr=(.055,.33),bl=-1)
    cup(c,b['hand'][0]+8,b['hand'][1]+24,62,(1,1,1),1,t);fist(c,b['hand']);cup(c,a['handl'][0]-10,a['handl'][1]+24,62,ROSE,1,t);fist(c,a['handl'])
    c.save();c.translate(540,790);c.scale(1,sq);c.rotate(0);lab(c,0,0,W_[i],t,.05*math.sin(t*3),(ROSE,(1,1,1))[i%2]);c.restore()
    x0,x1=b['heart'][0]+30,a['heart'][0]-30;y=b['heart'][1]+170
    [(c.new_path(),c.arc(x0+90+j*(x1-x0-180)/9,y+100+8*math.sin(t*3+j),7,0,7),c.set_source_rgb(*DEEP),c.fill()) for j in range(10)]
def h_pickle(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620
    def one():
        op=ss(.15,.7,u);hate=ss(2.35,2.8,u);x0,w,h=400,330,760
        def ins():
            for y in(GY-560,GY-380,GY-200): ln(c,[(x0+28,y),(x0+w-28,y)],7)
            jar(c,x0+w/2+6,GY-384,.86*(1+.04*math.sin(t*5)),t)
            c.save();c.translate(x0+110,GY-564);c.new_path();c.rectangle(-38,-100,76,100);O(c,(1,1,1),6);c.new_path();c.move_to(-38,-100);c.line_to(0,-136);c.line_to(38,-100);c.close_path();O(c,(1,1,1),6);c.restore();c.new_path();c.arc(x0+244,GY-592,27,0,7);O(c,(1,1,1),6);c.save();c.translate(x0+170,GY-204);c.new_path();c.arc(0,0,64,3.14,6.28);c.close_path();O(c,(1,1,1),6);ln(c,[(-78,0),(78,0)],8);c.restore()
        fridge(c,x0,w,h,op,ins);rays(c,x0+w/2+6,GY-450,92,124,10,ss(.8,1.1,u),DEEP,8,-3.1,0)
        b=P_(c,150,H_,B,t,look=.75,smile=mix(.05,.5,ss(.7,1.2,u)),brow=1.3,blush=.9,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        a=P_(c,905,H_,A,t,look=-.65+.5*hate,lookv=-.3*hate,smile=mix(.4,-.3,hate)+.5*ss(3.4,3.8,u),brow=mix(.8,-.5,hate),blush=1.2,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        o=E_(2.5,u)
        def yuk(): rr(c,-100,-80,200,150,60);O(c,(1,1,1),7);gherkin(c,0,-6,1.05,.7);ln(c,[(-54,46),(54,-56)],13,DEEP);c.new_path();c.arc(10,92,13,0,7);O(c,(1,1,1),5)
        pop(c,905,680,o,yuk)
    def two():
        w=ss(l+.2,l+2.6,u);X=mix(330,440,w);b=P_(c,170,H_,B,t,look=.7,smile=.45,brow=1,blush=.8,glowh=1,hl=(-.055,.33),hr=(.055,.33));st=math.sin(u*5)*.02*(w<.98)
        a=P_(c,mix(940,690,w),H_,A,t,look=-.7,smile=.5,brow=1,blush=1,glowh=1,hl=(-.13,.20),hr=(.05,.21),bl=-1,br=-1,fl=-.042-st,fr=.042+st);x=a['handl'][0];jar(c,mix(940,690,w)-50,GY-.41*H_+44,.72,t);over(c,a,mix(940,690,w),H_,(-.13,.22),-1)
        # a snail keeps her company
        sx=mix(900,850,w);c.save();c.translate(sx+100,GY-4);bz(c,(-70,-8),(-20,2),(20,-10),(62,-6),16);bz(c,(-66,-10),(-84,-24),(-78,-50),(-76,-62),9);[ln(c,[(-76,-60),(-88+q*22,-84)],5) for q in(0,1)];c.new_path();c.arc(8,-46,42,0,7);O(c,ROSE,7);bz(c,(8,-46),(26,-60),(30,-30),(6,-26),6);bz(c,(6,-26),(-22,-26),(-18,-70),(10,-72),6);c.restore()
        m=l+4.0
        for i in range(5):
            g=ss(m,m+.4,u) if i==4 else 0
            pop(c,190+i*175,650,E_(l+.3+i*.18,u)*(1+(.12+.04*math.sin(t*7))*g),lambda i=i:(c.new_path(),c.arc(0,0,56,0,7),O(c,ROSE if i<4 or g<.5 else (1,1,1),7),txt(c,'5…' if i==4 and g>.5 else str(i+1),0,23,62,INKL,1,'Uns Sans')))
    seq(c,u,[l-.1],[one,two])
def spann(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-20,-190,40,260,14);O(c,PALE,8);c.new_path();c.move_to(-34,-170);c.curve_to(-92,-200,-92,-290,-40,-316);c.line_to(-40,-246);c.line_to(0,-222);c.line_to(40,-246);c.line_to(40,-316);c.curve_to(92,-290,92,-200,34,-170);c.close_path();O(c,PALE,8);c.new_path();c.arc(0,48,9,0,7);O(c,(1,1,1),4);c.restore()
def sink(c,x,t,drip=1):
    rr(c,x-170,GY-300,340,298,10);O(c,(1,1,1),9);ln(c,[(x,GY-200),(x,GY-14)],6);[ln(c,[(x+q*26,GY-150),(x+q*26,GY-100)],9) for q in(-1,1)];rr(c,x-190,GY-336,380,44,12);O(c,PALE,8);ln(c,[(x+70,GY-338),(x+70,GY-470)],24);bz(c,(x+70,GY-466),(x+70,GY-530),(x-30,GY-530),(x-30,GY-450),24);ln(c,[(x+40,GY-404),(x+100,GY-404)],16,DEEP)
    if drip:
        e=(t*1.5)%1;y=GY-432+94*e*e;c.new_path();c.move_to(x-30,y-22);c.curve_to(x-14,y,x-18,y+14,x-30,y+14);c.curve_to(x-42,y+14,x-46,y,x-30,y-22);c.close_path();O(c,ROSE,5);e<.25 and rays(c,x-30,GY-340,14,38,4,1,DEEP,6,-2.7,-.44)
def spanner(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610;q=k+2.35
    def zero():
        g=ss(1.0,1.5,u);b=P_(c,220,H_,B,t,look=.7,lookv=mix(.4,0,g),smile=mix(0,.4,g),brow=1.1,blush=.6,glowh=1,hl=(-.055,.33),hr=(.14,.12),br=1);x,y=b['hand'];ph(c,x+14,y-32,.15,1);fist(c,(x,y))
        rr(c,760,GY-600,230,598,6);O(c,(1,1,1),9);c.new_path();c.arc(790,GY-300,10,0,7);O(c,DEEP,4)
        if g>0: st=math.sin(u*13)*.05*(1-ss(1.5,1.6,u));P_(c,mix(1220,850,ss(.9,1.55,u)),H_,A,t,look=-.7,smile=.6,brow=1.1,blush=1,glowh=1,lean=-.06,fl=-.042-st,fr=.042+st,hl=(-.16,-.06),hr=(.055,.33),bl=-1)
        e=1-ss(1.0,1.2,u);pop(c,560,740,E_(.2,u)*e,lambda:(rr(c,-92,-54,184,108,50),O(c,(1,1,1),7),[(c.new_path(),c.arc(-42+i*42,8*math.sin(t*3-i),11,0,7),c.set_source_rgb(*SOFT),c.fill()) for i in range(3)]))
    def one():
        v=ss(k+.1,k+1.9,u);clockf(c,760,900,150,10+6*v,0);b=P_(c,230,H_,B,t,look=.65,lookv=mix(.4,-.1,v),smile=-.1,brow=1.1,blush=.5,glowh=1,hl=(-.055,.33),hr=(.14,.12),br=1);x,y=b['hand'];ph(c,x+14,y-32,.15,1);fist(c,(x,y));tx(c,430,690,'how was your day?',50,E_(k+.05,u),(1,1,1));tx(c,770,1140,'6 hours',60,E_(k+1.6,u),ROSE)
    def two():
        e=ss(q+.55,q+1.05,u);sink(c,560,t);b=P_(c,170,H_,B,t,look=.75,smile=mix(-.1,.6,e),brow=1.4,blush=.7,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.18,.06),1-e*.5),br=1);st=math.sin(u*15)*.09*(1-e)
        X=mix(1260,880,e);a=P_(c,X,H_,A,t,look=-.75,smile=.62,brow=1.1,blush=1,glowh=1,lean=-.10*(1-e*.7),fl=-.042-st,fr=.042+st,hl=(-.20,-.02),hr=(.055,.33),bl=-1);x,y=a['handl'];spann(c,x,y,.74,-.25);fist(c,(x,y));[ln(c,[(X+130+i*16,GY-160-i*80),(X+190+i*16,GY-160-i*80)],7,SOFT) for i in range(3)] if e<.98 else None
        tag(c,360,690,'20 minutes',E_(q+.95,u),-.05,62)
    def three():
        sink(c,540,t);b=P_(c,165,H_,B,t,look=.75,lookv=-.1,smile=.6,brow=1.2,blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33));a=P_(c,880,H_,A,t,look=-.4,lookv=-.25,smile=.64,brow=1.2,blush=1.1,glowh=1,hl=(-.235,-.06),hr=(.055,.33),bl=-1);x,y=a['handl'];r=.06*math.sin(t*4);spann(c,x,y+4,.80,-.12+r);fist(c,(x,y));rays(c,x-28,y-195,100,136,9,ss(l+.3,l+.7,u),DEEP,9,-3.3,.3)
        tag(c,330,680,'wrong size',E_(l+.7,u),-.05,58,(1,1,1))
    seq(c,u,[k-.1,q-.05,l-.1],[zero,one,two,three])
def flagp(c,x,y,s,e,col=ROSE):
    if e<=.03: return
    ln(c,[(x,y),(x,y-230*e)],11);w=tw(c,s,46,'Uns Sans')+50;c.save();c.translate(x,y-230*e);c.scale(e,e);c.new_path();c.move_to(0,-6);c.line_to(w,-6);c.line_to(w-22,38);c.line_to(w,82);c.line_to(0,82);c.close_path();O(c,col,7);txt(c,s,w/2-8,55,46,INKL,1,'Uns Sans');c.restore()
def canoe(c,u,t,at,d):
    k=at(1);l=at(2);H_=520
    P0=[(120,1360),(300,1200),(640,1290),(700,1080),(420,1010),(620,860),(900,830)]
    def path(v):   # one line that keeps going
        pts=[];n=len(P0)-1
        for i in range(n):
            p=[P0[max(0,min(n,i+j-1))] for j in range(4)]
            for q in range(14):
                s=q/14;pts.append(tuple(.5*(2*p[1][z]+(p[2][z]-p[0][z])*s+(2*p[0][z]-5*p[1][z]+4*p[2][z]-p[3][z])*s*s+(3*p[1][z]-p[0][z]-3*p[2][z]+p[3][z])*s**3) for z in(0,1)))
        return pts[:max(2,int(len(pts)*v))]
    def one():
        x=mix(330,430,ss(0,1.6,u))+190*ss(k+.6,k+1.3,u)+260*ss(k+1.5,k+2.5,u);mv=(u<1.6)+(k+.6<u<k+1.3)+(k+1.5<u<k+2.5);z=math.sin(t*12)*(mv>0)
        P_(c,130,560,B,t,look=.8,smile=.4,brow=1.3,blush=.7,glowh=1)
        def fl_(X,h_,s,e,col):
            if e<=.03: return
            ln(c,[(X,GY-4),(X,GY-h_*min(1,e/.9 if e<.95 and h_>800 else e))],12);w=tw(c,s,50,'Uns Sans')+64;c.save();c.translate(X,GY-h_*min(1,e/.9 if e<.95 and h_>800 else e));c.scale(e,e);c.new_path();c.move_to(0,0);c.line_to(w,0);c.line_to(w-26,46);c.line_to(w,92);c.line_to(0,92);c.close_path();O(c,col,7);txt(c,s,w/2-8,62,50,INKL,1,'Uns Sans');c.restore()
        fl_(285,730,'Thursday',E_(k+.55,u),ROSE);fl_(575,850,'a week on Sunday',.90*E_(k+1.9,u),(1,1,1))
        P_(c,x,560,A,t,look=.8 if mv else -.6,smile=.6,brow=1,blush=1,glowh=1,fl=-.045-.05*z,fr=.045+.05*z,hl=(-.055,.33),hr=mix((.055,.33),(.17,.06),.5+.5*(mv>0)),br=1)
        dash(c);ln(c,[(x+70,GY+46),(1120,GY+46)],9,DEEP);dash(c,0);ln(c,[(150,GY+46),(x+40,GY+46)],9,DEEP)
    def two():
        r=.035*math.sin(t*1.8);y0=GY-90+8*math.sin(t*1.8);c.save();c.translate(540,y0);c.rotate(r);c.translate(-540,-y0);z=math.sin(t*2.6)
        c.save();c.translate(0,-88);b=P_(c,340,H_,B,t,sit=1,look=.6,smile=mix(.05,.55,ss(l+1.6,l+2,u)),brow=1.4,blush=.9,glowh=1,shadow=0,hl=(.03,.20),hr=(.17,.10+.04*z),bl=1,br=1);a=P_(c,640,H_,A,t,sit=1,look=.1-.7,smile=.66,brow=1.2,blush=1,glowh=1,shadow=0,hl=(.03,.20),hr=(.17,.10-.04*z),bl=1,br=1);c.restore()
        for q,s in((b,1),(a,-1)):
            x,y=q['hand'];y-=88;c.save();c.translate(x,y);c.rotate(.30+.08*z*s);ln(c,[(0,-120),(0,190)],13);c.save();c.translate(0,220);c.scale(.55,1.3);c.new_path();c.arc(0,0,44,0,7);c.restore();O(c,(1,1,1),7);c.restore();fist(c,(x,y))
        c.new_path();c.move_to(70,y0-140);c.curve_to(130,y0-70,200,y0-64,300,y0-64);c.line_to(780,y0-64);c.curve_to(880,y0-64,950,y0-70,1010,y0-140);c.curve_to(1010,y0+10,920,y0+66,800,y0+66);c.line_to(280,y0+66);c.curve_to(160,y0+66,70,y0+10,70,y0-140);c.close_path();O(c,ROSE,11);heart(c,540,y0+2,32,DEEP);c.restore()
        for j in(0,1):
            yy=GY-46+j*60;p=[(-40+i*30,yy+15*math.sin(i*.9+t*(2.4-j)+j*2)) for i in range(40)];c.new_path();[c.line_to(*q) for q in p];c.line_to(1160,yy+70);c.line_to(-40,yy+70);c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve() if 0 else None;c.c.set_source_rgb(*((1,1,1) if j==0 else PAPER));c.c.fill();ln(c,p,8)
        c.new_path();c.arc(890,650,64,0,7);O(c,ROSE,8);rays(c,890,650,86,120,10,1,DEEP,8,0,5.65)
        tag(c,360,640,'June?',E_(l+1.9,u),-.05,70)
    if u<l-.3: floor(c,GY) if 0 else None
    seq(c,u,[l-.05],[one,two])
def dog(c,x,y,s,t,f=1,paw=0):
    c.save();c.translate(x,y);c.scale(s*f,s);w=.35*math.sin(t*16);c.save();c.translate(-92,-120);c.rotate(-.7+w);ln(c,[(0,0),(-84,-20)],16);c.restore()
    c.new_path();c.move_to(-100,0);c.curve_to(-120,-120,-60,-210,20,-216);c.line_to(66,-200);c.curve_to(76,-120,70,-60,72,0);c.close_path();O(c,(1,1,1),8);ln(c,[(20,-4),(22,-96)],6);bz(c,(-96,-4),(-60,-14),(-30,-70),(-76,-96),6)
    if paw>0: ln(c,[(52,-130),(mix(60,150,paw),mix(-60,-168,paw))],26);ln(c,[(52,-130),(mix(60,150,paw),mix(-60,-168,paw))],14,PAPER)
    c.save();c.translate(48,-268);c.rotate(.06*math.sin(t*4));rr(c,-74,-74,148,140,60);O(c,(1,1,1),8);rr(c,20,-20,96,72,32);O(c,(1,1,1),7);c.new_path();c.arc(108,-4,15,0,7);O(c,INKL,3);c.new_path();c.arc(24,-34,9,0,7);c.set_source_rgb(*INKL);c.fill();c.save();c.translate(-48,-50);c.rotate(.25+.08*math.sin(t*8));rr(c,-26,0,48,112,24);O(c,INKL,4);c.restore();rr(c,50,40,30,46+4*math.sin(t*12),14);O(c,ROSE,5);c.restore();rr(c,0,-214,82,22,10);O(c,ROSE,5);c.restore()
def mumhat(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;s2=k+1.15
    def one():
        p=ss(k+.1,k+.5,u);b=P_(c,250,H_,B,t,look=.65,lookv=.45,smile=.62,brow=1.2,blush=.9,glowh=1,lean=.08*p,hl=(-.055,.33),hr=mix((.055,.33),(.255,.215),p),br=1);dog(c,600,GY-4,1.05,t,-1,p);P_(c,900,H_,A,t,look=-.75,lookv=.2,smile=.6,brow=1,blush=1,glowh=1);
        u>k and tag(c,560,700,'1. the dog',E_(k+.15,u),-.04,58)
    def two():
        w=.03*math.sin(t*9);b=P_(c,220,H_,B,t,look=.7,smile=.5,brow=1.2,blush=.9,glowh=1,hl=(-.055,.33),hr=(.15,-.10-w),br=1);P_(c,560,H_*.96,G(0),t,look=-.7,smile=.55,brow=1.1,blush=.6,hl=(-.15,-.10+w),hr=(.055,.33),bl=-1);P_(c,890,H_,A,t,look=-.7,smile=.35,brow=1.3,blush=1.2,glowh=1);tag(c,560,690,'2. the sister',E_(s2+.15,u),.04,58)
    def three():
        X=640;z=math.sin(t*13);y=GY-.235*H_
        rr(c,X-190,y-290,380,330,60);O(c,PALE,9);[(rr(c,X+q*200-46,y-90,92,190,36),O(c,(1,1,1),8)) for q in(-1,1)];rr(c,X-180,y+6,360,96,22);O(c,(1,1,1),8);[ln(c,[(X+q*150,y+104),(X+q*150,GY-4)],16) for q in(-1,1)]
        m=flip(c,X,H_,G(3),t,sit=1,look=.55,lookv=.5,smile=.62,brow=1.1,blush=.9,glowh=0,hl=(.09,.13+.01*z),hr=(.17,.13-.01*z),bl=1,br=1);x,yy=m['head'];r=m['r'];[(c.new_path(),c.arc(x-r*.18+q*r*.36,yy+r*.10,r*.27,0,7),c.set_source_rgb(*INKL),c.set_line_width(5),c.c.set_source_rgb(*INKL),c.c.stroke()) for q in(-1,1)]
        hx,hy=X-90,m['hand'][1];g=mix(.35,1,ss(l,l+2.2,u))
        ln(c,[(hx-60-6*z,hy-60),(hx+30,hy+10)],8);ln(c,[(hx+50+6*z,hy-70),(hx-30,hy+10)],8)
        c.save();c.translate(hx,hy+4);W2=130;c.new_path();c.move_to(-W2,0);c.line_to(W2,0);h2=230*g;c.curve_to(W2,h2*.9,W2*.5,h2*1.1,0,h2*1.1);c.curve_to(-W2*.5,h2*1.1,-W2,h2*.9,-W2,0);c.close_path();O(c,ROSE,9)
        for i in range(int(5*g)): yy=36+i*36;w_=W2*(1-.10*i*(i>2));c.new_path();[c.line_to(-w_+8+j*(2*w_-16)/14,yy+(9 if j%2 else -9)) for j in range(15)];c.set_line_width(6);c.set_source_rgb(*DEEP);c.stroke()
        c.new_path();c.arc(0,h2*1.1+26,34,0,7);O(c,(1,1,1),7);rr(c,-W2-10,-20,2*W2+20,44,14);O(c,(1,1,1),7);c.restore()
        c.new_path();c.arc(170,GY-54,52,0,7);O(c,ROSE,8);[bz(c,(130,GY-70+i*18),(150,GY-96+i*18),(190,GY-90+i*18),(212,GY-60+i*14),5,DEEP) for i in range(3)];bz(c,(210,GY-40),(290,GY+6),(340,GY-60),(hx-90,hy+60),5,DEEP)
        for q in(-1,1): fist(c,(hx+q*118,hy+4),15)
        tag(c,540,640,'told: nothing',E_(l+.2,u),-.03,60,(1,1,1))
        e=E_(l+1.7,u)
        def bub(): rr(c,-84,-84,168,150,56);O(c,(1,1,1),7);c.new_path();c.arc(-60,88,12,0,7);O(c,(1,1,1),5);c.save();c.scale(.25,.25);c.translate(0,-GY+520);person(c,0,GY,560,B,t,look=0,smile=.5,brow=1,blush=1);c.restore()
        pop(c,900,740,e*0,bub)
    seq(c,u,[s2-.05,l-.1],[one,two,three])
def pige(c,x,y,s,t,f=1):   # a very round pigeon
    c.save();c.translate(x,y);c.scale(s*f,s);n=6*max(0,math.sin(t*5));[ (ln(c,[(q,-30),(q,0)],10,DEEP),ln(c,[(q-16,0),(q+22,0)],9,DEEP)) for q in(-26,30)]
    c.new_path();c.move_to(-196,-96);c.line_to(-120,-150);c.curve_to(-60,-220,20,-216,50,-240);c.curve_to(60,-270,52,-300,60+n,-322);c.curve_to(84+n,-366,150+n,-356,154+n,-306);c.curve_to(156+n,-280,136,-262,140,-220);c.curve_to(158,-90,90,-24,0,-24);c.curve_to(-70,-24,-110,-60,-196,-96);c.close_path();O(c,PALE,9)
    c.save();c.new_path();c.move_to(62,-262);c.curve_to(90,-240,120,-246,142,-264);c.line_to(144,-216);c.curve_to(116,-196,76,-200,48,-228);c.close_path();c.restore();O(c,ROSE,6)
    c.new_path();c.move_to(30,-170);c.curve_to(-20,-190,-90,-160,-150,-104);c.curve_to(-80,-60,0,-70,30,-170);c.close_path();O(c,(1,1,1),7);[ln(c,[(-50-i*26,-96-i*2),(-20-i*26,-136+i*10)],9) for i in(0,1)]
    c.new_path();c.move_to(152+n,-318);c.line_to(196+n,-300);c.line_to(150+n,-290);c.close_path();O(c,DEEP,5);c.new_path();c.arc(116+n,-318,15,0,7);O(c,(1,1,1),5);c.new_path();c.arc(119+n,-318,6,0,7);c.set_source_rgb(*INKL);c.fill();c.restore()
def bush(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-190,0);[c.arc(a,b,r,z0,z1) for a,b,r,z0,z1 in((-130,-70,76,1.9,4.6),(-60,-150,84,3.2,5.6),(56,-156,84,4.0,6.2),(132,-72,76,4.9,7.5))];c.line_to(190,0);c.close_path();O(c,(1,1,1),9);[bz(c,(a,b),(a+12,b-22),(a+34,b-22),(a+46,b),6,SOFT) for a,b in((-110,-60),(-20,-120),(50,-60),(-30,-40),(90,-100))];c.restore()
def pigeon(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610;q=k+1.15
    def one():
        sp_=ss(q-.1,q+.2,u);st=math.sin(u*9)*.05*(1-sp_);mv=mix(0,120,ss(0,q,u))
        bin_=ss(.4,.9,u)
        b=P_(c,140+mv,H_,B,t,look=.75,lookv=mix(0,-.1,sp_),smile=.4,brow=mix(.9,1.4,sp_),blush=.7,glowh=1,fl=-.042-st,fr=.042+st,hl=(-.055,.33),hr=mix((.055,.33),(.08,.12),bin_),br=1)
        x,y=b['hand'];c.save();c.translate(x+2,y);[(rr(c,-34+i*36,-32,30,62,8),O(c,DEEP,6)) for i in(0,1)];c.restore();fist(c,(x,y));s=b['sh'];bz(c,(s[0]-8,s[1]),(s[0]+10,s[1]+30),(x-20,y-60),(x-10,y-32),5)
        a=P_(c,430+mv,H_,A,t,look=mix(-.4,.8,sp_),lookv=0,smile=.15,mouth_o=0 if sp_<.5 else .7,brow=mix(.9,1.5,sp_),blush=1,glowh=1,fl=-.042-st,fr=.042+st,hl=mix((-.055,.33),(-.20,.10),sp_),hr=mix((.055,.33),(.20,-.02),sp_),bl=-1,br=1)
        u<q and say(c,470+mv,700,['so anyway, I…'],50,u,.35,1-ss(q-.15,q,u),20)
        wg=.03*math.sin(t*14)*sp_;c.save();c.translate(890,GY-2);c.rotate(wg);c.translate(-890,-(GY-2));bush(c,890,GY-2,.86,t);c.restore();[(c.new_path(),c.arc(870+i*36,GY-110,7,0,7),c.set_source_rgb(*INKL),c.fill()) for i in(0,)] if sp_>.5 else None
        if u>k+2.6: say(c,560,712,['kingfisher.'],62,u,k+2.75,1,-10,ROSE)
    def two():
        b=P_(c,150,H_,B,t,look=.75,smile=.66,brow=1.2,blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33));a=P_(c,390,H_,A,t,look=.7,smile=.35,brow=1.5,blush=1.4,glowh=1,hl=(-.055,.33),hr=(.10,-.02),br=1)
        e=max(.02,E_(l+.05,u,.5));c.save();c.translate(810,GY-4);c.scale(e,e);pige(c,0,0,1.25,t,-1);c.restore();[(c.new_path(),c.arc(560+i*34,GY-10-(i%2)*4,7,0,7),O(c,ROSE,3)) for i in range(3)];tag(c,760,680,'pigeon',E_(l+.5,u),-.04,66,(1,1,1))
        thread(c,b['heart'],(a['heart'][0],a['heart'][1]),50,1,t,n=ss(l+.6,l+1.0,u))
    seq(c,u,[l-.05],[one,two])
def lampp(c,x): ln(c,[(x,GY-4),(x,GY-700)],18);rr(c,x-46,GY-30,92,28,8);O(c,PALE,7);c.new_path();c.move_to(x-60,GY-700);c.line_to(x+60,GY-700);c.line_to(x+40,GY-820);c.line_to(x-40,GY-820);c.close_path();O(c,ROSE,9);c.new_path();c.move_to(x-58,GY-820);c.line_to(x,GY-864);c.line_to(x+58,GY-820);c.close_path();O(c,INKL,4)
def gate(c,x):
    for i in range(4): X=x+i*54;c.new_path();c.move_to(X-20,GY-4);c.line_to(X-20,GY-220);c.line_to(X,GY-256);c.line_to(X+20,GY-220);c.line_to(X+20,GY-4);c.close_path();O(c,(1,1,1),7)
    for y in(GY-176,GY-70): rr(c,x-34,y,230,20,5);O(c,(1,1,1),6)
def nearly(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=630
    def one():
        lampp(c,95);moon(c,960,640,52);[star_2(c,(230,820,1010,880)[i],(600,590,760,700)[i],11,t+i) for i in range(4)];gate(c,870)
        up=ss(k-.2,k+1.0,u)*(1-ss(l-.25,l+.05,u));dn=ss(l-.1,l+.3,u)
        b=P_(c,310,H_,B,t,look=.75,smile=mix(.35,-.05,dn),brow=mix(1.2,1.5,dn),blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33));a=P_(c,765,H_,A,t,look=mix(-.75,.55,dn),lookv=-.35*dn,smile=mix(.25,.05,dn),brow=1.4,blush=1.5,glowh=0,hl=mix((-.055,.33),(-.05,.12),up),hr=(.055,.33),bl=-1)
        hx,hy=a['heart'];r=a['r'];s=1+.08*math.sin(t*9);heart(c,hx,mix(hy,hy-.03*H_,up),(24+26*up)*s,DEEP)
        rays(c,hx,hy-14,58,84,7,up,DEEP,7,0,5.4)
        u<l and say(c,560,760,['I just wanted','to tell you…'],56,u,k+.05,1-ss(l-.2,l,u),110,ROSE);say(c,560,730,['drive safely.'],62,u,l+.05,1,110,(1,1,1))
    def two():
        lampp(c,850);moon(c,150,640,52);w=math.sin(u*7)*.05;x=mix(620,470,ss(m,m+1.6,u));b=P_(c,x,H_*1.02,B,t,look=-.2,lookv=.9,smile=.30,brow=1.4,blush=1,glowh=1,fl=-.042-w,fr=.042+w,hl=(-.055,.33),hr=(.055,.33))
        for i in range(5): X=x+90+i*66;c.save();c.translate(X,GY+34+(i%2)*22);c.rotate(-.1);c.scale(1.5,.6);c.new_path();c.arc(0,0,15,0,7);c.restore();O(c,INKL,2)
        def nocar(): rr(c,-130,-90,260,170,60);O(c,(1,1,1),7);c.save();c.translate(-6,24);c.scale(.8,.8);c.new_path();c.move_to(-104,20);c.line_to(-104,-20);c.line_to(-64,-26);c.curve_to(-46,-66,40,-66,58,-26);c.line_to(104,-18);c.line_to(104,20);c.close_path();O(c,ROSE,7);[(c.new_path(),c.arc(q*56,24,20,0,7),O(c,INKL,3)) for q in(-1,1)];c.restore();txt(c,'?',88,-26,64,DEEP,1,'Uns Sans');[(c.new_path(),c.arc(20-i*0,104+i*30,13-i*4,0,7),O(c,(1,1,1),5)) for i in(0,)]
        pop(c,x+16,650,.9*E_(m+.3,u),nocar)
    seq(c,u,[m-.1],[one,two])
def star_2(c,x,y,r,t): r=r*(1+.3*math.sin(t*3));ln(c,[(x-r,y),(x+r,y)],5,SOFT);ln(c,[(x,y-r),(x,y+r)],5,SOFT)
def tort(c,x,y,s,t,go=1):
    c.save();c.translate(x,y);c.scale(s,s);z=math.sin(t*5)*go;[ln(c,[(q,-50),(q+(14*z if i%2 else -14*z),-6)],34) for i,q in enumerate((-100,-56,56,100))];[ln(c,[(q,-50),(q+(14*z if i%2 else -14*z),-8)],20,PAPER) for i,q in enumerate((-100,-56,56,100))]
    c.save();c.translate(150,-104+4*z);ln(c,[(-60,50),(0,6)],44);ln(c,[(-60,50),(0,6)],30,PAPER);rr(c,-36,-52,96,82,38);O(c,(1,1,1),8);c.new_path();c.arc(26,-20,7,0,7);c.set_source_rgb(*INKL);c.fill();bz(c,(20,8),(30,18),(42,14),(50,2),6);c.restore()
    c.new_path();c.move_to(-150,-46);c.curve_to(-150,-230,150,-230,150,-46);c.close_path();O(c,ROSE,9);[(c.save(),c.translate(a,b),c.new_path(),[c.line_to(math.cos(i*1.047)*36,math.sin(i*1.047)*30) for i in range(6)],c.close_path(),c.restore(),O(c,(1,1,1),6)) for a,b in((0,-134),(-76,-90),(76,-90))];c.restore()
def slow(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=600
    def one():
        for i,(X,P) in enumerate(((230,G(0)),(540,G(1)),(850,G(2)))):
            on=ss(1.5+i*.35,1.9+i*.35,u) if i<2 else 0;b=P_(c,X,H_,P,t,look=[.5,0,-.4][i]*.6,smile=mix(.1,.6,on),brow=1,blush=on,glowh=on)
            pop(c,X,690,E_(1.5+i*.35,u) if i<2 else E_(2.2,u),(lambda:heart(c,0,8,66*(1+.05*math.sin(t*5)),ROSE)) if i<2 else (lambda:heart(c,0,8,58,SOFT,1,8)))
        tag(c,540,800 if 0 else GY+66,'friends first',E_(2.7,u),0,46) if 0 else None
    def two():
        v=ss(k-.3,l+1.2,u);tx_=mix(150,560,v);tort(c,tx_,GY-4,1.25,t);bx=tx_-60;by=700+10*math.sin(t*2);bz(c,(tx_-40,GY-230),(tx_-60,1000),(bx+20,900),(bx,by+60),6);heart(c,bx,by,110,ROSE);heart(c,bx,by,110,INKL,1,5) if 0 else None
        ln(c,[(960,GY-4),(960,GY-560)],14);[(c.new_path(),c.rectangle(770+(i%5)*37,GY-560+(i//5)*37,37,37),O(c,INKL if (i+i//5)%2 else (1,1,1),4)) for i in range(15)]
        a=0
    def three():
        op=1;x0,w,h=560,360,740
        def ins():
            for y in(GY-540,GY-370,GY-200): ln(c,[(x0+28,y),(x0+w-28,y)],7)
            for i in range(9):
                X=x0+80+(i%3)*100;Y=(GY-544,GY-374,GY-204)[i//3];s=.62+.05*((i*7)%3)
                jar(c,X,Y,s,t) if i==4 else (rr(c,X-36,Y-90,72,90,12),O(c,(1,1,1),6),rr(c,X-40,Y-108,80,24,6),O(c,INKL if i%2 else PALE,5),(rr(c,X-24,Y-66,48,34,4),O(c,PALE,4)))
            X,Y=x0+w-28,GY-h+28;[ln(c,[(X,Y),(X-math.cos(z)*90,Y+math.sin(z)*90)],4,SOFT) for z in(.05,.8,1.5)]
        fridge(c,x0,w,h,op,ins);g=ss(l+1.4,l+1.8,u);b=P_(c,215,H_+10,B,t,look=mix(.7,.1,g),lookv=.1*(1-g),smile=mix(.05,.3,g),brow=1.4,blush=.7,glowh=1,hl=(-.055,.33),hr=mix((.10,-.02),(.055,.33),g),br=1)
        say(c,300,690,['is it love, or','just… storage?'],50,u,l+.35,1-ss(l+1.55,l+1.75,u)*0,-50,(1,1,1))
    def four():
        q=m+.75;g=ss(q+.85,q+1.15,u);TY=GY-250;tabl(c,330,750,TY)
        b=P_(c,180,H_,B,t,sit=0,look=.7,smile=mix(.3,.62,g),brow=1.2,blush=1.1,glowh=1,hl=(-.055,.33),hr=mix((.255,.05),(.20,.02),ss(q-.2,q+.2,u)),br=1);a=P_(c,900,H_,A,t,look=-.7,smile=mix(.2,.66,g),brow=mix(1,1.4,g),blush=mix(.8,1.5,g),glowh=1,hl=mix((-.055,.33),(-.20,.05),g),hr=(.055,.33),bl=-1)
        s=ss(m+.2,m+.9,u);jar(c,mix(430,600,s),TY-2,.95,t);x,y=b['hand'];gherkin(c,x+18,y-34,.8,.4) if u>q-.1 else None;fist(c,(x,y));g>.6 and (gherkin(c,a['handl'][0]-16,a['handl'][1]-34,.8,-.4),fist(c,a['handl']))
        say(c,400,755,['I like this.','Do you?'],66,u,q,1,-110,ROSE);g>0 and thread(c,b['heart'],a['heart'],-250*0+60,g,t,n=g)
        if g>.5: heart(c,760,700+8*math.sin(t*3),44*g,DEEP)
    seq(c,u,[k-.15,l-.1,m-.1],[one,two,three,four])
for _n in 'p_label h_pickle spanner canoe mumhat pigeon nearly slow'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
