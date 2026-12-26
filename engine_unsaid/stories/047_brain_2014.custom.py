# film 047: your brain wants to discuss 2014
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
def brain(c,x,g,s,t,look=0,lookv=0,smile=.4,hl=None,hr=None,b=1,lids=0,mo=0,legs=1,rot=0):   # the brain, on night shift. g = where its feet stand, s = half its width
    j=abs(math.sin(t*5))*8*b;y=g-s*(1.42 if legs else .72)-j;c.save();c.translate(x,y);c.rotate(rot)
    if legs: [ln(c,[(q*s*.30,s*.5),(q*s*.32,s*1.38+j),(q*s*.32+q*16,s*1.38+j)],10) for q in(-1,1)]
    for q,h in((-1,hl),(1,hr)):
        a=(q*s*.84,s*.16);e=h or (q*s*1.18,s*.62);ln(c,[a,((a[0]+e[0])/2+q*8,(a[1]+e[1])/2+12),e],10);fist(c,e,11)
    P=[(-.70,.12,.36),(-.60,-.28,.36),(-.22,-.52,.36),(.24,-.52,.36),(.62,-.26,.36),(.72,.14,.34),(.34,.34,.36),(-.30,.36,.36)]
    c.new_path()
    for a,b_,r in P: c.new_sub_path();c.arc(a*s,b_*s,r*s,0,6.2832)
    c.set_line_width(13);c.set_source_rgb(*INKL);c.stroke();c.new_path()
    for a,b_,r in P+[(0,0,.62)]: c.new_sub_path();c.arc(a*s,b_*s,r*s,0,6.2832)
    c.set_source_rgb(*ROSE);c.fill()
    ln(c,[(0,-s*.80),(s*.03,-s*.62),(-s*.03,-s*.46)],5);[bz(c,(q*s*.30,-s*.62),(q*s*.52,-s*.70),(q*s*.62,-s*.42),(q*s*.42,-s*.38),5) for q in(-1,1)];[bz(c,(q*s*.66,-s*.10),(q*s*.90,-s*.16),(q*s*.92,s*.10),(q*s*.76,s*.14),5) for q in(-1,1)]
    k=look*s*.14;bk=1 if (t*.8+x*.003)%3.0>.13 else .08
    for q in(-1,1):
        X=k+q*s*.24;c.save();c.translate(X,-s*.06);c.scale(s*.15,s*.17);c.new_path();c.arc(0,0,1,0,7);c.restore();O(c,(1,1,1),4)
        if lids<.6 and bk>.5: c.new_path();c.arc(X+look*s*.06,-s*.05+lookv*s*.07,s*.075,0,7);c.set_source_rgb(*INKL);c.fill()
        else: ln(c,curve((X-s*.12,-s*.05),(X+s*.12,-s*.05),s*.05),5)
    if mo>0: c.save();c.translate(k,s*.30);c.scale(s*.10,s*.12*mo+2);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*INKL);c.fill()
    else: ln(c,curve((k-s*.15,s*.26-smile*s*.05),(k+s*.15,s*.26-smile*s*.05),smile*s*.16),6)
    c.restore();return (x,y)
def board(c,x,y,w,h,s,size,rot=0,col=(1,1,1),stick=None):
    c.save();c.translate(x,y);c.rotate(rot)
    if stick: ln(c,[(0,h/2),(0,stick)],12)
    rr(c,-w/2,-h/2,w,h,14);O(c,col,7);txt(c,s,0,size*.35,size,INKL,1,'Uns Sans');c.restore()
def wv(t,q=0): return (.215+.03*math.sin(t*9+q),-.11)
def bedroom(c,t,wide=1,shut=0,hr=None,smile=-.08,lamp=1,look=.75,brow=.8,mo=0):
    M=GY-150
    rr(c,38,GY-400,44,398,14);O(c,PALE,8);rr(c,60,M,760,84,16);O(c,(1,1,1),8);[ln(c,[(q,M+84),(q,GY-4)],15) for q in(110,770)]
    rr(c,70,M-150,130,150,40);O(c,(1,1,1),7)
    c.save();c.rectangle(-300,0,1700,M-6);c.clip();o=person(c,225,GY+8,640,A,t,sit=1,look=look,lookv=-.1,smile=smile,brow=brow,mouth_o=mo,lids=mix(.0,1,shut),blush=.4,glowh=.6,hl=(.03,.20),hr=hr or (.10,.20),bl=1,br=1,shadow=0);c.restore()
    c.new_path();c.move_to(172,M+30);c.curve_to(168,M-60,215,M-92,300,M-92);c.curve_to(380,M-150,470,M-126,520,M-62);c.curve_to(640,M-30,790,M-50,812,M-22);c.line_to(818,M+50);c.curve_to(640,M+64,400,M+44,172,M+30);c.close_path();O(c,PALE,7)
    [heart(c,a,b,20,DEEP) for a,b in((330,M-20),(460,M-40),(590,M+6),(710,M-2))]
    rr(c,872,GY-190,170,188,10);O(c,(1,1,1),7);ln(c,[(935,GY-100),(979,GY-100)],8)
    return o,M
def h_brain(c,u,t,at,d):   # night shift
    floor(c,GY);k=at(1);sl=ss(k-.35,k+.15,u)
    if sl<1:
        c.save();c.translate(-1150*sl,0);j=abs(math.sin(t*5));o,M=bedroom(c,t,mo=.55*ss(.9,1.1,u)*(1-ss(1.5,1.8,u)),look=.85)
        rr(c,882,GY-262,150,72,12);O(c,(1,1,1),7);txt(c,'2:00',957,GY-208,52,DEEP if int(t*2)%2 else INKL,1,'Uns Sans');moon(c,960,740,44)
        w=.09*math.sin(t*5);y=M-55;brain(c,620,y,104,t,look=-.7+.0*u,smile=.7,hr=(70,-150),hl=(-70,-150),mo=.0);board(c,620+30*w,y-104*1.42-8*j-180,380,146,'2014',118,w)
        if u>1.5: rays(c,620,y-104*1.42-188,214,250+8*math.sin(t*12),9,ss(1.5,1.8,u),DEEP,8,-2.95,-.19)
        c.restore()
    if sl>0:   # the wave, and who it was for
        c.save();c.translate(1150*(1-sl),0);H_=620;fi=ss(k+2.05,k+2.6,u);re=ss(k+2.5,k+2.85,u);dn=ss(k+2.7,k+3.4,u)
        b=P_(c,850,H_,B,t,look=-.85,smile=.62,blush=.4,glowh=.7,hl=(-wv(t)[0],wv(t)[1]),bl=-1,hr=(.055,.33))
        fx=mix(-150,130,fi);w=math.sin(u*16)*.05*(fi<1);f=P_(c,fx,H_,F,t,look=.85,smile=.62,blush=.4,glowh=.7,fl=-.042-w,fr=.042+w,hl=(-.055,.33),hr=wv(t,1),br=1)
        a=P_(c,480,H_,A,t,look=mix(.85,-.85,re),smile=mix(.64,-.2,re),brow=.9*re,blush=mix(.4,1,dn),glowh=.7,hl=(-.055,.33),hr=mix(wv(t),(.10,.02),dn) if 0 else mix(wv(t),(.055,.33),dn),br=1)
        thread(c,b['heart'],f['heart'],-330,ss(k+2.6,k+3.2,u),t,n=ss(k+2.5,k+3.3,u))
        say(c,850,690,['hi!!'],56,u,k+.3,1,-10);say(c,440,690,['hi!!'],56,u,k+.75,1-ss(k+2.2,k+2.4,u),20,ROSE)
        c.restore()
def cinema(c,u,t,at,d):   # one seat, one film
    floor(c,GY);k=at(1);l=at(2);X0,X1,Y0,Y1=335,1020,560,1020;op=ss(k+2.5,k+3.3,u);off=ss(k+1.45,k+1.6,u);sh=ss(l+3.0,l+3.4,u)
    [ln(c,[(q,Y1+10),(q,GY-4)],14) for q in(X0+70,X1-70)]
    c.rectangle(X0,Y0,X1-X0,Y1-Y0);O(c,(1,1,1),9)
    if op>0:
        c.save();c.rectangle(X0+5,Y0+5,X1-X0-10,Y1-Y0-10);c.clip();g=Y1-26;ln(c,[(X0,g),(X1,g)],5);yo=ss(l+2.7,l+2.9,u)
        a=person(c,480,g,345,A,t+1,sit=1,look=.7,smile=mix(.6,-.2,ss(l+3.3,l+3.6,u)),mouth_o=.7*yo*(1-ss(l+3.2,l+3.35,u)),blush=mix(.3,1,ss(l+3.3,l+3.6,u)),hl=(.08,.19),hr=(.14,.17),bl=1,br=1)
        rr(c,560,g-120,130,14,5);O(c,(1,1,1),5);ln(c,[(625,g-106),(625,g-3)],8);c.save();c.translate(625,g-122);c.scale(1,.3);c.new_path();c.arc(0,0,40,0,7);c.restore();O(c,ROSE,4)
        rr(c,430,g-90,100,16,5);O(c,PALE,4);[ln(c,[(q,g-74),(q,g-3)],7) for q in(442,518)]
        w=person(c,840,g,318,G(1),t,look=-.7,smile=.45*(1-sh),brow=.8*sh,hl=(-.12,.14),bl=-1,hr=(.05,.33));fist(c,w['handl'],9)
        rr(c,w['handl'][0]-46,w['handl'][1]-14,92,10,4);O(c,(1,1,1),4)
        s_=w['sh'];[ (c.new_path(),c.move_to(s_[0],s_[1]+12),c.line_to(s_[0]+q*20,s_[1]),c.line_to(s_[0]+q*20,s_[1]+24),c.close_path(),O(c,INKL,2)) for q in(-1,1)]
        say(c,760,g-338,['enjoy your meal!'],38,u,l+1.25,1-ss(l+2.55,l+2.7,u),60);say(c,520,g-312,['you too!'],50,u,l+2.85,1,-30,ROSE);c.restore()
    if op<1:   # the curtain
        c.save();c.rectangle(X0,Y0,X1-X0,Y1-Y0);c.clip();m=(X0+X1)/2;W_=(m-X0)
        for q in(-1,1):
            e=1-.97*op;x=X0 if q<0 else X1
            for i in range(6): a=x-q*W_*e*i/6;c.new_path();c.rectangle(min(a,a-q*W_*e/6),Y0,W_*e/6,Y1-Y0);O(c,ROSE,5)
        c.restore();c.rectangle(X0,Y0,X1-X0,Y1-Y0);c.set_line_width(9);c.set_source_rgb(*INKL);c.stroke()
    if k-.1<u<k+1.7:
        for i,s in enumerate(('work','emails','the bins','dinner')): z=(u-k-.0-i*.30)/.95;(0<z<1) and board(c,mix(1050,330,z),[660,790,900,720][i],70+34*len(s),86,s,48,.08*(-1)**i)
    # lamp
    ln(c,[(160,505),(160,590)],6);c.new_path();c.move_to(100,650);c.line_to(135,590);c.line_to(185,590);c.line_to(220,650);c.close_path();O(c,(1,1,1),7);c.new_path();c.arc(160,664,18,0,7);O(c,mix(ROSE,PALE,off),5);rays(c,160,664,34,62,5,1-off,DEEP,6,.35,2.79)
    # the only seat
    rr(c,62,GY-330,70,328,26);O(c,ROSE,8);a=person(c,165,GY-10,560,A,t,sit=1,look=.75,lookv=-.5,smile=mix(.1,-.25,sh),brow=.8*op,lids=.0,blush=mix(.4,1,sh),glowh=.6,hl=(.05,.20),hr=(.11,.20),bl=1,br=1);rr(c,84,GY-132,180,40,12) if 0 else None
    bx=880;yb=GY;brain(c,bx,yb,92,t,look=-.6 if u<l+3 else -.8,smile=.7,mo=.8*abs(math.sin(t*14)) if u>l+3.2 else 0,hl=(-90,40))
    c.new_path();c.move_to(bx-150,yb-150);c.line_to(bx-72,yb-150);c.line_to(bx-82,yb-62);c.line_to(bx-140,yb-62);c.close_path();O(c,(1,1,1),6);[ln(c,[(bx-150+i*26+12,yb-146),(bx-140+i*20+9,yb-66)],8,ROSE) for i in range(3)]
    [ (c.new_path(),c.arc(bx-140+i*20,yb-156-(i%2)*12,14,0,7),O(c,(1,1,1),4)) for i in range(4)]
def oven(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-60,-60,120,120,10);O(c,(1,1,1),6);rr(c,-42,-18,84,60,8);O(c,ROSE,5);[ (c.new_path(),c.arc(q,-40,7,0,7),c.set_source_rgb(*INKL),c.fill()) for q in(-34,-10,14,38)];c.restore()
def spot(c,u,t,at,d):   # the star of a very small show
    k=at(1);l=at(2);on=ss(k-.05,k+.12,u)*(1-ss(l+.1,l+.6,u));aw=ss(l+.2,l+.8,u);st=ss(k+1.4,k+1.7,u)*(1-aw)
    if on>0:
        c.new_path();c.move_to(490,560);c.line_to(590,560);c.line_to(800,GY);c.line_to(280,GY);c.close_path();c.set_source_rgba(*mix(PAPER,ROSE,.45*on),1);c.c.set_source_rgb(*mix(PAPER,ROSE,.45*on));c.c.fill()
    floor(c,GY)
    if on>0: group(c,on,lambda:(c.new_path(),c.move_to(478,566),c.line_to(500,520),c.line_to(580,520),c.line_to(602,566),c.close_path(),O(c,INKL,6)))
    for i,(x,P,h) in enumerate(((95,G(0),540),(275,F,560),(810,G(1),560),(985,G(2),540))):
        s=1 if x<540 else -1;e=ss(.2+.15*i,.7+.15*i,u);lk=mix(s*.9,-s*.75*(1 if i in(1,2) else -.2),aw)
        P_(c,x+(1-e)*-s*320,h,P,t+i,look=lk,lookv=-.35*aw,smile=mix(.05,.0,aw),mouth_o=.7*st,brow=mix(.9*st,.6,aw),hl=(-.055,.33),hr=(.055,.33))
    a=P_(c,540,640,A,t,look=.5*math.sin(u*5)*on,smile=mix(mix(.35,-.3,on),.4,aw),brow=.9*on,lids=0,blush=mix(.4,1,on),glowh=.7,drop=.01*on,tilt=.03*math.sin(t*22)*on,hl=(-.055,.33),hr=(.055,.33))
    if u<k: x,y=a['head'];txt(c,'★',540,y-110+6*math.sin(t*4),110,DEEP,ss(.9,1.2,u)*(1-ss(k-.3,k,u)),'DejaVu Sans')
    e=back(l+.45,l+.85,u)
    if u>l+.4:
        cloudt(c,192,690,300,170,min(1,e),(1,1,1),-.5);oven(c,130,692,.92*max(.05,e));txt(c,'off?',262,712,50,INKL,min(1,e),'Uns Sans')
    e=back(l+1.15,l+1.5,u)
    if u>l+1.1: cloudt(c,875,690,330,130,min(1,e),(1,1,1),.4);txt(c,'did I lock it?',875,706,48,INKL,min(1,e),'Uns Sans')
def court(c,u,t,at,d):   # a trial nobody came to
    floor(c,GY);k=at(1);l=at(2);go=ss(l+1.35,l+1.9,u);bd=ss(k+.1,k+.5,u)*(1-ss(l-.2,l+.1,u));rl=ss(l+2.0,l+2.5,u)
    hit=max(math.exp(-(u-q)*9) if u>q else 0 for q in(.35,.75,l+.5))
    c.save();c.rectangle(-300,0,1700,GY-430);c.clip();dy=560*go
    jx=800;J=dict(G(1));o=person(c,jx,GY-150+dy,620,J,t,look=-.8,smile=-.2,brow=-.7,shadow=0,hl=(-.16,.10-.10*(1-hit)*(.5+.5*math.sin(t*3))),bl=-1,hr=(.055,.33))
    x,y=o['head'];r=o['r']
    for q in(-1,1):
        for i in range(4): c.new_path();c.arc(x+q*(r+8),y-24+i*34,21,0,7);O(c,(1,1,1),5)
    for i in range(5): c.new_path();c.arc(x-56+i*28,y-r+4-10*(1-abs(i-2)/2),22,0,7);O(c,(1,1,1),5)
    gx,gy_=o['handl'];c.save();c.translate(gx,gy_);c.rotate(-.9+.9*hit);ln(c,[(0,0),(-66,0)],9);rr(c,-92,-34,44,68,8);O(c,ROSE,6);c.restore();c.restore()
    rr(c,600,GY-430,420,428,12);O(c,(1,1,1),8);rr(c,574,GY-456,472,40,12);O(c,PALE,8)
    [ln(c,[(q,GY-380),(q,GY-40)],5,SOFT) for q in(690,930)]
    if go<.3: heart(c,810,GY-220,60,ROSE,1)
    e=back(l+1.6,l+2.0,u)
    if u>l+1.55:
        c.save();c.translate(810,GY-230);c.scale(max(.03,e),max(.03,e));c.rotate(-.05+.02*math.sin(t*3));rr(c,-165,-78,330,156,12);O(c,ROSE,7);txt(c,'gone for',0,-10,54,INKL,1,'Uns Sans');txt(c,'lunch',0,48,58,INKL,1,'Uns Sans');c.restore()
    a=P_(c,265,620,A,t,look=.8,lookv=-.4*(1-rl),smile=mix(-.25,.4,rl),brow=.9*(1-rl),blush=.7,glowh=.7,drop=-.012*hit,tilt=.02*math.sin(t*20)*(1-rl),hl=(-.055,.33),hr=(.055,.33))
    rr(c,120,GY-280,290,34,10);O(c,(1,1,1),7);[ln(c,[(q,GY-246),(q,GY-4)],11) for q in(140,202,265,328,390)]
    if hit>.15: rays(c,gx-60,gy_+30,60,100,5,min(1,hit*1.4),DEEP,8,-3.3,-1.2)
    if bd>0:
        def B_():
            rr(c,60,532,600,216,16);O(c,(1,1,1),7);e1=ss(k+1.2,k+3.2,u);e2=ss(k+3.4,k+4.2,u);txt(c,'what you expect',92,582,38,INKL,1,'Uns Sans','l');rr(c,92,597,max(20,530*e1),38,10);O(c,ROSE,5);txt(c,'what they think',92,682,38,INKL,ss(k+3.2,k+3.5,u),'Uns Sans','l');(e2>0) and (rr(c,92,697,max(20,170*e2),38,10),O(c,PALE,5))
        group(c,bd,B_)
def bee(c,x,y,t,s=1):
    c.save();c.translate(x,y);c.rotate(.12*math.sin(t*6));c.scale(s,s)
    for q in(-1,1): c.save();c.translate(6+q*10,-26);c.rotate(q*.5+.3*math.sin(t*40));c.scale(14,30);c.new_path();c.arc(0,-.5,1,0,7);c.restore();O(c,(1,1,1),4)
    c.new_path();c.move_to(40,-6);c.line_to(60,0);c.line_to(40,6);c.close_path();c.set_source_rgb(*INKL);c.fill()
    c.save();c.scale(44,28);c.new_path();c.arc(0,0,1,0,7);c.restore();O(c,ROSE,6);ln(c,[(2,-24),(2,24)],9);ln(c,[(22,-20),(22,20)],9);c.new_path();c.arc(-22,-5,5,0,7);c.set_source_rgb(*INKL);c.fill();ln(c,curve((-32,8),(-18,8),4),4);c.restore()
def friendly(c,u,t,at,d):   # the same wave, seen kindly
    floor(c,GY);k=at(1);l=at(2);H_=640;p=ss(k+.3,k+.8,u);st=ss(1.0,1.2,u)*(1-ss(k-.1,k+.2,u));hp=ss(k+1.8,k+2.5,u)
    bx=mix(1250,830,ss(k+.1,k+.8,u));w=math.sin(u*16)*.05*(k+.1<u<k+.8)
    b=P_(c,bx,H_,B,t,look=-.85,smile=.62,blush=.4,glowh=.8,fl=-.042-w,fr=.042+w,hl=(-wv(t)[0],wv(t)[1]),bl=-1,hr=(.055,.33))
    ax=mix(540,290,ss(k-.1,k+.5,u));a=P_(c,ax,H_,A,t,look=mix(.3,.85,p),lookv=.5*(1-p),smile=mix(-.15,.66,p),brow=.8*(1-p),blush=mix(.4,.8,hp),glowh=1,drop=-.012*st*abs(math.sin(t*10)),hl=(-.055,.33),hr=mix((.055,.33),wv(t,1),ss(k+.9,k+1.3,u)),br=1)
    h=a['heart'];z=ss(0,1.1,u)
    if u<k+.9: q=ss(k-.1,k+.9,u);bee(c,mix(mix(980,h[0]-0+70,z),-120,q),mix(720,h[1]+4,z)-60*math.sin(z*3.14)*math.sin(u*9)-300*q,t,1.15)
    if st>.02: rays(c,h[0],h[1],60,92+6*math.sin(t*14),9,st,DEEP,7,-3.14,2.5)
    if u>k+.05 and u<k+1.5: txt(c,'◀◀ 2014',540,640,64,DEEP,ss(k,k+.2,u)*(1-ss(k+1.1,k+1.4,u))*(.6+.4*(int(t*4)%2)),'DejaVu Sans')
    if hp>0:
        thread(c,a['heart'],b['heart'],60,hp,t,n=hp)
        for i in range(5):
            z=(t*.45+i/5)%1;x=mix(a['hand'][0]+20,820,z);heart(c,x,a['hand'][1]-40-150*math.sin(z*3.14)+14*math.sin(t*3+i),26+8*(i%2),ROSE if i%2 else DEEP,hp*math.sin(z*3.14)*(1-ss(l+.6,l+.9,u)))
    e=back(l+.85,l+1.2,u);f=ss(l+2.25,l+2.5,u)
    if u>l+.8:
        c.save();c.translate(560,620);c.scale(max(.03,e)*max(.04,abs(1-2*f)),max(.03,e));c.rotate(-.03)
        if f<.5: rr(c,-250,-62,500,124,14);O(c,(1,1,1),7);txt(c,'embarrassing',0,20,64,INKL,1,'Uns Sans');q=ss(l+1.3,l+1.7,u);(q>0) and ln(c,[(-215,14),(-215+430*q,-8)],11,DEEP)
        else: rr(c,-250,-62,500,124,14);O(c,ROSE,7);txt(c,'quite lovely',0,20,66,INKL,1,'Uns Sans')
        c.restore()
def moth(c,x,y,t):
    f=.4+.6*abs(math.sin(t*16));[ (c.save(),c.translate(x,y),c.rotate(q*.35),c.scale(q*24*f,20),c.new_path(),c.arc(.9,-.2,1,0,7),c.restore(),O(c,(1,1,1),4)) for q in(-1,1)];ln(c,[(x,y-14),(x,y+16)],8)
def exactly(c,u,t,at,d):   # the archive is empty
    floor(c,GY);k=at(1);m=at(2);n_=at(3);q_=at(4);sl=ss(n_-.4,n_+.15,u)
    if sl<1:
        c.save();c.translate(-1150*sl,0);d1=ss(3.4,3.9,u);d2=ss(m+.1,m+.5,u);cx=800
        rr(c,cx-190,GY-560,380,558,14);O(c,(1,1,1),8)
        for i,(s,e) in enumerate((('everyone else, 2014',d1),('them, about you',d2),('you: ALL of it',0))):
            y=GY-540+i*180;ox=-26*e;oy=26*e
            if e>.02: rr(c,cx-168,y,336,158,8);c.set_source_rgb(*INKL);c.fill()
            rr(c,cx-168+ox,y+oy,336,158-oy*.5,8);O(c,ROSE if i==2 else (1,1,1),7);rr(c,cx-150+ox,y+30+oy,300,56,6);O(c,(1,1,1),4);txt(c,s,cx+ox,y+68+oy,32,INKL,1,'Uns Sans');ln(c,[(cx-34+ox,y+112+oy),(cx+34+ox,y+112+oy)],10)
        [ (c.save(),c.translate(cx+a,GY-560-0),c.rotate(r_),rr(c,-50,-46,100,60,4),O(c,(1,1,1),4),c.restore()) for a,r_ in()]
        rr(c,cx-40,GY-196,90,30,3) if 0 else None
        lk=1 if u>1.2 else -.4;br=brain(c,470,GY,104,t,look=lk,lookv=-.4 if u<m else .2,smile=mix(.5,-.1,ss(4.2,4.6,u)),mo=.8*(ss(k-.7,k-.5,u)*(1-ss(k+.2,k+.4,u))),hr=(104,-60) if 3.2<u<k else None,b=1-ss(4,4.4,u)*(1-ss(k,k+.3,u)))
        a=P_(c,205,620,A,t,look=.8,lookv=.0,smile=mix(.05,.5,ss(k+.1,k+.5,u)),brow=.7*(1-ss(k,k+.4,u)),tilt=.05,blush=.5,glowh=.7,hl=(-.055,.33),hr=(.055,.33))
        if d1>.1:
            z=u-3.8;(z>0) and moth(c,cx-120-60*math.sin(z*1.7)-20*z,GY-590-70*min(2,z)+18*math.sin(z*7),t)
        if d2>.5: z=u-m-.4;moth(c,cx-215-30*z,GY-340-90*z+18*math.sin(z*7),t+.4)
        if 1.4<u<3.5: txt(c,'hmm…',500,GY-330+5*math.sin(t*4),60,INKL,ss(1.4,1.7,u)*(1-ss(3.2,3.5,u)),'Uns Ital')
        if u>4.0: txt(c,'…',500,GY-300,120,INKL,ss(4.0,4.3,u)*(1-ss(k-.1,k+.1,u)),'Uns Sans')
        c.restore()
    if sl>0:
        c.save();c.translate(1150*(1-sl),0);wa=ss(n_+1.6,n_+1.95,u)*(1-ss(q_+.9,q_+1.3,u));fl=ss(q_+1.0,q_+1.35,u);z=ss(q_+2.0,q_+2.6,u)
        o,M=bedroom(c,t,look=.8,smile=mix(.05,.5,ss(n_+1.4,n_+1.8,u)),brow=.3,shut=z,hr=mix((.10,.20),(.20+.025*math.sin(t*9),-.06),wa))
        j=abs(math.sin(t*5))*(1-z);y=M-55;w=.09*math.sin(t*5)*(1-fl);brain(c,620,y,104,t,look=-.7,smile=mix(.6,.35,fl),lids=z,hr=(70,-150),hl=(-70,-150),b=1-z)
        c.save();c.translate(620,y-104*1.42-8*j-180);c.rotate(w);sx=max(.04,abs(1-2*fl));c.scale(sx,1);board(c,0,0,380,146,'2014' if fl<.5 else 'closed',118 if fl<.5 else 96,0,(1,1,1) if fl<.5 else ROSE);c.restore()
        # lamp on the night table goes out
        lo=1-ss(q_+1.7,q_+1.85,u);ln(c,[(957,GY-192),(957,GY-270)],10);c.new_path();c.move_to(897,GY-262);c.line_to(925,GY-350);c.line_to(989,GY-350);c.line_to(1017,GY-262);c.close_path();O(c,mix((1,1,1),ROSE,lo),7);rays(c,957,GY-300,78,106,7,lo,DEEP,6,-2.9,-.24);moon(c,960,700,44)
        for i in range(3): e=((t*.4+i/3)%1);txt(c,'z',330+50*e+14*math.sin(e*6),900-150*e,40+26*e,INKL,z*math.sin(e*3.14),'Uns Ital')
        c.restore()
for _n in 'h_brain cinema spot court friendly exactly'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
