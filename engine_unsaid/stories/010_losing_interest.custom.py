# film 010: losing interest, and the one that isn't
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
def qm(c,x,y,s,rot=0,a=1,col=DEEP):
    c.save();c.translate(x,y);c.rotate(rot);txt(c,'?',0,s*.34,s,col,a,'Uns Serif');c.restore()
def h_asking(c,u,t,at,d):   # his questions used to fly across; now the last one lies on the floor
    floor(c,GY);k=at(1);H_=650;st=ss(1.15,1.7,u);see=ss(1.7,2.3,u);g=ss(k+1.6,k+2.6,u)
    a=P_(c,235,H_,A,t,look=.8,lookv=mix(-.05,.85,see),smile=mix(.62,-.22,see),brow=.7*see,blush=.6,glowh=mix(1,.35,see),hl=(-.055,.33),hr=(.055,.33))
    b=P_(c,845,H_,B,t,look=mix(-.8,.8,st),lookv=mix(0,.25,st),smile=mix(.45,.0,st),blush=.2,glowh=mix(.9,0,st),hl=mix((-.15,.13),(-.055,.33),st),bl=-1,hr=(.055,.33),lids=.35*st)
    for i in range(4):
        e=(u+.95-i*.42)/1.25
        if 0<e<1 and (i<3 or u<1.05): qm(c,mix(740,345,e),mix(900,880,e)-190*math.sin(e*3.14)+10*(i%2),mix(90,150,math.sin(e*3.14)),.3*math.sin(i*2+t*3),min(1,(1-e)*5,e*6))
    f=max(0,min(1,(u-1.05)/.75))   # the last one falls
    if u>1.05:
        y=mix(704,GY-46,f*f)-34*abs(math.sin(max(0,u-1.8)*9))*math.exp(-max(0,u-1.8)*4);qm(c,506,y,150,mix(.3,1.25,ss(.4,1,f))+.05*math.sin(t*2)*(f>=1))
    if g>0:   # the one that scares her: only a quiet mouth
        cloudt(c,300,650,250,120,g,CREAM,-.3);dots(c,300,656,30,t,INKL,g)
def scroll_(c,p,L_,t,s=1):   # a long story on a roll of paper, held at the top left corner
    x,y=p;c.save();c.translate(x,y)
    if L_>4:
        c.rectangle(0,-62,L_,124);O(c,(1,1,1),6)
        c.save();c.rectangle(4,-60,L_-8,120);c.clip()
        for j in range(3):
            for i in range(9): w=[46,70,34,58,40,64,30,52,44][(i+j*2)%9];X=30+i*86+[0,14,-8][j];ln(c,[(X,-32+j*32),(X+w,-32+j*32)],7,DEEP if (i*3+j)%7==0 else SOFT)
        c.restore()
    c.save();c.translate(L_,0);c.scale(.42,1);c.new_path();c.arc(0,0,74,0,7);c.restore();O(c,ROSE,6);c.save();c.translate(L_,0);c.scale(.42,1);c.new_path();c.arc(0,0,36,0,7);c.restore();c.set_line_width(4);c.set_source_rgb(*INKL);c.stroke();c.restore()
def meeting(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;s1=k+.25;s2=k+2.0;r=ss(s2+.75,s2+1.5,u);w=ss(l+1.1,l+1.9,u)
    a=P_(c,190,H_,A,t,look=.85,lookv=.25*r*(1-w),smile=mix(mix(.4,-.22,r),.5,w),brow=.6*max(r,ss(k,k+.4,u)*(1-w)),blush=.4,glowh=mix(.8,.3,r)+.5*w*0,hl=(-.055,.33),hr=(.135,.16),br=1)
    b=P_(c,890,H_,B,t,look=mix(-.8,.75,ss(s2+.6,s2+1.0,u)),lookv=.1,smile=mix(.15,-.02,ss(s2,s2+.4,u)),brow=.5*ss(s2,s2+.3,u)*(1-r),lids=.3*r,glowh=.25*(1-r),hl=(-.055,.33),hr=(.055,.33))
    L_=mix(60,430,ss(.5,1.6,u))*(1-r)+34*r;L_=mix(L_,430,w*.999) ;x,y=a['hand'];scroll_(c,(x+8,y+10),L_,t);fist(c,(x+4,y))
    say(c,360,745,['my meeting','was awful'],48,u,s1,1-ss(l-.2,l+.1,u),-100)
    say(c,800,745,['oh no.'],56,u,s2,1-ss(l-.2,l+.1,u),60)
    if u>l+.9:   # what interest sounds like
        say(c,560,745,['and then what?'],64,u,l+1.2,1,0,ROSE)
def legs(c,x,y,t,go,s=1):
    for q in(-1,1): a=math.sin(t*9+(q>0)*3.14)*.45*go;X,Y=x+q*42*s,y;e=(X+math.sin(a)*70*s,Y+math.cos(a)*70*s);ln(c,[(X,Y),e,(e[0]+20*s,e[1])],10)
def wetoi(c,u,t,at,d):   # the word "we" packs its little bag
    floor(c,GY);k=at(1);l=at(2);H_=630;sw=ss(k+1.55,k+2.0,u);go=ss(l+.5,l+3.4,u);wk=1 if 0<go<1 else 0
    a=P_(c,200,H_,A,t,look=.8,lookv=mix(-.1,.35,sw),smile=mix(.5,-.2,sw),brow=.7*sw,blush=.4,glowh=mix(.9,.4,sw),hl=(-.055,.33),hr=mix((.05,.33),(.16,.02+.04*math.sin(t*7)),ss(l+1.4,l+1.9,u)),br=1)
    b=P_(c,850,H_,B,t,look=mix(-.7,.6,sw),lookv=-.1,smile=.35,blush=.2,glowh=.3*(1-sw),hl=(-.055,.33),hr=(.055,.33))
    # the plan on the wall between them
    c.save();c.translate(525,1000);rr(c,-150,-105,300,210,8);O(c,(1,1,1),7);c.save();c.rectangle(-146,-101,292,202);c.clip();c.new_path();c.arc(78,-46,28,0,7);O(c,ROSE,5);c.new_path();c.move_to(-190,110);c.line_to(-66,-50);c.line_to(30,110);c.close_path();O(c,PALE,6);c.new_path();c.move_to(-60,110);c.line_to(50,-14);c.line_to(170,110);c.close_path();O(c,(1,1,1),6);c.restore();c.restore()
    Y=690;rr(c,190,Y-88,700,130,46);O(c,(1,1,1),6);c.new_path();c.move_to(740,Y+39);c.line_to(782,Y+39);c.line_to(790,Y+76);c.close_path();O(c,(1,1,1),5);c.rectangle(742,Y+32,38,8);c.set_source_rgb(1,1,1);c.fill()
    f=lambda s,x,al,col=INKL: txt(c,s,x,Y,60,col,al,'Uns Sans','l')
    m=ss(k-.1,k+.1,u);sh_='should' if sw<.5 else 'might';G_=22;w0=tw(c,'we' if sw<.5 else 'I',60,'Uns Sans');w1=tw(c,sh_,60,'Uns Sans');w2=tw(c,'go there',60,'Uns Sans');x0=540-(w0+w1+w2+2*G_)/2;f(sh_,x0+w0+G_,1);f('go there',x0+w0+w1+2*G_,1);we0=540-(tw(c,'we',60,'Uns Sans')+tw(c,'should',60,'Uns Sans')+w2+2*G_)/2+tw(c,'we',60,'Uns Sans')/2
    if sw>.3: f('I',x0,sw,DEEP)
    # "we" itself
    p=ss(k+1.35,k+1.95,u);x=mix(we0,410,p);y=mix(Y-22,GY-116,p*p);x=mix(x,1180,go);y-=9*abs(math.sin(t*9))*wk
    if p>.7: legs(c,x,y+36,t,wk,1)
    big_=mix(60,132,p);txt(c,'we',x,y+big_*.24,big_,DEEP,1,'Uns Sans')
    if p>.95: X=x+(92);yy=y+58;c.save();c.translate(X,yy);c.rotate(.08*math.sin(t*9)*wk);c.new_path();c.arc(0,-28,14,3.14,6.28);c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke();rr(c,-34,-28,68,52,8);O(c,ROSE,5);c.restore()
def pup(c,x,y,s,t,sad=0,walk=0):   # a dog in a tiny hat
    c.save();c.translate(x,y);c.scale(s,s);wg=math.sin(t*(16-10*sad))*(.45-.35*sad);ln(c,[(70,-96),(100,-120+50*sad),(112+30*wg,-156+110*sad)],14)
    for q,z in((-56,0),(-34,1.5),(34,3),(56,4.5)): ln(c,[(q,-60),(q+math.sin(t*9+z)*13*walk,-5)],13)
    rr(c,-82,-118,164,72,34);O(c,(1,1,1),7)
    c.save();c.translate(-84,-146+16*sad);c.rotate(.02*math.sin(t*3)-.12*sad);rr(c,-48,-48,96,92,40);O(c,(1,1,1),7);rr(c,-76,-14,58,42,20);O(c,(1,1,1),6);c.new_path();c.arc(-72,-4,10,0,7);c.set_source_rgb(*INKL);c.fill();c.new_path();c.arc(-12,-14,7.5,0,7);c.fill();c.new_path();c.arc(-40,-18,7.5,0,7);c.fill()
    if sad>.3: ln(c,[(-22,-32),(-6,-26)],4);ln(c,[(-48,-32),(-34,-37)],4)
    c.save();c.translate(30,-28);c.rotate(-.25);rr(c,-14,-6,30,64,14);O(c,ROSE,6);c.restore()
    c.save();c.translate(-6,-48);c.rotate(-.12);rr(c,-46,-9,92,14,7);O(c,ROSE,5);rr(c,-26,-52,52,46,8);O(c,ROSE,5);ln(c,[(-24,-18),(24,-18)],7);c.restore()
    c.restore();c.restore()
def thumb(c,x,y,s,col=(1,1,1)):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-22,-8);c.curve_to(-6,-18,4,-34,4,-58);c.curve_to(6,-74,30,-72,28,-50);c.line_to(24,-20);c.line_to(58,-20);c.curve_to(76,-18,74,0,66,4);c.curve_to(76,12,72,24,62,28);c.curve_to(66,40,58,48,48,48);c.line_to(-4,48);c.line_to(-22,40);c.close_path();O(c,col,6);rr(c,-52,-14,30,64,6);O(c,ROSE,6);c.restore()
def doghat(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;s1=.9;s2=k+2.15;out=ss(l,l+.9,u);pat=ss(l+1.3,l+1.8,u)
    def body(w,h):
        e=back(s1,s1+.4,u)
        if u>s1:
            c.save();c.translate(w-26,50);c.scale(max(.02,e),max(.02,e));rr(c,-330,0,330,330,26);O(c,ROSE if 0 else PALE,5);c.save();rr(c,-330,0,330,330,26);c.clip();c.new_path();ln(c,[(-330,286),(0,286)],5)
            if out<.02: pup(c,-140,286,1.12,t)
            c.restore();c.restore()
        if u>k+1.3 and u<s2: msg(c,24,430,'…',0,1,44)
        e=back(s2,s2+.35,u)
        if u>s2: c.save();c.translate(24,420);c.scale(max(.02,e),max(.02,e));rr(c,0,0,168,130,46);O(c,(1,1,1),5);thumb(c,78,74,.78);c.restore();txt(c,'seen',60,600,32,INKL,.7*ss(s2+.4,s2+.7,u),'Uns Sans')
    big(c,750,990,440,body)
    a=P_(c,215,H_,A,t,look=.8,lookv=mix(.05,.55,out),smile=mix(mix(.62,-.2,ss(s2+.1,s2+.6,u)),.5,pat),brow=.6*ss(s2,s2+.5,u)*(1-pat),blush=.45,glowh=mix(.8,.4,ss(s2,s2+.6,u))+.5*pat,hl=(-.055,.33),hr=mix((.135,.17),(.17,.20),pat),br=1 if pat<.5 else 1)
    if out<.6: sp(c,a['hand'][0]+8,a['hand'][1]-28,.12,1);fist(c,a['hand'])
    if out>=.02:
        x=mix(716,412,out);y=mix(1010,GY,out*out)-90*math.sin(out*3.14);pup(c,x,y,mix(1.12,.92,out),t,1-pat,(0<out<1))
        if pat>.5: heart(c,412,965+5*math.sin(t*4),30*back(l+1.6,l+2,u),DEEP)
def sofa(c,x,w,col=(1,1,1)):
    rr(c,x-w/2,GY-330,w,250,40);O(c,col,7);rr(c,x-w/2+20,GY-170,w-40,110,20);O(c,PALE,6);ln(c,[(x,GY-166),(x,GY-64)],5)
    for q in(-1,1): rr(c,x+q*(w/2-14)-34,GY-230,68,196,28);O(c,col,7);ln(c,[(x+q*(w/2-14),GY-32),(x+q*(w/2-14),GY-6)],14)
def card(c,x,y,rot,k,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-62,-86,124,172,8);O(c,(1,1,1) if k else ROSE,6)
    if k==0: heart(c,0,-14,42,(1,1,1));ln(c,[(-34,52),(34,52)],7)
    elif k==1: c.new_path();c.arc(0,-22,32,0,7);O(c,PALE,5);[ (c.new_path(),c.arc(q*12,-26,5,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-1,1)];ln(c,[(-34,52),(34,52)],7,DEEP)
    elif k==2: c.new_path();c.arc(0,-10,40,0,7);O(c,ROSE,5);[(c.new_path(),c.arc(math.cos(q)*20,-10+math.sin(q)*20,6,0,7),O(c,(1,1,1),3)) for q in(0,2,4)];txt(c,'pizza',0,64,32,INKL,1,'Uns Sans')
    else: c.new_path();c.arc(0,-20,40,0,3.14);c.close_path();O(c,(1,1,1),5);[ln(c,[(q*16,-20),(q*16+6,-56)],4) for q in(-1,0,1)];txt(c,'noodles',0,64,28,INKL,1,'Uns Sans')
    c.restore()
def dontmind(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;sofa(c,640,740);sw=k+1.75;e=ss(sw,sw+.3,u);up=ss(l+1.75,l+2.3,u);kk=0 if u<sw else 2
    b=P_(c,770,H_,B,t,sit=1,look=mix(.35,-.8,up),lookv=mix(.75,0,up),smile=mix(.02,.62,up),lids=.25*(1-up),blush=.15+.55*up,glowh=mix(.12,1,up),hl=(.10,.17),hr=(.145,.175),bl=1,br=1);x,y=b['hand'];sp(c,x+8,y-26+90*up*0,.2,1-up*.9);fist(c,(x,y))
    a=P_(c,180,H_,A,t,look=.8,lookv=0,smile=mix(mix(.55,-.15,ss(k+2.4,k+3.2,u)),.6,up),brow=.5*ss(k,k+.6,u)*(1-up),blush=.4+.3*up,glowh=.6+.4*up,hl=(.075,.17),hr=(.27,.14),bl=1,br=1)
    for q,(h,r) in enumerate(((a['handl'],-.10),(a['hand'],.10))):
        X=h[0]+56;z=abs(math.cos(3.14*e)) if 0<e<1 else 1;c.save();c.translate(X,h[1]-(20 if q==0 else 1));c.scale(max(.03,z),1);card(c,0,0,r+.03*math.sin(t*5+q),(0 if e<.5 else 2)+q,1);c.restore();fist(c,h)
    say(c,770,775,['don’t mind'],52,u,k+.75,1-ss(sw+.3,sw+.5,u),40);say(c,770,775,['don’t mind'],52,u,k+2.75,1-ss(l-.2,l+.1,u),40) if u>k+2.7 else None
    say(c,740,775,['ooh, that one'],54,u,l+2.0,1,40,ROSE)
    if up>0: thread(c,a['heart'],b['heart'],30,up,t,n=up)
def plane(c,x,y,rot,s,f=1):
    c.save();c.translate(x,y);c.scale(f*s,s);c.rotate(rot);c.new_path();c.move_to(-62,-6);c.line_to(-80,-40);c.line_to(-58,-38);c.line_to(-36,-14);c.line_to(34,-16);c.curve_to(66,-14,76,2,58,8);c.curve_to(30,16,-40,14,-62,-6);c.close_path();O(c,(1,1,1),6);c.new_path();c.move_to(4,-2);c.line_to(-34,34);c.line_to(-14,34);c.line_to(28,0);c.close_path();O(c,ROSE,5)
    for q in range(3): c.new_path();c.arc(-16+q*18,-5,4,0,7);c.set_source_rgb(*INKL);c.fill()
    c.restore()
def landing(c,u,t,at,d):   # the day is still circling above his head
    floor(c,GY);k=at(1);l=at(2);H_=640;wk=ss(.6,2.0,u);si=ss(2.1,2.7,u);st=math.sin(u*9)*.06*(0<wk<1);X=mix(860,700,wk);ld=l+.05
    rr(c,600,GY-330,240,250,44);O(c,(1,1,1),7);rr(c,612,GY-170,216,110,20);O(c,PALE,6)
    for q in(-1,1): ln(c,[(720+q*92,GY-60),(720+q*92,GY-6)],14)
    b=P_(c,X,H_,B,t,sit=si,look=mix(-.7,-.25,si),lookv=.45,smile=mix(-.10,.25,ss(l+1.4,l+2.2,u)),brow=.45*(1-ss(l+1.4,l+2,u)),lids=mix(.45,.2,ss(l+1.4,l+2.2,u)),glowh=mix(.35,1,ss(l+1.2,l+2.2,u)),blush=.2+.4*ss(l+1.2,l+2.2,u),fl=-.042-st,fr=.042+st,hl=mix((-.055,.33),(.05,.235),si),hr=mix((.055,.33),(.12,.235),si))
    for q in(-1,1): rr(c,720+q*112-26,GY-226,52,150,24);O(c,(1,1,1),7)
    n=ss(l+1.0,l+2.0,u);a=P_(c,190,H_,A,t,look=.8,lookv=mix(-.15,.0,n),smile=mix(-.12,.45,n),brow=.8*(1-n),blush=.4,glowh=mix(.4,1,n),hl=(-.055,.33),hr=(.05,.33))
    # a rug that is a runway
    c.new_path();c.move_to(40,GY+88);c.line_to(400,GY+88);c.line_to(430,GY+18);c.line_to(80,GY+18);c.close_path();O(c,PALE,6);[ln(c,[(80+q*62,GY+56),(113+q*62,GY+56)],7,DEEP) for q in range(5)]
    hx,hy=b['head'];ap=ss(.2,1.0,u)
    for i in range(4):   # round and round, then one by one, down
        an=t*1.5+i*1.571;px,py=hx+math.cos(an)*205,hy-172+math.sin(an)*46;f=1 if math.sin(an)<0 else -1;q=ld+i*.42;e=ss(q,q+1.05,u);tx,ty=[(100,GY+42),(190,GY+42),(280,GY+42),(368,GY+42)][i]
        if e>0: px=mix(px,tx,e);py=mix(py,ty,e*e);f=-1
        plane(c,px,py,.28*math.sin(e*3.14),mix(.82,.56,e)*ap+.01,f)
def month(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;zo=ss(1.3,2.1,u);ask=ss(k+.2,k+.7,u);q1=k+1.2;q2=k+2.45;turn=ss(l+.2,l+.8,u);gl=ss(l+1.5,l+2.4,u)
    v=1-ss(k-.2,k+.4,u)
    def cal():   # one dark evening in a month of days
        s=.80;c.save();c.translate(540,700);c.scale(s,s);w=78
        rr(c,-300*(1 if zo>0 else 1),-178,600,366,16);O(c,(1,1,1),6)
        for i in range(28):
            x,y=-w*3+(i%7)*w,-122+(i//7)*w;a_=1 if i==17 else ss(1.2+abs(i-17)*.05,1.5+abs(i-17)*.05,u);
            if a_<=0: continue
            rr(c,x-32,y-32,64,64,10);c.set_source_rgba(1,1,1,a_);c.fill()
            if i==17: c.save();c.translate(x,y);z=mix(2.1,1,zo);c.scale(z,z);rr(c,-32,-32,64,64,10);O(c,(1,1,1),4);moon(c,0,0,20);c.restore()
            elif i in(5,9,20,24): c.set_line_width(4);c.set_line_cap(1);[ (c.new_path(),c.move_to(x-14+q*14,y-10),c.line_to(x-20+q*14,y+12),c.set_source_rgba(*SOFT,a_),c.stroke()) for q in range(3)]
            else: heart(c,x,y+2,20,DEEP,a_)
        c.restore()
    group(c,v,cal)
    a=P_(c,185,H_,A,t,look=mix(.4,.8,ask),lookv=mix(-.4,0,ask),smile=mix(.1,.55,gl),brow=.75*(1-gl),blush=.5+.4*ask,glowh=mix(.5,1,ask),hl=(-.055,.33),hr=mix((.05,.33),(.17,.15),turn),br=1)
    b=P_(c,890,H_,B,t,look=mix(mix(-.3,.5,ask),-.8,turn),lookv=mix(-.35,.2,ask)*(1-turn),smile=mix(.0,.55,gl),brow=.5*ask*(1-gl),lids=.2*(1-turn),blush=.3+.5*gl,glowh=mix(.35,1,turn),hl=mix((-.055,.33),(-.17,.15),turn),bl=-1)
    say(c,400,740,['is it a hard week?'],54,u,q1,1-ss(q2+.1,q2+.3,u)*0,-120) if u<q2 else None
    say(c,400,740,['is it a hard week?','or is it us?'],54,u,q2-.3,1,-120,ROSE) if u>=q2 else None
    if gl>0: thread(c,a['heart'],b['heart'],50,gl,t,n=gl)
for _n in 'h_asking meeting wetoi doghat dontmind landing month'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
