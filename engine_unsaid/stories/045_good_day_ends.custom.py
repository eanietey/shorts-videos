# film 045: why a good day can feel sad when it ends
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
def hat(c,o,rot=0,dx=0,dy=0):   # a paper hat from the table
    x,y=o['head'];r=o['r'];c.save();c.translate(x+dx,y-r*.66+dy);c.rotate(rot);w=r*.98;c.new_path();c.move_to(-w,0);c.line_to(-w*1.06,-r*.78)
    for i in range(4): c.line_to(-w+(i+.5)*w/2,-r*.36);c.line_to(-w+(i+1)*w/2*(1 if i<3 else 1.03),-r*(.98 if i<3 else .78))
    c.line_to(w,0);c.curve_to(w*.5,r*.14,-w*.5,r*.14,-w,0);c.close_path();O(c,ROSE,5.5);c.restore()
def bunting(c,y,sag,t,e=1):
    p=curve((-20,y),(1100,y),sag,24);ln(c,p,5)
    for i in range(1,24,2):
        a,b=p[i];z=.12*math.sin(t*2+i);c.save();c.translate(a,b);c.rotate(z);c.new_path();c.move_to(-26,0);c.line_to(26,0);c.line_to(0,56);c.close_path();O(c,ROSE if i%4==1 else (1,1,1),5);c.restore()
def car(c,x,t,ppl,wave=1,roll=0,wind=1):   # side view, facing right; ppl = who sits at the back and at the front
    y=GY+3*math.sin(t*9)*(roll>0);c.save();c.translate(x,y)
    c.new_path();c.move_to(-250,-170);c.curve_to(-235,-330,-190,-372,-110,-372);c.line_to(90,-372);c.curve_to(160,-372,205,-300,245,-190);c.close_path();O(c,ROSE,7)
    W_=[[(-205,-190),(-178,-322),(-150,-344),(-22,-344),(-22,-190)],[(8,-190),(8,-344),(88,-344),(130,-320),(186,-190)]]
    for i,q in enumerate(W_):
        c.new_path();[c.line_to(*p) for p in q];c.close_path();O(c,(1,1,1),6);c.save();c.new_path();[c.line_to(*p) for p in q];c.close_path();c.clip()
        if ppl[i]: person(c,(-100,80)[i],158,480,ppl[i],t+i,look=-.75,smile=.62,blush=.5,shadow=0)
        c.restore();c.new_path();[c.line_to(*p) for p in q];c.close_path();c.set_line_width(6);c.set_source_rgb(*INKL);c.stroke()
    rr(c,-300,-198,610,140,46);O(c,ROSE,7);ln(c,[(-6,-190),(-6,-70)],4);ln(c,[(30,-150),(62,-150)],6);rr(c,282,-160,30,40,10);O(c,(1,1,1),5);rr(c,-306,-160,24,40,8);O(c,(1,1,1),5)
    for q in(-180,180):
        c.new_path();c.arc(q,-52,54,0,7);c.set_source_rgb(*INKL);c.fill();c.new_path();c.arc(q,-52,24,0,7);O(c,(1,1,1),3);[ln(c,[(q,-52),(q+22*math.cos(z+roll),-52+22*math.sin(z+roll))],4) for z in(0,2.09,4.19)]
    if wave:
        for i,(a,b,p,q) in enumerate(((-196,-240,-46,-40),(60,-346,30,-44))):
            if ppl[i]: s=math.sin(t*9+i)*18;ln(c,[(a,b),(a+p,b+q),(a+p*1.1+s,b+q-62)],12);fist(c,(a+p*1.1+s,b+q-64))
    c.restore()
def wavehand(c,o,t): 
    x,y=o['hand'];fist(c,(x,y));s=6*math.sin(t*9);ln(c,[(x+28+s,y-28),(x+40+s,y-4)],6,DEEP);ln(c,[(x-28+s,y-28),(x-40+s,y-4)],6,DEEP)
def minidoor(c,x,n,e,sh=0,t=0):
    if e<=.02: return
    j=.05*math.sin(t*30)*sh;c.save();c.translate(x,GY);c.scale(e,e);c.rotate(j);rr(c,-58,-236,116,236,10);O(c,ROSE if n==4 else (1,1,1),7);c.new_path();c.arc(36,-104,8,0,7);c.set_source_rgb(*INKL);c.fill();txt(c,str(n),0,-140,72,INKL,1);c.restore()
def h_wave(c,u,t,at,d):   # everybody drives off; the smile stays a second too long
    floor(c,GY);k=at(1);go=max(0,u-.5);X=742+go*go*62;dr=ss(1.5,2.4,u);H_=650
    rl=go*go*62/54;group(c,ss(k-.05,k+.3,u),lambda:bunting(c,552,36+36*ss(k,k+1,u),t))
    if X<1500:
        car(c,X,t,(F,B),1,rl)
        if u>.6: [ln(c,[(X-330-20*i-14*math.sin(t*20+i),GY-60-34*i),(X-380-20*i-40*min(1,go),GY-60-34*i)],6,SOFT) for i in range(3)]
    wv=1-ss(1.7,2.6,u);bk=ss(k+2.2,k+2.8,u);kn=ss(k+3.7,k+3.85,u)
    a=P_(c,215,H_,A,t,look=.8,lookv=.5*dr*(1-bk),smile=mix(.64,mix(-.2,.12,bk),dr),brow=.8*dr*(1-.5*bk),blush=.5,glowh=.8,hl=(-.055,.33),hr=mix((.055,.33),(.215+.03*math.sin(t*9),-.11),wv),br=1,tilt=.06*dr*(1-bk),lids=.62*dr*(1-bk))
    hat(c,a,.04+.20*dr*(1-.0),4*dr,6*dr)
    if wv>.5: wavehand(c,a,t)
    if u<k: thread(c,a['heart'],(min(1150,X-228),GY-225),70*(1-.7*ss(0,2.4,u)),1-ss(k-.5,k-.1,u),t)
    if u>k+2.1:
        for i in range(4): minidoor(c,475+i*152,i+1,back(k+2.15+i*.2,k+2.5+i*.2,u),kn if i==3 else 0,t)
        if kn: rays(c,931,GY-130,150,186+8*math.sin(t*14),6,kn,DEEP,8,-2.15,-.99)
def clock(c,x,y,r,m,t):
    c.new_path();c.arc(x,y,r,0,7);O(c,(1,1,1),8)
    if m>0: c.new_path();c.move_to(x,y);c.arc(x,y,r*.80,-1.5708,-1.5708+m/60*6.2832);c.close_path();c.set_source_rgb(*ROSE);c.fill()
    for i in range(12): z=i*.5236;ln(c,[(x+math.cos(z)*r*.84,y+math.sin(z)*r*.84),(x+math.cos(z)*r*.93,y+math.sin(z)*r*.93)],5)
    z=-1.5708+m/60*6.2832;ln(c,[(x,y),(x+math.cos(z)*r*.74,y+math.sin(z)*r*.74)],8);z=-1.9+m/720*6.2832;ln(c,[(x,y),(x+math.cos(z)*r*.46,y+math.sin(z)*r*.46)],10);c.new_path();c.arc(x,y,9,0,7);c.set_source_rgb(*INKL);c.fill()
def coat(c,x,y,col):
    ln(c,[(x,y-16),(x,y+8)],9);c.new_path();c.move_to(x-16,y);c.line_to(x-58,y+34);c.line_to(x-66,y+150);c.line_to(x-42,y+152);c.line_to(x-46,y+214);c.line_to(x+46,y+214);c.line_to(x+42,y+152);c.line_to(x+66,y+150);c.line_to(x+58,y+34);c.line_to(x+16,y);c.close_path();O(c,col,6);ln(c,[(x,y+4),(x,y+210)],4)
def fortymin(c,u,t,at,d):   # one goodbye, three places
    floor(c,GY);k=at(1);l=at(2);k2=k+1.3;k3=k+2.6;p1=ss(k2-.45,k2+.05,u);p2=ss(k3-.5,k3+.05,u);cam=1080*(p1+p2);H_=600
    c.save();c.translate(-cam,0)
    # hall
    rr(c,90,800,440,24,10);O(c,(1,1,1),6);coat(c,170,824,PALE);coat(c,310,824,(1,1,1));coat(c,450,824,ROSE)
    # step and front door
    if cam>5: rr(c,1130,720,300,GY-720,10);O(c,ROSE,8);c.new_path();c.arc(1395,1070,12,0,7);c.set_source_rgb(*INKL);c.fill();rr(c,1185,770,190,150,8);O(c,(1,1,1),6);rr(c,1090,GY-40,560,40,6);O(c,PALE,6)
    stp=40*0
    w=math.sin(u*16)*.07*((0<p1<1) or (0<p2<1));up=40*p1*(1-p2)
    if cam>1100: car(c,2160+735,t,(None,B),0,0)
    X=cam+mix(250,300,p1)-60*p2;arm=abs(math.sin(t*6))
    c.save();c.translate(0,-up);a=P_(c,X,H_,A,t,look=.8,smile=.52,blush=.4,glowh=.7,fl=-.042-w,fr=.042+w,hl=(-.055,.33),hr=(.16,-.06+.03*math.sin(t*9)) if p2>.9 else (.13,.12+.05*arm),br=1);hat(c,a,.05);c.restore()
    if p2<.95:
        c.push_group();c.save();up2=40*p1*(1-ss(0,.5,p2))*(1 if cam+790<1650 or 1 else 0);bx=cam+mix(760,480,0)-0
        bx=cam+mix(770,500,p1*(1-p2));c.translate(0,-up2);b=P_(c,bx,H_,B,t+1,look=-.8,smile=.52,blush=.4,glowh=.7,fl=-.042-w,fr=.042+w,hl=(-.13,.10+.05*arm),bl=-1,hr=(.055,.33));c.restore();c.pop_group_to_source();c.paint_with_alpha(1-ss(.55,.95,p2))
    c.restore()
    say(c,660,770,['right, we','should go!'],48,u,.5,1-ss(k-.35,k-.1,u),40)
    say(c,700,745,['okay, bye!'],52,u,k+.15,1-ss(k2-.55,k2-.35,u),40)
    say(c,655,765,['bye bye!'],56,u,k2+.15,1-ss(k3-.6,k3-.4,u),-60)
    say(c,790,930,['BYE!'],64,u,k3+.1,1-ss(l-.1,l+.1,u),30,ROSE)
    say(c,770,930,['oh! one more thing…'],50,u,l+.25,1,40,ROSE)
    clock(c,235 if 0 else 330,650,92,40*ss(.6,l+.2,u),t) if 0 else None
    c.save();c.translate(925,640);z=1+.12*ss(l+.3,l+.6,u);c.scale(z,z);clock(c,0,0,88,40*ss(.6,l+.3,u),t);c.restore()
    if u>l+.4: rays(c,925,640,116,142+6*math.sin(t*10),12,ss(l+.4,l+.7,u),DEEP,7,-3.14,2.62)
def cutfridge(c,x,t,on):
    j=2.5*math.sin(t*50)*on;c.save();c.translate(x+j,0);rr(c,-125,GY-560,250,548,24);O(c,(1,1,1),8);ln(c,[(-125,GY-370),(125,GY-370)],7);ln(c,[(-92,GY-470),(-92,GY-400)],12);ln(c,[(-92,GY-335),(-92,GY-210)],12);[ln(c,[(q,GY-12),(q,GY-2)],14) for q in(-90,90)]
    rr(c,-10,GY-520,80,64,6);O(c,ROSE,4);heart(c,30,GY-480,22,(1,1,1));rr(c,0,GY-330,96,120,4);O(c,PALE,4);[ln(c,[(14,GY-300+i*26),(80-i*12,GY-300+i*26)],4,SOFT) for i in range(3)];c.restore()
def fridge(c,u,t,at,d):   # six voices, then one appliance
    floor(c,GY);k=at(1);l=at(2);f=k+1.85;g=1-ss(f-.12,f+.18,u);on=ss(f+.1,f+.4,u);H_=620;sil=ss(f+.1,f+.8,u)
    if on>0: group(c,on,lambda:cutfridge(c,850,t,on))
    if g>0:
        def crowd_():
            for i,(x,P,h) in enumerate(((100,G(0),560),(450,G(1),560),(610,F,590),(800,B,610),(980,G(2),560))):
                j=.007*abs(math.sin(t*7+i));P_(c,x,h,P,t+i,look=(.7 if x<300 else -.7)*(1 if i!=3 else .9),smile=.66,blush=.45,drop=j,tilt=.05*math.sin(t*6+i*2),hl=(-.055,.33),hr=(.055,.33))
            for i,(x,y,s) in enumerate(((120,730,54),(440,680,64),(640,735,50),(820,660,70),(960,760,48))): txt(c,'ha ha!',x,y+10*math.sin(t*7+i),s,DEEP if i%2 else INKL,.8+.2*math.sin(t*6+i),'Uns Ital')
        group(c,g,crowd_)
    a=P_(c,275,H_,A,t,look=mix(.4,.75,sil),lookv=0,smile=mix(.66,.02,sil),brow=.7*sil,lids=.62*sil,blush=.4,glowh=.7,drop=.006*abs(math.sin(t*7))*g,hl=(-.055,.33),hr=(.055,.33));hat(c,a,.05+.16*sil,3*sil,4*sil)
    if on>0:
        s='m'*int(3+min(5,max(0,(u-f)*4)));x0=850;txt(c,s,800,735+5*math.sin(t*20),64,INKL,on,'Uns Ital')
    e=ss(l+1.2,l+1.9,u)   # the party, still going on in her ears
    if e>0:
        x,y=a['head'];r=a['r']
        for q in(-1,1):
            [ (c.new_path(),c.arc(x+q*r*1.0,y,34+i*24+6*math.sin(t*6),*((-.6,.6) if q>0 else (2.54,3.74))),c.set_line_width(6),c.set_source_rgba(*DEEP,e*(1-.25*i)),c.stroke()) for i in range(3)]
        for i in range(4): z=(t*.5+i/4)%1;txt(c,['ha ha','♪','ha!','♪'][i],[430,150,470,100][i],y-20-130*z,40,DEEP,e*math.sin(z*3.14),'Uns Ital' if i%2==0 else 'DejaVu Sans')
def bowl(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);[ln(c,[(i*30+7*math.sin(j*.9+t*3+i),-66-j*12) for j in range(6)],5,SOFT) for i in(-1,0,1)]
    c.new_path();c.move_to(-86,-52);c.curve_to(-80,16,80,16,86,-52);c.close_path();O(c,ROSE,7);rr(c,-96,-62,192,18,9);O(c,(1,1,1),6);ln(c,[(40,-60),(92,-120)],8);c.restore()
def soup(c,u,t,at,d):   # one word, three people gone; next day, nothing
    k=at(1);l=at(2);m=at(3);floor(c,GY);b0=k+.75;L=ss(b0+.35,b0+.75,u);tm=ss(m-.35,m+.15,u);TY=1130
    if tm<1:
        c.save();c.translate(-1150*tm,0);sh=lambda i:L*.05*math.sin(t*11+i*2)
        P=[(195,A,.8,1),(540,F,.3,0),(885,B,-.8,-1)]
        for i,(x,Q,lk,s) in enumerate(P):
            le=L*[-.22,.0,.24][i]+sh(i);o=P_(c,x,630,Q,t+i,look=lk if u>.1 else 0,smile=.66 if L>.2 else .42,lids=1.0*L,blush=.4+.5*L,glowh=.8,lean=le,tilt=-le*.4,drop=.03*L*abs(math.sin(t*5.5+i)),hl=[(.03,.215),(-.13,.20),(-.12,.19)][i],hr=[(.12,.19),(.13,.20),(-.03,.215)][i],bl=[1,1,-1][i],br=[1,-1,-1][i])
            if i!=1:
                x_,y_=(o['handl'][0]+o['hand'][0])/2,o['hand'][1]+16;c.save();c.translate(x_,y_);c.new_path();c.move_to(-44,-24);c.curve_to(-40,16,40,16,44,-24);c.close_path();O(c,(1,1,1),6);c.restore();fist(c,o['hand'],11);fist(c,o['handl'],11)
            if i==0: hat(c,o,.05+le)
            if L>.5:
                x_,y_=o['head']
                for q in(-1,1): z=(t*1.8+q*.25)%1;c.new_path();c.arc(x_+q*(70+50*z),y_-10+90*z*z,8,0,7);c.set_source_rgba(*SOFT,1-z);c.fill()
        c.rectangle(330,TY,420,24);O(c,(1,1,1),7);ln(c,[(370,TY+24),(370,GY-4)],14);ln(c,[(710,TY+24),(710,GY-4)],14);bowl(c,540,TY-6+3*math.sin(t*20)*L,.95,t)
        say(c,740,730,['…the soup.'],60,u,b0,1-ss(l-.2,l,u),60,ROSE)
        if L>.6: [txt(c,'HA HA',x,y+8*math.sin(t*9+i),s,DEEP,L*(.8+.2*math.sin(t*8+i)),'Uns Ital') for i,(x,y,s) in enumerate(((170,690,64),(395,648,54)))]
        if u>l: say(c,800,730,['stop, I can’t…'],50,u,l+.1,1,40)
        c.restore()
    if tm>0:   # the next morning
        c.save();c.translate(1150*(1-tm),0);q1=m+.9;q2=m+1.9
        a=P_(c,235,640,A,t,look=.8,smile=mix(.6,.08,ss(q2+.3,q2+.8,u)),brow=.6*ss(q2+.3,q2+.8,u),blush=.4,glowh=.6,hl=(-.055,.33),hr=(.13,.13),br=1)
        g=P_(c,850,640,G(1),t,look=-.8,smile=.0,brow=.5,hl=(-.12,.17),bl=-1,hr=(.055,.33));x,y=g['handl'];cup(c,x-6,y+22,56,(1,1,1),1,t);x,y=g['sh'];c.new_path();[c.line_to(x+p,y+q) for p,q in((0,2),(15,22),(9,100),(0,118),(-9,100),(-15,22))];c.close_path();O(c,PALE,4)
        rr(c,500,GY-300,130,300,12);O(c,(1,1,1),7);c.new_path();c.move_to(522,GY-300);c.line_to(516,GY-460);c.curve_to(520,GY-500,610,GY-500,614,GY-460);c.line_to(608,GY-300);c.close_path();O(c,PALE,6);ln(c,[(552,GY-230),(578,GY-230)],12);b_=(t*.7)%1;c.new_path();c.arc(565,GY-320-130*b_,9,0,7);O(c,(1,1,1),4)
        say(c,300,730,['the soup!!'],58,u,q1,1,-60,ROSE);say(c,770,730,['…what soup?'],54,u,q2,1,60);c.restore()
def hchar(c,x,y,s,sad,t,cap=0,armL=None,armR=None):   # a feeling with legs
    b=6*abs(math.sin(t*4+sad*1.5));y-=b;st=0
    for q in(-1,1): ln(c,[(x+q*s*.24,y+s*.34),(x+q*s*.26,y+s*.95+b)],10);ln(c,[(x+q*s*.26,y+s*.95+b),(x+q*s*.26+q*16,y+s*.95+b)],10)
    for q,h in((-1,armL),(1,armR)): e=h or (x+q*s*1.02,y+s*.42);ln(c,[(x+q*s*.70,y+s*.0),(mix(x+q*s*.70,e[0],.55)+q*8,mix(y,e[1],.5)+14),e],10);fist(c,e,11)
    c.new_path();c.move_to(x,y+s*.62);c.curve_to(x-s*1.22,y-s*.10,x-s*.62,y-s*.92,x,y-s*.36);c.curve_to(x+s*.62,y-s*.92,x+s*1.22,y-s*.10,x,y+s*.62);c.close_path();O(c,PALE if sad else ROSE,7)
    for q in(-1,1): c.new_path();c.arc(x+q*s*.24-s*.06,y-s*.12,s*.062,0,7);c.set_source_rgb(*INKL);c.fill();ln(c,[(x+q*s*.36-s*.06,y-s*(.30 if not sad else .27)),(x+q*s*.15-s*.06,y-s*(.32 if not sad else .37))],5)
    ln(c,curve((x-s*.21,y+s*.12+(s*.06 if sad else 0)),(x+s*.09,y+s*.12+(s*.06 if sad else 0)),-s*.09 if sad else s*.13),6)
    if sad: z=(t*.8)%1;c.save();c.translate(x-s*.30,y+s*(.0+.38*z));c.scale(8,11);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*SOFT,1-z*z);c.fill()
    if cap>.02:
        yy=y-s*.66-(1-min(1,cap))*160;c.new_path();[c.line_to(x+a*s,yy+b_*s) for a,b_ in((-.34,.02),(.34,.02),(.30,.28),(-.30,.28))];c.close_path();O(c,(1,1,1),5);c.new_path();[c.line_to(x+a*s,yy+b_*s) for a,b_ in((-.72,0),(0,-.24),(.72,0),(0,.24))];c.close_path();O(c,(1,1,1),6);ln(c,[(x,yy),(x+s*.50,yy+s*.10),(x+s*.52+6*math.sin(t*4),yy+s*.42)],5,DEEP)
def bothguests(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);K1=1.45;K2=1.80;op=ss(2.05,2.75,u);inn=ss(l+.9,l+2.0,u);X,wd,hh=705,520,700;H_=640
    c.rectangle(X-wd/2-20,GY-hh-20,wd+40,hh+20);O(c,(1,1,1),8);c.rectangle(X-wd/2,GY-hh,wd,hh);O(c,PALE,6)
    c.save();c.rectangle(X-wd/2,GY-hh,wd,hh);c.clip();c.rectangle(X-wd/2,GY-hh,wd,hh);c.set_source_rgb(*mix(PALE,PAPER,.6));c.fill()
    [ (c.new_path(),c.arc(X-200+i*100,GY-hh+90+30*(i%2),5,0,7),c.set_source_rgb(*DEEP),c.fill()) for i in range(5)];c.restore();c.save();c.rectangle(0,0,1080,GY);c.clip();ln(c,[(X-wd/2,GY),(X+wd/2,GY)],6);c.restore()
    s=112;bx=mix(0,-95,inn);by=GY-s*.95-6
    if op>.02:
        c.save()
        if inn<=0: c.rectangle(X-wd/2,GY-hh-80,wd,hh+90);c.clip()
        cp=back(k+1.0,k+1.45,u)*(1-ss(l-.1,l+.2,u)) if u>k+1.0 else 0;x1,x2=X-128+bx,X+128+bx;mid=((x1+x2)/2,by+38)
        hchar(c,x1,by,s,0,t,cp,None,mid);hchar(c,x2,by,s,1,t,cp,mid,None);c.restore()
    if op<1:   # the door itself
        w=wd*(1-.93*op);sk=-34*op;c.new_path();c.move_to(X+wd/2,GY-hh);c.line_to(X+wd/2-w,GY-hh+sk);c.line_to(X+wd/2-w,GY-sk*.4);c.line_to(X+wd/2,GY);c.close_path();O(c,ROSE,8)
        if op<.5: c.new_path();c.arc(X+wd/2-w+40,GY-hh*.47,14,0,7);c.set_source_rgb(*INKL);c.fill();txt(c,'4',X+wd/2-w/2,GY-hh*.62,120*(1-op),INKL,1-op*2)
    else: ln(c,[(X+wd/2-10,GY-hh+4),(X+wd/2-10,GY-4)],16)
    for q in(K1,K2): e=ss(q-.05,q+.05,u)*(1-ss(q+.2,q+.4,u));rays(c,X,GY-350,120,180,8,e,DEEP,9,-3.14,2.36)
    if u<2.3: txt(c,'knock knock',X,GY-190,64,INKL,ss(K1,K1+.1,u)*(1-ss(1.95,2.1,u)),'Uns Ital')
    hg=ss(l+1.4,l+2.1,u);a=P_(c,185,H_,A,t,look=.8,lookv=mix(0,.35,op),smile=mix(mix(.05,.12,op),.6,hg),brow=.7*(1-hg),blush=.4+.3*hg,glowh=mix(.5,1,hg),hl=(-.055,.33),hr=mix(mix((.055,.33),(.20,.12),ss(1.8,2.1,u)*(1-op)),(.21,.26),hg),br=mix(1,-1,hg));hat(c,a,.05)
    if hg>.5: thread(c,a['heart'],(X-128+bx,by-20),-50,hg,t,n=hg)
def house(c,x,w,lit,t):
    c.new_path();c.move_to(x-w/2-34,700);c.line_to(x,560);c.line_to(x+w/2+34,700);c.close_path();O(c,ROSE if lit>.5 else PALE,8);c.rectangle(x-w/2,700,w,GY-700);O(c,(1,1,1) if lit>.5 else PALE,8)
def kit(c,x,w,t,flipd=0):   # shelf, window, counter
    s=-1 if flipd else 1;rr(c,x+s*150-62,745,124,130,6);O(c,(1,1,1),6);c.save();c.rectangle(x+s*150-60,747,120,126);c.clip();moon(c,x+s*150+10,808,26);c.restore();ln(c,[(x+s*150,745),(x+s*150,875)],4)
    q=x+s*128;rr(c,q-88,1160,176,GY-1162,6);O(c,(1,1,1),6);rr(c,q-98,1142,196,22,6);O(c,ROSE,6);ln(c,[(q-20,1220),(q+20,1220)],7)
    for i in range(3): c.save();c.translate(q-26+0,1134-i*15);c.scale(1,.24);c.new_path();c.arc(0,0,46,0,7);c.restore();O(c,(1,1,1),4)
    cup(c,q+54,1140,38,ROSE,0,t)
def kitchens(c,u,t,at,d):   # two quiet kitchens, one message
    floor(c,GY);k=at(1);l=at(2);m=at(3);sd=k+2.1;fly=ss(sd,sd+1.3,u);lit=ss(sd+1.1,sd+1.5,u);w=440;x1,x2=275,805;H_=500
    house(c,x1,w,1,t);kit(c,x1,w,t,1);house(c,x2,w,lit,t)
    if lit>0: group(c,lit,lambda:kit(c,x2,w,t,0))
    ph=ss(k-.1,k+.5,u);g=ss(sd+.2,sd+.9,u)
    a=P_(c,x1+75,H_,A,t,look=mix(-.4,.45,ph),lookv=mix(.3,.55,ph)*(1-g),smile=mix(-.05,.5,g),brow=.7*(1-g),lids=.62*(1-g),blush=.5,glowh=mix(.6,1,g),hl=(-.055,.33),hr=mix((.055,.33),(.13,.15),ph),br=1);hat(c,a,.16,2,3)
    if ph>.5: x,y=a['hand'];sp(c,x+4,y-26,.12,1,.85);fist(c,(x,y),11)
    if lit>0:
        rd=ss(l+.9,l+1.5,u)
        def bb():
            b=P_(c,x2-75,H_,B,t,look=-.4,lookv=.5*(1-ss(m,m+.6,u)),smile=mix(.0,.6,rd),brow=.5*(1-rd),blush=.6*rd,glowh=mix(.5,1,rd),hl=(-.13,.15),bl=-1,hr=(.055,.33));hat(c,b,-.12,-2,3);x,y=b['handl'];sp(c,x-4,y-26,-.12,1,.85);fist(c,(x,y),11)
            e=ss(m+.6,m+1.0,u);x,y=b['head'];rays(c,x,y-50,92,122+6*math.sin(t*10),6,e,DEEP,7,-2.6,-.54);thread(c,(x1+75,GY-.635*H_),(x2-75,GY-.635*H_),40,rd,t,n=rd)
        group(c,lit,bb)
    if u>k+1.2 and fly<1:   # today was lovely
        e=back(k+1.2,k+1.6,u);x=mix(560,x2-20,fly);y=mix(850,930,fly)-120*math.sin(fly*3.14);z=e*(1-.55*ss(.75,1,fly));c.save();c.translate(x,y);c.rotate(.10*math.sin(fly*6.3));c.scale(max(.02,z),max(.02,z));rr(c,-196,-72,392,136,36);O(c,ROSE,6);txt(c,'today was lovely.',0,-14,42,INKL,1,'Uns Sans');txt(c,'thank you',0,38,42,INKL,1,'Uns Sans');c.restore()
for _n in 'h_wave fortymin fridge soup bothguests kitchens'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
