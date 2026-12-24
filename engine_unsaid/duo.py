"""Whole-body couples, small on the screen, acting out little stories. Two looks: LOOK='stick' or 'drawn'.
who(c, P, x, gy, h, t, **pose) -> joints. Pose: look turn smile blush lids brow lean tilt hl hr (hands from the shoulder, in heights) walk (0..1 step phase, None = standing)"""
import math,cairocffi as C
import unsaid as U,people as Q,forms as F
from unsaid import ss,mix,glow,heart,txt,tw,rr,bpts,taper,GOLD,CREAM,INK
back=U.back
HER,HIM=Q.HER,Q.HIM
COR,BLU=(1.0,.50,.42),(.46,.62,1.0)
def feet(x,gy,h,walk,d,st,gap):
    if walk is None: return [(x-gap*h,gy),(x+gap*h,gy)],0
    o=[]
    for q in(0,.5):
        p=(walk+q)%1
        if p<.55: u=p/.55;o.append((x+d*(.5-u)*st*h,gy))
        else: u=(p-.55)/.45;o.append((x+d*(-.5+u)*st*h,gy-math.sin(u*math.pi)*.050*h))
    return o,abs(math.sin(walk*2*math.pi))*.012*h
def joints(x,gy,h,t,lean,tilt,hl,hr,sy,hy,bob):
    br=math.sin(t*1.8+x*.01)*.003*h;hip=(x,gy-hy*h-bob);L=(sy-hy)*h;sh=(x+math.sin(lean)*L,hip[1]-math.cos(lean)*L+br);sw=math.sin(t*1.4+x)*.006
    return hip,sh,hl or(-.055+sw,.300),hr or(.055+sw,.300)
def stick(c,P,x,gy,h,t,look=0,lookv=0,turn=0,smile=.3,blush=0,lids=0,brow=0,lean=0,tilt=0,hl=None,hr=None,walk=None,d=1,bl=1,br=-1,sway=0,shadow=1,**k):
    f=P['f'];col=COR if f else BLU;dk=mix(col,INK,.42);skin=(1,.955,.90);w=.030*h;(fa,fb),bob=feet(x,gy,h,walk,d,.24,.045);hip,sh,hl,hr=joints(x,gy,h,t,lean,tilt,hl,hr,.665,.375,bob);R=.130*h;ha=lean+tilt;hd=(sh[0]+math.sin(ha)*R*1.22,sh[1]-math.cos(ha)*R*1.22)
    if shadow: glow(c,x,gy+6,.26*h,(0,0,.05),.55,.14);glow(c,x,gy+4,.30*h,col,.16,.16)
    c.set_line_cap(1);c.set_line_join(1)
    def bone(p,q,l,b,cc,ww=w):
        o=bpts(p,q,l*h,b,.40);c.new_path();[c.line_to(*z) for z in o];c.set_line_width(ww);c.set_source_rgb(*cc);c.stroke();return o[-1]
    for ft,cc in((fa,dk),(fb,col)):
        e=bone((hip[0],hip[1]),(ft[0],ft[1]-w*.5),.196,-.35*d if walk is not None else(.12 if ft[0]<x else -.12),cc);c.new_path();c.move_to(*e);c.line_to(e[0]+.040*h*(d if walk is not None else(-1 if ft[0]<x else 1)),e[1]);c.set_line_width(w);c.set_source_rgb(*cc);c.stroke()
    s0=(sh[0],sh[1]+.040*h);bone(s0,(sh[0]+hl[0]*h,sh[1]+hl[1]*h),.165,bl,dk)
    if f:   # a ponytail that follows every move
        s=math.sin(t*2.0)*.05+sway;b=-1 if turn>=0 else 1;p=[(b*.55,-.62),(b*1.20,-.80),(b*1.62,-.10),(b*(1.40)+s,.75),(b*1.75+s*2,1.55)];c.save();c.translate(*hd);c.rotate(ha*.7);c.scale(R,R);P_=Q.sample(p,24)
        taper(c,P_,.30,.05,mix(col,(1,.8,.6),.12),wm=.62,vol=0);c.new_path();c.arc(b*.92,-.70,.15,0,7);c.set_source_rgb(*GOLD);c.fill();c.restore()
    c.new_path();c.move_to(*hip);c.line_to(sh[0],sh[1]);c.line_to(hd[0],hd[1]);c.set_line_width(w*1.06);c.set_source_rgb(*col);c.stroke()
    if f:   # the dress
        fw=math.sin(t*1.7)*.008*h+(math.sin(walk*12.57)*.016*h if walk is not None else 0)+sway*.10*h;y1=hip[1]+.105*h;c.new_path();c.move_to(sh[0]-.030*h,sh[1]+.030*h);c.curve_to(sh[0]-.040*h,sh[1]+.12*h,hip[0]-.035*h,hip[1]-.12*h,x-.125*h+fw,y1);c.curve_to(x-.05*h+fw,y1+.026*h,x+.05*h+fw,y1+.026*h,x+.125*h+fw,y1);c.curve_to(hip[0]+.035*h,hip[1]-.12*h,sh[0]+.040*h,sh[1]+.12*h,sh[0]+.030*h,sh[1]+.030*h);c.close_path()
        g=C.LinearGradient(x-.12*h,0,x+.12*h,0);g.add_color_stop_rgb(0,*mix(col,dk,.45));g.add_color_stop_rgb(1,*mix(col,(1,.85,.7),.30));c.set_source(g);c.fill_preserve();c.set_line_width(w*.45);c.set_source_rgb(*mix(col,(1,.85,.7),.18));c.stroke()
    else:   # a scarf in the wind
        v=math.sin(t*2.6)*.012*h;b=-1 if turn>=0 else 1;c.new_path();c.move_to(sh[0]-.040*h,sh[1]-.002*h);c.line_to(sh[0]+.040*h,sh[1]-.002*h);c.set_line_width(w*1.45);c.set_source_rgb(*GOLD);c.stroke();c.new_path();c.move_to(sh[0]+b*.030*h,sh[1]);c.curve_to(sh[0]+b*.07*h,sh[1]+.02*h,sh[0]+b*.085*h,sh[1]+.09*h+v,sh[0]+b*.130*h,sh[1]+.115*h+v);c.set_line_width(w*1.15);c.set_source_rgb(*mix(GOLD,INK,.18));c.stroke()
    c.save();c.translate(*hd);c.rotate(ha*.7);c.scale(R,R);c.new_path();c.arc(0,0,1,0,7);g=C.RadialGradient(.25,-.3,.1,0,0,1.05);g.add_color_stop_rgb(0,1,.99,.96);g.add_color_stop_rgb(.75,*skin);g.add_color_stop_rgb(1,*mix(skin,col,.32));c.set_source(g);c.fill_preserve();c.set_line_width(.12);c.set_source_rgb(*col);c.stroke()
    k_=turn*.30;c.save();c.new_path();c.arc(0,0,1.06,0,7);c.clip();c.new_path()
    if f: c.move_to(-1.1,.05);c.curve_to(-.95+k_*.3,-.35,-.35+k_,-.62,.05+k_,-.80);c.curve_to(.35+k_,-.62,.90+k_*.3,-.42,1.1,.0);c.line_to(1.1,-1.2);c.line_to(-1.1,-1.2)
    else: c.move_to(-1.1,-.12);c.curve_to(-.95,-.42,-.75+k_,-.40,-.55+k_,-.58);c.curve_to(-.10+k_,-.42,.40+k_,-.50,.72+k_*.6,-.74);c.curve_to(.85,-.5,1.0,-.35,1.1,-.12);c.line_to(1.1,-1.2);c.line_to(-1.1,-1.2)
    c.close_path();c.set_source_rgb(*mix(col,INK,.10));c.fill();c.restore()
    if not f: c.new_path();c.move_to(-.72,-.78);c.curve_to(-.55,-1.30,.25,-1.52,.98+math.sin(t*1.9)*.03,-1.20);c.curve_to(.80,-1.12,.92,-.95,.80,-.66);c.close_path();c.set_source_rgb(*mix(col,INK,.10));c.fill()
    F.face(c,t,x,look*.8+turn*.5,lookv,smile,brow,blush,lids,0,(.13,.08,.18),gap=.34,ew=.115,eh=.185,ey=.06,my=.44);c.restore()
    e=bone(s0,(sh[0]+hr[0]*h,sh[1]+hr[1]*h),.165,br,col)
    return dict(head=hd,top=hd[1]-R*1.25,R=R,sh=sh,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),heart=(sh[0],sh[1]+.10*h))
def drawn(c,P,x,gy,h,t,look=0,lookv=0,turn=0,smile=.3,blush=0,lids=0,brow=0,lean=0,tilt=0,hl=None,hr=None,walk=None,d=1,bl=1,br=-1,sway=0,shadow=1,**k):
    f=P['f'];sk,sd,lt=P['skin'],P['shd'],P['lit'];(fa,fb),bob=feet(x,gy,h,walk,d,.25,.036 if f else .050);hip,sh,hl,hr=joints(x,gy,h,t,lean,tilt,hl,hr,.775,.475,bob);u=.0655*h;ha=lean+tilt;q_=2.28 if f else 2.42;hd=(sh[0]+math.sin(ha)*u*q_,sh[1]-math.cos(ha)*u*q_)
    if shadow: glow(c,x,gy+6,.25*h,(0,0,.05),.62,.14)
    head=lambda fn,**a:(c.save(),c.translate(*hd),c.rotate(ha*.8),c.scale(u,u),fn(c,**a),c.restore())
    if f: head(Q.her_hair_back,t=t,P=P,sway=sway,ln=3.0)
    dress=((.60,.17,.23),(.93,.40,.37),(1,.68,.55));coat=((.10,.15,.36),(.25,.36,.72),(.54,.68,1));pants=(.12,.13,.24)
    for ft,z in((fa,1),(fb,0)):
        o=bpts((hip[0]+(-.030 if z else .030)*h*(1 if walk is None else .5),hip[1]),(ft[0],ft[1]-.034*h),.226*h,-.32*d if walk is not None else(.06 if z else -.06),.36);e=o[-1];dd=d if walk is not None else(-1 if z else 1)
        if f: taper(c,o,.066*h,.024*h,mix(sk,sd,.45 if z else .08),wm=.044*h)
        else: taper(c,o,.090*h,.050*h,mix(pants,(.3,.33,.5),0 if z else .16),wm=.066*h)
        c.save();c.translate(e[0],ft[1]);c.scale(dd*h,h);c.new_path()
        if f: c.move_to(-.018,-.040);c.curve_to(-.022,-.02,-.018,-.008,-.017,0);c.line_to(-.010,0);c.line_to(-.007,-.016);c.curve_to(.010,-.004,.020,0,.050,0);c.curve_to(.052,-.012,.030,-.018,.014,-.038);c.close_path();c.set_source_rgb(*mix((.96,.78,.50),INK,.28*z));c.fill()
        else: c.move_to(-.026,-.036);c.curve_to(-.032,-.02,-.030,-.006,-.028,0);c.line_to(.060,0);c.curve_to(.064,-.022,.034,-.024,.022,-.040);c.close_path();c.set_source_rgb(*mix((.95,.94,.97),INK,.28*z));c.fill()
        c.restore()
    s_=.066 if f else .098
    def arm(s,H,b,z):
        if abs(H[0])<.13 and H[1]>.25: H=(H[0]*.6+s*s_*.95,H[1]+.022)   # a relaxed arm hangs beside the body
        p=(sh[0]+s*s_*h,sh[1]+.018*h);o=bpts(p,(sh[0]+H[0]*h,sh[1]+H[1]*h),.158*h,b,.36);e=o[-1];ks=mix(sk,sd,.42 if z else .05)
        if f: taper(c,o,.040*h,.021*h,ks,wm=.031*h);taper(c,o,.052*h,.044*h,dress[0] if z else mix(dress[1],dress[2],.15),0,.40)
        else: taper(c,o,.064*h,.042*h,coat[0] if z else coat[1],0,.93,wm=.052*h)
        a=o[-3];an=math.atan2(e[1]-a[1],e[0]-a[0]);c.save();c.translate(*e);c.rotate(an);kk=(.0145 if f else .0195)*h;c.new_path();c.move_to(-kk*.6,-kk*.75);c.curve_to(kk*.6,-kk*1.15,kk*2.0,-kk*.9,kk*2.7,-kk*.15);c.curve_to(kk*2.3,kk*.75,kk*.8,kk*1.05,-kk*.6,kk*.75);c.close_path();c.set_source_rgb(*ks);c.fill();c.new_path();c.move_to(0,-kk*.5*b);c.curve_to(kk*.6,-kk*1.3*b,kk*1.1,-kk*1.45*b,kk*1.6,-kk*1.25*b);c.set_line_width(kk*.62);c.set_line_cap(1);c.set_source_rgb(*ks);c.stroke();c.restore();return e
    arm(-1,hl,bl,1);X=lambda v,y:(sh[0]+(hip[0]-sh[0])*min(1.4,max(0,(y-0)/.30))+v*h,sh[1]+y*h)
    if f:
        fw=math.sin(t*1.5)*.006+(math.sin(walk*12.57)*.014 if walk is not None else 0)+sway*.10;Q.shape(c,[X(-.070,.022),X(-.030,-.018),X(.030,-.018),X(.070,.022),X(.045,.10),X(-.045,.10)],mix(sk,sd,.12));c.save();c.translate(sh[0]-math.sin(ha)*0,sh[1]-2.28*u);c.scale(u,u);Q.neck(c,P,.33,1.0,2.45);c.restore()
        c.new_path();Q.cr(c,[X(-.082,.012),X(-.050,.050),X(0,.064),X(.050,.050),X(.082,.012),X(.082,.075),X(.060,.150),X(.050,.200),X(.074,.300),X(.105+fw,.420),X(.128+fw*1.6,.545),X(fw*1.6,.560),X(-.128+fw*1.6,.545),X(-.105+fw,.420),X(-.074,.300),X(-.050,.200),X(-.060,.150),X(-.082,.075)],k=.15)
        g=C.LinearGradient(x-.11*h,0,x+.12*h,0);g.add_color_stop_rgb(0,*dress[0]);g.add_color_stop_rgb(.55,*dress[1]);g.add_color_stop_rgb(1,*dress[2]);c.set_source(g);c.fill()
        for v in(-.7,-.25,.2,.65): Q.line(c,[X(v*.045,.215),X(v*.07,.34),X(v*.115+fw*1.4,.535)],.0045*h,dress[0],.42)
        Q.line(c,[X(-.050,.200),X(0,.212),X(.050,.200)],.013*h,mix(dress[0],INK,.15),1);Q.line(c,[X(-.080,.014),X(-.050,.050),X(0,.064),X(.050,.050),X(.080,.014)],.007*h,mix(dress[1],dress[2],.7),1);Q.soft(c,*X(.03,.11),.045*h,.05*h,dress[2],.4)
    else:
        c.save();c.translate(sh[0],sh[1]-2.42*u);c.scale(u,u);Q.shape(c,[(-.5,1.7),(-1,2.35),(-1,3),(1,3),(1,2.35),(.5,1.7)],mix(sk,sd,.25));Q.neck(c,P,.50,1.05,2.5);c.restore()
        Q.shape(c,[X(-.046,-.006),X(0,.024),X(.046,-.006),X(.060,.06),X(.055,.305),X(-.055,.305),X(-.060,.06)],(.95,.92,.93));Q.soft(c,*X(-.03,.18),.04*h,.14*h,(.5,.47,.6),.45)
        for q in(-1,1):
            c.new_path();Q.cr(c,[X(q*.038,-.016),X(q*.085,.002),X(q*.122,.035),X(q*.112,.13),X(q*.092,.22),X(q*.098,.345),X(q*.050,.352),X(q*.034,.24),X(q*.030,.15),X(q*.050,.06)],k=.13);g=C.LinearGradient(x-.12*h,0,x+.12*h,0);g.add_color_stop_rgb(0,*coat[0]);g.add_color_stop_rgb(.6,*coat[1]);g.add_color_stop_rgb(1,*mix(coat[1],coat[2],.55));c.set_source(g);c.fill()
            c.new_path();c.move_to(*X(q*.036,-.016));c.line_to(*X(q*.066,.004));c.line_to(*X(q*.080,.070));c.line_to(*X(q*.064,.078));c.line_to(*X(q*.070,.092));c.line_to(*X(q*.032,.175));c.close_path();c.set_source_rgb(*mix(coat[0],coat[1],.5 if q<0 else .9));c.fill_preserve();c.set_line_width(.0025*h);c.set_source_rgba(*coat[2],.5);c.stroke()
    a=dict(look=look,lookv=lookv,turn=turn,smile=smile,blush=blush,lids=lids,brow=brow,rs=1 if x<540 else -1);head(lambda c,**z:Q.front(c,P,t,**z),**a)
    if f: head(Q.her_hair_front,t=t,P=P,sway=sway,ln=2.7,k=turn*.17)
    else: head(Q.his_hair,t=t,P=P,k=turn*.17)
    e=arm(1,hr,br,0)
    return dict(head=hd,top=hd[1]-u*1.5,R=u*1.5,sh=sh,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),heart=(sh[0],sh[1]+.09*h))
LOOKS=dict(stick=stick,drawn=drawn)
# ---- the plain look: ink lines on white paper and one pale colour
LINE=(.17,.17,.21);ROSE=(.955,.745,.735);DEEP=(.86,.47,.47);SOFT=(.62,.62,.67)
def plain(c,P,x,gy,h,t,look=0,lookv=0,turn=0,smile=.3,blush=0,lids=0,brow=0,lean=0,tilt=0,hl=None,hr=None,walk=None,d=1,bl=1,br=-1,sway=0,shadow=1,**k):
    f=P['f'];w=.021*h;(fa,fb),bob=feet(x,gy,h,walk,d,.24,.042);hip,sh,hl,hr=joints(x,gy,h,t,lean,tilt,hl,hr,.665,.375,bob);R=.122*h;ha=lean+tilt;hd=(sh[0]+math.sin(ha)*R*1.28,sh[1]-math.cos(ha)*R*1.28);s0=(sh[0],sh[1]+.040*h)
    for H in(0,1):   # quiet arms hang close to the body
        z=(hl,hr)[H]
        z=mix(z,((-1,1)[H]*.055+z[0]*.8,.345),ss(.20,.28,z[1]))
        if H: hr=z
        else: hl=z
    if shadow: glow(c,x,gy+5,.20*h,(.2,.2,.3),.20,.10)
    c.set_line_cap(1);c.set_line_join(1)
    def bone(p,q,l,b,cc=LINE):
        o=bpts(p,q,l*h,b,.40);c.new_path();[c.line_to(*z) for z in o];c.set_line_width(w);c.set_source_rgb(*cc);c.stroke();return o[-1]
    for ft in(fa,fb):
        e=bone(hip,(ft[0],ft[1]-w*.5),.196,-.35*d if walk is not None else(.05 if ft[0]<x else -.05));c.new_path();c.move_to(*e);c.line_to(e[0]+.034*h*(d if walk is not None else(-1 if ft[0]<x else 1)),e[1]);c.set_line_width(w);c.set_source_rgb(*LINE);c.stroke()
    def hand(e): c.new_path();c.arc(*e,w*.86,0,7);c.set_source_rgb(*LINE);c.fill()
    el=bone(s0,(sh[0]+hl[0]*h,sh[1]+hl[1]*h),.165,bl);hand(el);c.new_path();c.move_to(*hip);c.line_to(*sh);c.line_to(*hd);c.set_line_width(w);c.stroke()
    if f:   # long plain hair behind, then the dress
        s=math.sin(t*1.6)*.03+sway*.6;c.save();c.translate(*hd);c.rotate(ha*.6);c.scale(R,R);c.new_path();c.move_to(0,-1.10);c.curve_to(1.0,-1.12,1.22,-.35,1.16,.35);c.curve_to(1.14,.85,1.22+s,1.10,1.16+s,1.50);c.curve_to(.6+s,1.66,-.6+s,1.66,-1.16+s,1.50);c.curve_to(-1.22+s,1.10,-1.14,.85,-1.16,.35);c.curve_to(-1.22,-.35,-1.0,-1.12,0,-1.10);c.close_path();c.set_source_rgb(*LINE);c.fill();c.restore()
        c.new_path();c.move_to(*sh);c.line_to(*hd);c.set_line_width(w*1.3);c.set_source_rgb(.99,.99,.985);c.stroke()
        fw=math.sin(t*1.7)*.007*h+(math.sin(walk*12.57)*.015*h if walk is not None else 0)+sway*.08*h;y1=hip[1]+.115*h;c.new_path();c.move_to(sh[0]-.026*h,sh[1]+.026*h);c.curve_to(sh[0]-.036*h,sh[1]+.12*h,hip[0]-.040*h,hip[1]-.10*h,x-.118*h+fw,y1);c.curve_to(x-.05*h+fw,y1+.020*h,x+.05*h+fw,y1+.020*h,x+.118*h+fw,y1);c.curve_to(hip[0]+.040*h,hip[1]-.10*h,sh[0]+.036*h,sh[1]+.12*h,sh[0]+.026*h,sh[1]+.026*h);c.close_path();c.set_source_rgb(*ROSE);c.fill_preserve();c.set_line_width(w*.72);c.set_source_rgb(*LINE);c.stroke()
    c.save();c.translate(*hd);c.rotate(ha*.6);c.scale(R,R);c.new_path();c.arc(0,0,1,0,7);c.set_source_rgb(1,1,1);c.fill();k_=turn*.28;c.save();c.new_path();c.arc(0,0,1.02,0,7);c.clip();c.new_path()
    if f: c.move_to(-1.2,.30);c.curve_to(-.95+k_*.2,-.20,-.45+k_,-.55,.02+k_,-.78);c.curve_to(.45+k_,-.55,.95+k_*.2,-.20,1.2,.30)
    else: c.move_to(-1.2,-.12);c.curve_to(-.92,-.20,-.88+k_*.4,-.45,-.70+k_*.6,-.56);c.curve_to(-.25+k_,-.64,.25+k_,-.64,.70+k_*.6,-.56);c.curve_to(.88+k_*.4,-.45,.92,-.20,1.2,-.12)
    c.line_to(1.2,-1.3);c.line_to(-1.2,-1.3);c.close_path();c.set_source_rgb(*LINE);c.fill();c.restore()
    c.new_path();c.arc(0,0,1,0,7);c.set_line_width(w/R);c.set_source_rgb(*LINE);c.stroke()
    F.face(c,t,x,look*.8+turn*.5,lookv,smile,brow,blush,lids,0,LINE,gap=.33,ew=.085,eh=.135,ey=.10,my=.40,cheek=DEEP,shine=0)
    if f:   # two small lashes
        for q in(-1,1): X_=q*.33+(look*.8+turn*.5)*.30*1.1;c.new_path();c.move_to(X_+q*.07,-.01+lookv*.1);c.line_to(X_+q*.17,-.09+lookv*.1);c.set_line_width(.05);c.set_source_rgb(*LINE);c.stroke()
    c.restore();e=bone(s0,(sh[0]+hr[0]*h,sh[1]+hr[1]*h),.165,br);hand(e)
    return dict(head=hd,top=hd[1]-R*1.1,R=R,sh=sh,hand=e,handl=el,heart=(sh[0],sh[1]+.10*h))
LOOKS['plain']=plain
