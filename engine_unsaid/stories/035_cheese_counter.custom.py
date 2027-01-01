# film 035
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
def yel(c,e,x,y,s=1,col=ROSE):   # a lemon with its two little tips and a leaf
    if e<=.03: return
    c.save();c.translate(x,y);c.scale(e*s,e*s);c.rotate(-.35);c.new_path();c.move_to(8,-50);c.curve_to(20,-92,62,-96,84,-84);c.curve_to(72,-56,44,-42,8,-50);c.close_path();O(c,(1,1,1),6);ln(c,[(8,-50),(62,-78)],4)
    c.new_path();c.move_to(-104,-9);c.curve_to(-84,-14,-80,-24,-68,-36);c.curve_to(-36,-66,36,-66,68,-36);c.curve_to(80,-24,84,-14,104,-9);c.curve_to(112,-4,112,4,104,9);c.curve_to(84,14,80,24,68,36);c.curve_to(36,66,-36,66,-68,36);c.curve_to(-80,24,-84,14,-104,9);c.curve_to(-112,4,-112,-4,-104,-9);c.close_path();O(c,col,8);[(c.new_path(),c.arc(a,b,4,0,7),c.set_source_rgb(*DEEP),c.fill()) for a,b in((-36,-16),(-8,18),(24,-22),(38,16),(-38,22),(-2,-36))];c.restore()
def wedge(c,x,y,s,col=ROSE,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-90,0);c.line_to(90,0);c.line_to(90,-70);c.line_to(-90,-20);c.close_path();O(c,col,7);c.new_path();c.move_to(-90,-20);c.line_to(90,-70);c.curve_to(70,-96,30,-100,0,-92);c.close_path();O(c,(1,1,1),7);[(c.new_path(),c.arc(a,b,r,0,7),O(c,(1,1,1),5)) for a,b,r in((40,-26,13),(-6,-20,9),(70,-46,7))];c.restore()
def wheel(c,x,y,s,col=(1,1,1)):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-90,-76,180,76,18);O(c,col,7);c.save();c.scale(1,.3);c.new_path();c.arc(0,-253,90,0,7);c.restore();O(c,col,7);[(c.new_path(),c.arc(a,b,r,0,7),O(c,PALE,5)) for a,b,r in((-44,-30,11),(20,-24,9),(56,-40,7))];c.restore()
def phat(c,b):   # the cheese man's folded paper hat
    x,y=b['head'];r=b['r'];c.save();c.translate(x,y);c.scale(r,r);c.new_path();c.move_to(-.95,-.52);c.line_to(-.80,-1.30);c.line_to(0,-1.06);c.line_to(.80,-1.30);c.line_to(.95,-.52);c.curve_to(.4,-.72,-.4,-.72,-.95,-.52);c.close_path();c.restore();O(c,(1,1,1),7)
def counter(c,x0,x1,h=300):   # glass front with cheeses inside
    y=GY-h;rr(c,x0,y+28,x1-x0,h-32,10);O(c,(1,1,1),9);rr(c,x0+24,y+60,x1-x0-48,h-130,10);O(c,PALE,6);n=max(2,int((x1-x0)/190))
    for i in range(n): X=x0+(x1-x0)*(i+.5)/n;(wheel if i%2 else wedge)(c,X,GY-92,.72)
    rr(c,x0-16,y,x1-x0+32,34,10);O(c,(1,1,1),9)
def p_cheese(c,u,t,at,d):
    floor(c,GY);H_=640;g=ss(-.9,.30,u);w=math.sin(t*9)*.02*(1-ss(2,2.4,u))
    m=P_(c,880,H_*1.06,G(1),t,look=-.65,lookv=.1,smile=-.02,brow=1.5+.3*ss(1.2,1.6,u),hl=(-.13,.10),hr=(.055,.33),bl=-1);phat(c,m);x,y=m['handl'];wheel(c,x-6,y-8,.62);fist(c,(x,y));counter(c,690,1120,270)
    b=P_(c,165,H_,B,t,look=mix(.7,-.7,ss(1.2,1.6,u)),lookv=-.35*ss(1.2,1.6,u),smile=.12,brow=1.5,blush=1.5,glowh=1,hl=(-.055,.33),hr=(.055,.33))
    a=P_(c,455,H_,A,t,look=mix(-.5,.8,ss(.3,.7,u)),smile=-.05,mouth_o=.75 if u<1.3 else .0,brow=1.6,blush=1.4,glowh=1,hl=mix((-.055,.33),(-.17,-.03+w),g),hr=mix((.055,.33),(.17,-.03-w),g),bl=-1,br=1)
    pop(c,1006,700,.85*E_(1.45,u),lambda:(rr(c,-64,-56,128,108,46),O(c,(1,1,1),7),txt(c,'?',0,30,84,DEEP,1,'Uns Sans')))
    for i in range(3): e=((t*.9+i/3)%1);x=540+i*14;c.new_path();c.arc(380+i*72,820-70*e-(i==1)*50,0.1,0,7);c.new_path()
def h_ham(c,u,t,at,d):
    floor(c,GY);l=at(1);H_=620
    def one():
        k=2.05;m=P_(c,540,H_,G(1),t,look=.5*math.sin(t*1.6)*(u<k),smile=.28,brow=1.3,blush=.2,hl=mix((-.10,.13),(-.19,.02),ss(k-.2,k+.2,u)),hr=mix((.10,.13),(.19,.02),ss(k+.5,k+.9,u)),bl=-1,br=1);phat(c,m);x,y=m['handl'];wedge(c,x-20,y-4,.60);fist(c,(x,y));x,y=m['hand'];wheel(c,x+18,y-4,.60);fist(c,(x,y));counter(c,290,790,290)
        r=ss(.3,1.4,u);a=P_(c,135,H_,A,t,look=mix(.5,-.55,r),lookv=.3*r,smile=-.1,brow=1.6,blush=1.5,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.06,-.06),ss(1,1.5,u)),br=1);b=P_(c,945,H_,B,t,look=mix(-.5,.55,r),lookv=-.3*r,smile=-.05,brow=1.6,blush=1.5,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        say(c,540,706,['sliced or whole?'],58,u,k+.25,1,10)
        for q,x0 in((a,135),(b,945)): hx,hy=q['head'];[bz(c,(hx-34+i*34,hy-112-10*math.sin(t*5+i)),(hx-50+i*34,hy-132),(hx-18+i*34,hy-150),(hx-34+i*34,hy-172-10*math.sin(t*5+i)),7,DEEP) for i in range(3)] if u>1.2 else None
    def two():
        st=math.sin(u*7)*.05;X=mix(-60,0,ss(l,d,u));a=P_(c,310+X,H_,A,t,look=.5*ss(l+1.4,l+1.8,u)*1.4-.1,smile=.45,brow=1.1,blush=1.1,glowh=1,fl=-.042-st,fr=.042+st,hl=(-.055,.33),hr=(.17,.26),br=-1);b=P_(c,770+X,H_,B,t,look=-.6+.9*(math.sin(t*1.7)>.2),smile=.45,brow=1.1,blush=1.1,glowh=1,fl=-.042+st,fr=.042-st,hl=(-.17,.26),hr=(.055,.33),bl=1)
        x0,y0=a['hand'];x1,y1=b['handl'];bx,by=(x0+x1)/2,y0+70;wheel(c,bx+30,by+16,.55);wedge(c,bx-42,by+20,.5,ROSE,-.25);c.new_path();c.move_to(bx-112,by);c.line_to(bx+112,by);c.line_to(bx+92,by+150);c.line_to(bx-92,by+150);c.close_path();O(c,(1,1,1),8);heart(c,bx,by+78,34,DEEP);ln(c,[(x0,y0),(bx-96,by)],7);ln(c,[(x1,y1),(bx+96,by)],7);fist(c,(x0,y0));fist(c,(x1,y1))
        m=l+2.75
        for i in range(5):
            g=ss(m,m+.4,u) if i==4 else 0;X_=190+i*175
            def dot(i=i,g=g):
                c.new_path();c.arc(0,0,58,0,7);O(c,ROSE if i<4 or g<.5 else (1,1,1),7)
                if i<4 or g<.5: txt(c,str(i+1),0,23,62,INKL,1,'Uns Sans')
                else: [bz(c,(q*22-13,-8),(q*22-6,2),(q*22+6,2),(q*22+13,-8),6) for q in(-1,1)];c.new_path();c.arc(0,24,8+6*abs(math.sin(t*1.5)),0,7);O(c,INKL,3)
            pop(c,X_,660+16*g,E_(l+.3+i*.18,u)*(1+.16*g),dot,.10*g)
        if u>m: [txt(c,'z',940+i*26,590-i*18-10*math.sin(t*2+i),40+i*8,DEEP,ss(m+.3+i*.25,m+.6+i*.25,u),'Uns Sans') for i in range(2)]
    seq(c,u,[l-.1],[one,two])
def paperl(c,x,y,rot,s=1,head='YES!'):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-78,-104,156,208,8);O(c,(1,1,1),7);txt(c,head,0,-44,50,DEEP,1,'Uns Sans');[ln(c,[(-50,-10+i*30),(50-(i==3)*40,-10+i*30)],6,SOFT) for i in range(4)];c.restore()
def callrow(c,y,n,tm,e,col,nm):
    pop(c,540,y,e,lambda:(rr(c,-330,-62,660,124,34),O(c,col,8),c.new_path(),c.arc(-262,0,40,0,7),O(c,(1,1,1),6),txt(c,n,-262,18,50,INKL,1,'Uns Sans'),txt(c,nm,-190,20,56,INKL,1,'Uns Sans','l'),txt(c,tm,222,20,56,INKL,1,'Uns Sans')))
def firstnews(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        e=ss(.5,1.0,u);a=P_(c,540,H_,A,t,look=.2,lookv=-.2,smile=.66,brow=1.5,blush=1.1,glowh=1,drop=-.05*abs(math.sin(t*6))*e,hl=mix((-.10,.12),(-.17,-.15),e),hr=mix((.10,.12),(.17,-.17),e),bl=-1,br=1);x,y=a['hand'];paperl(c,x+52,y-84,.14);fist(c,(x,y));rays(c,x+52,y-84,150,190,9,e,DEEP,9,-2.9,.35)
        [boom(c,X,Y,110,((t*.7+i*.37)%1)) for i,(X,Y) in enumerate(((230,760),(300,1060)))]
    def two():
        q=k+.75;j=ss(q+.5,q+.9,u);a=P_(c,215,H_,A,t,look=.7,smile=.64,brow=1.4,blush=1.1,glowh=1,hl=(-.055,.33),hr=(.075,-.13),br=1);x,y=a['hand'];ph(c,x+4,y-10,.15,.8)
        b=P_(c,865,H_,B,t,look=-.5,lookv=-.1,smile=mix(.3,.68,j),brow=1.5,blush=1.1,glowh=1,drop=-.07*abs(math.sin(t*6.5))*j,hl=mix((-.075,-.13),(-.17,-.17),j),hr=mix((.055,.33),(.17,-.17),j),bl=-1,br=1);ph(c,b['handl'][0],b['handl'][1]-12,-.15,.8)
        callrow(c,594,'1','10:01',.74*E_(q-.1,u),ROSE,'them');callrow(c,700,'2','10:04',.74*E_(k+1.75,u),(1,1,1),'mum')
        thread(c,a['heart'],b['heart'],120,1,t,n=ss(q,q+.6,u))
    def three():
        g=ss(l+.7,l+1.1,u);rr(c,620,640,330,300,12);O(c,(1,1,1),9);clockf(c,785,790,112,10,4)
        m=P_(c,330,H_+30,G(3),t,look=mix(.1,.75,g),lookv=-.15*g,smile=mix(.45,.12,g),brow=mix(1,-.2,g),blush=.3,tilt=.06*g,hl=(-.085,-.10),hr=mix((.055,.33),(.10,.16),g),bl=-1,br=1);x,yy=m['head'];r=m['r'];ph(c,m['handl'][0]-4,m['handl'][1]-14,-.15,.85);fist(c,m['handl'])
        [(c.new_path(),c.arc(x+ .12*r+q*r*.36,yy+r*.10,r*.27,0,7),c.c.set_source_rgb(*INKL),c.set_line_width(6),c.c.stroke()) for q in(-1,1)];ln(c,[(x+.03*r,yy+.10*r),(x+.21*r,yy+.10*r)],6)
        tag(c,785,1060,'second?',E_(l+.95,u),-.05,70)
    seq(c,u,[k-.1,l-.1],[one,two,three])
def polaroid_(c,x,y,s): rr(c,x-50,y-62,100,122,6);O(c,(1,1,1),6);heart(c,x,y,24,DEEP)
def car(c,x,y,s,t,who):
    c.save();c.translate(x,y+2*math.sin(t*14));c.scale(s,s);c.new_path();c.move_to(-170,0);c.line_to(-170,-60);c.curve_to(-170,-84,-130,-84,-104,-88);c.curve_to(-80,-170,-60,-176,0,-176);c.curve_to(60,-176,80,-160,110,-88);c.curve_to(160,-82,174,-70,174,-40);c.line_to(174,0);c.close_path();O(c,ROSE,9)
    c.new_path();c.move_to(-82,-92);c.curve_to(-64,-152,-50,-154,2,-154);c.curve_to(50,-154,62,-142,86,-92);c.close_path();O(c,(1,1,1),7)
    c.save();c.rectangle(-90,-156,180,64);c.clip();c.new_path();c.arc(14,-106,32,0,7);O(c,(1,1,1),6);c.new_path();c.arc(14,-106,32,3.3,6.1);c.close_path();O(c,INKL,4);[(c.new_path(),c.arc(20+q*11,-104,4,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];c.restore()
    [(c.new_path(),c.arc(q,0,36,0,7),O(c,INKL,4),c.new_path(),c.arc(q,0,14,0,7),O(c,(1,1,1),4)) for q in(-100,104)];c.restore()
def lemon(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.55
    def one():   # the doorstep
        rr(c,560,GY-720,330,718,8);O(c,PALE,10);e=ss(.5,1.0,u)
        a=P_(c,725,H_,A,t,look=-.7,smile=mix(.3,.6,e),brow=1.5,blush=1.1,glowh=1,hl=(-.055,.33),hr=(.055,.33));c.new_path();c.move_to(890,GY-720);c.line_to(1010,GY-752);c.line_to(1010,GY+30);c.line_to(890,GY-2);c.close_path();O(c,(1,1,1),9);c.new_path();c.arc(980,GY-340,13,0,7);O(c,DEEP,5)
        b=P_(c,290,H_,B,t,look=.7,smile=.4,brow=1.6,blush=1.3,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.18,.10),e),br=1);say(c,290,735,['hi. do you','have… a lemon?'],50,u,k-.35,1,10)
        if u<k-.3: say(c,330,735,['…'],70,u,.5,1-ss(k-.5,k-.3,u),30)
    def two():   # the long road
        y=lambda x:1150+70*math.sin(x*.0085+.5);p=[(x,y(x)) for x in range(-60,1160,30)];ln(c,[(a,b+36) for a,b in p],86,INKL);ln(c,[(a,b+36) for a,b in p],70,PALE);dash(c);ln(c,[(a,b+36) for a,b in p],7,(1,1,1));dash(c,0)
        for i,(X,Y) in enumerate(((130,1000),(560,990),(330,1384),(860,1370))): ln(c,[(X,Y),(X,Y-60)],12);c.new_path();c.move_to(X-50,Y-44);c.line_to(X,Y-170);c.line_to(X+50,Y-44);c.close_path();O(c,(1,1,1),7)
        v=ss(q-.4,q+1.9,u);X=mix(130,690,v);car(c,X,y(X)+22,.95,t,B)
        c.new_path();c.move_to(890,y(940)-70);c.line_to(890,y(940)-170);c.line_to(960,y(940)-236);c.line_to(1030,y(940)-170);c.line_to(1030,y(940)-70);c.close_path();O(c,(1,1,1),8);heart(c,960,y(940)-140,24,DEEP)
        tag(c,500,650,'40 minutes',E_(q+.5,u),-.04,76);pop(c,X+10,y(X)-220,.8*E_(q,u),lambda:(rr(c,-92,-74,184,148,60),O(c,(1,1,1),7),yel(c,1,0,0,.72)))
    def three():
        TY=GY-250;tabl(c,330,830,TY);g=ss(l+.2,l+.6,u);g2=ss(l+1.1,l+1.45,u)
        b=P_(c,170,H_,B,t,look=.7,lookv=.35,smile=mix(.1,.62,g2),brow=1.6,blush=1.4,glowh=1,hl=(-.055,.33),hr=(.055,.33));a=P_(c,930,H_,A,t,look=mix(-.6,.5,g2),lookv=-.35*g2,smile=.35,brow=1.4,blush=1.5,glowh=1,hl=mix((-.055,.33),(-.18,.10),1-g2*.0),hr=(.055,.33),bl=-1)
        c.new_path();c.move_to(400,TY-96);c.curve_to(420,TY-4,500,TY-4,520,TY-4);c.line_to(640,TY-4);c.curve_to(680,TY-4,740,TY-10,760,TY-96);yel(c,E_(l+.1,u),500,TY-118,.95);yel(c,E_(l+.45,u),662,TY-122,.95)
        c.new_path();c.move_to(390,TY-96);c.curve_to(410,TY-10,480,TY-4,520,TY-4);c.line_to(640,TY-4);c.curve_to(690,TY-4,750,TY-10,770,TY-96);c.close_path();O(c,(1,1,1),9)
        tag(c,430,760,'for them',E_(l+.35,u),-.06,50);tag(c,720,690,'in case',E_(l+1.05,u),.05,50,(1,1,1));ln(c,[(462,808),(492,TY-196)],5) if u>l+.6 else None;ln(c,[(706,738),(672,TY-196)],5) if u>l+1.3 else None
    seq(c,u,[q-.1,l-.1],[one,two,three])
def envelope(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():   # friends stop asking: two people raise an eyebrow, then shrug
        for i,(X,P) in enumerate(((170,G(0)),(390,G(1)),)): P_(c,X,H_*.96,P,t,look=.7,smile=.35,brow=1.5,hl=(-.055,.33),hr=(.055,.33));
        a=P_(c,690,H_,A,t,look=.5,smile=.5,blush=1,glowh=1,brow=1.1,hl=(-.055,.33),hr=(.055,.33));b=P_(c,910,H_,B,t,look=-.5,smile=.5,blush=1,glowh=1,brow=1.1)
        f=ss(.9,1.2,u);pop(c,280,700,E_(.1,u),lambda:(rr(c,-196,-66,392,128,52),O(c,(1,1,1),7),txt(c,'are you two…?',0,16,46,INKL,1,'Uns Sans'),ln(c,[(-160,0),(mix(-160,160,f),0)],11,DEEP) if f>0 else None))
    def two():
        o=ss(k+.1,k+.5,u);r=ss(k+.4,k+1.0,u);X,Y=540,1130;W2,H2=330,210
        c.new_path();c.move_to(X-W2,Y-H2+60);c.line_to(X,Y-H2+60-230*o+ (1-o)*190);c.line_to(X+W2,Y-H2+60);c.close_path();O(c,ROSE,9)
        y=Y-60-250*r;rr(c,X-280,y-210,560,400,10);O(c,(1,1,1),9);txt(c,'Saturday party',X,y-124,62,INKL,1,'Uns Sans');ln(c,[(X-200,y-92),(X+200,y-92)],5,SOFT);n=E_(k+1.45,u);pop(c,X,y-20,n,lambda:txt(c,'Mia & Tom',0,24,96,DEEP,1,'Uns Sans'));heart(c,X,y+70,26*min(1,n),DEEP) if n>.1 else None
        c.new_path();c.move_to(X-W2,Y-H2+60);c.line_to(X,Y+70);c.line_to(X+W2,Y-H2+60);c.line_to(X+W2,Y+H2+20);c.line_to(X-W2,Y+H2+20);c.close_path();O(c,(1,1,1),10);ln(c,[(X-W2,Y+H2+20),(X-40,Y+40)],6);ln(c,[(X+W2,Y+H2+20),(X+40,Y+40)],6)
        rays(c,X,y-10,350,400,12,ss(k+1.6,k+2,u),DEEP,9,-2.75,-.39) if 0 else None
    def three():
        TY=GY-250;tabl(c,410,670,TY);g=ss(l+1.0,l+1.5,u);w=.0
        rr(c,456,TY-96,168,94,26);O(c,ROSE,8);c.new_path();c.arc(540,TY-44,30,0,7);O(c,(1,1,1),6);c.new_path();c.move_to(430,TY-96);c.curve_to(430,TY-160,650,TY-160,650,TY-96);c.line_to(606,TY-96);c.curve_to(600,TY-122,480,TY-122,474,TY-96);c.close_path();O(c,(1,1,1),8)
        a=P_(c,205,H_,A,t,look=mix(.75,-.5,g),lookv=mix(.5,-.45,g),smile=.05,mouth_o=.45*g,brow=1.4,blush=1.3,glowh=1,hl=(-.055,.33),hr=(.055,.33));b=P_(c,875,H_,B,t,look=mix(-.75,.5,g),lookv=mix(.5,-.45,g),smile=.05,mouth_o=.45*g,brow=1.4,blush=1.3,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        for q,s in((a,-1),(b,1)):
            for i in range(2): e=((t*.7+i*.5)%1);txt(c,'♪',q['head'][0]+s*(70+e*36)+i*10,q['head'][1]-70-90*e,58,DEEP,g*math.sin(e*3.14),'DejaVu Sans')
        for i in range(3): z=-1.5708+(i-1)*.0;ln(c,[(540+(i-1)*50,TY-190-(i==1)*16),(540+(i-1)*66,TY-226-(i==1)*18)],7,SOFT) if u<l+.9 else None
        tag(c,540,660,'0 calls made',E_(l+.75,u),-.03,62,(1,1,1))
    seq(c,u,[k-.1,l-.1],[one,two,three])
def ear(c,b,t): x,y=b['head'];r=b['r'];[(ln(c,[(x+q*r*1.20,y+r*.55),(x+q*r*1.20,y+r*.86)],5),c.new_path(),c.arc(x+q*r*1.20+3*math.sin(t*5),y+r*1.05,r*.20,0,7),O(c,DEEP,5),heart(c,x+q*r*1.2+3*math.sin(t*5),y+r*1.05,0.1,DEEP)) for q in(-1,1)]
def ear2(c,b,t):
    x,y=b['head'];r=b['r']
    for q in(-1,1): z=3*math.sin(t*5);ln(c,[(x+q*r*1.0,y+r*.30),(x+q*r*1.0+z,y+r*.56)],7,(1,1,1));c.new_path();c.arc(x+q*r*1.0+z,y+r*.74,r*.23,0,7);O(c,ROSE,5)
def tie(c,b,s=1):
    x,y=b['sh'];y+=6;c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-17,0);c.line_to(17,0);c.line_to(10,26);c.line_to(-10,26);c.close_path();O(c,DEEP,5);c.new_path();c.move_to(-10,26);c.line_to(10,26);c.line_to(26,120);c.line_to(0,150);c.line_to(-26,120);c.close_path();O(c,ROSE,6);ln(c,[(-16,64),(17,48)],5,DEEP);ln(c,[(-22,100),(22,82)],5,DEEP);c.restore()
def matt(c,x,y,w,h,rot,t):
    c.save();c.translate(x,y);c.rotate(rot);rr(c,-w/2,-h/2,w,h,30);O(c,(1,1,1),9);[ln(c,[(-w/2+40+i*((w-80)/6),-h/2+10),(-w/2+40+i*((w-80)/6),h/2-10)],5,SOFT) for i in range(7)];bz(c,(-60,-h/2),(-80,-h/2-26),(-50,-h/2-40),(-66,-h/2-56),6);bz(c,(90,-h/2),(110,-h/2-26),(80,-h/2-34),(100,-h/2-50),6);rr(c,w/2-150,-22,74,48,6);O(c,ROSE,5);c.restore()
def dump(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;q=k+1.55
    def one():   # both at the mirror
        for X,P,s in((270,A,1),(790,B,-1)):
            o=P_(c,X,H_,P,t,look=s*.35,smile=.3,lookv=-.1,brow=1.3,blush=.8,glowh=1,hl=(-.06,-.03+.01*math.sin(t*5)) if P is A else (-.05,.045),hr=(.075,-.06+.01*math.sin(t*6)) if P is A else (.05,.045),bl=-1,br=1)
            if P is B: tie(c,o);fist(c,(o['sh'][0]+.04*H_,o['sh'][1]+.05*H_));fist(c,(o['sh'][0]-.04*H_,o['sh'][1]+.05*H_))
            else: ear2(c,o,t)
        ln(c,[(530,GY-4),(530,640)],7,SOFT)
    def two():
        st=math.sin(u*8)*.045;X=mix(-90,20,ss(k,l,u));v=math.sin(u*8)*5;e1=ss(q,q+.3,u);e2=ss(k+2.8,k+3.1,u)
        a=P_(c,230+X,H_,A,t,look=mix(.6,.1,e1),smile=.5,brow=1.2,blush=1,glowh=1,fl=-.042-st,fr=.042+st,hl=(-.055,.33),hr=(.17,.20),br=-1);b=P_(c,850+X,H_,B,t,look=-.6,smile=.5,brow=1.2,blush=1,glowh=1,fl=-.042+st,fr=.042-st,hl=(-.17,.20),hr=(.055,.33),bl=1)
        matt(c,540+X,a['hand'][1]-20+v,430,150,.02*math.sin(t*3),t);fist(c,(a['hand'][0]+4,a['hand'][1]));fist(c,(b['handl'][0]-4,b['handl'][1]));ear2(c,a,t);tie(c,b)
        ex,ey=a['head'];rays(c,ex,ey,112,150,9,e1,DEEP,8,-3.3,.16);ex,ey=b['head'];rays(c,ex,ey,112,150,9,e2,DEEP,8,-3.3,.16)
        tag(c,540,690,'to the dump',E_(k+.5,u),-.03,62,(1,1,1))
    def three():
        g=ss(l+1.1,l+1.5,u);rr(c,690,GY-480,350,476,8);O(c,(1,1,1),9);c.new_path();c.move_to(660,GY-480);c.line_to(1070,GY-480);c.line_to(1020,GY-580);c.line_to(710,GY-580);c.close_path();O(c,ROSE,9);txt(c,'DUMP',865,GY-506,64,INKL,1,'Uns Sans');rr(c,735,GY-440,260,250,8);O(c,PALE,7)
        c.save();c.rectangle(738,GY-437,254,244);c.clip();c.save();c.translate(865,GY+232);c.translate(-865,-GY);m=person(c,865,GY,640,G(1),t,look=-.6,smile=mix(.2,.66,g),brow=1.4,blush=.4);c.restore();c.restore();rr(c,720,GY-204,290,30,8);O(c,(1,1,1),8)
        a=P_(c,140,H_,A,t,look=mix(.7,-.1,ss(l+1.7,l+2,u)),smile=.1,brow=1.6,blush=mix(.8,1.5,g),glowh=1,hl=(-.055,.33),hr=(.16,.20),br=-1);b=P_(c,545,H_,B,t,look=mix(.7,-.6,ss(l+1.7,l+2,u)),smile=.1,brow=1.6,blush=mix(.8,1.5,g),glowh=1,hl=(-.16,.20),hr=(.055,.33),bl=1)
        matt(c,342,a['hand'][1]-20,262,130,0,t);fist(c,(a['hand'][0]+4,a['hand'][1]));fist(c,(b['handl'][0]-4,b['handl'][1]));ear2(c,a,t);tie(c,b)
        say(c,690,700,['congratulations!'],66,u,l+1.05,1,130,ROSE)
        if g>0: [(c.save(),c.translate(60+(i*137)%980,560+((i*.37+t*.35)%1)*760),c.rotate(i+t*2),c.new_path(),c.rectangle(-9,-5,18,10),c.restore(),O(c,(ROSE,(1,1,1),DEEP)[i%3],3)) for i in range(16)] if 0 else None
    seq(c,u,[k-.1,l-.1],[one,two,three])
def tired(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        q=k+.0;j=k+1.0;lid=ss(q,j+.6,u)
        a=P_(c,180,H_,A,t,look=.75,smile=.2,brow=1.6,blush=1.3,glowh=1,hl=(-.055,.33),hr=(.13,.10),br=1);b=P_(c,900,H_,B,t,look=-.75,smile=.2,brow=1.6,blush=1.3,glowh=1,hl=(-.13,.10),hr=(.055,.33),bl=-1)
        f=P_(c,540,H_,F,t,look=mix(-.7,.7,ss(j-.2,j+.1,u)) if u>q-.3 else .6*math.sin(t*2),smile=mix(.3,-.1,lid),brow=mix(1,-.1,lid),lids=.75*lid,hl=(-.055,.33),hr=(.055,.33))
        for p,z in((a['hand'],.15),(b['handl'],-.15)): ph(c,p[0]+(10 if z>0 else -10),p[1]-30,z,.8);fist(c,p)
        say(c,300,735,['do they','like me?'],58,u,q,1,-60,ROSE);say(c,780,735,['do they','like me?'],58,u,j,1,60,(1,1,1))
    def two():
        x0,x1=300,780;moon(c,160,640,52);rr(c,800,580,180,180,8);O(c,(1,1,1),8);ln(c,[(890,580),(890,760)],6);ln(c,[(800,670),(980,670)],6);sofa(c,x0,x1)
        g=ss(l+1.1,l+1.6,u);f=P_(c,500,H_,F,t,sit=1,look=.1,lookv=mix(0,.3,g),smile=mix(0,-.15,g),brow=-.1,lids=mix(.5,1,g),tilt=.10*g,hl=(.05,.20),hr=(.14,.20),bl=1,br=1,shadow=0)
        bl_=lambda X:0
        y=GY-.235*H_;rr(c,400,y-34,300,150,40);O(c,ROSE,9);[ln(c,[(430+i*60,y-18),(430+i*60,y+100)],5,DEEP) for i in range(5)]
        for i,(X,s) in enumerate(((244,-1),(836,1))):
            w=7*math.sin(t*34+i)*(math.sin(t*3+i*2)>-.2);c.save();c.translate(X+w,y-118);ph(c,0,0,0,1.15);heart(c,0,0,18,DEEP);c.restore();[bz(c,(X+s*(54+j*22),y-150),(X+s*(66+j*22),y-130),(X+s*(66+j*22),y-106),(X+s*(54+j*22),y-86),7,DEEP) for j in(0,1)] if abs(w)>.5 else None
            rr(c,X-34,y-62,68,20,6);O(c,(1,1,1),6)
        say(c,470,706,['ask THEM.'],74,u,l+.1,1-ss(l+1.5,l+1.7,u),30,(1,1,1))
        if u>l+1.6: [txt(c,'z',590+i*40,780-i*52-8*math.sin(t*2+i),56+i*16,DEEP,ss(l+1.6+i*.25,l+1.9+i*.25,u),'Uns Sans') for i in range(3)]
    seq(c,u,[l-.1],[one,two])
def skiplemon(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=600
    def one():   # what they think they said; what was heard
        g=1.9
        b=P_(c,800,H_,B,t,look=-.55,smile=.2,brow=mix(1.1,1.6,ss(3.6,4,u)),blush=.6,glowh=.9);a=P_(c,280,H_,A,t,look=.6,smile=.4,brow=1.4,blush=1.3,glowh=1,hl=(-.055,.33),hr=(.14,-.02+.012*math.sin(t*9)),br=1)
        def boa(): heart(c,0,-2,104*(1+.05*math.sin(t*6)),ROSE);[rays(c,0,0,128,168,3,1,DEEP,8,z-.4,z+.4) for z in(0,3.1416)];txt(c,'I LIKE YOU',0,8,38,INKL,1,'Uns Sans')
        cloudq(c,300,634,420,222,E_(g,u),-1.6,boa);say(c,620,850,['hi.'],50,u,.5,1,-60,(1,1,1))
        if u>3.7: pop(c,800,700,E_(3.75,u),lambda:(rr(c,-92,-60,184,116,50),O(c,(1,1,1),7),txt(c,'hi?',0,20,60,INKL,1,'Uns Sans')))
    def two():
        q=k+1.35;TY=GY-250;tabl(c,430,820,TY);c.new_path();c.move_to(480,TY-90);c.curve_to(500,TY-10,560,TY-4,590,TY-4);c.line_to(660,TY-4);c.curve_to(700,TY-4,750,TY-10,770,TY-90);c.close_path();O(c,(1,1,1),9)
        b=P_(c,260,H_,B,t,look=.7,lookv=.45,smile=-.25,brow=.5,blush=.4,glowh=1,hl=(-.055,.33),hr=(.055,.33));pop(c,625,790,E_(q+.3,u),lambda:(yel(c,1,0,0,1.0,(1,1,1)),ln(c,[(-110,80),(110,-80)],15,DEEP)))
        tag(c,625,960,'no lemons',E_(q+.8,u),-.04,56)
    def three():   # good friends, side by side
        bench(c,540,620);z=math.sin(t*3)*.01;b=P_(c,400,H_,B,t,sit=1,look=.6,smile=.62,brow=1.1,blush=.8,glowh=1,hl=(.04,.20),hr=(.16,.12+z),bl=1,br=1);a=P_(c,640,H_,A,t,sit=1,look=-.5,smile=.64,brow=1.1,blush=.8,glowh=1,hl=(.04,.20),hr=(.16,.12-z),bl=1,br=1)
        for o in(b,a): x,y=o['hand'];wedge(c,x+10,y-4,.42);fist(c,(x,y))
        tag(c,540,690,'just friends',E_(k+3.95,u),-.03,64,(1,1,1));heart(c,540,790,30*min(1,E_(k+4.7,u)),DEEP) if u>k+4.7 else None
    def four():
        g=ss(l+1.9,l+2.4,u);M=P_(c,880,H_*1.04,G(1),t,look=-.6,smile=.5,brow=1.3,hl=mix((-.10,.14),(-.18,.06),g),hr=(.055,.33),bl=-1);phat(c,M);counter(c,690,1120,270);M['handl'] and (ln(c,[(M['sh'][0]-.0,M['sh'][1]),M['handl']],.1) if 0 else None)
        b=P_(c,160,H_,B,t,look=.6,smile=.3,brow=1.4,blush=1.2,glowh=1);a=P_(c,460,H_,A,t,look=mix(.7,-.75,g),smile=mix(-.05,.5,g),mouth_o=.5*(1-g),brow=1.5,blush=1.2,glowh=1,hl=(-.055,.33),hr=mix((.14,.02),(.055,.33),g),br=1)
        if g>0: p=[(780-90*0,760),(560,690),(340,690),(200,780)];n=curve((800,740),(235,770),-60);f=n[:max(2,int(len(n)*ss(l+1.9,l+2.5,u))+1)];ln(c,f,11,DEEP);e=ss(l+2.4,l+2.6,u);e>0 and ln(c,[(282,736),(235,770),(290,798)],11,DEEP)
    def five():
        q=m+1.15;g=ss(q+.6,q+1.1,u);rr(c,585,GY-720,330,718,8);O(c,PALE,10);X=mix(760,715,g);b=P_(c,X,H_+20,B,t,look=-.7,smile=mix(.15,.68,g),brow=1.5,blush=mix(.9,1.5,g),glowh=1,hl=mix((-.055,.33),(-.17,.17),g),hr=(.055,.33),bl=-1);c.new_path();c.move_to(915,GY-720);c.line_to(1030,GY-752);c.line_to(1030,GY+30);c.line_to(915,GY-2);c.close_path();O(c,(1,1,1),9)
        a=P_(c,mix(300,478,g),H_+20,A,t,look=.7,smile=mix(.25,.66,g),brow=1.4,blush=1.4,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.17,.17),g),br=1)
        yel(c,1,110,GY-44+0*t,.62,(1,1,1)) if 0 else None
        thread(c,a['heart'],b['heart'],70,g,t,n=g);say(c,350,735,['I just wanted','to see you.'],60,u,q-.1,1,mix(-20,90,g),ROSE);g>.5 and heart(c,760,600+8*math.sin(t*3),44*g,DEEP)
    seq(c,u,[k-.1,k+3.65,l-.1,m-.1],[one,two,three,four,five])

for _n in 'p_cheese h_ham firstnews lemon envelope dump tired skiplemon'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
