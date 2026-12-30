# film 050: nobody wants tea at midnight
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

def kettle(c,x,y,s,t,fill=0,st=1):   # base centre at x,y
    c.save();c.translate(x,y);c.scale(s,s)
    if st>.02: [ln(c,[(150+q*18+8*math.sin(j*.9+t*4+q)+j*7,-150-j*13) for j in range(6)],6,mix(PAPER,SOFT,st)) for q in(0,1)]
    c.new_path();c.move_to(78,-60);c.line_to(140,-138);c.line_to(160,-126);c.line_to(96,-22);c.close_path();O(c,(1,1,1),7)
    def b(): c.new_path();c.move_to(-88,0);c.curve_to(-112,-90,-66,-150,0,-150);c.curve_to(66,-150,112,-90,88,0);c.close_path()
    b();O(c,(1,1,1),8)
    if fill>0:
        c.save();b();c.clip();c.new_path();c.move_to(-120,10);[c.line_to(-120+i*12,-148*fill+5*math.sin(i*.8+t*5)) for i in range(21)];c.line_to(120,10);c.close_path();c.set_source_rgb(*ROSE);c.fill();c.restore();b();c.set_line_width(8);c.set_source_rgb(*INKL);c.stroke()
    c.new_path();c.arc(0,-128,82,3.5,5.93);c.set_line_width(13);c.set_source_rgb(*INKL);c.stroke();c.new_path();c.arc(0,-160,11,0,7);O(c,DEEP,5);c.restore()
def bag(c,x,y): c.new_path();c.arc(x,y,40,3.3,6.1);c.set_line_width(7);c.set_source_rgb(*INKL);c.stroke();rr(c,x-46,y,92,72,12);O(c,DEEP,6)
def h_tea(c,u,t,at,d):
    floor(c,GY);k=at(1);H_=630;p=ss(-.2,.7,u);n=ss(k,k+.3,u);TY=1140
    ga=ss(1.15,1.5,u)
    a=P_(c,240,H_,A,t,look=.8,smile=mix(.2,.6,ga),blush=.6,glowh=.8,hl=(-.05,.33),hr=(.055,.33));bag(c,a['handl'][0]-4,a['handl'][1]+30)
    b=P_(c,860,H_,B,t,look=-.8,smile=.55,brow=.6,blush=.8,glowh=1,hr=(.055,.33),hl=to(860,H_,(690,TY-150)),bl=-1)
    tabl(c,400,800,TY);kettle(c,600,TY-2,.95,t);[cup(c,q,TY-3,64,ROSE,1,t) for q in(445,755)];fist(c,b['handl'])
    if n<1: group(c,1-n,lambda:clockf(c,540,700,96,12,0))
    if 1.0<u<k: pass
    say(c,760,735,['tea?'],60,u,.15,1-ss(k-.2,k,u),60)
    if u>k-.05:
        m=ss(k+2.4,k+2.9,u)
        for i in range(5):
            def f(i=i):
                if i==2 and m>.4: dash(c);rr(c,-52,-84,104,96,14);c.set_line_width(5);c.set_source_rgb(*SOFT);c.stroke();dash(c,0);txt(c,'?',0,-18,60,SOFT,m,'Uns Sans')
                else: cup(c,-4,8,82,(ROSE,(1,1,1))[i%2],1,t+i)
            pop(c,540+(i-2)*160,700,back(k+.1+i*.13,k+.45+i*.13,u),f)
def kettle2(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);TY=1130;H_=630;f=ss(k+1.6,k+3.0,u);s2=ss(l-.3,l+.2,u)
    def one():
        em=ss(.2,.6,u)
        b=P_(c,270,H_,B,t,look=.8,lookv=.2,smile=mix(.35,.6,f),blush=.5,glowh=.9,brow=.5*f,hl=(-.055,.33),hr=to(270,H_,(438,TY-90)),br=1)
        tabl(c,400,1010,TY);kettle(c,600,TY-2,1.5,t,mix(.12,.97,f),.0)
        fist(c,b['hand']);w=ss(k+1.4,k+1.6,u)*(1-ss(k+3.05,k+3.2,u))
        if w>0:   # tap
            ln(c,[(720,640),(600,640),(600,700)],20);ln(c,[(600,712),(600,TY-1.5*160)],14,mix(PAPER,ROSE,w))
        elif u>k+1: ln(c,[(720,640),(600,640),(600,700)],20)
        c.save();c.translate(935,TY-4);cup(c,0,0,96,(1,1,1),0,t);c.restore();e=1-ss(k-.2,k,u)
        group(c,e,lambda:(txt(c,'empty',945,TY-150,50,DEEP,1,'Uns Ital'),ln(c,[(940,TY-134),(940,TY-104)],6,DEEP)))
    def two():
        g=ss(l+.7,l+2.0,u)*.667;X,Y,R=640,800,190
        c.new_path();c.arc(X,Y,R,0,7);O(c,(1,1,1),9);c.new_path();c.move_to(X,Y);c.arc(X,Y,R-8,-1.5708,-1.5708+6.2832*g);c.close_path();c.set_source_rgb(*ROSE);c.fill()
        for i in range(12): z=i*.5236;ln(c,[(X+math.cos(z)*R*.84,Y+math.sin(z)*R*.84),(X+math.cos(z)*R*.93,Y+math.sin(z)*R*.93)],6)
        z=-1.5708+6.2832*g;ln(c,[(X,Y),(X,Y-R*.74)],9);ln(c,[(X,Y),(X+math.cos(z)*R*.74,Y+math.sin(z)*R*.74)],10,DEEP);txt(c,'+40 min',X,Y+R+78,72,INKL,ss(l+1.2,l+1.6,u),'Uns Sans')
        e=ss(l+1.5,l+2,u);P_(c,215,H_,B,t,look=.8,lookv=-.2,smile=mix(.3,.64,e),blush=mix(.4,1,e),glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.14,.05),e),br=1)
        P_(c,930,H_,A,t,look=-.8,smile=.5,blush=.5,glowh=.8,hl=(-.055,.33),hr=(.055,.33))
    slide(c,-s2,one);slide(c,1-s2,two)
def episode(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;g=back(l-.02,l+.22,u) if u>l-.02 else 0
    ln(c,[(850,1080),(850,GY-4)],18);rr(c,700,1210,300,22,8);O(c,PALE,6);rr(c,650,790,380,300,16);O(c,(1,1,1),10)
    if u<k-.2:
        txt(c,'next episode in',840,890,44,INKL,1,'Uns Sans');txt(c,str(max(1,3-int(u*1.3))),840,990,110,DEEP,1,'Uns Sans');rr(c,690,1024,300,22,10);O(c,(1,1,1),4);rr(c,692,1026,max(20,296*min(1,u/1.8)),18,9);c.set_source_rgb(*ROSE);c.fill()
    else:   # the crime
        P2=lambda x,h,**q:None
        c.save();rr(c,660,800,360,280,10);c.clip();ln(c,[(650,1060),(1040,1060)],5);c.new_path();c.arc(800,905,36,0,7);O(c,(1,1,1),6);ln(c,[(800,941),(800,1010)],7);ln(c,[(800,1010),(775,1060)],7);ln(c,[(800,1010),(825,1060)],7);ln(c,[(800,960),(850,940)],7);rr(c,762,858,76,16,4);O(c,INKL,2);rr(c,776,826,48,36,4);O(c,INKL,2)
        [ln(c,[(930+q*20,1060),(930+q*34,960-abs(q)*-16)],7,DEEP) for q in(-1,0,1)];c.new_path();c.arc(930,944,24,0,7);O(c,ROSE,5);c.restore()
    sofa(c,110,560,H_);jy=-16*max(0,1-abs(u-l-.12)/.15) if u>l-.1 else 0
    a=P_(c,190,H_,A,t,sit=1,look=.8,smile=.35,mouth_o=0,brow=.3,blush=.4,glowh=.7,hl=(.05,.21),hr=(.12,.20),bl=1,br=1)
    lk=mix(.8,-.5,ss(k+1.4,k+1.7,u)*(1-ss(l-.4,l-.1,u)))
    ha=(.075,-.05);c.save();c.translate(0,jy)
    b=P_(c,430,H_,B,t,sit=1,look=lk,smile=mix(.5,.0,g>0.1),mouth_o=1.2*(g>.1),brow=1.0*(g>.1),blush=.7,glowh=1,hl=mix((.05,.21),(-.07,-.09),min(1,g)),hr=mix((.12,.20),(.10,-.09),min(1,g)),bl=1 if g<.1 else -1,br=1);c.restore()
    if g>.1: hx,hy=b['head'];rays(c,hx,hy+jy,104,150,9,min(1,g),DEEP,9,-2.9,-.24)
    if u>k+1.2:
        e=back(k+1.2,k+1.5,u)*(1-ss(l-.35,l-.1,u))
        if e>.03: pop(c,400,690,e,lambda:(cloudt(c,0,0,400,150,1,(1,1,1),.2),txt(c,'it’s the gardener.',0,14,42,INKL,1,'Uns Sans')))
    say(c,250,735,['WHAT.'],64,u,l+.2,1,120,ROSE)
def box(c,x,y,w=150,h=58,col=(1,1,1),lid=0):
    rr(c,x-w/2,y-h,w,h,10);O(c,col,6);rr(c,x-w/2-8,y-h-14,w+16,20,7);O(c,DEEP if lid else (1,1,1),6)
def boxes(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;n=6;g=ss(-.1,.5,u);T0=[k+.05+i*.34 for i in range(6)];T0[5]=k+1.75
    b=P_(c,mix(330,250,ss(k+2.4,k+2.9,u)),H_,B,t,look=.8,smile=.6,blush=.7,glowh=1,brow=.5,hl=(-.055,.33),hr=mix((.22,.12),(.055,.33),ss(k+2.2,k+2.6,u)),br=1)
    cnt=sum(u>q for q in T0);tall=cnt>4
    a=P_(c,790,H_,A,t,look=-.6,lookv=-.4 if tall else 0,smile=.5,brow=.8 if tall else .2,blush=.6,glowh=0,hl=(-.20,.20),hr=(-.02,.20),bl=-1,br=1)
    bx=790-.12*H_;by=a['handl'][1]+12
    if u<k-.1 or cnt==0: box(c,mix(480,bx,ss(.5,1.1,u)),by if u>.5 else mix(1040,by,ss(.3,1.1,u)),160,58)
    w=math.sin(t*7)*.8
    for i,q in enumerate(T0):
        e=ss(q-.28,q,u)
        if e<=0: continue
        y=by-(i+0)*72;box(c,bx+w*i*(1 if cnt>3 else 0),y-(1-e)*330,160-(i%3)*14,56,(ROSE if i==5 else (1,1,1) if i%2 else PALE),i==5)
    fist(c,a['handl'])
    if cnt>=6 and u<l: txt(c,'the good one',bx-10,by-6*72-30,50,DEEP,ss(k+1.9,k+2.2,u),'Uns Ital')
    if u>l-.1:   # it has to come home
        e=ss(l+.1,l+1.0,u);P0=(bx-20,by-6*72-24);P1=(300,770);C_=[(mix(P0[0],P1[0],i/30),mix(P0[1],P1[1],i/30)-150*4*(i/30)*(1-i/30)*.55) for i in range(31)]
        dash(c);ln(c,C_[:max(2,int(30*e)+1)],7,DEEP);dash(c,0)
        if e>.95: x,y=P1;ln(c,[(x+38,y-34),(x-2,y+2),(x+40,y+22)],8,DEEP)
        z=((u-l-1.0)*.55)
        if z>0: q=C_[min(30,int(30*min(1,z)))];box(c,q[0],q[1]+20,96,40,ROSE,1);heart(c,q[0],q[1],14,DEEP)
def doorway(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;q=ss(l-.1,l+1.2,u)
    rr(c,150,600,400,GY-600,8);O(c,(1,1,1),10);rr(c,172,622,356,GY-624,4);O(c,PALE,5)
    b=P_(c,360,H_,B,t,look=.8,smile=.55,mouth_o=.55*max(0,math.sin(t*9))*(u>k+1.4),blush=.6,glowh=1,lean=-.03,hl=(-.055,.33),hr=mix((.055,.33),(.17+.02*math.sin(t*6),.02+.03*math.sin(t*5)),ss(k+1.1,k+1.4,u)),br=1)
    ct=ss(k,k+.25,u);kk=ss(k+.8,k+1.05,u)
    a=P_(c,790,H_,A,t,look=mix(.5,-.8,ss(k+1.4,k+1.7,u)),smile=mix(.3,.55,q),blush=.5,glowh=.8*(1-ct),hl=(-.055,.33),hr=mix((.055,.33),(.15,.14),kk),br=1)
    if ct>.02:   # the coat goes on
        X=790;s=GY-.70*H_;c.save();c.new_path();c.move_to(X-24,s+2);c.line_to(X-62,s+40);c.line_to(X-92*ct-6,s+330);c.line_to(X+92*ct+6,s+330);c.line_to(X+62,s+40);c.line_to(X+24,s+2);c.close_path();O(c,DEEP,7);ln(c,[(X,s+30),(X,s+326)],5);[ (c.new_path(),c.arc(X+18,s+80+i*70,8,0,7),O(c,(1,1,1),4)) for i in range(3)];c.restore()
        hx,hy=a['hand'];ln(c,[(X+44,s+36),(X+90,s+100) if kk>.5 else (X+70,s+130),(hx,hy)],26,DEEP);ln(c,[(X-44,s+36),(X-74,s+150)],26,DEEP);fist(c,(hx,hy))
        if kk>.5: j=.25*math.sin(t*9);c.save();c.translate(hx,hy+8);c.rotate(j);c.new_path();c.arc(0,18,16,0,7);c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke();ln(c,[(-4,34),(-14,78)],8);ln(c,[(6,34),(14,74)],8,SOFT);c.restore()
    if u<l: say(c,560,725,['so anyway…'],56,u,k+1.35,1-ss(l-.3,l-.05,u),-110)
    if u>l-.1:
        m=mix(0,75,q);pop(c,690,655,back(l-.1,l+.25,u),lambda:clockf(c,0,0,92,12+0,m))
        txt(c,'1:15',890,680,76,DEEP,ss(l+1.0,l+1.3,u),'Uns Sans');dt=int(u*3)%4;[ (c.new_path(),c.arc(500+i*28,770,8,0,7),c.set_source_rgb(*INKL),c.fill()) for i in range(dt)]
def lamp(c,x): ln(c,[(x,GY-4),(x,700),(x+60,700)],12);rr(c,x+36,700,52,26,8);O(c,ROSE,5)
def walkdown(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;go=ss(-1,k+3.0,u);X=-u*330 if u<k+2.9 else -(k+2.9)*330;mv=1-ss(k+2.6,k+2.9,u);r=ss(l-.1,l+.2,u)
    for i in range(6):
        x=700+i*620+X;(-200<x<1300) and lamp(c,x)
        if i in(1,3) and -300<x-240<1300: y=x-240;ln(c,[(y,GY-4),(y,640)],10);rr(c,y-120,600,240,84,8);O(c,(1,1,1),6);txt(c,'corner' if i==1 else 'next corner',y,656,46 if i==1 else 38,INKL,1,'Uns Sans')
    cx=860+(1-ss(k+1.6,k+2.9,u))*900   # the car
    if cx<1500: rr(c,cx-190,1190,400,130,36);O(c,ROSE,8);c.new_path();c.move_to(cx-110,1192);c.curve_to(cx-80,1080,cx+80,1080,cx+120,1192);c.close_path();O(c,(1,1,1),8);[ (c.new_path(),c.arc(cx+q,1326,52,0,7),O(c,(1,1,1),12)) for q in(-100,120)]
    sw=.075*math.sin(u*9)*mv
    a=P_(c,520,H_,A,t,look=mix(.7,-.7,ss(l,l+.4,u)),smile=.5,blush=.6,glowh=.8,fl=-.03-sw,fr=.03+sw,hl=(-.09,.30),hr=(.08,.32))
    b=P_(c,265,H_,B,t,look=.8,smile=.55,blush=.8,glowh=1,fl=-.03+sw,fr=.03-sw,hl=(-.055,.33),hr=mix((.09,.30),(.13,.02),r),br=1)
    for s in(-1,1): fx=265+s*(.03*H_)-(sw*H_*(-1 if s>0 else 1)) *-1;fx=265+((-.03+sw) if s<0 else (.03-sw))*H_;c.new_path();c.arc(fx+(10*s),GY-4,34,3.1416,0);c.close_path();O(c,ROSE,6);c.new_path();c.arc(fx+20*s,GY-34,10,0,7);O(c,(1,1,1),4)
    if r>0:
        for i in range(34): x=(i*137)%1160-40;y=560+((i*211+t*900)%820);ln(c,[(x,y),(x-10,y+44)],5,mix(PAPER,SOFT,r))
        x,y=b['hand'];ln(c,[(x,y+20),(x,y-190)],9);c.new_path();c.move_to(x-210,y-180);c.curve_to(x-170,y-330,x+170,y-330,x+210,y-180);[c.curve_to(x+210-140*i-40,y-215,x+210-140*i-100,y-215,x+210-140*(i+1),y-180) for i in range(3)];c.close_path();O(c,DEEP,7);fist(c,(x,y))
        def ins():
            c.new_path();c.arc(0,0,150,0,7);O(c,(1,1,1),9)
            for s in(-1,1): c.new_path();c.move_to(s*58-52,54);c.curve_to(s*58-56,-10,s*58+56,-10,s*58+52,54);c.close_path();O(c,ROSE,7);[ln(c,[(s*58+e*10-(10),-46-10),(s*58+e*4,-10)],9) for e in(0,)];c.new_path();c.arc(s*58,4,18,0,7);O(c,(1,1,1),5)
            ln(c,[(-120,58),(120,58)],5)
        pop(c,870,760,back(l+.75,l+1.1,u),ins)
def fivemore(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=620;s1=ss(l-.3,l+.15,u);s2=ss(m-.3,m+.15,u)
    def one():
        sd=ss(k-.1,k+.5,u)
        a=P_(c,300,H_,A,t,look=mix(.2,-.7,sd),lookv=.4*sd,smile=mix(.05,-.25,sd),brow=.8,blush=.4,glowh=.6,hl=(-.055,.33),hr=(.055,.33));bag(c,a['handl'][0]-4,a['handl'][1]+30)
        b=P_(c,790,H_,B,t,look=mix(-.3,-.8,sd),smile=mix(.1,.0,sd),brow=.8,blush=.6,glowh=1,hl=mix((-.055,.33),(-.17,.12),sd),bl=-1,hr=(.055,.33))
        pop(c,300,680,back(.2,.55,u),lambda:(cloudt(c,0,0,380,170,1,(1,1,1),.1),txt(c,'they want me',0,-8,46,INKL,1,'Uns Sans'),txt(c,'to go.',0,46,46,INKL,1,'Uns Sans')))
        pop(c,790,680,back(.9,1.25,u),lambda:(cloudt(c,0,0,380,170,1,ROSE,.1),txt(c,'please don’t',0,-8,46,INKL,1,'Uns Sans'),txt(c,'go.',0,46,46,INKL,1,'Uns Sans')))
    def two():
        P_(c,540,H_,G(1),t,look=.0,smile=.64,blush=.9,hl=(-.16,.17),hr=(.16,.17),bl=-1,br=1);kettle(c,540,1150,1.15,t);n=0
        for r in range(3):
            for q in range(2+(r==0)):
                for s in(-1,1): e=back(l+.1+n*.05,l+.4+n*.05,u);n+=1;x=540+s*(220+q*105+r*52);y=GY-4-r*88;pop(c,x,y,e,lambda:cup(c,-4*s,0,88,(ROSE,(1,1,1),PALE)[(q+r)%3],r==2,t))
    def three():
        h=ss(m+.7,m+1.4,u);sy=back(m+2.0,m+2.35,u)
        ln(c,[(930,GY-4),(930,700)],14);ln(c,[(880,GY-6),(980,GY-6)],14);ln(c,[(930,740),(885,712)],10);cy=mix(0,1,h)
        a=P_(c,mix(740,700,h),H_,A,t,look=mix(.8,-.8,ss(m+1.5,m+1.8,u)),smile=mix(.3,.62,h),blush=.7,glowh=1,hl=mix((-.055,.33),(-.20,.13),ss(m+2,m+2.5,u)),bl=-1,hr=to(720,H_,(mix(840,888,h),mix(1020,900,h))) if u<m+1.6 else (.055,.33),br=1)
        x,y=(mix(835,885,h),mix(1010,735,h));c.new_path();c.move_to(x-14,y);c.curve_to(x-70,y+20,x-78,y+250,x-84,y+330);c.line_to(x+72,y+330);c.curve_to(x+66,y+250,x+60,y+20,x+14,y);c.close_path();O(c,DEEP,7);ln(c,[(x-4,y+30),(x-6,y+326)],5)
        if u<m+1.6: fist(c,a['hand'])
        gl=ss(m+2.2,m+2.7,u);b=P_(c,310,H_,B,t,look=.8,smile=mix(.1,.64,gl),brow=.7,blush=mix(.4,1,gl),glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.20,.13),gl),br=1)
        say(c,560,735,['five more minutes.'],54,u,m+2.0,1,110,ROSE);thread(c,b['heart'],a['heart'],60,gl,t,n=gl)
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
for _n in 'h_tea kettle2 episode boxes doorway walkdown fivemore'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
