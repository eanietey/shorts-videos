"""Relationship-psychology film engine: two drawn people, one glowing thread, feelings shown as light.
story json -> narration, music, sound effects, captions, film.
python3 unsaid.py voice | stills [t t] | full OUT.mp4 | cover OUT.png     (STORY=stories/x.json)"""
import cairocffi as C, numpy as np, cv2, json, math, sys, os, subprocess, random
W,H,FPS=1080,1920,30
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a)))) if b!=a else float(x>=a)
def back(a,b,x):
    u=min(1,max(0,(x-a)/(b-a)));return 1+2.4*(u-1)**3+1.4*(u-1)**2
mix=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*u
GOLD=(1.0,.80,.44); CREAM=(1.0,.965,.91); INK=(.09,.08,.15)
A=dict(col=(.96,.47,.40),dk=(.72,.28,.27),skin=(.97,.79,.66),hair=(.23,.12,.14),h='bob',key='a')
B=dict(col=(.47,.60,.98),dk=(.28,.37,.72),skin=(.66,.45,.34),hair=(.10,.08,.12),h='tuft',key='b')
G=lambda i:dict(col=[(.56,.58,.68),(.50,.53,.64),(.61,.62,.71)][i%3],dk=(.36,.38,.48),skin=[(.72,.72,.79),(.66,.66,.74),(.76,.75,.81)][i%3],hair=(.30,.31,.40),h=['bob','tuft','cap'][i%3],key='g%d'%i)
SKY={'hook':((.075,.07,.20),(.33,.19,.42),(.93,.50,.42)),'leak':((.05,.05,.15),(.13,.12,.32),(.30,.20,.45)),'gaze':((.04,.15,.24),(.08,.31,.40),(.42,.56,.52)),'near':((.13,.09,.27),(.36,.20,.46),(.83,.47,.50)),'mirror':((.04,.10,.27),(.13,.25,.52),(.46,.53,.80)),'words':((.16,.07,.16),(.46,.18,.26),(.95,.56,.36)),'wall':((.03,.05,.13),(.09,.13,.27),(.20,.24,.42)),'crowd':((.10,.10,.17),(.23,.23,.35),(.42,.40,.52)),'sign':((.17,.11,.31),(.62,.31,.44),(1.0,.70,.48))}
# ---------------------------------------------------------------- drawing helpers
def glow(c,x,y,r,col,a,sy=1):
    if a<=.003 or r<=1:return
    c.save();c.translate(x,y);c.scale(1,sy);g=C.RadialGradient(0,0,0,0,0,r)
    for k in range(7):
        u=k/6;g.add_color_stop_rgba(u,*col,a*(1-u)**2.3)
    c.set_source(g);c.arc(0,0,r,0,7);c.fill();c.restore()
def rr(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-1.5708,0);c.arc(x+w-r,y+h-r,r,0,1.5708);c.arc(x+r,y+h-r,r,1.5708,3.1416);c.arc(x+r,y+r,r,3.1416,4.7124);c.close_path()
def heart(c,x,y,s,col,a=1,line=0):
    c.new_path();c.move_to(x,y+s*.55);c.curve_to(x-s*1.05,y-s*.12,x-s*.55,y-s*.82,x,y-s*.28);c.curve_to(x+s*.55,y-s*.82,x+s*1.05,y-s*.12,x,y+s*.55);c.close_path();c.set_source_rgba(*col,a)
    if line: c.set_line_width(line);c.set_line_join(1);c.stroke()
    else: c.fill()
def txt(c,s,x,y,size,col,a=1,face='Uns Serif',al='c',sh=0):
    c.select_font_face(face);c.set_font_size(size);w=c.text_extents(s)[4];x0=x-w/2 if al=='c' else x
    if sh: c.set_source_rgba(0,0,0,sh*a);c.move_to(x0+1,y+3);c.show_text(s)
    c.set_source_rgba(*col,a);c.move_to(x0,y);c.show_text(s);c.new_path();return w
def tw(c,s,size,face='Uns Serif'):
    c.select_font_face(face);c.set_font_size(size);return c.text_extents(s)[4]
def thread(c,p,q,sag,a,t,n=1.0,col=GOLD,wob=1):   # our signature: a line of light between two hearts; n = how much of it is drawn
    if a<=.01 or n<=.01:return
    pts=[]
    for i in range(int(40*n)+1):
        u=i/40;x=p[0]+(q[0]-p[0])*u;y=p[1]+(q[1]-p[1])*u+sag*4*u*(1-u)+wob*7*math.sin(u*9+t*2.2)*math.sin(u*math.pi);pts.append((x,y))
    c.set_line_cap(1);c.set_line_join(1)
    for w,k in((30,.07),(15,.14),(6,.55),(2.6,1)):
        c.new_path()
        for i,z in enumerate(pts):(c.line_to if i else c.move_to)(*z)
        c.set_line_width(w);c.set_source_rgba(*(CREAM if w<3 else col),a*k);c.stroke()
    if n>=1:
        u=(t*.33)%1;i=int(u*39);glow(c,*pts[i],34,CREAM,.75*a*math.sin(u*math.pi))
    else: glow(c,*pts[-1],44,CREAM,.9*a)
def ik(p,q,l,bend):
    dx,dy=q[0]-p[0],q[1]-p[1];d=min(math.hypot(dx,dy),2*l*.999) or 1;f=math.atan2(dy,dx);h=math.sqrt(max(0,l*l-d*d/4));e=(p[0]+math.cos(f)*d,p[1]+math.sin(f)*d)
    return (p[0]+math.cos(f)*d/2-math.sin(f)*h*bend,p[1]+math.sin(f)*d/2+math.cos(f)*h*bend),e
def limb(c,p,q,l,bend,w,col):
    m,e=ik(p,q,l,bend);k=(2*m[0]-(p[0]+e[0])/2,2*m[1]-(p[1]+e[1])/2);k=mix(m,k,.62)
    c.new_path();c.move_to(*p);c.curve_to(p[0]+(k[0]-p[0])*.67,p[1]+(k[1]-p[1])*.67,e[0]+(k[0]-e[0])*.67,e[1]+(k[1]-e[1])*.67,*e);c.set_line_width(w);c.set_line_cap(1);c.set_source_rgb(*col);c.stroke();return e
def person(c,x,gy,h,P,t,lean=0,tilt=0,look=0,lookv=0,smile=.3,brow=0,blush=0,hl=None,hr=None,fl=-.05,fr=.05,drop=0,glowh=0,sit=0,shade=0,lids=0,shadow=1,mouth_o=0,face=1,bl=1,br=-1):
    """hl/hr: hands from the shoulder, in heights (+x right, +y down). glowh: light of the heart. look -1..1. sit 0..1"""
    r=.108*h;w=.050*h;bre=math.sin(t*1.9+x*.01)*.0035*h;col=mix(P['col'],(.10,.10,.18),shade);dk=mix(P['dk'],(.07,.07,.14),shade);sk=mix(P['skin'],(.16,.15,.24),shade*.85);hrc=mix(P['hair'],(.05,.05,.1),shade*.5)
    if shadow: glow(c,x+(.10*h if sit else 0),gy+4,.24*h*(1+.3*sit),(0,0,.04),.62*shadow,.14)
    hip=(x,gy-(.405-.165*sit)*h+drop*h);nk=(hip[0]+math.sin(lean)*.335*h,hip[1]-math.cos(lean)*.335*h+bre);sh=(nk[0]-math.sin(lean)*.030*h,nk[1]+.040*h);ha=lean+tilt;hd=(nk[0]+math.sin(ha)*r*1.18,nk[1]-math.cos(ha)*r*1.18)
    hl=hl or (-.075+.01*math.sin(t*1.3),.334);hr=hr or (.075+.01*math.sin(t*1.3+1),.334)
    # back limbs
    kb=1 if look<0 else -1
    if sit: fl,fr=(.20,.25) if sit>0 else (fl,fr)
    limb(c,(hip[0]-.012*h,hip[1]),(x+fl*h,gy-.018*h),.2055*h,-1 if sit else (.6 if fl<0 else -.6)*.5,w*.92,dk)
    limb(c,(sh[0]-.030*h,sh[1]),(sh[0]+hl[0]*h,sh[1]+hl[1]*h),.170*h,bl,w*.74,dk)
    limb(c,(hip[0]+.012*h,hip[1]),(x+fr*h,gy-.018*h),.2055*h,-1 if sit else (.6 if fr<0 else -.6)*.5,w*.92,col)
    # torso: a soft tapered shape
    nx,ny=math.cos(lean),math.sin(lean);a1=.050*h;a2=.036*h
    c.new_path();c.move_to(nk[0]-nx*a1*.55,nk[1]-ny*a1*.55);c.curve_to(nk[0]-nx*a1*1.5,nk[1]+.03*h,hip[0]-nx*a2*1.3,hip[1]-.12*h,hip[0]-nx*a2,hip[1]);c.arc_negative(hip[0],hip[1],a2,math.pi+lean,lean);c.curve_to(hip[0]+nx*a2*1.3,hip[1]-.12*h,nk[0]+nx*a1*1.5,nk[1]+.03*h,nk[0]+nx*a1*.55,nk[1]+ny*a1*.55);c.close_path()
    g=C.LinearGradient(nk[0]-a1,0,nk[0]+a1*1.2,0);g.add_color_stop_rgb(0,*mix(col,dk,.45));g.add_color_stop_rgb(1,*col);c.set_source(g);c.fill()
    c.new_path();c.move_to(nk[0],nk[1]+.01*h);c.line_to(hd[0],hd[1]);c.set_line_width(w*.7);c.set_source_rgb(*mix(sk,INK,.18));c.stroke()
    hp=(nk[0]-math.sin(lean)*.10*h+.004*h,nk[1]+.10*h)
    if glowh>0:
        b=1+.09*max(0,math.sin(t*5.2))**6;glow(c,*hp,.20*h*b,GOLD,.55*glowh);heart(c,hp[0],hp[1],.040*h*b,CREAM,min(1,glowh))
    # head
    c.save();c.translate(*hd);c.rotate(ha*.8)
    if P['h']=='bob':
        c.new_path();c.arc(0,-r*.06,r*1.13,math.pi*.98,math.pi*2.02);c.curve_to(r*1.22,r*.55,r*1.10,r*1.02,r*.78,r*1.06);c.line_to(-r*.78,r*1.06);c.curve_to(-r*1.10,r*1.02,-r*1.22,r*.55,-r*1.12,-r*.02);c.close_path();c.set_source_rgb(*hrc);c.fill()
    c.arc(0,0,r,0,7);g=C.RadialGradient(-r*.3,-r*.4,r*.1,0,0,r*1.1);g.add_color_stop_rgb(0,*mix(sk,(1,1,1),.16));g.add_color_stop_rgb(1,*mix(sk,INK,.12));c.set_source(g);c.fill()
    lk=look*r*.34
    if P['h']=='bob': c.save();c.arc(0,0,r*1.01,0,7);c.clip();c.new_path();c.move_to(-r*1.2,-r*.05);c.curve_to(-r*.75,-r*.42,-r*.2+lk,-r*.62,r*.15+lk,-r*.70);c.curve_to(r*.45,-r*.55,r*.85,-r*.35,r*1.2,-r*.02);c.line_to(r*1.2,-r*1.3);c.line_to(-r*1.2,-r*1.3);c.close_path();c.set_source_rgb(*hrc);c.fill();c.restore()
    elif P['h']=='tuft': c.save();c.new_path();c.move_to(-r*1.03,-r*.02);c.curve_to(-r*1.25,-r*.9,-r*.55,-r*1.42,r*.18,-r*1.30);c.curve_to(r*.85,-r*1.38,r*1.18,-r*.75,r*1.02,-r*.10);c.curve_to(r*.85,-r*.48,r*.55,-r*.60,r*.15+lk*.6,-r*.58);c.curve_to(-r*.35,-r*.55,-r*.80,-r*.45,-r*1.03,-r*.02);c.close_path();c.set_source_rgb(*hrc);c.fill();c.restore()
    else: c.save();c.arc(0,0,r*1.05,math.pi*1.05,math.pi*1.95);c.close_path();c.set_source_rgb(*hrc);c.fill();c.restore()
    if face:
        ik_=mix(INK,(.05,.05,.1),shade);bl=1 if ((t*.9+x*.0037)%3.1)>.13 else .08
        ey=r*.10+lookv*r*.20;ex=r*.36
        if blush>0:
            for q in(-1,1): glow(c,q*r*.55+lk*1.1,r*.40,r*.34,(1,.32,.34),.72*blush)
        for q in(-1,1):
            X=q*ex+lk*1.25;op=bl*(1-lids);c.save();c.translate(X,ey);c.scale(1,max(.08,op));c.arc(0,0,r*.118,0,7);c.restore();c.set_source_rgb(*ik_);c.fill()
            if op>.5:c.arc(X+r*.04,ey-r*.045,r*.036,0,7);c.set_source_rgba(1,1,1,.9);c.fill()
            c.new_path();c.move_to(X-r*.16,ey-r*(.30-brow*.10*q*-1)+(-q*brow*r*.07));c.line_to(X+r*.16,ey-r*.30-(-q*brow*r*.07));c.set_line_width(r*.062);c.set_line_cap(1);c.set_source_rgba(*ik_,.85);c.stroke()
        my=r*.52+lookv*r*.08;mx=lk*1.35;mw=r*(.20+.05*abs(smile))
        if mouth_o>0: c.save();c.translate(mx,my+r*.03);c.scale(1,1.15);c.arc(0,0,r*.10*mouth_o,0,7);c.restore();c.set_source_rgb(*ik_);c.fill()
        else: c.new_path();c.move_to(mx-mw,my-smile*r*.06);c.curve_to(mx-mw*.45,my+smile*r*.22,mx+mw*.45,my+smile*r*.22,mx+mw,my-smile*r*.06);c.set_line_width(r*.075);c.set_source_rgb(*ik_);c.stroke()
    c.restore()
    e=limb(c,(sh[0]+.030*h,sh[1]),(sh[0]+hr[0]*h,sh[1]+hr[1]*h),.170*h,br,w*.74,mix(col,(1,1,1),.05))
    for z in(e,):c.arc(z[0],z[1],w*.42,0,7);c.set_source_rgb(*sk);c.fill()
    return dict(heart=hp,head=hd,r=r,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),sh=sh)
def bubble(c,x,y,rows,size,fill,col,a,tail=0,face='Uns Sans',s=1):
    if a<=.01:return
    wd=max(tw(c,r,size,face) for r in rows);lh=size*1.22;bw,bh=wd+size*1.5,lh*len(rows)+size*.95;s=max(.02,s)
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-bw/2,-bh,bw,bh,min(44,bh/2.4));c.set_source_rgba(*fill,a);c.fill();c.new_path();c.move_to(tail-16,-6);c.line_to(tail+18,-6);c.line_to(tail+(22 if tail>0 else -22),30);c.close_path();c.fill()
    for i,r in enumerate(rows): txt(c,r,0,-bh+size*1.24+i*lh,size,col,a,face)
    c.restore()
def floor(c,y,col=(1,1,1),a=.10):
    g=C.LinearGradient(0,y,0,y+330);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.rectangle(-300,y,W+600,330);c.fill()
GY=1390
# ---------------------------------------------------------------- scenes: f(c,u,t,at,d)  u = seconds in scene, at(i) = start of line i (at(-1) = end of last), d = length
SC={}
def hook(c,u,t,at,d):
    floor(c,GY,GOLD,.16);k=at(1);turn=ss(k-.05,k+.45,u)
    glow(c,540,GY-60,620,(1,.6,.42),.30)
    pull=ss(0,.75,u);seek=ss(.15,1.0,u)
    a=person(c,262,GY,690,A,t,look=.75-.2*turn,smile=.25,tilt=.05,hl=(-.06,.31),hr=(.10,.30),glowh=.0)
    # B hides a glowing heart behind the back and looks away
    b=person(c,800,GY,690,B,t,look=mix(-.9,.9,ss(1.0,1.5,u)),lookv=-.5*ss(1.0,1.5,u),smile=mix(.35,-.05,turn),blush=.95*ss(.3,1,u),lean=.03,tilt=.05,hl=(.10,.19),hr=(.135,.17),lids=.35*turn)
    hx,hy=b['sh'][0]+.150*690,b['sh'][1]+.18*690;p=1+.10*max(0,math.sin(t*5.4))**4
    glow(c,hx,hy,185*p,GOLD,.80);heart(c,hx,hy,46*p,CREAM);heart(c,hx,hy,46*p,GOLD,.9,5)
    thread(c,(hx,hy),(a['heart'][0]+14,a['heart'][1]),150,1,t,n=ss(-.45,1.15,u))
    if u>1.1: glow(c,*a['heart'],70,GOLD,.45*ss(1.1,1.5,u))
SC['hook']=hook
def leak(c,u,t,at,d):   # a heart walled in, light finds the cracks
    cx,cy=540,985;B0=ss(0,.9,u);op=ss(1.2,2.9,u);p=1+.07*max(0,math.sin(t*5.2))**5
    glow(c,cx,cy,300+430*op,GOLD,.35+.40*op);heart(c,cx,cy,118*p,CREAM);heart(c,cx,cy,118*p,GOLD,.55,9)
    rnd=random.Random(4);bw,bh=132,70;n=0
    for r in range(8):
        for q in range(6):
            X=cx-3*bw+q*bw+(bw/2 if r%2 else 0)+bw*.25;Y=cy+4*bh-r*bh-bh/2;n+=1;dl=(r*6+q)*.013;e=back(dl,dl+.32,u)
            if e<=.02: continue
            hide=rnd.random();ds=math.hypot(X-cx,(Y-cy)*1.1);away=(hide<(.80 if ds<175 else .16))*op;ox=(X-cx)*.20*away;oy=(Y-cy)*.20*away
            c.save();c.translate(X+ox,Y+oy-(1-min(1,e))*260);c.rotate((hide-.13)*1.4*away);rr(c,-bw/2+4,-bh/2+4,bw-8,bh-8,12);sh=.92+.16*rnd.random();c.set_source_rgba(.24*sh,.23*sh,.45*sh,min(1,e)*(1-.72*away));c.fill_preserve();c.set_source_rgba(1,.82,.55,.10+.26*op);c.set_line_width(3);c.stroke();c.restore()
    if op>0:
        for i in range(9):
            an=i*.70+.3;ln=(250+90*(i%3))*op;x0,y0=cx+math.cos(an)*130,cy+math.sin(an)*110
            g=C.LinearGradient(x0,y0,x0+math.cos(an)*ln,y0+math.sin(an)*ln);g.add_color_stop_rgba(0,*GOLD,.50*op);g.add_color_stop_rgba(1,*GOLD,0);c.set_source(g);c.new_path();c.move_to(x0,y0);c.line_to(x0+math.cos(an-.07)*ln,y0+math.sin(an-.07)*ln);c.line_to(x0+math.cos(an+.07)*ln,y0+math.sin(an+.07)*ln);c.close_path();c.fill()
SC['leak']=leak
def table(c,x,y,w,col=(.10,.13,.22)):
    rr(c,x-w/2,y,w,22,11);c.set_source_rgb(*col);c.fill();c.set_line_width(16);c.set_line_cap(1);c.new_path();c.move_to(x,y+18);c.line_to(x,GY-8);c.stroke();c.new_path();c.move_to(x-w*.24,GY-6);c.line_to(x+w*.24,GY-6);c.stroke()
def cup(c,x,y,s,col=(.97,.93,.86),st=1,t=0):
    if st:
        for i in(-1,1):
            c.new_path();c.move_to(x+i*s*.2,y-s*1.05)
            for k in range(1,9): c.line_to(x+i*s*.2+math.sin(k*.8+t*2.4+i)*s*.13,y-s*(1.05+k*.13))
            c.set_line_width(s*.07);c.set_source_rgba(1,1,1,.22);c.stroke()
    c.arc(x+s*.42,y-s*.45,s*.24,-1.5,1.6);c.set_line_width(s*.13);c.set_source_rgb(*col);c.stroke();c.new_path();c.move_to(x-s*.45,y-s*.9);c.line_to(x+s*.45,y-s*.9);c.curve_to(x+s*.42,y-s*.1,x+s*.25,y,x,y);c.curve_to(x-s*.25,y,x-s*.42,y-s*.1,x-s*.45,y-s*.9);c.close_path();c.set_source_rgb(*col);c.fill()
def chairs(c,x,s,col=(.17,.13,.26),f=1):
    c.set_source_rgb(*col);c.set_line_width(15);c.set_line_cap(1)
    c.new_path();c.move_to(x-f*52,GY-300);c.line_to(x-f*46,GY-6);c.move_to(x-f*48,GY-150);c.line_to(x+f*50,GY-150);c.line_to(x+f*54,GY-6);c.stroke()
def gaze(c,u,t,at,d):
    floor(c,GY,(.8,1,.95),.12);k=at(0)+.75;aw=at(0)+1.75;L2=at(1)
    up=ss(k,k+.32,u);sn=ss(aw-.45,aw-.18,u);z=ss(L2-.1,L2+1.0,u)-ss(d-.5,d,u)*0
    c.save();c.translate(540,900);s=1+.55*z;c.scale(s,s);c.translate(-540-245*z,-900+20*z)
    again=ss(L2+.55,L2+.95,u)*(1-ss(L2+2.35,L2+2.6,u))
    lk=mix(-1,.95,sn)*(1-again)+(-1)*again
    a=person(c,262,GY,650,A,t,look=mix(-.35,.9,up)*(1-again*.9)-again*.35,lookv=mix(.9,-.05,up)*(1-again)+again*.8,smile=.15+.2*up,tilt=mix(.10,0,up),hl=(.05,.21),hr=(.135,.185),bl=1,br=1)
    # a small book in A's hands
    bx,by=262+92,a['sh'][1]+.185*650;c.save();c.translate(bx,by);c.rotate(-.12);rr(c,-58,-46,54,84,6);c.set_source_rgb(.93,.86,.74);c.fill();rr(c,-2,-46,54,84,6);c.set_source_rgb(.99,.94,.84);c.fill();c.restore()
    b=person(c,820,GY,650,B,t,look=lk,lookv=-.35*sn*(1-again),smile=.30-.25*sn*(1-again),blush=ss(aw-.2,aw+.4,u),mouth_o=0,tilt=.03+.05*sn,hl=(-.02,.28),hr=mix((.08,.33),(.055,-.085),sn*(1-again)),br=mix(-1.0,1.0,sn*(1-again)))
    v=ss(.05,.5,u)*(1-sn)+again*.9   # the look itself, as a beam of light
    if v>.02:
        ex,ey=b['head'][0]-34,b['head'][1]+8;tx,ty=a['head'][0]+60,a['head'][1]+10;g=C.LinearGradient(ex,ey,tx,ty);g.add_color_stop_rgba(0,*GOLD,.62*v);g.add_color_stop_rgba(1,*GOLD,.16*v);c.set_source(g);c.new_path();c.move_to(ex,ey-8);c.line_to(tx,ty-92);c.line_to(tx,ty+92);c.line_to(ex,ey+8);c.close_path();c.fill()
        glow(c,tx-40,ty,150,GOLD,.30*v)
    if sn>0 and u<aw+1.0:   # little lines of being startled
        q=ss(aw-.45,aw-.2,u)*(1-ss(aw+.3,aw+.9,u))
        for i in(-1,0,1): an=-1.57+i*.5;x0,y0=b['head'][0]+math.cos(an)*98,b['head'][1]+math.sin(an)*98;c.new_path();c.move_to(x0,y0);c.line_to(x0+math.cos(an)*30,y0+math.sin(an)*30);c.set_line_width(8);c.set_source_rgba(*CREAM,q);c.stroke()
    if z>0: glow(c,*b['heart'],120,GOLD,.5*z);heart(c,*b['heart'],24*(1+.12*max(0,math.sin(t*6))**4),CREAM,z)
    c.restore()
SC['gaze']=gaze
def near(c,u,t,at,d):
    floor(c,GY,GOLD,.13);k=at(1);X=[165,345,525,705,885]
    for i,x in enumerate(X): chairs(c,x,1)
    j=[k-.05,k+1.05,k+2.55];pos=4.0;hop=0
    for q in j:
        e=ss(q,q+.55,u);pos-=e*(1 if q!=j[-1] else 1);
        if 0<e<1: hop=math.sin(e*math.pi)
    x=X[0]+(X[4]-X[0])*pos/4;gone=ss(j[2]+.2,j[2]+.9,u)
    a=person(c,X[0]+4,GY,640,A,t,look=.25+.6*gone,lookv=.35*(1-gone),smile=.15+.35*gone,sit=1,hl=(.10,.235),hr=(.14,.235),blush=.5*gone)
    b=person(c,x,GY,640,B,t,look=mix(.5,-.9,ss(0,.6,u)) if hop==0 else -.9,lookv=-.35 if (u<k) else 0,smile=.25+.25*gone,sit=1-hop,drop=-.10*hop,hl=(.05,.235),hr=(.10,.235),blush=.75*ss(k,k+2,u),glowh=.35+.5*gone,lean=-.05*gone)
    if u>.1:   # the distance between them, measured in light
        y=GY-640*.24-370+20;x0,x1=a['heart'][0]+48,b['heart'][0]-48;al=ss(.1,.6,u)
        thread(c,(x0,a['heart'][1]),(x1,b['heart'][1]),(x1-x0)*.10,al*(.45+.55*gone),t)
        for q in range(int((x1-x0)/46)+1): c.arc(x0+q*46,GY+62,6,0,7);c.set_source_rgba(1,1,1,.55*al);c.fill()
SC['near']=near
def mirror(c,u,t,at,d):
    floor(c,GY,(.7,.82,1),.14);k=at(1);w=ss(0,.5,u)
    g=C.LinearGradient(0,520,0,GY);g.add_color_stop_rgba(0,1,1,1,0);g.add_color_stop_rgba(.5,1,1,1,.50*w);g.add_color_stop_rgba(1,1,1,1,.05);c.set_source(g);c.rectangle(538,520,4,GY-520);c.fill();glow(c,540,980,260,(.75,.86,1),.22*w,1.7)
    def pose(v):   # v = time for that person
        ln=ss(k+.05,k+.6,v);cu=ss(k+1.95,k+2.5,v)-ss(k+4.6,k+5.1,v);hd=ss(k+4.2,k+4.7,v)
        return ln,cu,hd
    for P,x,s,dl in((A,300,1,0),(B,780,-1,.42)):
        ln,cu,hd=pose(u-dl);rest=(s*.105,.225);sip=(s*.085,-.045);h=mix(rest,sip,cu)
        other=(-s*.03,.33);kw=dict(lean=s*.15*ln,tilt=s*(.02+.10*hd),look=s*.8,smile=.28+.15*ln,blush=(.6 if P is B else .25)*ln)
        if s>0: o=person(c,x,GY,660,P,t,hl=other,hr=h,br=1,**kw);hp=o['hand']
        else: o=person(c,x,GY,660,P,t,hl=h,hr=(.03,.33),bl=-1,**kw);hp=(o['sh'][0]+h[0]*660,o['sh'][1]+h[1]*660)
        cup(c,hp[0]+s*6,hp[1]+22,50,GOLD if P is A else (.80,.87,1),1-cu,t)
        # their shadows on the floor lean closer than they do
        c.save();c.translate(x,GY+6);c.transform(C.Matrix(1,0,s*(.10+.36*ln),.42,0,0));c.push_group();c.set_source_rgb(.02,.05,.20);rr(c,-26,0,52,430,26);c.fill();rr(c,-44,180,88,230,40);c.fill();c.arc(0,478,74,0,7);c.fill();c.pop_group_to_source();c.paint_with_alpha(.40);c.restore()
SC['mirror']=mirror
def words(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k=at(1);l3=at(2);wal=ss(l3-.15,l3+.45,u);c.save();c.translate(-430*wal,0)
    q2=k+2.05;tk=ss(l3-.35,l3+.55,u)
    ax=262-300*wal*0;a=person(c,ax,GY,650,A,t,look=.8,smile=mix(-.05,.55,ss(q2+1.2,q2+1.9,u)),brow=.25*ss(q2+.8,q2+1.4,u)*(1-wal),blush=.55*ss(q2+1.2,q2+1.9,u),hl=(-.05,.33),hr=(.06,.33))
    # someone else asks the usual question and drifts off
    ga=ss(k-.1,k+.3,u)*(1-ss(q2-.45,q2-.05,u))
    if ga>.01:
        c.push_group();person(c,760+130*ss(q2-.5,q2,u),GY,630,G(1),t,look=-.7,smile=.2,shadow=.5);bubble(c,640,700,["how was your day?"],46,(.62,.60,.68),(.20,.18,.28),1,40,s=back(k+.6,k+.95,u));c.pop_group_to_source();c.paint_with_alpha(ga)
    ba=ss(q2-.35,q2+.05,u);bx=mix(1000,775,ba)+(290*wal)
    st=wal*math.sin(t*6.5)
    if ba>.01:
        jar=(.125,.17);b=person(c,bx,GY,650,B,t,look=mix(-.85,.75,wal),smile=.35,lean=mix(-.05,.06,wal),blush=.65,glowh=.5*(1-wal),hl=(-.05,.33),hr=mix((.08,.33),jar,wal),br=mix(-1.0,1.0,ss(.2,.7,wal)),fl=-.05-.07*st,fr=.05+.07*st)
        if wal>0:   # a lantern full of A's words
            hx,hy=b['hand'];glow(c,hx,hy+70,230,GOLD,.75*wal);rr(c,hx-50,hy+16,100,122,26);c.set_source_rgba(1,.86,.58,.30*wal);c.fill_preserve();c.set_source_rgba(1,.93,.78,.95*wal);c.set_line_width(6);c.stroke();c.arc(hx,hy+14,26,3.14,6.28);c.stroke()
            for i in range(5): yy=hy+34+i*20;ww=[58,40,62,34,50][i]*ss(l3+.1*i,l3+.35+.1*i,u);c.set_line_width(7);c.set_line_cap(1);c.new_path();c.move_to(hx-ww/2,yy);c.line_to(hx+ww/2,yy);c.set_source_rgba(1,.98,.9,.95*wal);c.stroke()
        s=back(q2+.05,q2+.45,u)*(1-.85*tk)
        if u>q2+.05 and tk<.98:
            X,Y=mix(560,bx+90,tk),mix(772,1010,tk);bubble(c,X,Y,["did your sister","ever call you back?"],47,GOLD,(.30,.13,.12),1-ss(.7,1,tk),70,s=max(.05,s))
    c.restore()
SC['words']=words
def wall(c,u,t,at,d):
    floor(c,GY,(.6,.7,1),.10);g0=at(0)+1.0;k=at(1);see=ss(k+1.35,k+2.6,u);up=ss(g0,g0+.95,u)
    pan=-150*see;c.save();c.translate(pan,0)
    near_=1-ss(g0-.1,g0+.5,u);ax,bx=400,mix(790,620,near_)
    beat=1+.10*max(0,math.sin(t*5.6))**4
    if see>0: glow(c,bx,980,520,GOLD,.55*see)
    a=person(c,ax,GY,660,A,t,look=.85,smile=mix(.35,-.32,up),brow=.5*up,hl=(-.05,.30),hr=mix((.15,.17),(.06,.33),up),br=mix(1.0,-1.0,ss(.3,.7,up)),tilt=-.03*up,shade=.10*up)
    b=person(c,bx,GY,660,B,t,look=mix(-.85,.7,ss(g0-.1,g0+.35,u))*(1-see*1.55),lookv=.35*see,smile=mix(.35,-.15,up)*(1-see)+(-.22)*see,brow=.5*see,blush=.5*near_+.9*see,hl=mix((-.13,.17),(.02,.17),up),bl=mix(-1.0,1.0,ss(.2,.6,up)),hr=mix((.06,.33),(.045,.15),up),lids=.15*up,glowh=mix(.55,.12,up)*(1-see)+1.0*see)
    if see>0: glow(c,*b['heart'],210*beat,GOLD,.75*see);heart(c,*b['heart'],40*beat,CREAM,see)
    if near_>.02: thread(c,a['heart'],b['heart'],26,near_,t)
    X=594;bw,bh=104,66;rnd=random.Random(8)   # the wall, seen edge-on
    for r in range(12):
        e=back(g0+.05+r*.055,g0+.33+r*.055,u)
        if e<=.02: continue
        o=(r%2)*22-11;sh=.9+.2*rnd.random();rr(c,X-bw/2+o,GY-(r+1)*bh+4+(1-min(1,e))*-120,bw,bh-7,11);c.set_source_rgba(.25*sh,.29*sh,.48*sh,min(1,e));c.fill_preserve();c.set_source_rgba(1,.85,.6,.10+.25*see);c.set_line_width(3);c.stroke()
    c.restore()
SC['wall']=wall
def crowd(c,u,t,at,d):
    floor(c,GY,(1,1,1),.09);k=at(1);only=k+1.75+.45;lit=ss(only-.1,only+.55,u);kind=at(0)+1.75
    c.save();z=ss(k-.1,k+.5,u)
    xs=[150,340,740,930]
    pt=lambda u:sum(ss(kind+i*.42,kind+.3+i*.42,u) for i in range(4))
    for i,x in enumerate(xs):
        person(c,x+(-90 if x<540 else 90)*z*1.0,GY-120+(i%2)*26,520,G(i),t,look=.6 if x<540 else -.6,smile=.35*ss(kind+i*.42,kind+.4+i*.42,u),shade=.25*lit,shadow=.4)
    if u<k+.1:   # one small light, and small kindness for everyone
        o=1-ss(k-.35,k+.05,u);b=person(c,540,GY,650,B,t,look=[-.8,-.4,.4,.8][min(3,int(max(0,(u-kind)/.42)))] if u>kind else 0,smile=.3,shade=.38,hl=(-.16,.02) if u>kind and (u-kind)<.84 else None,hr=(.16,.02) if u>kind+.84 else None)
        q=ss(.35,.7,u)*(1-ss(kind-.3,kind,u));glow(c,540,560,90,GOLD,.6*q);c.arc(540,560,14,0,7);c.set_source_rgba(*CREAM,q);c.fill()
        for i,x in enumerate(xs):
            e=ss(kind+i*.42,kind+.38+i*.42,u)
            if 0<e: heart(c,mix(540,x,e),mix(b['sh'][1]+10,GY-120-560,e)-60*math.sin(e*3.14),16,(.80,.80,.88),o*(1-ss(.8,1,e)*.2))
    else:
        o=ss(k+.05,k+.5,u);ax,bx=mix(330,390,lit),mix(760,690,lit)
        if lit>0: glow(c,540,1020,720,GOLD,.62*lit)
        a=person(c,ax,GY,680,A,t,look=.85,smile=mix(.05,.6,lit),shade=.38*(1-lit),blush=.7*lit,glowh=lit,hr=mix((.06,.33),(.17,.17),lit),br=mix(-1.0,1.0,ss(.3,.7,lit)),hl=(-.05,.33),lean=.04*lit)
        b=person(c,bx,GY,680,B,t,look=mix(.75,-.9,ss(only-.25,only+.1,u)),smile=mix(.05,.6,lit),shade=.42*(1-lit),blush=.8*lit,glowh=lit,hl=mix((-.05,.33),(-.17,.17),lit),bl=mix(1.0,-1.0,ss(.3,.7,lit)),hr=(.05,.33),lean=-.04*lit)
        thread(c,a['heart'],b['heart'],60,lit,t,n=ss(only,only+.6,u))
    c.restore()
SC['crowd']=crowd
def sign(c,u,t,at,d):   # the same ending on every film
    c.save();c.translate(0,-105);floor(c,GY,(1,.9,.7),.22);glow(c,540,GY-20,760,(1,.80,.55),.55);i=ss(0,.5,u)
    a=person(c,470,GY,600,A,t,look=-.55,lookv=-.25,smile=.45,sit=0,lean=.05,tilt=-.03,glowh=ss(at(1)-.1,at(1)+.4,u),blush=.3,hr=(.05,.31))
    b=person(c,610,GY,600,B,t,look=.55,lookv=-.25,smile=.45,lean=-.05,tilt=.03,glowh=ss(at(1)-.1,at(1)+.4,u),blush=.3,hl=(-.05,.31))
    n=ss(at(0)-.2,at(1)+.7,u);p=[]   # the thread draws one line around both of them
    for q in range(int(90*n)+1):
        an=-1.5708+q/90*6.2832;p.append((540+math.cos(an)*330,1080+math.sin(an)*370*(1+.0*math.sin(an))))
    c.set_line_cap(1)
    for w,k in((26,.10),(9,.35),(4,1)):
        c.new_path()
        for j,z in enumerate(p):(c.line_to if j else c.move_to)(*z)
        c.set_line_width(w);c.set_source_rgba(*(CREAM if w<5 else GOLD),k);c.stroke()
    if 0<n<1: glow(c,*p[-1],60,CREAM,.95)
    c.restore()
    for i,(s,y) in enumerate((('Understand people.',352),('Understand yourself.',446))):
        e=ss(at(i)-.08,at(i)+.4,u);txt(c,s,540,y+(1-e)*16,86,CREAM,e,sh=.25)
    f=at(2);e=back(f-.05,f+.4,u);on=ss(f+.72,f+.9,u);pr=1-.07*max(0,1-abs(u-f-.76)/.12)
    if u>f-.05:
        c.save();c.translate(540,1452);c.scale(max(.02,e*pr),max(.02,e*pr));rr(c,-205,-52,410,104,52);c.set_source_rgba(*mix(CREAM,(.26,.13,.27),on),1);c.fill();txt(c,'Following' if on>.5 else 'Follow for more',0,17,48,mix((.26,.13,.27),CREAM,on),1,'Uns Sans');c.restore()
SC['sign']=sign
# ---------------------------------------------------------------- story and timing
SP=os.environ.get('STORY',HERE+'/stories/001_five_signs.json');ST=json.load(open(SP));LN=[(i,l) for i,s in enumerate(ST['scenes']) for l in s['lines']]
def load():
    global T,END,CUT,AT,CAP,NB
    j=json.load(open('t.json'));T=j['T'];END=j['end'];CUT=[];n=0;AT=[]
    for s in ST['scenes']: CUT.append(0 if n==0 else T[n][0]-.30);n+=len(s['lines'])
    CUT.append(END+1);n=0
    for i,s in enumerate(ST['scenes']): AT.append(lambda q,n=n,k=len(s['lines']),z=CUT[i]:(T[n+k-1][1] if q==-1 else T[n+min(q,k-1)][0])-z);n+=len(s['lines'])
    CAP=[]
    for i,((a,b),(si,l)) in enumerate(zip(T,LN)):
        L=[len(x.replace('*',''))+4*x.rstrip('*').endswith(('.','?','…')) for x in l['cap']];tot=sum(L);p=0;G_=[]
        k=0
        while k<len(l['cap']):   # two rows at a time
            m=2 if k+1<len(l['cap']) and not (l['cap'][k].rstrip('*').endswith(('.','?')) and len(l['cap'])-k>2 and len(l['cap'][k])>14) else 1
            G_.append((a+(b-a)*p/tot,a+(b-a)*(p+sum(L[k:k+m]))/tot,l['cap'][k:k+m],L[k:k+m]));p+=sum(L[k:k+m]);k+=m
        CAP+=G_
    CAP=[(a,b,r,L,min(CAP[i+1][0]-.19 if i+1<len(CAP) else b+.6,b+.55)) for i,(a,b,r,L) in enumerate(CAP)]
    NB=[(CUT[i],s['n']) for i,s in enumerate(ST['scenes']) if s.get('n')]
def caption(c,t):
    for a,b,rows,L,off in CAP:
        if t<a-.1 or t>off+.09: continue
        out=1-ss(off,off+.09,t);tot=sum(L);p=0;size=84;lh=100;y0=(372 if len(rows)>1 else 422)
        for k,r in enumerate(rows):
            ws=r.split(' ');sz=size;full=lambda z:sum(tw(c,w.replace('*',''),z) for w in ws)+z*.25*(len(ws)-1)
            if full(sz)>880: sz*=880/full(sz)
            x=540-full(sz)/2;acc=0
            for w in ws:
                q=w.replace('*','');wd=tw(c,q,sz);st=a+(b-a)*(p+acc)/tot;e=ss(st-.10,st+.10,t);acc+=len(q)+1;hi=w.startswith('*')
                pop=1+.10*max(0,1-abs(t-st-.05)/.13)*(1 if hi else 0);y=y0+k*lh+(1-e)*18
                c.save();c.translate(x+wd/2,y);c.scale(pop,pop);txt(c,q,0,0,sz,GOLD if hi else CREAM,e*out,sh=.45);c.restore();x+=wd+sz*.25
            p+=L[k]
def beads(c,t):   # five lights on a thread: how far we are
    if not NB: return
    a=ss(NB[0][0],NB[0][0]+.5,t)*(1-ss(CUT[-2]-.1,CUT[-2]+.2,t))
    if a<=.01:return
    x0,x1,y=300,780,226;c.set_line_cap(1);c.set_line_width(4);c.new_path();c.move_to(x0,y);c.line_to(x1,y);c.set_source_rgba(1,1,1,.22*a);c.stroke()
    n=0;pr=0
    for i,(s,k) in enumerate(NB): pr=max(pr,(i+ss(s+.1,s+.6,t)-1)/(len(NB)-1)*(t>s) if i else 0)
    c.new_path();c.move_to(x0,y);c.line_to(x0+(x1-x0)*max(0,pr),y);c.set_source_rgba(*GOLD,.95*a);c.stroke()
    for i,(s,k) in enumerate(NB):
        x=x0+(x1-x0)*i/(len(NB)-1);on=ss(s+.25,s+.5,t);cur=on*(1-(ss(NB[i+1][0],NB[i+1][0]+.4,t) if i+1<len(NB) else ss(CUT[-3],CUT[-3]+.3,t)));r=13+19*cur
        glow(c,x,y,60,GOLD,.55*on*a);c.arc(x,y,r,0,7);c.set_source_rgba(*mix((.55,.55,.68),GOLD,on),a);c.fill()
        if cur>.3: txt(c,str(k),x,y+13,38*cur,(.20,.12,.22),a*cur,'Uns Sans')
def title(c,t):   # the hook, readable in the very first frame
    o=1-ss(T[1][0]-.30,T[1][0]-.08,t)
    if o<=0:return
    y=330;w=(tw(c,'5',240),);txt(c,'5 subtle signs',540,y,122,CREAM,o,sh=.4);txt(c,'someone secretly',540,y+112,92,CREAM,o,sh=.4);p=1+.02*math.sin(t*4);c.save();c.translate(540,y+232);c.scale(p,p);txt(c,'has feelings for you',0,0,98,GOLD,o,'Uns Ital',sh=.4);c.restore()
yy=np.linspace(0,1,H)[:,None];_r=np.random.default_rng(2);GR=[_r.normal(0,1.6,(H,W,1)).astype(np.float32) for _ in range(4)]
def sky(cs):
    a,b,d=[np.array(q[::-1]) for q in cs];u=np.where(yy<.55,yy/.55,(yy-.55)/.45);g=np.where(yy<.55,a+(b-a)*(u*u*(3-2*u)),b+(d-b)*(u*u));return g
def frame(n,ui=1):
    t=n/FPS;k=max(i for i in range(len(ST['scenes'])) if t>=CUT[i]);sc=ST['scenes'];u=t-CUT[k];X=.42;e=ss(0,X,u) if k else 1
    key=lambda i:SKY[sc[i]['type']]
    cs=[list(q) for q in key(k)]
    warm=0
    if sc[k]['type']=='crowd': o=AT[k](1)+2.15;warm=ss(o,o+.7,u);cs=[mix(tuple(p),tuple(q),warm*.85) for p,q in zip(cs,SKY['sign'])]
    if sc[k]['type']=='wall': o=AT[k](1)+1.35;warm=ss(o,o+1.3,u);cs=[mix(tuple(p),tuple(q),warm*.55) for p,q in zip(cs,SKY['words'])]
    if e<1:
        pv=key(k-1)
        if sc[k-1]['type']=='crowd': pv=[mix(p,q,.85) for p,q in zip(pv,SKY['sign'])]
        if sc[k-1]['type']=='wall': pv=[mix(p,q,.55) for p,q in zip(pv,SKY['words'])]
        cs=[mix(tuple(p),tuple(q),e) for p,q in zip(pv,cs)]
    g=np.repeat((sky(cs)*255)[:,None,:].astype(np.float32),W,1)+GR[n%4];buf=np.dstack([np.clip(g,0,255).astype(np.uint8),np.full((H,W),255,np.uint8)]).copy()
    s=C.ImageSurface.create_for_data(memoryview(buf).cast('B'),C.FORMAT_RGB24,W,H) if False else C.ImageSurface(C.FORMAT_RGB24,W,H);np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:]=buf;s.mark_dirty();c=C.Context(s)
    def draw(i,a,dx=0,dy=0,z=1):
        c.save();c.push_group();c.translate(540+dx,960+dy);d=CUT[i+1]-CUT[i];uu=t-CUT[i];q=z*(1+.022*uu/max(1,d)*(sc[i]['type']!='sign'));c.scale(q,q);c.translate(-540,-960);Z=1.10 if sc[i]['type'] in('hook','gaze','mirror','words','wall') else 1.0;c.translate(540,GY);c.scale(Z,Z);c.translate(-540,-GY);SC[sc[i]['type']](c,uu,t,AT[i],d);c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
    if e<1:
        m=k%3
        if m==0: draw(k-1,1-ss(0,.7,e),0,0,1+.35*e);draw(k,ss(.3,1,e),0,0,.82+.18*e)
        elif m==1: draw(k-1,1-ss(.2,.9,e),-W*.75*e);draw(k,ss(.1,.8,e),W*.75*(1-e))
        else: draw(k-1,1-ss(.2,.9,e),0,-H*.32*e);draw(k,ss(.1,.8,e),0,H*.32*(1-e))
    else: draw(k,1)
    for i in range(16):
        x=(i*197+t*(7+i%5*3))%1180-50;y=(i*331-t*(16+i%4*7))%1500+140;glow(c,x,y,9+i%4*5,CREAM,.20+.14*math.sin(t*1.1+i))
    if sc[k].get('src') and ui: txt(c,sc[k]['src'],540,1512 if sc[k]['type']=='near' else 1470,30,CREAM,.62*ss(.5,1,u)*(1-(ss(AT[k](1)-.3,AT[k](1),u) if sc[k]['type'] in('gaze','mirror') else ss(CUT[k+1]-.3,CUT[k+1],t))),'Uns Sans')
    if ui: title(c,t);beads(c,t);caption(c,t)
    s.flush();r=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3];fd=1-ss(END-.35,END-.02,t);return (r*fd).astype(np.uint8) if fd<1 else r.copy()
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','ultrafast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(frame(n).tobytes())
    p.stdin.close();assert p.wait()==0
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'stills'
    if m=='voice': import sound;sound.make(ST,LN)
    elif m=='stills':
        load();ts=[float(x) for x in sys.argv[2:]] or [(a+b)/2 for a,b in T];q=[cv2.resize(frame(min(int(x*30),int(END*30)-1)),(324,576),interpolation=cv2.INTER_AREA) for x in ts]
        while len(q)%6: q.append(q[0]*0)
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(q[i:i+6]) for i in range(0,len(q),6)]))
    elif m=='cover': load();cv2.imwrite(sys.argv[2],frame(int(float(sys.argv[3] if len(sys.argv)>3 else 1.9)*30)))
    elif m=='part': load();part(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif m=='full':
        load();N=int(END*30);k=max(1,os.cpu_count() or 2);e=[N*i//k for i in range(k+1)];ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'part',str(e[i]),str(e[i+1]),f'p{i}.mp4']) for i in range(k)];assert all(p.wait()==0 for p in ps)
        open('l.txt','w').write(''.join(f'file p{i}.mp4\n' for i in range(k)));subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-i','l.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True)
