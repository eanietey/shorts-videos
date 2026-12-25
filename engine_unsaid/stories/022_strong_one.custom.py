# film 022: the strong one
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
def h_lean(c,u,t,at,d):   # everybody rests on her; then she tries it herself
    floor(c,GY);k=at(1);q=1.75;off=ss(q,q+.55,u);go=ss(q+.1,q+1.5,u);H_=650
    ln_=ss(k-.55,k+.55,u);st=ss(k+1.2,k+1.65,u);wob=math.sin(t*5)*.012*(1-off)
    L=[(105,G(0),.21,-.5,-1),(292,F,.16,-.25,-1),(788,B,-.16,-.15,1),(975,G(1),-.21,.15,1)];bk=ss(k+2.5,k+3.6,u);ld=ss(k+3.4,k+3.9,u)
    for x,P,an,q0,s in L:
        e=max(ss(q0,q0+.55,u)*(1-off),ld);X=x+s*520*go*(1-bk);h=600 if P['key'][0]=='g' else 630;w_=math.sin(t*9+x)*.05*(0<go<1 or 0<bk<1)
        if go<.99 or bk>.01: tip(c,X,an*e+wob,lambda:P_(c,X,h,P,t,look=(-s*.7 if off<.5 or bk>.01 else s*.8),smile=.5,lids=.9*e,blush=.4,hl=(-.055,.33),hr=(.055,.33),fl=-.042-w_,fr=.042+w_))
    an=mix(.17*ln_,0,st)+wob*1.6+.03*math.sin(st*9)*math.exp(-st*2)*(st>0)
    gh=ss(k-.75,k-.25,u)*(1-ss(k+.15,k+.9,u))*.30   # somebody who isn't there
    group(c,gh,lambda:P_(c,775,H_,dict(G(1),key='g1'),t,face=0,look=-.6))
    load=max(1-off,ld)
    a=tip(c,540,an,lambda:P_(c,540,H_,A,t,look=mix(0,.75,ln_)*(1-st)+.0*st,lookv=.1*load,smile=mix(mix(mix(.30,.12,off),-.20,ss(k+.4,k+1,u)),.30,ld),brow=.75*load+.5*ss(k+.4,k+1,u),blush=.5,glowh=mix(.8,.45,off),drop=.012*load,hl=mix((-.055,.33),(-.20,.13),ss(k+.6,k+1.1,u)*(1-st)),hr=mix((.055,.33),(.21,.10),ss(k+.6,k+1.1,u)*(1-st)),bl=-1,br=1))
    if load>.05 and u>.2: x,y=a['head'];group(c,load,lambda:rays(c,x,y,98,128+6*math.sin(t*7),5,1,INKL,6,-2.25,-.89))
def brolly(c,x,y,r,col,inv=0,rot=0,pole=300):   # (x,y) = the middle of the canopy
    c.save();c.translate(x,y);c.rotate(rot);ln(c,[(0,0),(0,pole)],10)
    if inv: 
        c.new_path();c.move_to(0,20);c.curve_to(-r*.7,10,-r*.95,-60,-r,-r*.62);c.curve_to(-r*.72,-r*.40,-r*.55,-r*.40,-r*.36,-r*.56);c.curve_to(-r*.2,-r*.36,r*.16,-r*.36,r*.34,-r*.56);c.curve_to(r*.55,-r*.40,r*.72,-r*.40,r,-r*.62);c.curve_to(r*.95,-60,r*.7,10,0,20);c.close_path();O(c,col,7)
        for q in(-1,-.36,.34,1): ln(c,[(0,18),(q*r*.55,-6-abs(q)*8),(q*r,-r*(.62 if abs(q)==1 else .56)-14)],5)
    else:
        c.new_path();c.move_to(-r,0);c.curve_to(-r*.9,-r*.95,r*.9,-r*.95,r,0);[c.curve_to(r-(j+.25)*r/2,-r*.17,r-(j+.75)*r/2,-r*.17,r-(j+1)*r/2,0) for j in range(4)];c.close_path();O(c,col,7);ln(c,[(0,-r*.71),(0,-r*.71-20)],9)
        for q in(-.5,.5): c.new_path();c.move_to(q*r,0);c.curve_to(q*r*.9,-r*.4,q*r*.4,-r*.66,0,-r*.71);c.set_line_width(4);c.set_source_rgb(*INKL);c.stroke()
    c.restore()
def fine(c,u,t,at,d):   # her umbrella gave up; she did not
    floor(c,GY);k=at(1);l=at(2);H_=640;c.save();c.set_line_cap(1)
    for i in range(54):
        x=(i*197)%1180-40;y=560+((i*313+t*1150)%840);X=x-(y-560)*.10
        if 625<X<995 and y>690: continue
        if y<GY-20: ln(c,[(X,y),(X-5,y+42)],5,SOFT)
    c.restore()
    for i in range(3):   # a puddle under her
        z=(t*1.3+i/3)%1;c.save();c.translate(230,GY+34);c.scale(1,.16);c.new_path();c.arc(0,0,60+110*z,0,7);c.restore();c.set_line_width(4.5);c.set_source_rgba(*SOFT,1-z);c.stroke()
    s1=k+.05;s2=k+.55;ho=ss(l+.4,l+1.2,u)
    b=P_(c,808,H_,B,t,look=-.8,smile=mix(.35,-.05,ss(s2,s2+.5,u)),brow=.7*ss(s2,s2+.5,u),blush=.3,glowh=.7,hl=mix((-.055,.33),(-.12,.20),ho),bl=-1,hr=(.10,.12),br=1)
    x,y=b['hand'];brolly(c,x-8,700,185,ROSE,0,-.02,y-690);fist(c,(x-2,y))
    a=P_(c,215,H_,A,t,look=.8,smile=.52,brow=.5*ss(l,l+.5,u),blush=.35,glowh=.35,hl=(-.055,.33),hr=(.10,.13),br=1);x,y=a['hand'];brolly(c,x+6,735+4*math.sin(t*6),128,(1,1,1),1,.10+.05*math.sin(t*5),y-725);fist(c,(x,y))
    z=(t*.9)%1;hx,hy=a['head'];c.new_path();c.arc(hx+60,hy+20+90*z*z,8,0,7);c.set_source_rgba(*SOFT,1-z);c.fill()
    say(c,535,960,['how are y—'],50,u,s1,1,90)
    say(c,440,1085,['fine!'],66,u,s2,1,-70,ROSE)
    for i in range(3): say(c,[545,430,560][i],1180+[0,82,120][i],['fine!'],44,u,l+.55+i*.35,1,-60,ROSE) if 0 else None
    e=ss(l+.7,l+1.2,u);[ln(c,[(560+18*i-0,1010+26*i),(560+18*i+90*e,1010+26*i)],7,DEEP) for i in range(3)] if e>0 else None
def bed(c,x,y,w):
    rr(c,x-w/2-12,y-120,24,120,8);O(c,PALE,5);rr(c,x-w/2,y-62,w,40,14);O(c,(1,1,1),5);rr(c,x-w*.05,y-68,w*.55,44,14);O(c,ROSE,5);rr(c,x-w/2+12,y-88,80,32,14);O(c,(1,1,1),5);[ln(c,[(x+q*(w/2-14),y-24),(x+q*(w/2-14),y-2)],8) for q in(-1,1)]
def sunny(c,x,y,s,t): [ln(c,[(x+math.cos(a+t*.5)*s*.72,y+math.sin(a+t*.5)*s*.72),(x+math.cos(a+t*.5)*s,y+math.sin(a+t*.5)*s)],5,DEEP) for a in [i*.785 for i in range(8)]];c.new_path();c.arc(x,y,s*.5,0,7);O(c,ROSE,5)
def cloudy(c,x,y,s,bolt=0):
    c.new_path();c.move_to(x-s*.75,y+s*.30);c.curve_to(x-s*1.2,y+s*.25,x-s*1.05,y-s*.35,x-s*.6,y-s*.25);c.curve_to(x-s*.5,y-s*.85,x+s*.3,y-s*.85,x+s*.38,y-s*.32);c.curve_to(x+s*1.05,y-s*.45,x+s*1.15,y+s*.30,x+s*.7,y+s*.30);c.close_path();O(c,(1,1,1) if not bolt else PALE,5)
    if bolt: c.new_path();[c.line_to(x+a*s,y+b*s) for a,b in((.05,.10),(-.22,.62),(0,.58),(-.12,1.05),(.32,.44),(.08,.48),(.25,.10))];c.close_path();O(c,ROSE,4)
def weather(c,u,t,at,d):   # she can hear the whole house from upstairs
    k=at(1);l=at(2);floor(c,GY);x0,x1,ym,yt=110,970,1018,668
    c.new_path();c.move_to(x0-46,yt);c.line_to(540,530);c.line_to(x1+46,yt);c.close_path();O(c,ROSE,8);c.rectangle(x0,yt,x1-x0,GY-yt);O(c,(1,1,1),8);c.rectangle(x0,ym,x1-x0,16);c.set_source_rgb(*INKL);c.fill();ln(c,[(540,ym+16),(540,ym+120)],8)
    q1=k+.15;q2=k+1.25;fc=ss(l+.15,l+.6,u)
    bed(c,270,ym,290);lk=mix(.2,-.4,ss(q1,q1+.3,u))+1.2*ss(q2,q2+.3,u)
    a=person(c,300,ym-34,330,A,t,sit=1,look=min(.9,lk),lookv=.7*ss(q1-.2,q1+.2,u)*(1-fc),smile=mix(.05,.42,fc),brow=.5*(1-fc),blush=.4,glowh=.7,hl=(-.03,.18),hr=(.12,.18))
    wk=math.sin(t*8)*.07*(u<l+3);X=mix(180,390,(math.sin(u*1.1)+1)/2)
    g=person(c,X,GY,330,G(1),t,look=.8,smile=-.12,fl=-.042-wk,fr=.042+wk,hr=(.13,.17),br=1);x,y=g['hand'];sw=.4*math.sin(t*11)
    c.save();c.translate(x,y);c.rotate(sw);c.new_path();c.arc(0,16,11,0,7);c.set_line_width(5);c.set_source_rgb(*INKL);c.stroke();[ln(c,[(z*8,26),(z*16,58)],6,DEEP) for z in(-1,1)];c.restore()
    if u>q1: group(c,1-ss(q2+.5,q2+.9,u),lambda:rays(c,x,y+20,46,72,5,.6+.4*math.sin(t*11),DEEP,6,-1.4,1.2))
    sl=abs(math.sin(t*3.4))   # cupboards
    for i in range(2):
        cx=692+i*146;rr(c,cx-66,1080,132,120,6);O(c,PALE,6);o=sl if i==0 else 1-sl
        c.new_path();c.move_to(cx-66,1080);c.line_to(cx-66+132*(1-.55*o),1080+16*o);c.line_to(cx-66+132*(1-.55*o),1200+16*o);c.line_to(cx-66,1200);c.close_path();O(c,(1,1,1),6)
    m=person(c,625,GY,330,G(3),t,look=.6,smile=-.15,brow=.3,hr=(.17,-.05+.03*math.sin(t*6.8)),br=1)
    if u>q2: rays(c,838,1140,80,104,5,sl,DEEP,6,-1.0,1.0)
    if u>q1:   # what she hears travels up through the floor
        for s_,q in((X,q1),(700,q2)):
            for j in range(3):
                z=((u-q)*1.1-j*.25)
                if 0<z<1 : c.new_path();c.arc(mix(s_,a['head'][0]+60,z),mix(ym+20,a['head'][1],z),16+14*z,-2.4,-.7);c.set_line_width(5);c.set_source_rgba(*DEEP,math.sin(z*3.14));c.stroke()
    if fc>0:
        c.save();c.translate(735,846);e=back(l+.1,l+.5,u);c.scale(max(.02,e),max(.02,e));rr(c,-205,-160,410,322,14);O(c,(1,1,1),7);rr(c,-205,-160,410,70,14);O(c,ROSE,6);txt(c,'today at home',0,-111,44,PLUM,1,'Uns Sans')
        for i,s in enumerate(('Dad','Mum','you')):
            y=-32+i*74;w=back(l+.5+i*.35,l+.85+i*.35,u);txt(c,s,-170,y+16,48,INKL,1,'Uns Sans','l')
            if u>l+.5+i*.35:
                c.save();c.translate(95,y);c.scale(max(.02,w),max(.02,w));[lambda:cloudy(c,0,4,38),lambda:cloudy(c,0,-8,36,1),lambda:sunny(c,0,0,32,t)][i]();c.restore()
        c.restore()
def plate(c,x,y,steam,t,cold=0):
    c.save();c.translate(x,y);c.scale(1,.26);c.new_path();c.arc(0,0,74,0,7);c.restore();O(c,(1,1,1),6);c.new_path();c.arc(-16,-12,20,3.14,6.28);c.close_path();O(c,ROSE,5);c.new_path();c.arc(22,-12,16,3.14,6.28);c.close_path();O(c,PALE,5)
    if steam>.03:
        for i in(-1,0,1): c.new_path();[c.line_to(x+i*24+7*math.sin(j*.9+t*3+i),y-44-j*12) for j in range(6)];c.set_line_width(5);c.set_line_cap(1);c.set_source_rgba(*SOFT,steam);c.stroke()
    if cold>.02:
        c.save();c.translate(x,y-92);c.scale(cold,cold);c.rotate(t*.4);[ (c.save(),c.rotate(q*1.047),ln(c,[(0,0),(0,-40)],6,DEEP),ln(c,[(-10,-36),(0,-25),(10,-36)],5,DEEP),c.restore()) for q in range(6)];c.restore()
def eatlast(c,u,t,at,d):   # her chair is only for show
    k=at(1);l=at(2);floor(c,GY);TY=1130
    chew=lambda i:.02*math.sin(t*5+i)
    c.save();c.rectangle(-300,0,1700,TY+60);c.clip()
    for i,(x,P) in enumerate(((150,G(1)),(345,F),(540,B))):
        person(c,x,GY+90,620,P,t,look=[.4,-.4,.5][i] if u<l+1.2 else .85,lookv=.35 if u<l+1.2 else 0,smile=.4,mouth_o=0,blush=.2,hl=(-.09,.17+chew(i)),hr=(.09,.17-chew(i)),bl=1,br=-1,shadow=0)
    c.restore()
    c.rectangle(40,TY,800,26);O(c,ROSE,7);c.new_path();c.move_to(62,TY+26);c.line_to(818,TY+26);c.line_to(818,GY-38);[c.curve_to(818-(j+.3)*126,GY-14,818-(j+.7)*126,GY-14,818-(j+1)*126,GY-38) for j in range(6)];c.close_path();O(c,(1,1,1),7);[ln(c,[(70+q*672,GY-60),(70+q*672+0,GY-4)],14) for q in(.05,1.05)]
    for x in(150,345,540): plate(c,x,TY-4,.9,t)
    cold=ss(k+1.2,l+.2,u);plate(c,725,TY-4,.9*(1-cold),t,back(l+.2,l+.6,u) if u>l+.2 else 0)
    T=[(k-.1,'salt'),(k+.85,'jug'),(k+1.75,'fork')];pl=[(248,'salt'),(443,'jug'),(632,'fork')]
    def item(s,x,y,z=1):
        c.save();c.translate(x,y);c.scale(z,z)
        if s=='salt': rr(c,-19,-58,38,58,9);O(c,(1,1,1),5);rr(c,-19,-74,38,24,9);O(c,ROSE,5)
        elif s=='jug': c.new_path();c.arc(32,-48,20,-1.6,1.6);c.set_line_width(8);c.set_source_rgb(*INKL);c.stroke();c.new_path();c.move_to(-34,-92);c.line_to(32,-86);c.line_to(26,0);c.line_to(-26,0);c.close_path();O(c,PALE,6)
        else: ln(c,[(0,0),(0,-52)],8);ln(c,[(-13,-86),(-13,-60),(0,-50),(13,-60),(13,-86)],6);ln(c,[(0,-86),(0,-54)],6)
        c.restore()
    X=905;hr=None;cur=None;w=0
    for i,(q,s) in enumerate(T):   # in and out of the kitchen
        X+=200*(ss(q-.42,q-.12,u)-ss(q,q+.32,u))
        if u>q+.42: item(s,pl[i][0],TY-2)
        elif u>q-.1: cur=s
        w=max(w,1 if q-.42<u<q+.32 else 0)
    st=math.sin(t*14)*.07*w;sigh=ss(l+.6,l+1.2,u)
    a=P_(c,X,640,A,t,look=-.8,lookv=.35*sigh,smile=mix(.4,.02,sigh),brow=.5*sigh,blush=.4,glowh=.7,fl=-.042-st,fr=.042+st,hl=mix((-.055,.33),(-.16,.10),1 if cur else 0),bl=-1,hr=(.055,.33))
    if cur:
        e=0
        for i,(q,s) in enumerate(T):
            if s==cur: e=ss(q+.16,q+.42,u);p=pl[i][0]
        hx,hy=a['handl'];item(cur,mix(hx-6,p,e),mix(hy+6,TY-2,e)-120*math.sin(e*3.14));fist(c,(hx,hy))
def bag(c,x,y,s,i,sw=0,col=None):   # (x,y) = the hand
    c.save();c.translate(x,y);c.rotate(sw);c.scale(s,s);c.new_path();c.move_to(-30,62);c.curve_to(-26,-14,26,-14,30,62);c.set_line_width(7);c.set_source_rgb(*INKL);c.stroke()
    if i%3==0: c.save();c.rotate(.22);rr(c,8,-26,30,120,15);O(c,ROSE,5);[ln(c,[(14,-4+j*24),(32,-12+j*24)],4) for j in range(3)];c.restore()
    elif i%3==1: [ln(c,[(-14,70),(-26+q*12,14-abs(q-1)*-8)],8,DEEP) for q in range(3)]
    else: c.new_path();c.arc(-14,58,20,0,7);O(c,ROSE,5);c.new_path();c.arc(16,58,20,0,7);O(c,ROSE,5)
    c.new_path();c.move_to(-54,60);c.line_to(54,60);c.line_to(46,176);c.line_to(-46,176);c.close_path();O(c,col or ((1,1,1) if i%2 else PALE),6);c.restore()
def load_(c,o,t,n=6,w=1,s=.80):   # three bags in each hand, one behind the other
    for h,q in((o['handl'],-1),(o['hand'],1)):
        for j in((2,1,0) if 1 else ()):
            i=j+(3 if q>0 else 0)
            if i<n: bag(c,h[0]+q*(j*46-8),h[1]-4+(0 if j==0 else 0),s,i,(.05*math.sin(t*5+i)*w-q*.05*j))
        fist(c,h)
def fruit(c,x,y,r,rot): c.save();c.translate(x,y);c.rotate(rot);c.new_path();c.arc(0,0,r,0,7);O(c,ROSE,6);ln(c,[(0,-r),(5,-r-12)],5);c.new_path();c.arc(-r*.35,-r*.3,r*.16,0,7);c.set_source_rgb(1,1,1);c.fill();c.restore()
def sixbags(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;q1=k+1.35;q2=k+2.35;rc=ss(q1,q1+.5,u)*(1-ss(q2+.5,q2+1,u));tw_=ss(q2,q2+.3,u);wk=1-ss(1.0,1.3,u);st=math.sin(u*10)*.07*wk;X=mix(230,400,ss(0,1.3,u))-60*tw_
    b=P_(c,860,H_,B,t,look=-.8,lookv=.25*rc,smile=mix(.4,.02,ss(q2,q2+.6,u)),brow=.6*ss(q2,q2+.6,u),blush=.3,glowh=.75,hl=mix((-.055,.33),(-.24,.20),rc),bl=-1,hr=(.055,.33),lean=-.08*rc)
    a=tip(c,X,.02*math.sin(t*5),lambda:P_(c,X,H_,A,t,look=.8 if u>q1 else .3,smile=.45,brow=.8,blush=.75,glowh=.5,drop=.008,hl=(-.20,.24),hr=(.20,.24),bl=1,br=-1,fl=-.05-st,fr=.05+st))
    load_(c,a,t);x,y=a['head'];[ln(c,[(x+q*88,y-34+10*math.sin(t*4)),(x+q*100,y-10+10*math.sin(t*4))],7,DEEP) for q in(-1,1)]
    say(c,470,720,['no no, I’ve got it!'],52,u,q2,1-ss(l+2.6,l+2.9,u)*0,-70,ROSE)
    f=l+.55
    if u>f:   # something always gives
        z=u-f;hx,hy=a['hand'];y=min(GY-26,hy+120+900*z*z);r=ss(.3,2.0,z);fruit(c,mix(hx+20,790,r),y,26,r*9)
def huddle(c,u,t,at,d):   # her phone rings
    floor(c,GY);k=at(1);l=at(2);rg=ss(l+.55,l+.7,u);H_=640
    rr(c,120,GY-172,250,172,16);O(c,PALE,7)
    a=P_(c,215,H_,A,t,sit=1,look=mix(-.1,.6,rg),lookv=mix(.7,.55,rg),smile=mix(-.30,.12,ss(l+1.2,l+1.9,u)),brow=.8,blush=.5,glowh=.4,tilt=.06*(1-rg),hl=(.06,.20),hr=(.145,.17),bl=1,br=1)
    x,y=a['head']
    for s in(0,.5): z=(t*.55+s)%1;c.save();c.translate(x+22+18*0,y+26+88*z*z);c.scale(9,12);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*SOFT,min(1,(1-z)*2)*(1-rg));c.fill()
    j=5*math.sin(t*55)*rg;hx,hy=a['hand'];sp(c,hx+8+j,hy-28,.15,rg,1.15);fist(c,(hx,hy))
    if rg: rays(c,hx+8,hy-34,72,102+8*math.sin(t*12),7,rg,DEEP,7,-2.7,.5)
    g=lambda i:math.sin(u*2.6+i*2.1);cl=ss(k+1.9,k+2.5,u);on=ss(l+.2,l+.6,u)
    o=P_(c,610,570,G(1),t,look=.8*(1-on)*(1 if g(0)>-.4 else -.6)-.7*on,smile=-.05,brow=.7,mouth_o=.5*(1-ss(.5,1.2,u)))
    f=P_(c,790,590,B,t,look=(.8 if g(1)>0 else -.8)*(1-on)-.8*on,smile=mix(-.05,-.2,on),brow=.8,blush=.4,hr=(.055,.33),hl=mix((-.055,.33),(-.115,-.06),cl),bl=-1)
    if cl>.3: X,Y=f['handl'];sp(c,X,Y,.15,1,.95);fist(c,(X-12,Y+14))
    q=P_(c,960,560,F,t,look=-.8,smile=-.05,brow=.7,hl=(-.055,.33))
    say(c,770,735,['who do we call?'],54,u,k+1.05,1-ss(l-.15,l+.1,u),20)
    say(c,770,735,['…her.'],58,u,l+.2,1,20,ROSE)
def onebag(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=650;gv=ss(l+.9,l+1.7,u);got=ss(l+1.5,l+2.0,u);wv=ss(m+.9,m+1.4,u);cl=ss(l-.2,l+.7,u)
    X=mix(335,385,cl);bx=mix(865,825,cl)
    b=P_(c,bx,H_,B,t,look=-.8,smile=mix(.25,.66,got),brow=.4*(1-got),blush=.4+.5*got,glowh=mix(.6,1,got),hl=mix(mix((-.055,.33),(-.19,.18),ss(l+.4,l+1.0,u)),(-.14,.24),got),bl=mix(-1,1,got),hr=(.055,.33),tilt=-.05*got)
    n=ss(m,m+.6,u);hr=mix(mix((.18,.24),(.23,.17),gv),(.055,.33),got);hr=mix(hr,(.19,-.10+.0*n),wv)
    a=P_(c,X,H_,A,t,look=.8,smile=mix(.15,.64,got),brow=mix(.7,.1,got),blush=.45+.4*got,glowh=mix(.5,1,got),drop=.008*(1-got),hl=(-.17,.25),hr=hr,bl=1,br=1 if wv>.4 else -1,tilt=.05*got)
    h=a['handl'];[bag(c,h[0]-(j*46-8),h[1]-4,.80,j,.04*math.sin(t*4+j)+.05*j) for j in(2,1,0)];fist(c,h)
    e=ss(l+1.3,l+1.8,u);p=(mix(a['hand'][0],b['handl'][0],e),mix(a['hand'][1],b['handl'][1],e))
    if u<l+1.8: p=a['hand'] if u<l+1.3 else p
    else: p=b['handl']
    bag(c,p[0],p[1]-4,.86,2,.05*math.sin(t*4),ROSE);fist(c,p)
    if wv>.4: x,y=a['hand'];sw=9*math.sin(t*10);ln(c,[(x+26+sw,y-34),(x+38+sw,y-12)],6,DEEP);ln(c,[(x-30+sw,y-34),(x-40+sw,y-12)],6,DEEP)
    if got>0: thread(c,a['heart'],b['heart'],-46,got,t,n=got)
    s=ss(k+.2,k+.8,u)*(1-ss(l,l+.5,u))   # the help that was there all along
    if s>0: x,y=b['head'];cloudt(c,x-150,y-190,250,118,s,CREAM,1);txt(c,'just ask!',x-150,y-176,46,DEEP,s,'Uns Sans')
for _n in 'h_lean fine weather eatlast sixbags huddle onebag'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
