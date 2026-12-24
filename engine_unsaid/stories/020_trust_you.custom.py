# film 020: they trust you
def O(c,col=(1,1,1),w=5): c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INKL);c.set_line_width(w);c.set_line_join(1);c.stroke()
def ln(c,p,w=5,col=INKL): c.new_path();[c.line_to(*z) for z in p];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
def say(c,x,y,rows,size,u,q,out=1,tail=0,col=(1,1,1)):
    if u>q-.05 and out>0: bubble(c,x,y,rows,size,(1,.97,.95) if col!=ROSE else GOLD,PLUM,out,tail,s=back(q,q+.35,u))
def h_trust(c,u,t,at,d):   # he lets himself fall; she is there
    floor(c,GY);k=at(1);f=ss(.05,.80,u);h=690;hit=ss(.78,.86,u)*(1-ss(.86,1.25,u));rec=ss(k+1.3,k+2.2,u);a_=mix(0,-.62,f)+.05*hit;a_=mix(a_,-.05,rec)
    a=P_(c,mix(250,262,hit),h,A,t,look=.75,lookv=mix(.1,.35,f)*(1-rec),smile=mix(.0,.6,ss(.9,1.4,u)),brow=.9*f*(1-ss(.9,1.4,u)),blush=.6*ss(1,1.6,u),glowh=ss(.9,1.4,u),hl=mix((.12,.16),(.05,.25),rec),hr=mix((.19,.20),(.08,.20),rec),bl=1,br=1,lean=-.05*f*(1-rec)-.05*hit)
    piv=mix(690,600,rec)
    c.save();c.translate(piv,GY);c.rotate(a_);c.translate(-piv,-GY);b=P_(c,piv,h,B,t,look=mix(-.3,-.75,rec),smile=.45,lids=1.2*(1-ss(k,k+.4,u)),blush=.5,glowh=1,hl=mix((-.14,.10),(-.05,.33),rec),hr=mix((.15,.09),(.05,.33),rec),bl=-1,br=1,shadow=0);c.restore()
    if hit>.02 or .85<u<1.5:
        q=ss(.8,1.3,u)
        for i in range(6): an=-2.7+i*.5;x,y=430+math.cos(an)*(90+70*q),900+math.sin(an)*(90+70*q);ln(c,[(x,y),(x+math.cos(an)*34*(1-q),y+math.sin(an)*34*(1-q))],6,DEEP)
    if rec>0: heart(c,430,720,60*back(k+2.0,k+2.5,u)+.1,ROSE,rec)
def lock_(c,x,y,s,op):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.save();c.translate(26,-20);c.rotate(-.0+.75*op);c.translate(-26,-22*op);c.new_path();c.move_to(-26,0);c.line_to(-26,-24);c.curve_to(-26,-62,26,-62,26,-24);c.line_to(26,0);c.restore();c.set_line_width(13);c.set_source_rgb(*INKL);c.stroke();rr(c,-42,-22,84,70,12);O(c,ROSE,6);c.arc(0,8,8,0,7);c.set_source_rgb(*INKL);c.fill();c.rectangle(-3.5,8,7,20);c.fill();c.restore()
def handphone(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);g=ss(.5,1.1,u);wk=ss(k+1.7,k+3.0,u);H_=640;bx=mix(700,980,wk);st=math.sin(u*11)*.10*(0<wk<1)
    a=P_(c,250,H_,A,t,look=mix(.75,.5,wk),lookv=.35*g,smile=mix(.1,.45,ss(m,m+.6,u)),brow=.7*g*(1-ss(l,l+.6,u)),blush=.4*g,glowh=ss(m-.1,m+.5,u),hl=mix((-.05,.33),(.10,.19),g),hr=mix((.05,.33),(.16,.17),g),bl=1,br=1)
    b=P_(c,bx,H_,B,t,look=mix(-.8,.8,ss(k+1.4,k+1.8,u)),smile=.4,glowh=.6,hl=mix((-.20,.14),(-.05,.33),ss(1.0,1.5,u)),bl=-1,fl=-.04-st,fr=.04+st)
    x,y=mix(bx-.20*H_-10,a['hand'][0]+6,g),mix(b['sh'][1]+.12*H_,a['hand'][1]-60,g)
    z=ss(l-.1,l+.6,u)*(1-ss(m-.2,m+.3,u));X,Y=mix(x,560,z),mix(y,930,z);W_=mix(74,330,z)
    def body(w,h):
        if z<.3: heart(c,w/2,h/2,w*.22,ROSE);return
        q=[('mum',1),('bank',0),('photos',1),('3 am notes',0)]
        for i,(s,r) in enumerate(q):
            e=ss(l+.4+i*.28,l+.7+i*.28,u);rr(c,20,46+i*118,w-40,94,20);c.set_source_rgba(*(ROSE if r else PALE),e);c.fill();txt(c,s,w/2,46+i*118+60,40,PLUM,e,'Uns Sans')
    big(c,X,Y,W_,body,-.06*(1-z))
    e=ss(m-.05,m+.4,u)
    if e>0:   # the phone was a key all along
        kx,ky=545,900;s=1.5*back(m-.05,m+.4,u);c.save();c.translate(kx,ky);c.rotate(-.5+.05*math.sin(t*2));c.scale(s,s);c.new_path();c.arc(-70,0,46,0,7);O(c,ROSE,7);c.arc(-70,0,18,0,7);O(c,(1,1,1),6);rr(c,-26,-11,150,22,8);O(c,ROSE,7);c.rectangle(74,11,18,30);O(c,ROSE,7);c.rectangle(102,11,18,24);O(c,ROSE,7);c.restore()
    say(c,670,760,['can you text','my mum back?'],48,u,k,1-ss(k+1.9,k+2.2,u),40)
def suitcase(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);o=ss(k+1.4,k+2.0,u);H_=640
    a=P_(c,190,H_,A,t,look=.8,lookv=mix(.3,.0,o),smile=mix(.15,.4,ss(l,l+1,u)),brow=.6*o*(1-ss(l,l+1,u)),blush=.4*o,glowh=.3+.7*o,hr=mix((.05,.33),(.13,.12),o),br=1)
    b=P_(c,890,H_,B,t,look=-.8,lookv=.2*(1-o),smile=mix(.05,.35,o),brow=.5*(1-o),blush=.6*o,glowh=.4+.6*o,hl=mix((-.13,.27),(-.17,.10),o),bl=-1)
    X,Y=540,GY-14;c.save();c.translate(X,Y)
    c.save();c.translate(0,-190);c.scale(1,mix(1,-1.0,o));rr(c,-170,-10,340,70,18);O(c,(1,1,1),6);c.restore()
    I=[(-150,-520,0),(10,-620,1),(150,-500,2),(-60,-400,3),(95,-360,4)]
    for i,(x,y,w) in enumerate(I):
        e=back(k+1.5+i*.18,k+2.1+i*.18,u)
        if u<k+1.5+i*.18: continue
        fx,fy=x*e+8*math.sin(t*1.6+i),mix(-190,y,e)+10*math.sin(t*1.9+i*2);c.save();c.translate(fx,fy);c.rotate(.12*math.sin(t+i))
        if w==0: rr(c,-52,-62,104,118,6);O(c,(1,1,1),5);c.rectangle(-40,-50,80,76);O(c,ROSE,4);c.arc(0,-8,17,0,7);O(c,(1,1,1),4);ln(c,[(0,9),(0,24)],5)
        elif w==1: heart(c,0,0,62,ROSE);ln(c,[(-4,-30),(10,-8),(-10,8),(6,34)],6)
        elif w==2: c.new_path();c.move_to(-62,6);c.line_to(62,-40);c.line_to(10,46);c.line_to(-6,16);c.close_path();O(c,(1,1,1),5);ln(c,[(-6,16),(62,-40)],4)
        elif w==3: rr(c,-46,-34,92,68,6);O(c,(1,1,1),5);ln(c,[(-46,-34),(0,8),(46,-34)],5);heart(c,0,14,15,DEEP)
        else: c.arc(0,0,34,0,7);O(c,(1,1,1),5);ln(c,[(0,0),(0,-20)],5);ln(c,[(0,0),(14,8)],5)
        c.restore()
    rr(c,-170,-190,340,190,22);O(c,ROSE,7);ln(c,[(-170,-120),(170,-120)],5)
    if o<.3: rr(c,-48,-250,96,46,20);c.set_source_rgb(*INKL);c.set_line_width(12);c.stroke()
    rr(c,-128,-96,256,66,10);O(c,(1,1,1),4);txt(c,'the real story' if o>.5 else 'I’m fine',0,-52,36,PLUM,1,'Uns Sans');c.restore()
def pancake(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;f1=(u-k)/1.05;f2=(u-k-1.15)/.85;flick=ss(k-.15,k,u)*(1-ss(k,k+.2,u))+ss(k+1.0,k+1.15,u)*(1-ss(k+1.15,k+1.35,u));on=u>k+2.0;la=ss(l,l+.7,u)
    x=690;b=P_(c,x,H_,B,t,look=mix(-.35,-.8,la),lookv=-.7*(0<f1<1 or 0<f2<1),smile=.62 if la>.3 else (.1 if not on else -.15),brow=.8 if on else .3,blush=.8*on,glowh=.4+.6*la,hl=(-.235,.13-.09*flick),bl=-1,hr=mix((.05,.33),(.10,.02),on*(1-la)),br=1,mouth_o=.9 if on and u<k+2.6 else 0,shadow=1)
    a=P_(c,215,H_,A,t,look=.8,lookv=-.3*(0<f2<1),smile=mix(.25,.72,ss(k+2.0,k+2.3,u)),blush=.6*on,glowh=.4+.6*la,hl=(-.05,.33),hr=mix((.05,.33),(.09,.03),ss(k+2.0,k+2.4,u)*(1-la)),br=1,tilt=.05*math.sin(u*13)*on*(1-ss(l+.8,l+1.5,u)),lids=.9*(k+2.1<u<l+.6))
    px,py=b['handl'][0]-88,b['handl'][1]-2;ln(c,[(b['handl'][0]+8,b['handl'][1]),(px+40,py)],13);c.save();c.translate(px,py);c.scale(1,.28);c.new_path();c.arc(0,0,74,0,7);c.restore();c.set_source_rgb(*INKL);c.fill()
    rr(c,430,1210,190,GY-1212,10);O(c,(1,1,1),5);
    for i in range(2): c.arc(482+i*86,1240,10,0,7);O(c,ROSE,4)
    c.rectangle(452,1270,146,80);O(c,PALE,4)
    def cake(X,Y,r,sq=.30): c.save();c.translate(X,Y);c.rotate(r);c.scale(1,sq);c.new_path();c.arc(0,0,60,0,7);c.restore();O(c,ROSE,5)
    if f1<0: cake(px,py-12,0)
    elif f1<1: cake(mix(px,470,f1),mix(py,GY-8,f1)-430*4*f1*(1-f1)*.9,f1*9)
    else: cake(470,GY-10,0)
    if f1>=1:
        hx,hy=b['head'][0]-4,b['head'][1]-b['r']*1.02
        if f2<0: cake(px,py-12,0)
        elif f2<1: cake(mix(px,hx,f2),mix(py,hy,f2)-300*4*f2*(1-f2)*.7,f2*8)
        else: cake(hx,hy,.10);c.save();c.translate(hx-44,hy);ln(c,[(0,0),(-6,30)],9,ROSE);c.restore()
    if la>0: thread(c,a['heart'],b['heart'],80,la,t,n=la)
    if on and u<l+1.6:
        for i in range(3): e=((u-k-2.1)*.8+i*.3)%1;txt(c,'ha',300+i*46+20*e,690-60*e-i*14,46,PLUM,math.sin(e*3.14),'Uns Ital')
def signpost(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;co=ss(.7,1.5,u);X=540;w=.05*math.sin(t*1.5)
    ln(c,[(X,GY),(X,700)],16)
    for y,s,q in((770,'stay',-1),(900,'go',1)):
        c.save();c.translate(X,y);c.rotate(w*q);c.new_path();c.move_to(-q*70,-44);c.line_to(q*120,-44);c.line_to(q*172,0);c.line_to(q*120,44);c.line_to(-q*70,44);c.close_path();O(c,ROSE if s=='go' else (1,1,1),6);txt(c,s,q*28,18,54,PLUM,1,'Uns Sans');c.restore()
    bx=mix(690,770,ss(.5,1.2,u));look=mix(-.2,.2,.5+.5*math.sin(t*2.2)) if co<.5 else mix(-.75,-.75,1)
    b=P_(c,860,H_,B,t,look=look,lookv=-.35*(1-co),smile=mix(-.15,.3,ss(k+2,k+3,u)),brow=.8*(1-ss(k+2,k+3,u)),glowh=.4+.5*co,hr=mix((.12,-.01),(.05,.33),co),br=1,blush=.3*co)
    s_=ss(k+1.4,k+2.2,u);a=P_(c,mix(-120,220,co),H_,A,t,look=.8,smile=mix(.25,.5,s_),glowh=.3+.7*co,blush=.3,hr=mix((.05,.33),(.13,.02),s_*(1-ss(l-.2,l+.3,u))),br=1,fl=-.04-.1*math.sin(u*11)*(0<co<1),fr=.04+.1*math.sin(u*11)*(0<co<1))
    if s_>0:   # her view, as two dotted lines
        o=s_*(1-ss(l-.1,l+.3,u));ex,ey=a['head'][0]+80,a['head'][1]
        for (tx,ty) in((X-150,770),(X-80,900)):
            for i in range(9):
                v=(i+(t*1.4)%1)/9;c.arc(mix(ex,tx,v),mix(ey,ty,v),6,0,7);c.set_source_rgba(*DEEP,o*math.sin(v*3.14));c.fill()
    say(c,760,690,['what would','you see?'],48,u,k+.1,1-ss(k+1.9,k+2.2,u),70)
    e=ss(l-.05,l+.5,u)
    if e>0:   # two chairs, one kept for her
        for q,cx in((-1,395),(1,690)): c.save();c.translate(cx,GY-4);c.scale(1,max(.02,e));ln(c,[(q*44,0),(q*44,-250),(q*44,-120),(-q*44,-120),(-q*44,0)],11,INKL if q>0 else DEEP);c.restore()
def saysno(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);n=ss(.95,1.2,u);H_=660;hg=ss(l+2.6,l+3.5,u)
    a=P_(c,mix(230,330,hg),H_,A,t,look=.8,smile=mix(mix(.2,-.05,n),.6,ss(k+.9,k+1.8,u)),brow=.9*n*(1-ss(k+1,k+1.7,u)),blush=.5*hg,glowh=.3+.7*hg,hr=mix((.05,.33),(.17,.16),hg),br=1)
    b=P_(c,mix(830,700,hg),H_,B,t,look=-.8,smile=mix(.05,.5,ss(l+1.6,l+2.5,u)),brow=-.35*n*(1-ss(l,l+1,u)),blush=.6,glowh=.4+.6*hg,hl=mix((-.29,.07),(-.17,.17),hg),bl=-1,lids=.35*(k<u<k+1.6))
    if hg<.75:   # a sign on a stick: yes, turned over to no
        x,y=b['handl'];y+=520*hg*hg;fl=math.cos(math.pi*ss(.75,1.15,u));c.save();c.translate(x,y);c.rotate(-.05+.03*math.sin(t*3));ln(c,[(0,40),(0,-120)],10);c.translate(0,-200);c.save();c.scale(.86*max(.03,abs(fl)),.86);rr(c,-128,-84,256,168,26);O(c,ROSE if fl<0 else (1,1,1),7)
        if abs(fl)>.2: txt(c,'no.' if fl<0 else 'yes',0,34,104,PLUM,1,'Uns Serif')
        c.restore();c.restore()
    e=ss(l,l+.4,u)*(1-ss(l+1.4,l+1.8,u))
    if e>0:   # a scared yes, shaking
        c.save();c.translate(455+5*math.sin(t*34),672);bubble(c,0,0,['y-yes…'],62,(.93,.92,.98),PLUM,e,0);c.restore()
    if hg>0: thread(c,a['heart'],b['heart'],50,hg,t,n=hg);heart(c,515,720,54*back(l+3.0,l+3.5,u)+.1,ROSE,hg)
def jar(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=660;g=ss(k+.5,k+1.5,u);w=ss(l,l+.8,u)
    n=min(5,int(max(0,u-.5)/.42)+1)
    for i in range(n if g<=0 else 5):   # small bricks, one on another
        e=back(.4+i*.42,.75+i*.42,u);y=GY-24-i*62;c.save();c.translate(540+(i%2*2-1)*8,mix(y-260,y,min(1,e)));rr(c,-92,-54,184,54,8);O(c,ROSE if i==4 else (1,1,1),5);c.restore()
    a=P_(c,250,H_,A,t,look=.8,lookv=.35*g,smile=mix(.1,.62,w),brow=.7*g*(1-w),blush=.7*w,glowh=.3+.5*w,hl=mix((-.05,.33),(.10,.17),g),hr=mix((.05,.33),(.19,.16),g),bl=1,br=1)
    b=P_(c,830,H_,B,t,look=-.8,lookv=.3*(1-g),smile=mix(.0,.6,w),brow=.7*(1-w),blush=.7,glowh=.3+.5*w,hl=mix((-.13,.18),(-.05,.33),ss(.8,1,g)) if g>=1 else (mix(-.13,-.26,g),.15),bl=-1,hr=(.05,.33))
    x=mix(b['sh'][0]-.13*H_-20,a['sh'][0]+.155*H_,g) if g<1 else a['sh'][0]+.155*H_;y=a['sh'][1]+.15*H_-6;s=1.0
    if u>k-.3:
        e=ss(k-.3,k+.1,u);c.save();c.translate(x,y);c.scale(s*e+.01,s*e+.01);rr(c,-52,-128,104,128,26);O(c,(1,1,1),6);rr(c,-40,-148,80,24,8);O(c,PALE,5);heart(c,0,-56+4*math.sin(t*3),(30+4*math.sin(t*5))*1.0,DEEP);ln(c,[(-34,-104),(-34,-60)],5,SOFT);c.restore()
    say(c,300,700,['thank you for','telling me'],48,u,l+1.1,1,-40,ROSE)
for _n in 'h_trust handphone suitcase pancake signpost saysno jar'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
