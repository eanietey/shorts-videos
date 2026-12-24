# The channel's look since 2026-12-24: stick couple, ink lines on white paper, one pale colour. Runs inside unsaid.py's own space (STYLE=night gives the old look).
# Scenes are drawn as always; every colour is turned into ink, white, light grey or the one rose, shapes get an ink outline, light becomes nothing.
PAPER=(.992,.990,.984);INKL=(.17,.17,.21);ROSE=(.955,.745,.735);DEEP=(.86,.47,.47);SOFT=(.62,.62,.67);PALE=(.925,.925,.93)
_RC=C
class _Grad:
    def __init__(s,*a): s.p=[]
    def add_color_stop_rgb(s,u,r,g,b): s.p.append((r,g,b,1))
    def add_color_stop_rgba(s,u,r,g,b,a): s.p.append((r,g,b,a))
    def mean(s): return tuple(sum(q[k] for q in s.p)/len(s.p) for k in range(4)) if s.p else (0,0,0,0)
class _CC:   # cairo, with gradients that only remember their colours
    LinearGradient=RadialGradient=_Grad
    def __getattr__(s,k): return getattr(_RC,k)
C=_CC()
def _kind(r,g,b):
    m,n=max(r,g,b),min(r,g,b);s=(m-n)/m if m else 0
    if (r,g,b) in(INKL,ROSE,DEEP,SOFT,PALE,PAPER): return 'own'
    if s>.24 and r>=g>=b*.80 and r>b and m>.58: return 'warm'
    if m<.155: return 'ink'
    if m>.80 and s<.24: return 'white'
    return 'mid'
class Ink:
    def __init__(s,c): s.__dict__.update(c=c,col=(0,0,0,1),st=[],raw=False)
    def __getattr__(s,k): return getattr(s.c,k)
    def save(s): s.st.append((s.col,s.raw));s.c.save()
    def restore(s): s.col,s.raw=s.st.pop();s.c.restore()
    def set_source_rgb(s,r,g,b): s.col=(r,g,b,1);s.raw=False
    def set_source_rgba(s,r,g,b,a=1): s.col=(r,g,b,a);s.raw=False
    def set_source(s,p):
        if isinstance(p,_Grad): s.col=p.mean();s.raw=False
        else: s.c.set_source(p);s.raw=True
    def pop_group_to_source(s): s.c.pop_group_to_source();s.raw=True
    def push_group(s): s.st.append((s.col,s.raw));s.c.push_group()
    def pop_group(s): s.col,s.raw=s.st.pop();return s.c.pop_group()
    def pop_group_to_source(s): s.st.pop();s.c.pop_group_to_source();s.raw=True
    def _f(s):
        r,g,b,a=s.col;k=_kind(r,g,b);v=max(r,g,b);q={'own':(r,g,b),'warm':ROSE,'ink':INKL,'white':(1,1,1)}.get(k) or ((1,1,1) if v<.45 else PALE);return q,a,k
    def _s(s):
        r,g,b,a=s.col;k=_kind(r,g,b);return ((r,g,b) if k=='own' else DEEP if k=='warm' else INKL if a>.5 else SOFT),a
    def fill_preserve(s):
        if s.raw: return s.c.fill_preserve()
        q,a,k=s._f();x0,y0,x1,y1=s.c.fill_extents();m=s.c.get_matrix();z=math.hypot(m[0],m[1]) or 1;w,h=(x1-x0)*z,(y1-y0)*z
        if a<.30 and min(w,h)>90: return   # veils of light and shade
        if a>.45 and k in('white','mid') and min(w,h)<=17 and max(w,h)>=60: q=INKL if k=='mid' else SOFT   # poles, legs, shelves
        s.c.set_source_rgba(*q,a);s.c.fill_preserve()
        if a>.45 and k!='own' and q!=INKL and min(w,h)>17 and w<1070:
            s.c.save();s.c.set_line_width(min(5.5,1.6+min(w,h)*.045)/z);s.c.set_line_join(1);s.c.set_source_rgba(*INKL,a);s.c.stroke_preserve();s.c.restore()
    def fill(s): s.fill_preserve();s.c.new_path()
    def stroke_preserve(s):
        if not s.raw: q,a=s._s();s.c.set_source_rgba(*q,a)
        s.c.stroke_preserve()
    def stroke(s): s.stroke_preserve();s.c.new_path()
    def paint(s):
        if not s.raw:
            q,a,k=s._f()
            if a<.35: return
            s.c.set_source_rgba(*mix(q,(1,1,1),.35),a)
        s.c.paint()
    def paint_with_alpha(s,a):
        if not s.raw: s.c.set_source_rgba(*s._f()[0],s.col[3])
        s.c.paint_with_alpha(a)
    def show_text(s,t):
        if not s.raw:
            r,g,b,a=s.col;k=_kind(r,g,b);s.c.set_source_rgba(*((r,g,b) if k=='own' else DEEP if k=='warm' else INKL),a)
        s.c.show_text(t)
def glow(c,x,y,r,col,a,sy=1): pass
def floor(c,y,col=None,a=.1): c.save();c.set_source_rgb(*INKL);c.new_path();c.rectangle(-300,y,W+600,4.5);c.fill();c.restore()
def heart(c,x,y,s,col,a=1,line=0):
    c.new_path();c.move_to(x,y+s*.55);c.curve_to(x-s*1.05,y-s*.12,x-s*.55,y-s*.82,x,y-s*.28);c.curve_to(x+s*.55,y-s*.82,x+s*1.05,y-s*.12,x,y+s*.55);c.close_path();k=_kind(*col);cold=k=='mid'
    if line: c.set_source_rgba(*(SOFT if cold else DEEP),a);c.set_line_width(max(4,line*.7));c.set_line_join(1);c.stroke()
    else: c.set_source_rgba(*(SOFT if cold else ROSE if s>80 else DEEP),a);c.fill()
def txt(c,s,x,y,size,col,a=1,face='Uns Serif',al='c',sh=0):
    c.select_font_face(face);c.set_font_size(size);w=c.text_extents(s)[4];c.set_source_rgba(*col,a);c.move_to(x-w/2 if al=='c' else x,y);c.show_text(s);c.new_path();return w
def thread(c,p,q,sag,a,t,n=1.0,col=GOLD,wob=1):   # the thread between two hearts: one thin rose line
    if a<=.01 or n<=.01:return
    P=[(p[0]+(q[0]-p[0])*i/40,p[1]+(q[1]-p[1])*i/40+sag*4*(i/40)*(1-i/40)+wob*7*math.sin(i/40*9+t*2.2)*math.sin(i/40*math.pi)) for i in range(int(40*n)+1)]
    c.new_path();[c.line_to(*z) for z in P];c.set_line_width(5.5);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*DEEP,min(1,a*1.2));c.stroke()
    for z in(P[0],P[-1]): c.new_path();c.arc(*z,7,0,7);c.set_source_rgba(*DEEP,min(1,a*1.2));c.fill()
def moon(c,x,y,r,a=1):
    c.save();c.new_path();c.arc(x,y,r,.9,5.0);c.curve_to(x-r*.35,y-r*.45,x-r*.25,y+r*.55,x+r*math.cos(.9),y+r*math.sin(.9));c.close_path();c.set_source_rgba(*PALE,a);c.fill_preserve();c.set_line_width(4.5);c.set_line_join(1);c.set_source_rgba(*INKL,a);c.stroke();c.restore()
import forms as _FM
_FM.glow=glow
def _cheek(c,x,y,r,a):
    if a>.05: c.save();c.translate(x,y);c.scale(1,.62);c.new_path();c.arc(0,0,r,0,7);c.restore();c.set_source_rgba(*ROSE,min(1,a));c.fill()
def person(cc,x,gy,h,P,t,lean=0,tilt=0,look=0,lookv=0,smile=.3,brow=0,blush=0,hl=None,hr=None,fl=None,fr=None,drop=0,glowh=0,sit=0,shade=0,lids=0,shadow=1,mouth_o=0,face=1,bl=1,br=-1):
    """the stick people. Same arguments and same returned points as before. A = the woman (long hair, rose dress), B = the man; F = her friend (bun, grey dress); G(i) = grey strangers"""
    c=cc.c if isinstance(cc,Ink) else cc;key=P.get('key','g');W_=(1,1,1);f=P['h']=='bob';gr=key[0]=='g';ink=mix(INKL,SOFT,.75 if gr else min(1,shade*1.1));dress=ROSE if key=='a' else (.86,.86,.88);w=.0205*h;R=.118*h
    if shade and not gr: dress=mix(dress,PALE,min(1,shade))
    hip=(x,gy-(.405-.165*sit)*h+drop*h);L=.295*h;sh=(hip[0]+math.sin(lean)*L,hip[1]-math.cos(lean)*L+math.sin(t*1.9+x*.01)*.0035*h);ha=lean+tilt;hd=(sh[0]+math.sin(ha)*.158*h,sh[1]-math.cos(ha)*.158*h)
    hl=hl or(-.075+.01*math.sin(t*1.3),.334);hr=hr or(.075+.01*math.sin(t*1.3+1),.334)
    hl,hr=[mix(tuple(z),((-1,1)[i]*.055+z[0]*.8,.335),0 if sit>.3 else ss(.26,.32,z[1])) for i,z in enumerate((hl,hr))];d=1 if look>=0 or sit else -1
    if sit>0: fl,fr=mix(-.04,.19,min(1,sit)),mix(.04,.25,min(1,sit))
    else: fl,fr=(-.042 if fl is None else fl),(.042 if fr is None else fr)
    c.save();c.set_line_cap(1);c.set_line_join(1)
    def bone(p,q,l,b):
        o=bpts(p,q,l*h,b,.40);c.new_path();[c.line_to(*z) for z in o];c.set_line_width(w);c.set_source_rgb(*ink);c.stroke();return o[-1]
    def hand(e): c.new_path();c.arc(*e,w*.86,0,7);c.set_source_rgb(*ink);c.fill()
    for u in(fl,fr):
        e=bone(hip,(x+u*h,gy-w*.5),.2045,-1 if sit>.3 else(.05 if u<0 else -.05));c.new_path();c.move_to(*e);c.line_to(e[0]+.034*h*(1 if sit>.3 else(-1 if u<0 else 1)),e[1]);c.set_line_width(w);c.stroke()
    el=bone(sh,(sh[0]+hl[0]*h,sh[1]+hl[1]*h),.17,bl);hand(el);c.new_path();c.move_to(*hip);c.line_to(*sh);c.line_to(*hd);c.set_line_width(w);c.stroke()
    if f:
        s=math.sin(t*1.6+x)*.03;c.save();c.translate(*hd);c.rotate(ha*.6);c.scale(R,R)
        if key=='f' or key[-1] in '13579': c.new_path();c.arc(.05,-1.18,.36,0,7);c.set_source_rgb(*ink);c.fill()   # a bun
        else: c.new_path();c.move_to(0,-1.10);c.curve_to(1.0,-1.12,1.22,-.35,1.16,.35);c.curve_to(1.14,.85,1.22+s,1.10,1.16+s,1.50);c.curve_to(.6+s,1.66,-.6+s,1.66,-1.16+s,1.50);c.curve_to(-1.22+s,1.10,-1.14,.85,-1.16,.35);c.curve_to(-1.22,-.35,-1.0,-1.12,0,-1.10);c.close_path();c.set_source_rgb(*ink);c.fill()
        c.restore()
        if key!='f': c.new_path();c.move_to(sh[0],sh[1]-w*.2);c.line_to(*hd);c.set_line_width(w*1.3);c.set_source_rgb(*W_);c.stroke()
        fw=math.sin(t*1.7+x)*.006*h;n=lambda v,y:(sh[0]+(hip[0]-sh[0])*(y/.295 if y<.295 else 1)+v*h,sh[1]+(hip[1]-sh[1])*(y/.295) if y<.295 else hip[1]+(y-.295)*h);c.new_path();c.move_to(*n(-.026,-.008))
        if sit>.3: c.curve_to(*n(-.036,.09),*n(-.040,.20),*n(-.060,.325));c.line_to(x+.150*h,hip[1]+.040*h);c.curve_to(x+.165*h,hip[1]+.01*h,x+.150*h,hip[1]-.035*h,x+.125*h,hip[1]-.038*h);c.curve_to(x+.07*h,hip[1]-.045*h,*n(.040,.24),*n(.036,.20));c.curve_to(*n(.034,.12),*n(.034,.06),*n(.026,-.008))
        else: c.curve_to(*n(-.036,.09),*n(-.040,.19),x-.118*h+fw,hip[1]+.120*h);c.curve_to(x-.05*h+fw,hip[1]+.140*h,x+.05*h+fw,hip[1]+.140*h,x+.118*h+fw,hip[1]+.120*h);c.curve_to(*n(.040,.19),*n(.036,.09),*n(.026,-.008))
        c.close_path();c.set_source_rgb(*dress);c.fill_preserve();c.set_line_width(w*.72);c.set_source_rgb(*ink);c.stroke()
    hp=(sh[0]+.004*h-math.sin(lean)*.06*h,sh[1]+.065*h)
    if glowh>.06: b=1+.10*max(0,math.sin(t*5.2))**6;heart(c,*hp,.036*h*b*(.6+.4*min(1,glowh)),DEEP,min(1,glowh*1.6))
    c.save();c.translate(*hd);c.rotate(ha*.6);c.scale(R,R);c.new_path();c.arc(0,0,1,0,7);c.set_source_rgb(*W_);c.fill();k_=max(-1,min(1,look))*.20
    c.save();c.new_path();c.arc(0,0,1.02,0,7);c.clip();c.new_path()
    if f: c.move_to(-1.2,.30 if key!='f' else -.05);c.curve_to(-.95+k_*.2,-.25,-.45+k_,-.55,.02+k_,-.78);c.curve_to(.45+k_,-.55,.95+k_*.2,-.25,1.2,.30 if key!='f' else -.05)
    else: c.move_to(-1.2,-.12);c.curve_to(-.92,-.20,-.88+k_*.4,-.45,-.70+k_*.6,-.56);c.curve_to(-.25+k_,-.64,.25+k_,-.64,.70+k_*.6,-.56);c.curve_to(.88+k_*.4,-.45,.92,-.20,1.2,-.12)
    c.line_to(1.2,-1.3);c.line_to(-1.2,-1.3);c.close_path();c.set_source_rgb(*ink);c.fill();c.restore()
    c.new_path();c.arc(0,0,1,0,7);c.set_line_width(w/R);c.set_source_rgb(*ink);c.stroke()
    if face:
        lk=max(-1,min(1,look))*.95;X=lambda q:q*.33+lk*.33
        for q in(-1,1): _cheek(c,q*.50+lk*.26,.40,.17,blush*.95)
        _FM.face(c,t,x,lk,lookv,smile,brow,0,min(1.3,lids),mouth_o,ink,gap=.33,ew=.085,eh=.135,ey=.10,my=.40,cheek=ROSE,shine=0)
        if f and lids<.6:
            for q in(-1,1): c.new_path();c.move_to(X(q)+q*.07,-.01+lookv*.1);c.line_to(X(q)+q*.17,-.09+lookv*.1);c.set_line_width(.05);c.set_source_rgb(*ink);c.stroke()
    c.restore();e=bone(sh,(sh[0]+hr[0]*h,sh[1]+hr[1]*h),.17,br);hand(e);c.restore()
    return dict(heart=hp,head=hd,r=R,hand=e,handl=el,sh=sh)
def sky(cs): return np.ones((H,3))*np.array(PAPER[::-1])
def sign(c,u,t,at,d):   # the same ending on every film
    c.save();c.translate(0,-60);e=ss(0,.9,u);p=1+.04*math.sin(t*2.4);floor(c,GY);k=(.7+.3*e)*p;heart(c,540,1010,330*k,ROSE,.30*e);heart(c,540,1010,330*k,ROSE,.8*e,8);l=ss(.5,1.2,u);H_=640;X=(mix(330,378,e),mix(750,702,e))
    person(c,X[1],GY,H_,B,t,look=-.65,smile=.5,blush=.5,tilt=-.08*l,hl=mix((-.05,.25),((540-X[1])/H_,.215),e),bl=1);person(c,X[0],GY,H_,A,t,look=.65,smile=.5,blush=.6,tilt=.09*l,hr=mix((.05,.25),((540-X[0])/H_,.215),e),br=-1);c.restore()
    for i,(s,y) in enumerate((('Understand people.',352),('Understand yourself.',446))): e=ss(at(i)-.08,at(i)+.4,u);txt(c,s,540,y+(1-e)*16,86,CREAM,e)
    f=at(2);e=back(f-.05,f+.4,u);on=ss(f+.72,f+.9,u);pr=1-.07*max(0,1-abs(u-f-.76)/.12)
    if u>f-.05: r=c.c;r.save();r.translate(540,552);r.scale(max(.02,e*pr),max(.02,e*pr));rr(r,-205,-52,410,104,52);r.set_source_rgb(*mix(INKL,DEEP,on));r.fill();r.select_font_face('Uns Sans');r.set_font_size(48);q='Following' if on>.5 else 'Follow for more';w=r.text_extents(q)[4];r.set_source_rgb(1,1,1);r.move_to(-w/2,17);r.show_text(q);r.restore()
SC['sign']=sign
