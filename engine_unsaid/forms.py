"""Other bodies for the same films. Each one takes the arguments of unsaid.person and gives back the same points, so every scene works with it.
use: import unsaid, forms; unsaid.person = forms.FORMS['pebble'|'flame'|'sky'|'coat']"""
import cairocffi as C, math
import unsaid as U
from unsaid import mix,glow,heart,bpts,taper,ss,GOLD,CREAM,INK
NIGHT=(.08,.07,.17)
def sk(x,gy,h,t,lean,tilt,drop,sit,hl,hr,sw,r=.099):   # the same joints as the first characters
    bre=math.sin(t*1.9+x*.01)*.0035*h;hip=(x,gy-(.405-.165*sit)*h+drop*h);nk=(hip[0]+math.sin(lean)*.335*h,hip[1]-math.cos(lean)*.335*h+bre);sh=(nk[0]-math.sin(lean)*.03*h,nk[1]+.04*h);ha=lean+tilt;R=r*h
    hd=(nk[0]+math.sin(ha)*.124*h,nk[1]-math.cos(ha)*.124*h);hl=hl or(-.075+.01*math.sin(t*1.3),.334);hr=hr or(.075+.01*math.sin(t*1.3+1),.334)
    return hip,nk,sh,ha,hd,R,hl,hr,bre
def face(c,t,x,look,lookv,smile,brow,blush,lids,mo,ink,s=1,gap=.42,ew=.135,eh=.20,ey=.02,cheek=(1,.36,.36),brows=1,my=.50,shine=1):
    lk=look*.30;c.set_line_cap(1);bk=1 if((t*.9+x*.0037)%3.1)>.13 else .08;op=bk*(1-lids*.7);Y=ey+lookv*.10
    for q in(-1,1): glow(c,q*(gap+.20)+lk*.9,Y+.36,.30,cheek,.22+.55*blush)
    for q in(-1,1):
        X=q*gap+lk*1.1;w=ew*(1-.2*max(0,q*look));c.save();c.translate(X,Y);c.scale(w,max(.018,eh*op));c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*ink);c.fill()
        if op>.4 and shine:
            for a,b,z,k in((.34,-.40,.34,.95),(-.30,.38,.17,.6)): c.new_path();c.arc(X+a*w+look*.02,Y+b*eh*op,z*w,0,7);c.set_source_rgba(1,1,1,k);c.fill()
        if brows: b=Y-eh-.15-brow*.08;c.new_path();c.move_to(X-q*.13,b+.03-brow*.10);c.curve_to(X-q*.05,b-.05,X+q*.07,b-.05,X+q*.16,b+.03);c.set_line_width(.055);c.set_source_rgba(*ink,.8);c.stroke()
    mx=lk*1.15;m=Y+my
    if mo>0: c.new_path();c.arc(mx,m,.10*mo,0,7);c.set_source_rgb(*ink);c.fill();return
    w=.15+.07*max(0,smile);q=smile*.20
    if smile>.40: c.new_path();c.move_to(mx-w,m-.05);c.curve_to(mx-w*.5,m-.01,mx+w*.5,m-.01,mx+w,m-.05);c.curve_to(mx+w*.8,m+.24,mx-w*.8,m+.24,mx-w,m-.05);c.close_path();c.set_source_rgb(*ink);c.fill()
    else: c.new_path();c.move_to(mx-w,m-q*.5);c.curve_to(mx-w*.4,m+q,mx+w*.4,m+q,mx+w,m-q*.5);c.set_line_width(.065);c.set_source_rgb(*ink);c.stroke()
def lit(c,hp,h,g,t,col=CREAM):
    if g>0: b=1+.09*max(0,math.sin(t*5.2))**6;glow(c,*hp,.20*h*b,GOLD,.55*g);heart(c,*hp,.036*h*b,col,min(1,g))
def leg(c,hip,x,gy,f,h,s,w,col,shoe,sit,look,k=1):
    q=(x+f*h,gy-.026*h);o=bpts((hip[0]+s*h,hip[1]),q,.2055*h,-1 if sit else(.13 if f<0 else -.13),.4);taper(c,o,w*1.2,w,col);d=1 if sit or look>=0 else -1
    c.save();c.translate(o[-1][0]+d*.012*h,gy-.016*h);c.scale(.040*h*k,.020*h*k);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*shoe);c.fill()
def arm(c,sh,s,H,h,b,w0,w1,col,hand,hk=1.0,l=.17):
    o=bpts((sh[0]+s*h,sh[1]),(sh[0]+H[0]*h,sh[1]+H[1]*h),l*h,b);taper(c,o,w0,w1,col);e=o[-1];c.new_path();c.arc(*e,w1*.62*hk,0,7);c.set_source_rgb(*hand);c.fill();return e
def tone(P,shade): return (lambda q,k=1:mix(q,(.08,.08,.16),shade*k)),P['key']=='a',P['key'][0]=='g'
# 1 ------------------------------------------------ soft pebbles: one round body, big eyes
def pebble(c,x,gy,h,P,t,lean=0,tilt=0,look=0,lookv=0,smile=.3,brow=0,blush=0,hl=None,hr=None,fl=-.05,fr=.05,drop=0,glowh=0,sit=0,shade=0,lids=0,shadow=1,mouth_o=0,face_=1,bl=1,br=-1,**k):
    h*=.84;S,F,g=tone(P,shade);hip,nk,sh,ha,hd,R,hl,hr,bre=sk(x,gy,h,t,lean,tilt,drop,sit,hl,hr,.1);col=S(P['col']);dk=S(P['dk']);W=.205*h if F else .200*h;sq=1+.012*math.sin(t*2.1+x)
    if shadow: glow(c,x,gy+4,.27*h,(0,0,.04),.62*shadow,.14)
    if sit: fl,fr=.17,.23
    base=hip[1]+.215*h*(1-sit)+.06*h*sit;top=hd[1]-.135*h;H=base-top
    for s,f,kk in((-.075,fl-.02,dk),(.075,fr+.02,mix(col,dk,.5))): leg(c,(hip[0],base-.07*h),x,gy,f,h,s,.052*h,kk,mix(dk,INK,.35),0 if not sit else 1,look,1.15) if sit else (taper(c,[(x+f*h*1.1,base-.05*h+i*(gy-.016*h-base+.05*h)/6) for i in range(7)],.056*h,.050*h,kk),c.save(),c.translate(x+f*h*1.1+(.012*h if look>=0 else -.012*h),gy-.018*h),c.scale(.046*h,.023*h),c.new_path(),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*mix(dk,INK,.35)),c.fill())
    arm(c,(sh[0],sh[1]+.05*h),-.165,(hl[0]*1.6,hl[1]-.05),h,bl,.050*h,.044*h,dk,mix(dk,col,.3),1.1,.145)
    c.save();c.translate(hip[0],base);c.transform(C.Matrix(xx=sq,yy=1/sq));dx=hd[0]-hip[0]
    def b():
        c.new_path();c.move_to(0,0)
        if F: c.curve_to(W*.95,0,W*1.22,-H*.14,W*1.08,-H*.36);c.curve_to(W*.98,-H*.60,W*.98+dx,-H*1.0,dx,-H);c.curve_to(-W*.98+dx,-H*1.0,-W*.98,-H*.60,-W*1.08,-H*.36);c.curve_to(-W*1.22,-H*.14,-W*.95,0,0,0)
        else: c.curve_to(W*.80,0,W*1.0,-H*.08,W*1.0,-H*.34);c.curve_to(W*1.03,-H*.62,W*1.12+dx,-H*1.02,dx,-H*1.02);c.curve_to(-W*1.12+dx,-H*1.02,-W*1.03,-H*.62,-W*1.0,-H*.34);c.curve_to(-W*1.0,-H*.08,-W*.80,0,0,0)
        c.close_path()
    if F:   # two long soft ears
        for q in(-1,1):
            w=math.sin(t*1.7+x+q)*.03+tilt*.3;c.save();c.translate(dx+q*W*.40,-H*.93);c.rotate(q*.34+w-look*.08)
            for z,cc in((1,mix(col,dk,.30)),(.55,mix(col,(1,.86,.80),.55))): c.new_path();c.move_to(-.034*h*z,0);c.curve_to(-.055*h*z,-.09*h*z,-.030*h*z,-.175*h*z,0,-.175*h*z);c.curve_to(.030*h*z,-.175*h*z,.055*h*z,-.09*h*z,.034*h*z,0);c.close_path();c.set_source_rgb(*cc);c.fill()
            c.restore()
    else:   # two small round ears
        for q in(-1,1): c.new_path();c.arc(dx+q*W*.66,-H*.93,.056*h,0,7);c.set_source_rgb(*mix(col,dk,.45));c.fill();c.new_path();c.arc(dx+q*W*.68,-H*.935,.030*h,0,7);c.set_source_rgb(*mix(col,(.85,.88,1),.5));c.fill()
    b();gr=C.LinearGradient(-W,0,W*1.1,0);gr.add_color_stop_rgb(0,*mix(col,dk,.80));gr.add_color_stop_rgb(.45,*col);gr.add_color_stop_rgb(1,*mix(col,(1,.93,.86),.30*(1-shade)));c.set_source(gr);c.fill()
    c.save();b();c.clip();glow(c,W*.35+dx,-H*.86,W*1.25,(1,.96,.9),.30*(1-shade));glow(c,0,-H*.18,W*1.0,(1,.94,.86),.34*(1-shade),1.15);glow(c,-W*.5,0,W*1.5,dk,.55,.5);c.restore();c.restore()
    hp=(hip[0]+dx*.4,base-H*.36);lit(c,hp,h,glowh,t)
    c.save();c.translate(hd[0],hd[1]+.055*h);c.rotate(ha*.8);c.scale(R*1.5,R*1.5);face(c,t,x,look,lookv,smile,brow,blush,lids,mouth_o,S((.12,.07,.14)),gap=.40,ew=.145,eh=.20);c.restore()
    e=arm(c,(sh[0],sh[1]+.05*h),.165,(hr[0]*1.6,hr[1]-.05),h,br,.050*h,.044*h,mix(col,dk,.22),mix(col,(1,1,1),.12),1.1,.145)
    return dict(heart=hp,head=hd,r=R,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),sh=sh)
# a slim body used by the next three
def gown(c,hip,nk,gy,h,col,dk,edge,F,sit,t,x,lean,flare=1.0,top=.050,hi=1):
    fw=math.sin(t*1.5+x*.01)*.010*h;y1=gy-.045*h if not sit else hip[1]+.055*h;w=(.150 if F else .108)*h*flare
    def p():
        c.new_path();c.move_to(nk[0]-top*.55*h,nk[1]+.012*h);c.curve_to(nk[0]-top*1.7*h,nk[1]+.03*h,nk[0]-(.075 if F else .098)*h,nk[1]+.07*h,hip[0]-(.052 if F else .080)*h,hip[1]-.12*h)
        c.curve_to(hip[0]-(.060 if F else .082)*h,hip[1]+.02*h,x-w*.9,y1-.10*h,x-w+fw,y1);c.curve_to(x-w*.4,y1+.028*h,x+w*.4,y1+.028*h,x+w+fw,y1)
        c.curve_to(x+w*.9,y1-.10*h,hip[0]+(.060 if F else .082)*h,hip[1]+.02*h,hip[0]+(.052 if F else .080)*h,hip[1]-.12*h);c.curve_to(nk[0]+(.075 if F else .098)*h,nk[1]+.07*h,nk[0]+top*1.7*h,nk[1]+.03*h,nk[0]+top*.55*h,nk[1]+.012*h);c.close_path()
    p();g=C.LinearGradient(x-w,0,x+w,0);g.add_color_stop_rgb(0,*dk);g.add_color_stop_rgb(.55,*col);g.add_color_stop_rgb(1,*mix(col,edge,.45*hi));c.set_source(g);c.fill()
    c.save();p();c.clip();c.set_line_width(.004*h);c.set_source_rgba(*edge,.20)
    for q in(-.62,-.22,.20,.62): c.new_path();c.move_to(hip[0]+q*.05*h,hip[1]-.05*h);c.curve_to(hip[0]+q*.06*h,hip[1]+.05*h,x+q*w*.8+fw*.5,y1-.12*h,x+q*w+fw,y1+.02*h);c.stroke()
    c.restore();return p
# 2 ------------------------------------------------ flames: a living light for a head, a dark cloak
def flame(c,x,gy,h,P,t,lean=0,tilt=0,look=0,lookv=0,smile=.3,brow=0,blush=0,hl=None,hr=None,fl=-.05,fr=.05,drop=0,glowh=0,sit=0,shade=0,lids=0,shadow=1,mouth_o=0,face_=1,bl=1,br=-1,**k):
    S,F,gy_=tone(P,shade);hip,nk,sh,ha,hd,R,hl,hr,bre=sk(x,gy,h,t,lean,tilt,drop,sit,hl,hr,.07);o,i,co=((1,.40,.30),(1,.84,.50),(.24,.10,.20)) if F else((.26,.44,1),(.72,.92,1),(.09,.11,.28))
    if gy_: o,i,co=(.45,.47,.58),(.78,.80,.88),(.15,.16,.23)
    o,i,co=S(o,.7),S(i,.7),S(co);live=.85+.35*blush+.25*glowh-.5*shade
    if shadow: glow(c,x,gy+4,.26*h,(0,0,.04),.62*shadow,.14);glow(c,x,gy+6,.34*h,o,.22*live,.16)
    if sit:
        for s,f in((-.03,.2),(.03,.25)): leg(c,hip,x,gy,f,h,s,.05*h,co,mix(co,o,.3),1,look)
    a1=lambda s,H,b,cc:arm(c,sh,s*.055,H,h,b,.050*h,.040*h,cc,mix(o,i,.75),.80)
    glow(c,*hd,.34*h,o,.50*live)
    e0=a1(-1,hl,bl,mix(co,INK,.35));p=gown(c,hip,nk,gy,h,co,mix(co,INK,.55),o,F,sit,t,x,lean);p();c.set_line_width(.005*h);c.set_source_rgba(*mix(o,i,.3),.55);c.stroke()
    hp=(nk[0]+.004*h,nk[1]+.11*h);lit(c,hp,h,glowh,t)
    c.save();c.translate(hd[0],hd[1]+.018*h);c.rotate(ha*.8);c.scale(R*1.18,R*1.18);w1=math.sin(t*3.1+x)*.13+look*-.10;w2=math.sin(t*4.7+x*.3)*.08
    def fl_(s,y,tip,cl0,cl1,al):
        c.new_path();c.move_to(0,y+s);c.curve_to(s*.72,y+s,s*1.06,y+s*.45,s*1.0,y-s*.10);c.curve_to(s*.96,y-s*.62,s*(.42+w2),y-s*.85,s*(.10+w1*1.6),y-s*tip);c.curve_to(s*(-.10+w1),y-s*(tip*.72),s*(-.40-w2),y-s*.92,s*(-.52+w2),y-s*(1.18+w2));c.curve_to(-s*.62,y-s*.80,-s*1.0,y-s*.55,-s*1.0,y-s*.05);c.curve_to(-s*1.04,y+s*.5,-s*.7,y+s,0,y+s);c.close_path()
        g=C.LinearGradient(0,y+s,0,y-s*tip);g.add_color_stop_rgba(0,*cl0,al);g.add_color_stop_rgba(.5,*mix(cl0,cl1,.6),al);g.add_color_stop_rgba(1,*cl1,al*.85);c.set_source(g);c.fill()
    fl_(1.18,-.08,1.92,mix(o,i,.2),o,.55);fl_(1.02,-.02,1.62,mix(o,i,.62),o,1);fl_(.82,.12,1.10,mix(i,CREAM,.45),mix(i,o,.18),.95)
    for q in range(3):   # sparks that leave the flame
        u=(t*.55+q/3+x*.001)%1;glow(c,math.sin(q*2.4+t)*.5,-1.3-u*1.5,.20,i,.9*math.sin(u*math.pi)*live)
    face(c,t,x,look,lookv,smile,brow,blush,lids,mouth_o,mix(o,INK,.86),gap=.36,ew=.115,eh=.175,ey=.10,my=.42,brows=brow!=0);c.restore()
    e=a1(1,hr,br,mix(co,o,.10));return dict(heart=hp,head=hd,r=R,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),sh=sh)
# 3 ------------------------------------------------ the sun and the moon
def sky(c,x,gy,h,P,t,lean=0,tilt=0,look=0,lookv=0,smile=.3,brow=0,blush=0,hl=None,hr=None,fl=-.05,fr=.05,drop=0,glowh=0,sit=0,shade=0,lids=0,shadow=1,mouth_o=0,face_=1,bl=1,br=-1,**k):
    S,F,gy_=tone(P,shade);hip,nk,sh,ha,hd,R,hl,hr,bre=sk(x,gy,h,t,lean,tilt,drop,sit,hl,hr,.07);hc,hd2,co,ed=((1,.80,.40),(.96,.50,.32),(.80,.30,.30),(1,.74,.46)) if F else((.90,.93,1),(.56,.64,.90),(.20,.27,.60),(.66,.78,1))
    if gy_: hc,hd2,co,ed=(.74,.75,.82),(.48,.50,.60),(.30,.32,.42),(.6,.62,.7)
    hc,hd2,co,ed=S(hc,.7),S(hd2,.7),S(co),S(ed,.7);ck=mix(co,INK,.45)
    if shadow: glow(c,x,gy+4,.25*h,(0,0,.04),.62*shadow,.14)
    if sit or not F:
        for s,f in((-.030,fl if not sit else .2),(.030,fr if not sit else .25)): leg(c,hip,x,gy,f,h,s,.046*h,mix(ck,INK,.3),mix(ed,co,.3),sit,look)
    else:
        for s in(-.03,.03): leg(c,hip,x,gy,s,h,s,.028*h,mix(hc,hd2,.3),ed,0,look,.8)
    a1=lambda s,H,b,cc:arm(c,sh,s*(.055 if F else .074),H,h,b,.044*h,.034*h,cc,mix(hc,hd2,.2),.95)
    a1(-1,hl,bl,ck);U_=U.GY;yb=gy if F else gy-.17*h*(1-sit);gown(c,hip,nk,yb,h,co,ck,ed,F,sit,t,x,lean,flare=.95 if F else .85)
    for q in range(7):   # tiny stars on the cloth
        a=q*2.4;X=hip[0]+math.sin(a)*.045*h;Y=hip[1]-.20*h+q*.045*h;glow(c,X,Y,.013*h,CREAM,.5+.5*math.sin(t*2+q*1.7)**2)
    hp=(nk[0]+.004*h,nk[1]+.10*h);lit(c,hp,h,glowh,t);glow(c,*hd,.33*h,hc,.34+.25*blush)
    c.save();c.translate(*hd);c.rotate(ha*.8);c.scale(R*1.26,R*1.26);lk=look*.3
    if F or gy_:
        n=14
        for q in range(n):
            a=q*6.2832/n+t*.12;ln=1.42+(.16 if q%2 else 0)+.05*math.sin(t*3+q);w=.12;c.new_path();c.move_to(math.cos(a-w)*1.03,math.sin(a-w)*1.03);c.curve_to(math.cos(a-w*.4)*1.25,math.sin(a-w*.4)*1.25,math.cos(a)*ln,math.sin(a)*ln,math.cos(a)*ln,math.sin(a)*ln);c.curve_to(math.cos(a)*ln,math.sin(a)*ln,math.cos(a+w*.4)*1.25,math.sin(a+w*.4)*1.25,math.cos(a+w)*1.03,math.sin(a+w)*1.03);c.close_path();c.set_source_rgb(*mix(hc,hd2,.45 if q%2 else .1));c.fill()
    c.new_path();c.arc(0,0,1,0,7);g=C.RadialGradient(.3,-.35,.1,0,0,1.05);g.add_color_stop_rgb(0,*mix(hc,(1,1,1),.45*(1-shade)));g.add_color_stop_rgb(.6,*hc);g.add_color_stop_rgb(1,*mix(hc,hd2,.75));c.set_source(g);c.fill()
    if not F and not gy_:   # the dark side, a soft crescent, and craters
        c.save();c.new_path();c.arc(0,0,1,0,7);c.clip();s=-1 if look>=0 else 1
        for q in range(8): c.new_path();c.arc(s*(.0+q*.012)*-1,0,3,0,7);c.new_sub_path();c.arc_negative(-s*(.34+q*.02),-.06,1.12,7,.7168);c.set_source_rgba(*S((.22,.28,.58)),.11);c.set_fill_rule(1);c.fill();c.set_fill_rule(0)
        for a,b,z in((-s*.55,-.62,.13),(-s*.18,-.78,.07),(-s*.72,.52,.09)): c.new_path();c.arc(a,b,z,0,7);c.set_source_rgba(*hd2,.45);c.fill()
        c.restore()
    face(c,t,x,look,lookv,smile,brow,blush,lids,mouth_o,S((.20,.09,.14) if F else(.10,.11,.27)),gap=.38,ew=.115,eh=.17,ey=.0,my=.44,cheek=(1,.35,.30) if F else(.95,.45,.62));c.restore()
    e=a1(1,hr,br,mix(co,ed,.15));return dict(heart=hp,head=hd,r=R,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),sh=sh)
# 4 ------------------------------------------------ tall paper people: long coats, small heads, no features
def coat(c,x,gy,h,P,t,lean=0,tilt=0,look=0,lookv=0,smile=.3,brow=0,blush=0,hl=None,hr=None,fl=-.05,fr=.05,drop=0,glowh=0,sit=0,shade=0,lids=0,shadow=1,mouth_o=0,face_=1,bl=1,br=-1,**k):
    S,F,gy_=tone(P,shade);h2=h;hip,nk,sh,ha,hd,R,hl,hr,bre=sk(x,gy,h,t,lean+.02*look,tilt+look*.05,drop,sit,hl,hr,.07,.072);col=S(P['col']);dk=S(P['dk']);hd=(nk[0]+math.sin(ha)*.105*h,nk[1]-math.cos(ha)*.105*h);sknn=S((.99,.84,.72) if F else(.72,.50,.38));hair=S(P['hair']);d=1 if look>=0 else -1
    if gy_: sknn=S(P['skin'])
    if shadow: glow(c,x,gy+4,.27*h,(0,0,.04),.62*shadow,.14)
    for s,f in((-.026,fl*.8 if not sit else .2),(.026,fr*.8 if not sit else .25)): leg(c,hip,x,gy,f,h,s,.030*h,mix(dk,INK,.6),mix(dk,INK,.75),sit,look,.95)
    arm(c,sh,-.062 if F else -.078,hl,h,bl,.066*h,.050*h,mix(dk,INK,.12),sknn,.62)
    p=gown(c,hip,nk,gy-(.13 if F else .10)*h*(1-sit),h,col,mix(col,dk,.85),mix(col,CREAM,.5),F,sit,t,x,lean,flare=1.35 if F else 1.30,top=.055)
    c.save();p();c.clip();c.new_path();yb=gy   # one big fold of darker paper, and the open front
    c.move_to(nk[0]-d*.004*h,nk[1]);c.curve_to(hip[0]-d*.02*h,hip[1]-.1*h,hip[0]-d*.03*h,hip[1]+.05*h,x-d*.055*h,yb);c.line_to(x-d*.40*h,yb);c.line_to(x-d*.30*h,nk[1]);c.close_path();c.set_source_rgba(*dk,.42);c.fill()
    c.new_path();c.move_to(nk[0]-d*.004*h,nk[1]);c.curve_to(hip[0]-d*.02*h,hip[1]-.1*h,hip[0]-d*.03*h,hip[1]+.05*h,x-d*.055*h,yb);c.set_line_width(.005*h);c.set_source_rgba(*mix(col,CREAM,.6),.6);c.stroke()
    for q in range(3): c.new_path();c.arc(hip[0]+d*.012*h,hip[1]-.15*h+q*.065*h,.006*h,0,7);c.set_source_rgba(*mix(col,CREAM,.75),.9);c.fill()
    c.restore()
    c.new_path();c.move_to(nk[0],nk[1]+.03*h);c.line_to(*hd);c.set_line_width(.034*h);c.set_line_cap(1);c.set_source_rgb(*mix(sknn,(.45,.16,.16),.28));c.stroke()
    # scarf
    sc=GOLD if F else(.95,.93,.88);sc=S(sc);wv=math.sin(t*2+x)*.02*h
    c.new_path();c.move_to(nk[0]-d*.02*h,nk[1]+.016*h);c.curve_to(nk[0]-d*.07*h,nk[1]+.05*h,nk[0]-d*.09*h,nk[1]+.10*h+wv,nk[0]-d*.13*h,nk[1]+.17*h+wv);c.line_to(nk[0]-d*.095*h,nk[1]+.185*h+wv);c.curve_to(nk[0]-d*.06*h,nk[1]+.12*h,nk[0]-d*.03*h,nk[1]+.07*h,nk[0]+d*.01*h,nk[1]+.035*h);c.close_path();c.set_source_rgb(*mix(sc,dk,.30));c.fill()
    c.save();c.translate(nk[0],nk[1]+.012*h);c.scale(.060*h,.026*h);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*sc);c.fill()
    hp=(nk[0]+.004*h,nk[1]+.12*h);lit(c,hp,h,glowh,t)
    c.save();c.translate(*hd);c.rotate(ha*.8);c.scale(R*d,R);sw=math.sin(t*1.5+x*.01)*.07
    if F: c.new_path();c.move_to(.35,-1.12);c.curve_to(-.6,-1.45,-1.35,-.7,-1.18,.15);c.curve_to(-1.1,.8,-1.55,1.35,-1.9+sw,1.62);c.curve_to(-.9+sw,1.75,-.35,1.35,-.1,.7);c.close_path();c.set_source_rgb(*hair);c.fill()
    # a profile: forehead, nose, chin
    c.new_path();c.move_to(-.25,.95);c.curve_to(-1.05,.6,-1.1,-.95,.05,-1.0);c.curve_to(.62,-1.0,.82,-.6,.80,-.22);c.line_to(1.06,.16);c.curve_to(1.05,.26,.92,.27,.84,.28);c.curve_to(.86,.42,.84,.50,.80,.56);c.curve_to(.80,.88,.45,1.02,.05,.98);c.close_path();g=C.LinearGradient(-1,0,1,0);g.add_color_stop_rgb(0,*mix(sknn,(.45,.16,.16),.3));g.add_color_stop_rgb(.7,*sknn);c.set_source(g);c.fill()
    glow(c,.42,.32,.42,(1,.30,.32),.25+.6*blush)
    c.new_path();c.move_to(.36,-.06+lookv*.1);c.curve_to(.46,.05+lookv*.1,.60,.05+lookv*.1,.70,-.06+lookv*.1);c.set_line_width(.075);c.set_line_cap(1);c.set_source_rgba(*INK,.85);c.stroke()
    c.new_path();c.move_to(.58,.58-smile*.10);c.curve_to(.64,.60+smile*.05,.72,.60,.78,.55);c.set_line_width(.06);c.set_source_rgba(.45,.12,.16,.8);c.stroke()
    c.new_path()
    if F: c.move_to(.72,-.62);c.curve_to(.55,-1.25,-.55,-1.45,-1.05,-.65);c.curve_to(-1.25,-.1,-1.0,.5,-.55,.80);c.curve_to(-.25,.35,-.30,-.30,.72,-.62)
    else: c.move_to(.86,-.52);c.curve_to(1.02,-1.15,.2,-1.55,-.45,-1.22);c.curve_to(-1.2,-1.0,-1.28,-.1,-.85,.42);c.curve_to(-.55,.36,-.52,.05,-.36,-.12);c.curve_to(-.28,-.55,.25,-.62,.86,-.52)
    c.close_path();c.set_source_rgb(*hair);c.fill();c.restore()
    e=arm(c,sh,.062 if F else .078,hr,h,br,.066*h,.050*h,mix(col,dk,.25),sknn,.62);return dict(heart=hp,head=hd,r=R,hand=e,handl=(sh[0]+hl[0]*h,sh[1]+hl[1]*h),sh=sh)
FORMS=dict(pebble=pebble,flame=flame,sky=sky,coat=coat)
