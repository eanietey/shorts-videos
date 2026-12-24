"""A second human design: painted faces, strand-by-strand hair, soft light. Head units: half a face wide = 1, eyes near y=.1, chin near y=1.45."""
import cairocffi as C, math, random
from unsaid import mix,ss,GOLD,CREAM
W1=(1,1,1)
def cr(c,p,closed=True,start=True,k=.166):   # one smooth curve through every point
    n=len(p);g=(lambda i:p[i%n]) if closed else (lambda i:p[min(n-1,max(0,i))])
    if start: c.move_to(*p[0])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2);c.curve_to(b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k,d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k,*d)
    if closed: c.close_path()
def shape(c,p,col,a=1): c.new_path();cr(c,p);c.set_source_rgba(*col,a);c.fill()
def line(c,p,w,col,a=1): c.new_path();cr(c,p,False);c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*col,a);c.stroke()
def soft(c,x,y,rx,ry,col,a,rot=0):
    if a<=.004: return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);g=C.RadialGradient(0,0,0,0,0,1)
    for q in range(8): u=q/7;g.add_color_stop_rgba(u,*col,a*(1-u*u)**2)
    c.set_source(g);c.new_path();c.arc(0,0,1,0,7);c.fill();c.restore()
def sample(p,n):   # evenly spaced points on a smooth open curve
    o=[];m=len(p)-1
    for j in range(n+1):
        z=j/n*m;i=min(m-1,int(z));u=z-i;a,b,d,e=p[max(0,i-1)],p[i],p[i+1],p[min(m,i+2)]
        o.append(tuple(.5*(2*b[k]+(d[k]-a[k])*u+(2*a[k]-5*b[k]+4*d[k]-e[k])*u*u+(3*b[k]-a[k]-3*d[k]+e[k])*u**3) for k in(0,1)))
    return o
def lock(c,p,w,H,n=16,seed=1,hi=(.30,),hw=.13,N=22,sh=1,gl=1,fly=0):
    """a lock of hair: p = its middle line, w = widths along it, H = (dark, base, light)"""
    N=int(N*1.7);n=int(n*1.35);P=sample(p,N);Wd=[max(.004,z[0]) for z in sample([(x,0) for x in w],N)];Q=[]
    for i in range(N+1):
        a,b=P[max(0,i-1)],P[min(N,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;Q.append((-(b[1]-a[1])/d,(b[0]-a[0])/d))
    L=[(P[i][0]+Q[i][0]*Wd[i]/2,P[i][1]+Q[i][1]*Wd[i]/2) for i in range(N+1)];R=[(P[i][0]-Q[i][0]*Wd[i]/2,P[i][1]-Q[i][1]*Wd[i]/2) for i in range(N+1)]
    c.new_path();[c.line_to(*z) for z in L];[c.line_to(*z) for z in R[::-1]];c.close_path();c.set_source_rgb(*mix(H[0],H[1],.55));c.fill()
    r=random.Random(seed);c.set_line_cap(1);c.set_line_join(1);mw=max(w)
    for s in range(n):
        v=(s+.5)/n*2-1+r.uniform(-.5,.5)/n;e=1-abs(v)**2.2;u=r.random();col=mix(mix(H[0],H[1],min(1,.10+.75*e+.35*(u-.4))),H[2],max(0,.30*e*(u-.5)));f=1+fly*r.uniform(0,1);z0=r.uniform(-.02,.02);pt=[(P[i][0]+Q[i][0]*Wd[i]/2*v*f,P[i][1]+Q[i][1]*Wd[i]/2*v*f) for i in range(N+1)]
        c.new_path();[c.line_to(*z) for z in pt];c.set_line_width(mw/n*1.35);c.set_source_rgba(*col,.62);c.stroke()
        for h in hi:   # the shine
            a=h+r.uniform(-.05,.05)+.05*v*v;ln=hw*r.uniform(.5,1.15);i0,i1=max(0,int((a-ln)*N)),min(N,int((a+ln)*N)+1)
            if i1-i0<2: continue
            for k_,al in((1,.10),(.75,.13),(.5,.16),(.25,.18)):
                m=(i0+i1)/2;j0,j1=int(m-(m-i0)*k_),int(math.ceil(m+(i1-m)*k_));c.new_path();[c.line_to(*z) for z in pt[j0:j1+1]];c.set_line_width(mw/n*.75);c.set_source_rgba(*H[2],al*gl*(.35+.65*e)*(.4+.6*u));c.stroke()
HER=dict(f=1,skin=(.985,.800,.690),shd=(.86,.52,.47),lit=(1,.93,.85),lip=(.86,.30,.36),eye=((.20,.34,.24),(.52,.70,.42)),hair=((.17,.06,.07),(.42,.17,.13),(.98,.62,.40)),ln=(.36,.12,.13))
HIM=dict(f=0,skin=(.660,.440,.325),shd=(.40,.20,.17),lit=(.93,.70,.52),lip=(.62,.31,.28),eye=((.20,.10,.05),(.62,.38,.17)),hair=((.035,.03,.05),(.10,.085,.12),(.52,.50,.66)),ln=(.17,.07,.07))
def eye(c,q,X,Y,P,look,lookv,op,near,t):
    """q=-1 left / 1 right on the screen; the outer corner is on the q side"""
    F=P['f'];w=(.255 if F else .225)*near;h=(.215 if F else .150)*op;h=max(.012,h);ln=mix(P['ln'],(.05,.02,.05),.55);up=.035 if F else .015
    inn=(X-q*w,Y+.035);out=(X+q*w,Y-up)
    def ball(): c.new_path();c.move_to(*inn);c.curve_to(X-q*w*.62,Y-h*1.05,X+q*w*.30,Y-h*1.42,out[0],out[1]);c.curve_to(X+q*w*.62,Y+h*.62,X-q*w*.25,Y+h*.86,*inn);c.close_path()
    soft(c,X,Y-.06,w*1.55,.26,P['shd'],.30)
    c.save();ball();c.set_source_rgb(*((.985,.965,.955) if F else (.95,.92,.90)));c.fill_preserve();c.clip()
    ix,iy=X+look*w*.36,Y-.006+lookv*.05;r=.168 if F else .134
    g=C.RadialGradient(ix,iy+r*.45,r*.05,ix,iy,r);e0,e1=P['eye'];g.add_color_stop_rgb(0,*mix(e1,(1,.95,.75),.35));g.add_color_stop_rgb(.45,*e1);g.add_color_stop_rgb(.86,*e0);g.add_color_stop_rgb(1,*mix(e0,(.03,.02,.04),.65));c.set_source(g);c.new_path();c.arc(ix,iy,r,0,7);c.fill()
    for k in range(18):
        a=k*.349;c.new_path();c.move_to(ix+math.cos(a)*r*.48,iy+math.sin(a)*r*.48);c.line_to(ix+math.cos(a)*r*.82,iy+math.sin(a)*r*.82);c.set_line_width(.010);c.set_source_rgba(*mix(e1,(1,.95,.8),.5),.30);c.stroke()
    c.new_path();c.arc(ix,iy,r*.46,0,7);c.set_source_rgb(.04,.02,.05);c.fill()
    soft(c,X,Y-h*1.05,w*1.2,h*.75+.02,(.16,.05,.10),.62)
    if op>.35:
        c.new_path();c.arc(ix-r*.36,iy-r*.40,r*.27,0,7);c.set_source_rgba(1,1,1,.96);c.fill();c.new_path();c.arc(ix+r*.40,iy+r*.42,r*.13,0,7);c.set_source_rgba(1,1,1,.75);c.fill()
    c.restore()
    # upper lashes: one shape that grows toward the outer corner
    th=.034 if F else .026;c.new_path();c.move_to(*inn);c.curve_to(X-q*w*.62,Y-h*1.05,X+q*w*.30,Y-h*1.42,out[0],out[1])
    if F: c.curve_to(out[0]+q*.03,out[1]-.01,out[0]+q*.07,out[1]-.045,out[0]+q*.105,out[1]-.095);c.curve_to(out[0]+q*.05,out[1]-.085,out[0]+q*.0,out[1]-.10,X+q*w*.72,Y-h*1.00-th*1.0)
    else: c.curve_to(out[0]+q*.02,out[1]-.01,out[0]+q*.025,out[1]-.03,X+q*w*.86,Y-h*.62-th)
    c.curve_to(X+q*w*.20,Y-h*1.40-th*.75,X-q*w*.55,Y-h*1.12-th*.35,*inn);c.close_path();c.set_source_rgb(*ln);c.fill()
    if F and op>.05:
        for a,l,b in((.55,.070,.035),(.74,.085,.055),(.90,.095,.075)): x=X+q*w*a;y=Y-h*(1.02-.62*max(0,a-.45)*1.5)-.012;c.new_path();c.move_to(x,y);c.curve_to(x+q*b*.3,y-l*.5,x+q*b*.8,y-l*.8,x+q*b*1.5,y-l);c.set_line_width(.013);c.set_line_cap(1);c.set_source_rgb(*ln);c.stroke()
    line(c,[(X+q*w*.98,Y+.01-up*.5),(X+q*w*.45,Y+h*.62),(X-q*w*.2,Y+h*.70)],.013,mix(P['shd'],ln,.45),.62)
    line(c,[(X-q*w*.80,Y-h*.95-.035),(X-q*w*.1,Y-h*1.18-.090),(X+q*w*.65,Y-h*.98-.080),(X+q*w*1.05,Y-.09)],.014,mix(P['shd'],ln,.40),.60)
def front(c,P,t,look=0,lookv=0,smile=.3,blush=0,lids=0,turn=0,brow=0,hair=1,bl=0,sway=0,rim=(1,.72,.46),rs=1):
    """a face from the front; turn -1..1 slides the features round the head"""
    F=P['f'];k=turn*.17;sk,sd,lt,ln=P['skin'],P['shd'],P['lit'],P['ln'];sx=lambda x,d=1:x+k*d*(1-min(1,abs(x))**2*.35)
    J=[(0,-1.22),(.60,-1.08),(.92,-.55),(.945,.05),(.885,.48),(.69,.93),(.33,1.29),(.10,1.405)] if F else [(0,-1.24),(.62,-1.10),(.95,-.55),(.965,.10),(.925,.60),(.80,1.03),(.44,1.44),(.17,1.535)]
    fp=[(x+k*max(0,y)*.42,y) for x,y in J]+[(-x+k*max(0,y)*.42,y) for x,y in J[:0:-1]]
    # ears
    for q in(-1,1):
        if F: continue
        x=q*.98-k*.35;c.save();c.translate(x-q*.03,.28);c.rotate(q*.10);shape(c,[(0,-.30),(q*.15,-.26),(q*.17,-.02),(q*.09,.24),(0,.30)],mix(sk,sd,.42));line(c,[(q*.03,-.16),(q*.10,-.14),(q*.09,.06)],.025,sd,.6);c.restore()
    c.new_path();cr(c,fp);g=C.LinearGradient(-1*rs,-.2,1*rs,.3);g.add_color_stop_rgb(0,*mix(sk,sd,.40));g.add_color_stop_rgb(.38,*sk);g.add_color_stop_rgb(1,*mix(sk,lt,.45));c.set_source(g);c.fill()
    c.save();c.new_path();cr(c,fp);c.clip()
    soft(c,-.95*rs,.75,.65,1.0,sd,.55);soft(c,0,1.62,1.0,.38,sd,.45);soft(c,sx(0),-.95,1.2,.50,sd,.60 if F else .45)
    for q in(-1,1): soft(c,sx(q*.55),.56,.52,.32,(.98,.40,.36) if F else (.78,.22,.16),(.14 if F else .07)+(.30 if F else .22)*blush);soft(c,sx(q*.60),.40,.22,.10,lt,.50 if F else .34,-q*.35)
    soft(c,sx(0),-.32,.36,.40,lt,.38);soft(c,sx(0,1.1),1.22,.20,.12,lt,.38);[line(c,[((rs*z[0]*1.0+k*max(0,z[1])*.42),z[1]) for z in J[1:]],w_,mix(rim,W1,.25),.13) for w_ in(.16,.12,.085,.055,.03)]
    if not F:   # a trimmed beard shadow
        bd=P['hair'][0];K=lambda x,y:(x+k*max(0,y)*.42,y)
        for q_ in range(9):
            z=q_*.020;c.new_path();cr(c,[K(-1.05,.42),K(-.90+z,.52+z),K(-.66+z,.90+z*1.3),K(-.36+z*.6,1.00+z*.6),K(-.24,1.24+z*.3),K(0,1.215+z*.6),K(.24,1.24+z*.3),K(.36-z*.6,1.00+z*.6),K(.66-z,.90+z*1.3),K(.90-z,.52+z),K(1.05,.42),K(1.0,1.8),K(-1.0,1.8)],k=.13);c.set_source_rgba(*bd,.075);c.fill()
            c.new_path();cr(c,[K(-.36+z*.6,1.03),K(-.27+z*.5,.90+z*.5),K(-.03,.875+z*.4),K(.03,.875+z*.4),K(.27-z*.5,.90+z*.5),K(.36-z*.6,1.03),K(.25,.975-z*.15),K(0,.955-z*.15),K(-.25,.975-z*.15)],k=.13);c.set_source_rgba(*bd,.065);c.fill()
    c.restore()
    # nose
    ny=.62 if F else .70;nx=sx(0,1.35);d=-rs;soft(c,nx+d*.10,.22,.10,.42,sd,.34 if F else .42);soft(c,nx-d*.015,.30,.045,.36,lt,.62);soft(c,nx,ny-.055,.075,.062,lt,.80);soft(c,nx+d*.05,ny+.05,.17,.075,sd,.72)
    for q in(-1,1): line(c,[(nx+q*(.045 if F else .06),ny+.035),(nx+q*(.075 if F else .095),ny+.018),(nx+q*(.105 if F else .14),ny+.030)],.020 if F else .024,mix(sd,ln,.55),.70)
    if not F: [line(c,[(nx+q*.150,ny-.055),(nx+q*.172,ny-.005),(nx+q*.140,ny+.040)],.016,mix(sd,ln,.4),.55) for q in(-1,1)]
    # lips
    my=.925 if F else 1.045;mx=sx(0,1.22);w=(.225 if F else .250)*(1+.16*max(0,smile));cu=smile*.075;lip=P['lip'];up=.062 if F else .040;lo=.090 if F else .068;op=max(0,smile-.55)*.20
    A_=(mx-w,my-cu);B_=(mx+w,my-cu);md=my+cu*.55
    if op>0: c.new_path();c.move_to(*A_);c.curve_to(mx-w*.5,md,mx+w*.5,md,*B_);c.curve_to(mx+w*.5,md+op*1.6,mx-w*.5,md+op*1.6,*A_);c.close_path();c.set_source_rgb(.98,.95,.93);c.fill()
    c.new_path();c.move_to(*A_);c.curve_to(mx-w*.55,my-up*.75,mx-w*.32,my-up*1.35,mx-.028,my-up*1.12);c.curve_to(mx-.01,my-up*.92,mx+.01,my-up*.92,mx+.028,my-up*1.12);c.curve_to(mx+w*.32,my-up*1.35,mx+w*.55,my-up*.75,*B_);c.curve_to(mx+w*.5,md,mx-w*.5,md,*A_);c.close_path();c.set_source_rgb(*mix(lip,sd,.28));c.fill()
    c.new_path();c.move_to(*A_);c.curve_to(mx-w*.5,md+op*1.6,mx+w*.5,md+op*1.6,*B_);c.curve_to(mx+w*.55,md+op*1.6+lo*1.25,mx-w*.55,md+op*1.6+lo*1.25,*A_);c.close_path();g=C.LinearGradient(0,md,0,md+op+lo);g.add_color_stop_rgb(0,*lip);g.add_color_stop_rgb(1,*mix(lip,lt,.35));c.set_source(g);c.fill()
    if op<=0: line(c,[A_,(mx-w*.45,md-.002),(mx,md+.008),(mx+w*.45,md-.002),B_],.020,mix(lip,(.18,.03,.06),.70),.85)
    soft(c,mx+rs*.05,md+op*1.6+lo*.42,.085,.026,W1,.75 if F else .28);soft(c,mx,my+lo+.11,.17,.055,sd,.60)
    for z in(A_,B_): soft(c,*z,.05,.045,sd,.55)
    # eyes and brows
    bk=1 if((t*.8+(.9 if F else 2.0))%3.4)>.13 else .05;ey=.115 if F else .13;op=bk*(.90 if F else 1)*(1-lids*.62)
    for q in(-1,1):
        near=1-.16*max(0,q*turn);X=sx(q*(.425 if F else .415),1.05);eye(c,q,X,ey,P,look,lookv,op,near,t);w=.27*near;by=ey-(.375 if F else .290)-brow*.05;b=mix(P['hair'][0],P['hair'][1],.55 if F else .15);z=.032 if F else .056
        def br(z,a):
            c.new_path();c.move_to(X-q*w*.90,by+.005+z*.2);c.curve_to(X-q*w*.4,by-.045-z*.7,X+q*w*.40,by-.085-z*.6,X+q*w*1.20,by+.030);c.curve_to(X+q*w*.55,by-.055+z*.55,X-q*w*.2,by-.015+z*.75,X-q*w*.88,by+.020+z*1.0);c.close_path();c.set_source_rgba(*b,a);c.fill()
        br(z*1.25,.22);br(z,.38);br(z*.72,.42)
    return fp
def her_hair_back(c,t,P,sway=0,ln=3.3):
    s=math.sin(t*1.25)*.06+sway;H=(mix(P['hair'][0],(0,0,.02),.35),mix(P['hair'][0],P['hair'][1],.45),mix(P['hair'][1],P['hair'][2],.35))
    for q in(-1,1):
        for i,(x0,x1,x2,w) in enumerate(((.15,1.02,1.00,.85),(.35,1.22,1.32,.62),(.05,.70,.55,.80))): lock(c,[(q*x0,-1.15),(q*x1,-.35),(q*(x1+.06),.7),(q*(x2+.12)+s*.5,1.6),(q*(x2-.10)+s,2.4),(q*(x2+.18)+s*1.4,ln),(q*(x2+.02)+s*1.5,ln+.6)],(.5,w,w*1.05,w*1.05,w*.95,w*.6,.02),H,18,i*3+q,(.42,),.16,26)
def her_hair_front(c,t,P,sway=0,ln=3.1,k=0):
    s=math.sin(t*1.25+.4)*.05+sway;H=P['hair'];px=.16+k*.7
    shape(c,[(px,-1.40),(.55,-1.45),(1.02,-1.02),(1.12,-.35),(.93,-.30),(.72,-.72),(px,-1.02),(-.60,-.74),(-.94,-.28),(-1.13,-.35),(-1.04,-1.0),(-.50,-1.44)],mix(H[0],H[1],.5))
    for q in(-1,1):
        T=[((.02,-1.30),(.62,-1.20),(1.03,-.60),(1.10,.10),(1.00,.80),(1.22+s*.6,1.50),(.98+s,2.25),(1.22+s*1.2,2.95),(1.02+s*1.4,ln+.45)),((.0,-1.36),(.50,-1.38),(1.06,-.88),(1.20,-.10),(1.16,.75),(1.44+s*.6,1.42),(1.22+s,2.1),(1.52+s*1.2,2.75),(1.34+s*1.4,ln+.2)),((.0,-1.12),(.40,-.92),(.74,-.52),(.96,-.02),(.99,.42),(.86+s*.3,.90),(.90+s*.4,1.25))]
        for i,(p,w,n) in enumerate(zip(T,((.10,.34,.38,.32,.36,.44,.38,.24,.01),(.08,.32,.38,.36,.42,.46,.40,.22,.01),(.08,.28,.26,.19,.16,.10,.01)),(20,18,14))):
            lock(c,[(px+(q*x-(px if j==0 else 0)*q*0) if j else px+q*x,y) for j,(x,y) in enumerate(p)] if 0 else [((px*(1-min(1,j/2.0)))+q*x,y) for j,(x,y) in enumerate(p)],w,H,n,i*5+q+9,(.20,.50,.78) if i<2 else (.34,),.085,34)
    r=random.Random(8)
    for i in range(9):   # a few loose hairs catch the light
        q=1 if i%2 else -1;a=r.uniform(.9,1.25);line(c,[(px+q*.1,-1.42),(q*a*.9,-1.15-r.random()*.2),(q*(a+.12),-.2),(q*(a+.15)+s,1.1),(q*(a+.3)+s,2.0+r.random())],.007,H[2],.30)
def his_hair(c,t,P,k=0):
    H=P['hair'];s=math.sin(t*1.3)*.015
    c.save();shape(c,[(-1.00,.16),(-1.045,-.45),(-.92,-1.02),(-.45,-1.42),(.2,-1.50),(.72,-1.28),(1.0,-.85),(1.045,-.35),(1.00,.16),(.945,-.10),(.90,-.48),(.72+k*.4,-.66),(.1+k,-.77),(-.50+k*.6,-.70),(-.87,-.44),(-.945,-.10)],mix(H[0],H[1],.35))
    for q in(-1,1): soft(c,q*.97,.02,.10,.42,H[0],.6)
    r=random.Random(5)
    for row,(y0,n,ln) in enumerate(((-1.10,8,.58),(-.98,10,.62),(-.88,11,.60),(-.80,12,.50))):
        for i in range(n):
            u=(i+.5)/n*2-1;x=u*(.92-.05*row)+k*.5*row;b=y0+.34*u*u*(1 if row else .8);d=.34+r.uniform(-.10,.12);z=ln*r.uniform(.85,1.15)
            lock(c,[(x-.10*u,b),(x+d*.10+u*.05,b-z*.45),(x+d*.55+u*.05+s,b-z*.72),(x+d*1.05+s,b-z*.52)],(.05,.24,.22,.02),H,9,row*20+i,(.50,),.15,12,gl=.8)
    c.restore()
def neck(c,P,w,y0,y1,k=0):
    sk,sd=P['skin'],P['shd'];F=P['f'];c.push_group();c.new_path();c.move_to(-w+k,y0);c.curve_to(-w*.92,y0+.4,-w*.96,y1-.45,-w*2.1,y1+.15);c.line_to(w*2.1,y1+.15);c.curve_to(w*.96,y1-.45,w*.92,y0+.4,w+k,y0);c.close_path();g=C.LinearGradient(-w,0,w,0);g.add_color_stop_rgb(0,*mix(sk,sd,.70));g.add_color_stop_rgb(1,*mix(sk,sd,.18));c.set_source(g);c.fill()
    soft(c,k*.5,y0+.22,w*1.5,.62,sd,.90)
    for q in(-1,1): line(c,[(q*w*.80+k*.6,y0+.55),(q*w*.52,y1-.35),(q*w*.18,y1+.05)],.05,sd,.16)
    c.pop_group_to_source();g=C.LinearGradient(0,y1-.75,0,y1+.05);g.add_color_stop_rgba(0,0,0,0,1);g.add_color_stop_rgba(1,0,0,0,0);c.mask(g)
def her_bust(c,t,P=HER,top=((.62,.20,.24),(.93,.42,.38),(1,.70,.56)),**a):
    k=a.get('turn',0)*.17;sw=a.get('sway',0);her_hair_back(c,t,P,sw);br=math.sin(t*1.9)*.015
    c.save();c.translate(0,br);sk,sd,lt=P['skin'],P['shd'],P['lit']
    S=[(-.30,1.55),(-.42,2.10),(-1.05,2.38),(-1.72,2.62),(-2.02,3.3),(-2.10,5.4),(2.10,5.4),(2.02,3.3),(1.72,2.62),(1.05,2.38),(.42,2.10),(.30,1.55)];c.new_path();cr(c,S);g=C.LinearGradient(-2,0,2,0);g.add_color_stop_rgb(0,*mix(sk,sd,.6));g.add_color_stop_rgb(.6,*sk);g.add_color_stop_rgb(1,*mix(sk,lt,.4));c.set_source(g);c.fill();neck(c,P,.36,1.0,2.42,k*.4)
    for q in(-1,1): line(c,[(q*.14,2.60),(q*.55,2.50),(q*1.15,2.47)],.035,sd,.50);soft(c,q*.60,2.60,.5,.09,sd,.35);soft(c,q*.75,2.43,.45,.05,lt,.6)
    T=[(-1.60,2.55),(-1.12,2.72),(-.55,2.98),(0,3.08),(.55,2.98),(1.12,2.72),(1.60,2.55),(2.02,3.1),(2.18,5.4),(-2.18,5.4),(-2.02,3.1)];c.new_path();cr(c,T);g=C.LinearGradient(-2,0,2,0);g.add_color_stop_rgb(0,*top[0]);g.add_color_stop_rgb(.55,*top[1]);g.add_color_stop_rgb(1,*top[2]);c.set_source(g);c.fill()
    c.save();c.new_path();cr(c,T);c.clip()
    for i in range(27): x=-2.1+i*.16;line(c,[(x*.75,2.4),(x*.92,3.2),(x,5.4)],.040,top[0],.20)   # ribbed knit
    soft(c,0,4.3,.5,1.2,top[0],.45);soft(c,-.75,3.75,.55,.6,top[2],.25);soft(c,.85,3.75,.6,.6,top[2],.40);c.restore()
    line(c,T[:7],.075,mix(top[1],top[2],.55),1);line(c,[(x,y+.075) for x,y in T[:7]],.022,top[0],.55)
    line(c,[(-.46,2.30),(-.20,2.62),(0,2.72),(.20,2.62),(.46,2.30)],.018,(1,.84,.50),.95);c.new_path();c.arc(0,2.78,.055,0,7);c.set_source_rgb(1,.86,.55);c.fill();c.restore()
    front(c,P,t,**a);her_hair_front(c,t,P,sw,k=k)
def his_bust(c,t,P=HIM,coat=((.10,.14,.34),(.24,.34,.70),(.52,.66,1)),**a):
    k=a.get('turn',0)*.17;br=math.sin(t*1.7+1)*.015;c.save();c.translate(0,br);sk,sd,lt=P['skin'],P['shd'],P['lit'];shape(c,[(-.5,1.9),(-1,2.3),(-1,3),(1,3),(1,2.3),(.5,1.9)],mix(sk,sd,.25));[line(c,[(q*.08,2.62),(q*.5,2.42),(q*.9,2.36)],.05,sd,.4) for q in(-1,1)];neck(c,P,.52,1.05,2.45,k*.4)
    tee=[(-.72,2.18),(-.42,2.55),(0,2.68),(.42,2.55),(.72,2.18),(1.2,3),(1.1,5.6),(-1.1,5.6),(-1.2,3)];c.new_path();cr(c,tee);g=C.LinearGradient(-1,0,1,0);g.add_color_stop_rgb(0,.66,.63,.72);g.add_color_stop_rgb(1,.99,.96,.94);c.set_source(g);c.fill();line(c,[(-.72,2.20),(-.42,2.57),(0,2.70),(.42,2.57),(.72,2.20)],.06,(.90,.87,.88),1);line(c,[(-.30,2.9),(-.1,3.4),(-.24,4.4)],.03,(.5,.47,.58),.35)
    for q in(-1,1):
        B=[(q*.62,1.98),(q*1.30,2.25),(q*2.15,2.55),(q*2.62,3.3),(q*2.72,5.6),(q*.50,5.6),(q*.62,3.9),(q*.98,2.75)];c.new_path();cr(c,B,k=.12);g=C.LinearGradient(-2.6,0,2.6,0);g.add_color_stop_rgb(0,*coat[0]);g.add_color_stop_rgb(.6,*coat[1]);g.add_color_stop_rgb(1,*mix(coat[1],coat[2],.6));c.set_source(g);c.fill()
        c.new_path();c.move_to(q*.60,1.98);c.line_to(q*1.02,2.12);c.line_to(q*1.42,2.98);c.line_to(q*1.18,3.10);c.line_to(q*1.30,3.32);c.line_to(q*.55,4.9);c.curve_to(q*.62,3.9,q*.90,2.9,q*.60,1.98);c.close_path();c.set_source_rgb(*mix(coat[0],coat[1],.55 if q<0 else .95));c.fill_preserve();c.set_line_width(.022);c.set_source_rgba(*coat[2],.45);c.stroke()
        soft(c,q*2.0,3.7,.35,1.3,coat[0],.5);line(c,[(q*1.95,3.1),(q*1.85,4.0),(q*1.95,5.4)],.03,coat[0],.6);line(c,[(q*1.25,2.27),(q*2.12,2.57),(q*2.56,3.2)],.04,coat[2],.75 if q>0 else .25)
    c.restore();front(c,P,t,**a);his_hair(c,t,P,k)
