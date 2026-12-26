# film 012: they saved you the last slice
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
def slice_(c,x,y,s=1,rot=0,bite=0):   # a slice of pizza, point to the left
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-105,0);c.line_to(70,-62);c.line_to(70,62);c.close_path();O(c,(1,1,1),6)
    rr(c,62,-72,34,144,17);O(c,PALE,6)
    for a,b,r in((30,-22,17),(34,26,16),(-22,2,15)): c.new_path();c.arc(a,b,r,0,7);O(c,ROSE,4)
    c.restore()
def side(c,x,y,s=1):   # the slice on a plate, seen from the side
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-105,-16,210,16,8);O(c,(1,1,1),6);c.new_path();c.move_to(-86,-20);c.line_to(76,-20);c.line_to(76,-74);c.curve_to(70,-92,40,-88,36,-70);c.close_path();O(c,ROSE,6);c.new_path();c.move_to(-86,-20);c.line_to(36,-70);c.line_to(76,-62);c.line_to(76,-44);c.close_path();O(c,(1,1,1),5);[ (c.new_path(),c.arc(a,b,9,0,7),O(c,DEEP,3)) for a,b in((-14,-42),(30,-52),(56,-50))];c.restore()
def dash(c,on=1): c.set_dash([14,12] if on else [])
def tabl(c,x0,x1,y,cl=(1,1,1)): rr(c,x0,y,x1-x0,24,8);O(c,cl,7);[ln(c,[(q,y+24),(q,GY-4)],14) for q in(x0+46,x1-46)]
def h_slice(c,u,t,at,d):   # one slice left, one very bad liar
    floor(c,GY);k=at(1);TY=1130;H_=640;p=ss(.05,1.15,u);gr=max(0,math.sin((u-1.35)*3.2))*(1.35<u<k+.2) ;px=mix(430,640,p);g=ss(1.0,1.4,u)
    bk_=ss(.95,1.35,u);sx=235;hx=(mix(px-112,330,bk_)-sx)/H_;hy=(mix(TY-12,GY-.37*H_,bk_)-(GY-.70*H_))/H_
    b=P_(c,sx,H_,B,t,look=.8,lookv=.45*(1-.7*g),smile=mix(.25,.42,g),brow=.6,blush=.7,glowh=1,tilt=.03,lean=.05*(1-bk_),hl=(-.055,.33),hr=(hx,hy) if bk_<.95 else (.055,.33),br=1)
    a=P_(c,880,H_,A,t,look=-.8,lookv=.4*(1-ss(k,k+.4,u)),smile=.62,mouth_o=.7*(1-ss(.5,.8,u)),blush=.5,glowh=.7,hl=(-.055,.33),hr=(.055,.33))
    tabl(c,370,790,TY);side(c,px,TY-2,1.12)
    if bk_<.9: fist(c,b['hand'])
    say(c,300,728,['I’m full.'],58,u,-.35,1-ss(k-.1,k+.15,u),-40)
    if 1.2<u<k+.3:   # the stomach disagrees
        x,y=b['heart'];y+=110;e=ss(1.2,1.4,u)*(1-ss(k,k+.3,u));j=5*math.sin(t*34)
        for q in(-1,1): bz(c,(x+q*34,y-26+j),(x+q*58,y-10),(x+q*20,y+10),(x+q*46,y+30-j),6,mix(PAPER,DEEP,e))
        [txt(c,'grrr',x+q,y+z+j,54,DEEP,e,'Uns Ital') for q,z in((-128,-10),(112,-52))]
    if u>k-.05:   # five of them; about half go unseen
        m=ss(k+2.6,k+3.2,u);cx,cy,R=540,680,116
        for i in range(5):
            e=back(k+.1+i*.13,k+.45+i*.13,u)
            if e<=.03: continue
            a0=-1.5708+i*1.2566+.05;a1=a0+1.1566;am=(a0+a1)/2;gone=i in(1,3);o=8+14*(m if gone else 0);c.save();c.translate(cx+math.cos(am)*o,cy+math.sin(am)*o);c.scale(e,e);c.new_path();c.move_to(0,0);c.arc(0,0,R,a0,a1);c.close_path()
            if gone and m>.4: c.set_source_rgb(*SOFT);dash(c);c.set_line_width(5);c.stroke();dash(c,0);txt(c,'?',math.cos(am)*72,math.sin(am)*72+18,54,SOFT,m,'Uns Sans')
            else:
                O(c,(1,1,1),6);[ (c.new_path(),c.arc(math.cos(am+w)*r,math.sin(am+w)*r,11,0,7),O(c,ROSE,4)) for r,w in((50,0),(86,.26),(86,-.26))]
            c.restore()
def bisc(c,x,y,R,part=0,rot=0):   # 0 whole, 1 the big part, 2 the small part; broken along a zigzag
    zz=[(38,-1),(20,-.62),(46,-.3),(22,.05),(48,.4),(24,.7),(40,1)]
    c.save();c.translate(x,y);c.rotate(rot);c.scale(R/100,R/100)
    if part==2: c.translate(-66,0)
    if part==1: c.translate(18,0)
    c.save()
    if part:
        c.new_path();[c.line_to(a,b*104) for a,b in zz];sd=-160 if part==1 else 160;c.line_to(sd,150);c.line_to(sd,-150);c.close_path();c.clip()
    c.new_path()
    for i in range(14): an=i*.4488;c.new_sub_path();c.arc(math.cos(an)*88,math.sin(an)*88,15,0,7)
    c.set_line_width(12);c.set_source_rgb(*INKL);c.stroke();c.new_path()
    for i in range(14): an=i*.4488;c.new_sub_path();c.arc(math.cos(an)*88,math.sin(an)*88,15,0,7)
    c.new_sub_path();c.arc(0,0,92,0,7);c.set_source_rgb(*ROSE);c.fill()
    for a,b in((-50,-30),(-10,-55),(-55,25),(-15,0),(-20,52),(24,-18) ,(64,-22),(66,24)): c.new_path();c.arc(a,b,6.5,0,7);c.set_source_rgb(*INKL);c.fill()
    c.restore()
    if part: ln(c,[(a,b*(92 if abs(b)==1 else 100)) for a,b in zz],6)
    c.restore()
def biscuit2(c,u,t,at,d):   # a very careful half
    floor(c,GY);k=at(1);l=at(2);H_=640;sn=ss(k+.42,k+.55,u);ho=ss(k+.6,k+1.1,u);gv=ss(l-.35,l+.35,u);TKB=math.sin((u-k-1.3)*3.4)*(ss(k+1.1,k+1.4,u)*(1-ss(l-.5,l-.2,u)))
    cp=ss(l+1.45,l+1.8,u)
    L_=mix((-.085,.175),(-.18,.06),ho);R_=mix(mix((.085,.175),(.18,.06),ho),(.055,.33),0)
    # the big one is in the hand on her side
    R_=mix(R_,(.30,.10),gv);L_=mix(L_,(-.10,.22),gv)
    a=P_(c,810,H_,A,t,look=-.8,lookv=.2,smile=mix(.3,.64,gv),blush=.5,glowh=.7,hl=mix((-.055,.33),(-.20,.13),ss(l-.1,l+.4,u)),bl=-1,hr=(.055,.33))
    b=P_(c,330,H_,B,t,look=mix(mix(.0,.95*TKB,min(1,ho)),.8,gv),lookv=.6*(1-gv),smile=mix(.05,.35,gv),brow=mix(.2,-.4*(1-gv),ho),blush=mix(.4,.8,gv),glowh=.95,hl=L_,bl=-1,hr=R_,br=1)
    lh,rh=b['handl'],b['hand'];sh=4*math.sin(t*40)*(k+.05<u<k+.42)
    if sn<.5: m=((lh[0]+rh[0])/2,(lh[1]+rh[1])/2-24);bisc(c,m[0]+sh,m[1],92,0)
    else:
        bisc(c,rh[0]+8,rh[1]-46,92,1,0);bisc(c,lh[0],lh[1]-40,92,2,0)
        e=ss(k+.42,k+.5,u)*(1-ss(k+.8,k+1,u));(e>0) and rays(c,330,b['sh'][1]+40,120,165,8,e,DEEP,8,-3.0,-.14)
    fist(c,lh);fist(c,rh)
    if k+1.2<u<l-.2:   # the long comparison
        for i in range(3): e=ss(k+1.5+i*.45,k+1.65+i*.45,u)*(1-ss(l-.5,l-.3,u));c.new_path();c.arc(295+i*36,690,10,0,7);c.set_source_rgba(*INKL,e);c.fill()
    say(c,345,720,['it’s even.'],56,u,l+.35,1-ss(l+1.3,l+1.45,u),0)
    if cp>0:
        def C_():
            rr(c,250,556,580,182,18);O(c,(1,1,1),7);bisc(c,385,647,72,1);bisc(c,700,647,72,2);[ln(c,[(510,630+q),(590,630+q)],11) for q in(0,34)];z=ss(l+2.0,l+2.3,u);(z>0) and ln(c,[(525,690),(525+50*z,690-86*z)],11,DEEP)
        c.save();e=back(l+1.45,l+1.8,u);c.translate(540,628);c.scale(max(.03,e),max(.03,e));c.scale(.9,.9);c.translate(-540,-647);C_();c.restore()
def clockf(c,x,y,r,h,m):
    c.new_path();c.arc(x,y,r,0,7);O(c,(1,1,1),8)
    for i in range(12): z=i*.5236;ln(c,[(x+math.cos(z)*r*.82,y+math.sin(z)*r*.82),(x+math.cos(z)*r*.92,y+math.sin(z)*r*.92)],5)
    z=-1.5708+m/60*6.2832;ln(c,[(x,y),(x+math.cos(z)*r*.72,y+math.sin(z)*r*.72)],8,DEEP);z=-1.5708+(h+m/60)/12*6.2832;ln(c,[(x,y),(x+math.cos(z)*r*.46,y+math.sin(z)*r*.46)],10)
def cal(c,x,y,name,e=1,mark=1):
    rr(c,x-230,y-220,460,440,14);O(c,(1,1,1),8);rr(c,x-230,y-220,460,100,14);O(c,ROSE,8);txt(c,name,x,y-150,64,INKL,1,'Uns Sans');[ln(c,[(x+q,y-246),(x+q,y-202)],12) for q in(-130,130)]
    for r in range(4):
        for q in range(6): rr(c,x-200+q*69,y-98+r*76,54,58,6);O(c,PALE if (r*6+q)%5==4 else (1,1,1),4)
    if mark>0: c.new_path();c.save();c.translate(x-200+3*69+27,y-98+76+29);c.scale(56,50);c.arc(0,0,1,-1.2,-1.2+6.6*mark);c.restore();c.set_line_width(10);c.set_line_cap(1);c.set_source_rgb(*DEEP);c.stroke()
def tenoclock(c,u,t,at,d):   # two minutes to ten
    floor(c,GY);k=at(1);l=at(2);s1=ss(k-.35,k+.15,u);s2=ss(l-.35,l+.15,u);H_=630
    if s1<1:
        c.save();c.translate(-1150*s1,0);mk=ss(.7,1.5,u);cal(c,720,830,'JUNE',1,mk);an=-1.2+6.6*mk;px,py=720-200+207+27+56*math.cos(an),830-98+105+50*math.sin(an)
        b=P_(c,395,H_,B,t,look=.8,lookv=-.1,smile=.4,blush=.5,glowh=.9,lean=.08,hl=(-.055,.33),hr=((px-90-(395+.08*.295*H_))/H_,(py+50-(GY-.70*H_))/H_),br=1);x,y=b['hand'];ln(c,[(x,y),(px,py)],12,DEEP);fist(c,(x,y));c.restore()
    if s1>0 and s2<1:
        c.save();c.translate(1150*(1-s1)-1150*s2,0);lt=ss(k+2.35,k+2.6,u);rd=ss(k+2.8,k+3.2,u)
        rr(c,690,GY-640,300,638,8);O(c,(1,1,1),8);c.new_path();c.arc(725,GY-300,13,0,7);O(c,INKL,2);rr(c,745,GY-540,190,86,8);O(c,PALE,5);txt(c,'10:00',840,GY-480,54,INKL,1,'Uns Sans')
        clockf(c,520,665,96,9,mix(56,58,ss(k+.6,k+1.4,u)))
        [ln(c,[(q,GY-150),(q,GY-4)],13) for q in(165,300)];rr(c,130,GY-168,210,26,10);O(c,PALE,6);rr(c,128,GY-400,24,250,10);O(c,PALE,6)
        a=P_(c,235,H_,A,t,sit=1,look=mix(.5,.3,lt),lookv=.6*lt,smile=mix(-.2,.6,rd),brow=.9*(1-rd),blush=.5,glowh=mix(.5,1,rd),drop=.004*math.sin(t*30)*(1-rd),hl=(.05,.21),hr=(.15,.14),bl=1,br=1)
        x,y=a['hand'];sp(c,x+8,y-38,.12,lt,1.05);fist(c,(x,y));(lt>0) and rays(c,x+8,y-38,72,104+6*math.sin(t*12),8,lt*(1-rd*.0),DEEP,7,-2.7,.6)
        if u>k+2.5:
            e=back(k+2.5,k+2.85,u);c.save();c.translate(500,905);c.scale(max(.03,e),max(.03,e));rr(c,-150,-70,340,140,34);O(c,ROSE,7);txt(c,'you’ve got this.',20,-12,42,INKL,1,'Uns Sans');txt(c,'(breathe)',20,40,42,INKL,1,'Uns Sans');c.restore()
        c.restore()
    if s2>0:
        c.save();c.translate(1150*(1-s2),0);m=ss(l+.95,l+1.2,u);cal(c,730,830,'MARCH' if m>.5 else 'JUNE',1,0 if m>.5 else 1)
        if m>.5: c.save();c.translate(730,890);c.rotate(-.05);z=back(l+1.05,l+1.4,u);c.scale(max(.03,z),max(.03,z));rr(c,-185,-84,370,168,6);O(c,ROSE,6);txt(c,'“I might apply',0,-14,46,INKL,1,'Uns Ital');txt(c,'for that job…”',0,42,46,INKL,1,'Uns Ital');c.restore()
        P_(c,240,H_,B,t,look=.8,lookv=-.1,smile=.5,blush=.7,glowh=1,hl=(-.055,.33),hr=mix((.055,.33),(.24,.02),ss(l+.4,l+.8,u)),br=1);c.restore()
def fork(c,x,y,rot=0): c.save();c.translate(x,y);c.rotate(rot);ln(c,[(0,0),(0,-70)],8);ln(c,[(-13,-104),(-13,-76),(13,-76),(13,-104)],6);ln(c,[(0,-104),(0,-70)],6);c.restore()
def emptychair(c,u,t,at,d):   # the seat with nobody in it
    floor(c,GY);k=at(1);l=at(2);TY=1130;cx=640;dn=ss(k+1.9,k+2.15,u);hit=math.exp(-(u-k-2.15)*8) if u>k+2.15 else 0;st=ss(k+2.2,k+2.4,u);w=ss(l+.3,l+.8,u)
    [ln(c,[(cx+q,TY+20),(cx+q*1.1,GY-4)],14) for q in(-66,66)];rr(c,cx-90,GY-520,180,TY-GY+530,22);O(c,mix((1,1,1),ROSE,w),7);[ln(c,[(cx+q,GY-480),(cx+q,TY-2)],6) for q in(-40,0,40)]
    c.save();c.rectangle(-300,0,1700,TY+20);c.clip()
    y0=GY-470;p=.5+.5*math.sin(t*3);dash(c);c.new_path();c.arc(cx,y0-90,76,0,7);c.set_line_width(6);c.set_source_rgb(*DEEP);c.stroke();dash(c,0);txt(c,'you',cx,y0-76,54,DEEP,1,'Uns Sans');heart(c,cx,y0+70,34*(1+.12*p+.3*w),DEEP)
    ga=ss(k+.1,k+.4,u);lk=.75
    P_(c,130,560,F,t,look=mix(mix(.4,.8,ga),.8,st),smile=mix(.45,.0,st),mouth_o=.5*st*(1-w),brow=.8*st,blush=.4,hl=(-.055,.33),hr=(.055,.33))
    P_(c,360,590,G(1),t,look=mix(.0,.8,st),smile=mix(.5,-.15,st),brow=.7*st,blush=.0,drop=.006*abs(math.sin(t*9))*ga*(1-st),hl=(-.055,.33),hr=mix((.055,.33),(.15,.05),ga*(1-st)),br=1)
    b=P_(c,890,620,B,t,look=mix(-.6,-.85,st),smile=mix(mix(.3,-.1,st),.45,w),brow=mix(-.0,-.6,st*(1-w)),blush=.5,glowh=1,hl=mix((-.13,.12),(-.11,.262),dn),bl=-1,hr=(.055,.33));c.restore()
    tabl(c,50,1030,TY)
    for x in(170,370,900): c.save();c.translate(x,TY-8);c.scale(1,.22);c.new_path();c.arc(0,0,76,0,7);c.restore();O(c,(1,1,1),5);c.save();c.translate(x,TY-24);c.scale(1,.5);c.new_path();c.arc(0,0,38,3.14,6.29);c.close_path();c.restore();O(c,ROSE,4)
    x,y=b['handl']
    if dn<1: fork(c,x,y+6,-.2+1.77*dn*0);fist(c,(x,y))
    else: fork(c,x-6,TY-10,-1.45);fist(c,(x,y))
    if hit>.05: rays(c,x-20,TY-20,60,110,7,min(1,hit*1.5),DEEP,8,-2.9,-.24);txt(c,'clink',x-40,TY-140,52,INKL,min(1,hit*2),'Uns Ital')
    say(c,370,690,['you know what','they’re like…'],46,u,k+.4,1-ss(k+2.2,k+2.4,u),0)
    say(c,800,665,['actually, I like that.'],48,u,l+.1,1,70,ROSE)
def keyi(c,x,y,s=1): c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.arc(-26,0,22,0,7);O(c,ROSE,7);c.new_path();c.arc(-26,0,7,0,7);O(c,(1,1,1),4);ln(c,[(-3,0),(52,0),(52,18)],8);ln(c,[(34,0),(34,14)],8);c.restore()
def bowl(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);[ln(c,[(i*30+7*math.sin(j*.9+t*3+i),-66-j*12) for j in range(6)],5,SOFT) for i in(-1,0,1)]
    c.new_path();c.move_to(-86,-52);c.curve_to(-80,16,80,16,86,-52);c.close_path();O(c,ROSE,7);rr(c,-96,-62,192,18,9);O(c,(1,1,1),6);c.restore()
def manual(c,u,t,at,d):   # self-taught
    floor(c,GY);k=at(1);l=at(2);H_=640;sl=ss(l-.4,l+.1,u)
    if sl<1:
        c.save();c.translate(-1150*sl,0);bx,by=665,860;op=ss(k-.45,k+.05,u)
        ln(c,[(bx,by+200),(bx,GY-6)],18);ln(c,[(bx-110,GY-6),(bx+110,GY-6)],18)
        P_(c,205,H_,B,t,look=.8,lookv=.05+.1*math.sin(t*2),smile=.35,brow=-.3,blush=.5,glowh=.9,hl=(-.055,.33),hr=mix((.17,.02),(.055,.33),op),br=1)
        x0=bx-190 if op<.5 else bx
        if op<.55: w=360*(1-op*.9);rr(c,bx-180,by-230,w,430,12);O(c,ROSE,8);(op<.1) and (txt(c,'YOU',bx,by-70,110,INKL,1,'Uns Sans'),txt(c,'the manual',bx,by+0,52,INKL,1,'Uns Ital'),heart(c,bx,by+100,46,DEEP))
        else:
            for q in(-1,1): c.new_path();c.move_to(bx,by-190);c.curve_to(bx+q*90,by-240,bx+q*220,by-240,bx+q*340,by-205);c.line_to(bx+q*340,by+195);c.curve_to(bx+q*220,by+160,bx+q*90,by+160,bx,by+205);c.close_path();O(c,(1,1,1),8)
            e=back(k+.1,k+.4,u)
            if e>.03: c.save();c.translate(bx-165,by-70);c.scale(e,e);c.new_path();c.arc(0,0,62,0,7);O(c,ROSE,6);[ln(c,[(0,-58),(a,-84)],8) for a in(-24,0,24)];q=ss(k+.4,k+.65,u);(q>0) and ln(c,[(-78,70),(-78+156*q,70-150*q)],12,DEEP);c.restore();txt(c,'tomato',bx-165,by+70,46,INKL,min(1,e),'Uns Sans');txt(c,'NO',bx-165,by+125,50,DEEP,min(1,e),'Uns Sans')
            e=back(k+1.0,k+1.3,u)
            if e>.03: c.save();c.translate(bx+165,by-140);c.scale(e,e);rr(c,-66,-48,132,96,26);O(c,PALE,6);c.new_path();c.arc(26,-10,17,0,7);O(c,ROSE,4);c.restore();txt(c,'window seat',bx+170,by-52,42,INKL,min(1,e),'Uns Sans')
            e=back(k+2.0,k+2.3,u)
            if e>.03: c.save();c.translate(bx+165,by+62);c.scale(e,e);cup(c,-6,40,74,ROSE,1,t);c.restore();txt(c,'first. always.',bx+170,by+146,42,DEEP,min(1,e),'Uns Sans')
        c.restore()
    if sl>0:
        c.save();c.translate(1150*(1-sl),0);g=ss(l+1.35,l+1.9,u);pt=math.sin(t*14)*.02*(1-g)
        a=P_(c,830,H_,A,t,look=-.8,smile=mix(.2,.64,g),blush=.5,glowh=.8,hl=(-.055,.33),hr=(.055,.33))
        b=P_(c,mix(270,330,g),H_,B,t,look=mix(-.3,.8,g),lookv=.5*(1-g),smile=mix(-.1,.5,g),brow=.8*(1-g),blush=.6,glowh=.95,hl=mix((-.09,.24+pt),(.14,.13),g),bl=mix(-1,1,g),hr=mix((.09,.24-pt),(.22,.12),g),br=mix(-1,1,g))
        e=back(l+.15,l+.5,u)*(1-ss(l+1.2,l+1.4,u)) if u>l+.15 else 0
        if e>.03: cloudt(c,330,690,300,130,min(1,e),(1,1,1),-.5);keyi(c,300,690,1.1*e);txt(c,'?',410,712,66,INKL,min(1,e))
        if g>.1: x,y=b['hand'];z=back(l+1.35,l+1.8,u);bowl(c,x+10,y-4,1.0*max(.05,z),t);fist(c,b['hand']);fist(c,b['handl'])
        say(c,650,720,['extra lemon, right?'],50,u,l+1.7,1,-190);c.restore()
def brush(c,x,y,col,rot=0): c.save();c.translate(x,y);c.rotate(rot);rr(c,-7,-120,14,120,6);O(c,col,5);rr(c,-24,-122,20,40,4);O(c,(1,1,1),4);c.restore()
def drawer(c,u,t,at,d):   # room, in the literal sense
    floor(c,GY);k=at(1);l=at(2);X0,X1=590,1010;op=ss(k+1.9,k+2.3,u);so=back(k+.1,k+.45,u);sh=ss(k+.95,k+1.4,u);H_=640;put=ss(l+1.0,l+1.7,u)
    # shelf
    rr(c,570,820,460,22,8);O(c,(1,1,1),6)
    brush(c,632,790,(1,1,1),-.12);
    if so>.03: brush(c,664,790-120*(1-min(1,so)),ROSE,.14)
    c.new_path();c.move_to(604,740);c.line_to(692,740);c.line_to(682,818);c.line_to(614,818);c.close_path();O(c,(1,1,1),6)
    for i,(w,h) in enumerate(((44,150),(50,120),(40,140))): x=mix(740+i*92,872+i*52,sh);rr(c,x,818-h,w,h,6);O(c,(PALE,(1,1,1),PALE)[i],5)
    if sh>.5: dash(c);rr(c,722,690,132,126,10);c.set_line_width(5);c.set_source_rgba(*DEEP,sh);c.stroke();dash(c,0);heart(c,788,756,30*(1+.08*math.sin(t*5)),DEEP)
    # chest of drawers
    rr(c,X0,GY-420,X1-X0,418,12);O(c,(1,1,1),8)
    for i in range(3):
        y=GY-404+i*132;o=op if i==0 else 0
        if o>.02: rr(c,X0+18,y,X1-X0-36,60,6);c.set_source_rgb(*INKL);c.fill();rr(c,X0+18,y+38*o,X1-X0-36,116-20*o,8);O(c,ROSE,7)
        else: rr(c,X0+18,y,X1-X0-36,116,8);O(c,(1,1,1),6)
        ln(c,[(765,y+62+22*o),(835,y+62+22*o)],11)
    # what was in it goes flying into his arms
    ar=ss(k+1.9,k+2.3,u)*(1-0);ax=ss(l-.1,l+.6,u)
    bx=mix(330,430,ax);b=P_(c,bx,H_,B,t,look=mix(.8,mix(.5,-.8,ss(l+.2,l+.6,u)),ax),lookv=.2*(1-ax),smile=mix(.3,.5,ax),brow=.6*ax,blush=mix(.4,1,ax),glowh=1,hl=mix((-.055,.33),(.05,.21),ar),hr=mix((.055,.33),(.10,.20),ar),bl=1,br=1)
    if ar>.05:
        px,py=bx+56,b['hand'][1]-6
        for i in range(4):
            e=ss(k+2.0+i*.12,k+2.45+i*.12,u);x=mix(800,px,e);y=mix(GY-380,py-i*30,e)-170*math.sin(e*3.14)
            if e>0: rr(c,x-66+(i%2)*8,y-28,132,30,11);O(c,((1,1,1),PALE)[i%2],5)
        fist(c,b['hand']);fist(c,b['handl'])
    if ax>0:
        w=math.sin(u*16)*.05*(ax<1);a=P_(c,mix(-140,165,ax),H_,A,t,look=.8,smile=.62,blush=.6,glowh=.8,fl=-.042-w,fr=.042+w,hl=(-.055,.33),hr=(.055,.33))
        e=back(l+.45,l+.8,u);say(c,400,690,['it was just…','like that.'],46,u,l+.45,1,30)
        thread(c,a['heart'],b['heart'],50,ss(l+1.3,l+1.9,u),t,n=ss(l+1.3,l+1.9,u))
def wing(c,x,y,s,t,a=1):   # a small kindness, trying to leave unnoticed
    for q in(-1,1): c.save();c.translate(x+q*s*.5,y-s*.1);c.rotate(q*(.4+.35*math.sin(t*22)));c.scale(q*s*.95,s*.42);c.new_path();c.arc(.55,0,.6,0,7);c.restore();O(c,(1,1,1),4)
    heart(c,x,y,s,DEEP,a)
def sawthat(c,u,t,at,d):   # catch one
    floor(c,GY);k=at(1);l=at(2);m=at(3);n_=at(4);H_=640;go=ss(1.9,2.9,u);cl=ss(l-.35,l+.05,u);fu=ss(l+1.2,l+1.5,u)*(1-ss(m-.3,m,u));ct=ss(m+1.0,m+1.35,u);gt=ss(n_-.3,n_+.2,u);sw=ss(m+.75,m+1.25,u)
    if cl<1:
        def cards():
            for i in range(8):
                x=210+(i%4)*220;y=572+(i//4)*118;e=.88*back(.15+i*.07,.5+i*.07,u);miss=i in(1,3,4,6);g=go if miss else 0
                if e<.03: continue
                c.save();c.translate(x,y);c.scale(e,e);rr(c,-88,-56,176,112,12)
                if g>.5: c.set_source_rgb(*SOFT);dash(c);c.set_line_width(5);c.stroke();dash(c,0);txt(c,'missed',0,14,42,SOFT,ss(.5,1,g),'Uns Ital')
                else:
                    O(c,(1,1,1),6)
                    [lambda:side(c,0,36,.62),lambda:brush(c,0,52,ROSE,.2),lambda:cup(c,-6,38,70,ROSE,0,t),lambda:keyi(c,-10,0,1),lambda:bowl(c,0,38,.62,t),lambda:clockf(c,0,0,42,9,58),lambda:bisc(c,0,0,40,1),lambda:heart(c,0,4,40,DEEP)][i]()
                c.restore()
        group(c,1-cl,cards)
    ph=ss(k,k+.4,u)*(1-ss(l-.3,l,u))
    # her net
    base=P_(c,235,H_,A,t,look=mix(.75,.3,ph),lookv=mix(-.5*(1-cl),.6,ph),smile=mix(mix(.05,.4,cl),.64,ct),brow=.6*(1-cl),blush=.5,glowh=mix(.6,1,ct),hl=(-.055,.33),hr=mix(mix((.055,.33),(.15,.13),ph),mix((.12,.02),(.19,.10),sw),ss(m-.3,m+.2,u)*(1-gt)) if gt<1 else (.18,.12),br=1)
    x,y=base['hand']
    if ph>.3: sp(c,x+6,y-34,.12,ph,.95);fist(c,(x,y))
    b=P_(c,850,H_,B,t,look=-.75,lookv=-.2*(1-cl),smile=mix(mix(.0,.5,fu),.55,ct),lids=.0,brow=.6*(1-cl),blush=mix(.4,1,ct),glowh=mix(.7,1,ct),hl=mix((-.055,.33),(-.10,.22),fu),bl=-1,hr=(.055,.33))
    if u>l-.1 and u<m+.1:
        say(c,760,720,['no, really. I’m full.'],50,u,l+1.25,1-ss(m-.3,m-.05,u),70)
        e=ss(l+.1,l+.5,u)*(1-ss(m-.3,m,u));group(c,e,lambda:(tabl(c,420,700,1180),side(c,560,1178,1.0)))
    nv=ss(m-.2,m+.15,u)*(1-ss(n_-.35,n_-.1,u))
    if nv>0:
        def net():
            an=mix(-1.75,-.62,sw);L_=265;ex,ey=x+math.cos(an)*L_,y+math.sin(an)*L_;ln(c,[(x-math.cos(an)*50,y-math.sin(an)*50),(ex,ey)],11)
            hx,hy=x+math.cos(an)*(L_+62),y+math.sin(an)*(L_+62);z=(t*2.2);fx,fy=mix(760,hx,ct),mix(700+30*math.sin(z*2),hy+10,ct);fx=mix(fx+150*(1-ss(m-.2,m+.8,u)),fx,ct)
            wing(c,fx,fy,40,t);c.new_path();c.arc(hx,hy,66,0,7);c.set_line_width(9);c.set_source_rgb(*INKL);c.stroke()
            c.save();c.new_path();c.arc(hx,hy,62,0,7);c.clip();[ (ln(c,[(hx-70+i*24,hy-70),(hx-70+i*24,hy+70)],3,SOFT),ln(c,[(hx-70,hy-70+i*24),(hx+70,hy-70+i*24)],3,SOFT)) for i in range(7)];c.restore()
            (ct>.5) and rays(c,hx,hy,84,114+6*math.sin(t*12),9,ss(.5,1,ct),DEEP,7,-2.8,-.0)
        group(c,nv,net);fist(c,(x,y))
    say(c,330,680,['I saw that.'],56,u,m+1.75,1-ss(n_-.35,n_-.1,u),-60,ROSE)
    if gt>0:
        bisc(c,x+10,y-60,92*max(.05,back(n_-.2,n_+.2,u)),1);fist(c,(x,y));say(c,345,690,['thank you.'],58,u,n_+.75,1,-60,ROSE);thread(c,base['heart'],b['heart'],80,ss(n_,n_+.7,u),t,n=ss(n_,n_+.8,u))
for _n in 'h_slice biscuit2 tenoclock emptychair manual drawer sawthat'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
