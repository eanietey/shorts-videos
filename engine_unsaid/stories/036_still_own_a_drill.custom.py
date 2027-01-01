# film 036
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
def drill(c,x,y,s=1,f=1,spin=0,rot=0):   # x,y = where the hand holds it
    c.save();c.translate(x,y);c.scale(s*f,s);c.rotate(rot)
    c.new_path();c.move_to(-26,-30);c.line_to(26,-30);c.line_to(14,66);c.line_to(-38,66);c.close_path();O(c,(1,1,1),7);rr(c,-58,62,96,40,8);O(c,PALE,7)
    rr(c,-70,-104,150,78,20);O(c,ROSE,8);rr(c,80,-92,34,54,6);O(c,(1,1,1),7);ln(c,[(114,-65),(196,-65)],10);[ln(c,[(126+i*20+6*(spin and math.sin(spin*40)),-74),(136+i*20,-56)],5) for i in range(3)];[ln(c,[(-46+i*18,-86),(-46+i*18,-48)],5) for i in range(3)];c.restore()
def specs(c,o,look=0):
    x,y=o['head'];r=o['r'];[(c.new_path(),c.arc(x+look*.31*r+q*r*.36,y+r*.10,r*.27,0,7),c.c.set_source_rgb(*INKL),c.set_line_width(6),c.c.stroke()) for q in(-1,1)];ln(c,[(x+look*.31*r-.09*r,y+.10*r),(x+look*.31*r+.09*r,y+.10*r)],6)
def cloudlet(c,x,y,s,t=0):   # a rain cloud
    c.save();c.translate(x,y);c.scale(s,s);[ln(c,[(-24+i*24,26),(-32+i*24,50+5*math.sin(t*6+i))],8,DEEP) for i in range(3)];c.new_path();c.arc(-26,0,22,1.57,4.5);c.arc(0,-16,28,3.5,5.9);c.arc(30,0,20,4.9,7.85);c.close_path();O(c,PALE,8);c.restore()
def p_mum(c,u,t,at,d):
    floor(c,GY);H_=640;g=ss(1.25,1.6,u)
    c.save();c.translate(545,850);c.rotate(.015*math.sin(t*4));c.new_path();c.move_to(150,60);c.line_to(214,84);c.line_to(150,104);c.close_path();O(c,(1,1,1),8);rr(c,-172,-190,344,352,26);O(c,(1,1,1),9);c.save();rr(c,-172,-190,344,76,26);c.restore();O(c,ROSE,8);[ln(c,[(q,-212),(q,-168)],11) for q in(-96,0,96)]
    for i in range(12):
        X,Y=-120+(i%4)*80,-66+(i//4)*80;rr(c,X-34,Y-34,68,68,6);O(c,(1,1,1),4);e=ss(-.6+i*.10,-.4+i*.10,u)
        if e>0: cloudlet(c,X,Y-6,.52*e,t)
    c.restore()
    m=P_(c,905,H_,G(3),t,look=-.7,lookv=.05,smile=-.02,mouth_o=.55*(math.sin(t*13)>0)*(u<2.3),brow=1.3,tilt=-.06,hl=(-.12,.13+.02*math.sin(t*6)),hr=(.05,.33),bl=-1);specs(c,m,-.7);x,y=m['hand'];c.new_path();c.move_to(x-50,y+46);c.line_to(x+50,y+46);c.line_to(x+40,y+150);c.line_to(x-40,y+150);c.close_path();O(c,ROSE,7);[ln(c,[(x+q,y+46),(x,y)],6) for q in(-34,34)]
    a=P_(c,170,H_,A,t,look=.7,smile=mix(.3,-.25,g),mouth_o=.9*g,brow=mix(1.1,2.1,g),blush=mix(.5,1.3,g),glowh=1,lean=-.05*g,hl=(-.055,.33),hr=mix((.055,.33),(.075,-.045),g),br=1)
    if g>0: x,y=a['head'];rays(c,x,y,112,150,7,g,DEEP,8,-2.6,-.5)
def h_drill(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620
    def one():
        q=1.45;g=ss(q+.6,q+1.0,u);f=P_(c,215,H_,F,t,look=.6,smile=mix(-.15,.18,ss(q,q+.3,u)),brow=.3,blush=.9,glowh=1,hl=(-.055,.33),hr=(.15,.14),br=1);x,y=f['hand'];ph(c,x+10,y-30,.12,.85);fist(c,(x,y));cloudlet(c,215,690,1.0,t)
        a=P_(c,800,H_,A,t,look=mix(-.6,.1,g),smile=mix(.25,.66,g),brow=1.5,blush=.8,glowh=1,hl=(-.13,.12),hr=mix((.055,.33),(.205,.0),g),bl=-1,br=1);x,y=a['handl'];ph(c,x-8,y-30,-.12,.85);fist(c,(x,y))
        if g>.05: x,y=a['hand'];drill(c,x,y,.62*g,1,t);fist(c,(x,y));tag(c,958,1130,'yes!',E_(q+.95,u),.06,58)
        say(c,530,760,['do you still','own a drill?'],56,u,q-.25,1,-110)
    def two():
        g=ss(l+1.0,l+1.5,u);f=P_(c,540,H_,F,t,look=mix(.1,.7,g),smile=.2,brow=1.3,blush=1.4,glowh=0,hl=(-.17,.10),hr=(.17,.10),bl=-1,br=1)
        x,y=f['handl'];c.save();c.translate(x-90,y+10);c.rotate(-.05);rr(c,-150,-95,270,190,16);O(c,(1,1,1),9);txt(c,'got a',-15,-14,64,INKL,1,'Uns Sans');txt(c,'drill?',-15,56,64,INKL,1,'Uns Sans');c.restore();fist(c,(x,y))
        x,y=f['hand'];c.save();c.translate(x+110,y+10);c.rotate(.05+.03*math.sin(t*6)*g);rr(c,-115,-95,270,190,16);O(c,ROSE,9);txt(c,'got a',20,-14,64,INKL,1,'Uns Sans');txt(c,'minute?',20,56,64,INKL,1,'Uns Sans');c.restore();fist(c,(x,y))
        m=l+2.9
        for i in range(5):
            g=ss(m,m+.35,u) if i==3 else 0;X_=150+i*195
            def dt(i=i,g=g):
                if i==3 and g>.5: c.save();c.translate(0,82);washm(c,0,0,.36,t,1);c.restore()
                else: ring(c,0,0,56,ROSE if i!=3 else (1,1,1));txt(c,str(i+1),0,22,62,INKL,1,'Uns Sans')
            pop(c,X_,672,E_(l+.3+i*.16,u)*(1+.10*g),dt)
    seq(c,u,[l-.1],[one,two])
def washm(c,x,y,s,t,on=1):   # a washing machine; y = its bottom, 400 wide, 440 high
    c.save();c.translate(x+on*5*math.sin(t*41),y);c.scale(s,s);rr(c,-200,-440,400,432,24);O(c,(1,1,1),11);ln(c,[(-200,-356),(200,-356)],8);rr(c,-170,-420,130,42,8);O(c,PALE,6);ring(c,130,-398,22,ROSE,7);ring(c,62,-398,13,(1,1,1),6);[ln(c,[(q,-10),(q,0)],30) for q in(-150,150)]
    ring(c,0,-186,142,(1,1,1),11);ring(c,0,-186,108,PALE,8);z=t*7*on
    for i in range(4):
        an=z+i*1.571;X,Y=math.cos(an)*60,-186+math.sin(an)*60;c.save();c.translate(X,Y);c.rotate(an+1);rr(c,-36,-20,72,40,16);O(c,[ROSE,(1,1,1),DEEP,ROSE][i],6);c.restore()
    ln(c,[(-60,-236),(-30,-258)],8,(1,1,1));rr(c,126,-206,34,44,8);O(c,(1,1,1),6);c.restore()
def boiler(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-90,-250,180,240,20);O(c,(1,1,1),10);ring(c,0,-185,34,(1,1,1),7);ln(c,[(0,-185),(-20,-165)],7,DEEP);[ln(c,[(q,-10),(q,40)],13) for q in(-50,0,50)];[dot(c,-16+q*32,-110,7) for q in(0,1)];bz(c,(-26,-66),(-12,-84),(12,-84),(26,-66),7);ln(c,[(-90,-250),(90,-10)],0.1)
    for i in range(3): e=(t*.9+i/3)%1;c.new_path();c.arc(-60+i*60,-270-90*e,16+16*e,0,7);O(c,mix((1,1,1),PALE,e),4)
    c.restore()
def scar(c,x,y,s,t,sad=1):   # a small car with someone crying in it
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-190,0);c.line_to(-190,-66);c.curve_to(-190,-92,-150,-92,-120,-98);c.curve_to(-96,-214,-80,-220,0,-220);c.curve_to(76,-220,96,-204,124,-98);c.curve_to(176,-92,194,-78,194,-44);c.line_to(194,0);c.close_path();O(c,ROSE,10);rr(c,-88,-200,176,104,18);O(c,(1,1,1),8)
    c.save();c.rectangle(-84,-196,168,98);c.clip();ring(c,0,-134,46,(1,1,1),8);c.new_path();c.arc(0,-134,46,3.25,6.17);c.close_path();O(c,INKL,4);[dot(c,q*16,-130,6) for q in(-1,1)];bz(c,(-14,-102),(-6,-114),(6,-114),(14,-102),6);[ln(c,[(q*18,-118+((t*1.6+q*.25)%1)*30),(q*18,-106+((t*1.6+q*.25)%1)*30)],8,DEEP) for q in(-1,1)];c.restore();[(ring(c,q,0,42,INKL,4),ring(c,q,0,16,(1,1,1),4)) for q in(-108,112)];c.restore()
def anyway(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q1=k+1.2;q2=k+2.55
    def zero():
        rr(c,420,GY-420,560,416,10);O(c,ROSE,10);txt(c,'ANYWAY!',700,GY-180,108,INKL,1,'Uns Sans')
        z=.5+.5*math.sin(u*4);f=P_(c,250,H_,F,t,look=.3,smile=.25,brow=1.5,blush=1.2,glowh=0,hl=(-.055,.33),hr=(.17,.12),br=1);fist(c,f['hand']);[bz(c,(650+i*70,GY-430),(636+i*70,GY-470),(672+i*70,GY-480),(655+i*70,GY-520-10*z),8,SOFT) for i in range(3)]
    def one():
        f=P_(c,200,H_,F,t,look=.5,smile=-.2,mouth_o=.5*(math.sin(t*14)>0),brow=.3,blush=.9,glowh=0,hl=(-.055,.33),hr=(.135,-.10),br=1);x,y=f['hand'];ph(c,x+4,y-22,.15,.8)
        e=E_(k+.05,u);pop(c,520,GY-60,e*.95,lambda:boiler(c,0,0,1,t));e=E_(q1,u)
        pop(c,830,GY-44,.92*e,lambda:scar(c,0,0,1,t));
        if u>q1: [(c.save(),c.translate(X,GY-420),ln(c,[(0,-60),(0,0)],8),c.scale(.5+.5*abs(math.sin(t*5+i)),1),rr(c,-38,0,76,210,20),O(c,(1,1,1) if i else PALE,7),c.restore()) for i,X in enumerate((700,960))]
        g=ss(q2-.05,q2+.22,u)
        if g>0: c.save();c.translate(760*(1-g),0);rr(c,385,GY-560,650,556,18);O(c,ROSE,11);txt(c,'ANYWAY!',710,GY-250,126,INKL,1,'Uns Sans');c.restore()
        say(c,300,735,['how are you?'],60,u,q2+.55,1,-60)
    def two():
        b=7*math.sin(t*9);c.save();c.translate(0,0)
        ln(c,[(880,GY-280),(880,GY-430),(940,GY-430)],20);e=(t*.8)%1;ring(c,960+20*e,GY-440-50*e,14+14*e,(1,1,1),5);ring(c,352,GY-40,44,INKL,5);ring(c,352,GY-40,17,(1,1,1),5)
        c.new_path();c.move_to(330,GY-60);c.curve_to(350,GY-300,470,GY-350+b,560,GY-280);c.curve_to(620,GY-420-b,800,GY-440,850,GY-290);c.curve_to(960,GY-290,1000,GY-120,1010,GY-4);c.line_to(330,GY-4);c.close_path();O(c,ROSE,11);txt(c,'ANYWAY!',680,GY-120,112,INKL,1,'Uns Sans');c.restore()
        f=P_(c,180,H_,F,t,look=.7,smile=.45,brow=2,blush=1.5,glowh=0,lean=.10,hl=(.13,.17),hr=(.19,.16),bl=1,br=1);x,y=f['head'];[ln(c,[(x-98-i*22,y-30+i*34),(x-104-i*22,y-4+i*34)],9,DEEP) for i in range(2)]
    seq(c,u,[k-.1,l-.1],[zero,one,two])
def patiod(c,s=1):   # paving, a chair, a plant
    c.save();c.scale(s,s);[(c.new_path(),c.move_to(-150+i*75-j*18,20+j*34),c.line_to(-80+i*75-j*18,20+j*34),c.line_to(-98+i*75-j*18,50+j*34),c.line_to(-168+i*75-j*18,50+j*34),c.close_path(),O(c,(1,1,1) if (i+j)%2 else PALE,5)) for j in(0,1) for i in range(4)]
    ln(c,[(-90,-70),(-82,40)],9);ln(c,[(-84,-14),(-26,-14),(-22,40)],9);rr(c,54,-24,60,60,8);O(c,ROSE,6);[bz(c,(84,-24),(84+q*10,-60),(84+q*40,-70),(84+q*46,-90),8) for q in(-1,0,1)];[dot(c,84+q*46,-92,12,DEEP) for q in(-1,0,1)];c.restore()
def patio(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        f=P_(c,170,H_,F,t,look=.7,lookv=-.1,smile=.25,mouth_o=.5*(math.sin(t*14)>0)*(k<u<l-.4),brow=1.4,blush=.9,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.15,.10),ss(k-.3,k,u)),br=1);a=P_(c,930,H_,A,t,look=-.6,smile=mix(.45,.05,ss(k+2,k+2.4,u)),brow=mix(1.1,2,ss(k+2,k+2.4,u)),blush=.7,glowh=1)
        if u<k: [txt(c,'you?',430+i*120,760+(i%2)*150-8*math.sin(t*3+i),70,DEEP if i%2 else INKL,min(1,max(0,E_(.3+i*.2,u))),'Uns Sans') for i in range(3)]
        tx(c,520,650,'how’s work?',60,E_(k,u),(1,1,1),-.03);tx(c,560,790,'how’s your sister?',58,E_(k+.72,u),(1,1,1),.02)
        pop(c,555,1070,E_(k+1.7,u),lambda:(rr(c,-225,-165,450,370,40),O(c,ROSE,9),txt(c,'how’s the patio?',0,-98,54,INKL,1,'Uns Sans'),c.translate(18,80),patiod(c,1.05)))
    def two():
        f=P_(c,300,H_+20,F,t,look=.75,smile=.15,brow=2.1,blush=1.4,glowh=1,lean=.07);a=P_(c,800,H_+20,A,t,look=-.6,smile=.3,brow=1.3,blush=.8,glowh=1)
        g=E_(l+.45,u)
        def b(): dash(c);rr(c,-180,-70,360,140,56);c.c.set_source_rgb(*DEEP);c.set_line_width(8);c.c.stroke();dash(c,0);txt(c,'and you?',0,24,74,DEEP,1,'Uns Sans')
        pop(c,700,640,g*(1+.03*math.sin(t*6)),b);0
    seq(c,u,[l-.1],[one,two])
def cats(c,x,y,s,t):   # a sitting cat, seen from the front
    c.save();c.translate(x,y);c.scale(s,s);bz(c,(60,-20),(130,-10),(140,-70),(110+14*math.sin(t*3),-110),20);c.new_path();c.move_to(-64,0);c.curve_to(-80,-110,-40,-150,0,-150);c.curve_to(40,-150,80,-110,64,0);c.close_path();O(c,PALE,9);[(c.new_path(),c.move_to(q*62,-206),c.line_to(q*60,-272),c.line_to(q*14,-240),c.close_path(),O(c,PALE,8)) for q in(-1,1)];ring(c,0,-186,66,PALE,9);[dot(c,q*24,-194,8) for q in(-1,1)];c.new_path();c.move_to(-9,-174);c.line_to(9,-174);c.line_to(0,-163);c.close_path();O(c,DEEP,3);bz(c,(-16,-152),(-8,-146),(-2,-148),(0,-160),5);bz(c,(16,-152),(8,-146),(2,-148),(0,-160),5);[ln(c,[(q*40,-172+j*10),(q*84,-180+j*18)],4) for q in(-1,1) for j in(0,1)];[ln(c,[(q*18,-40),(q*18,-2)],7) for q in(-1,1)];c.restore()
def badge(c,o,s=1): x,y=o['sh'];ln(c,[(x-20,y),(x+6,y+86*s),(x+28,y)],6,DEEP);rr(c,x-24,y+84*s,62*s,76*s,8);O(c,(1,1,1),6);ring(c,x+7,y+108*s,11,PALE,4);ln(c,[(x-8,y+138*s),(x+22,y+138*s)],5)
def askfriend(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        TY=GY-250;tabl(c,350,730,TY);w=math.sin(t*3);f=P_(c,205,H_,F,t,look=mix(.3,.75,ss(k,k+.3,u)),smile=.05,mouth_o=.5*(math.sin(t*14)>0)*(k<u<l-.5),lids=.55,brow=1.0,blush=1.1,glowh=1,hl=(-.055,.33),hr=(.17,.11+.01*w),br=1);badge(c,f);a=P_(c,880,H_,A,t,look=-.65,smile=.05,brow=mix(1.1,1.6,ss(k+1.5,k+2,u)),blush=.6,glowh=1,hl=(-.16,.10),hr=(.055,.33),bl=-1)
        cup(c,440,TY-2,62,(1,1,1),1,t);cup(c,640,TY-2,62,ROSE,1,t);x,y=f['head'];[bz(c,(x-34+q*40+14,y+34),(x-26+q*40+14,y+42),(x-14+q*40+14,y+42),(x-6+q*40+14,y+34),5,SOFT) for q in(0,1)] if 0 else None
        say(c,420,745,['my friend','can’t sleep.'],58,u,k-.05,1,-110)
        if u<k-.1: say(c,420,735,['asking for a','friend…'],56,u,.5,1-ss(k-.35,k-.1,u),-110)
    def two():
        c.save();c.translate(0,0);e=E_(l-.05,u,.3);rr(c,290,560,500,826,60);O(c,(1,1,1),10);tag(c,540,610,'“my friend”',e,-.03,64)
        f=P_(c,520,H_*1.02,F,t,look=.15,smile=.1,lids=.55,brow=1.5+.4*math.sin(t*3),blush=1.1,glowh=0,hl=(-.055,.33),hr=(.055,.33));badge(c,f,1.15);specs(c,f,.15);x,y=f['head'];r=f['r'];x+=r*.05
        c.new_path();c.move_to(x,y+r*.42);c.curve_to(x+r*.25,y+r*.26,x+r*.5,y+r*.36,x+r*.74,y+r*.50);c.curve_to(x+r*.45,y+r*.72,x+r*.15,y+r*.66,x,y+r*.52);c.curve_to(x-r*.15,y+r*.66,x-r*.45,y+r*.72,x-r*.74,y+r*.50);c.curve_to(x-r*.5,y+r*.36,x-r*.25,y+r*.26,x,y+r*.42);c.close_path();c.restore();O(c,INKL,4)
        q=l+1.3;pop(c,690,GY-4,.82*E_(q,u),lambda:cats(c,0,0,1,t));sh=ss(l+.4,l+.7,u)*(1-ss(q-.2,q,u));x,y=f['sh'];rays(c,x+8,y+125,64,96,8,sh,DEEP,8,0,5.5)
        a=P_(c,150,H_*.95,A,t,look=.75,smile=.3,brow=2,blush=.7,glowh=0,hl=(-.055,.33),hr=mix((.055,.33),(.06,-.02),ss(l+.3,l+.7,u)),br=1);r_=P_(c,935,H_*.95,F,t,look=-.6,smile=.35,brow=1.9,blush=1.6,glowh=0);badge(c,r_)
    seq(c,u,[l-.1],[one,two])
def washer(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        f=P_(c,190,H_,F,t,look=.5,smile=.2,brow=1.2,blush=1,glowh=1,hl=(-.055,.33),hr=(.135,-.10),br=1);x,y=f['hand'];ph(c,x+4,y-22,.15,.8);a=P_(c,850,H_,A,t,look=-.5,smile=.3,brow=1.2,blush=.8,glowh=1,hl=(-.135,-.10),hr=(.055,.33),bl=-1);x,y=a['handl'];ph(c,x-4,y-22,-.15,.8)
        for i in range(3):
            q=k+.25+i*.62;tx(c,(430,430,480)[i],690+i*170,'bye!' if i<2 else 'okay, bye!',62-(i==2)*6,E_(q,u),ROSE,-.04);tx(c,655,765+i*170+(i==2)*45,'bye!' if i<2 else 'bye. bye.',62-(i==2)*6,E_(q+.25,u),(1,1,1),.04)
        if u<k-.1:
            g=1-ss(k-.3,k-.1,u);group(c,g,lambda:(ring(c,540,880,92,ROSE,10),c.save(),c.translate(540,880),c.rotate(2.35+.06*math.sin(t*12)),bz(c,(-46,18),(-40,-34),(40,-34),(46,18),24),c.restore()))
    def two():
        ln(c,[(470,560),(470,GY-4)],6,SOFT);a=P_(c,235,H_,A,t,look=.45,lookv=-.2,smile=.15,brow=1.5,blush=.9,glowh=1,hl=(-.055,.33),hr=(.135,-.10),br=1);x,y=a['hand'];ph(c,x+4,y-22,.15,.8)
        washm(c,905,GY-4,.72,t,1);f=P_(c,590,H_,F,t,sit=1,drop=.12,look=-.25,lookv=-.1,smile=.12,brow=.9,blush=1.1,glowh=1,lids=.3,hl=(-.135,-.10),hr=(.12,.15),bl=-1,br=1);x,y=f['handl'];ph(c,x-4,y-22,-.15,.8)
        for i in range(3):
            z=((t*.9+i/3)%1);group(c,min(1,4*z,4*(1-z)),lambda z=z:txt(c,'wum',mix(880,300,z),GY-430-250*math.sin(math.pi*min(1,z*.9+.05)),66,DEEP if i%2 else INKL,1,'Uns Sans'))
    seq(c,u,[l-.1],[one,two])
def glove(c,p): ring(c,p[0],p[1],24,ROSE,6);ln(c,[(p[0]-16,p[1]-16),(p[0]+16,p[1]-16)],7)
def fencep(c,x0,n,col,w,y=GY-4):
    [ (c.new_path(),c.move_to(x0+i*92,y),c.line_to(x0+i*92,y-240),c.line_to(x0+32+i*92,y-284),c.line_to(x0+64+i*92,y-240),c.line_to(x0+64+i*92,y),c.c.set_source_rgb(*col),c.set_line_width(w),c.c.stroke()) for i in range(n)];[(c.new_path(),c.move_to(x0-20,y-q),c.line_to(x0+n*92-10,y-q),c.c.set_source_rgb(*col),c.set_line_width(w),c.c.stroke()) for q in(70,180)]
def toolb(c,x,y): rr(c,x-90,y-84,180,84,10);O(c,ROSE,8);c.new_path();c.move_to(x-40,y-84);c.line_to(x-40,y-122);c.line_to(x+40,y-122);c.line_to(x+40,y-84);c.c.set_source_rgb(*INKL);c.set_line_width(9);c.c.stroke();rr(c,x-16,y-62,32,24,5);O(c,(1,1,1),5)
def fence(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        g=ss(k-.15,k+.35,u);rr(c,560,GY-730,390,726,8);O(c,(1,1,1),11);kn=.02*math.sin(t*26)*(u<k-.2)
        if g>.02: f=P_(c,750,H_,F,t,look=-.65,smile=.5,brow=1.7,blush=1.2,glowh=1,hl=mix((-.055,.33),(-.17,-.10+.02*math.sin(t*7)),ss(k+.7,k+1,u)),hr=(.09,.10),bl=-1,br=1);glove(c,f['handl']);x,y=f['hand'];c.save();c.translate(x+4,y);c.rotate(.12);rr(c,-28,-250,56,420,6);O(c,(1,1,1),7);ln(c,[(0,-220),(0,130)],4,SOFT);c.restore();glove(c,(x,y));toolb(c,660,GY-4)
        w=1-.86*g;c.save();c.translate(950,0);c.new_path();c.move_to(0,GY-724);c.line_to(-384*w,GY-724-30*g);c.line_to(-384*w,GY-6+30*g);c.line_to(0,GY-6);c.close_path();O(c,ROSE,10);dot(c,-384*w+46*w+4,GY-350,13);c.restore()
        a=P_(c,200,H_,A,t,look=.7,smile=mix(.3,.1,ss(k+1.6,k+2,u)),brow=mix(1.1,2.1,ss(k+1.6,k+2,u)),blush=.8,glowh=1)
        if u<k-.2: tag(c,470,760,'knock',E_(.35,u),-.10,58,(1,1,1));tag(c,440,900,'knock',E_(.65,u),.06,58,(1,1,1))
        say(c,420,725,['I’ve come about','the fence.'],56,u,k+1.9,1,170)
    def two():
        g=ss(l+.1,l+.5,u);dash(c);fencep(c,235,7,SOFT,6);dash(c,0);rr(c,500,GY-70,80,66,8);O(c,ROSE,7);[bz(c,(540,GY-70),(540,GY-110),(540+q*26,GY-120),(540+q*34,GY-140),8) for q in(-1,0,1)];[dot(c,540+q*34,GY-144,13,DEEP) for q in(-1,0,1)]
        f=P_(c,860,H_,F,t,look=mix(-.3,-.75,g),lookv=.25*g,smile=mix(.4,-.02,g),brow=1.9,blush=1.6,glowh=1,hl=(-.13,.16),hr=(.055,.33),bl=-1);x,y=f['handl'];c.save();c.translate(x,y);c.rotate(-.35);ln(c,[(0,40),(0,-86)],14);rr(c,-46,-122,92,42,8);O(c,ROSE,7);c.restore();glove(c,(x,y));glove(c,f['hand'])
        a=P_(c,195,H_,A,t,look=mix(.3,.75,ss(l+.8,l+1.1,u)),smile=.1,brow=2,blush=.9,glowh=1);tag(c,540,760,'no fence',E_(l+.35,u),-.04,84,(1,1,1))
    seq(c,u,[l-.1],[one,two])
def note(c,x,y,rot,s='?',col=(1,1,1)): c.save();c.translate(x,y);c.rotate(rot);rr(c,-46,-46,92,92,8);O(c,col,6);txt(c,s,0,24,68,DEEP,1,'Uns Sans');c.restore()
def bringdrill(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);n=at(4);H_=600
    def one():
        g1=ss(1.6,2.1,u);g2=ss(3.0,3.9,u);tag(c,540,615,'how awkward is asking?',E_(.3,u),0,60,(1,1,1))
        for X,g,h,s in((420,g1,120,'guessed'),(660,g2,470,'felt')): rr(c,X-70,GY-90-h*g-6,140,h*g+6,12);O(c,ROSE,9);txt(c,s,X,GY-36,54,INKL,1,'Uns Sans')
        a=P_(c,170,H_,A,t,look=.6,smile=mix(.3,-.05,g2),brow=mix(1.1,2,g2),blush=.5,glowh=1);f=P_(c,915,H_,F,t,look=-.5,lookv=.3,smile=-.1,brow=1.4,blush=1.6,glowh=1,hl=(-.03,.12),hr=(.03,.12),bl=-1,br=1)
    def two():
        q=k+1.5;z=ss(q+.9,q+1.5,u);c.save();c.translate(700,830);c.rotate(.10);rr(c,-230,-14,460,30,6);O(c,(1,1,1),8);[ln(c,[(w,16),(w,70),(w-36*(1 if w>0 else -1),16)],9) for w in(-150,150)];c.translate(mix(-60,110,z),-14);cup(c,0,0,76,ROSE,0,t);c.restore();rr(c,505,690,44,96,4);O(c,PALE,6)
        b=P_(c,270,H_+20,B,t,look=.65,lookv=-.2,smile=mix(.64,.05,z),brow=mix(1.3,2,z),blush=.8,glowh=1,hl=(-.15,.13),hr=(.055,.33),bl=-1);x,y=b['handl'];drill(c,x,y,.6,-1,0);fist(c,(x,y));tag(c,700,1110,'a shelf',E_(q,u),-.04,66)
    def three():
        w=math.sin(t*5);a=P_(c,540,H_,A,t,look=.5*w,lookv=-.4,smile=.3,brow=1.8,blush=1,glowh=1,hl=(-.055,.33),hr=(.16,-.14+.02*w),br=1);x,y=a['hand'];ln(c,[(x-20,y+60),(x+66,y-150)],12);c.save();c.translate(x+80,y-190);c.rotate(.4);c.new_path();c.move_to(-70,0);c.curve_to(-60,120,-10,170,20,180);c.curve_to(50,130,70,70,70,0);c.close_path();c.c.set_source_rgba(.95,.95,.96,.9);c.c.fill_preserve();c.c.set_source_rgb(*SOFT);c.set_line_width(5);c.c.stroke();c.scale(1,.3);ring(c,0,0,72,(1,1,1),12);c.restore();fist(c,(x,y));note(c,x+62,y-110,.2,'?',ROSE)
        for i in range(7): z=(t*.42+i*.381)%1;X=(120,250,360,900,1000,190,960)[i];note(c,X+24*math.sin(t*2+i),560+z*780,.3*math.sin(t*2+i*2))
    def four():
        q=m+1.15;g=ss(q+.6,q+1.0,u);a=P_(c,220,H_+20,A,t,look=.6,smile=.4,brow=1.3,blush=1,glowh=1,hl=(-.055,.33),hr=(.14,.13),br=1);x,y=a['hand'];ph(c,x+10,y-30,.12,.85);fist(c,(x,y));f=P_(c,860,H_+20,F,t,look=-.5,lookv=.1*(1-g),smile=mix(-.15,.6,g),brow=mix(.4,1.7,g),blush=mix(.8,1.5,g),glowh=1,hl=(-.14,.13),hr=(.055,.33),bl=-1);x,y=f['handl'];ph(c,x-10,y-30,-.12,.85);fist(c,(x,y))
        say(c,470,760,['I’m free','on Thursday.'],64,u,q-.1,1,-120,ROSE);group(c,1-g,lambda:cloudlet(c,870,690,1,t));thread(c,a['heart'],f['heart'],90,g,t,n=g)
    def five():
        a=P_(c,330,H_+20,A,t,look=.6,smile=.66,brow=1.5,blush=1.3,glowh=1,hl=(-.21,.03),hr=(.15,.12),bl=-1,br=1);x,y=a['handl'];drill(c,x,y,.66,-1,0);fist(c,(x,y));x,y=a['hand'];rr(c,x-66,y-62,156,64,8);O(c,ROSE,7);[dot(c,x-30+i*42,y-70,15,DEEP) for i in range(3)];ln(c,[(x-76,y+4),(x+100,y+4)],9);fist(c,(x,y+8));f=P_(c,800,H_+20,F,t,look=-.6,smile=.68,brow=1.7,blush=1.6,glowh=1,hl=(-.17,-.12+.02*math.sin(t*9)),hr=(.17,-.12-.02*math.sin(t*9)),bl=-1,br=1);e=E_(n+.25,u);heart(c,565,760,80*e,ROSE) if e>.05 else None
    seq(c,u,[k-.1,l-.1,m-.1,n-.35],[one,two,three,four,five])

for _n in 'p_mum h_drill anyway patio askfriend washer fence bringdrill'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
