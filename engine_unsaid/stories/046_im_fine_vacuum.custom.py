# film 046: the vacuum says otherwise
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
def vacuum(c,hx,hy,fx,t,on=1,bx=None):   # (hx,hy) the hand; fx = the nozzle on the floor
    j=2.5*math.sin(t*60)*on;bx=bx if bx is not None else hx-230;fy=GY-20;d=1 if fx>hx else -1
    bz(c,(bx+60,GY-96),(bx+90,GY-330),(hx-d*90,hy+150),(hx-d*14,hy-26),22);bz(c,(bx+60,GY-96),(bx+90,GY-330),(hx-d*90,hy+150),(hx-d*14,hy-26),12,PALE)
    ln(c,[(hx-d*14,hy-26),(fx-d*10,fy-14+j)],15);c.new_path();c.move_to(fx-70,GY-4);c.line_to(fx-54,fy-20+j);c.line_to(fx+54,fy-20+j);c.line_to(fx+70,GY-4);c.close_path();O(c,ROSE,6)
    c.save();c.translate(bx,j);c.new_path();c.move_to(-86,GY-26);c.curve_to(-100,GY-150,-20,GY-164,30,GY-140);c.curve_to(84,GY-120,92,GY-80,90,GY-26);c.close_path();O(c,ROSE,7);[ (c.new_path(),c.arc(q,GY-24,23,0,7),O(c,(1,1,1),7)) for q in(-52,54)];rr(c,-52,GY-112,70,20,8);O(c,(1,1,1),4);c.new_path();c.arc(50,GY-86,9,0,7);O(c,DEEP if on>.5 else (1,1,1),4);c.restore()
    if on>.05:
        for i in range(3): z=(t*2+i/3)%1;ln(c,[(fx+d*(84+50*z),GY-24-i*22),(fx+d*(106+50*z),GY-28-i*26)],6,SOFT)
def brow_(c,x,y,s): ln(c,[(x-s,y-s*.5),(x-s*.2,y)],7);ln(c,[(x+s,y-s*.5),(x+s*.2,y)],7)
def armchair(c,x,front=0):
    if not front: rr(c,x-140,GY-430,250,380,50);O(c,PALE,8);rr(c,x-150,GY-190,290,140,24);O(c,PALE,8);[ln(c,[(x+q,GY-48),(x+q,GY-4)],14) for q in(-120,110)]
    else: rr(c,x-150,GY-262,240,56,28);O(c,(1,1,1),8);rr(c,x-140,GY-214,215,166,14);O(c,PALE,7)
def legsup(c,x,hy,h,t,e):   # nothing
    pass
def h_vacuum(c,u,t,at,d):   # "I'm fine", at full power
    floor(c,GY);k=at(1);H_=640;sw=math.sin(u*5.2);fx=600+110*sw;near_=ss(.35,.8,sw)
    # her armchair, facing him
    x=880;c.save();c.translate(2*x,0);c.scale(-1,1);armchair(c,x)
    up=.11*ss(-.1,.6,sw)
    o=person(c,x-20,GY-30-0,600,A,t,sit=1,look=.85,lookv=.25*near_,smile=-.05,brow=.8,lids=.62*0,mouth_o=.55*near_,blush=.4,glowh=.6,hl=(.05,.20),hr=(.12,.20),bl=1,br=1,drop=-.012*near_);c.restore()
    ax,ay=2*x-o['head'][0],o['head'][1]
    dg=ss(k+2.8,k+3.4,u)
    st=.05*sw;b=P_(c,300,H_,B,t,look=mix(.7,.1,ss(.9,1.2,u)*(1-ss(k,k+.4,u))),lookv=.35,smile=.0,brow=-.9,blush=.75,glowh=.9,lean=.05+.05*sw,hl=(.13+.05*sw,.20),hr=(.20+.05*sw,.17),bl=1,br=1,fl=-.10,fr=.08)
    vacuum(c,b['hand'][0],b['hand'][1],fx,t,1,130+14*sw);fist(c,b['hand']);fist(c,b['handl'])
    x_,y_=b['head'];
    for q in(-1,1):   # a little steam
        z=(t*1.1+q*.25)%1;c.new_path();c.arc(x_+q*(92+34*z),y_-20-70*z,12+12*z,0,7);c.set_line_width(5);c.set_source_rgba(*SOFT,(1-z));c.stroke()
    say(c,545,800,['I’m fine.'],60,u,-.35,1,-100)
    vr=.8+.2*math.sin(t*20);txt(c,'VRRRR',610,960+6*math.sin(t*30),70+10*near_,DEEP,(ss(1.0,1.2,u)*(1-ss(k-.2,k+.2,u)))*vr,'Uns Sans')
    if u>k+.15:
        for i in range(5): e=back(k+.2+i*.16,k+.5+i*.16,u);(e>.03) and heart(c,356+i*92,590,38*e*(1+.05*math.sin(t*5+i)),ROSE if i!=2 else DEEP)
        e=ss(k+3.0,k+3.4,u)
        if e>0: rays(c,540,585,52,76+5*math.sin(t*12),10,e,DEEP,6,-3.14,2.5)
def tabl(c,x0,x1,y,cl=(1,1,1),dy=0): rr(c,x0,y+dy,x1-x0,24,8);O(c,cl,7);[ln(c,[(q,y+24+dy),(q,GY-4)],14) for q in(x0+46,x1-46)]
def chips(c,x,y,n,t=0):
    c.save();c.translate(x,y);c.scale(1,.26);c.new_path();c.arc(0,0,88,0,7);c.restore();O(c,(1,1,1),6)
    for i in range(n): a=[(-44,-.9),(-22,-.35),(0,.15),(22,.55),(42,1.0),(-8,-.7),(14,-.1)][i];c.save();c.translate(x+a[0],y-14);c.rotate(a[1]*.6);rr(c,-7,-52,14,58,4);O(c,ROSE,4);c.restore()
def polite(c,u,t,at,d):   # suddenly, a guest in their own kitchen
    floor(c,GY);k=at(1);l=at(2);TY=1130;of=ss(.5,1.3,u)*(1-ss(l+.0,l+.5,u));m=ss(l+.1,l+.6,u)
    g=u-l-.9;r_=.5+.5*math.sin(g*8) if g>0 else 0;tx,ty=mix(715,632,r_),mix(TY-150,TY-60,r_);HX,HY=(tx-820)/620,(ty-(GY+70-.70*620))/620
    c.save();c.rectangle(-300,0,1700,TY+30);c.clip()
    # he is in a suit of manners: bow tie, napkin
    b=person(c,820,GY+70,620,B,t,look=mix(-.8,.55,ss(k-.2,k+.3,u)) if u<l else -.75,lookv=mix(0,-.2,ss(k,k+.4,u)),smile=mix(.14,.55,m),brow=mix(.3,.2,m),lids=.8*ss(k,k+.4,u)*(1-m),blush=.5,glowh=.8,hl=mix((-.07,.15),(HX,HY),m),hr=(.05,.15),bl=-1,br=1)
    a=person(c,255,GY+70,620,A,t,look=.8,smile=mix(mix(.45,-.05,ss(k+.6,k+1.3,u)),.42,m),brow=.6*ss(k+.6,k+1.3,u),lids=.62*ss(k+.6,k+1.3,u)*(1-m),blush=.4,glowh=.6,hl=(-.055,.33),hr=mix((.05,.15),(.19,.14),of),bl=1,br=1);c.restore()
    X,Y=b['sh'][0],b['sh'][1]+4;pt=1-m
    if pt>.02: c.save();c.translate(X,Y-6);c.scale(pt,pt);[ (c.new_path(),c.move_to(0,0),c.line_to(q*40,-24),c.line_to(q*40,24),c.close_path(),O(c,ROSE,5)) for q in(-1,1)];c.new_path();c.arc(0,0,9,0,7);O(c,ROSE,5);c.restore()
    tabl(c,80,1000,TY)
    ch=mix(300,560,of);chips(c,ch if u<l-.4 else 560,TY-10,7 if u<l+1.0 else 7-int(min(5,(u-l-1.0)*4)))
    if of>.2: fist(c,a['hand'])
    # his own tidy place: plate, knife, fork, a name card
    c.save();c.translate(800,TY-8);c.scale(1,.26);c.new_path();c.arc(0,0,72,0,7);c.restore();O(c,(1,1,1),6);ln(c,[(706,TY-6),(706,TY-70)],7);ln(c,[(894,TY-6),(894,TY-70)],7);fist(c,b['handl'],12);fist(c,b['hand'],12)
    if u<l+.3: say(c,760,720,['No, thank you.'],52,u,k+.05,1-ss(l,l+.3,u),50);say(c,700,598,['I’m quite all right.'],44,u,k+1.15,1-ss(l,l+.3,u),50) if 0 else None
    if m>0:   # how it normally goes
        if g>0 and r_<.6: c.save();c.translate(tx-8,ty-10);c.rotate(-.5);rr(c,-7,-44,14,56,4);O(c,ROSE,4);c.restore()
        (tx_:=back(l+.2,l+.55,u))>.03 and (c.save(),c.translate(540,680),c.rotate(-.04),c.scale(tx_,tx_),rr(c,-175,-60,350,112,14),O(c,ROSE,7),txt(c,'usually:',0,16,62,INKL,1,'Uns Sans'),c.restore())
def mug(c,x,y,s=1,col=(1,1,1),rot=0): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.arc(48,-52,26,-1.6,1.6);c.set_line_width(10);c.set_source_rgb(*INKL);c.stroke();rr(c,-48,-108,96,108,12);O(c,col,7);heart(c,0,-54,24,DEEP if col!=ROSE else (1,1,1));c.restore()
def spoon(c,x,y,rot=0): c.save();c.translate(x,y);c.rotate(rot);ln(c,[(0,0),(0,-84)],8);c.save();c.translate(0,-104);c.scale(.7,1);c.new_path();c.arc(0,0,25,0,7);c.restore();O(c,PALE,6);c.restore()
def mugs(c,u,t,at,d):   # the table takes it personally
    floor(c,GY);k=at(1);l=at(2);TY=1130;Q=[(k+.30,420),(k+1.25,530),(k+2.25,640)];imp=0
    for q,_ in Q:
        if u>q: imp+=math.exp(-(u-q)*7)*math.cos((u-q)*38)
    dy=10*imp;cur=next((i for i,(q,_) in enumerate(Q) if u<q+.18),None);ap=abs(imp)
    a=P_(c,945,630,A,t,look=-.8,lookv=.3*(1-ss(l,l+.4,u)),smile=-.05,mouth_o=.6*min(1,ap*1.6),brow=.8,blush=.4,glowh=.7,drop=-.03*max(0,imp),hl=(-.055,.33),hr=(.055,.33))
    lift=1;hx,hy=0,0
    if cur is not None:
        q,px=Q[cur];st=[q-1.2,Q[cur-1][0]+.25][cur>0];r=ss(st,q-.22,u);dn=ss(q-.12,q,u)
        tx=mix(300 if cur==0 else Q[cur-1][1]+20,px,r);ty=mix(TY-20,TY-270,r)*(1-dn)+(TY-6)*dn
    rl=ss(l,l+.5,u)
    X=(tx-165) if cur is not None else mix(Q[2][1]-165,300,ss(l-.2,l+.6,u));sh=(X,GY-.70*630)
    reach=(0.055,.33) if cur is None else ((tx-X)/630,(ty-90-sh[1])/630)
    if cur is None: reach=mix((.30,.10),(.055,.33),ss(Q[2][0]+.2,Q[2][0]+.6,u))
    b=P_(c,X,630,B,t,look=.8 if u<l else mix(.8,-.5,rl),lookv=mix(.3,-.2,rl),smile=-.02,brow=-.9,lids=.8*rl,blush=.75,glowh=.9,lean=.06 if cur is not None else 0,hl=(-.055,.33),hr=reach,br=1)
    tabl(c,330,800,TY,(1,1,1),dy)
    cup(c,752,TY-4+dy-46*max(0,imp),50,ROSE,0,t)
    def it(i,x,y,r=0):
        if i==1: spoon(c,x,y,.15+r)
        else: mug(c,x,y,1,(1,1,1) if i==0 else ROSE,r)
    for i,(q,px) in enumerate(Q):
        if u>q: it(i,px,TY-4+dy-26*max(0,imp)*(cur!=i),0)
        elif i==cur: it(i,tx,ty,.06*math.sin(t*20)*0);fist(c,(b['hand'][0],b['hand'][1]),14)
        if 0<=u-q<.45:
            e=ss(0,.10,u-q)*(1-ss(.28,.45,u-q));rays(c,px,TY-50,86,130,9,e,DEEP,9,-2.9,-.25);txt(c,['THUD','tink','THUD'][i],[470,600,735][i],TY-275,[72,56,80][i],INKL,ss(0,.05,u-q)*(1-ss(.35,.45,u-q)),'Uns Sans')
    if u>l+.3: say(c,650,TY-125,['what did I do?'],46,u,l+.45,1,-10);
def dog(c,x,y,t,look=0,ear=0,sit=1,s=1):   # Biscuit
    c.save();c.translate(x,y);c.scale(s,s);w=.25*math.sin(t*9)*(1-ear);c.save();c.translate(78,-40);c.rotate(w);bz(c,(0,0),(40,-6),(54,-40),(46,-78),15);c.restore()
    c.new_path();c.move_to(-66,0);c.curve_to(-70,-110,-50,-190,0,-196);c.curve_to(60,-190,104,-90,98,0);c.close_path();O(c,(1,1,1),7)
    c.new_path();c.move_to(20,0);c.curve_to(30,-70,96,-70,98,0);c.close_path();O(c,(1,1,1),6)
    for q in(-52,-18): rr(c,q-16,-96,32,94,14);O(c,(1,1,1),6)
    hx,hy=look*16,-232;c.save();c.translate(hx-6,hy);rr(c,-52,40,104,20,9);O(c,ROSE,5)
    c.new_path();c.arc(0,0,72,0,7);O(c,(1,1,1),7);c.save();c.scale(1,.72);c.new_path();c.arc(look*30,34,34,0,7);c.restore();O(c,PALE,5)
    for q in(-1,1):
        c.save();c.translate(q*54,-42);c.rotate(q*(.30-.5*ear));c.new_path();c.move_to(-q*20,-10);c.curve_to(q*26,-28,q*42,30,q*24,84);c.curve_to(q*4,96,-q*14,60,-q*20,-10);c.close_path();O(c,INKL,5);c.restore()
        c.new_path();c.arc(look*24+q*25,-14,8.5,0,7);c.set_source_rgb(*INKL);c.fill();ln(c,[(look*24+q*36,-32+ear*8),(look*24+q*16,-32-ear*10)],5)
    c.save();c.translate(look*32,12);c.scale(1,.72);c.new_path();c.arc(0,0,15,0,7);c.restore();c.set_source_rgb(*INKL);c.fill();ln(c,curve((look*32-14,34),(look*32+14,34),-5*ear+4*(1-ear)),5);c.restore();c.restore()
def biscuit(c,u,t,at,d):   # a message, sent via dog
    floor(c,GY);k=at(1);l=at(2);lk=math.sin(u*3.4) if u<l else 0;eg=ss(l,l+.5,u);H_=640;sl=ss(l+.9,l+2.2,u);cr_=ss(.2,.8,u)
    a=P_(c,890,H_,A,t,look=-.8,smile=-.05,brow=.8,mouth_o=.5*ss(k+.3,k+.7,u)*(1-eg),blush=.45,glowh=.7,hl=(-.055,.33),hr=(.055,.33))
    b=P_(c,215,H_,B,t,look=mix(.7,.9,ss(k+.2,k+.5,u))*1,lookv=.55,smile=.05,brow=-.5,blush=.6,glowh=.9,lean=.10*cr_,tilt=.05,hl=(-.03,.33),hr=mix((.055,.33),(.20,.20),cr_),br=1)
    c.save();c.rectangle(-300,0,1700,1500);c.clip();dx=540+0*sl
    dog(c,dx,GY+0,t,look=(-1 if lk>0 else 1)*min(1,abs(lk)*3) if u<l else 0,ear=mix(.15,1,eg),s=1.12);c.restore()
    say(c,375,745,['well, I would','have called.'],50,u,k+.05,1-ss(l-.15,l+.1,u),-60)
    say(c,770,735,['wouldn’t I,','Biscuit?'],0,u,k,0) if 0 else None
    say(c,540,1010,['…'],80,u,l+.1,1-ss(l+.6,l+.75,u),0) if u>l else None
    if u>l+.6:
        e=back(l+.7,l+1.1,u);c.save();c.translate(540,900);c.scale(max(.02,e),max(.02,e));c.rotate(-.04);rr(c,-190,-70,380,130,14);O(c,ROSE,7);txt(c,'no comment',0,16,58,INKL,1,'Uns Sans');c.restore()
def sigh(c,x,y,z,s=1):
    if 0<z<1: c.save();c.translate(x+s*60*z,y-14*z);c.scale(.5+.7*z,.5+.7*z);cloudy(c,0,0,34) if 0 else (rr(c,-44,-20,88,40,20),c.set_source_rgba(*PALE,1-z),c.fill_preserve(),c.set_source_rgba(*SOFT,1-z),c.set_line_width(5),c.stroke());c.restore()
def sofa_(c,x0,x1):
    rr(c,x0+10,GY-372,x1-x0-20,260,44);O(c,PALE,8);ln(c,[((x0+x1)/2,GY-366),((x0+x1)/2,GY-190)],5)
    rr(c,x0+20,GY-178,x1-x0-40,112,20);O(c,PALE,8);[ln(c,[(q,GY-66),(q,GY-6)],14) for q in(x0+60,x1-60)]
    for q in(x0-24,x1-56): rr(c,q,GY-268,80,204,32);O(c,(1,1,1),8)
def sofa(c,u,t,at,d):   # nothing is wrong, and he is getting nearer
    floor(c,GY);k=at(1);l=at(2);H_=620
    if u<l-.1 or 1:
        S=[1.0,k+1.0,k+2.35];st=sum(ss(q,q+.35,u) for q in S);dr=ss(l+1.3,l+2.1,u);X=mix(800,520,st/3);mv=max(math.sin(3.14*min(1,max(0,(u-q)/.35))) for q in S)
        sofa_(c,95,985)
        a=person(c,270,GY-44,H_,A,t,sit=1,look=.8*ss(1.2,1.5,u)*(1-ss(1.9,2.2,u))+.85*ss(k+1.2,k+1.6,u),smile=mix(.0,.5,dr),brow=.6*(1-dr),blush=.4,glowh=.7,hl=(.06,.20),hr=(.13,.20),bl=1,br=1,shadow=0)
        c.save();c.translate(2*X,0);c.scale(-1,1);o=person(c,X,GY-44-16*mv,H_,B,t,sit=1,look=mix(-.8,.75,ss(k+2.3,k+2.7,u))+0,lookv=-.3*(1-dr),smile=mix(-.12,.12,dr),brow=.7,blush=.7,lids=.35*(1-dr),glowh=.95,hl=(.06,.20),hr=(.13,.20),bl=1,br=1,shadow=0);c.restore()
        hx,hy=2*X-o['head'][0],o['head'][1]
        for q in(.55,k+.95,k+2.3): sigh(c,hx+70,hy+30,(u-q)/1.0)
        say(c,mix(760,760,0),735,['it’s nothing.'],54,u,.75,1-ss(k-.2,k+.1,u),30)
        if u>k+.7: txt(c,'haaah',hx+150 if 0 else 850,800,56,INKL,ss(k+.9,k+1.1,u)*(1-ss(k+1.9,k+2.1,u)),'Uns Ital')
        w=ss(l+.1,l+.6,u)
        if w>0:   # the wall in between turns out to be a door
            x0=(a['head'][0]+hx)/2+10;c.save();c.translate(0,-(1-w)*0)
            def wl():
                for r in range(9):
                    e=ss(l+.05*r,l+.3+.05*r,u)*(1-ss(l+1.2,l+1.7,u));y=GY-300-0-(r+1)*44
                    if e>.02: c.save();c.translate(540,560+r*0);c.restore()
            wl();c.restore()
            # drawn above them: a small wall, then a small open door
            wa=1-ss(l+1.2,l+1.5,u);cx,cy=770 if 0 else 800,850
            if wa>.02:
                def br():
                    for r in range(4):
                        for q in range(3): e=back(l+.1+.06*(r*3+q)*.6,l+.35+.06*(r*3+q)*.6,u);(e>.05) and (rr(c,cx-150+q*100+(24 if r%2 else 0)-12,cy-(r+1)*56,96*min(1,e),50,8),O(c,PALE,6))
                group(c,wa,br)
            if dr>0:
                def dd():
                    rr(c,cx-92,cy-260,184,264,6);O(c,(1,1,1),8);heart(c,cx-20,cy-120,46*(1+.06*math.sin(t*6)),ROSE);op=.62*dr;c.new_path();c.move_to(cx+92,cy-260);c.line_to(cx+92-184*(1-op),cy-260-26*op);c.line_to(cx+92-184*(1-op),cy+4+16*op);c.line_to(cx+92,cy+4);c.close_path();O(c,ROSE,8);c.new_path();c.arc(cx+92-184*(1-op)+20,cy-124,8,0,7);c.set_source_rgb(*INKL);c.fill()
                group(c,ss(0,.4,dr),dd)
def quiz(c,u,t,at,d):   # the hardest quiz in the world
    floor(c,GY);k=at(1);l=at(2);H_=620;TY=1080
    for i in range(9): x=190+i*88;c.new_path();c.arc(x,540,13,0,7);O(c,ROSE if int(t*4+i)%2 else (1,1,1),5)
    b=P_(c,205,H_,B,t,look=.8,smile=mix(.12,.0,0),brow=-.4,blush=.6,glowh=.9,hl=(-.055,.33),hr=(.13,.17),br=1)
    x,y=b['hand'];c.save();c.translate(x+14,y-6);c.rotate(-.12);rr(c,-34,-60,76,96,6);O(c,(1,1,1),6);txt(c,'?',4,10,60,DEEP,1);c.restore();fist(c,(x,y))
    sw=ss(k,k+.4,u);hn=ss(l+1.3,l+1.7,u);j=.004*math.sin(t*40)*sw*(1-hn)
    c.save();c.rectangle(-300,0,1700,TY+20);c.clip();a=P_(c,810,H_,A,t,look=mix(-.8,.0,sw)*(1-hn)-.8*hn,lookv=mix(0,-.5,sw)*(1-hn),smile=mix(-.05,.1,hn),mouth_o=0 if hn else .35*(1-sw)+.0,brow=.9,blush=.6,glowh=.7,drop=j,lids=.0,hl=(-.09,.24),hr=(.09,.24),bl=1,br=-1);c.restore()
    x_,y_=a['head']
    for q in(0,.5): z=(t*.9+q)%1;c.save();c.translate(x_+(82 if q else -84),y_-10+90*z);c.scale(8,12);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*SOFT,(1-z)*sw*(1-hn));c.fill()
    rr(c,660,TY,300,GY-TY-4,16);O(c,ROSE,8);rr(c,640,TY-22,340,34,12);O(c,(1,1,1),7);rr(c,730,TY+60,160,110,14);O(c,(1,1,1),6)
    n=max(0,4-int(max(0,(u-k)/.95))) if u>k else 4;txt(c,str(n),810,TY+142,90,INKL if n else DEEP,1)
    say(c,265,748,['anything you want','to tell me?'],42,u,.9,1-ss(k+.0,k+.2,u)*0,-50)
    W_=[(k+.05,'the bins?'),(k+.85,'her birthday?'),(k+2.0,'MY birthday?')]
    for i,(q,s) in enumerate(W_):
        nx=W_[i+1][0] if i<2 else l+1.2
        if q<=u<nx: e=back(q,q+.3,u);cloudt(c,790,680,430,124,1,(1,1,1),1);c.save();c.translate(790,703);c.scale(max(.05,e),max(.05,e));txt(c,s,0,0,54,INKL,1,'Uns Sans');c.restore()
    if hn>0: say(c,775,745,['…are you okay?'],54,u,l+1.4,1,40,ROSE)
def signlight(c,u,t,at,d):   # a sign only he can see; then the sentence
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=640;of=ss(l+2.0,l+2.2,u);sg=1-ss(k-.3,k+.2,u);sit=ss(k+1.0,k+1.9,u);tk=ss(l+2.5,l+2.8,u);hp=ss(m+.2,m+1.0,u)
    vx=ss(l-.1,l+.5,u)
    # the great flashing sign over his head, and what she sees
    if sg>0:
        def S_():
            on=int(t*3)%2;rr(c,70,560,440,150,18);O(c,ROSE,8);txt(c,'I’M HURT',290,660,84,INKL,1,'Uns Sans')
            for i in range(9):
                for y in(560,710): c.new_path();c.arc(90+i*50,y,10,0,7);O(c,DEEP if (i+on)%2 else (1,1,1),4)
            z=ss(1.0,1.5,u);cloudt(c,820,640,280,130,z,(1,1,1),1);txt(c,'hungry?',820,658,56,INKL,z,'Uns Sans')
        group(c,sg,S_)
    bx=300;b=P_(c,bx,H_,B,t,look=mix(.75,.8,tk),lookv=.35*vx*(1-of),smile=mix(mix(-.15,.0,tk),.5,hp),brow=mix(.8,.5,hp),lids=.3*(1-tk),blush=.6,glowh=mix(.7,1,tk),lean=.03*vx*(1-hp),hl=(-.055,.33),hr=mix(mix((.055,.33),(.17,.20),vx),(.225,.20),hp),br=mix(1,1,hp))
    if vx>0 and hp<1:
        def V(): vacuum(c,b['hand'][0],b['hand'][1],545+18*math.sin(t*8)*(1-of),t,1-of,110)
        group(c,vx*(1-hp),V);fist(c,b['hand'])
        if of<1: txt(c,'vrrrr',560,1170+5*math.sin(t*30),56,DEEP,vx*(1-of),'Uns Ital')
    ax=mix(840,760,sit) if 0 else mix(850,mix(850,592,hp),1);
    # she takes a stool and stays
    if sit>.02: e=1;group(c,ss(0,.4,sit)*(1-hp),lambda:(rr(c,ax-80,GY-176+0,170,28,10),O(c,ROSE,7),[ln(c,[(ax+q,GY-148),(ax+q*1.2,GY-4)],12) for q in(-56,62)]))
    s_=sit*(1-hp)
    c.save();c.translate(2*ax,0);c.scale(-1,1);a=P_(c,ax,H_,A,t,sit=s_,look=.8,lookv=0,smile=mix(.05,.5,max(hp,.5*sit)),brow=.6*(1-hp),blush=.5,glowh=mix(.6,1,sit),hl=(-.055,.33) if s_<.3 else (.02,.20),hr=mix((.055,.33),(.225,.20),hp) if s_<.3 else (.09,.20),br=1);c.restore()
    H2=(2*ax-a['heart'][0],a['heart'][1])
    say(c,790,800,['are you okay?'],56,u,k+1.9,1-ss(l-.1,l+.2,u),40)
    say(c,360,720,['that hurt a bit.'],58,u,l+2.6,1-ss(m+.6,m+.9,u)*0,-50,ROSE)
    if hp>.4: thread(c,b['heart'],H2,-50,ss(.4,1,hp),t,n=ss(.4,1,hp))
for _n in 'h_vacuum polite mugs biscuit sofa quiz signlight'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
