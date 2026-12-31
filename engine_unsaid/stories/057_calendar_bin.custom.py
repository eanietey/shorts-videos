# film 057: the old calendar, the shed, the rice and the new boyfriend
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
MON=['Jan','Feb','March','April','May','June','July','Aug','Sept','Oct','Nov','Dec']
def cal(c,x,y,s,rot=0,m='March',bag=1,ring=0,face=0,t=0):   # a wall calendar, x,y = its middle
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-150,-190,300,380,14);O(c,(1,1,1),8);c.new_path();c.rectangle(-146,-186,292,92);O(c,ROSE,6);txt(c,m,0,-120,62,INKL,1,'Uns Sans')
    for i in range(6): X=-115+i*46;ln(c,[(X,-206),(X,-174)],9)
    if not face:
        for r in range(4):
            for q in range(5): rr(c,-126+q*52,-76+r*62,42,48,6);O(c,PALE if (r*5+q)%7 else ROSE,3)
    else:
        bk=.12 if (t*.9)%3<.12 else 1
        for q in(-1,1): c.save();c.translate(q*48,0);c.scale(1,bk*1.5);c.new_path();c.arc(0,0,13,0,7);c.restore();c.set_source_rgb(*INKL);c.fill();c.save();c.translate(q*86,44);c.scale(1,.6);c.new_path();c.arc(0,0,22,0,7);c.restore();c.set_source_rgb(*ROSE);c.fill()
        bz(c,(-34,44),(-16,74),(16,74),(34,44),9)
    if ring: c.new_path();c.arc(60,74,52,0,7);c.set_source_rgb(*DEEP);c.set_line_width(1+13*max(0,ring-.3));c.stroke()
    if bag: c.new_path();c.arc(56,70,58,0,7);O(c,ROSE,4);teabag(c,56,70,1,.25)
    c.restore()
def teabag(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);bz(c,(0,-40),(20,-90),(70,-70),(84,-26),5);rr(c,66,-28,40,34,4);O(c,(1,1,1),5);c.new_path();c.move_to(-34,-24);c.line_to(-18,-42);c.line_to(18,-42);c.line_to(34,-24);c.line_to(34,42);c.line_to(-34,42);c.close_path();O(c,DEEP,6);[(c.new_path(),c.arc(-14+i*14,14+(i%2)*10,3.5,0,7),c.set_source_rgb(*INKL),c.fill()) for i in range(3)];c.restore()
def binn(c,x,lid=1):   # a pedal bin, its lid up
    ln(c,[(x+104,GY-300),(x+150,GY-300-150*lid)],10);c.save();c.translate(x+112,GY-306);c.rotate(1.25*lid);rr(c,-236,-24,240,34,16);O(c,(1,1,1),8);c.restore()
    c.new_path();c.move_to(x-112,GY-296);c.line_to(x+112,GY-296);c.line_to(x+92,GY-6);c.line_to(x-92,GY-6);c.close_path();O(c,PALE,9);rr(c,x-122,GY-312,244,30,10);O(c,(1,1,1),8);rr(c,x-150,GY-34,56,22,8);O(c,INKL,3)
def dad(c,x,h,t,**k):
    b=P_(c,x,h,G(2),t,**k);X,Y=b['head'];r=b['r'];lk=k.get('look',0)*.32*r
    for q in(-1,1): c.new_path();c.move_to(X+lk,Y+r*.30);c.curve_to(X+lk+q*r*.16,Y+r*.18,X+lk+q*r*.42,Y+r*.26,X+lk+q*r*.50,Y+r*.44);c.curve_to(X+lk+q*r*.30,Y+r*.46,X+lk+q*r*.12,Y+r*.46,X+lk,Y+r*.34);c.close_path();c.set_source_rgb(*INKL);c.fill()
    return b
def h_bin(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;hug=ss(k+1.5,k+2.0,u)
    up=ss(-.5,1.5,u);z=ss(k-.25,k+.25,u)*(1-ss(k+1.35,k+1.75,u));bx=700
    lk=mix(.75,.1,hug)
    X=mix(345,360,ss(l-.2,l+.4,u))
    cy=mix(GY-330,GY-560,up);cx=mix(668,590,up)
    if u<k+1.45:
        def back_():
            cal(c,cx,cy,.80,mix(.22,-.08,up)+.03*math.sin(t*9)*(1-up),bag=1);binn(c,bx)
        c.save();c.new_path();c.rectangle(-300,300,1700,1200);c.clip();back_();c.restore()
        a=P_(c,X,H_,A,t,look=.75,lookv=mix(.5,-.1,up),smile=mix(-.05,.35,up),brow=mix(.4,1,up),blush=.6,glowh=1,hl=(-.055,.33),hr=to(X,H_,(cx-mix(118,104,up),cy+mix(-110,70,up))),br=1);fist(c,a['hand'])
        for i in range(4): e=(t*.8+i/4)%1;up<1 and heart(c,0,0,0.1,DEEP)
        if u<k: [bz(c,(bx-60+i*60+8*math.sin(t*4+i),GY-350-i%2*20),(bx-80+i*60,GY-390),(bx-40+i*60,GY-410),(bx-60+i*60,GY-450-20*math.sin(t*3+i)),6,SOFT) for i in(1,2)]
    else:
        binn(c,840,1-ss(k+1.6,k+1.9,u));w=.03*math.sin(t*2.2)
        a=P_(c,X,H_,A,t,look=mix(.15,.5,ss(l,l+.4,u)),lookv=.1,smile=.35,brow=1.1,blush=1,glowh=0,tilt=.10+w,hl=(-.05,.33),hr=(.055,.33))
        s=a['sh'];[ln(c,bpts((s[0]+q*8,s[1]+6),(X+8+q*112,GY-300),.165*H_,-q,.4),.0205*H_) for q in(-1,1)];cal(c,X+8,GY-316,.68,.05+w,bag=1)
        for q in(-1,1): z=(X+8-q*30,GY-300-q*22);bz(c,(X+8+q*108,GY-300),(X+8+q*80,GY-276-q*10),(X+8+q*20,GY-280-q*20),z,.0205*H_);fist(c,z)
        heart(c,X+120,GY-600+8*math.sin(t*3),24,DEEP)
        if u>l:
            for i in range(4):
                e=E_(l+.35+i*.42,u);pop(c,600+i*118,716,e*(1+.05*math.sin(t*4+i)),lambda i=i:(c.new_path(),c.arc(0,0,48,0,7),O(c,ROSE if i<3 else DEEP,7),txt(c,str(i+1),0,20,56,INKL,1,'Uns Sans')))
            q=l+3.3;e=E_(q,u)
            def wine():
                c.new_path();c.move_to(-52,-130);c.line_to(52,-130);c.curve_to(56,-40,30,-10,0,-10);c.curve_to(-30,-10,-56,-40,-52,-130);c.close_path();O(c,(1,1,1),7);c.new_path();c.move_to(-53,-90);c.line_to(53,-90);c.curve_to(48,-34,26,-14,0,-14);c.curve_to(-26,-14,-48,-34,-53,-90);c.close_path();O(c,DEEP,4);ln(c,[(0,-10),(0,90)],8);ln(c,[(-42,92),(42,92)],9)
            pop(c,620,960,e*1.15,wine);x=ss(q+.35,q+.6,u);x>0 and ln(c,[(530,1070),(mix(530,706,x),mix(1070,826,x))],14,DEEP)
def cracker_(c,x,y,s,butter=0):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-120,-22,240,30,8);O(c,(1,1,1),7);[(c.new_path(),c.arc(-84+i*42,-6,5,0,7),c.set_source_rgb(*INKL),c.fill()) for i in range(5)]
    if butter>0: w=220*butter;c.new_path();c.move_to(-110,-24);c.curve_to(-100,-52,-90+w*.3,-40,-110+w*.5,-48);c.curve_to(-110+w*.7,-58,-114+w,-40,-110+w,-24);c.close_path();O(c,ROSE,6)
    c.restore()
def disc(c,x,y,r,e,f,rot=0,col=(1,1,1)): pop(c,x,y,e,lambda:(c.new_path(),c.arc(0,0,r,0,7),O(c,col,8),f()),rot)
def headd(c,x,y,r,fringe=1):   # a face with an unlucky fringe
    c.new_path();c.arc(x,y,r,0,7);O(c,(1,1,1),8);c.save();c.new_path();c.arc(x,y,r-1,0,7);c.clip();c.new_path();c.move_to(x-r*1.1,y-r*.1);pts=((-.8,-.62),(-.55,-.2),(-.3,-.66),(0,-.36),(.25,-.75),(.5,-.1),(.75,-.6),(1.1,-.3));[c.line_to(x+a*r,y+b*r) for a,b in pts];c.line_to(x+r*1.1,y-r*1.2);c.line_to(x-r*1.1,y-r*1.2);c.close_path();O(c,INKL,3);c.restore()
    for q in(-1,1): c.new_path();c.arc(x+q*r*.32,y+r*.12,r*.08,0,7);c.set_source_rgb(*INKL);c.fill();ln(c,[(x+q*r*.8,y-r*.72),(x+q*r*1.3,y-r*1.0)],9);ln(c,[(x+q*r*.9,y-r*.4),(x+q*r*1.35,y-r*.42)],9)
    bz(c,(x-r*.32,y+r*.58),(x-r*.1,y+r*.40),(x+r*.1,y+r*.40),(x+r*.32,y+r*.58),8)
def tap(c,x,y,s,t):   # a pipe that burst
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-110,-18,90,36,6);O(c,PALE,7);rr(c,20,-18,90,36,6);O(c,PALE,7)
    for i in range(7): an=-2.7+i*.36;q=30+22*math.sin(t*9+i*2);ln(c,[(math.cos(an)*24,math.sin(an)*24),(math.cos(an)*(62+q),math.sin(an)*(62+q))],8,DEEP)
    c.new_path();c.move_to(-110,70);[c.line_to(-110+i*10,70+9*math.sin(i*.9+t*5)) for i in range(23)];c.line_to(110,96);c.line_to(-110,96);c.close_path();O(c,ROSE,6);c.restore()
def cracker(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600
    b=ss(l+.2,l+2.7,u);z=math.sin(t*6)*(u<l+2.7)
    tabl(c,470,960,GY-230);cracker_(c,690,GY-240,1.05,max(.02,b) if u>l else 0)
    kx=mix(600,790,b)+26*z if u>l else 600+14*math.sin(t*2);ky=GY-300
    X=320;a=P_(c,X,H_,B,t,look=mix(.5,.6,0),lookv=mix(-.5,.45,ss(l,l+.4,u)),smile=.1 if u<l+2.6 else .5,brow=mix(.3,1.1,ss(.4,.9,u)),blush=.7,glowh=1,hl=(-.055,.33),hr=to(X,H_,(X+192,ky+14)),br=1)
    hx,hy=a['hand'];ln(c,[(hx-6,hy),(hx+30,hy)],20,DEEP);c.new_path();c.move_to(hx+30,hy-13);c.line_to(kx-10,hy-13);c.curve_to(kx+30,hy-10,kx+30,hy+18,kx,hy+20);c.line_to(hx+30,hy+10);c.close_path();O(c,(1,1,1),6);fist(c,(hx,hy))
    if u<k+.1:   # everything at once, knocking
        for i in range(3): e=E_(.9+i*.15,u)*(1-ss(k-.2,k+.1,u));pop(c,560+i*150,800-30*math.sin(t*4+i),e,lambda:txt(c,'!',0,30,120,DEEP,1,'Uns Sans'))
    o=1-ss(l-.15,l+.2,u)
    f1=lambda:(rr(c,-58,-50,116,112,10),O(c,ROSE,6),rr(c,-14,-72,28,34,6),O(c,(1,1,1),5),c.new_path(),c.arc(0,-8,20,0,7),O(c,(1,1,1),5),ln(c,[(-34,34),(34,34)],8))
    disc(c,540,760,112,E_(k+.05,u)*o,f1,-.05);disc(c,800,700,118,E_(k+.75,u)*o,lambda:tap(c,0,0,.78,t),.04);disc(c,900,960,112,E_(k+1.4,u)*o,lambda:headd(c,0,14,62),0)
    if u>l:
        for i in range(12):
            q=l+.15+i*.2;e=E_(q,u,.28);an=-2.95+i*.2627*1.0;x,y=700+math.cos(an)*290,930+math.sin(an)*290;s=ss(l+2.5,l+2.9,u)
            x,y=mix(x,690,s),mix(y,GY-260,s);pop(c,x,y,e*(1-s)*1.0,lambda i=i:(rr(c,-54,-40,108,80,10),O(c,ROSE if i%2 else (1,1,1),6),txt(c,MON[i][:3],0,17,44,INKL,1,'Uns Sans')),.05*math.sin(i*2+t*2))
        g=ss(l+2.8,l+3.1,u);rays(c,690,GY-290,60,100,7,g,DEEP,8)
def shed(c,x,s,t,done=1,lean=.05):
    c.save();c.translate(x,GY);c.scale(s,s);c.transform(_RC.Matrix(1,0,-lean,1,0,0));c.new_path();c.rectangle(-170,-360,340,358);O(c,PALE,9);[ln(c,[(q,-352),(q,-8)],5,SOFT) for q in range(-120,170,48)]
    rr(c,-60,-250,130,248,4);O(c,ROSE,8);c.new_path();c.arc(48,-128,8,0,7);O(c,INKL,3);rr(c,92,-270,56,66,4);O(c,(1,1,1),6)
    c.save();c.translate(0,-360);c.rotate(-.07);c.new_path();c.move_to(-222,14);c.line_to(-20,-138);c.line_to(214,10);c.close_path();O(c,DEEP,9);c.restore();c.restore()
def squares(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600
    def one():
        x0,y0,w,h=110,580,860,GY-70-580+20;c.new_path();rr(c,x0,y0,w,h,20);O(c,(1,1,1),10);[ln(c,[(x0+90+i*113,y0-26),(x0+90+i*113,y0+22)],13) for i in range(7)]
        ss_=[(0,'Dentist','9:15',k),(4,'Dad','shed',k+1.45),(8,'Dentist','again',k+2.3)]
        cw,ch=(w-80)/3,(h-90)/3
        for i in range(9):
            X=x0+40+(i%3)*cw;Y=y0+62+(i//3)*ch;on=0;tt=None
            for j,a,b_,q in ss_:
                if j==i: on=ss(q-.05,q+.2,u);tt=(a,b_)
            rr(c,X+8,Y+8,cw-16,ch-16,12);O(c,mix((1,1,1),ROSE,on) if on<1 else ROSE,6);txt(c,str(i+4),X+30,Y+52,34,INKL,1,'Uns Sans','l')
            if tt:
                e=1+.12*on*(1-ss(0,.4,u-[q for j,a,b_,q in ss_ if j==i][0]-.2));mz=ss(.3,.7,u)*.0
                c.save();c.translate(X+cw/2,Y+ch*.60);c.scale(e,e);txt(c,tt[0],0,0,54,INKL,.25+.75*on,'Uns Ital');txt(c,tt[1],0,52,50,DEEP if on>.5 else INKL,.25+.75*on,'Uns Ital');c.restore()
        if u<k: q=u/k;mx,my=250+540*q,820+90*math.sin(q*5);ln(c,[(mx+60,my+60),(mx+140,my+150)],22);c.new_path();c.arc(mx,my,86,0,7);c.set_line_width(14);c.set_source_rgb(*INKL);c.c.set_source_rgb(*INKL);c.c.stroke()
    def two():
        g=ss(l+1.8,l+2.3,u);n=u-l;shed(c,700,1.12,t,1,.07+.015*math.sin(t*3)*(1-g))
        w=.05*math.sin(t*9)*(1-g)
        b=dad(c,390,H_,t,look=mix(.7,-.65,g),smile=mix(.2,.6,g),brow=.9,blush=.8*g,glowh=g,hl=(-.055,.33),hr=mix((.20,.02+w),(.055,.33),g),br=1)
        if g<.5: x,y=b['hand'];c.save();c.translate(x,y);c.rotate(.5+w*8);ln(c,[(0,26),(0,-70)],13,DEEP);rr(c,-34,-96,72,34,6);O(c,(1,1,1),6);c.restore();fist(c,(x,y))
        a=P_(c,165,H_*.98,A,t,look=.65,smile=mix(.3,.62,g),brow=1,blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        thread(c,b['heart'],a['heart'],50,g,t,n=g);tag(c,770,650,'a good day',E_(l+2.0,u),-.05,58)
        if g>0: x,y=690,790;[heart(c,560+i*130,740-((u*.5+i*.33)%1)*80,18*g,DEEP) for i in range(0)]
    seq(c,u,[l],[one,two])
def ricemt(c,x,y,s,t,n=1):   # a hill of rice in a bowl
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-150,-90);c.curve_to(-120,-90-190*n,-50,-90-300*n,0,-90-300*n);c.curve_to(60,-90-300*n,120,-90-180*n,150,-90);c.close_path();O(c,(1,1,1),8)
    r_=random.Random(5)
    for i in range(46):
        v=r_.random();h_=v*250*n;w=135*(1-v)**.75;X=(r_.random()*2-1)*w;c.save();c.translate(X,-104-h_);c.rotate(r_.random()*3);ln(c,[(-7,0),(7,0)],6,SOFT if i%4 else DEEP);c.restore()
    c.new_path();c.move_to(-180,-96);c.line_to(180,-96);c.curve_to(170,-20,90,0,60,0);c.line_to(-60,0);c.curve_to(-90,0,-170,-20,-180,-96);c.close_path();O(c,ROSE,9);c.restore()
def van(c,x,t):
    j=2*math.sin(t*24);c.save();c.translate(x,j);rr(c,-10,GY-360,350,320,16);O(c,(1,1,1),9);c.new_path();c.move_to(-14,GY-40);c.line_to(-150,GY-40);c.line_to(-150,GY-150);c.line_to(-100,GY-268);c.line_to(-14,GY-268);c.close_path();O(c,ROSE,9);c.new_path();c.move_to(-122,GY-160);c.line_to(-86,GY-244);c.line_to(-34,GY-244);c.line_to(-34,GY-160);c.close_path();O(c,(1,1,1),6);heart(c,165,GY-200,54,DEEP)
    c.restore();[(c.new_path(),c.arc(x+q,GY-42,42,0,7),O(c,INKL,4),c.new_path(),c.arc(x+q,GY-42,16,0,7),O(c,(1,1,1),4)) for q in(-80,240)]
def rice(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610;m=k+1.25
    def one():
        q=ss(.0,1.0,u);w=.06*math.sin(t*9);gone=ss(k+.1,k+1.4,u)
        vx=mix(420,-420,gone*gone);van(c,vx,t);ln(c,[(vx-60,GY-172),(vx-140,GY-250),(vx-176+22*math.sin(t*9),GY-330)],12);fist(c,(vx-176+22*math.sin(t*9),GY-330));heart(c,vx-196,GY-410,20,DEEP)
        f=P_(c,mix(420,-420,gone*gone)-60,1,F,t) if 0 else None
        a=P_(c,890,H_,A,t,look=-.75,smile=mix(.3,-.15,gone),brow=.9,blush=.6,glowh=1,hl=(-.15,-.13+w*.4),hr=(.055,.33),bl=-1)
        gone<.9 and tag(c,mix(560,-300,gone*gone),GY-450,'moving day',E_(.7,u),-.04,54)
    def two():
        n=ss(m,m+1.3,u);TY=GY-220;g=ss(l+1.3,l+1.7,u)
        a=flip(c,870,H_,A,t,sit=1,look=.7,lookv=.1,smile=mix(-.15,.5,g),brow=1,blush=mix(.4,1,g),glowh=1,hl=(.09,.18),hr=mix((.13,.17),(.115,-.015),g),bl=1,br=1);rr(c,810,GY-.235*H_+8,130,24,8);O(c,PALE,7);[ln(c,[(q,GY-110),(q,GY-4)],14) for q in(828,922)]
        tabl(c,120,760,TY);ricemt(c,430,TY-2,.98,t,.25+.75*n);x,y=a['hand'];ln(c,[(x+14,y+26),(x-20,y-34)],9);c.save();c.translate(x-24,y-46);c.rotate(-.5);c.scale(1,1.5);c.new_path();c.arc(0,0,15,0,7);c.restore();O(c,(1,1,1),6);fist(c,(x,y))
        for i in range(2): X=200 if i==0 else 660;c.save();c.translate(X,TY-6);c.scale(1,.24);c.new_path();c.arc(0,0,66,0,7);c.restore();O(c,(1,1,1),6)
        tag(c,430,690,'serves 3',E_(m+.7,u)*(1-ss(l-.1,l+.1,u)),-.05,58)
        if u>l: e=E_(l+.1,u);pop(c,770,680,e,lambda:(cloud_(c),dash(c),c.new_path(),c.arc(0,2,40,0,7),c.set_source_rgb(*DEEP),c.set_line_width(6),c.stroke(),dash(c,0),c.new_path(),c.arc(0,-56,15,0,7),c.set_source_rgb(*DEEP),c.fill(),[(c.new_path(),c.arc(q*14,-2,4.5,0,7),c.set_source_rgb(*DEEP),c.fill()) for q in(-1,1)],bz(c,(-14,14),(-6,24),(6,24),(14,14),5,DEEP)))
        g>0 and heart(c,640,900+8*math.sin(t*3),28*g+.1,DEEP);g>0 and tag(c,560,690,'good rice',g*0,0)
    def cloud_(c): rr(c,-130,-92,260,170,80);O(c,(1,1,1),6);c.new_path();c.arc(118,104,15,0,7);O(c,(1,1,1),5);c.new_path();c.arc(160,134,9,0,7);O(c,(1,1,1),5)
    seq(c,u,[m-.1],[one,two])
def aunt(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=610
    AU=dict(F)
    def door2(): door_(c,790,230,600)
    def hugp(c,x,P,other,h2,e,lk=1,**k):   # B hugs somebody: his arm goes round, drawn in front
        dx=mix(230,92,e);o=(P_(c,x+dx,h2,other,t,look=-.6,**k));b=P_(c,x-10,H_,P,t,look=.6,smile=.55,brow=1,blush=1,lean=.08*e,glowh=0,hl=(-.055,.33),hr=mix((.14,.16),(.245,.12),e),br=1);p=b['sh']
        if e>.5: q=bpts((p[0],p[1]),(p[0]+.25*H_,p[1]+.11*H_),.17*H_,-1,.4);ln(c,q,.0205*H_);fist(c,q[-1])
        return b,o
    def one():
        door2();a=P_(c,230,H_,B,t,look=mix(.6,.1,0),lookv=.0,smile=.25,brow=.7,blush=.6,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.15,-.10+.02*math.sin(t*9)),ss(.5,.9,u)),br=1)
        P_(c,540,H_*.95,F,t,look=-.6,smile=.4,blush=.5,brow=.8);P_(c,690,H_*1.10,G(1),t,look=-.4,smile=.0,brow=.8)
        tag(c,540,650,'goodbye…',E_(.5,u),-.04,60)
    s=k+1.35
    def two():
        door2();e=ss(k+.0,k+.35,u);P_(c,800,H_*1.12,G(1),t,look=-.6,lookv=.1,smile=.05,brow=.6);hugp(c,350,B,F,H_*.95,e,smile=.55,blush=.8,brow=.9,hl=mix((-.055,.33),(-.20,.13),e),bl=-1);heart(c,400,740+8*math.sin(t*3),30*e+.1,DEEP);tag(c,400,650,'aunt',E_(k+.3,u),-.04,58)
    def three():
        door2();e=ss(s+.1,s+.5,u);bk=ss(l+1.2,l+1.7,u);P_(c,120,H_*.95,F,t,look=.7,smile=.5,brow=1.2,blush=.6)
        b,o=hugp(c,420,B,G(1),H_*1.16,e,smile=mix(-.05,.55,bk),brow=mix(1.5,.9,bk),blush=mix(1.2,.8,bk),lookv=.35,hl=mix((-.07,.33),(-.19,.17),bk),hr=mix((.10,.30),(.055,.33),bk),bl=-1)
        if bk<.5 and e>.8: X,Y=o['head'];rays(c,X,Y,96,130,5,1,DEEP,7,-2.4,-.7)
        if bk>.3: q=o['sh'];z=bpts(q,(q[0]-.19*H_*1.16,q[1]+.17*H_*1.16),.17*H_*1.16,-1,.4);ln(c,z,.0205*H_,mix(INKL,SOFT,.75));fist(c,z[-1]);heart(c,650,740+8*math.sin(t*3),34*bk,DEEP)
        tag(c,212,650,'new boyfriend',E_(s+.4,u)*(1-ss(l-.1,l+.1,u)),-.04,48);tag(c,200,660,'met: once',E_(l+.2,u)*(1-0),.04,56,(1,1,1))
    def four():
        g=ss(m+1.1,m+3.4,u);x=mix(500,770,g);st=math.sin(t*9)*(1 if 0<g<1 else .0);c.new_path();rr(c,820,GY-600,200,598,6);O(c,(1,1,1),9);
        c.new_path();c.move_to(820,GY-600);c.line_to(780,GY-560);c.line_to(780,GY-0);c.line_to(820,GY-4);c.close_path();O(c,PALE,8)
        y=GY-280+6*abs(st);[ln(c,[(x+q*34,y+120),(x+q*34+st*q*24,GY-6),(x+q*34+st*q*24+22,GY-6)],12) for q in(-1,1)]
        w=.5*math.sin(t*8)*(u>m+.4);ln(c,[(x-104,y+30),(x-170,y-10),(x-190+20*w,y-90)],12);ln(c,[(x+104,y+30),(x+140,y+80)],12);rr(c,x+96,y+88,96,76,10);O(c,DEEP,7);bz(c,(x+122,y+88),(x+122,y+66),(x+166,y+66),(x+166,y+88),7)
        cal(c,x,y,.70,.03*st,m='Dec',bag=0,face=1,t=t);fist(c,(x-190+20*w,y-90))
        b=P_(c,210,H_,B,t,look=.75,lookv=.1,smile=.45,brow=1.2,blush=1,glowh=1,hl=(-.055,.33),hr=(.15,-.13+.025*math.sin(t*8)),br=1)
        say(c,420,720,['thanks for','the shed.'],54,u,m+1.7,1,-100,ROSE)
    seq(c,u,[k-.1,s,m],[one,two,three,four])
def bow(c,x,y,s,e): 
    if e>.03:
        for q in(-1,1): c.save();c.translate(x,y);c.scale(s*q*e,s*e);c.new_path();c.move_to(0,0);c.curve_to(20,-50,90,-60,86,-4);c.curve_to(90,44,24,40,0,0);c.close_path();c.restore();O(c,DEEP,6);ln(c,[(x,y),(x+q*34*s*e,y+80*s*e)],9,DEEP)
        c.new_path();c.arc(x,y,17*s*e,0,7);O(c,ROSE,6)
def welly(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-46,-190);c.line_to(46,-190);c.line_to(48,-70);c.curve_to(110,-66,130,-40,128,0);c.line_to(-46,0);c.close_path();O(c,ROSE,8);ln(c,[(-44,-160),(44,-160)],7);ln(c,[(-50,0),(134,0)],14);c.restore()
def finish(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);n=at(4);H_=620
    def one():
        e=E_(1.7,u,.5);cal(c,660,900,1.25,.02*math.sin(t*2),m='Dec',bag=0);r=ss(1.0,1.7,u);ln(c,[(660,672),(660,mix(672,1132,r))],20,DEEP);ln(c,[(478,900),(mix(478,842,r),900)],20,DEEP);bow(c,660,900,1.3,e)
        a=P_(c,250,H_,A,t,look=.7,smile=mix(.1,.6,e),brow=1,blush=.8,glowh=1,hl=(-.055,.33),hr=mix((.22,-.02),(.10,.24),ss(2.2,2.7,u)),br=1);rays(c,660,900,300,340,12,ss(2.3,2.7,u),DEEP,8,0,5.76)
        tag(c,200,690,'done.',E_(2.6,u),-.06,64)
    def two():
        q=u-k;x=mix(230,800,ss(k+.35,k+1.35,u));hp=math.sin(ss(k+.35,k+1.35,u)*3.1416);
        for X,w,cl in((230,'old',PALE),(800,'next',ROSE)): rr(c,X-150,GY-120,300,118,12);O(c,cl,8);txt(c,w,X,GY-40,66,INKL,1,'Uns Sans')
        bz(c,(330,900),(430,760),(600,760),(690,880),6,ROSE) if hp>.02 else None
        c.save();c.translate(0,-122-120*hp);st=math.sin(t*10)*(1-hp)*0;b=P_(c,x,H_,B,t,look=.7,smile=.62,brow=1.1,blush=1,glowh=1,fl=-.042-.10*hp,fr=.042+.10*hp,hl=mix((-.055,.33),(-.20,.0),hp),hr=mix((.055,.33),(.20,-.05),hp),br=1,bl=-1);c.restore()
        g=ss(k+1.4,k+1.7,u);rays(c,800,GY-640,110,150,7,g,DEEP,8)
    def three():
        bz(c,(-20,700),(300,790),(780,790),(1100,700),7)
        for i,(x,w) in enumerate(((160,0),(410,1),(650,2))):
            y=764+(-14 if i!=1 else 4);sw=.05*math.sin(t*2+i);c.save();c.translate(x,y);c.rotate(sw)
            if w==0: rr(c,-80,0,160,210,8);O(c,ROSE,8);ln(c,[(-78,170),(78,170)],6)
            elif w==1: rr(c,-22-70,0,64,150,18);O(c,(1,1,1),8);rr(c,-10,0,64,150,18);O(c,(1,1,1),8);[ln(c,[(-92+j*82,30),(-28+j*82,30)],7,DEEP) for j in(0,1)]
            else: cal(c,20,150,.72,0,m='2026',bag=0)
            c.restore()
            for j in range(2): e=(t*.8+j*.5+i*.3)%1;yy=mix(y+(220 if w!=2 else 300),GY-20,e*e);c.new_path();c.arc(x+(-30+60*j),yy,9,0,7);O(c,DEEP,3)
        welly(c,170,GY-3,.8,t);welly(c,330,GY-3,.8,t);b=P_(c,925,H_*.86,B,t,look=-.6,lookv=-.2,smile=.05,brow=.6,blush=.5,hl=(-.055,.33),hr=(.055,.33));rr(c,470,GY-120,170,118,14);O(c,PALE,8);bz(c,(476,GY-116),(500,GY-200),(610,GY-200),(634,GY-116),8)
    def four():
        g=ss(m+3.0,m+3.4,u);shed(c,900,.62,t,1,.07)
        a=P_(c,270,H_,A,t,look=.7,smile=.5,brow=1.1,blush=1,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.17,.10),ss(m+1.2,m+1.6,u)),br=1);b=dad(c,620,H_,t,look=-.7,smile=mix(.1,.35,g),brow=mix(.5,1.3,g),blush=1.2*g,glowh=g,hl=(-.055,.33),hr=(.055,.33))
        say(c,330,740,['you were one of','my good days.'],54,u,m+1.5,1-ss(m+3.0,m+3.15,u),-40,ROSE);say(c,640,720,['…good shed, that.'],56,u,m+3.2,1,20);thread(c,a['heart'],b['heart'],60,g,t,n=g)
    def five():
        w=ss(n+1.1,n+2.1,u);z=math.sin(u*13)*(0<w<1);cx,cy=690,880;ln(c,[(cx,cy-262),(cx,cy-236)],12);cal(c,cx,cy,1.18,.0,bag=0 if u>n+.9 else 1,ring=mix(1,.45,w) if u>n+.9 else 0)
        X=270;p=(cx+50+34*z,cy+84);q=ss(n+.8,n+1.1,u);h_=mix((.055,.33),(.30,.03),q);X=mix(270,500,q);a=P_(c,X,H_,A,t,look=.75,smile=.55,brow=1,blush=1,glowh=1,hl=(-.055,.33),hr=h_,br=1)
        if q>0: ax,ay=a['sh'];hx,hy=X+.30*H_+24*z,GY-.67*H_;P=bpts((ax,ay),(hx,hy),.17*H_,1,.4);x,y=(cx+50+30*z,cy+84);
        if q>.5: x,y=a['hand'];rr(c,x-14,y-36,118,70,16);O(c,ROSE,7);fist(c,(x,y));
        heart(c,cx,cy-330+6*math.sin(t*3),28*ss(n+2.1,n+2.4,u)+.1,DEEP)
    seq(c,u,[k,l,m,n],[one,two,three,four,five])
for _n in 'h_bin cracker squares rice aunt finish'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
def p_cry(c,u,t,at,d):   # the viewer's problem: fine for a year, then a calendar
    floor(c,GY);H_=640;s=ss(1.0,1.7,u);X=300;sh=.012*math.sin(t*16)*s
    cal(c,775,900,1.12,.03*math.sin(t*2),m='Dec',bag=0,ring=ss(.9,1.4,u))
    b=P_(c,X,H_,A,t,look=.8,lookv=mix(-.1,.15,s),smile=mix(.45,-.35,s),brow=mix(.5,1.4,s),blush=1,glowh=1,tilt=.05*s+sh,hl=(-.055,.33),hr=mix((.055,.33),(.26,.02),ss(.6,1.1,u)),br=1)
    x,y=b['head'];r=b['r']
    for q in(-1,1):
        for i in range(1):
            e=((t*.9+q*.25)%1);k=s*(1-ss(.6,1,e))*.9
            if k>.05: X_,Y=x+(.28+.52*q)*r,y+(.34+e*.95)*r;c.new_path();c.move_to(X_,Y-22*k);c.curve_to(X_+18*k,Y+4,X_+12*k,Y+18*k,X_,Y+18*k);c.curve_to(X_-12*k,Y+18*k,X_-18*k,Y+4,X_,Y-22*k);O(c,(1,1,1),5)
SC['p_cry']=p_cry;SKY['p_cry']=SKY['hook']
