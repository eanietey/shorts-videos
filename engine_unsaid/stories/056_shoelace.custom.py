# film 056: 11:58 and the shoelace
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
def wing(c,x,y,s,t,a=1):   # a small kindness, trying to leave unnoticed
    for q in(-1,1): c.save();c.translate(x+q*s*.5,y-s*.1);c.rotate(q*(.4+.35*math.sin(t*22)));c.scale(q*s*.95,s*.42);c.new_path();c.arc(.55,0,.6,0,7);c.restore();O(c,(1,1,1),4)
    heart(c,x,y,s,DEEP,a)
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
def jacket(c,x,y,s,col,hang=1,a=1):   # neck at x,y
    c.save();c.translate(x,y);c.scale(s,s)
    if hang: bz(c,(0,-6),(0,-30),(26,-34),(14,-52),6);ln(c,[(-44,14),(0,-8),(44,14)],6)
    for q in(-1,1): c.new_path();c.move_to(q*40,8);c.line_to(q*74,30);c.line_to(q*92,186);c.line_to(q*62,192);c.line_to(q*46,80);c.close_path();O(c,col,7)
    c.new_path();c.move_to(-22,0);c.line_to(-58,18);c.line_to(-60,214);c.line_to(60,214);c.line_to(58,18);c.line_to(22,0);c.line_to(0,34);c.close_path();O(c,col,7);ln(c,[(0,34),(0,212)],5);[ (c.new_path(),c.arc(13,74+i*48,6,0,7),O(c,(1,1,1),3)) for i in range(3)];[ln(c,[(q*30-12,150),(q*30+12,150)],5) for q in(-1,1)];c.restore()
def worn(c,X,H,col,b,hem=.40):   # a jacket that is on someone
    s=GY-.70*H;W_=.125*H;c.new_path();c.move_to(X-20,s-2);c.line_to(X-.080*H,s+.05*H);c.line_to(X-W_,s+hem*H);c.line_to(X+W_,s+hem*H);c.line_to(X+.080*H,s+.05*H);c.line_to(X+20,s-2);c.close_path();O(c,col,7);ln(c,[(X,s+18),(X,s+hem*H-4)],5);[ (c.new_path(),c.arc(X+15,s+70+i*58,7,0,7),O(c,(1,1,1),3)) for i in range(3)]
def sleeve(c,X,H,hd,bend,col):
    s=(X,GY-.70*H+14);sg=1 if hd[0]>=0 else -1;p=bpts((X+sg*.06*H,s[1]+.02*H),(X+hd[0]*H,GY-.70*H+hd[1]*H),.17*H,bend,.4);ln(c,p[:-2],34);ln(c,p[:-2],23,col);fist(c,p[-1])
def empt(c,x,y,s,e=1):   # an unsaid thing: a speech bubble with nothing in it
    def f(): dash(c);rr(c,-62*s,-42*s,124*s,84*s,30*s);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(6);c.set_source_rgb(*DEEP);c.stroke();dash(c,0);heart(c,0,2,18*s,DEEP)
    pop(c,x,y,e,f)
def trainer(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-90,-30);c.line_to(-84,-110);c.curve_to(-50,-96,-40,-104,-24,-116);c.curve_to(10,-70,50,-64,84,-54);c.curve_to(104,-46,108,-36,106,-26);c.close_path();O(c,ROSE,7);rr(c,-100,-34,214,36,16);O(c,(1,1,1),7);[ln(c,[(-14+i*22,-88+i*14),(-30+i*22,-66+i*12)],6) for i in range(3)];c.restore()

def umb(c,x,y,s,rot=0,op=1):   # x,y = the hand on the stick
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ln(c,[(0,60),(0,-250)],8);bz(c,(0,60),(0,92),(-34,92),(-34,64),8)
    if op: 
        c.new_path();c.move_to(-190,-150);c.curve_to(-170,-330,170,-330,190,-150)
        for i in range(4): a=190-i*95;c.curve_to(a-20,-182,a-75,-182,a-95,-150)
        c.close_path();O(c,DEEP,7);bz(c,(-95,-150),(-80,-220),(-40,-270),(0,-284),5);bz(c,(95,-150),(80,-220),(40,-270),(0,-284),5);ln(c,[(0,-284),(0,-306)],8)
    else: c.new_path();c.move_to(-10,-262);c.line_to(10,-262);c.line_to(34,-40);c.line_to(-34,-40);c.close_path();O(c,DEEP,7);ln(c,[(-28,-90),(28,-90)],5)
    c.restore()
def duck_(c,x,y,s,t,f=1,feet=1):
    c.save();c.translate(x,y+4*math.sin(t*4));c.scale(s*f,s)
    if feet: [ln(c,[(q,-14),(q,0),(q+20,0)],7,DEEP) for q in(-20,22)]
    c.new_path();c.move_to(-120,-104);c.curve_to(-96,-92,-60,-96,-20,-92);c.curve_to(30,-90,20,-120,30,-150);c.curve_to(40,-206,116,-206,120,-150);c.curve_to(122,-112,94,-106,96,-70);c.curve_to(98,-10,30,-10,-10,-12);c.curve_to(-76,-14,-112,-40,-120,-104);c.close_path();O(c,(1,1,1),7)
    c.new_path();c.move_to(116,-160);c.curve_to(150,-160,168,-148,170,-140);c.curve_to(150,-130,130,-130,114,-134);c.close_path();O(c,ROSE,6)
    c.new_path();c.arc(86,-158,7,0,7);c.set_source_rgb(*INKL);c.fill();bz(c,(-60,-70),(-50,-30),(10,-30),(24,-66),6);c.restore()
def key_(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ln(c,[(26,0),(110,0)],13);ln(c,[(84,0),(84,26)],11);ln(c,[(106,0),(106,30)],11);c.new_path();c.arc(0,0,30,0,7);O(c,DEEP,8);c.new_path();c.arc(0,0,11,0,7);O(c,(1,1,1),5);c.restore()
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
    if .12<e<1: q=1-(1-e)**2;rays(c,x,y,r*q*.45,r*q,n,1,mix(col,PAPER,ss(.65,1,e)),8,0,6.2832*(1-1/n))
def lacer(c,x,h,t,P=B,up=0,lean=.72,knot=1,**k):   # sits on a crate and ties a very big shoe
    rr(c,x-78,GY-.235*h+6,156,.235*h-8,8);O(c,PALE,7);ln(c,[(x-74,GY-.12*h),(x+74,GY-.12*h)],5,SOFT)
    w=math.sin(t*9)*(1-up);le=lean*(1-up);b=P_(c,x,h,P,t,sit=1,lean=le,tilt=mix(-.50,0,up),hl=mix((.02+.012*w,.27),(.05,.21),up),hr=mix((.07-.012*w,.27),(.12,.20),up),bl=1,br=1,**k)
    X=x+.27*h;c.save();c.translate(X,GY-2);c.scale(1.05,1.05);trainer(c,0,0,1);c.restore();y=GY-126;z=5*w
    if knot:
        for q in(-1,1): bz(c,(X-34,y+14),(X-34+q*70,y-60-z*q),(X-34+q*96,y+20+z),(X-34,y+16),7,DEEP);bz(c,(X-34,y+14),(X-34+q*24,y+40),(X-34+q*40+z,y+44),(X-34+q*52,y+70),7,DEEP)
        fist(c,(X-34,y+14),9)
    if up<.5: [ (fist(c,b[q])) for q in('hand','handl')]
    return b
def h_lace(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;n=ss(k+.2,k+1.0,u);o=ss(l-.1,l+.3,u)
    b=lacer(c,250,H_,t,look=.8,lookv=mix(.1,-.5,n),smile=mix(.25,.62,n),brow=.8,blush=.9,glowh=1)
    hat(c,b,ROSE,1,.25)
    st=math.sin(u*9)*.03*(1-n);a=P_(c,mix(905,860,n),H_,A,t,look=mix(.5*math.sin(u*2.4),-.75,n),lookv=.2*n,smile=mix(.05,.62,n),brow=.7,blush=mix(.3,.9,n),glowh=n,hl=(-.055,.33),hr=(.055,.33),fl=-.042-st,fr=.042+st);hat(c,a,(1,1,1))
    e=1-o
    if e>.03:
        def ck(): clockf(c,0,0,128,11,58);txt(c,'11:58',0,196,52,INKL,1,'Uns Sans')
        pop(c,560,740,e*(1+.02*math.sin(t*12)),ck)
        for i in range(3):   # one bow for every time
            q=back(.05+i*.62,.4+i*.62,u) if u>.05+i*.62 else 0;pop(c,150+i*96,752,q*e,lambda:([bz(c,(0,0),(s*50,-44),(s*62,26),(0,2),8,DEEP) for s in(-1,1)],[bz(c,(0,0),(s*14,24),(s*22,30),(s*26,48),8,DEEP) for s in(-1,1)],fist(c,(0,0),9)))
    if n>.05 and u<l: thread(c,b['heart'],a['heart'],90,n*(1-o),t,n=n)
    m=l+4.1
    for i in range(5):
        q=back(l+.3+i*.2,l+.7+i*.2,u) if u>l+.3+i*.2 else 0;j=ss(m-.2,m+.4,u) if i==4 else 0
        def f(i=i,j=j):
            c.new_path();c.move_to(-52,58);c.line_to(0,-74);c.line_to(52,58);c.curve_to(20,72,-20,72,-52,58);c.close_path()
            if j>.4: dash(c);c.set_source_rgb(*DEEP);c.set_line_width(7);c.stroke();dash(c,0);txt(c,'?',0,44,70,DEEP,1,'Uns Sans')
            else: O(c,ROSE if i%2==0 else (1,1,1),7);c.new_path();c.arc(0,-80,14,0,7);O(c,DEEP,4)
        pop(c,190+i*175,612+(8*math.sin(t*5) if j>.4 else 0),q*.74,f)
def pumpk(c,x,y,s,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    for w in(132,88,40): c.save();c.scale(w/100,.92);c.new_path();c.arc(0,0,100,0,7);c.restore();O(c,ROSE,7)
    bz(c,(0,-90),(4,-120),(16,-130),(34,-134),14);[ (c.new_path(),c.move_to(q*52-20,-14),c.line_to(q*52,-44),c.line_to(q*52+20,-14),c.close_path(),O(c,INKL,3)) for q in(-1,1)]
    c.new_path();c.move_to(-66,22);c.curve_to(-30,48,30,48,66,22);c.curve_to(36,78,-36,78,-66,22);c.close_path();O(c,INKL,3);c.new_path();c.rectangle(-14,32,24,16);O(c,(1,1,1),2);c.restore()
def leaf(c,x,y,r,s=1): c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.new_path();c.move_to(-26,0);c.curve_to(-8,-22,14,-18,28,0);c.curve_to(14,18,-8,22,-26,0);c.close_path();O(c,ROSE,5);ln(c,[(-38,0),(14,0)],4);c.restore()
def pumpkin(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;w=1-ss(.2,1.1,u);st=math.sin(u*10)*.03*w;g=ss(l+1.2,l+1.6,u)
    for i in range(9): y=((i*.37+t*.13)%1);leaf(c,60+i*122+40*math.sin(t*1.3+i),600+y*760,t*1.1+i,.9)
    a=P_(c,830,H_,A,t,look=-.75,lookv=.35*g,smile=mix(.3,.6,g),brow=mix(.4,1.1,g),blush=.6,glowh=0,hl=(-.055,.33),hr=(.055,.33))
    X=mix(60,330,1-w);b=P_(c,X,H_,B,t,look=mix(.8,-.5+1.2*(math.sin(u*2)>0),ss(k+.3,k+.5,u)*(1-ss(l-.2,l,u))) ,lookv=-.2,smile=.5,brow=.9,blush=1,glowh=1,hl=(-.15,.20),hr=(.15,.20),bl=1,br=-1,fl=-.042-st,fr=.042+st)
    s=1+.10*g+.03*math.sin(t*9)*g;pumpk(c,X,GY-.42*H_,.80*s);[over(c,b,X,H_,(q*.150,.21),-q) for q in(-1,1)]
    say(c,470,690,['any plans for','New Year’s?'],52,u,k,1-ss(l-.15,l+.05,u),-50)
    if g>0: rays(c,X,GY-.42*H_,140,180,9,g,DEEP,8,-3.0,-.14) if 0 else None
    def cal(): rr(c,-170,-110,340,220,16);O(c,(1,1,1),8);c.save();rr(c,-170,-110,340,220,16);c.clip();c.new_path();c.rectangle(-170,-110,340,62);O(c,ROSE,6);c.restore();txt(c,'OCTOBER',0,40,64,INKL,1,'Uns Sans')
    pop(c,585,655,E_(l+.45,u)*.88,cal,-.05)
def stone(c,x,y,r,i): c.save();c.translate(x,y);c.rotate(i*1.3);c.scale(1,.74);c.new_path();c.arc(0,0,r,0,7);c.restore();O(c,((1,1,1),PALE,ROSE)[i%3],5)
def gravel(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;more=ss(l+1.7,l+2.1,u);U_=G(4);talk=u>k+.4 and u<l+1.6
    sofa(c,130,720,H_)
    b=P_(c,265,H_,B,t,sit=1,look=mix(.45,.8,more),lookv=0,smile=mix(-.05,.62,more),brow=mix(-.2,.9,more),lids=mix(.45,0,more),blush=.6,glowh=1,hl=(.05,.21),hr=mix((.12,.20),(.12,-.10),more),bl=1,br=1);hat(c,b,ROSE)
    m=flip(c,590,H_,U_,t,sit=1,look=.6,smile=.5,brow=.8,mouth_o=(.5+.5*math.sin(t*15)) if talk else 0,hl=(.05,.21),hr=(.15+.02*math.sin(t*6),.04+.04*math.sin(t*8)),bl=1,br=1);hat(c,m,(1,1,1))
    N=int(max(0,(u-k)*5.5)) if u>k else 0;r0=random.Random(4)
    for i in range(min(46,N)):   # his words fall down as little stones
        row=0;j=i
        while j>=12-row: j-=12-row;row+=1
        x=330+(j-(11-row)/2)*48+r0.uniform(-7,7);y=GY-17-row*30;e=min(1,(u-k-i/5.5)/.5);y=mix(860,y,e*e);x=mix(430,x,e**1.5);stone(c,x,y,22,i)
    if N>0 and u<l+1.6 or more>0: pass
    say(c,520,690,['now, gravel…'],54,u,k+.9,1-ss(l-.1,l+.1,u),40)
    ap=ss(l-.2,l+.4,u);a=P_(c,mix(1250,900,ap),H_+20,A,t,look=-.75,smile=mix(.05,.5,more),brow=1,blush=.7,glowh=0,hl=(-.10,.12),hr=(.055,.33),bl=-1)
    if ap>0: key_(c,a['handl'][0]-6,a['handl'][1]+16,.6,1.5)
    say(c,760,690,['home?'],56,u,l+.3,1-ss(l+1.5,l+1.7,u),60);say(c,340,690,['no, no. more gravel.'],54,u,l+1.8,1,-60,ROSE)
def chairf(c,x,h=430,w=170): [ln(c,[(x+q*w/2,GY-h),(x+q*w/2,GY-4)],14) for q in(-1,1)];rr(c,x-w/2,GY-h,w,40,8);O(c,(1,1,1),7);rr(c,x-w/2-12,GY-.235*620,w+24,26,8);O(c,PALE,7)
def chairguard(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;X=540;g=ss(l+1.9,l+2.3,u)
    chairf(c,X);jacket(c,X,GY-452,1.22,DEEP,0)
    rr(c,120,GY-.235*H_+6,190,24,8);O(c,PALE,7);[ln(c,[(q,GY-.235*H_+30),(q,GY-4)],14) for q in(140,290)]
    b=P_(c,205,H_,B,t,sit=1,look=mix(.7,.8,g),smile=mix(.25,.62,g),brow=mix(.2,.9,g),blush=.8,glowh=1,hl=(.05,.21),hr=(.255,.08) ,bl=1,br=1);fist(c,b['hand'])
    ga=ss(k-.3,k+.4,u);gb=ss(l-.2,l+.6,u);P_(c,mix(1200,880,ga)+420*gb,H_,G(1),t,look=-.7,smile=.1,brow=1,hl=mix((-.055,.33),(-.19,.05),ga*(1-gb)),hr=(.055,.33),bl=-1)
    say(c,800,690,['is this taken?'],52,u,k+.2,1-ss(k+1.4,k+1.6,u),40);say(c,330,690,['yes.'],62,u,k+1.6,1-ss(l-.2,l,u),-60,ROSE)
    tag(c,860,800,'since 9',E_(l+.9,u),.06,60)
    if u>l+1.7:
        y=mix(480,GY-474,min(1,ss(l+1.7,l+2.2,u)));c.save();c.translate(X,y);c.new_path();c.move_to(-46,0);c.line_to(0,-128);c.line_to(46,0);c.curve_to(20,14,-20,14,-46,0);c.close_path();O(c,ROSE,7);c.new_path();c.arc(0,-132,14,0,7);O(c,DEEP,4);c.restore();rays(c,X,GY-540,96,140,7,ss(l+2.2,l+2.5,u),DEEP,9,-2.9,-.24)
def cheese(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-90,10);c.line_to(70,-60);c.line_to(90,10);c.close_path();O(c,ROSE,7);c.new_path();c.rectangle(-90,10,180,50);O(c,ROSE,7);[ (c.new_path(),c.arc(a,b,r,0,7),O(c,(1,1,1),5)) for a,b,r in((-40,34,11),(20,30,15),(62,40,9),(42,-14,10))];c.restore()
def coats(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def bed(a_awake):
        y=GY-190;rr(c,330,y,690,130,18);O(c,(1,1,1),8);[ln(c,[(q,y+130),(q,GY-4)],16) for q in(370,980)];rr(c,996,y-150,30,300,8);O(c,PALE,7)
        for i,(x,yy,s,col,r) in enumerate(((470,y-60,.95,PALE,1.25),(640,y-84,1.0,ROSE,1.5),(800,y-70,1.0,(1,1,1),1.75),(560,y-120,.95,DEEP,1.1),(760,y-140,.95,PALE,1.7))): c.save();c.translate(x+90*(1 if r>1.5 else -1)*0,yy);c.rotate(r);c.translate(0,-100);jacket(c,0,0,s,col,0);c.restore()
    def one():
        bed(0);br=6*math.sin(t*1.8);y=GY-372+br
        c.save();c.translate(800,y);c.rotate(1.35);c.translate(-0,0);o=person(c,0,.70*H_+.158*H_-0,H_,A,t,look=.2,smile=.3,lids=1.35,blush=.8,shadow=0,hl=(-.055,.33),hr=(.055,.33));c.restore()
        c.save();c.translate(520,y+66);c.rotate(1.45);c.translate(0,-130);jacket(c,0,0,1.25,DEEP,0);c.restore()
        for i in range(3): e=(t*.4+i/3)%1;txt(c,'z',850+e*110,y-110-e*170,50+50*e,INKL,math.sin(e*math.pi),'Uns Sans')
        pop(c,220,760,E_(.5,u),lambda:clockf(c,0,0,120,10,mix(0,46,ss(k+1.6,l-.3,u))))
        P_(c,170,430,G(2),t,look=.7,smile=.4,hl=(-.055,.33),hr=(.055,.33)) if 0 else None
    def two():
        w=ss(l+1.2,l+1.6,u);h_=ss(l+2.5,l+2.9,u);bed(1);X=690
        a=P_(c,X,H_,A,t,sit=1,look=-.6,lookv=.1*h_,smile=mix(-.1,.64,h_),brow=mix(-.5,1,w),lids=mix(1.3,0,w),blush=.9,glowh=0,hl=mix((.05,.21),(-.10,.14),h_),hr=(.12,.20),bl=mix(1,-1,h_),br=1) if 0 else None
        c.save();c.translate(0,-150);a=P_(c,X,H_,A,t,sit=1,look=-.6,smile=mix(-.1,.64,h_),brow=mix(-.5,1,w),lids=mix(1.3,0,w),blush=.9,glowh=0,hl=(.05,.21),hr=(.12,.20),bl=1,br=1);c.restore()
        tp=.012*math.sin(t*22)*(1-w);b=P_(c,mix(120,300,ss(l-.1,l+.6,u)),H_,B,t,look=.8,lookv=-.1,smile=.55,brow=.8,blush=.9,glowh=1,hl=mix((-.055,.33),(-.02,.16),h_*0),hr=mix((.24,-.02+tp),(.24,.10),h_),bl=1,br=1);hat(c,b)
        if h_>.05: x,y=b['hand'];rr(c,x-20,y-8,190,18,9);O(c,(1,1,1),6);cheese(c,x+76,y-60,.72*min(1,h_));rays(c,x+76,y-70,96,130,7,h_,DEEP,7,-2.9,-.24)
        elif w<1: x,y=b['hand'];rays(c,x+10,y,30,56,4,.6+.4*math.sin(t*22),DEEP,7,-2.6,-.5)
        for q in((1,) if w<1 else ()): pass
        pop(c,940,680,E_(l+.2,u),lambda:clockf(c,0,0,90,11,50))
    seq(c,u,[l],[one,two])
def ghost(c,x,h):   # someone who isn't there
    dash(c);c.set_source_rgb(*DEEP);c.set_line_width(7);y=GY-.70*h;c.new_path();c.arc(x,y-.158*h,.118*h,0,7);c.stroke();ln(c,[(x,y-.04*h),(x,GY-.405*h)],7,DEEP);[ln(c,[(x,GY-.405*h),(x+q*.05*h,GY-6)],7,DEEP) for q in(-1,1)];[ln(c,[(x,y),(x+q*.07*h,y+.16*h),(x+q*.06*h,y+.32*h)],7,DEEP) for q in(-1,1)];dash(c,0)
def cupboard(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630
    def one():
        for i in range(6): x=-20+i*216;bz(c,(x,560),(x+60,610),(x+150,610),(x+216,560),6);[ (c.new_path(),c.move_to(x+q-20,592),c.line_to(x+q+20,592),c.line_to(x+q,640),c.close_path(),O(c,(ROSE,(1,1,1))[(i+j)%2],5)) for j,q in enumerate((72,144))]
        a=P_(c,360,H_,A,t,look=.75,smile=mix(.45,-.05,ss(.5,1,u)),brow=.8,blush=.6,glowh=0,hl=(-.055,.33),hr=(.055,.33));hat(c,a)
        if u>.3: ghost(c,700,H_+10)
    def two():
        winframe(c,90,610,330,340);clockf(c,560,740,110,4,0);txt(c,'4 pm',560,920,60,INKL,1,'Uns Sans')
        X=780;b=flip(c,X,H_,B,t,sit=1,look=.7,lookv=mix(.4,-.3,ss(k+1.4,k+1.8,u)),smile=.2,brow=.8,blush=.6,glowh=1,hl=(.05,.21),hr=(.16,.10+.015*math.sin(t*14)),bl=1,br=1);tabl(c,430,720,GY-250);rr(c,X-70,GY-.235*H_+6,150,24,8);O(c,PALE,7);[ln(c,[(X+q,GY-.235*H_+30),(X+q,GY-4)],12) for q in(-50,60)]
        c.new_path();c.move_to(480,GY-252);c.line_to(450,GY-400);c.line_to(620,GY-400);c.line_to(640,GY-252);c.close_path();O(c,(1,1,1),8);heart(c,545,GY-322,26,DEEP);rr(c,470,GY-262,210,14,5);O(c,PALE,6)
        tag(c,860,680,'at work',E_(k+1.9,u),.05,58)
    def three():
        x0,x1,y0=90,640,600;rr(c,x0,y0,x1-x0,GY-y0-2,6);O(c,PAPER,10);rr(c,x1,y0-20,170,GY-y0+18,4);O(c,PALE,9);c.new_path();c.arc(x1+30,1010,10,0,7);O(c,INKL,2)
        for yy in(760,): ln(c,[(x0,yy),(x1,yy)],9)
        for i in range(6): rr(c,x0+26+i*40,650+(i%2)*14,34,106-(i%2)*14,3);O(c,((1,1,1),PALE,ROSE)[i%3],5)
        for i in range(5): rr(c,x0+300,736-i*22,190,20,3);O(c,(1,1,1),5)
        for i in range(4): rr(c,x0+24,GY-60-i*56,130,52,5);O(c,((1,1,1),PALE)[i%2],6)
        b=P_(c,400,560,B,t,look=.7,lookv=.1,smile=.55,brow=1,blush=1,glowh=1,hl=(-.055,.33),hr=(.15,.03),br=1);hat(c,b,ROSE,.8);ph(c,b['hand'][0]+6,b['hand'][1]-34,.1)
        for i,(s,q) in enumerate((('ten…',l+1.75),('nine…',l+2.35),('eight…',l+2.9))): pop(c,900+(i%2)*30,700+i*130,E_(q,u),lambda s=s,i=i:(rr(c,-105,-52,210,104,46),O(c,(1,1,1) if i<2 else ROSE,6),txt(c,s,0,17,54,INKL,1,'Uns Ital')))
        a=P_(c,930,430,A,t,look=-.6,lookv=0,smile=.62,brow=1,blush=1,glowh=1,hl=(-.15,.03),hr=(.055,.33),bl=-1) if u>l+1.2 and 0 else None
    seq(c,u,[k,l],[one,two,three])
def winframe(c,x,y,w,h): rr(c,x,y,w,h,8);O(c,(1,1,1),9);ln(c,[(x+w/2,y+4),(x+w/2,y+h-4)],7);c.new_path();c.arc(x+w*.74,y+h*.30,44,0,7);O(c,ROSE,6);[ln(c,[(x+w*.74+math.cos(a)*58,y+h*.30+math.sin(a)*58),(x+w*.74+math.cos(a)*76,y+h*.30+math.sin(a)*76)],6,DEEP) for a in(0,.785,1.571,2.356,3.142,3.927,4.712,5.498)];ln(c,[(x+4,y+h*.72),(x+w-4,y+h*.72)],6,SOFT)
def choc(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-34,-60,68,120,8);O(c,DEEP,6);ln(c,[(0,-56),(0,6)],4);ln(c,[(-30,-26),(30,-26)],4);rr(c,-38,4,76,60,6);O(c,(1,1,1),6);c.restore()
def beside(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);n=at(4);H_=640
    def one():
        g=ss(2.0,2.7,u);f=ss(k-.1,k+.3,u);ch=.5+.5*math.sin(t*8)
        a=P_(c,mix(540,370,g),H_,A,t,look=.6*g,lookv=-.4*f,smile=mix(.15,.64,g),brow=.8,blush=mix(.2,1,g),glowh=1,hl=(-.055,.33),hr=(.08,.02-.02*ch),br=1);choc(c,a['hand'][0]+6,a['hand'][1]-34,.8,.2)
        b=P_(c,mix(1250,730,g),H_,B,t,look=-.6,lookv=-.4*f,smile=.62,brow=.8,blush=1,glowh=1,hl=(-.08,.02-.02*(1-ch)),hr=(.055,.33),bl=-1);choc(c,b['handl'][0]-6,b['handl'][1]-34,.8,-.2)
        if f<1:
            s=mix(40,104,back(2.6,3.1,u) if u>2.6 else 0)*(1-f);s>3 and heart(c,550,700,s,DEEP if s<80 else ROSE);s>80 and heart(c,550,700,s,DEEP,1,8);rays(c,550,690,120,160,9,ss(2.9,3.2,u)*(1-f),DEEP,8,-3.0,-.14)
        for i,(x,y,r) in enumerate(((230,640,110),(900,630,110),(550,610,95),(120,860,80))): boom(c,x,y,r,((u-k-i*.33)/1.3) if u>k+i*.33 else 0,12,DEEP if i%2==0 else INKL)
    def two():
        z=((u-l)*.8)%2;op=ss(.9,1.5,z) if u>l else 0;c.save();c.translate(540,GY-2);c.scale(3.6,3.6);trainer(c,0,0,1);c.restore();X,y=430,GY-440;q0=1-op
        for q in(-1,1): bz(c,(X,y),(X+q*mix(60,200,q0),y-mix(-60,200,q0)),(X+q*mix(110,290,q0),y+mix(180,70,q0)),(X+q*mix(150,10,q0),y+mix(330,8,q0)),15,DEEP);bz(c,(X,y),(X+q*60,y+90),(X+q*110,y+110),(X+q*(130+30*op),y+190),15,DEEP)
        fist(c,(X,y),20);tag(c,770,720,'whoops',op,.08,66)
    def three():
        g=ss(n+.1,n+.7,u);r=ss(n+1.5,n+1.9,u);b=lacer(c,300,H_,t,up=ss(n+.5,n+1.1,u),look=mix(.6,.75,g),lookv=mix(.2,-.4,g)*(1-ss(n+.7,n+1.2,u)*.8),smile=mix(.2,.64,g),brow=.9,blush=1,glowh=1,knot=1);hat(c,b,ROSE,1,.2*(1-g))
        w=ss(m+.2,n+.6,u);st=math.sin(u*9)*.03*(1-ss(n+.5,n+.7,u));a=P_(c,mix(1000,760,w),H_,A,t,look=-.75,lookv=.2,smile=mix(.3,.62,g),brow=.8,blush=1,glowh=1,hl=(-.055,.33),hr=(.055,.33),fl=-.042-st,fr=.042+st);hat(c,a,(1,1,1))
        if u<n+.9: pop(c,540,700,1-ss(n+.6,n+.9,u),lambda:clockf(c,0,0,104,11,59))
        say(c,690,690,['I was looking for you.'],54,u,n+1.1,1,80,ROSE);thread(c,b['heart'],a['heart'],60,r,t,n=r)
        for i,(x,y,q) in enumerate(((130,650,100),(960,860,90),(130,850,80))): boom(c,x,y,q,((u-n-1.9-i*.3)/1.1) if u>n+1.9+i*.3 else 0,11,DEEP if i%2==0 else INKL)
    seq(c,u,[l,m],[one,two,three])
for _n in 'h_lace pumpkin gravel chairguard coats cupboard beside'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
def p_phone(c,u,t,at,d):   # the viewer's problem: everyone has someone, you have your phone
    floor(c,GY);H_=640;pk=ss(1.5,1.9,u)*(1-ss(2.5,2.8,u))
    pop(c,540,730,1+.02*math.sin(t*12),lambda:clockf(c,0,0,104,11,57))
    for X,P,q in((690,G(1),1),(905,F,-1)):
        j=abs(math.sin(t*5+X))*10;c.save();c.translate(0,-j);b=P_(c,X,560,P,t,look=.8*q,smile=.7,brow=.9,blush=.8,glowh=0,hl=(-.055,.33) if q>0 else (-.168,.15),hr=(.168,.15) if q>0 else (.055,.33),bl=-1,br=1);hat(c,b,(1,1,1) if q>0 else ROSE);c.restore()
    for i in range(3): e=(t*.8+i/3)%1;heart(c,798+28*math.sin(i*2+t),850-e*150,20*(1-e)+4,DEEP,1-e)
    X=255;hd=(.10,.13);b=P_(c,X,H_,B,t,look=mix(.30,.85,pk),lookv=mix(.75,0,pk),smile=mix(-.15,-.3,pk),brow=1.1,blush=.5,glowh=0,tilt=.05,hl=(-.055,.33),hr=hd,br=1);hat(c,b,(1,1,1),1,-.12)
    ph(c,b['hand'][0]+16,b['hand'][1]-30,.12,.95);fist(c,b['hand'])
SC['p_phone']=p_phone;SKY['p_phone']=SKY['hook']
