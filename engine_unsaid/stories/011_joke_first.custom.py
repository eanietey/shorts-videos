# film 011: the joke arrives first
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
def crackheart(c,x,y,s,rot=0,fix=1):   # a broken heart with a plaster on it
    c.save();c.translate(x,y);c.rotate(rot);heart(c,0,0,s,ROSE);c.new_path();c.move_to(0,s*.55);c.curve_to(-s*1.05,-s*.12,-s*.55,-s*.82,0,-s*.28);c.curve_to(s*.55,-s*.82,s*1.05,-s*.12,0,s*.55);c.close_path();O(c,ROSE,6)
    ln(c,[(0,-s*.28),(-s*.13,-s*.08),(s*.10,s*.05),(-s*.07,s*.22),(0,s*.40)],5)
    if fix: c.save();c.translate(s*.22,-s*.18);c.rotate(-.5);rr(c,-s*.28,-s*.10,s*.56,s*.20,s*.09);O(c,(1,1,1),4);c.restore()
    c.restore()
def ring(c,x,y,r,e,t):   # look here
    if e<=.02: return
    for i in range(14):
        if i/14<e: a=i*.4488+t*.25;c.new_path();c.arc(x,y,r,a,a+.27);c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(*DEEP);c.stroke()
def haha(c,x,y,s,t,a): txt(c,'ha ha',x,y+8*math.sin(t*5),s,INKL,a*(.75+.25*math.sin(t*5)),'Uns Ital')
def h_juggle(c,u,t,at,d):   # three broken hearts, thrown up like nothing
    floor(c,GY);k=at(1);H_=650;f=ss(1.75,1.8,u);aw=ss(k+.9,k+1.5,u);dr=ss(k+1.5,k+2.2,u);sl=ss(1.8,2.1,u)*(1-ss(k-.3,k+.2,u))
    T_=1.5;hold=ss(k+1.2,k+1.6,u);X=660;L_=(X-.21*H_,GY-.70*H_+.13*H_);R_=(X+.21*H_,L_[1])
    bob=lambda z:.03*math.sin(u*2*math.pi/T_*1.5+z)*(1-hold)
    a=P_(c,215,H_,A,t,look=mix(.8,-.7,aw),lookv=-.2*(1-aw),smile=.66,lids=.25*(1-aw),blush=.6,glowh=.8,tilt=-.04*math.sin(t*8)*(1-aw),drop=.006*abs(math.sin(t*8))*(1-aw),hl=(-.055,.33),hr=mix((.04,.16),(.055,.33),aw),br=1)
    b=P_(c,X,H_,B,t,look=mix(-.35,-.8,ss(k,k+.5,u)*(1-0)),lookv=mix(-.8,.0,hold),smile=mix(mix(.66,.1,sl),-.16,dr),brow=.55*sl+.8*dr,blush=.4,lids=.2*dr,hl=(-.21,.13+bob(0)),hr=(.21,.13+bob(2)),bl=-1,br=1)
    n=2 if f else 3
    for i in range(3):
        if i==2 and f: continue
        ph=((u+.25)/T_+i/3)%1;side=int((u+.25)/T_+i/3)%2;p,q=(L_,R_) if side==0 else (R_,L_);y=1-abs(2*ph-1)**3.4;x_,y_=mix(p[0],q[0],ph),L_[1]-34-320*y;tx,ty=((L_[0],L_[1]-34),(R_[0],R_[1]-34))[i%2];crackheart(c,mix(x_,tx,hold),mix(y_,ty,hold),70,.35*math.sin(u*4+i*2)*(1-hold))
    if f:   # one gets away
        z=(u-1.75)/.62;y=min(GY-34,690+(GY-34-690)*z*z) if z<1 else GY-34-60*abs(math.sin((u-2.37)*7))*math.exp(-(u-2.37)*4);crackheart(c,mix(790,905,min(1,z)),y,70,mix(.2,1.2,min(1,z)))
    for i,(x,y) in enumerate(((120,735),(385,705))): haha(c,x,y,56,t+i,1-ss(k+1.0,k+1.5,u))
    x,y=b['head'];ring(c,x,y,122,ss(k+3.0,k+3.7,u),t)
def goalball(c,x,y,rot):
    c.save();c.translate(x,y);c.new_path();c.arc(0,0,50,0,7);O(c,(1,1,1),6);c.rotate(rot);txt(c,'?',0,25,74,DEEP,1,'Uns Serif');c.restore()
def goalie(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);x0,x1,yt=430,1030,640;H_=600;c.set_line_cap(1)
    for i in range(1,12): x=x0+(x1-x0)*i/12;ln(c,[(x,yt+8),(x,GY)],3,SOFT)
    for i in range(1,14): y=yt+(GY-yt)*i/14;ln(c,[(x0,y),(x1,y)],3,SOFT)
    c.new_path();[c.line_to(*p) for p in((x0,GY),(x0,yt),(x1,yt),(x1,GY))];c.set_line_join(1);c.set_line_width(26);c.set_source_rgb(*INKL);c.stroke();c.new_path();[c.line_to(*p) for p in((x0,GY),(x0,yt),(x1,yt),(x1,GY))];c.set_line_width(14);c.set_source_rgb(1,1,1);c.stroke()
    S=[(k+.1,(610,820),['you okay?']),(k+1.85,(880,1130),['sleeping well?'])];off=ss(l+1.2,l+2.0,u)
    kick=max(max(0,1-abs(u-s-.05)/.25) for s,_,_ in S);s1=S[0][0]+.62;s2=S[1][0]+.62
    d1=max(0,1-abs(u-s1)/.55) if u<s1 else 1-ss(s1+.35,s1+.9,u);d2=ss(s2-.45,s2-.05,u)*(1-ss(s2+.6,s2+1.2,u));d1*=u>s1-.55
    X=720-45*d1+45*d2+(18*math.sin(u*4) if u<l else 0)
    hl=mix((-.20,.10),(-.19,-.18),d1);hr=mix((.20,.10),(.23,.12),d2)
    b=P_(c,X,H_,B,t,look=-.7,lookv=0,smile=mix(.60,-.08,off),brow=.6*off,blush=.4,glowh=mix(.3,.9,off),lean=-.05*d1+.10*d2,hl=mix(hl,(-.055,.33),off),hr=mix(hr,(.055,.33),off),bl=-1,br=1,fl=-.10+.05*off,fr=.10-.05*off)
    for h in(b['handl'],b['hand']): c.save();c.translate(*h);rr(c,-31,-34,62,62,24);O(c,ROSE,6);[ln(c,[(q*13,-30),(q*13,-10)],4) for q in(-1,0,1)];c.restore()
    a=P_(c,165,H_,A,t,look=.8,lookv=.5*ss(l+1.7,l+2.3,u),smile=mix(.45,.0,ss(l+1.7,l+2.3,u)),brow=.6*ss(l+1.7,l+2.3,u),blush=.4,glowh=.7,fr=.05+.12*kick,lean=-.05*kick)
    for i,(s,p,tx) in enumerate(S):
        e=(u-s)/.62;st=(300,GY-52)
        if e<0:
            if i==0 or u>S[0][0]+.9: goalball(c,st[0],st[1],0)
        elif e<1: goalball(c,mix(st[0],p[0]-20,e),mix(st[1],p[1],e)-60*math.sin(e*3.14),e*7)
        else:   # out it goes again, and it stays on the grass
            z=min(1,(u-s-.62)/.8);ex=(375 if i==0 else 300,GY-52-(0 if i==0 else 0));ex=(390,GY-52) if i==0 else (290,GY-52);goalball(c,mix(p[0]-20,ex[0],z),mix(p[1],ex[1],z*z)-150*math.sin(z*3.14),7-z*13+0)
        if 0<=u-s-.62<.45: rays(c,p[0]-20,p[1],64,104,9,ss(0,.12,u-s-.62)*(1-ss(.3,.45,u-s-.62)),DEEP,8,-3.14,2.6)
        say(c,235,755,tx,46,u,s-.1,1-ss(s+1.25,s+1.5,u),-50)
        say(c,[850,600][i],770,['SAVED!'],64,u,s+.68,1-ss(s+1.4,s+1.65,u),[-40,40][i],ROSE)
    if u>l+.5: haha(c,235,735,60,t,ss(l+.6,l+.9,u)*(1-ss(l+1.9,l+2.3,u)))
def balloon(c,x,y,s,q,t):
    c.save();c.translate(x,y);c.rotate(.05*math.sin(t*1.8+q));c.scale(s,s);c.new_path();c.move_to(0,84);c.curve_to(-96,40,-90,-84,0,-84);c.curve_to(90,-84,96,40,0,84);c.close_path();O(c,ROSE,6);c.new_path();c.move_to(-12,98);c.line_to(0,82);c.line_to(12,98);c.close_path();O(c,ROSE,5);txt(c,'ha',0,16,62,INKL,1,'Uns Ital');c.restore()
def stone(c,u,t,at,d):   # the stone is still a stone
    floor(c,GY);k=at(1);l=at(2);H_=640;Q=[k+.5,k+1.5,k+2.5];n=sum(ss(q+.3,q+1.0,u) for q in Q)/3;y=GY-128-120*n+10*math.sin(t*1.7)*n;x=600+math.sin(t*1.1)*8*n
    pull=(1-n);step=math.sin(u*6)*.05*(1-ss(k,k+.4,u));jx=6*math.sin(t*22)*pull*(u<k)
    b=P_(c,215,H_,B,t,look=mix(.5,.7,n),lookv=-.2*n,smile=mix(-.22,.42,n),brow=.9*pull,blush=.3+.5*pull,glowh=.7,lean=-.24*pull*(1-0),hl=(.10,.19),hr=(.17,.17),bl=1,br=1,fl=-.042-step,fr=.06+step)
    hx,hy=b['hand'];ln(c,curve((hx,hy),(x-120,y+10),10+60*n),8,INKL);fist(c,(hx,hy));fist(c,b['handl'])
    B_=[(x-118,700),(x+6,632),(x+128,705)]
    for i,q in enumerate(Q):
        e=back(q,q+.5,u)
        if u<q: continue
        bx,by=B_[i];bx+=10*math.sin(t*1.3+i);by+=(1-ss(q,q+.9,u))*260;ln(c,curve((bx,by+96),(x+(i-1)*22,y-112),0,10),4);balloon(c,bx,by,max(.03,e)*.86,i,t)
    c.save();c.translate(x+jx,y);c.new_path();[c.line_to(*p) for p in((-132,70),(-140,-10),(-92,-92),(-10,-126),(80,-104),(136,-30),(130,72),(66,126),(-70,126))];c.close_path();O(c,PALE,8);ln(c,[(-92,-92),(-40,-34),(-60,40)],5,SOFT);ln(c,[(-40,-34),(80,-104)],5,SOFT);ln(c,[(136,-30),(64,24),(66,126)],5,SOFT);c.restore()
    if u<k: [ln(c,[(x-150-i*8,GY-20-i*22),(x-176-i*12,GY-26-i*26)],6,DEEP) for i in range(3)]
    dn=ss(l+.7,l+1.3,u);a=P_(c,925,H_,A,t,look=-.8,lookv=mix(-.8*n,.5,dn),smile=mix(.45,.02,dn),brow=.6*dn,blush=.4,glowh=mix(.5,1,dn),hl=(-.055,.33),hr=(.055,.33))
def heads_(c,x,s,P,e,q,t):   # someone in the front row; e = turned toward the stage
    y=1335+4*math.sin(t*2+x);r=66;ink=INKL if P in(1,2) else SOFT
    c.new_path();c.move_to(x-96,1530);c.curve_to(x-92,1420,x-50,1412,x,1412);c.curve_to(x+50,1412,x+92,1420,x+96,1530);c.close_path();c.set_source_rgb(*(ROSE if P==1 else (1,1,1) if P==2 else PALE));c.fill_preserve();c.set_line_width(9);c.set_source_rgb(*ink);c.stroke()
    if P in(1,3): c.new_path();c.move_to(x,y-r*1.15);c.curve_to(x+90,y-80,x+84,y+20,x+80,y+92);c.curve_to(x+40,y+102,x-40,y+102,x-80,y+92);c.curve_to(x-84,y+20,x-90,y-80,x,y-r*1.15);c.close_path();c.set_source_rgb(*(INKL if P==1 else SOFT));c.fill()
    c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(9);c.set_source_rgb(*ink);c.stroke()
    c.save();c.new_path();c.arc(x,y,r,0,7);c.clip();h=mix(y-34,y+(80 if P in(1,3) else 34),e);c.rectangle(x-r,y-r,2*r,h-y+r);c.set_source_rgb(*ink);c.fill();c.restore()
    if e<.5:
        for z in(-1,1): c.new_path();c.arc(x+q*22+z*20,y+8,6.5,0,7);c.set_source_rgb(*ink);c.fill()
        ln(c,curve((x+q*24-16,y+30),(x+q*24+16,y+30),6),5,ink)
def stage(c,u,t,at,d):   # his kitchen chair, everybody else's theatre
    k=at(1);l=at(3);gy=1170;tn=ss(k+.75,k+1.25,u);op=ss(k+.8,k+1.5,u)
    if op>0: c.new_path();c.move_to(500,600);c.line_to(580,600);c.line_to(mix(560,800,op),gy);c.line_to(mix(520,280,op),gy);c.close_path();c.set_source_rgb(*PALE);c.fill();c.save();c.translate(540,gy);c.scale(1,.12);c.new_path();c.arc(0,0,270*op,0,7);c.restore();c.set_source_rgb(*PALE);c.fill()
    c.rectangle(20,gy,1040,64);O(c,(1,1,1),8);[ln(c,[(x,gy+6),(x,gy+58)],4,SOFT) for x in range(120,1060,130)]
    s=ss(l+.1,l+1.2,u);H_=560;chairs_=lambda:None
    ln(c,[(470,gy-300),(478,gy-6)],14);ln(c,[(476,gy-140),(600,gy-140),(604,gy-6)],14)
    b=person(c,535,gy,H_,B,t,sit=1,look=mix(mix(.2,0,tn),.1,s),lookv=mix(mix(.55,.9,tn),.6,s),smile=mix(mix(.35,-.05,tn),mix(.62,.0,ss(l,l+.6,u)),ss(k+2.6,k+3.0,u)),brow=.8*tn,blush=.3+.5*tn,glowh=.7,hl=(.10,.21),hr=mix((.16,.18),(.13,.045+.05*math.sin(t*1.5)*s),max(tn,.4*(1+math.sin(t*4))*(1-tn))*(1-ss(k+2.2,k+2.6,u))+s*.8*(1-0)),bl=1,br=1)
    x,y=b['handl'];c.save();c.translate(x+22,y+6);[ln(c,[(i*22+6*math.sin(j*.9+t*3+i),-66-j*11) for j in range(5)],5,SOFT) for i in(0,1)];c.new_path();c.move_to(-56,-42);c.curve_to(-50,10,50,10,56,-42);c.close_path();O(c,ROSE,6);rr(c,-63,-50,126,14,7);O(c,(1,1,1),5);c.restore()
    x,y=b['hand'];ln(c,[(x+18,y+16),(x-24,y-14)],7);c.save();c.translate(x-32,y-18);c.rotate(.6);c.scale(1,.6);c.new_path();c.arc(0,0,16,0,7);c.restore();O(c,(1,1,1),5);fist(c,(x,y))
    for q in(-1,1):   # the curtains
        X=540+q*mix(620,520,op);w=mix(60,150,op);c.new_path();c.move_to(X+q*40,560);c.line_to(X-q*w,560);c.curve_to(X-q*w*1.1,800,X-q*w*.8,950,X-q*w*.55,gy);c.line_to(X+q*40,gy);c.close_path();O(c,ROSE,7);[ln(c,[(X-q*w*z,600),(X-q*w*z*.6,gy-10)],4) for z in(.25,.55,.8)] if op>.3 else None
    if op>.02:
        c.save();c.translate(0,-140*(1-op));c.new_path();c.move_to(20,540);c.line_to(1060,540);c.line_to(1060,612);[c.curve_to(1060-(j+.2)*173.3,668,1060-(j+.8)*173.3,668,1060-(j+1)*173.3,612) for j in range(6)];c.close_path();O(c,ROSE,7);c.restore()
    for i,(x,P,q) in enumerate(((165,0,1),(410,1,-1),(665,2,1),(910,3,-1))): heads_(c,x,1,P,ss(k+.75+i*.10,k+1.05+i*.10,u),q,t)
    say(c,775,1225,['go on, be funny!'],50,u,k+2.05,1-ss(l+.1,l+.4,u),-70)
def knock(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;K1=k+3.35;kn=max([max(0,1-abs(u-q)/.13) for q in(K1,K1+.35,K1+.7)]);w=ss(l+1.0,l+1.3,u);op=ss(l+1.5,l+2.3,u);ser=ss(k+1.6,k+2.4,u)
    c.rectangle(505,560,70,64);O(c,ROSE,7)
    c.save();c.rectangle(400,624,280,GY-624);c.clip();rr(c,512,628-720*op,56,GY-632,6);O(c,PALE,8);[(c.new_path(),c.arc(540+q*42,1040-720*op,15,0,7),O(c,ROSE,5),ln(c,[(540+q*28,1040-720*op),(540+q*30,1040-720*op)],8)) for q in(-1,1)];c.restore()
    b=P_(c,265,H_,B,t,look=.8,smile=mix(mix(.64,.05,ser),.5,op),brow=.75*ser*(1-op),blush=.4+.3*op,glowh=mix(.6,1,ser),hl=(-.055,.33),hr=mix((.10,.22),(.30+.045*kn,.02),ss(K1-.5,K1-.1,u)*(1-ss(l+1.2,l+1.7,u))),br=1);fist(c,b['hand'],15)
    a=P_(c,830,H_,A,t,look=-.8*ss(K1,K1+.3,u)+.6*(1-ss(K1,K1+.3,u)),lookv=0,smile=mix(.15,.6,op),brow=.7*ss(K1,K1+.4,u)*(1-op),blush=.4+.3*op,glowh=mix(.5,1,op),hl=mix((-.055,.33),(-.12,.05),ss(K1+.5,K1+1.0,u)*(1-op)),bl=-1,hr=(.055,.33))
    say(c,290,735,['my life’s a mess,','ha ha!'],46,u,k+.1,1-ss(K1-.7,K1-.4,u),-10)
    e=ss(K1-.05,K1+.1,u)*(1-ss(l+.6,l+1.0,u))
    if e>0: group(c,e,lambda:(rays(c,500,925,34,70+16*kn,5,1,DEEP,8,2.2,4.1),txt(c,'knock',415,672,58,DEEP,1,'Uns Ital'),txt(c,'knock',415,732,58,DEEP,ss(K1+.3,K1+.4,u),'Uns Ital')))
    say(c,800,735,['who’s there?'],58,u,l+1.0,1,20,ROSE)
    if op>0: thread(c,b['heart'],a['heart'],46,op,t,n=op)
def onesec(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=650;lf=1-ss(k-.2,k+.5,u);dr=ss(k+.6,k+1.5,u);ask=ss(l+.4,l+.8,u);sh=ss(m+.1,m+1.0,u);tk=ss(m+1.1,m+1.8,u);X=mix(265,300,sh);bx=mix(815,785,sh);so=ss(l+1.2,l+1.9,u)
    a=P_(c,X,H_,A,t,look=.8,lookv=.25*sh*(1-tk),smile=mix(mix(.66,.12,dr),.55,tk),brow=.5*dr*(1-tk),blush=.5,glowh=mix(.7,1,dr),drop=.006*abs(math.sin(t*8))*lf,tilt=.05*dr,hl=(-.055,.33),hr=mix((.055,.33),(.27,.17),tk),br=-1)
    b=P_(c,bx,H_,B,t,look=mix(mix(-.8,.35,dr),-.8,ask),lookv=mix(.45*dr,0,ask)+.3*sh*(1-tk),smile=mix(mix(.66,-.16,dr),.42,max(.6*so,tk)),brow=.8*dr*(1-tk),blush=.4+.3*so,glowh=mix(.2,.9,so),mouth_o=.6*ask*(1-so),hl=mix((-.05,.30),(-.27,.17),sh),bl=mix(1,1,sh),hr=(.055,.33))
    if u<l+.2: x,y=b['head'];group(c,1-ss(l-.1,l+.2,u),lambda:ring(c,x,y,122,ss(k+.9,k+1.8,u),t))
    for i,(x,y) in enumerate(((180,735),(860,730),(425,715))): haha(c,x,y,58,t+i,lf)
    say(c,440,735,['how’s the rest of it?'],56,u,l+.35,1-ss(m+.2,m+.6,u)*0,-110,ROSE)
    if sh>0: h=b['handl'];crackheart(c,mix(h[0]-6,540,tk),mix(h[1]-34,b['handl'][1]-44,tk),mix(40,92,ss(m+.4,m+1.1,u)),.06*math.sin(t*3))
    for q in((a['hand'],) if tk>.2 else ())+((b['handl'],) if sh>.2 else ()): fist(c,q)
for _n in 'h_juggle goalie stone stage knock onesec'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
