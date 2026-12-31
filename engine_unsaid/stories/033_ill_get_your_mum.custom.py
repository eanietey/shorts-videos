# film 033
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
G1,G3=G(1),G(3)
def specs(c,b,k=1):   # reading glasses
    x,y=b['head'];r=b['r']
    for q in(-1,1): c.c.new_path();c.c.arc(x+k*r*.28+q*r*.36,y+r*.10,r*.28,0,7);c.c.set_source_rgb(*INKL);c.c.set_line_width(5);c.c.stroke()
    ln(c,[(x+k*r*.28-r*.08,y+r*.08),(x+k*r*.28+r*.08,y+r*.08)],5)
def tash(c,b,k=1):   # Dad's moustache
    x,y=b['head'];r=b['r'];x+=k*r*.24;y+=r*.34;c.new_path();c.move_to(x,y-r*.10);c.curve_to(x+r*.25,y-r*.16,x+r*.42,y,x+r*.46,y+r*.14);c.curve_to(x+r*.28,y+r*.14,x+r*.12,y+r*.10,x,y+r*.05);c.curve_to(x-r*.12,y+r*.10,x-r*.28,y+r*.14,x-r*.46,y+r*.14);c.curve_to(x-r*.42,y,x-r*.25,y-r*.16,x,y-r*.10);c.close_path();c.set_source_rgb(*INKL);c.fill()
def dad(c,x,h,t,**k): o=P_(c,x,h,G1,t,**k);tash(c,o,max(-1,min(1,k.get('look',0))));return o
def mum(c,x,h,t,**k): o=P_(c,x,h,G3,t,**k);specs(c,o,max(-1,min(1,k.get('look',0))));return o
def hset(c,x,y,rot=0,s=1):   # an old telephone receiver
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-14,-70);c.curve_to(30,-50,30,50,-14,70);ln_=22;c.set_line_width(26);c.set_source_rgb(*INKL);c.stroke();[(rr(c,-44,q-20,44,40,12),O(c,INKL,3)) for q in(-66,66)];c.restore()
def coil(c,p,q,sag,t):   # curly phone cord
    P=[];n=150
    for i in range(n+1):
        v=i/n;x=p[0]+(q[0]-p[0])*v;y=p[1]+(q[1]-p[1])*v+sag*4*v*(1-v);P.append((x+13*math.cos(v*110),y+13*math.sin(v*110)+4*math.sin(t*4+v*8)))
    ln(c,P,5,DEEP)
def wheel(c,x,y,r,rot=0):
    c.new_path();c.arc(x,y,r,0,7);O(c,INKL,4);c.new_path();c.arc(x,y,r*.60,0,7);O(c,(1,1,1),5);[ln(c,[(x,y),(x+math.cos(rot+i*1.2566)*r*.5,y+math.sin(rot+i*1.2566)*r*.5)],7) for i in range(5)];c.new_path();c.arc(x,y,r*.14,0,7);O(c,DEEP,4)
def car(c,x,s,rot=0,f=1,who=None,t=0):
    c.save();c.translate(x,GY-4);c.scale(s*f,s);c.new_path();c.move_to(-240,-50);c.line_to(-240,-130);c.curve_to(-235,-160,-200,-165,-150,-170);c.curve_to(-110,-270,-80,-280,-20,-280);c.line_to(40,-280);c.curve_to(90,-280,110,-240,140,-172);c.curve_to(210,-165,240,-150,240,-110);c.line_to(240,-50);c.close_path();O(c,ROSE,9)
    c.new_path();c.move_to(-118,-172);c.curve_to(-90,-246,-70,-252,-30,-252);c.line_to(-14,-252);c.line_to(-14,-172);c.close_path();O(c,(1,1,1),6);c.new_path();c.move_to(8,-172);c.line_to(8,-252);c.line_to(36,-252);c.curve_to(70,-252,84,-220,104,-172);c.close_path();O(c,(1,1,1),6)
    ln(c,[(-4,-160),(-4,-66)],5);ln(c,[(-60,-140),(-34,-140)],8);c.new_path();c.arc(226,-124,13,0,7);O(c,(1,1,1),5);wheel(c,-140,-50,52,rot);wheel(c,140,-50,52,rot);c.restore()
def house(c,x,s=1):
    c.save();c.translate(x,GY-4);c.scale(s,s);rr(c,-190,-420,380,420,4);O(c,(1,1,1),9);c.new_path();c.move_to(-230,-410);c.line_to(0,-600);c.line_to(230,-410);c.close_path();O(c,PALE,9);rr(c,-50,-210,100,210,6);O(c,ROSE,7);[(rr(c,q-45,-360,90,90,4),O(c,(1,1,1),6),ln(c,[(q,-360),(q,-270)],5),ln(c,[(q-45,-315),(q+45,-315)],5)) for q in(-105,105)];c.restore()
def thought(c,x,y,rows,size,e,side,hrt=1):
    w=max(tw(c,r,size,'Uns Sans') for r in rows)+size*1.6+(size*1.3 if hrt else 0);h=size*1.25*len(rows)+size*1.1
    def dr():
        for i,r in enumerate(rows): txt(c,r,-size*.55*hrt,-h/2+size*1.42+i*size*1.25,size,INKL,1,'Uns Sans')
        if hrt: heart(c,w/2-size*1.05,2,size*.55,DEEP)
    cloudq(c,x,y,w,h,e,side,dr)
GR_=mix(INKL,SOFT,.75)
def over_(c,b,H,hd,bend=1):   # the same for the grey people
    s=b['sh'];p=bpts(s,(s[0]+hd[0]*H,s[1]+hd[1]*H),.17*H,bend,.40);ln(c,p,.0205*H,GR_);c.new_path();c.arc(*p[-1],13,0,7);c.set_source_rgb(*GR_);c.c.set_source_rgb(*GR_);c.c.fill()
def p_ring(c,u,t,at,d):   # Dad hands the phone over at once
    floor(c,GY);H_=600;g=ss(.75,1.3,u);z=.012*math.sin(t*16)
    a=P_(c,160,H_,A,t,look=.75,smile=mix(.5,.05,ss(1.5,2,u)),brow=1.3,blush=1,glowh=1,hl=(-.055,.33),hr=(.115,-.075),br=1);x,y=a['hand'];ph(c,x+4,y-10,.12,.95);fist(c,(x,y))
    m=mum(c,945,H_*.97,t,look=-.75,smile=.45,brow=1.3,blush=.6,hl=mix((-.055,.33),(-.13,.05),g),hr=(.055,.33),bl=-1)
    f=dad(c,590,H_,t,look=mix(-.6,.75,g),smile=-.05,brow=1.6,mouth_o=.55*(u>1.1),hl=(-.055,.33),hr=mix((.10,-.07),(.27,.05+z),g),br=1,lean=.05*g);x,y=f['hand'];hset(c,x+mix(-4,22,g),y,mix(.1,.5,g),.9);fist(c,(x,y))
    rr(c,395,GY-196,130,194,8);O(c,(1,1,1),8);rr(c,412,GY-240,96,46,14);O(c,ROSE,7);c.new_path();c.arc(460,GY-218,11,0,7);O(c,(1,1,1),4)
    coil(c,(470,GY-225),(x+20,y+66),190,t);say(c,590,770,['I’ll get your mum!'],54,u,1.0,1,-20)
    rays(c,x+30,y,96,128,6,g,DEEP,7,-1.5,.9)
def h_weather(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=630;q=l*.56
    def one():
        f=dad(c,215,H_,t,look=.75,lookv=.15,smile=.35,brow=1.4,blush=.8,glowh=1,hl=(-.055,.33),hr=(.15,.10),br=1);x,y=f['hand'];ph(c,x+12,y-34,.15,1);fist(c,(x,y));specs(c,f,.75)
        e=E_(.1,u,.5)
        def scr():
            rr(c,-215,-390,430,780,56);O(c,INKL,4);rr(c,-192,-364,384,728,38);O(c,(1,1,1),4);txt(c,'where she lives',0,-290,46,INKL,1,'Uns Sans');heart(c,0,-235,24,DEEP)
            c.new_path();[c.arc(X,Y,r,a0,a1) for X,Y,r,a0,a1 in((-70,-70,50,1.6,4.5),(-15,-120,66,3.5,5.8),(62,-84,56,4.6,7.7))];c.close_path();O(c,PALE,8)
            for i in range(6): k_=(t*1.3+i*.37)%1;X=-80+i*32;ln(c,[(X,-10+k_*70),(X-8,14+k_*70)],8,DEEP)
            txt(c,'7°',0,190,112,INKL,1,'Uns Sans');rr(c,-160,232,320,86,40);O(c,ROSE,5);txt(c,'needs a coat',0,290,46,INKL,1,'Uns Sans')
        pop(c,730,970,e,scr,.03*math.sin(t*1.5))
        tag(c,245,GY-H_-100+0*q,'9 years',E_(q+.45,u),-.05,60)
    def two():
        zip_=lambda b,k:(ln(c,[(b['head'][0]+k*b['r']*.25-24,b['head'][1]+b['r']*.45),(b['head'][0]+k*b['r']*.25+24,b['head'][1]+b['r']*.45)],5))
        f=dad(c,400,H_,t,look=.35,lookv=-.2,smile=.1,brow=1.5,blush=.9,glowh=1,hl=(-.055,.33),hr=(.055,.33));m=mum(c,680,H_*.96,t,look=-.35,lookv=-.2,smile=.15,brow=1.5,blush=.9,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        for i,(x,y) in enumerate(((140,860),(300,660),(540,600),(780,660),(940,860))):
            g=ss(l+3.0,l+3.3,u) if i==4 else 0;e=E_(l+.15+i*.2,u)*(1+g*(.16+.05*math.sin(t*9)));s=-1 if x>540 else 1
            def bb(i=i,s=s): rr(c,-68,-60,136,112,46);O(c,ROSE if i<4 or g<.5 else (1,1,1),7);c.new_path();c.move_to(s*20,48);c.line_to(s*52,86);c.line_to(s*48,40);c.set_source_rgb(*INKL);c.fill();txt(c,str(i+1),0,20,64,INKL,1,'Uns Sans')
            pop(c,x,y+8*math.sin(t*2+i),e,bb)
        ln(c,[(490,GY-14),(590,GY-14)],1,PAPER)
    seq(c,u,[l-.1],[one,two])
def tyres(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        g=ss(k-.1,k+.3,u);f=dad(c,240,H_,t,look=.7,smile=mix(.1,.35,g),brow=1.5,blush=1.2,glowh=1,hl=(-.055,.33),hr=(.115,-.075),br=1);x,y=f['hand'];hset(c,x-2,y,.1,.85);fist(c,(x,y))
        ln(c,[(560,GY-4),(560,640)],4,SOFT) if 0 else None
        a=P_(c,850,H_,A,t,look=-.7,lookv=-.1,smile=mix(.3,.05,g),brow=mix(1,1.8,g),blush=1,glowh=1,hl=(-.115,-.075),hr=(.055,.33),bl=-1);x2,y2=a['handl'];ph(c,x2-4,y2-10,-.12,.95);fist(c,(x2,y2))
        coil(c,(x+10,y+64),(x2-10,y2+40),150,t)
        thought(c,350,635,['I miss you'],58,E_(.25,u)*(1-ss(k-.15,k+.1,u)),-1)
        if u>k: say(c,430,745,['how are','your tyres?'],60,u,k+.75,1,-110)
        e=E_(k+1.0,u)
        if e>.03: wheel(c,555,GY-92+(-60*abs(math.sin(u*4))*(1-ss(k+1.2,k+2.2,u))),86*e,u*1.5)
    def two():
        car(c,560,1.25,0,1);b=.5*math.sin(t*9);
        a=P_(c,130,H_,A,t,look=.7,smile=.4,brow=1.4,blush=1,glowh=1,hl=(-.055,.33),hr=(.17,.05),br=1)
        tag(c,385,GY+72-0,'fine',E_(l+.35,u),-.05,50,(1,1,1));tag(c,735,GY+72,'fine',E_(l+.55,u),.05,50,(1,1,1))
        q=l+1.5;tag(c,600,800,'Tuesday: also fine',E_(q,u),-.03,60)
        
    seq(c,u,[l-.1],[one,two])
def aswan(c,x,y,s,t):   # an apple, cut into a swan, on a plate
    c.save();c.translate(x,y);c.scale(s,s);c.save();c.scale(1,.20);c.new_path();c.arc(0,40,210,0,7);c.restore();O(c,(1,1,1),8)
    c.new_path();c.move_to(-140,-60);c.curve_to(-150,0,-60,10,10,10);c.curve_to(100,10,130,-40,120,-90);c.curve_to(60,-60,-60,-50,-140,-60);c.close_path();O(c,(1,1,1),8)
    for i in range(4):   # feathers: thin slices
        c.save();c.translate(-20+i*8,-22);c.rotate(-.10-i*.20);c.new_path();c.move_to(40,0);c.curve_to(0,-46,-90,-52,-160,-30);c.curve_to(-100,0,-30,14,40,0);c.close_path();O(c,ROSE if i%2==0 else (1,1,1),7);c.restore()
    w=4*math.sin(t*2);bz(c,(98,-60),(150,-130),(40+w,-170),(84+w,-226),36);bz(c,(98,-60),(150,-130),(40+w,-170),(84+w,-226),22,ROSE);c.new_path();c.arc(94+w,-232,27,0,7);O(c,ROSE,7);c.new_path();c.move_to(116+w,-244);c.line_to(160+w,-226);c.line_to(114+w,-216);c.close_path();O(c,INKL,4);c.new_path();c.arc(98+w,-238,5,0,7);c.set_source_rgb(*INKL);c.fill();c.restore()
def swan(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.55
    def zero():
        f=dad(c,340,H_,t,look=-.6,lookv=.4,smile=-.2,brow=1.6,blush=.8,glowh=1,hl=(-.055,.33),hr=(.055,.33),tilt=-.06);thought(c,590,700,['I’m sorry'],62,E_(.3,u),1,1)
        rr(c,700,GY-560,250,558,6);O(c,(1,1,1),9);c.new_path();c.arc(728,GY-290,11,0,7);O(c,DEEP,4)
    def one():
        f=dad(c,270,H_,t,look=.7,smile=-.35,brow=-.5,mouth_o=.7*(math.sin(t*9)>0),hl=(-.055,.33),hr=mix((.055,.33),(.17,.02+.02*math.sin(t*12)),ss(k,k+.3,u)),br=1);a=P_(c,810,H_,A,t,look=-.7,smile=-.35,brow=-.5,mouth_o=.7*(math.sin(t*9)<=0),blush=1,hl=(-.17,.02+.02*math.cos(t*12)),hr=(.055,.33),bl=-1)
        random.seed(4);p=[(540+(110-i*.6)*math.cos(i*.9+math.sin(i))*(.7+.3*math.sin(i*1.7)),680+70*math.sin(i*1.3+int(t*8))) for i in range(34)];ln(c,p,7);clockf(c,540,960,92,4,0)
    def two():
        kn=max(0,math.sin((u-q-.45)*20))*(q+.45<u<q+1.4);door_(c,690,260,600);rays(c,690,GY-330,24,64,5,kn+.01,DEEP,9,2.2,4.1)
        a=sitp(c,280,H_,A,t,look=.65,smile=-.05,brow=1.5,blush=1,glowh=1,hl=(.05,.20),hr=(.12,.20));clockf(c,520,700,88,5,0);say(c,600,900,['knock','knock'],48,u,q+.5,1,60)
    def three():
        f=dad(c,215,H_,t,look=.7,lookv=.2,smile=.35,brow=1.8,blush=1.4,glowh=1,hl=(.12,.17),hr=(.20,.14),bl=1,br=1);x,y=540,GY-300;e=E_(l+.5,u)
        tabl(c,370,720,GY-240);aswan(c,545,GY-262,mix(.2,1.0,e) if e>.03 else .02,t);rays(c,560,GY-390,170,215,11,ss(l+1.0,l+1.4,u),DEEP,8,-3.0,-.14)
        a=P_(c,880,H_,A,t,look=-.65,lookv=.25,smile=mix(-.1,.6,ss(l+1.1,l+1.6,u)),brow=1.7,blush=1.3,glowh=1,hl=mix((-.055,.33),(-.05,.10),ss(l+1.0,l+1.5,u)),hr=(.055,.33),bl=-1)
    seq(c,u,[k-.1,q-.05,l-.1],[zero,one,two,three])
def boot(c,x,y,s=1,f=1): c.save();c.translate(x,y);c.scale(s*f,s);c.new_path();c.move_to(-34,-150);c.line_to(32,-150);c.line_to(34,-60);c.curve_to(80,-54,98,-34,96,0);c.line_to(-40,0);c.close_path();O(c,ROSE,8);ln(c,[(-40,-8),(94,-8)],12);ln(c,[(-32,-124),(30,-124)],6);c.restore()
def boots(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.35
    def zero(): m=mum(c,330,H_,t,look=.5,smile=-.2,brow=1.9,blush=.6,glowh=1,hl=(-.055,.33),hr=(.03,.06),br=1);thought(c,600,700,['I was','frightened'],58,E_(.3,u),-1,0);clockf(c,800,1010,110,9,u*14)
    def one():
        n=int(min(11,1+max(0,u-k)*11));z=.03*math.sin(t*40)
        def scr(): rr(c,-190,-330,380,660,52);O(c,INKL,4);rr(c,-168,-306,336,612,34);O(c,(1,1,1),4);txt(c,str(n),0,10,190,DEEP,1,'Uns Sans');txt(c,'missed calls',0,96,48,INKL,1,'Uns Sans');txt(c,'Mum',0,-190,62,INKL,1,'Uns Sans');heart(c,0,190,34,DEEP)
        pop(c,540,980,1,scr,z);rays(c,540,980,370,420,12,1,DEEP,8,.3,6.05) if n<11 else None
    def two():
        y=GY-150;x0,x1=190,890;rr(c,x0,y-190,x1-x0,230,34);O(c,PALE,8)
        c.save();c.translate(800,y-22);c.rotate(-math.pi/2);c.translate(-0,-GY);a=person(c,0,GY,600,A,t,look=0,lookv=0,smile=.2,lids=1.2,blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33));c.restore()
        rr(c,x0-20,y+4,x1-x0+40,100,24);O(c,(1,1,1),8);[ln(c,[(z,y+104),(z,GY-4)],15) for z in(x0+20,x1-20)];[(rr(c,z,y-80,56,186,24),O(c,(1,1,1),8)) for z in(x0-46,x1-10)]
        b=5*math.sin(t*2);c.save();c.translate(330,y-58+b*.5);c.rotate(-.12);rr(c,-105,-52,210,104,26);O(c,ROSE,8);c.restore()   # the cushion on her face
        zz=t*30%36;ph(c,455,y-6,1.4,.7);rays(c,455,y-14,50,76,5,.5+.5*math.sin(t*20),DEEP,6,-2.8,-.3)
        for i in range(3): e=(t*.5+i/3)%1;txt(c,'z',300-e*70+i*6,y-150-e*220,44+40*e,INKL,math.sin(e*math.pi),'Uns Ital')
    def three():
        door_(c,770,230,620);w=ss(l+.1,l+.5,u);b2=ss(l+1.5,l+1.9,u);X=430
        m=mum(c,X,H_,t,look=.6,smile=-.05,brow=1.9,mouth_o=.5,blush=1,glowh=0,hl=(-.115,-.075),hr=(.15,.16),bl=-1,br=1)
        s=m['sh'];c.new_path();c.move_to(s[0]-16,s[1]-4);c.line_to(s[0]+16,s[1]-4);c.curve_to(s[0]+44,s[1]+40,s[0]+64,s[1]+200,s[0]+92,s[1]+300);c.line_to(s[0]-92,s[1]+300);c.curve_to(s[0]-64,s[1]+200,s[0]-44,s[1]+40,s[0]-16,s[1]-4);c.close_path();O(c,(1,1,1),8);ln(c,[(s[0],s[1]+10),(s[0],s[1]+296)],5);[(c.new_path(),c.arc(s[0]+20,s[1]+70+i*62,8,0,7),O(c,DEEP,4)) for i in range(4)];heart(c,s[0]-24,s[1]+60,20,DEEP)
        x,y=m['handl'];over_(c,m,H_,(-.115,-.075),-1);ph(c,x-6,y-8,-.1,.95);fist(c,(x,y));over_(c,m,H_,(.15,.16),1);x,y=m['hand'];c.new_path();c.arc(x+4,y+22,22,0,7);c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke();[ln(c,[(x+4+q*9,y+42),(x+4+q*18,y+92+5*math.sin(t*12+q))],10,DEEP) for q in(-1,1)]
        if b2>.02: [boot(c,X+f*44,GY-2-60*(1-b2),1.05,f) for f in(-1,1)];rays(c,X,GY-80,170,205,6,b2,DEEP,7,.0+3.4,3.9) if 0 else None;tag(c,150,GY-190,'size 11',E_(l+2.0,u),-.06,50,(1,1,1))
        say(c,300,690,['she’s alive!'],54,u,l+.35,1,60)
    seq(c,u,[k-.1,q-.05,l-.1],[zero,one,two,three])
def telly(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.9
    def tv(x,on=0,sad=1):
        ln(c,[(x-40,GY-452),(x-90,GY-540)],8);ln(c,[(x+40,GY-452),(x+90,GY-540)],8);rr(c,x-190,GY-450,380,280,28);O(c,(1,1,1),9);rr(c,x-160,GY-424,250,226,20);O(c,PALE,7);[(c.new_path(),c.arc(x+138,GY-380+i*56,15,0,7),O(c,ROSE,5)) for i in(0,1)];rr(c,x-210,GY-170,420,36,8);O(c,(1,1,1),8);[ln(c,[(x+z,GY-134),(x+z,GY-4)],14) for z in(-170,170)]
    def one():
        m=mum(c,300,H_,t,look=.65,smile=.25,brow=1.8,blush=1.2,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.17,.02),ss(k-.1,k+.3,u)),br=1);tv(740);thought(c,390,612,['come home','for a bit'],54,E_(.3,u)*(1-ss(k-.2,k+.05,u)),-1);say(c,420,730,['it’s broken.'],62,u,k+.2,1,-70)
    def two():
        tv(500);g=ss(q+.55,q+1.0,u);a=P_(c,880,H_,A,t,look=-.6,lookv=mix(.4,0,g),smile=.05,brow=1.8,blush=1,glowh=1,hl=mix((-.055,.33),(-.18,.0),g),hr=(.055,.33),bl=-1);x,y=a['handl']
        bz(c,(690,GY-300),(760,GY-60),(x+20,GY-80),(x,y+40),7);rr(c,x-26,y-20,52,60,12);O(c,(1,1,1),7);[ln(c,[(x+z,y-22),(x+z,y-52)],9) for z in(-12,12)];fist(c,(x,y+18))
        rays(c,x,y,76,108,8,g,DEEP,8,-3.1,0);m=mum(c,140,H_*.96,t,look=mix(.6,-.6,g),lookv=-.3*g,smile=.25,brow=1.6,blush=1.6*g,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        [ln(c,[(200+i*30,700-i*10),(212+i*30,676-i*10)],1,PAPER) for i in(0,)]
        if g>.5: txt(c,'♪',250,740+10*math.sin(t*5),70,DEEP,1,'DejaVu Sans')
    def three():
        e=ss(l,l+.6,u);m=mum(c,mix(120,240,e),H_,t,look=.65,smile=.62,brow=1.5,blush=1.4,glowh=0,hl=(.04,.16),hr=(.24,.12),bl=1,br=1);x=mix(120,240,e)+190;y=GY-.70*H_+82
        c.new_path();c.move_to(x-150,y-40);c.line_to(x+150,y-40);c.line_to(x+128,y+50);c.line_to(x-128,y+50);c.close_path();O(c,(1,1,1),9);[ (c.new_path(),[c.line_to(x-132+j*22,y-40-10-i*24+(7 if j%2 else -7)) for j in range(13)],c.set_line_width(20 if i<2 else 14),c.set_source_rgb(*(ROSE if i%2==0 else INKL)),c.stroke()) for i in range(3)];[(rr(c,x+z-22,y-26,44,20,8),O(c,(1,1,1),6)) for z in(-160,160)]
        for i in(-1,0,1): ln(c,[(x+i*70+12*math.sin(j*.9+t*4+i),y-130-j*16) for j in range(8)],7,SOFT)
        over_(c,m,H_,(.24,.12),1)
        a=P_(c,870,H_,A,t,look=-.7,lookv=.1,smile=.64,brow=1.7,blush=1.4,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.17,.05),0),bl=-1);x2=a['handl'];tag(c,700,680,'still warm',E_(l+.7,u),-.04,58)
        bz(c,(x2[0],x2[1]),(x2[0]-20,GY+30),(690,GY-30),(600,GY-10),6);rr(c,x2[0]-22,x2[1]-10,44,50,10);O(c,(1,1,1),6);[ln(c,[(x2[0]+z,x2[1]+42),(x2[0]+z,x2[1]+66)],8) for z in(-10,10)];fist(c,x2)
    seq(c,u,[q-.05,l-.1],[one,two,three])
def waving(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=520;q=k+1.35
    def pair(x,wv=1,f=1):
        z=.05*math.sin(t*9);dad(c,x,H_,t,look=.7*f,smile=.5,brow=1.3,blush=1,glowh=1,hr=(.055,.33),hl=mix((-.055,.33),(-.14+z,-.19),wv),bl=-1);mum(c,x+175,H_*.96,t,look=.7*f,smile=.5,brow=1.3,blush=1,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.14-z,-.19),wv),br=1)
    def one():
        house(c,190,.98);pair(290,ss(k-.2,k+.2,u));car(c,mix(810,1500,ss(k+.35,k+1.25,u)**1.4),.85,u*5*(u>k+.4));thought(c,560,660,['don’t go'],58,E_(.25,u)*(1-ss(k-.2,k,u)),-1)
        if u>k+.5: [ln(c,[(560+i*40,GY-120-i*40),(640+i*40,GY-120-i*40)],7,SOFT) for i in range(3)]
    def two():
        x=mix(-260,430,ss(q+.05,q+.85,u));st=ss(q+1.0,q+1.2,u);car(c,x,1.15,x*.02);ln(c,[(900,GY-4),(900,GY-520)],14);rr(c,800,GY-590,210,100,12);O(c,(1,1,1),8);ln(c,[(836,GY-540),(956,GY-540)],10);ln(c,[(926,GY-566),(960,GY-540),(926,GY-514)],10)
        def ct(): rr(c,-130,-120,260,230,70);O(c,(1,1,1),7);[(c.new_path(),c.move_to(q*30,-84),c.line_to(q*62,-70),c.line_to(q*92,40),c.line_to(q*62,50),c.line_to(q*44,-10),c.close_path(),O(c,ROSE,7)) for q in(-1,1)];c.new_path();c.move_to(-34,-88);c.line_to(34,-88);c.line_to(46,-20);c.line_to(66,92);c.line_to(-66,92);c.line_to(-46,-20);c.close_path();O(c,ROSE,7);c.new_path();c.move_to(-34,-88);c.line_to(0,-44);c.line_to(34,-88);c.close_path();O(c,(1,1,1),6);ln(c,[(0,-44),(0,90)],5);[(c.new_path(),c.arc(14,-30+i*34,5,0,7),c.set_source_rgb(*INKL),c.fill()) for i in range(3)]
        pop(c,470,760,E_(q+.95,u),ct);rays(c,470,770,170,215,10,ss(q+1.1,q+1.4,u),DEEP,8,-3.1,0)
    def three():
        moon(c,900,640,52);[star_(c,X,Y,11,t+X) for X,Y in((520,640),(700,720),(620,560))];house(c,190,.98);pair(290);x=mix(1400,840,ss(l+.05,l+1.0,u));car(c,x,.85,-x*.03,-1)
        g=ss(l+1.0,l+1.4,u);[heart(c,560+i*70,800-60*i-20*math.sin(t*2+i),(20+8*i)*g,DEEP) for i in range(3)];rr(c,330,GY+40,330,70,30) if 0 else None
        tag(c,330,690,'day two?',E_(l+1.3,u),-.05,52) if 0 else None
    seq(c,u,[q-.1,l-.1],[one,two,three])
def star_(c,x,y,r,t): r=r*(1+.3*math.sin(t*3));ln(c,[(x-r,y),(x+r,y)],5,SOFT);ln(c,[(x,y-r),(x,y+r)],5,SOFT)
def waitdad(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=620
    def one():
        z=.5+.5*math.sin(t*6);y=GY-110;f=dad(c,240,H_,t,look=.7,lookv=.5,smile=.4,brow=1.3,blush=1,glowh=1,lean=.10,hl=(.10,.16+.08*z),hr=(.16,.16+.08*z),bl=1,br=1)
        px=f['hand'][0]-6;hy=f['hand'][1]+8;rr(c,px-22,GY-190,44,170,10);O(c,ROSE,7);ln(c,[(px,GY-190),(px,hy)],10);ln(c,[(px-52,hy),(px+52,hy)],14);ln(c,[(px-50,GY-14),(px+50,GY-14)],14);[fist(c,f[n]) for n in('hand','handl')]
        for X in(560,820): c.new_path();c.arc(X,GY-108,100,0,7);c.set_source_rgb(*INKL);c.set_line_width(15);c.stroke();[ln(c,[(X,GY-108),(X+math.cos(i*.785)*92,GY-108+math.sin(i*.785)*92)],4,SOFT) for i in range(8)]
        ln(c,[(560,GY-108),(630,GY-270),(785,GY-270),(690,GY-108),(560,GY-108)],11,DEEP);ln(c,[(690,GY-108),(620,GY-296)],11,DEEP);ln(c,[(820,GY-108),(775,GY-320),(740,GY-330)],11,DEEP);rr(c,580,GY-314,84,22,10);O(c,INKL,3)
        bz(c,(px+20,GY-40),(420,GY+20),(440,GY-20),(478,GY-60),7);P_(c,945,H_,B,t,look=-.7,lookv=.2,smile=.6,brow=1.2,blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        e=(u*.45)%1;heart(c,mix(px+60,840,e),800-90*math.sin(e*3.14),34*math.sin(e*3.14)+2,DEEP)
    def two():
        g=ss(k+1.9,k+2.3,u);f=dad(c,540,H_,t,look=0,smile=mix(.3,.66,g),lids=1.2*g,brow=1,blush=.6+g,glowh=0,hl=(-.17,.12),hr=(.17,.12),bl=1,br=-1);wheel(c,540,GY-270,145,.1*math.sin(t*2));[ln(c,p,.0205*H_) for p in([(f['sh'][0]-4,f['sh'][1]+4),(420,GY-390),(430,GY-265)],[(f['sh'][0]+4,f['sh'][1]+4),(660,GY-390),(650,GY-265)])];fist(c,(430,GY-265));fist(c,(650,GY-265))
        [heart(c,540+q*(230+10*math.sin(t*3)),GY-560-20*q*math.sin(t*2),36*g,DEEP) for q in(-1,1)]
    def three():
        g=ss(l+.4,l+.8,u);w=ss(l+2.15,l+2.45,u);r=ss(m+1.0,m+1.6,u);a=P_(c,165,H_,A,t,look=.75,smile=mix(.3,.64,r),brow=1.3,blush=1.2,glowh=1,mouth_o=.6*(w>.3 and u<m+1.3),hl=(-.055,.33),hr=(.115,-.075),br=1);x,y=a['hand'];ph(c,x+4,y-10,.12,.95);fist(c,(x,y))
        o=g*(1-w);mum(c,mix(960,975,w),H_*.97,t,look=-.7,smile=mix(.4,.66,r),brow=1.4,blush=.7+r,glowh=r,hl=mix((-.055,.33),(-.12,.06),o),hr=(.055,.33),bl=-1)
        f=dad(c,620,H_,t,look=mix(-.6,.6,o),smile=mix(-.05,.66,r),brow=mix(1.5,2,w),blush=1.8*r+.3,glowh=r,hl=(-.055,.33),hr=mix((.10,-.07),(.25,.04),o),br=1);x,y=f['hand'];hset(c,x+mix(-4,22,o),y,mix(.1,.5,o),.9);fist(c,(x,y))
        rr(c,400,GY-196,130,194,8);O(c,(1,1,1),8);rr(c,417,GY-240,96,46,14);O(c,ROSE,7);c.new_path();c.arc(465,GY-218,11,0,7);O(c,(1,1,1),4);coil(c,(475,GY-225),(x+10,y+64),180,t)
        say(c,650,745,['I’ll get your mum'],46,u,l+.45,1-ss(l+2.0,l+2.2,u),-10);say(c,260,745,['wait.'],70,u,l+2.2,1-ss(m-.25,m-.05,u),-60,ROSE);say(c,310,745,['how are','your tyres?'],60,u,m+.05,1,-100,ROSE)
        if r>0: thread(c,a['heart'],f['heart'],70,r,t,n=r);heart(c,760,680+8*math.sin(t*3),44*r,DEEP)
    seq(c,u,[k-.1,l-.1],[one,two,three])
for _n in 'p_ring h_weather tyres swan boots telly waving waitdad'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
