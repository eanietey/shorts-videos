# film 009: lonelier than they look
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
def cone(c,o,col=ROSE,rot=0):   # a paper party hat
    x,y=o['head'];r=o['r'];c.save();c.translate(x,y);c.rotate(rot);c.new_path();c.move_to(-r*.55,-r*.80);c.line_to(0,-r*1.95);c.line_to(r*.55,-r*.80);c.close_path();O(c,col,6);c.new_path();c.arc(0,-r*1.98,r*.16,0,7);O(c,(1,1,1),5);c.restore()
def h_loose(c,u,t,at,d):   # the middle of the party, and a thread that reaches nobody
    floor(c,GY);k=at(1);H_=620;turn=ss(.9,1.4,u);back_=ss(k+1.0,k+1.8,u);fall=ss(.75,1.6,u);L_=turn*(1-back_)
    X=[(130-28*L_+30*back_,0),(315-52*L_+30*back_,1),(765+52*L_-30*back_,2),(950+28*L_-30*back_,3)];S_=[]
    for i,(x,j) in enumerate(X):
        lk=(.75 if x<540 else -.75);inner=i in(1,2);lk2=-lk if inner else lk
        S_.append(P_(c,x,560,G(j),t,look=mix(lk,lk2,turn),smile=.62,tilt=.05*math.sin(t*7+i),drop=-.010*abs(math.sin(t*6+i)),hr=(.12,.10+.02*math.sin(t*6)) if i==1 else None,br=1));cone(c,S_[-1],(1,1,1) if i%2 else PALE)
    for a,b in((0,1),(2,3)): thread(c,S_[a]['heart'],S_[b]['heart'],50,.9,t)
    for i,(x,y) in enumerate(((225,735),(870,745))): txt(c,'ha ha',x,y+8*math.sin(t*5+i),46,INKL,.8*(.6+.4*math.sin(t*5+i)),'Uns Ital')
    dr=turn*(1-ss(k+1.1,k+1.6,u))
    a=P_(c,540,H_,A,t,look=.55*math.sin(u*1.7)*(turn),lookv=.35*dr,smile=mix(.66,-.16,dr),brow=.75*dr,blush=.5,hl=(-.055,.33),hr=(.055,.33),tilt=.05*dr);cone(c,a,ROSE,.06*math.sin(t*3))
    h=a['heart'];heart(c,h[0],h[1],30*(1+.08*math.sin(t*5)),DEEP)   # her thread lets go and drops to the floor
    e0=(S_[2]['heart'][0]-20,S_[2]['heart'][1]+10);e1=(690+18*math.sin(t*2),GY-6);tip=mix(e0,e1,fall);p=curve(h,tip,mix(26,120,fall),24,6,t)
    if fall>.6: q=ss(.6,1,fall);p+=[(tip[0]+26*math.sin(z*.6)*q,tip[1]-18*(1-math.cos(z*.6))*q) for z in range(1,8)]
    ln(c,p,7,DEEP)
def door_(c,X,w,h,o):
    rr(c,X-w/2,GY-h,w,h,6);O(c,PALE,8)
def cap_(c,o,col=ROSE):   # a wool hat
    x,y=o['head'];r=o['r'];c.new_path();c.move_to(x-r*.98,y-r*.35);c.curve_to(x-r*.95,y-r*1.5,x+r*.95,y-r*1.5,x+r*.98,y-r*.35);c.close_path();O(c,col,6);rr(c,x-r*1.06,y-r*.55,r*2.12,r*.34,12);O(c,(1,1,1),6);c.new_path();c.arc(x,y-r*1.30,r*.20,0,7);O(c,(1,1,1),5)
def scarf_(c,o,h,t):
    x,y=o['sh'][0],o['sh'][1]-.028*h;ln(c,[(x+.03*h,y),(x+.05*h+4*math.sin(t*2),y+.17*h)],32);ln(c,[(x+.03*h,y),(x+.05*h+4*math.sin(t*2),y+.17*h)],22,ROSE);rr(c,x-.066*h,y-.024*h,.132*h,.050*h,.024*h);O(c,ROSE,5)
def doorway(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=630;X=885
    door_(c,X,260,700,0);moon(c,X+66,800,34);[ln(c,[(x-7,y),(x+7,y)],4,SOFT) or ln(c,[(x,y-7),(x,y+7)],4,SOFT) for x,y in((860,720),(900,900),(985,960))]
    c.new_path();c.move_to(X+130,GY-700);c.line_to(X+172,GY-728);c.line_to(X+172,GY+30);c.line_to(X+130,GY);c.close_path();O(c,(1,1,1),7)
    w=ss(k+1.5,k+4.4,u);cx,cy=125,625;c.new_path();c.arc(cx,cy,76,0,7);O(c,(1,1,1),7)   # twenty more minutes
    a0,a1=-1.57,-1.57+2.09*w
    if w>.01: c.new_path();c.move_to(cx,cy);c.arc(cx,cy,66,a0,a1);c.close_path();c.set_source_rgb(*ROSE);c.fill()
    for q in range(12): z=q*math.pi/6;ln(c,[(cx+math.cos(z)*62,cy+math.sin(z)*62),(cx+math.cos(z)*68,cy+math.sin(z)*68)],4)
    ln(c,[(cx,cy),(cx+math.cos(a1)*54,cy+math.sin(a1)*54)],6);ln(c,[(cx,cy),(cx-26,cy-22+8*w)],7)
    q=ss(l+1.2,l+2,u);go=math.sin(u*3.2)*18*(1-ss(l,l+.5,u))
    a=P_(c,215,H_,A,t,look=.8,lookv=0,smile=mix(.45,.25,q),brow=.35*q,blush=.4,glowh=.5+.4*q,lids=.35*ss(k+2.5,k+4,u)*(1-ss(l,l+.4,u)),hr=mix((.05,.33),(.035,.02),0),tilt=.06*ss(k+2.5,k+4,u))
    b=P_(c,748+go,H_,B,t,look=mix(-.8,.55,q),lookv=.30*q,smile=mix(.55,-.18,q),brow=.6*q,blush=.4,glowh=.9,hl=mix((-.13,.12+.03*math.sin(t*6)),(-.055,.33),q),bl=-1,hr=(.12,.20),br=-1)
    scarf_(c,b,H_,t);cap_(c,b);x,y=b['hand'];fist(c,(x,y));sw=.25*math.sin(t*8)*(1-q)   # keys
    c.save();c.translate(x,y);c.rotate(sw);c.new_path();c.arc(0,28,17,0,7);c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke()
    for z in(-.35,.35): c.save();c.translate(0,44);c.rotate(z);ln(c,[(0,0),(0,50)],9,DEEP);ln(c,[(0,34),(12,34)],7,DEEP);ln(c,[(0,48),(12,48)],7,DEEP);c.restore()
    c.restore()
    say(c,440,705,['right, I’m off'],44,u,.9,1-ss(k+1.2,k+1.45,u),110)
    say(c,440,705,['oh, one more thing'],44,u,k+1.5,1-ss(k+2.9,k+3.1,u),140);say(c,440,705,['and another thing'],44,u,k+3.1,1-ss(l-.3,l,u),140)
    if q>0:   # one chair, one cup
        cloudt(c,450,690,300,210,q,CREAM,1.2)
        def f():
            c.save();c.translate(442,768);c.scale(.48,.48);c.translate(0,-GY);chairs(c,-70,1);ln(c,[(20,GY-165),(170,GY-165)],15);ln(c,[(95,GY-165),(95,GY)],13);cup(c,95,GY-172,62,(.97,.93,.86),1,t);c.restore()
        group(c,q,f)
def cat(c,x,y,s,t,plaster=1):
    c.save();c.translate(x,y);c.scale(s,s);tl=math.sin(t*3)*14;c.new_path();c.move_to(58,-14);c.curve_to(120,-10,118+tl,-70,96+tl,-108);c.set_line_width(15);c.set_line_cap(1);c.set_source_rgb(*INKL);c.stroke()
    c.new_path();c.move_to(-46,0);c.curve_to(-62,-90,-30,-128,4,-128);c.curve_to(50,-126,80,-60,70,0);c.close_path();O(c,(1,1,1),7);ln(c,[(-12,-4),(-12,-46)],5)
    c.new_path();c.move_to(-62,-150);c.line_to(-64,-214);c.line_to(-26,-190);c.line_to(16,-190);c.line_to(52,-214);c.line_to(52,-150);c.curve_to(48,-104,-56,-104,-62,-150);c.close_path();O(c,(1,1,1),7)
    bk=1 if (t*.7)%2.4>.15 else .1
    for q in(-1,1): c.save();c.translate(-5+q*24,-156);c.scale(1,bk);c.new_path();c.arc(0,0,7,0,7);c.restore();c.set_source_rgb(*INKL);c.fill();[ln(c,[(-5+q*34,-138+j*8),(-5+q*72,-142+j*14)],3.5) for j in(0,1)]
    c.new_path();c.arc(-5,-140,6,0,7);c.set_source_rgb(*DEEP);c.fill()
    if plaster: c.save();c.translate(-32,-26);c.rotate(-.5);rr(c,-26,-11,52,22,10);O(c,ROSE,4);c.restore()
    c.restore()
def cashier(c,u,t,at,d):
    k=at(1);l=at(2);H_=620;ct=k+1.9;r=ss(l-.2,l+.9,u);floor(c,GY)
    g=P_(c,815,H_,G(2),t,look=-.8,lookv=.05,smile=mix(.25,.5,ss(ct,ct+.6,u)),brow=.5*ss(ct,ct+.4,u),hl=(-.10,.21),hr=(.10,.21),bl=1,br=-1)
    a=P_(c,225,H_,A,t,look=.8,lookv=0,smile=.55-.15*r,blush=.4+.3*r,glowh=.5+.5*r,hl=(-.055,.33),hr=mix((.15,.10+.05*math.sin(t*7)),(.12,.18),r),br=1,mouth_o=0)
    rr(c,420,1150,620,GY-1150,8);O(c,(1,1,1),7);rr(c,396,1126,664,34,10);O(c,PALE,6);ln(c,[(470,1230),(990,1230)],4,SOFT)
    c.save();c.translate(935,1126);rr(c,-62,-86,124,86,10);O(c,(1,1,1),6);rr(c,-46,-70,92,34,6);O(c,ROSE,4);[(c.new_path(),c.arc(-34+q*23,-18,5,0,7),c.set_source_rgb(*INKL),c.fill()) for q in range(4)];c.restore()
    mv=ss(.2,1.2,u)*30   # one soup, one milk
    rr(c,440+mv,1062,56,64,8);O(c,ROSE,6);txt(c,'soup',468+mv,1103,22,PLUM,1,'Uns Sans');c.new_path();c.move_to(520+mv,1126);c.line_to(520+mv,1052);c.line_to(536+mv,1028);c.line_to(560+mv,1028);c.line_to(576+mv,1052);c.line_to(576+mv,1126);c.close_path();O(c,(1,1,1),6);txt(c,'milk',548+mv,1100,22,PLUM,1,'Uns Sans')
    e=back(ct,ct+.4,u)
    if u>ct: cat(c,690,1126,.95*max(.02,e),t)
    say(c,400,735,['so, my knee…'],50,u,k+.1,1-ss(ct-.2,ct,u),-110);say(c,430,735,['and the cat’s knee!'],50,u,ct,1-r,-130)
    if r>0:   # the receipt
        X,w=515,320;h=300*r;y0=560;c.save();c.new_path();c.move_to(X-w/2,y0);c.line_to(X+w/2,y0);c.line_to(X+w/2,y0+h);[c.line_to(X+w/2-(j+1)*w/12,y0+h+(16 if j%2==0 else 0)) for j in range(12)];c.close_path();O(c,(1,1,1),6)
        for j,(s,q) in enumerate((('soup','1'),('milk','1'),('a chat','1'))):
            z=ss(l+.35+j*.35,l+.6+j*.35,u);y=y0+72+j*84;txt(c,s,X-w/2+36,y,50,DEEP if j==2 else INKL,z,'Uns Sans','l');txt(c,q,X+w/2-52,y,50,DEEP if j==2 else INKL,z,'Uns Sans')
        z=ss(l+1.4,l+1.9,u)
        if z>0: heart(c,X+w/2-108,y0+224,24*(1+.1*math.sin(t*5)),DEEP,z)
        c.restore()
def crowdpic(c,i,t,fade,th):   # one photo from the wall; the same smile in every one
    c.set_source_rgb(1,1,1);c.rectangle(-128,-148,256,250);c.fill();c.save();c.translate(0,205);c.scale(.52,.52);c.translate(0,-GY)
    P1,P2=[(A,G(2)),(G(1),F),(G(3),A),(F,G(0)),(G(4),G(1))][i];x=[(-150,150)]*5;o1=person(c,-150,GY,600,P1,i,look=.5,smile=.62,shadow=0);o2=person(c,150,GY,600,P2,i,look=-.5,smile=.62,shadow=0)
    def me(): person(c,0,GY,620,B,1,look=0,smile=.62,shadow=0,hl=(-.16,-.05) if i%2 else None,hr=(.16,-.05) if i%2==0 else None,bl=-1,br=1)
    group(c,1-.80*fade,me)
    if th>0: thread(c,o1['heart'],o2['heart'],-170,th,0)
    c.restore()
def photos(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=560;fd=ss(l+1.3,l+2.6,u);st=ss(l,l+.6,u)
    for i,(x,y,r,s) in enumerate(((180,730,-.09,.88),(540,690,.03,.80),(900,730,.09,.88),(165,1080,.06,.86),(915,1080,-.07,.86))):
        q=.25+i*.22;e=back(q,q+.4,u)
        if u<q: continue
        c.save();c.translate(x,y);c.rotate(r+.012*math.sin(t*1.4+i));c.scale(s*max(.02,e),s*max(.02,e));rr(c,-150,-170,300,336,8);O(c,(1,1,1),6);c.rectangle(-128,-148,256,250);c.save();c.clip();crowdpic(c,i,t,fd,ss(k+3.4+i*.15,k+4.0+i*.15,u));c.restore();c.rectangle(-128,-148,256,250);c.set_source_rgb(*INKL);c.set_line_width(4);c.stroke();c.restore()
    P_(c,540,H_,B,t,look=.75*math.sin(u*1.1)*(1-st),lookv=mix(-.35,.35,st),smile=mix(.55,-.12,max(st,.7*ss(k+2.6,k+3.6,u))),brow=.6*ss(k+2.6,k+3.6,u),blush=.4,glowh=.9)
def foursec(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;s0=.55;run=min(4,max(0,(u-s0)*3.0));rp=s0+4/3.0;w=ss(l+.7,l+1.2,u);lit=ss(l+2.0,l+2.2,u)
    def body(W2,h):
        if w<.5:
            msg(c,W2-20,70,'you up?',1,1,44,k=back(s0-.25,s0,u));msg(c,20,190,'yes!! hi',0,1,44,k=back(rp,rp+.3,u))
            if u<rp and u>s0: msg(c,20,190,'…',0,1,44)
            msg(c,20,310,'sorry, was',0,1,38,k=back(k+.2,k+.5,u));msg(c,20,394,'already on',0,1,38,k=back(k+.6,k+.9,u));msg(c,20,478,'my phone',0,1,38,k=back(k+1.0,k+1.3,u))
        else:
            m=int(4+min(1,max(0,(u-l-.8)/1.1))*33);txt(c,'21:%02d'%m,W2/2,210,92,INKL,1,'Uns Sans');txt(c,'no new messages',W2/2,280,34,INKL,.7*(1-lit),'Uns Sans')
            if lit>0: rr(c,24,330,W2-48,120,30);c.set_source_rgba(*GOLD,lit);c.fill();txt(c,'you up?',W2/2,404,44,PLUM,lit,'Uns Sans')
    j=5*math.sin(t*50)*lit*(1-ss(l+3.2,l+3.5,u));big(c,735+j,985,420,body)
    if lit>0: rays(c,735,985,410,450,9,lit*(1-ss(l+4.4,l+4.8,u))*0,DEEP)
    o=1-ss(l-.1,l+.3,u)   # four seconds
    if o>0:
        def f():
            X,Y=250,690;rr(c,X-14,Y-118,28,30,6);O(c,ROSE,5);c.new_path();c.arc(X,Y,92,0,7);O(c,(1,1,1),8)
            an=-1.57+run*1.57
            if run>0: c.new_path();c.move_to(X,Y);c.arc(X,Y,78,-1.57,an-.001);c.close_path();c.set_source_rgb(*ROSE);c.fill()
            txt(c,str(int(run)),X,Y+30,84,INKL,1,'Uns Sans')
        group(c,o,f)
    bench(c,265,330);a=P_(c,225,H_,A,t,sit=1,look=.55,lookv=mix(.1,.75,w)*(1-lit*.8),smile=mix(mix(.35,-.12,w),.62,lit),brow=.45*w*(1-lit)+.5*lit,blush=.35+.5*lit,glowh=mix(mix(.6,.3,w),1,lit),hl=(.10,.17),hr=(.145,.175),bl=1,br=1);sp(c,a['hand'][0]+10,a['hand'][1]-26,.2,1);fist(c,a['hand'])
def cupcake(c,x,y,s,t,fl):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-44,-52);c.line_to(44,-52);c.line_to(32,0);c.line_to(-32,0);c.close_path();O(c,(1,1,1),6);[ln(c,[(q*18,-50),(q*13,-2)],4) for q in(-1,0,1)]
    c.new_path();c.move_to(-54,-52);c.curve_to(-66,-88,-30,-92,-28,-100);c.curve_to(-20,-124,20,-124,28,-100);c.curve_to(30,-92,66,-88,54,-52);c.close_path();O(c,ROSE,6);rr(c,-6,-160,12,48,3);O(c,(1,1,1),4)
    if fl>.05: z=3*math.sin(t*9);c.new_path();c.move_to(z,-160-44*fl);c.curve_to(18*fl,-186,12*fl,-164,0,-164);c.curve_to(-12*fl,-164,-18*fl,-186,z,-160-44*fl);c.close_path();O(c,ROSE,4)
    c.restore()
def birthday(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;fnd=ss(.9,1.5,u);cr=ss(k-.05,k+.45,u);ck=ss(l+1.0,l+2.0,u);fl=back(l+2.2,l+2.6,u) if u>l+2.2 else 0;sm=ss(l+2.3,l+3,u)
    X,Y=540,745;c.save();c.translate(X,Y);ln(c,[(-70,-160),(0,-196),(70,-160)],4);rr(c,-165,-160,330,300,12);O(c,(1,1,1),6);rr(c,-165,-160,330,66,12);O(c,ROSE,6);txt(c,'last week',0,-113,40,PLUM,1,'Uns Sans')
    for i,s in enumerate(('M','T','W','T','F','S','S')): x=-132+i*44;txt(c,s,x,-54,30,INKL,1,'Uns Sans');rr(c,x-17,-34,34,40,6);O(c,(1,1,1),3.5);rr(c,x-17,22,34,40,6);O(c,(1,1,1),3.5)
    if cr>0: c.save();c.translate(-88,-14);c.rotate(-.2);c.scale(1,1.12);c.new_path();c.arc(0,0,36,-1.2,-1.2+6.6*cr);c.restore();c.set_line_width(8);c.set_line_cap(1);c.set_source_rgb(*DEEP);c.stroke()
    c.restore()
    a=P_(c,225,H_,A,t,look=mix(.7,.8,ck),lookv=mix(mix(.0,-.35,fnd),.1,ss(k+1,k+1.5,u)),smile=mix(mix(.35,-.20,fnd),.62,sm),mouth_o=.9*fnd*(1-ss(k+.8,k+1.1,u)),brow=.9*fnd*(1-sm),blush=.4+.4*fnd,glowh=.5+.5*sm,hl=(-.055,.33),hr=mix((.05,.33),(.19,.17),ck),br=1,lean=.04*ck)
    b=P_(c,855,H_,B,t,look=mix(-.75,.45,ss(k+1.3,k+1.8,u)*(1-ss(l+1.2,l+1.7,u))),lookv=.35*ss(l,l+.4,u)*(1-ck)+.1*ck,smile=mix(.28,.66,sm),brow=.55*ss(k+1,k+1.6,u),blush=.45+.5*sm,glowh=.3+.7*sm,hl=(-.055,.33),hr=mix((.055,.33),(.05,-.03),ss(k+1.3,k+1.8,u)*(1-ck)),br=1)
    say(c,760,GY-590-40,['oh, it’s fine'],48,u,k+.9,1-ss(l-.2,l+.1,u),80) if False else None
    if u>k+.9: 
        o=1-ss(l+.6,l+1.0,u);c.save();say(c,850,GY-655,['it’s fine!'],50,u,k+.9,o,10);c.restore()
    if ck>0:
        table(c,540,1180,270);cupcake(c,mix(330,540,ck),mix(1040,1180,ck),1.25,t,fl)
        if fl: rays(c,540,955,40,72+6*math.sin(t*6),5,min(1,fl),a0=-2.7,a1=-.44)
def bowl_(c,x,y,s,t,e=1):
    c.save();c.translate(x,y);c.scale(s*max(.02,e),s*max(.02,e))
    for i in(-1,0,1): p=[(i*24+7*math.sin(j*.9+t*3+i),-62-j*13) for j in range(6)];ln(c,p,5,SOFT)
    c.new_path();c.move_to(-66,-50);c.curve_to(-60,10,60,10,66,-50);c.close_path();O(c,ROSE,6);rr(c,-74,-58,148,16,8);O(c,(1,1,1),5);c.restore()
def bowl(c,u,t,at,d):   # one bowl, then two
    floor(c,GY);k=at(1);l=at(2);k,l=at(2),at(3);H_=660;ask=ss(k+1.4,k+1.9,u);q1=at(1)+.9;shy=ss(q1+.5,q1+1.1,u)*(1-ss(k+1.2,k+1.8,u));tw=ss(l+.3,l+1.1,u);gl=ss(l+.9,l+1.8,u)
    chairs(c,190,1);chairs(c,890,1,f=-1)
    a=P_(c,205,H_,A,t,sit=1,look=.8,lookv=0,smile=mix(.25,.62,ask),brow=.4*(1-ask),blush=.4+.3*ask,glowh=.6+.4*gl,hl=(.08,.20),hr=mix((.14,.21),(.24,.16),tw*(1-ss(l+1.2,l+1.7,u))),br=-1)
    b=flip(c,875,H_,B,t,sit=1,look=mix(.75,-.5,shy),lookv=mix(.0,.45,shy),smile=mix(mix(.2,-.22,shy),.66,ss(k+1.9,k+2.6,u)),brow=.7*shy+.4*ask*(1-gl),blush=.35+.5*max(shy,gl),glowh=mix(.35,1,gl),lean=-.05*shy,hl=(.08,.20),hr=(.14,.21))
    rr(c,300,1175,480,24,10);O(c,PALE,6);ln(c,[(350,1199),(350,GY)],14);ln(c,[(730,1199),(730,GY)],14)
    bowl_(c,405,1175,1,t);x=mix(560,675,tw)
    if u>l+.2: bowl_(c,x,1175,1,t,back(l+.2,l+.5,u))
    pass
    o=1-ss(k-.2,k+.1,u);say(c,420,850,['are you lonely?'],52,u,q1,o,-110)
    z=ss(q1+1.0,q1+1.3,u)*o
    if z>0: c.push_group();ln(c,[(222,784),(222+396*z,784)],10,DEEP);c.pop_group_to_source();c.paint_with_alpha(o)
    say(c,450,850,['have you eaten?'],58,u,k+1.4,1,-130,ROSE)
    if gl>0: thread(c,a['heart'],b['heart'],-40,gl,t,n=gl)
for _n in 'h_loose doorway cashier photos foursec birthday bowl'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
