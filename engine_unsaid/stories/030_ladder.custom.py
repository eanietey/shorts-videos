# film 030: the ladder, the karaoke and the doorbell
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
def ladder(c,x0,y0,x1,y1,w=58,n=8,col=ROSE):   # from one end to the other
    L_=math.hypot(x1-x0,y1-y0);c.save();c.translate(x0,y0);c.rotate(math.atan2(y1-y0,x1-x0))
    for i in range(n): X=L_*(i+.5)/n;rr(c,X-8,-w/2,16,w,5);O(c,(1,1,1),5)
    for q in(-1,1): rr(c,0,q*w/2-11,L_,22,9);O(c,col,6)
    c.restore()
def fdoor(c,x,w=230,h=600,open_=0,inside=None,num='7'):   # a front door; open_ swings it to the right
    rr(c,x-18,GY-h-18,w+36,h+16,8);O(c,(1,1,1),8);c.save();c.new_path();c.rectangle(x,GY-h,w,h-2);c.clip();c.new_path();c.rectangle(x,GY-h,w,h-2);O(c,PALE if open_ else (1,1,1),4);inside and inside();c.restore()
    z=1-.80*open_;c.save();c.translate(x+w,0);c.scale(z,1);c.translate(-w,0);rr(c,0,GY-h,w,h-2,6);O(c,ROSE,8);txt(c,num,w/2,GY-h*.72,84,INKL,1,'Uns Sans');rr(c,w/2-46,GY-h*.52,92,20,8);O(c,(1,1,1),6);c.new_path();c.arc(28,GY-h*.42,12,0,7);O(c,(1,1,1),5);c.restore()
def bell(c,x,y,s,p=0):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-34,-56,68,112,16);O(c,(1,1,1),7);c.new_path();c.arc(0,0,20*(1-.15*p),0,7);O(c,DEEP,6);c.restore()
def holdl(c,X,H,t,x0,x1,y,P=B,hx=.10,**k):   # somebody carrying a ladder flat, at the hip side
    b=P_(c,X,H,P,t,hl=(-.055,.33),hr=to(X,H,(X+hx*H,y)),br=1,**k);ladder(c,x0,y,x1,y+k.get('q',0));over(c,b,X,H,to(X,H,(X+hx*H,y)),1);return b
def h_ladder(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;ar=ss(k-.3,k+.4,u)
    fdoor(c,770);
    if u<k-.05:
        w=ss(-.6,1.7,u);bump=math.exp(-max(0,u-1.75)*5)*(u>1.75);X=mix(215,395,w)-46*bump;st=math.sin(u*10)*(1-ss(1.6,1.8,u));y=GY-330+8*abs(st)
        bell(c,700,GY-440,.8)
        b=P_(c,X,H_,B,t,look=.75,lookv=.1,smile=mix(.25,-.1,ss(1.7,1.9,u)),brow=1.1,blush=.8,glowh=1,fl=.10*st,fr=-.10*st,lean=.03,hl=(-.02,.23),hr=(.12,.23),br=1)
        an=.03*st-.02*bump;c.save();c.translate(X,y);c.rotate(an);ladder(c,-470,0,356,0,58,10);c.restore()
        for h_ in((.12,.17),): over(c,b,X,H_,to(X,H_,(X+70,y)),1)
        if bump>.15: rays(c,X+366+46*bump*0,y,30,74,5,1,DEEP,8,-2.0,2.0)
    else:
        near=ss(k+1.3,k+1.7,u);sh_=.012*math.sin(t*34)*near*(u<l);bk=ss(l-.2,l+.2,u);X=470
        ladder(c,250,GY-6,250,GY-720,62,9);sc=1+.35*near*(1-bk);bell(c,700,GY-440,.8*sc)
        g=mix((.055,.33),(.27+sh_,-.03),near*(1-bk))
        b=P_(c,X,H_,B,t,look=mix(-.6,.75,ss(k+.9,k+1.2,u)),lookv=.05,smile=-.2,brow=1.3,blush=1,glowh=1,hl=mix((-.24,.06),(-.24,.06),0),hr=g,bl=-1,br=1)
        if near>.5 and u<l: X_,Y=b['head'];[ln(c,[(X_-92,Y-30+i*44),(X_-120,Y-40+i*50)],7,DEEP) for i in(0,1)];rays(c,700,GY-440,72,100,8,1,DEEP,7,0,5.5)
        if u>l:
            for i in range(4): pop(c,400+i*130,680,E_(l+2.1+i*.18,u)*(1+(.10*math.sin(t*7) if i==3 and u>l+3.4 else 0)),lambda i=i:(c.new_path(),c.arc(0,0,50,0,7),O(c,ROSE if i<3 else DEEP,7),txt(c,str(i+1),0,21,58,INKL,1,'Uns Sans')))
def mic(c,x,y,rot=0): c.save();c.translate(x,y);c.rotate(rot);ln(c,[(0,34),(0,0)],16);c.new_path();c.arc(0,-14,22,0,7);O(c,ROSE,6);c.restore()
def note(c,x,y,s,col=INKL): c.save();c.translate(x,y);c.scale(s,s);ln(c,[(14,0),(14,-60),(44,-48)],8,col);c.save();c.scale(1.2,.85);c.new_path();c.arc(0,2,14,0,7);c.restore();c.set_source_rgb(*col);c.fill();c.restore()
def shoe_(c,x,y,s,f=1): c.save();c.translate(x,y);c.scale(s*f,s);c.new_path();c.move_to(-50,0);c.line_to(-50,-62);c.line_to(-10,-62);c.curve_to(-2,-30,50,-34,58,0);c.close_path();O(c,DEEP,6);c.restore()
def karaoke(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600
    def one():
        w=.03*math.sin(t*10)*ss(.7,.9,u);b=P_(c,360,H_,B,t,look=.7,smile=.4,brow=.8,blush=.4,hl=(-.055,.33),hr=mix((.055,.33),(.265,.13+w),ss(.4,.8,u)),br=1);g=P_(c,705,H_,G(1),t,look=-.7,smile=.35,brow=.8,hl=mix((-.055,.33),(-.265,.13+w),ss(.4,.8,u)),hr=(.055,.33),bl=-1)
        q=E_(1.0,u);x,y=b['sh'];pop(c,x+4,y+92,q*.9,lambda:(rr(c,-66,-40,132,80,8),O(c,(1,1,1),6),c.new_path(),c.rectangle(-63,-37,126,24),O(c,ROSE,3),txt(c,'today',0,24,38,INKL,1,'Uns Ital')));say(c,705,710,['nice to meet you.'],50,u,1.1,1,0)
    def st(v):   # the night nobody talks about; v = seconds
        rr(c,470,GY-120,480,118,10);O(c,PALE,8);[(c.new_path(),c.arc(520+i*76,GY-60,14,0,7),O(c,ROSE if (int(t*4)+i)%2 else (1,1,1),5)) for i in range(6)]
        z=math.sin(t*7);c.save();c.translate(0,-120);b=P_(c,700,H_*.98,B,t,look=-.3,lookv=-.5,smile=.1,mouth_o=1.7+.4*z,brow=1.3,blush=1,lids=.95,lean=-.05,tilt=-.12+.05*z,hl=(-.115,-.045),hr=(.26,-.17+.02*z),bl=-1,br=1);x,y=b['handl'];c.restore();mic(c,x+10,y-128,.5)
        for i in range(4): e=(t*.55+i/4)%1;note(c,560-150*e+30*math.sin(i*3),800-150*e+40*math.sin(e*6+i),.9*math.sin(e*3.14)+.02,DEEP if i%2 else INKL)
    def two(): st(0);tag(c,250,680,'karaoke, 2019',E_(k+.5,u),-.06,54);g=P_(c,190,H_*.9,G(3),t,look=-.5,smile=.2,brow=.6)
    def three():
        st(0);z=math.sin(t*7);a=P_(c,250,H_,A,t,look=.55,lookv=-.2,smile=.1,mouth_o=1.3+.4*z if u>l+1.7 else .0,brow=1.2,blush=1,glowh=1,tilt=.05*z,hl=(-.05,.25),hr=(.15,.10),bl=1,br=1);x,y=a['hand'];shoe_(c,x+18,y+6,.9);shoe_(c,x+30,y-44,.9);over(c,a,250,H_,(.15,.10),1);fist(c,(x,y))
        tag(c,250,700,'verse two',E_(l+2.0,u),-.05,56)
    c2=l-.12
    seq(c,u,[k-.1,c2],[one,two,three])
def cloudq(c,x,y,w,h,e,side,draw):   # a thought, with its small bubbles
    def f():
        rr(c,-w/2,-h/2,w,h,h*.40);O(c,(1,1,1),7);[(c.new_path(),c.arc(side*w*.12*(1-i*.5),h/2+26+i*34,16-i*6,0,7),O(c,(1,1,1),5)) for i in(0,1)];draw()
    pop(c,x,y,e,f)
def fhead(c,x,y,R,P,t,mood=0,shades=0):   # just a head; mood -1 angry, 1 happy
    c.save();c.translate(x,y);
    if P is A: c.new_path();c.move_to(0,-R*1.10);c.curve_to(R*1.0,-R*1.12,R*1.22,-R*.35,R*1.16,R*.35);c.line_to(R*1.18,R*1.35);c.line_to(-R*1.18,R*1.35);c.line_to(-R*1.16,R*.35);c.curve_to(-R*1.22,-R*.35,-R*1.0,-R*1.12,0,-R*1.10);c.close_path();O(c,INKL,3)
    c.new_path();c.arc(0,0,R,0,7);O(c,(1,1,1),7);c.save();c.new_path();c.arc(0,0,R-1,0,7);c.clip();c.new_path()
    if P is A: c.move_to(-R*1.2,R*.2);c.curve_to(-R*.9,-R*.3,-R*.4,-R*.55,0,-R*.75);c.curve_to(R*.4,-R*.55,R*.9,-R*.3,R*1.2,R*.2)
    else: c.move_to(-R*1.2,-R*.15);c.curve_to(-R*.9,-R*.3,-R*.8,-R*.5,-R*.6,-R*.56);c.line_to(R*.6,-R*.56);c.curve_to(R*.8,-R*.5,R*.9,-R*.3,R*1.2,-R*.15)
    c.line_to(R*1.2,-R*1.3);c.line_to(-R*1.2,-R*1.3);c.close_path();O(c,INKL,2);c.restore()
    if shades:
        ln(c,[(-R*.9,-R*.05),(R*.9,-R*.05)],7);[(rr(c,q*R*.36-R*.27,-R*.10,R*.54,R*.36,R*.12),O(c,INKL,3)) for q in(-1,1)]
    else:
        for q in(-1,1):
            c.new_path();c.arc(q*R*.33,R*.10,R*.09,0,7);c.set_source_rgb(*INKL);c.fill()
            if mood<0: ln(c,[(q*R*.14,-R*.10),(q*R*.52,-R*.32)],8)
    s=R*.20*mood;bz(c,(-R*.28,R*.52-s*.5),(-R*.1,R*.52+s),(R*.1,R*.52+s),(R*.28,R*.52-s*.5),8);c.restore()
def star(c,x,y,r,col=DEEP,rot=0): c.new_path();[c.line_to(x+math.sin(rot+i*.6283)*(r if i%2==0 else r*.45),y-math.cos(rot+i*.6283)*(r if i%2==0 else r*.45)) for i in range(10)];c.close_path();O(c,col,5)
def silence(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=570;x,y=540,GY-300
    b=P_(c,170,H_,B,t,look=.65,lookv=mix(0,-.3,ss(k,k+.4,u)),smile=mix(.05,-.25,ss(k+1.2,k+1.6,u)),brow=1.1,blush=.5,glowh=.8,hl=(-.055,.33),hr=(.055,.33));a=P_(c,910,H_,A,t,look=-.65,lookv=mix(0,-.3,ss(l,l+.4,u)),smile=.0,brow=1.1,blush=.5,glowh=.8,hl=(-.055,.33),hr=(.055,.33))
    s=1+.03*math.sin(t*2.5);pop(c,x,y,E_(.1,u)*s,lambda:(rr(c,-170,-92,340,170,60),O(c,(1,1,1),8),c.new_path(),c.move_to(-26,76),c.line_to(30,76),c.line_to(0,120),c.close_path(),O(c,(1,1,1),8),c.new_path(),c.rectangle(-22,58,48,24),c.set_source_rgb(*PAPER),c.fill(),[(c.new_path(),c.arc(-60+i*60,-6,13,0,7),c.set_source_rgb(*SOFT),c.fill()) for i in range(3)]))
    # a cobweb on the silence
    e=ss(.5,1.3,u)
    if e>0: X,Y=x+168,y-90;[ln(c,[(X,Y),(X-math.cos(q)*110*e,Y+math.sin(q)*110*e)],4,SOFT) for q in(.05,.55,1.05,1.5)];[c.new_path() or [c.line_to(X-math.cos(q)*r*e,Y+math.sin(q)*r*e) for q in(.05,.3,.55,.8,1.05,1.3,1.5)] and (c.set_line_width(4),c.set_source_rgb(*SOFT),c.stroke()) for r in(40,72,102)];yy=Y+110+60*e+10*math.sin(t*2);ln(c,[(X-30,Y+30),(X-30,yy)],3,SOFT);c.new_path();c.arc(X-30,yy,14,0,7);O(c,INKL,2);[ln(c,[(X-30,yy),(X-30+q*30,yy+r)],4) for q in(-1,1) for r in(-14,4,20)]
    def ang(): fhead(c,0,16,66,A,t,-1);[ (ln(c,[(q*120-14,-30),(q*120+14,-46)],8,DEEP),ln(c,[(q*120-14,-4),(q*120+14,-20)],8,DEEP)) for q in(-1,1)]
    cloudq(c,270,645,340,230,E_(k+.7,u),-1,ang)
    def fam():
        f=ss(l+2.4,l+2.8,u)
        if f<.5: fhead(c,-60,10,58,B,t,0);[(rr(c,40,-70+i*46,100,30,6),O(c,ROSE if i%2 else (1,1,1),5)) for i in range(4)]
        else:
            fhead(c,0,18,64,B,t,1,1);star(c,-120,-20,34*f,DEEP,.2*math.sin(t*3));star(c,120,-20,34*f,DEEP,-.2*math.sin(t*3));star(c,0,-84,22*f,ROSE)
    cloudq(c,810,645,350,230,E_(l+.5,u),1,fam);tag(c,860,880 if 0 else 850,'busy',E_(l+1.5,u)*(1-ss(l+2.3,l+2.5,u))*0,0)
def paperroll(c,x,y0,n,t):   # a very long message, coming out of a phone and along the floor
    w=250;yb=GY-26;c.new_path();c.move_to(x-w/2,y0);ye=min(yb,y0+n);c.line_to(x-w/2,ye);c.line_to(x+w/2,ye);c.line_to(x+w/2,y0);c.close_path();O(c,(1,1,1),7);ex=max(0,n-(yb-y0))
    if ex>0: c.new_path();c.move_to(x-w/2,yb-20);c.curve_to(x-w/2,yb+16,x-w/2+20,yb+22,x-w/2+50,yb+22);c.line_to(x+w/2+ex,yb+22);c.curve_to(x+w/2+ex+36,yb+22,x+w/2+ex+36,yb-36,x+w/2+ex,yb-34);c.line_to(x+w/2+ex-6,yb-6);c.line_to(x+w/2,yb-6);c.line_to(x+w/2,yb-20);c.close_path();O(c,PALE,6)
    return ye
def scroll(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600
    def one():
        n=mix(60,120,ss(0,1,u))+mix(0,780,ss(k-.2,k+2.6,u));x=600;ye=paperroll(c,x,820,n,t)
        c.save();c.new_path();c.rectangle(x-122,824,244,max(1,ye-826));c.clip();off=0
        # what it says
        def clouds(X,Y): c.new_path();c.arc(X-24,Y,24,1.57,4.7);c.arc(X,Y-18,28,3.4,6.0);c.arc(X+30,Y,24,4.7,7.85);c.close_path();O(c,ROSE,5)
        clouds(x-60,884);[ln(c,[(x-4,868+i*24),(x+90,868+i*24)],7,SOFT) for i in range(2)]
        for i,s in enumerate(('sorry (a)','sorry (b)','sorry (c)')): txt(c,s,x-100,985+i*92,52,INKL,1,'Uns Ital','l');ln(c,[(x-100,1016+i*92),(x+60+20*i,1016+i*92)],7,SOFT)
        c.restore();rr(c,x-160,650,320,190,26);O(c,INKL,5);rr(c,x-140,668,280,150,12);O(c,ROSE,4);v=int(min(9,1+max(0,(u-.6))*5));txt(c,'version %d'%v,x,762,58,INKL,1,'Uns Sans')
        w=math.sin(t*14)*.012;b=P_(c,265,H_,B,t,look=.7,lookv=mix(-.2,.3,ss(k,k+1,u)),smile=-.1,brow=1.2,blush=.8,glowh=1,hl=(-.055,.33),hr=(.29,-.06+w),br=1)
    def two():
        g=ss(l+1.8,l+2.2,u);b=P_(c,250,H_,B,t,look=.7,lookv=-.1,smile=mix(.05,.6,g),brow=1.1,blush=1,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.20,.02),ss(l+.3,l+.7,u)),br=1)
        def bub(): rr(c,-190,-120,380,220,80);O(c,ROSE,10);c.new_path();c.move_to(-110,92);c.line_to(-60,92);c.line_to(-140,150);c.close_path();O(c,ROSE,8);c.new_path();c.rectangle(-116,76,70,18);c.set_source_rgb(*ROSE);c.fill();txt(c,'hey',0,40,150,INKL,1,'Uns Sans')
        pop(c,690,930,E_(l+.5,u,.5)*(1+.03*math.sin(t*4)),bub);rays(c,690,920,250,296,12,g,DEEP,9,0,5.76);tag(c,690,650,'version 1',E_(l+.1,u),-.04,58,(1,1,1))
    seq(c,u,[l-.1],[one,two])
def ktable(c,x,f=1): rr(c,x-120,GY-215,240,22,8);O(c,(1,1,1),7);[ln(c,[(x+q*90,GY-193),(x+q*90,GY-4)],13) for q in(-1,1)]
def kitch(c,x0,w): 
    rr(c,x0,560,w,GY-562,14);O(c,(1,1,1),9);ln(c,[(x0+w*.62,564),(x0+w*.62,640)],6);c.new_path();c.move_to(x0+w*.62-60,690);c.curve_to(x0+w*.62-50,630,x0+w*.62+50,630,x0+w*.62+60,690);c.close_path();O(c,ROSE,7)
def draft(c,x,y,s,e,t,r=0):
    def f(): dash(c);rr(c,-110,-62,220,118,46);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(7);c.set_source_rgb(*DEEP);c.stroke();dash(c,0);txt(c,s,0,18,64,INKL,1,'Uns Sans')
    pop(c,x,y,e*(1+.03*math.sin(t*3+x)),f,r)
def sitp(c,x,H,P,t,f=1,**k):
    rr(c,x-60,GY-.235*H+8,120,24,8);O(c,PALE,7);[ln(c,[(x+q*46,GY-.235*H+32),(x+q*46,GY-4)],13) for q in(-1,1)];o=(P_ if f>0 else flip)(c,x,H,P,t,sit=1,**k);return o
def kitchens2(c,u,t,at,d):
    k=at(1);l=at(2);H_=560
    def one():
        floor(c,GY);kitch(c,90,900);ktable(c,690);w=.02*math.sin(t*6);a=sitp(c,400,H_*1.05,A,t,1,look=.6,lookv=.35,smile=-.05,brow=1.1,blush=.8,glowh=1,hl=(.12,.19),hr=(.17,.11+w),bl=1,br=1);x,y=a['hand'];ph(c,x+14,y-30,.15,1.0);fist(c,(x,y));cup(c,740,GY-216,64,(.97,.95,.99),1,t)
        draft(c,640,820,'hey',E_(.8,u)*(1-.12*max(0,math.sin(t*4))),t)
    def two():
        floor(c,GY);s=ss(k+2.6,k+3.3,u)
        for i in range(10):
            X=150+(i%5)*195;Y=760+(i//5)*300;go=i in(1,4,7);e=E_(k+.1+i*.13,u);q=ss(k+3.2+.15*i*.5,k+4.6+.15*i*.5,u) if go else 0;y=Y-520*q*q
            col=(1,1,1) if not go or q==0 else ROSE
            def f(i=i,go=go,q=q): rr(c,-72,-48,144,96,8);O(c,ROSE if go and u>k+3.1 else (1,1,1),7);ln(c,[(-68,-42),(0,12),(68,-42)],6);go and u>k+3.1 and [wing_(c,qq,t) for qq in(-1,1)]
            if y>600 or not go: pop(c,X,y,e*(1-ss(.55,.8,q)),f,.04*math.sin(t*2+i))
            if not go and u>k+2.4: ln(c,[(X-40,Y+82),(X+40,Y+82)],9,SOFT);
        tag(c,540,GY-120,'sent: fewer than 1 in 3',E_(k+3.6,u),-.02,58)
    def three():
        floor(c,GY);kitch(c,40,480);kitch(c,560,480);g=ss(l+1.4,l+1.9,u)
        b=sitp(c,170,H_*.98,B,t,1,look=.6,lookv=.35,smile=.05,brow=1.1,blush=.8,glowh=1,hl=(.10,.19),hr=(.16,.11),bl=1,br=1);x,y=b['hand'];ph(c,x+12,y-28,.15,.9);fist(c,(x,y));a=sitp(c,910,H_*.98,A,t,-1,look=.6,lookv=.35,smile=.05,brow=1.1,blush=.8,glowh=1,hl=(.10,.19),hr=(.16,.11),bl=1,br=1);x,y=a['hand'];ph(c,x-12,y-28,-.15,.9);fist(c,(x,y));ktable2(c,400);ktable2(c,690)
        draft(c,380,900,'hey',E_(l+.3,u),t);draft(c,700,900,'hey',E_(l+1.3,u),t);thread(c,(b['heart'][0]+6,b['heart'][1]),a['heart'],120,g*.99,t,n=g)
    seq(c,u,[k-.1,l-.1],[one,two,three])
def ktable2(c,x): rr(c,x-80,GY-215,160,20,8);O(c,(1,1,1),7);ln(c,[(x,GY-195),(x,GY-6)],14);ln(c,[(x-44,GY-6),(x+44,GY-6)],12)
def wing_(c,q,t): c.save();c.translate(q*74,-20);c.rotate(q*(-.3+.5*math.sin(t*20)));c.scale(q*52,24);c.new_path();c.arc(1,0,1,0,7);c.restore();O(c,(1,1,1),5)
def ring(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=600
    def one():
        s=1.0+2.2;g=ss(s,s+.5,u)
        for i,x in enumerate((70,310,770)):
            if i<2: rr(c,x,GY-540,190,538,6);O(c,(1,1,1),8);rr(c,x+26,GY-500,138,190,6);O(c,PALE,5);rr(c,x+26,GY-270,138,220,6);O(c,PALE,5);c.new_path();c.arc(x+166,GY-290,10,0,7);O(c,(1,1,1),4);tag(c,x+95,GY-420,'closed',E_(.6+i*.3,u),-.05,40,(1,1,1))
        fdoor(c,790,190,540);p=1+.07*math.sin(t*5)*g;g>0 and heart(c,885,GY-630,46*p*g,DEEP);g>0 and rays(c,885,GY-630,64,92,8,g,DEEP,7,0,5.5)
        b=P_(c,645,H_*.92,B,t,look=mix(-.7,.7,ss(s-.3,s+.1,u)),smile=mix(.05,.45,g),brow=1.1,blush=.9,glowh=1,hl=(-.055,.33),hr=(.055,.33))
    def two():
        o=ss(k+.15,k+.6,u);ladder(c,130,GY-6,130,GY-720,62,9);g=ss(k+2.5,k+2.9,u)
        def ins(): pass
        fdoor(c,690,300,640,o,ins);a=o>.3 and P_(c,820,H_,A,t,look=-.65,smile=mix(.0,.3,g),brow=1.3,blush=1,glowh=g+.01,hl=(-.055,.33),hr=(.055,.33))
        b=P_(c,330,H_,B,t,look=.7,smile=mix(.1,.5,g),brow=1.2,blush=1.1,glowh=1,hl=(-.27,.05),hr=(.055,.33),bl=-1)
        say(c,400,770,['still got','your ladder.'],54,u,k+.7,1-ss(k+2.2,k+2.35,u),-50);say(c,400,770,['and I’ve','missed you.'],56,u,k+2.45,1,-50,ROSE)
        if g>0 and o>.3: thread(c,b['heart'],a['heart'],60,g,t,n=g)
    def three():
        g=ss(l+2.4,l+2.9,u);j=8*math.sin(t*3);b=P_(c,170,H_,B,t,look=.7,smile=mix(.25,.62,g),brow=1,blush=1,glowh=1,hl=(-.055,.33),hr=(.13,.19),br=1);a=P_(c,910,H_,A,t,look=-.7,lookv=0,smile=mix(.05,.64,g),brow=mix(1.3,1,g),blush=1,glowh=mix(.3,1,g),hl=(-.13,.19),hr=(.055,.33),bl=-1)
        y=b['hand'][1]+2*j*0;ladder(c,205,y,875,y,60,14);over(c,b,170,H_,(.13,.17),1);over(c,a,910,H_,(-.13,.17),-1)
        if g<.6: cloudq(c,800,690,250,150,E_(l+.2,u)*(1-g),1,lambda:[(c.new_path(),c.arc(-56+i*56,0+8*math.sin(t*5-i),13,0,7),c.set_source_rgb(*DEEP),c.fill()) for i in range(3)])
        else: say(c,790,700,['two YEARS?'],56,u,l+2.75,1,60,ROSE)
    def four():
        q=m+1.45;p=ss(q-.12,q,u)*(1-ss(q+.12,q+.3,u));e=mix(140,0,ss(m+.3,q-.05,u))
        bell(c,640,900,3.1,p);r=ss(q,q+.3,u);rays(c,640,900,240,310,14,r,DEEP,11,0,5.83);tag(c,250,660,'ding!',E_(q+.05,u),-.10,86)
        x,y=mix(452,574,1-e/140),930;ln(c,[(-20,1210),(200,1120),(x-120,y+66)],34);c.new_path();c.arc(x-104,y+58,50,0,7);O(c,INKL,4);ln(c,[(x-96,y+40),(x,y-20)],30);
    seq(c,u,[k-.1,l-.1,m-.1],[one,two,three,four])
for _n in 'h_ladder karaoke silence scroll kitchens2 ring'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
def p_text(c,u,t,at,d):   # the viewer's problem: typed, deleted, never sent
    floor(c,GY);H_=640;X=250;s_='hey, stranger';n=int(round(len(s_)*(ss(.1,1.2,u)-ss(1.7,2.5,u))));dl=ss(1.6,2.0,u)
    b=P_(c,X,H_,B,t,look=.6,lookv=.5,smile=mix(.25,-.3,dl),brow=1.2,blush=.8,glowh=1,hl=(-.055,.33),hr=(.13,.12),br=1);ph(c,b['hand'][0]+16,b['hand'][1]-30,.12,.95);fist(c,b['hand'])
    x0,y0,w,h=520,650,420,790;rr(c,x0,y0,w,h,54);O(c,(1,1,1),10);ln(c,[(x0+160,y0+34),(x0+260,y0+34)],8)
    c.new_path();c.arc(x0+w/2,y0+110,44,0,7);O(c,ROSE,6);heart(c,x0+w/2,y0+110,20,DEEP)
    txt(c,'2 years ago',x0+w/2,y0+215,36,INKL,1,'Uns Sans');tx(c,x0+165,y0+290,'see you soon!',36,1,(1,1,1));tx(c,x0+300,y0+385,'yes!',36,1,ROSE)
    rr(c,x0+24,y0+h-250,w-48,96,46);O(c,(1,1,1),6);q=s_[:n];txt(c,q,x0+56,y0+h-187,44,INKL,1,'Uns Sans','l')
    if (t*2.2)%1<.6: z=x0+60+tw(c,q,44,'Uns Sans');ln(c,[(z,y0+h-226),(z,y0+h-178)],5,DEEP)
    c.new_path();c.arc(x0+w-80,y0+h-88,38,0,7);O(c,mix(PALE,ROSE,min(1,n/6)),6);ln(c,[(x0+w-94,y0+h-88),(x0+w-66,y0+h-88)],6);ln(c,[(x0+w-78,y0+h-100),(x0+w-66,y0+h-88),(x0+w-78,y0+h-76)],6)
SC['p_text']=p_text;SKY['p_text']=SKY['hook']
