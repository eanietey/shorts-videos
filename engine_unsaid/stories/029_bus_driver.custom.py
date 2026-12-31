# film 029: the bus driver, the chicken and the spinach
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
    if 0<e<1: q=1-(1-e)**2;rays(c,x,y,r*q*.45,r*q,n,1,mix(col,PAPER,ss(.65,1,e)),8,0,6.2832*(1-1/n))
def cakee(c,x,y,s,t,rot=0,cut=0):   # x,y = middle of the plate
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-112,-6,224,16,8);O(c,(1,1,1),6);rr(c,-86,-82,172,76,12);O(c,ROSE,7);c.new_path();c.move_to(-86,-62);c.line_to(-86,-82);c.curve_to(-86,-94,-78,-98,-70,-98);c.line_to(70,-98);c.curve_to(78,-98,86,-94,86,-82);c.line_to(86,-62)
    for i in range(4): a=86-i*43;c.curve_to(a-4,-34,a-39,-34,a-43,-62)
    c.close_path();O(c,(1,1,1),6)
    for i in(-1,0,1):
        if cut and i==1: continue
        ln(c,[(i*44,-98),(i*44,-134)],8,DEEP);c.save();c.translate(i*44,-146);c.scale(1,1.6+.3*math.sin(t*11+i));c.new_path();c.arc(0,0,8,0,7);c.restore();O(c,ROSE,4)
    c.restore()
def splat(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-60,0);c.curve_to(-60,-40,-20,-34,-10,-50);c.curve_to(10,-70,30,-30,44,-30);c.curve_to(66,-28,66,0,60,0);c.close_path();O(c,(1,1,1),6);c.new_path();c.arc(0,-24,13,0,7);O(c,ROSE,5);c.restore()
def runner(c,x,h,t,P=B,sp_=11,**k):
    z=math.sin(t*sp_);return P_(c,x,h,P,t,lean=.16,fl=.11*z,fr=-.11*z,drop=.02+.01*abs(z),**k)
def busx(c,x,y0,t,door=0,moving=0,**dk):   # a bus, seen from the side, front at the right; x = its back end
    j=2*math.sin(t*23);c.save();c.translate(0,j);w=640;rr(c,x,y0,w,GY-y0-44,46);O(c,ROSE,9);rr(c,x+16,y0+300,w-32,34,6);O(c,(1,1,1),5)
    for i in range(3): rr(c,x+34+i*128,y0+52,108,170,16);O(c,(1,1,1),7)
    rr(c,x+424,y0+52,84,GY-y0-120,10);O(c,(1,1,1),7);door<1 and ln(c,[(x+466,y0+54),(x+466,GY-70)],6);rr(c,x+526,y0+52,96,190,18);O(c,(1,1,1),7)
    c.save();rr(c,x+526,y0+52,96,190,18);c.clip();hx,hy=x+566,y0+150;H=430;c.translate(hx,hy);c.translate(0,.858*H-GY);f=P_(c,0,H,G(1),t,**dk);c.restore()
    rr(c,x+40,y0+12,190,34,6);c.restore();[(c.new_path(),c.arc(x+q,GY-46,46,0,7),O(c,INKL,4),c.new_path(),c.arc(x+q,GY-46,18,0,7),O(c,(1,1,1),4)) for q in(130,520)]
    return (hx,hy)
def mini(c,x,y,i,t,e):   # five small faces, the last one unknown
    def f():
        if i==4: dash(c);c.new_path();c.arc(0,0,58,0,7);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*DEEP);c.set_line_width(7);c.stroke();dash(c,0);txt(c,'?',0,26,76,DEEP,1,'Uns Sans');return
        if i in(1,2): c.new_path();c.arc(0,-62 if i==1 else -6,24 if i==1 else 66,0,7);O(c,INKL,3)
        c.new_path();c.arc(0,0,58,0,7);O(c,(1,1,1),7);[(c.new_path(),c.arc(q*20,-4,6,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];bz(c,(-18,20),(-8,32),(8,32),(18,20),6)
        c.save();c.new_path();c.arc(0,0,58,3.5,5.93);c.close_path();c.restore();O(c,INKL,2)
        if i==0: rr(c,-66,-44,132,14,6);O(c,DEEP,4)
    pop(c,x,y,e,f)
def h_bus(c,u,t,at,d):
    floor(c,GY);k=at(1);g=ss(1.7,2.1,u);X=mix(120,265,ss(0,2.6,u))-40*ss(k,k+.5,u)*0;stop=ss(k-.1,k+.3,u)
    bx=412;p=busx(c,bx,790,t,look=-.9,smile=mix(-.05,.6,g),brow=.9,hl=(-.055,.33),hr=(.055,.33))
    for i in range(3): e=(t*1.1+i/3)%1;c.new_path();c.arc(bx-14-e*70,GY-84-e*46,10+e*16,0,7);O(c,mix(PALE,PAPER,e),4)
    z=math.sin(t*11);b=runner(c,X,560,t,sp_=mix(12,12,0),look=.85,smile=mix(.05,.55,g),brow=1,mouth_o=.7*(1-g),blush=1,glowh=0,hl=(.10,.06),hr=(.23,.02),bl=1,br=1);cakee(c,(b['hand'][0]+b['handl'][0])/2+10,b['hand'][1]-4,.62,t,.10*z);[over(c,b,X,560,q,1) for q in((.23,.02),)]
    for i in range(3): y=1000+i*110;q=(t*1.7+i*.4)%1;ln(c,[(X-90-q*60,y),(X-140-q*90,y)],6,mix(SOFT,PAPER,q))
    say(c,860,716,['go on, then.'],50,u,1.75,1-ss(k-.1,k+.1,u),90,(1,1,1))
    for i in range(5): mini(c,180+i*180,690,i,t,(back(k+.35+i*.2,k+.7+i*.2,u) if u>k+.35+i*.2 else 0)*(1+(.09*math.sin(t*7) if i==4 and u>k+2.4 else 0)))
def wheel(c,x,y,r): c.new_path();c.save();c.translate(x,y);c.rotate(-.35);c.scale(.38,1);c.arc(0,0,r,0,7);c.restore();c.set_line_width(13);c.set_source_rgb(*INKL);c.stroke()
def cake(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        rr(c,560,GY-.235*H_+6,200,30,10);O(c,ROSE,7);rr(c,730,GY-420,36,300,14);O(c,ROSE,7);ln(c,[(650,GY-110),(650,GY-4)],20)
        b=flip(c,650,H_,G(1),t,sit=1,look=.7,lookv=-.5,smile=.45,brow=.9,hl=(.12,.12),hr=(.20,.10),bl=1,br=1);wheel(c,520,b['hand'][1],92);ln(c,[(516,b['hand'][1]+20),(440,GY-10)],16);fist(c,b['hand']);fist(c,b['handl'])
        ln(c,[(340,560),(340,620)],12);rr(c,130,620,400,250,44);O(c,(1,1,1),12);c.save();rr(c,136,626,388,238,40);c.clip();c.translate(330,846);c.scale(.40,.40);c.translate(-330,-GY);ln(c,[(-400,GY),(1200,GY)],10,SOFT);z=runner(c,330+30*math.sin(u),560,t,look=.8,smile=0,mouth_o=.9,brow=1,blush=1,hl=(.10,.06),hr=(.23,.02),bl=1,br=1);cakee(c,z['hand'][0]-20,z['hand'][1],.8,t,.12*math.sin(t*11));c.restore();txt(c,'mirror',900,900,1,INKL,0)
    def two():
        n=int(min(11,max(0,(u-k-.1)/(1.9)*11)));x,y=760,820;rr(c,x-22,y-214,44,40,8);O(c,DEEP,7);c.new_path();c.arc(x,y,176,0,7);O(c,(1,1,1),11);an=-1.5708+n/60*6.2832*1
        c.new_path();c.move_to(x,y);c.arc(x,y,150,-1.5708,-1.5708+n/11*6.2832*.999+.001);c.close_path();c.set_source_rgb(*ROSE);c.fill();txt(c,str(n),x,y+48,140,INKL,1,'Uns Sans');txt(c,'seconds',x,y+250,54,INKL,1,'Uns Sans')
        X=mix(120,360,ss(k,l,u));z=math.sin(t*11);b=runner(c,X,H_,t,look=.8,smile=.05,mouth_o=.6,brow=1,blush=1,glowh=0,hl=(.10,.06),hr=(.23,.02),bl=1,br=1);cakee(c,b['hand'][0]-18,b['hand'][1]-4,.8,t,.16*z);fist(c,b['hand'])
        for i in range(3): q=(t*1.3+i/3)%1;c.new_path();c.arc(X-40-q*160,mix(1050,GY-14,q*q),9,0,7);O(c,ROSE,4)
    def three():
        rr(c,-40,560,1160,GY-560,2);O(c,PAPER,6);[ (rr(c,60+i*340,600,280,180,20),O(c,(1,1,1),8)) for i in range(3)];ln(c,[(-20,820),(1100,820)],10,SOFT)
        rr(c,700,GY-.235*H_+6,250,30,10);O(c,ROSE,7);rr(c,930,GY-430,40,330,16);O(c,ROSE,7);ln(c,[(820,GY-108),(820,GY-4)],20)
        P_(c,790,H_,G(4),t,sit=1,look=-.6,lookv=-.4,smile=.0,brow=1,hl=(.05,.21),hr=(.12,.20),bl=1,br=1);m=(790,GY-(.24+.295+.158+.118)*H_);splat(c,m[0],m[1]+14,1.0)
        ln(c,[(140,560),(140,GY-4)],14);b=P_(c,330,H_,B,t,look=.7,smile=.62,brow=1,blush=1,glowh=1,hl=(-.02,.14),hr=(.20,.08),bl=-1,br=1);cakee(c,b['hand'][0]-40,b['hand'][1]-2,.8,t,.17,1);fist(c,b['hand']);splat(c,520,GY-3,.8);splat(c,200,GY-3,.6)
        say(c,470,700,['cake, anyone?'],56,u,l+1.3,1,-60)
    seq(c,u,[k,l],[one,two,three])
def box(c,x,y,w,h,i=0): rr(c,x-w/2,y-h,w,h,6);O(c,(PALE,(1,1,1),ROSE)[i%3],7);c.new_path();c.rectangle(x-14,y-h+3,28,h-6);O(c,(1,1,1),4);rr(c,x+w/2-54,y-h+14,36,24,3);O(c,(1,1,1),3) if w>140 else c.new_path()
def parcels(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;B9=[(410,0,190,130),(600,0,170,150),(420,130,170,110),(590,150,150,90),(420,240,140,96),(590,240,170,110),(430,336,120,80),(585,350,130,84),(440,416,90,60)]
    f=P_(c,190,H_,F,t,look=.75,smile=mix(.35,.6,ss(l,l+.4,u)),brow=mix(.4,1,ss(k,k+.4,u)),blush=.6,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.15,.02),ss(l+1.8,l+2.2,u)),br=1)
    for i,(x,y,w,h) in enumerate(B9):
        q=k-.05+(i-1)*.27 if i else -1
        if u>q: e=min(1,(u-q)/.28);box(c,x,mix(560,GY-2-y,e*e) if i else GY-2-y,w,h,i)
    n=1+sum(u>k-.05+i*.27+.25 for i in range(8));tag(c,200,690,'%d parcel%s'%(n,'s'*(n>1)),1-ss(l-.2,l,u),-.05,54)
    e=ss(l-.2,l+.5,u);st=math.sin(u*10)*.03*(1-e);P_(c,mix(1250,870,e),H_,B,t,look=-.75,smile=.55,brow=mix(.6,1,ss(l+2,l+2.3,u)),blush=.7,glowh=0,hl=(-.055,.33),hr=(.055+.10*ss(l+.5,l+.8,u)*(u<l+1.6),.33 if not(l+.6<u<l+1.6) else .02),br=1,fl=-.042-st,fr=.042+st)
    say(c,320,690,['oh hi… you!'],56,u,l+.35,1-ss(l+1.6,l+1.75,u),-60);say(c,330,690,['size nine, right?'],56,u,l+1.85,1,-60,ROSE)
def chick(c,x,y,s,t=0,rot=0):   # a roast chicken on a dish
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.save();c.scale(1,.18);c.new_path();c.arc(0,0,170,0,7);c.restore();O(c,(1,1,1),7)
    c.new_path();c.move_to(-120,-6);c.curve_to(-150,-80,-80,-150,0,-140);c.curve_to(80,-134,130,-80,112,-6);c.close_path();O(c,ROSE,8)
    for q in(-1,1): c.new_path();c.move_to(q*30,-20);c.curve_to(q*40,-90,q*110,-96,q*126,-50);c.curve_to(q*120,-14,q*70,2,q*30,-20);c.close_path();O(c,ROSE,7);ln(c,[(q*126,-52),(q*168,-84)],14);[ (c.new_path(),c.arc(q*168+a,-84+b,11,0,7),O(c,(1,1,1),5)) for a,b in((0,-8),(q*8,4))]
    [ln(c,[(-24+i*22,-112),(-14+i*22,-96)],5,DEEP) for i in range(3)];c.restore()
def chicken(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620
    def one():
        tabl(c,400,700,GY-250);chick(c,550,GY-256,.78,t);[ln(c,[(500+i*50+10*math.sin(j*.8+t*3+i),GY-400-j*13) for j in range(8)],7,SOFT) for i in range(3)]
        b=P_(c,220,H_,B,t,look=.7,lookv=.5,smile=-.15,brow=1,blush=.5,glowh=0,hl=(-.055,.33),hr=(.085,-.08),br=1);ph(c,b['hand'][0]+4,b['hand'][1]-8,.12,.9)
        a=P_(c,880,H_,A,t,look=-.6,smile=.4,brow=.7,blush=.6,glowh=1,hl=(-.09,-.075),hr=(.055,.33),bl=-1);ph(c,a['handl'][0]-4,a['handl'][1]-10,-.12,.9);dash(c);ln(c,curve((330,700),(770,700),-40,30,5,t)[:int(31*ss(.5,1.2,u))+1],8,DEEP);dash(c,0)
    def two():
        for i,(x,y,r) in enumerate(((290,800,-.05),(740,790,.05),(300,1170,.04),(750,1170,-.04))):
            def f(i=i):
                rr(c,-180,-160,360,320,14);O(c,(1,1,1),8);c.save();c.rectangle(-160,-140,320,240);c.clip();c.new_path();c.rectangle(-160,-140,320,240);O(c,PALE,5)
                [lambda:chick(c,0,70,.8),lambda:chick(c,10,-10,.62,0,3.14),lambda:chick(c,-20,250,2.1),lambda:chick(c,-330,330,4.2)][i]();c.restore();txt(c,['front','underneath','closer','too close'][i],0,144,40,INKL,1,'Uns Ital')
            q=k+.1+i*.55;pop(c,x,y,back(q,q+.35,u) if u>q else 0,f,r)
    def three():
        a=P_(c,300,H_,A,t,look=.65,lookv=.2,smile=mix(.0,.6,ss(l+2.3,l+2.7,u)),brow=mix(.2,1,ss(l+2.3,l+2.7,u)),blush=.7,glowh=1,hl=(-.055,.33),hr=(.21,-.03),br=1);x,y=a['hand']
        for i in range(4): X=690+(i%2)*200;Y=880+(i//2)*190;rr(c,X-86,Y-80,172,160,10);O(c,(1,1,1),7);chick(c,X,Y+40,.40)
        mx=x+90+60*math.sin(t*1.6);my=y-70+30*math.sin(t*2.3);ln(c,[(x,y),(mx-46,my+46)],16);c.new_path();c.arc(mx,my,74,0,7);c.set_source_rgba(1,1,1,.55);c.c.set_source_rgba(1,1,1,.55);c.c.fill_preserve();c.set_source_rgb(*INKL);c.set_line_width(12);c.stroke();fist(c,(x,y))
        tag(c,790,690,'look it up',E_(l+2.0,u),.04,52,(1,1,1));q=ss(l+2.4,l+2.7,u);q>0 and ln(c,[(640,712),(mix(640,940,q),mix(712,664,q))],10,DEEP)
        say(c,320,690,['give it a sniff.'],56,u,l+.5,1,-50,ROSE)
    seq(c,u,[k,l],[one,two,three])
def bigface(c,x,y,R,t,shine=1):
    c.new_path();c.arc(x,y,R,0,7);O(c,(1,1,1),15);c.save();c.new_path();c.arc(x,y,R-2,0,7);c.clip();c.new_path();c.move_to(x-R*1.1,y-R*.15);c.curve_to(x-R*.9,y-R*.3,x-R*.8,y-R*.55,x-R*.6,y-R*.6);c.curve_to(x-R*.2,y-R*.68,x+R*.2,y-R*.68,x+R*.6,y-R*.6);c.curve_to(x+R*.8,y-R*.55,x+R*.9,y-R*.3,x+R*1.1,y-R*.15);c.line_to(x+R*1.1,y-R*1.2);c.line_to(x-R*1.1,y-R*1.2);c.close_path();O(c,INKL,3);c.restore()
    bk=.1 if (t*.8)%3<.12 else 1
    for q in(-1,1):
        c.save();c.translate(x+q*R*.34,y-R*.12);c.scale(1,bk*1.5);c.new_path();c.arc(0,0,R*.075,0,7);c.restore();c.set_source_rgb(*INKL);c.fill();bz(c,(x+q*R*.22,y-R*.34),(x+q*R*.28,y-R*.41),(x+q*R*.4,y-R*.41),(x+q*R*.46,y-R*.34),9);c.save();c.translate(x+q*R*.62,y+R*.16);c.scale(1,.6);c.new_path();c.arc(0,0,R*.15,0,7);c.restore();c.set_source_rgb(*ROSE);c.fill()
    c.new_path();c.move_to(x-R*.52,y+R*.22);c.curve_to(x-R*.2,y+R*.30,x+R*.2,y+R*.30,x+R*.52,y+R*.22);c.curve_to(x+R*.44,y+R*.76,x-R*.44,y+R*.76,x-R*.52,y+R*.22);c.close_path();O(c,(1,1,1),11);[ln(c,[(x+i*R*.15,y+R*.28),(x+i*R*.15,y+R*(.60-.025*i*i))],5,SOFT) for i in(-2,-1,0,1,2)]
def spin(c,x,y,s,t): c.save();c.translate(x,y);c.rotate(.5);c.scale(s,s);c.new_path();c.move_to(-34,0);c.curve_to(-30,-30,-6,-20,6,-32);c.curve_to(30,-30,24,-6,40,4);c.curve_to(26,30,6,14,-6,28);c.curve_to(-26,30,-24,12,-34,0);c.close_path();O(c,DEEP,5);ln(c,[(-26,2),(26,0)],4);c.restore()
def spinach(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=610
    def one():
        bigface(c,540,950,340,t);e=E_(.9,u);pop(c,585,1072,e,lambda:spin(c,0,0,1.6+.12*math.sin(t*5),t))
    def two():
        TY=1090;ps=[(190,G(1)),(420,G(3)),(650,G(4)),(890,G(2))]
        for i,(x,g) in enumerate(ps): s=ss(k+.5+i*.3,k+.7+i*.3,u);c.save();c.translate(0,-70);P_(c,x,560,g,t,look=mix(-.1,-.9 if x>540 else .9,.0)*(1-s)+s*(.35*math.sin(t*2+i)),lookv=mix(-.2,.8,s)*0+mix(0,-.8,s),smile=mix(.3,-.05,s),brow=mix(0,1.1,s),hl=(-.055,.33),hr=(.055,.33));c.restore()
        rr(c,60,TY,960,40,12);O(c,(1,1,1),8);rr(c,90,TY+38,900,GY-TY-42,6);O(c,PALE,7);[rr(c,x-46,TY-16,92,14,3) or O(c,(1,1,1),4) for x in(190,420,650,890)]
        n=int(min(11,max(0,(u-k-.5)/1.5*11)));tag(c,540,650,'saw it: %d'%n,E_(k+.2,u),-.03,62);tag(c,540,TY+150,'said it: 0',E_(k+1.7,u),.02,56,(1,1,1))
    def three():
        q=.02*max(0,math.sin(t*10));g=ss(l+2.0,l+2.4,u)
        a=P_(c,330,H_+20,A,t,look=.55,smile=.62,brow=1,blush=.8,glowh=1,hl=(-.055,.33),hr=(.075+q,-.115),br=1);x,y=a['hand'];fist(c,(x,y));rays(c,x+14,y-6,26,54,4,ss(l+.6,l+.8,u),DEEP,7,-1.2,.6)
        b=P_(c,780,H_+20,B,t,look=-.6,smile=mix(.62,.62,g),brow=mix(.4,1.1,g),mouth_o=0,blush=mix(.4,1.2,g),glowh=g,hl=mix((-.055,.33),(-.055,.33),g),hr=(.055,.33));X,Y=b['head'];g<1 and spin(c,X-24,Y+34,.30*(1-g),t)
        say(c,420,700,['you’ve got a…'],54,u,l+.4,1-ss(l+2.2,l+2.4,u),-40);say(c,740,700,['since WHEN?'],54,u,l+2.4,1,40,ROSE);thread(c,a['heart'],b['heart'],60,g,t,n=g)
    seq(c,u,[k,l],[one,two,three])
def note_(c,x,y,s,e,rot,rows,n=99,col=ROSE):
    def f():
        c.new_path();c.move_to(-150,-150);c.line_to(150,-150);c.line_to(150,104);c.line_to(104,150);c.line_to(-150,150);c.close_path();O(c,col,8);c.new_path();c.move_to(150,104);c.line_to(104,104);c.line_to(104,150);c.close_path();O(c,(1,1,1),6);m=n
        for i,r in enumerate(rows): txt(c,r[:max(0,m)],-tw(c,r,56,'Uns Ital')/2,-(len(rows)-1)*33+i*66+14,56,INKL,1,'Uns Ital','l');m-=len(r)
    pop(c,x,y,e*s,f,rot)
def sticky(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640
    def one():
        a=P_(c,540,H_,A,t,look=.5*math.sin(t*1.5),lookv=-.3,smile=.45,brow=.8,blush=.6,glowh=1,hl=(-.055,.33),hr=(.09,.03),br=1);x,y=a['hand'];rr(c,x-26,y-40,56,58,10);O(c,(1,1,1),6);c.new_path();c.arc(x+38,y-12,14,-1.4,1.4);c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke()
        for i,(X,Y,s) in enumerate(((330,760,84),(750,700,110),(840,900,70))): z=back(.7+i*.2,1.05+i*.2,u) if u>.7+i*.2 else 0;pop(c,X,Y+8*math.sin(t*3+i),z,lambda s=s:txt(c,'?',0,s*.35,s*1.2,DEEP,1,'Uns Sans'))
    def two():
        tabl(c,110,970,GY-210);rr(c,250,680,560,390,24);O(c,(1,1,1),11);ln(c,[(530,1074),(530,GY-214)],26);ln(c,[(440,GY-216),(620,GY-216)],16);rr(c,276,706,508,338,10);O(c,PALE,5);[rr(c,310,740+i*50,(300,220,260,180)[i],20,8) or O(c,(1,1,1),3) for i in range(4)]
        e=ss(k+1.3,k+1.7,u);x,y=mix(1200,650,e),mix(700,900,e);note_(c,x,y,.92,1,mix(.5,.06,e),['you’re','good at','this.']);w=ss(k+2.0,k+2.5,u);X=mix(x+120,1300,w);w<1 and (ln(c,[(X+260,y+330),(X+110,y+200),(X,y+20)],15),fist(c,(X,y+20),20))
        tag(c,250,640,'February',E_(k+.4,u),-.06,54,(1,1,1))
    def three():
        rr(c,150,600,400,GY-604,30);O(c,(1,1,1),11);ln(c,[(156,860),(544,860)],9);ln(c,[(504,700),(504,810)],14);ln(c,[(504,910),(504,1080)],14);[ln(c,[(q,GY-6),(q,GY)],24) for q in(200,500)]
        g=ss(l+1.7,l+2.3,u);note_(c,310,1040,.80*(1+.05*g*math.sin(t*4)),1,-.05,['you’re','good at','this.']);heart(c,310,916,26,DEEP);rays(c,310,1040,170,205,12,g,DEEP,8,0,5.76)
        P_(c,790,H_,B,t,look=-.7,lookv=.1,smile=mix(.2,.62,g),brow=.9,blush=mix(.4,1,g),glowh=mix(.2,1,g),hl=(-.055,.33),hr=(.055,.33));tag(c,790,680,'still here',E_(l+1.9,u),.05,56)
    seq(c,u,[k,l],[one,two,three])
def thermo(c,x,y0,y1,v,ref,lab):
    rr(c,x-34,y0,68,y1-y0,34);O(c,(1,1,1),9);h=(y1-y0-40)*v;rr(c,x-18,y1-18-h,36,h,16);O(c,DEEP,3);c.new_path();c.arc(x,y1+20,56,0,7);O(c,DEEP,9);Y=y1-18-(y1-y0-40)*ref;dash(c);ln(c,[(x-74,Y),(x+74,Y)],7);dash(c,0);txt(c,'guess',x+84,Y+12,40,INKL,1,'Uns Ital','l');txt(c,lab,x,y0-34,54,INKL,1,'Uns Sans')
def envl(c,x,y,s,rot=0): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-80,-54,160,108,8);O(c,(1,1,1),7);ln(c,[(-76,-48),(0,14),(76,-48)],6);heart(c,0,14,20,DEEP);c.restore()
def oneline(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);n=at(4);H_=630
    def one():
        v=mix(.05,.86,ss(1.2,2.4,u));v=mix(v,.34,ss(3.2,3.9,u));q=ss(3.2,3.9,u);thermo(c,540,760,1190,v,.86,'awkward')
        a=P_(c,230,H_,B,t,look=.6,lookv=.3*(1-q),smile=mix(-.25,.5,q),brow=mix(-.4,.9,q),blush=mix(1.2,.6,q),glowh=1,hl=(-.055,.33),hr=(.13,.10),br=1);envl(c,a['hand'][0]+30,a['hand'][1]-20,.72,.05*math.sin(t*20)*(1-q));P_(c,880,H_,A,t,look=-.6,smile=.3,brow=.8,blush=.4,glowh=0,hl=(-.055,.33),hr=(.055,.33))
        if q<1: x,y=a['head'];[ln(c,[(x-96,y-20+i*40),(x-122,y-30+i*46)],7,DEEP) for i in(0,1)]
    def two():
        v=mix(.05,.95,ss(k+.2,k+1.6,u));g=ss(k+.5,k+1.4,u);thermo(c,540,760,1190,v,.42,'happy');P_(c,230,H_,B,t,look=.6,smile=.5,brow=1,blush=.8,glowh=1,hl=(-.055,.33),hr=(.055,.33))
        a=P_(c,925,H_,A,t,look=-.5,lookv=.4*(1-g),smile=mix(.2,.64,g),brow=1,blush=mix(.4,1.2,g),glowh=g,hl=(-.13,.08),hr=(.055,.33),bl=-1);x,y=a['handl'];rr(c,x-60,y-76,96,120,6);O(c,(1,1,1),6);[ln(c,[(x-44,y-52+i*24),(x+18,y-52+i*24)],5,SOFT) for i in range(3)]
        for i in range(3): e=((u-k)*.5+i/3)%1;heart(c,800+i*70,740-e*90,22*g*math.sin(e*3.14)+.1,DEEP)
    def three():
        z=max(0,u-l);x=mix(-760,60,ss(0,1.3,z))+90*max(0,z-1.3)*0;w=.03*math.sin(t*11);busx(c,x,790,t,look=.75,smile=.62,brow=1,hr=(.16,-.05+w),hl=(-.055,.33),br=1)
        P_(c,890,H_,B,t,look=-.75,smile=.62,brow=1,blush=.9,glowh=1,hl=(-.16,-.18+w),hr=(.055,.33),bl=-1);say(c,790,690,['thank you!'],58,u,l+1.6,1,70,ROSE)
    def four():
        s=ss(n-.2,n+.3,u);tot='You probably forgot this.I didn’t.';N=int(26*ss(n-.05,n+.8,u)+9*ss(n+1.0,n+1.3,u)) if u>n else 0
        rr(c,150,590,780,272,18);O(c,(1,1,1),9);r1='You probably forgot this.';txt(c,r1[:min(25,N)],200,712,57,INKL,1,'Uns Ital','l');txt(c,'I didn’t.'[:max(0,N-26)] ,200,812,76,DEEP,1,'Uns Ital','l')
        g=ss(n+1.25,n+1.65,u);b=P_(c,mix(330,320,g),500,B,t,look=.6,lookv=-.35,smile=mix(.3,.62,g),brow=.9,blush=1,glowh=1,hl=(-.055,.33),hr=mix((.16,-.04),(.055,.33),g),br=1);x,y=b['hand']
        if g<.5: ln(c,[(x-14,y+30),(x+26,y-58)],14,DEEP);ln(c,[(x+26,y-58),(x+31,y-70)],9)
        a=P_(c,740,500,A,t,look=-.6*(1-g)-.3*g,lookv=-.45,smile=mix(.1,.64,g),brow=1,blush=mix(.3,1.1,g),glowh=g,hl=(-.055,.33),hr=(.055,.33));thread(c,b['heart'],a['heart'],60,g,t,n=g)
        if u<n-.05 and u>m: 
            for i in range(3): c.new_path();c.arc(230+i*46,706,9*(.6+.4*math.sin(t*6-i)),0,7);c.set_source_rgb(*SOFT);c.fill()
    seq(c,u,[k,l,m],[one,two,three,four])
for _n in 'h_bus cake parcels chicken spinach sticky oneline'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
def p_late(c,u,t,at,d):   # the viewer's problem: the thank you that never got said
    floor(c,GY);H_=640;w=u*52;X=285;Y_=mix(735,800,ss(.3,3,u))
    s=math.sin(u*8)*.07;g=P_(c,min(960,760+w),570,G(1),t,look=.9,smile=.25,brow=.6,blush=.2,glowh=0,fl=s,fr=-s,hl=(-.055-s,.33),hr=(.055-s,.33))
    r=ss(-.4,.5,u);r2=ss(1.5,2.2,u);b=P_(c,X,H_,B,t,look=.8,smile=-.25,brow=1.3,blush=.8,glowh=1,mouth_o=.35*(1-r2)*abs(math.sin(t*7)),hl=(-.055,.33),hr=mix((.22,.02),(.055,.33),r2),br=1)
    e=1-.30*ss(1.6,2.6,u)
    def f():
        dash(c);rr(c,-175,-64,350,128,50);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(7);c.set_source_rgb(*DEEP);c.stroke();dash(c,0);txt(c,'thank you',0,20,62,INKL,1,'Uns Sans')
    pop(c,548,Y_-35+8*math.sin(t*3),e,f,-.04)
SC['p_late']=p_late;SKY['p_late']=SKY['hook']
