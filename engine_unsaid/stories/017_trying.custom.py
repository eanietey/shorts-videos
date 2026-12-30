# film 017: that burnt toast was a love letter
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

BLK=(.20,.19,.22)
def toast(c,x,y,s,burn=1,rot=0,h=1,bite=0):   # a slice, face on
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-60,70);c.line_to(-60,-10);c.curve_to(-104,-30,-84,-86,-40,-78);c.curve_to(-20,-92,20,-92,40,-78);c.curve_to(84,-86,104,-30,60,-10);c.line_to(60,70);c.close_path();O(c,INKL if burn else ROSE,8)
    if h>0: heart(c,0,2,38*h,ROSE if burn else DEEP)
    if bite>0: [ (c.new_path(),c.arc(44+q*18,-70+q*30+8,24*bite,0,7),c.set_source_rgb(*PAPER),c.fill()) for q in(0,1)]
    c.restore()
def smoke(c,x,y,t,a=1,n=3):
    [ln(c,[(x+(i-(n-1)/2)*42+12*math.sin(j*.8+t*3+i),y-j*17) for j in range(8)],7,mix(PAPER,SOFT,a)) for i in range(n)]
def plate(c,x,y,w=190): c.save();c.translate(x,y);c.scale(1,.16);c.new_path();c.arc(0,0,w/2,0,7);c.restore();O(c,(1,1,1),6)
def h_toast(c,u,t,at,d):
    floor(c,GY);k=at(1);H_=640;g=ss(-.2,.55,u);w=ss(.9,1.4,u)
    b=P_(c,300,H_,B,t,look=.8,smile=mix(.1,.5,w),brow=.9,blush=.9,glowh=1,hl=(-.055,.33),hr=mix((.14,.2),(.24,.10),g),br=1)
    a=P_(c,840,H_,A,t,look=-.8,lookv=.2,smile=mix(.0,.64,w),brow=.7*(1-w),blush=mix(.3,.9,w),glowh=w,hl=mix((-.055,.33),(-.13,.02),w),bl=-1,hr=(.055,.33))
    x,y=b['hand'];x+=60;plate(c,x,y-6,210);smoke(c,x,y-190,t);toast(c,x,y-86,1.12,1,.04*math.sin(t*2),back(.75,1.15,u) if u>.75 else 0);fist(c,b['hand'])
    if u>k-.05:
        for i in range(5): pop(c,540+(i-2)*172,665,back(k+.1+i*.13,k+.45+i*.13,u),lambda:toast(c,0,0,.78,i%2==0,(-.1,.08)[i%2],1))
def win(c,w,h,s,face='Uns Sans'): rr(c,-w/2,-h/2,w,h,12);O(c,(1,1,1),6);rr(c,-w/2,-h/2,w,34,12);O(c,ROSE,5);txt(c,s,0,h/2-22,34,INKL,1,face)
def elevtabs(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;s=ss(l-.35,l+.1,u);TY=1150
    def one():
        b=P_(c,300,H_,B,t,look=.7,lookv=-.2 if u>k+1 else .3,smile=.1,brow=.8,blush=.4,glowh=.9,hl=(.06,.27),hr=to(300,H_,(470,TY-14)),bl=1,br=1)
        tabl(c,400,880,TY);c.new_path();c.move_to(500,TY-2);c.line_to(560,TY-150);c.line_to(790,TY-150);c.line_to(730,TY-2);c.close_path();O(c,(1,1,1),7);heart(c,650,TY-74,24,DEEP);rr(c,460,TY-14,270,14,5);O(c,PALE,5);fist(c,b['hand'])
        T=['cheer up','sad how to','soup?','hugs: how','is cake ok','jokes','clean jokes','good jokes','balloons','what to say','what NOT to']
        for i,s_ in enumerate(T): r,q=divmod(i,4);pop(c,205+q*222+(r%2)*0+(110 if r==2 else 0),548+r*92,.92*back(k+.2+i*.17,k+.45+i*.17,u),lambda:win(c,214,86,s_),.03*(-1)**i)
    def two():
        by=back(l+.2,l+.7,u)
        b=P_(c,310,H_,B,t,look=.8,smile=.6,brow=.6,blush=.8,glowh=1,hl=(-.16,.06),bl=1,hr=(.23,.13),br=1)
        x,y=b['hand'];bowl(c,x+14,y-2,1.0,t);fist(c,(x,y));hx,hy=b['handl'];X,Y=hx-28+6*math.sin(t*2),695+8*math.sin(t*2.4)
        if by>.03: ln(c,curve((hx,hy),(X,Y+110),0,12,8,t),5);c.save();c.translate(X-0,Y);c.scale(by,by);c.new_path();c.save();c.scale(1,1.08);c.arc(0,-10,138,0,7);c.restore();O(c,ROSE,8);txt(c,'happy',0,-22,48,INKL,1,'Uns Sans');txt(c,'retirement!',0,34,44,INKL,1,'Uns Sans');c.restore()
        fist(c,(hx,hy));z=ss(l+2.4,l+2.9,u)
        P_(c,830,H_,A,t,look=mix(-.6,-.8,z),lookv=mix(.3,-.4,z),smile=mix(-.25,.64,z),brow=.8*(1-z),blush=mix(.2,.8,z),glowh=mix(.3,1,z),hl=mix((-.055,.33),(-.05,-.03),z),bl=-1,hr=(.055,.33))
        say(c,820,730,['I’m 26.'],56,u,l+3.05,1,30)
    slide(c,-s,one);slide(c,1-s,two)
def bowl(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);[ln(c,[(i*30+7*math.sin(j*.9+t*3+i),-66-j*12) for j in range(6)],5,SOFT) for i in(-1,0,1)]
    c.new_path();c.move_to(-86,-52);c.curve_to(-80,16,80,16,86,-52);c.close_path();O(c,ROSE,7);rr(c,-96,-62,192,18,9);O(c,(1,1,1),6);c.restore()
def rehearse(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;s=ss(l+.95,l+1.4,u)
    pt=[(k-.05,k+.62,'I’m sorry.'),(k+1.1,k+1.95,'I am SO sorry.'),(k+2.35,k+3.0,'sorry, but…')]
    def one():
        X=790;rr(c,X-170,760,340,GY-800,90);O(c,PALE,12);rr(c,X-146,784,292,GY-848,70);O(c,(1,1,1),5);ln(c,[(X-110,GY-40),(X-140,GY-4)],14);ln(c,[(X+110,GY-40),(X+140,GY-4)],14)
        i=sum(u>q[0] for q in pt);no=any(q[1]<u<q[1]+.45 for q in pt);kw=dict(smile=-.2 if no else .1,brow=.9 if not no else -.3,blush=.7,lids=.9 if no else 0)
        hr={0:(.055,.33),1:(.11,.14),2:(.15,.0),3:(.18,.16)}[i]
        c.save();rr(c,X-146,784,292,GY-848,70);c.clip();P_(c,X,560,B,t,look=-.6,hr=(.055,.33),hl=(-hr[0],hr[1]),bl=-1,**kw);c.restore();[ln(c,[(X+60+q*34,840),(X+110+q*34,800)],5,SOFT) for q in(0,)]
        P_(c,270,H_,B,t,look=.8,glowh=.9,hl=(-.055,.33),hr=hr,br=1,**kw)
        for a_,b_,s_ in pt:
            if a_<u<b_+.5 and u<l:
                say(c,420,725,[s_],52,u,a_,1-ss(b_+.35,b_+.5,u),-90);z=ss(b_,b_+.15,u);(z>0) and ln(c,[(290,690),(290+260*z,690)],11,DEEP)
        n=int(mix(3,8,ss(l-.1,l+.6,u)))
        if u>l-.1: e=back(l-.1,l+.2,u);pop(c,430,690,e,lambda:(txt(c,'take '+str(n),0,20,84,DEEP,1,'Uns Sans')))
    def two():
        g=ss(l+1.7,l+2.2,u);P_a=P_(c,810,H_,A,t,look=-.8,smile=mix(-.15,.5,g),brow=.5*(1-g),blush=mix(.3,.9,g),glowh=mix(.4,1,g),hl=(-.055,.33),hr=(.055,.33))
        b=P_(c,300,H_,B,t,look=.8,smile=mix(-.1,.4,g),brow=.9,blush=1,glowh=1,hl=(-.055,.33),hr=(.11,.11),br=1);say(c,440,735,['I’m sorry.'],62,u,l+1.35,1,-100,ROSE);txt(c,'take 9',800,690,56,DEEP,ss(l+1.5,l+1.8,u),'Uns Ital');thread(c,b['heart'],P_a['heart'],50,g,t,n=g)
    if s<1: slide(c,-s,one)
    if s>0: slide(c,1-s,two)
def plant(c,x,y,s,k,t,droop=0,wet=0):
    c.save();c.translate(x,y);c.scale(s,s)
    for i in range(5):
        an=-1.5708+(i-2)*.42+.04*math.sin(t*2+i);L_=150-abs(i-2)*18;p=(math.cos(an)*L_,-80+math.sin(an)*L_+droop*40);ln(c,[(0,-80),p],7);c.save();c.translate(*p);c.rotate(an+droop*.8*(1 if i>2 else -1));c.scale(1,.46);c.new_path();c.arc(0,0,40,0,7);c.restore();O(c,(ROSE if k else (1,1,1)),6)
    c.new_path();c.move_to(-62,-90);c.line_to(62,-90);c.line_to(46,0);c.line_to(-46,0);c.close_path();O(c,(1,1,1),7);rr(c,-70,-104,140,24,6);O(c,PALE,6);c.restore()
def can(c,x,y,rot,t,w):
    c.save();c.translate(x,y);c.rotate(rot);c.new_path();c.arc(-40,-6,48,1.8,4.6);c.set_line_width(10);c.set_source_rgb(*INKL);c.stroke();ln(c,[(50,20),(130,-50)],20);ln(c,[(50,20),(130,-50)],8,DEEP);rr(c,-54,-52,108,104,12);O(c,DEEP,7);c.new_path();c.arc(138,-56,20,0,7);O(c,(1,1,1),6);c.restore()
    if w>0:
        q=(x+math.cos(rot)*140-math.sin(rot)*-56,y+math.sin(rot)*140+math.cos(rot)*-56)
        for i in range(12): z=(t*2.2+i/12)%1;ln(c,[(q[0]+(i%4-1)*16+z*26,q[1]+16+z*150),(q[0]+(i%4-1)*16+z*28,q[1]+36+z*150)],6,mix(PAPER,DEEP,w))
def plants(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;s=ss(l-.35,l+.05,u)
    def one():
        w=ss(k+1.1,k+1.4,u);T1=1180;rr(c,520,T1,500,20,8);O(c,PALE,6);[ln(c,[(q,T1+20),(q,GY-4)],13) for q in(560,980)]
        [plant(c,x,T1,.88,i%2,t+i,.0) for i,x in enumerate((610,770,930))]
        z=.5+.5*math.sin((u-k-1.2)*2.2);b=P_(c,mix(250,mix(300,480,z),w),H_,B,t,look=.8,lookv=mix(-.2,.2,w),smile=mix(.1,.4,w),brow=.7,blush=.5,glowh=1,hl=(-.055,.33),hr=mix((.10,.24),(.18,-.0),w),br=1)
        x,y=b['hand'];can(c,x+30,y+10*(1-w)+30,.35*w,t,w);fist(c,(x-10,y))
        pop(c,300,690,back(k+.0,k+.3,u)*(1-ss(k+1.2,k+1.4,u)) ,lambda:(cloudt(c,0,0,300,130,1,(1,1,1),0),txt(c,'plant = ?',0,16,52,INKL,1,'Uns Sans')))
        if w>.5: [ (c.save(),c.translate(620+i*150,GY+14),c.scale(1,.18),c.new_path(),c.arc(0,0,60*ss(k+1.6,k+2.6,u)+1,0,7),c.restore(),c.set_source_rgb(*ROSE),c.fill()) for i in range(3)]
    def two():
        X=690;T1=1170;c.save();c.translate(X,GY+10);c.scale(1,.13);c.new_path();c.arc(0,0,mix(120,330,ss(l,l+1.8,u)),0,7);c.restore();c.set_source_rgb(*ROSE);c.fill()
        rr(c,X-120,T1,240,20,8);O(c,PALE,6);[ln(c,[(q,T1+20),(q,GY-4)],13) for q in(X-80,X+80)];plant(c,X,T1,1.45,1,0)
        e=back(l+.45,l+.8,u);pop(c,X+215,T1-120,e,lambda:(ln(c,[(-150,60),(-90,10)],5),rr(c,-104,-46,250,96,8),O(c,(1,1,1),6),txt(c,'100% plastic',20,16,40,DEEP,1,'Uns Sans')),.08)
        b=P_(c,255,H_,B,t,look=.8,smile=.64,brow=.4,blush=.9,glowh=1,hl=(-.055,.33),hr=(.22,.0),br=1);x,y=b['hand'];can(c,x+30,y+30,.35,t,1);fist(c,(x-10,y))
        say(c,290,715,['growing nicely.'],48,u,l+1.1,1,-30)
    slide(c,-s,one);slide(c,1-s,two)
def okay_(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;g=ss(l+1.2,l+1.5,u)
    X,Y=700,860;rr(c,X-190,Y-290,380,620,44);O(c,(1,1,1),11);rr(c,X-50,Y-272,100,20,10);O(c,INKL,2)
    rr(c,X-160,Y-210,250,84,28);O(c,PALE,5);txt(c,'rough day.',X-36,Y-154,46,INKL,1,'Uns Sans')
    on=(k-.05<u<k+.55) or (k+1.35<u<l+1.15)
    if u<k-.1: on=True
    if on: rr(c,X+10,Y-90,150,78,30);O(c,ROSE,6);[ (c.new_path(),c.arc(X+48+i*37,Y-50-9*max(0,math.sin(t*8-i)),10,0,7),c.set_source_rgb(*INKL),c.fill()) for i in range(3)]
    if g>0:
        def f(): rr(c,-130,-52,260,104,34);O(c,ROSE,6);txt(c,'okay',-36,17,56,INKL,1,'Uns Sans');c.save();c.translate(74,0);[ln(c,[(math.cos(i*.785+t*.5)*28,math.sin(i*.785+t*.5)*28),(math.cos(i*.785+t*.5)*40,math.sin(i*.785+t*.5)*40)],6,DEEP) for i in range(8)];c.new_path();c.arc(0,0,19,0,7);O(c,(1,1,1),5);c.restore()
        pop(c,X+34,Y-30,back(l+1.2,l+1.5,u),f)
    q=ss(l-.1,l+.9,u);pop(c,X,Y+170,back(l-.15,l+.15,u),lambda:clockf(c,0,0,84,12,6*q))
    sw=(1-g)*ss(k,k+.4,u);b=P_(c,260,H_,B,t,look=.7,lookv=.5*(1-g),smile=mix(-.15,.6,g),brow=.9*(1-g)+.2,blush=mix(.5,1,g),glowh=1,drop=.004*math.sin(t*28)*sw,hl=(.02,.19),hr=(.13,.15),bl=1,br=1);x,y=b['hand'];c.save();c.translate(x,y-34);c.rotate(.12);rr(c,-24,-44,48,88,9);O(c,(1,1,1),6);c.restore();fist(c,(x,y));fist(c,b['handl'])
    if sw>.3: hx,hy=b['head'];[ (c.new_path(),c.move_to(hx+a_,hy+b_-18),c.curve_to(hx+a_+14,hy+b_,hx+a_+10,hy+b_+14,hx+a_,hy+b_+14),c.curve_to(hx+a_-10,hy+b_+14,hx+a_-14,hy+b_,hx+a_,hy+b_-18),O(c,ROSE,4)) for a_,b_ in((-104,-20+20*math.sin(t*3)),(104,-50+16*math.sin(t*3+1)))]
def blanket(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=620;go=ss(k+2.0,k+2.6,u);bk=ss(l+.5,l+1.2,u);cv=ss(l+1.25,l+1.7,u);n=ss(l+2.1,l+2.7,u)
    sofa(c,420,980,H_);clockf(c,880,690,82,8,mix(0,10,ss(l-.1,l+.8,u)))
    a=P_(c,640,H_,A,t,sit=1,look=mix(-.75,-.5,n),lookv=mix(.1,.3,go*(1-n)),smile=mix(-.15,.45,n),brow=.7*(1-n),blush=mix(.2,.9,n),glowh=.0,hl=(.05,.21),hr=(.12,.20),bl=1,br=1)
    if cv>0:
        x=640;y=GY-.535*H_;c.save();c.translate(0,-60*(1-cv));c.new_path();c.move_to(x-34,y+6);c.curve_to(x-130,y+50,x-120,y+190,x-112,y+280);c.line_to(x+205,y+280);c.curve_to(x+200,y+190,x+120,y+120,x+34,y+6);c.close_path();O(c,ROSE,7);[ln(c,[(x-100+i*26,y+280),(x-100+i*26,y+300)],6) for i in range(12)];[bz(c,(x+q,y+60),(x+q-10,y+120),(x+q-6,y+200),(x+q-8,y+262),4,DEEP) for q in(-60,0,60)];c.restore();heart(c,x+6,y+110,26*n+.1,DEEP)
    X=mix(mix(230,-170,go),240,bk);w=.05*math.sin(u*16)*((0<go<1) or (0<bk<1));hd=bk*(1-cv)
    b=P_(c,X,640,B,t,look=mix(.8,-.8,(go>.05)*(bk<.05)),smile=mix(.15,.5,n),brow=.6,blush=.6,glowh=1,fl=-.042-w,fr=.042+w,hl=mix((-.055,.33),(.12,.17),hd),hr=mix((.055,.33),(.17,.16),hd),bl=1,br=1)
    if hd>.05: x,y=b['hand'];rr(c,x-60,y-40,130,64,14);O(c,ROSE,7);ln(c,[(x-56,y-8),(x+64,y-8)],5);fist(c,(x,y+18))
    say(c,585,750,['I’m fine.'],56,u,k+.05,1-ss(k+1.9,k+2.1,u),20);say(c,250,715,['okay.'],58,u,k+1.45,1-ss(k+2.0,k+2.2,u),-20)
def eattoast(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=630;s1=ss(l-.3,l+.15,u);s2=ss(m-.3,m+.15,u)
    def one():
        g=ss(k-.1,k+.5,u);o=ss(k+.2,k+.7,u)
        b=P_(c,250,H_,B,t,look=.7,smile=-.15+.3*g,brow=.9,blush=.6,glowh=.9,hl=(-.055,.33),hr=(.055,.33));a=P_(c,810,H_,A,t,look=-.5,lookv=.4,smile=mix(.05,.64,o),blush=mix(.2,1,o),glowh=o,hl=(-.06,.18),hr=(.06,.18),bl=-1,br=1)
        pop(c,300,680,back(.3,.65,u),lambda:(cloudt(c,0,0,400,170,1,(1,1,1),-.1),txt(c,'too much?',0,-8,46,INKL,1,'Uns Sans'),txt(c,'too weird?',0,46,46,INKL,1,'Uns Sans')))
        x,y=810,a['hand'][1]-20;rr(c,x-66,y-50,132,96,6);O(c,(1,1,1),6);heart(c,x,y,22+20*o,DEEP);fist(c,a['hand']);fist(c,a['handl']);e=back(k+.5,k+.9,u) if u>k+.5 else 0
        [heart(c,810+q*mix(40,150,min(1,e)),770-abs(1-abs(q))*60*e+8*math.sin(t*3+q),26*min(1,e),DEEP) for q in(-1,0,1) if e>0]
    def two():
        T1=1170;b=P_(c,320,H_,G(1),t,look=.8,smile=.3,brow=1,blush=.3,hl=(-.055,.33),hr=to(320,H_,(490,T1-60)),br=1);rr(c,540,T1,380,GY-T1-2,10);O(c,(1,1,1),8);rr(c,590,T1+70,280,110,10);O(c,PALE,6);rr(c,590,T1-46,220,44,14);O(c,INKL,5);ln(c,[(600,T1-34),(480,T1-60)],16);smoke(c,700,T1-60,t,1,5)
        j=6*math.sin(t*30);[ln(c,[(690+q*50,T1-50),(690+q*60+j,T1-110-(q==0)*30)],16,DEEP) for q in(-1,0,1)];fist(c,b['hand']);say(c,330,735,['it’s… crispy.'],54,u,l+.7,1,-20)
    def three():
        e=ss(m+.6,m+.95,u);bt=u>m+1.0;dn=ss(m+1.4,m+1.8,u);g=ss(m+1.9,m+2.5,u);ch=(1-dn)*bt
        a=P_(c,800,H_,A,t,look=-.8,smile=mix(.3,.64,g),lids=.6*ch,blush=.8,glowh=1,hl=mix(mix((-.17,.10),(-.13,-.04),e),(-.17,.10),dn),bl=-1,hr=(.055,.33));x,y=a['handl'];toast(c,x-14,y-54,.72,1,-.12,1,1 if bt else 0);fist(c,(x,y))
        (ch>0) and rays(c,x,y-60,84,120,7,ch,DEEP,8,-2.9,-.6);(ch>0) and txt(c,'CRUNCH',560,700,84,INKL,ch,'Uns Sans')
        b=P_(c,290,H_,B,t,look=.8,smile=mix(.05,.64,g),brow=.9*(1-g),blush=mix(.5,1,g),glowh=1,hl=mix((-.03,.18),(-.055,.33),g),hr=mix((.03,.18),(.055,.33),g),bl=-1,br=1);say(c,600,735,['I can see','you trying.'],54,u,m+1.95,1,150,ROSE);thread(c,b['heart'],a['heart'],60,g,t,n=g)
    if s1<1: slide(c,-s1,one)
    if s1>0 and s2<1: slide(c,1-s1-s2,two)
    if s2>0: slide(c,1-s2,three)
for _n in 'h_toast elevtabs rehearse plants okay_ blanket eattoast'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
