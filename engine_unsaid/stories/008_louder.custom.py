# film 008: louder than I love you
def O(c,col=(1,1,1),w=5): c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INKL);c.set_line_width(w);c.set_line_join(1);c.stroke()
def ln(c,p,w=5,col=INKL): c.new_path();[c.line_to(*z) for z in p];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
def say(c,x,y,rows,size,u,q,out=1,tail=0,col=(1,1,1)):
    if u>q-.05 and out>0: bubble(c,x,y,rows,size,(1,.97,.95) if col!=ROSE else GOLD,PLUM,out,tail,s=back(q,q+.35,u))
def band(c,p,w,col=ROSE): ln(c,p,w+10,INKL);ln(c,p,w,col)   # a strip of cloth with an ink edge
def curve(p,q,sag,n=16,wob=0,t=0): return [(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n+sag*4*(i/n)*(1-i/n)+wob*math.sin(i*.8+t*5)*math.sin(i/n*3.14)) for i in range(n+1)]
def snow(c,t,n=34,y1=None,a=1):
    for i in range(n):
        x=(i*173+26*math.sin(t*.9+i)+t*14)%1120-20;y=560+(i*211+t*(70+i%4*18))%(830);r=4+i%3*2.2;c.new_path();c.arc(x,y,r,0,7);c.set_source_rgba(*(ROSE if i%6==0 else (.80,.80,.84)),a);c.set_source_rgba(*(DEEP if i%7==0 else SOFT),.55*a);c.fill()
def rays(c,x,y,r0,r1,n,e,col=DEEP,w=7,a0=-3.0,a1=-.14):
    if e<=0.02: return
    for i in range(n): an=a0+(a1-a0)*i/(n-1);ln(c,[(x+math.cos(an)*r0,y+math.sin(an)*r0),(x+math.cos(an)*(r0+(r1-r0)*e),y+math.sin(an)*(r0+(r1-r0)*e))],w,col)
def scarf(c,o,h,t,tail=1,e=1):   # wound round somebody's neck
    x,y=o['sh'][0],o['sh'][1]-.030*h
    if tail>0: band(c,curve((x+.03*h,y+8),(x+.055*h+5*math.sin(t*2.2),y+.17*h*tail),0,8),.036*h);X,Y=x+.055*h+5*math.sin(t*2.2),y+.17*h*tail+.020*h;[ln(c,[(X-10+j*10,Y),(X-11+j*11,Y+16)],4) for j in range(3)]
    c.save();c.translate(x,y);c.scale(e,e);rr(c,-.066*h,-.024*h,.132*h,.050*h,.024*h);O(c,ROSE,5);ln(c,[(-.045*h,.006*h),(0,.014*h),(.045*h,.004*h)],3.5);c.restore()
def h_scarf(c,u,t,at,d):
    floor(c,GY);snow(c,t);k=at(1);H_=700;w=ss(-.35,1.05,u);fr=ss(1.15,1.6,u);sh_=math.sin(t*38)*.006*fr
    a=P_(c,300,H_,A,t,look=.8,lookv=-.05,smile=mix(.0,.66,ss(.35,1.0,u)),brow=.6*(1-ss(.6,1.2,u)),blush=.4+.5*w,glowh=ss(.7,1.3,u),hr=mix((.05,.33),(.055,.10),ss(1.3,1.9,u)),br=1)
    hx=mix(-.10,-.27,ss(-.2,.8,u));b=P_(c,630,H_,B,t,look=-.8,smile=.5,blush=.5+.4*fr,glowh=1,lean=-.05*(1-fr)+sh_,hl=mix((hx,.02-.05*math.sin(w*3.14)),(-.014,.165),fr),bl=mix(-1.0,-1.0,fr),hr=mix((.05,.33),(.014,.165),fr),br=mix(-1.0,1.0,ss(.0,.3,fr)))
    if w<1: # the scarf travels from his neck to hers
        nx,ny=a['sh'][0],a['sh'][1]-.03*H_;bx,by=b['sh'][0],b['sh'][1]-.03*H_;hl=b['handl']
        band(c,curve((bx,by+4),hl,40*(1-w)+10,14,5,t),26);band(c,curve(hl,(nx+10,ny+4),46*(1-.5*w),14,7,t),26);c.save();scarf(c,b,H_,t,0,max(.05,1-.5*w));c.restore();c.new_path();c.arc(*hl,15,0,7);c.set_source_rgb(*INKL);c.fill()
    scarf(c,a,H_,t,ss(.85,1.25,u),1)
    if fr>0:
        for q in(-1,1):
            for j in(0,1): x=b['head'][0]+q*(118+j*26);y=b['head'][1]+30;ln(c,[(x,y-24),(x+7*q,y-8),(x-4*q,y+8),(x+3*q,y+24)],5,SOFT)
    X=890;o=ss(k+.35,k+.8,u);sl=ss(k-.1,k+.3,u)   # a grand box with nothing in it
    c.save();c.translate(X,GY);rr(c,-105,-196,210,196,10);O(c,(1,1,1),7);c.rectangle(-17,-196,34,196);O(c,ROSE,5)
    if o>0: c.new_path();c.move_to(-105,-196);c.line_to(-70,-232);c.line_to(70,-232);c.line_to(105,-196);c.close_path();O(c,PALE,6)
    c.save();c.translate(14*o,-200-150*o+7*math.sin(t*2)*o);c.rotate(.16*o+.02*math.sin(t*9)*(1-o));rr(c,-120,-46,240,48,8);O(c,ROSE,7)
    for q in(-1,1): c.save();c.translate(q*30,-66);c.rotate(q*.5);c.scale(1.5,1);c.new_path();c.arc(0,0,19,0,7);c.restore();O(c,(1,1,1),6)
    c.restore()
    if o>.2:
        txt(c,'empty',0,-262+4*math.sin(t*3),50,PLUM,ss(.6,1,o),'Uns Ital')
    c.restore()
def dog(c,x,y,s,t,jump=0,wag=1,f=-1):
    c.save();c.translate(x,y-abs(math.sin(t*9))*70*jump);c.scale(s*f,s);c.rotate(-.30*jump*abs(math.sin(t*9)))
    a=math.sin(t*26)*.5*wag;ln(c,[(-78,-92),(-104-20*abs(a),-132),(-100+60*a,-168)],15)
    for q,z in((-58,0),(-36,1),(44,0),(64,1)): sw=math.sin(t*18+z*3)*10*jump;ln(c,[(q,-60),(q+sw,-4)],14)
    rr(c,-86,-118,170,74,36);O(c,(1,1,1),7);c.new_path();c.save();c.translate(-20,-100);c.scale(1.4,1);c.arc(0,0,20,0,7);c.restore();c.set_source_rgb(*ROSE);c.fill()
    c.save();c.translate(92,-146);c.rotate(-.12+.10*math.sin(t*9)*jump);rr(c,-46,-44,92,84,38);O(c,(1,1,1),7);rr(c,18,-14,64,44,20);O(c,(1,1,1),6);c.new_path();c.arc(78,-6,10,0,7);c.set_source_rgb(*INKL);c.fill();c.new_path();c.arc(8,-14,7,0,7);c.fill()
    c.save();c.translate(-30,-34);c.rotate(.35+.35*math.sin(t*9)*jump);rr(c,-17,-6,32,66,15);O(c,ROSE,6);c.restore()
    rr(c,38,24,20,30,10);O(c,ROSE,4);c.restore();c.restore()
def lightup(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;o=ss(.35,.95,u);inn=ss(.75,1.6,u);li=ss(1.0,1.7,u);hu=k+2.9;q=ss(hu,hu+.5,u);X=210
    rr(c,X-130,700,260,GY-698,6);O(c,PALE,8)
    a=P_(c,mix(60,260,inn),H_,A,t,look=.8,lookv=.25*ss(k,k+.6,u),smile=mix(.1,.66,ss(k+1,k+1.8,u)),blush=.6*ss(l-.2,l+.4,u),glowh=.2+.8*ss(l-.2,l+.4,u),hr=mix((.10,.24),(.11,.23),1),br=1,fl=-.042-.06*math.sin(u*11)*(0<inn<1),fr=.042+.06*math.sin(u*11)*(0<inn<1)) if u>.5 else None
    c.save();c.rectangle(-200,600,X-130+200-4,900);c.clip();c.set_source_rgb(*PAPER);c.paint();c.restore();c.new_path();floor(c,GY)
    w=260*(1-.86*o);c.new_path();c.move_to(X-130,700);c.line_to(X-130+w,700-36*o);c.line_to(X-130+w,GY+26*o);c.line_to(X-130,GY);c.close_path();O(c,(1,1,1),8);c.new_path();c.arc(X-130+w-22*(1-.6*o),1060,10*(1-.4*o),0,7);O(c,ROSE,4)
    if a:   # milk
        x,y=a['hand'];c.save();c.translate(x+4,y+52);rr(c,-34,-40,68,96,6);O(c,(1,1,1),6);c.new_path();c.move_to(-34,-40);c.line_to(-16,-66);c.line_to(16,-66);c.line_to(34,-40);c.close_path();O(c,ROSE,6);txt(c,'milk',0,20,30,PLUM,1,'Uns Sans');c.restore();c.new_path();c.arc(x,y,13,0,7);c.set_source_rgb(*INKL);c.fill()
    j=ss(1.0,1.4,u)*(1-.7*ss(l,l+1,u));dog(c,mix(700,520,ss(.8,1.6,u)),GY,1.0,t,j,1,-1)
    b=P_(c,850,H_,B,t,look=-.8,lookv=-.02,smile=mix(-.02,.68,li),brow=.7*li*(1-ss(2,3,u)),blush=.3+.6*li,glowh=mix(.2,1,li),hl=mix((-.05,.33),(-.014,.15),q),bl=1,hr=mix((.05,.33),(.014,.15),q),br=-1,drop=-.012*abs(math.sin(t*8))*q*(1-ss(l,l+.5,u)))
    rays(c,b['head'][0],b['head'][1],110,110+54+8*math.sin(t*6),9,li)
    g=ss(l,l+.8,u)
    if g>0: thread(c,a['heart'],b['heart'],-40,g,t,n=g);heart(c,555,790,56*back(l+.7,l+1.2,u)+.1,ROSE,g)
def fir(c,x,y,s):
    ln(c,[(x,y),(x,y-60*s)],12*s)
    for i in range(3): w=(104-24*i)*s;Y=y-50*s-i*76*s;c.new_path();c.move_to(x-w,Y);c.line_to(x,Y-124*s);c.line_to(x+w,Y);c.close_path();O(c,PALE if i%2 else (1,1,1),5)
def slowwalk(c,u,t,at,d):
    k=at(1);l=at(2);H_=640;sl=ss(.8,1.9,u);v=mix(330,130,sl);pos=330*u-200*max(0,(u-1.35))*ss(.8,1.9,u) if u>.8 else 330*u
    for i in range(4): X=(i*420+200-pos*.55)%1680-250;fir(c,X,GY-6,.95+.25*(i%2))
    floor(c,GY);snow(c,t,30)
    ph=lambda w:math.sin(u*w);sa=.055*ph(7.2);wb=mix(11,7.2,1);sb=mix(.10*ph(11),.055*ph(7.2),sl)
    for r in range(16):
        X=(r*92-pos)%1472-190
        if X<330: c.save();c.translate(X,GY+44+(r%2)*18);c.scale(1.7,.62);c.new_path();c.arc(0,0,12,0,7);c.restore();c.set_source_rgb(*SOFT);c.fill()
        X2=X+34
        if X2<mix(840,600,sl): c.save();c.translate(X2,GY+98+(r%2)*18);c.scale(2.0,.62);c.new_path();c.arc(0,0,14,0,7);c.restore();c.set_source_rgb(*DEEP);c.fill()
    lh=ss(l,l+.8,u)
    a=P_(c,370,H_,A,t,look=.8,smile=mix(.05,.62,sl),blush=.6*sl+.2,glowh=.4+.6*lh,fl=-.03-sa,fr=.03+sa,hr=(.07,.30),br=1,drop=.006*math.sin(u*14))
    scarf(c,a,H_,t,1)
    b=P_(c,mix(880,640,sl),H_,B,t,look=mix(.5,-.8,ss(.55,.95,u)),smile=mix(.1,.55,sl),blush=.5*sl,glowh=.4+.6*lh,fl=-.042-sb,fr=.042+sb,drop=.006*math.sin(u*14))
    e=ss(k,k+.4,u)*(1-ss(k+1.9,k+2.3,u))
    if e>0:   # home, in his head
        cloudt(c,800,640,300,190,e,CREAM,-.5);c.push_group();c.save();c.translate(800,700);rr(c,-52,-72,104,72,4);O(c,(1,1,1),5);c.new_path();c.move_to(-70,-68);c.line_to(0,-128);c.line_to(70,-68);c.close_path();O(c,ROSE,5);c.rectangle(-14,-44,28,44);O(c,PALE,4);c.restore()
        [txt(c,'~',842+8*math.sin(t*2+i),588-0*i,34,PLUM,.6) for i in range(1)];c.pop_group_to_source();c.paint_with_alpha(e)
    if lh>0:
        thread(c,a['heart'],b['heart'],40,lh,t,n=lh);x,y=505,655;s=back(l+.7,l+1.2,u)   # a clock with a heart for a face
        if s>.02: c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.arc(0,0,74,0,7);O(c,(1,1,1),7);heart(c,0,2,50,ROSE);an=-t*.9;ln(c,[(0,0),(math.sin(an)*48,-math.cos(an)*48)],7);ln(c,[(0,0),(20,14)],7);c.restore()
def twice(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;q2=k+2.25;m=ss(q2+.5,q2+1.5,u);si=ss(l-.3,l+.5,u);wk=ss(0,.9,u)
    bench(c,400,560)
    a=P_(c,300,H_,A,t,sit=1,look=mix(.25,.75,ss(k+.7,k+1.1,u)),lookv=mix(.7,.0,ss(k+.7,k+1.0,u)*(1-ss(k+1.4,k+1.7,u))+m),smile=mix(-.22,.35,m)+.25*(k+.8<u<k+1.6),brow=.8*(1-m),blush=.3+.4*m,glowh=.25+.75*m,hl=(.05,.235),hr=(.11,.235),tilt=-.05*(1-m))
    x=mix(mix(1180,840,wk),560,si);st=math.sin(u*11)*.07*((0<wk<1) or (0<si<1))
    b=P_(c,x,H_,B,t,sit=si,look=-.8,lookv=.2*(1-si),smile=.25+.15*m,brow=.6*(1-m),blush=.4,glowh=.5+.5*m,hl=mix((-.05,.33),(-.02,.235),si),hr=mix((.05,.33),(.09,.235),si),fl=-.04-st,fr=.04+st,lean=-.05*ss(q2,q2+.4,u)*(1-si))
    n=1-m   # the tangle over her head comes undone
    if n>.02:
        c.new_path();cx,cy=a['head'][0]-30,a['head'][1]-205
        for i in range(420): z=i*.13+t*.5;r=62+30*math.sin(i*.071*2.7);(c.line_to if i else c.move_to)(cx+math.cos(z)*r*1.35,cy+math.sin(z*1.31)*r*.72)
        c.set_line_width(5);c.set_line_join(1);c.set_source_rgba(*INKL,n);c.stroke()
    say(c,745,725,['you okay?'],54,u,k,1-ss(k+.95,k+1.2,u),50)
    say(c,585,800,['I’m fine.'],50,u,k+.95,1-ss(q2-.35,q2-.1,u),-100)
    say(c,745,725,['and really?'],60,u,q2,1-ss(l-.4,l-.1,u),50,ROSE)
    if si>0:
        thread(c,a['heart'],b['heart'],40,si,t,n=si)
        for i in range(4):   # small caring things, floating up the list
            e=back(l+1.1+i*.35,l+1.5+i*.35,u);X,Y=[(790,1250),(930,1130),(800,1000),(930,880)][i]
            if u>l+1.1+i*.35:
                Y+=6*math.sin(t*2+i);c.save();c.translate(X,Y);c.scale(e,e)
                if i==0: cup(c,-4,34,80,(.97,.93,.86),1,t)
                elif i==1: rr(c,-58,-30,116,64,26);O(c,ROSE,6);[ln(c,[(-30+q*20,-24),(-30+q*20,28)],3.5) for q in range(4)]
                elif i==2: rr(c,-44,-54,88,108,8);O(c,(1,1,1),6);[ln(c,[(-24,-26+q*24),(24-14*q,-26+q*24)],5) for q in range(3)]
                else: heart(c,0,0,62,ROSE)
                c.restore()
def lampon(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=600;on=k+2.55;lit=ss(on-.05,on+.25,u);wk=ss(0,2.6,u);g=ss(l+.2,l+1.0,u)
    moon(c,150,640,48);[ln(c,[(x-9,y),(x+9,y)],4,SOFT) or ln(c,[(x,y-9),(x,y+9)],4,SOFT) for x,y in((300,600),(90,800),(400,720))]
    c.rectangle(520,760,640,GY-760);O(c,(1,1,1),8);c.new_path();c.move_to(470,768);c.line_to(800,560);c.line_to(1200,560);c.line_to(1200,768);c.close_path();O(c,PALE,8)
    rr(c,566,1040,150,GY-1040,8);O(c,(1,1,1),7);c.new_path();c.arc(692,1220,9,0,7);O(c,ROSE,4);c.save();c.translate(640,1120);c.rotate(-.05);rr(c,-52,-34,104,74,4);O(c,(1,1,1),4);txt(c,'soup’s',0,-4,28,PLUM,1,'Uns Sans');txt(c,'on the hob',0,24,20,PLUM,1,'Uns Sans');c.restore()
    for x,y,w,h in((600,820,130,130),(840,820,130,130)):   # sleeping windows
        rr(c,x,y,w,h,8);O(c,PALE,6);ln(c,[(x+w/2,y),(x+w/2,y+h)],4);ln(c,[(x,y+h/2),(x+w,y+h/2)],4)
        for i in range(2):
            e=((u+x*.01)*.4+i/2)%1;z=ss(k+.6,k+1,u)*math.sin(e*3.14)
            txt(c,'z',x+w-30+e*60,y+50-e*190,54+34*e,PLUM,z,'Uns Ital')
    X,Y,W2,H2=780,1030,230,230;rr(c,X,Y,W2,H2,10);O(c,ROSE if lit>.4 else PALE,7)
    c.save();c.translate(X+W2/2,Y+H2);ln(c,[(0,-6),(0,-96)],9);ln(c,[(-34,-6),(34,-6)],9);c.new_path();c.move_to(-34,-160);c.line_to(34,-160);c.line_to(62,-88);c.line_to(-62,-88);c.close_path();O(c,(1,1,1),6);c.restore();ln(c,[(X-14,Y+H2+6),(X+W2+14,Y+H2+6)],10)
    if lit>0:
        for an in(-2.6,-2.1,-.95,-.5,.35,2.85): ln(c,[(X+W2/2+math.cos(an)*158,Y+H2/2+math.sin(an)*150),(X+W2/2+math.cos(an)*(158+38*lit),Y+H2/2+math.sin(an)*(150+38*lit))],7,DEEP)
    st=math.sin(u*8)*.07*(wk<1);a=P_(c,mix(-60,330,wk),H_,A,t,look=.8,lookv=mix(.45,-.05,lit),smile=mix(-.12,.6,ss(on+.2,on+.9,u)),brow=.3*(1-lit),blush=.6*lit,glowh=mix(.2,1,lit),lids=.55*(1-lit),fl=-.042-st,fr=.042+st,hl=(-.055,.33),hr=mix((.05,.33),(.055,.11),g),br=1,tilt=.05*(1-lit))
    x,y=a['handl'];x-=26;c.save();c.translate(x,GY-8);ln(c,[(0,-128),(0,y-GY+8)],7);rr(c,-52,-132,104,128,14);O(c,(1,1,1),6);ln(c,[(-24,-124),(-24,-12)],4);ln(c,[(24,-124),(24,-12)],4);c.restore()
    if g>0: thread(c,a['heart'],(X+W2/2,Y+100),-60,g,t,n=g)
def havefun(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;wk=ss(.2,2.4,u);w2=ss(l+1.2,l+3.0,u);dn=ss(l-.1,l+.4,u);wv=ss(l+.1,l+.5,u);st=math.sin(u*9)*.07*((0<wk<1) or (0<w2<1))
    b=P_(c,180,H_,B,t,look=.8,smile=mix(.3,.62,wv),blush=.4+.3*wv,glowh=.5+.5*wv,hr=mix((.05,.33),(.16,-.10+.035*math.sin(t*11)),wv),br=1)
    f=P_(c,mix(610,930,wk)+240*w2,H_,F,t,look=mix(.7,-.6,ss(l+.3,l+.6,u)*(1-w2)),smile=.45,fl=-.042-st,fr=.042+st)
    a=P_(c,mix(430,735,wk)+240*w2,H_,A,t,look=mix(.7,-.85,ss(l+.3,l+.7,u)*(1-ss(l+1.6,l+2,u))),smile=mix(.4,.66,wv),blush=.4+.4*wv,glowh=.4+.6*wv,fl=-.042+st,fr=.042-st,hl=mix((-.055,.33),(-.15,-.08+.03*math.sin(t*10)),ss(l+.6,l+1,u)*(1-w2)),bl=-1)
    e=ss(k+.1,k+.5,u)
    if e>0 and dn<1:
        c.save();c.translate(0,900*dn*dn);S_=['where are you?','who’s there?','send a photo','hello??']
        def body(w,h):
            for i,s in enumerate(S_): q=k+.75+i*.6;msg(c,w-18,40+i*102,s,1,ss(q,q+.1,u),34,k=back(q,q+.3,u))
        big(c,455,1010,330,body,.25*dn,a=e);x=ss(k+3.6,k+4.1,u)
        if x>0: ln(c,[(300,760),(300+310*min(1,x*2),760+500*min(1,x*2))],17,DEEP);x>.5 and ln(c,[(610,760),(610-310*(x*2-1),760+500*(x*2-1))],17,DEEP)
        c.restore()
    say(c,330,700,['have fun!'],62,u,l+.45,1,-70,ROSE)
    if wv>0: thread(c,b['heart'],a['heart'],120,wv,t,n=wv)
def tree(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);X=500;H_=640;en=ss(l+.1,l+1.3,u);li=ss(l+1.55,l+2.0,u)
    ln(c,[(X,GY),(X,GY-90)],34);tw_=1+.006*math.sin(t*2)
    for i,(w,y,h) in enumerate(((250,GY-70,250),(200,GY-230,230),(145,GY-385,220))): c.new_path();c.move_to(X-w,y);c.curve_to(X-w*.4,y+26,X+w*.4,y+26,X+w,y);c.line_to(X,y-h*tw_);c.close_path();O(c,(1,1,1),7)
    a=P_(c,165,H_,A,t,look=.8,lookv=mix(-.2,0,en),smile=mix(.2,.68,max(li,.4*ss(1,2,u))),brow=.8*li*(1-ss(l+2.4,l+3,u)),blush=.3+.6*li,glowh=.4+.6*li,hr=mix((.05,.33),mix((.17,.10),(.13,.13),li),ss(.3,.8,u)*(1-ss(k-.2,k+.3,u))+li*.999),br=1)
    I=[(X-140,GY-110),(X+110,GY-125),(X-70,GY-255),(X+80,GY-300),(X,GY-430)]
    for i,(x,y) in enumerate(I):
        q=.45+i*.55;e=back(q,q+.4,u)
        if u<q: continue
        sw=.10*math.sin(t*1.8+i);c.save();c.translate(x,y);c.rotate(sw);ln(c,[(0,0),(0,20)],4);c.translate(0,58);c.scale(max(.02,e),max(.02,e));c.new_path();c.arc(0,0,44,0,7);O(c,ROSE if i in(1,2,4) else (1,1,1),5)
        if i==0: c.save();c.translate(-6,30);dog(c,0,0,.34,t,0,1,1);c.restore()
        elif i==1:
            for q2,z in((-13,-8),(11,8)): c.save();c.translate(q2,z);c.scale(.62,1);c.new_path();c.arc(0,0,15,0,7);c.restore();c.set_source_rgb(*INKL);c.fill();c.new_path();c.arc(q2,z+19,6,0,7);c.fill()
        elif i==2: txt(c,'really?',0,9,25,PLUM,1,'Uns Sans')
        elif i==3: ln(c,[(0,24),(0,-2)],5);ln(c,[(-13,25),(13,25)],5);c.new_path();c.move_to(-11,-24);c.line_to(11,-24);c.line_to(22,0);c.line_to(-22,0);c.close_path();O(c,ROSE,4)
        else: txt(c,'have',0,-2,22,PLUM,1,'Uns Sans');txt(c,'fun',0,20,22,PLUM,1,'Uns Sans')
        c.restore()
    e=back(3.2,3.7,u)
    if u>3.2: heart(c,X,GY-640,70*e*(1+.06*math.sin(t*5)),ROSE,1);rays(c,X,GY-640,74,74+34,7,li)
    if en>0:
        st=math.sin(u*10)*.07*(en<1);b=P_(c,mix(1200,890,en),H_,B,t,look=-.8,smile=mix(.05,.66,ss(l+1.9,l+2.5,u)),blush=.7*li,glowh=.3+.7*li,fl=-.042-st,fr=.042+st)
        if li>0: rays(c,a['head'][0],a['head'][1],108,160+6*math.sin(t*6),9,li)
for _n in 'h_scarf lightup slowwalk twice lampon havefun tree'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
