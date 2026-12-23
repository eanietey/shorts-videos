# More scenes, loaded into unsaid.py's own space. Same contract: f(c,u,t,at,d); at(i) = start of line i, at(-1) = end of the last.
F=dict(col=(.30,.70,.62),dk=(.13,.42,.42),skin=(.80,.58,.44),hair=(.09,.07,.10),h='bob',key='f',sheen=(.45,.40,.55),eye=(.32,.20,.12),shoe=(.95,.86,.70))
MILK=(.97,.95,.99); NIGHT=(.10,.11,.24); PLUM=(.26,.13,.27); GREY=(.62,.60,.68)
hold_r=dict(hl=(.05,.21),hr=(.125,.175),bl=1,br=1); hold_l=dict(hl=(-.125,.175),hr=(-.05,.21),bl=-1,br=-1)
def P_(c,x,h,P,t,**k): return person(c,x,GY,h,P,t,**k)
def sp(c,x,y,rot=0,lit=1,s=1):   # a small phone in a hand
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-25,-46,50,92,10);c.set_source_rgb(.08,.08,.14);c.fill();rr(c,-20,-39,40,78,6);c.set_source_rgb(*mix((.16,.17,.28),(.82,.90,1),lit));c.fill();c.restore()
    if lit>0: glow(c,x,y,150,(.70,.82,1),.42*lit)
def big(c,x,y,w,body,rot=0,gl=.45,a=1):   # a big phone; body(sw,sh) draws inside the screen
    if a<=.01: return
    h=w*1.80;glow(c,x,y,w*1.35,(.62,.72,1),gl*a);c.push_group();c.save();c.translate(x,y);c.rotate(rot);rr(c,-w/2,-h/2,w,h,w*.13);c.set_source_rgb(.06,.06,.12);c.fill();m=w*.035;rr(c,-w/2+m,-h/2+m,w-2*m,h-2*m,w*.10)
    g=C.LinearGradient(0,-h/2,0,h/2);g.add_color_stop_rgb(0,.17,.17,.33);g.add_color_stop_rgb(1,.25,.20,.40);c.set_source(g);c.fill_preserve();c.clip();c.translate(-w/2+m,-h/2+m);body(w-2*m,h-2*m);c.restore();c.pop_group_to_source();c.paint_with_alpha(a)
def msg(c,x,y,s,side,a=1,size=46,col=None,ink=None,k=1):   # a chat bubble; side 1 = sent (right edge at x), 0 = received
    if a<=.01 or k<=.03: return
    w=(tw(c,s,size,'Uns Sans') if s!='…' else size*1.8)+size*1.1;h=size*1.75;col=col or (GOLD if side else (.93,.92,.98));ink=ink or PLUM;c.save();c.translate(x-(w if side else 0)*0,y);c.scale(k,k);X=-w if side else 0
    rr(c,X,0,w,h,h*.42);c.set_source_rgba(*col,a);c.fill()
    if s=='…':
        for i in range(3): c.arc(X+w/2+(i-1)*size*.50,h/2,size*.15,0,7);c.set_source_rgba(*ink,a*.75);c.fill()
    else: txt(c,s,X+w/2,h*.66,size,ink,a,'Uns Sans')
    c.restore()
def dots(c,x,y,s,t,col=PLUM,a=1):
    for i in range(3): c.arc(x+(i-1)*s,y-abs(math.sin(t*4-i*.6))*s*.35,s*.28,0,7);c.set_source_rgba(*col,a);c.fill()
def bench(c,x,w,col=(.17,.13,.26)):
    c.set_source_rgb(*col);rr(c,x-w/2,GY-176,w,24,10);c.fill();rr(c,x-w/2,GY-320,w,20,9);c.fill();rr(c,x-w/2,GY-276,w,20,9);c.fill()
    for q in(-.42,.42): c.rectangle(x+w*q-8,GY-320,16,318);c.fill()
def moon(c,x,y,r,a=1): glow(c,x,y,r*4,(.80,.85,1),.30*a);c.arc(x,y,r,0,7);c.set_source_rgba(.95,.95,1,a);c.fill();c.arc(x+r*.42,y-r*.18,r*.86,0,7);c.set_source_rgba(.17,.15,.34,a);c.fill()
def polaroid(c,x,y,s,rot,draw,a=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.push_group();rr(c,-150,-170,300,360,8);c.set_source_rgb(.98,.96,.92);c.fill();c.rectangle(-128,-148,256,250);c.save();c.clip();draw();c.restore();c.new_path();c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def memory(P,Q,t,a=(.98,.62,.42),b=(.55,.25,.45)):   # a happy little picture of two people
    def f(c=None):
        c=memory.c;g=C.LinearGradient(0,-148,0,102);g.add_color_stop_rgb(0,*b);g.add_color_stop_rgb(1,*a);c.set_source(g);c.paint();glow(c,0,30,150,(1,.9,.6),.8);c.save();c.translate(0,245);c.scale(.62,.62);c.translate(0,-GY)
        person(c,-52,GY,560,P,0,look=.5,smile=.6,tilt=.08,shadow=0);person(c,62,GY,560,Q,0,look=-.5,smile=.6,tilt=-.08,shadow=0);c.restore()
    return f
def cloudt(c,x,y,w,h,a,col=(.95,.95,1),side=1):   # a thought cloud
    if a<=.01:return
    c.set_source_rgba(*col,a);rr(c,x-w/2,y-h/2,w,h,h*.46);c.fill();c.arc(x+side*w*.16,y+h*.5+22,14,0,7);c.fill();c.arc(x+side*w*.10,y+h*.5+50,8,0,7);c.fill()
SKY.update({'h_miss':((.05,.06,.18),(.20,.16,.40),(.72,.38,.48)),'typing':((.04,.05,.15),(.12,.13,.32),(.28,.24,.50)),'sends':((.10,.07,.22),(.36,.18,.42),(.94,.52,.44)),'photo':((.16,.08,.14),(.50,.24,.24),(.98,.66,.40)),'asks':((.04,.15,.22),(.08,.32,.38),(.46,.60,.52)),'watch':((.03,.05,.15),(.10,.14,.34),(.24,.30,.56)),'reason':((.14,.08,.26),(.42,.22,.46),(.95,.58,.46)),'hello':((.07,.07,.15),(.18,.17,.34),(.40,.34,.50)),
 'h_quiet':((.04,.09,.20),(.10,.24,.42),(.56,.46,.60)),'chatdrop':((.05,.06,.18),(.15,.15,.38),(.32,.26,.54)),'pillars':((.08,.05,.17),(.30,.14,.34),(.88,.44,.40)),'edit':((.05,.10,.18),(.10,.25,.36),(.30,.46,.52)),'waiting':((.05,.05,.16),(.17,.15,.37),(.44,.32,.54)),'misread':((.12,.06,.14),(.38,.15,.26),(.80,.42,.38)),'door':((.05,.06,.14),(.14,.16,.31),(.34,.32,.48)),
 'h_attr':((.12,.06,.18),(.46,.17,.36),(1.0,.62,.42)),'aura':((.09,.08,.15),(.22,.20,.32),(.46,.40,.50)),'phonedown':((.04,.09,.18),(.10,.22,.38),(.38,.42,.58)),'posture':((.05,.14,.20),(.12,.34,.36),(.66,.66,.48)),'slowsmile':((.13,.07,.22),(.48,.22,.38),(1.0,.70,.46)),'kind':((.05,.08,.17),(.14,.22,.36),(.36,.44,.56)),'calm':((.03,.04,.14),(.09,.11,.31),(.30,.26,.52)),'choose':((.09,.06,.18),(.32,.17,.38),(.96,.58,.44)),
 'h_friend':((.05,.12,.18),(.14,.30,.36),(.90,.60,.46)),'textfirst':((.04,.09,.15),(.08,.22,.30),(.24,.42,.46)),'soon':((.13,.08,.20),(.38,.21,.38),(.92,.58,.46)),'news':((.05,.06,.18),(.14,.16,.38),(.40,.32,.56)),'past':((.14,.09,.10),(.42,.27,.20),(.86,.64,.42)),'lonely':((.03,.05,.14),(.08,.13,.29),(.20,.26,.44)),'water':((.05,.10,.14),(.13,.24,.27),(.36,.44,.40))})
# ------------------------------------------------ film: they miss you
def h_miss(c,u,t,at,d):
    floor(c,GY,(.8,.8,1),.14);moon(c,905,690,46);k=at(1)
    a=P_(c,235,680,A,t,look=mix(.2,-.7,ss(k,k+.6,u)),smile=.2,hl=(-.05,.33),hr=(.06,.33))
    bench(c,800,360);b=P_(c,775,660,B,t,sit=1,look=-.75,lookv=mix(.55,-.05,ss(.9,1.4,u)),smile=-.05,brow=.35,blush=.5,glowh=.85,hl=(-.03,.20),hr=(.12,.20),bl=1,br=1,tilt=-.05)
    sp(c,b['hand'][0]-6,b['hand'][1]-34,-.12,1);thread(c,b['heart'],(a['heart'][0]+10,a['heart'][1]),120,.95,t,n=ss(-.5,1.2,u)*(1-.35*ss(k+.9,k+2.1,u)))
def typing(c,u,t,at,d):
    f1,f2,f3=at(0),at(1),at(2);s='I miss you';n=int(round(len(s)*(ss(f1-.1,f1+.85,u)-ss(f2+.15,f2+.95,u))))
    def body(w,h):
        c.arc(w/2,88,40,0,7);c.set_source_rgb(*A['col']);c.fill();heart(c,w/2,90,20,CREAM,.9)
        msg(c,28,176,'good night then',0,.55,36);msg(c,w-28,268,'night',1,.45,36)
        yb=h-150;rr(c,24,yb,w-48,92,46);c.set_source_rgba(1,1,1,.13);c.fill();q=s[:n];x=60;txt(c,q,x,yb+61,48,CREAM,1,'Uns Sans','l')
        if (t*2.2)%1<.55: c.rectangle(x+tw(c,q,48,'Uns Sans')+8,yb+22,4,50);c.set_source_rgb(*GOLD);c.fill()
        e=ss(f3+.55,f3+1.0,u)
        if e>0: msg(c,w-28,mix(yb,390,e),'you up?',1,e,46)
    big(c,540,1035,560,body,.0,.45+.2*math.sin(t*2)**2*.3)
def sends(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k1,k2=at(1),at(2);a=P_(c,215,670,A,t,look=.8,smile=mix(.1,.55,ss(k2,k2+.8,u)),blush=.5*ss(k2,k2+.8,u),hr=(.10,.22),br=1,glowh=ss(k2+.5,k2+1.2,u));b=P_(c,865,670,B,t,look=-.8,smile=.35,blush=.45,glowh=.7,hl=(-.10,.18),bl=-1)
    thread(c,b['heart'],a['heart'],130,.85,t)
    def fly(s0,draw):
        e=ss(s0,s0+1.0,u)
        if 0<e<1.01: x=mix(800,345,e);y=mix(1000,930,e)-230*math.sin(e*math.pi);c.save();c.translate(x,y);c.rotate(.25-.4*e);k=(.55+.45*math.sin(min(1,e*1.4)*math.pi/2))*(1-ss(.86,1,e)*.55);c.scale(k,k);draw(1-ss(.93,1,e));c.restore()
    def song(a_): glow(c,0,0,170,GOLD,.5*a_);rr(c,-95,-95,190,190,30);c.set_source_rgba(.93,.45,.44,a_);c.fill();c.set_source_rgba(*CREAM,a_);c.arc(-28,40,24,0,7);c.fill();c.arc(46,24,24,0,7);c.fill();c.set_line_width(11);c.move_to(-7,38);c.line_to(-7,-50);c.line_to(67,-64);c.line_to(67,24);c.stroke()
    def pic(a_): memory.c=c;polaroid(c,0,0,.72,0,memory(A,B,t),a_)
    fly(k1-.05,song);fly(k1+.85,pic)
    if u>k2-.1: bubble(c,620,790,['this made me','think of you'],50,GOLD,PLUM,ss(k2-.1,k2+.1,u),120,s=back(k2-.1,k2+.35,u))
def photo(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k=at(1);l=at(2);memory.c=c;e=back(.0,.6,u);z=1+.10*ss(l,l+1.6,u);glow(c,395,960,560,(1,.80,.5),.30+.35*ss(l,l+1,u));polaroid(c,395,960,1.62*max(.05,e)*z,-.05+.015*math.sin(t*1.2),memory(A,B,t))
    sh=.45*ss(l,l+1.2,u);b=P_(c,860,640,B,t,look=-.9,lookv=-.1,smile=mix(.25,-.1,ss(l,l+1,u)),brow=.3,shade=sh,glowh=.8,hl=mix((-.05,.33),(-.12,.10),ss(k,k+.7,u)),bl=-1)
    if ss(k,k+.3,u)>0 and u<l: bubble(c,770,712,['remember','that night?'],44,CREAM,PLUM,1-ss(l-.25,l,u),60,s=back(k,k+.4,u))
def asks(c,u,t,at,d):
    floor(c,GY,(.8,1,.95),.13);k=at(1);l=at(2);aw=ss(l-.05,l+.35,u);fr=dict(G(1));fr.update(col=(.86,.70,.42),dk=(.60,.44,.24),skin=(.88,.68,.55),hair=(.30,.20,.14),pants=(.32,.30,.38),tee=(.95,.93,.90),eye=(.3,.4,.45),h='cap')
    f=P_(c,265,660,fr,t,look=.85,smile=mix(.15,.55,ss(l+.5,l+1.2,u)),brow=.5*ss(l+.3,l+.9,u),tilt=.05*ss(l+.4,l+1,u),hl=(-.05,.33),hr=mix((.06,.33),(.03,-.02),ss(l+.4,l+.9,u)),br=mix(-1.0,1.0,ss(l+.4,l+.9,u)))
    b=P_(c,800,670,B,t,look=mix(-.8,.9,aw),lookv=-.5*aw,smile=.2,mouth_o=.9*aw,blush=.3+.7*aw,glowh=.45+.55*aw,hr=mix((.06,.33),(.10,-.02),aw),br=mix(-1.0,1.0,aw),hl=(-.05,.33),tilt=.04*aw)
    q=at(0)+1.0;bubble(c,680,694,['so… how is she?'],50,CREAM,PLUM,ss(q-.1,q+.1,u),70,s=back(q-.1,q+.35,u))
    if aw>0:
        for i in range(3): e=((u-l)*.8+i/3)%1;x=900+30*math.sin(i*2+t);txt(c,'♪',930+i*28,820-e*170,56,GOLD,aw*math.sin(e*math.pi),'DejaVu Sans')
        glow(c,*b['heart'],170*(1+.12*max(0,math.sin(t*6))**4),GOLD,.6*aw)
def watch(c,u,t,at,d):
    floor(c,GY,(.7,.8,1),.10);k=at(1);sil=ss(k,k+.6,u)
    def body(w,h):
        i=int(max(0,u)/1.05)%4;f=(max(0,u)/1.05)%1;cs=[((.98,.62,.42),(.60,.26,.45)),((.45,.75,.80),(.16,.30,.50)),((.99,.78,.50),(.80,.38,.38)),((.62,.55,.90),(.22,.18,.44))][i]
        g=C.LinearGradient(0,0,0,h);g.add_color_stop_rgb(0,*cs[1]);g.add_color_stop_rgb(1,*cs[0]);c.set_source(g);c.paint()
        for j in range(4): rr(c,22+j*(w-34)/4,28,(w-34)/4-10,8,4);c.set_source_rgba(1,1,1,.35);c.fill();q=1 if j<i else (f if j==i else 0);rr(c,22+j*(w-34)/4,28,max(8,((w-34)/4-10)*q),8,4);c.set_source_rgba(1,1,1,.95*(q>0));c.fill()
        c.save();c.translate(w/2,h+130);c.scale(1.25,1.25);c.translate(0,-GY);pz=[dict(hl=(-.16,-.14),bl=-1),dict(hr=(.16,-.14),br=1),dict(hl=(-.06,.30)),dict(hl=(-.075,.27),hr=(.075,.27),bl=1,br=-1)][i];person(c,0,GY,560,A,t,look=[.3,-.4,.5,0][i],smile=.6,tilt=[.06,-.06,.08,0][i],**pz);c.restore()
        rr(c,24,h-104,196,68,34);c.set_source_rgba(.05,.05,.12,.65);c.fill();x,y=66,h-70;c.save();c.translate(x,y);c.scale(1,.62);c.arc(0,0,24,0,7);c.restore();c.set_source_rgb(*CREAM);c.set_line_width(5);c.stroke();c.arc(x,y,8,0,7);c.fill();txt(c,'seen',104,h-58,38,CREAM,1,'Uns Sans','l')
    big(c,360,985,470,body,-.03,.5);b=P_(c,840,650,B,t,look=-.85,lookv=.05,smile=.1-.15*sil,brow=.3,blush=.4,glowh=.35+.45*sil,**hold_l);sp(c,b['handl'][0]-8,b['handl'][1]-30,.12,1)
    if sil>0: e=(1-ss(k+1.5,k+2.2,u)*0);msgx=760;bubble(c,820,708,['        '],54,(.82,.82,.92),PLUM,sil,40,s=back(k,k+.4,u));dots(c,820,662,30,t,(.35,.33,.48),sil*(1-ss(k+1.1,k+1.4,u)));
    if u>k+1.2: c.set_source_rgba(.75,.25,.30,ss(k+1.2,k+1.4,u));c.set_line_width(9);c.set_line_cap(1);c.new_path();c.move_to(800,640);c.line_to(840,680);c.move_to(840,640);c.line_to(800,680);c.stroke()
def reason(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k1,k2=at(1),at(2);g=ss(k2+.6,k2+1.4,u);step=ss(k1-.2,k1+.4,u)*70+ss(k2-.2,k2+.4,u)*70
    a=P_(c,275,670,A,t,look=.85,smile=mix(.1,.6,g),brow=.4*(1-g),blush=.55*g,hr=mix((.06,.33),(.10,.02),g),br=mix(-1.0,1.0,g),glowh=g);b=P_(c,880-step,670,B,t,look=-.85,smile=.35,blush=.7,glowh=.6,hl=(-.13,.12),bl=-1,hr=(.05,.33))
    hx,hy=b['handl'];s1=1-ss(k2-.3,k2-.05,u)
    if s1>0 and u>k1-.3:   # a charger
        q=ss(k1-.3,k1,u)*s1;rr(c,hx-60,hy-46,58,66,14);c.set_source_rgba(*CREAM,q);c.fill();c.set_line_width(7);c.move_to(hx-60,hy-20);c.line_to(hx-82,hy-20);c.move_to(hx-60,hy);c.line_to(hx-82,hy);c.stroke();c.new_path();c.move_to(hx-30,hy+20);c.curve_to(hx-30,hy+140,hx-100,hy+90,hx-70,hy+190);c.set_line_width(6);c.stroke()
    if k1-.1<u<k2-.05: bubble(c,650,742,['did I leave','my charger?'],46,CREAM,PLUM,1-ss(k2-.25,k2-.05,u),110,s=back(k1-.1,k1+.3,u))
    if u>k2: bubble(c,600,742,['how long do','you boil an egg?'],46,GOLD,PLUM,1,110,s=back(k2,k2+.4,u))
    thread(c,a['heart'],b['heart'],70,.3+.6*g,t)
def hello(c,u,t,at,d):
    floor(c,GY,(1,1,1),.10);k=at(2);e=ss(k+.55,k+1.5,u);lit=ss(k+1.4,k+2.0,u);s=ss(at(1),at(1)+1.2,u)
    if lit: glow(c,540,1000,760,GOLD,.55*lit)
    sh=.38*(1-lit);a=P_(c,235,680,A,t,look=.8,lookv=.5*(1-lit),smile=mix(-.05,.6,lit),shade=sh,blush=.6*lit,glowh=max(.25,e*0+lit,ss(k,k+.4,u)),**hold_r);sp(c,a['hand'][0]+8,a['hand'][1]-30,.12,1)
    b=P_(c,845,680,B,t,look=-.8,lookv=.5*(1-lit),smile=mix(-.1,.6,lit),shade=sh,blush=.7*lit,glowh=max(.25,lit),**hold_l);sp(c,b['handl'][0]-8,b['handl'][1]-30,-.12,1)
    if s>0 and u<k: # a small hello, much bigger on the other side
        q=1-ss(k-.3,k,u);msg(c,300,820,'hi',0,s*q,44,(.80,.80,.90));z=mix(1,2.3,ss(at(1)+1.4,at(1)+3.0,u));c.save();c.translate(700,830-60*(z-1));msg(c,58*z*.5,-38*z,'hi',1,s*q,44*z,GOLD);c.restore()
    if u>k: x=mix(330,500,e);y=mix(820,740,e)-110*math.sin(e*math.pi);msg(c,x-60,y-20,'hey, you',0,1-ss(1.0,1.01,0),50,GOLD,k=back(k,k+.35,u))
    thread(c,a['heart'],b['heart'],90,.12+.88*lit,t,n=max(.02,ss(k+.6,k+1.9,u)))
# ------------------------------------------------ film: going quiet
def h_quiet(c,u,t,at,d):
    floor(c,GY,(.8,.9,1),.14);k=at(1);q=ss(.55,1.25,u);a=P_(c,265,680,A,t,look=.8,smile=mix(.35,-.1,ss(1.0,1.6,u)),brow=.35*ss(1.0,1.6,u),hr=(.06,.33))
    b=P_(c,820,680,B,t,look=mix(-.8,.75,ss(.9,1.4,u)),lookv=-.3*q,smile=.05,blush=.9,glowh=.95,hr=mix((.07,.33),(.045,-.075),ss(.6,1.1,u)),br=mix(-1.0,1.0,ss(.6,1.1,u)),hl=(-.05,.33));glow(c,*b['heart'],200*(1+.12*max(0,math.sin(t*6))**4),GOLD,.7)
    w,h=mix(300,150,q),mix(170,100,q);x,y=640,mix(800,825,q)
    c.set_source_rgba(*CREAM,1);rr(c,x-w/2,y-h/2,w,h,46);c.fill();c.new_path();c.move_to(x+w*.25,y+h/2-6);c.line_to(x+w*.45,y+h/2-6);c.line_to(x+w*.52,y+h/2+34);c.close_path();c.fill()
    if q<.6:
        for i,l in enumerate((230,190,215)): rr(c,x-w/2+34,y-52+i*40,l*(w/300),16,8);c.set_source_rgba(*GREY,1-q*1.6);c.fill()
    if q>.5: dots(c,x,y+6,28,t,PLUM,(q-.5)*2)
def chatdrop(c,u,t,at,d):
    k=at(1);S=[('and THEN what happened',0),('ok so listen',1),('noooo way',0),('I can’t stop laughing',1),('tell me everything',0),('wait there’s more',1),('it’s 2am',0),('five more minutes',1),('ok ten',0),('hahaha',1),('you’re the best',0),('good night (for real)',1)]
    def body(w,h):
        sc=max(0,ss(.0,k-.45,u))*(len(S)*104-h+190);o=1-ss(k-.35,k,u)
        for i,(s,q) in enumerate(S): y=60+i*104-sc;-100<y<h and msg(c,(w-26) if q else 26,y,s,q,o,38)
        if u>k: txt(c,'today',w/2,h*.30,34,(.75,.75,.88),ss(k,k+.3,u),'Uns Sans');e=k+.75;(dots(c,86,h*.42,20,t,CREAM,1-ss(e,e+.05,u)) if u<e else msg(c,26,h*.38,'ok',0,1,50,k=back(e,e+.3,u)))
    big(c,540,1035,570,body)
def pillars(c,u,t,at,d):   # the same talk, suddenly high above the ground
    k=at(2);dp=ss(k-.15,k+1.1,u);y0=GY-120;m=mix(0,330,dp);c.save()
    for i in range(5): glow(c,140+i*210,GY+40+20*math.sin(t+i),230,(.95,.55,.45),.13*dp)
    g=C.LinearGradient(0,y0,0,y0+520);g.add_color_stop_rgb(0,*mix((.42,.22,.40),(.55,.28,.42),dp));g.add_color_stop_rgb(1,.12,.06,.18)
    gap=mix(0,1,ss(k-.15,k+.35,u))
    c.set_source(g)
    if gap<=0: c.rectangle(-300,y0,1700,900);c.fill()
    else:
        for x in(255,825): c.rectangle(x-mix(300,130,gap),y0,mix(600,260,gap),900);c.fill()
        c.rectangle(-300,y0+m*2.2,1700,900);c.set_source_rgb(.10,.05,.16);c.fill()
    c.restore();fun=1-ss(k-.2,k+.2,u);wb=dp*.05*math.sin(t*3.1)
    a=person(c,255,y0,640,A,t,look=.8,smile=mix(.6,.2,dp),hr=(.10,.20),br=1,hl=(-.05,.33));b=person(c,825,y0,640,B,t,look=-.8,lookv=.35*dp,smile=mix(.6,-.22,dp),brow=.8*dp,blush=.4+.4*dp,glowh=.4+.6*dp,lean=wb,hl=mix((-.10,.20),(-.24,.02),dp),hr=mix((.05,.33),(.24,.02),dp),bl=-1,br=mix(-1.0,1.0,dp))
    if fun>0 and u>at(1): 
        for i in range(4): e=((u*.7)+i/4)%1;heart(c,mix(740,340,e),900-120*math.sin(e*math.pi)-20*i,20,GOLD,.8*fun*math.sin(e*math.pi))
    thread(c,a['heart'],b['heart'],60+80*dp,.35+.5*dp,t)
def edit(c,u,t,at,d):
    k=at(1);l=at(2);W_=['I loved today','today was fun','that was nice','thanks for today'];step=(l-k-.1)/4;i=int(max(0,min(3,(u-k)/step)));f=max(0,min(1,(u-k-i*step)/step))
    def body(w,h):
        msg(c,26,70,'today was perfect',0,1,42);yb=h-150;rr(c,24,yb,w-48,92,46);c.set_source_rgba(1,1,1,.14);c.fill()
        if u<k: dots(c,w/2,yb+50,22,t,CREAM,.8)
        elif u<l: s=W_[i];n=int(len(s)*(ss(0,.45,f)-ss(.72,1,f)));txt(c,s[:n],58,yb+61,44,CREAM,1,'Uns Sans','l')
        for j in range(4):   # crossed-out drafts pile up
            o=ss(k+(j+1)*step-.12,k+(j+1)*step+.1,u)*(1-ss(l,l+.35,u))
            if o>0: y=196+j*96;msg(c,w-26,y,W_[j],1,.34*o,38,(.85,.85,.95));ww=tw(c,W_[j],38,'Uns Sans');c.set_source_rgba(.95,.45,.42,o);c.set_line_width(5);c.new_path();c.move_to(w-46-ww-4,y+34);c.line_to(w-44,y+34);c.stroke()
        e=ss(l+.55,l+.95,u)
        if e>0: msg(c,w-26,mix(yb,200,e),'okay',1,e,52)
    big(c,540,1035,570,body)
def waiting(c,u,t,at,d):
    floor(c,GY,(.8,.8,1),.12);k1,k2=at(1),at(2);ga,gb=ss(k1-.1,k1+.4,u),ss(.7,1.2,u)
    a=P_(c,235,670,A,t,look=.35+.2*math.sin(t),lookv=.6,smile=-.08,brow=.3,glowh=.25+.5*ga,shade=.12,**hold_r);sp(c,a['hand'][0]+8,a['hand'][1]-30,.12,1);b=P_(c,845,670,B,t,look=-.35+.2*math.sin(t*.9),lookv=.6,smile=-.08,brow=.3,glowh=.25+.5*gb,shade=.12,**hold_l);sp(c,b['handl'][0]-8,b['handl'][1]-30,-.12,1)
    x,y,r=540,900,128;glow(c,x,y,300,(.8,.8,1),.22);c.arc(x,y,r,0,7);c.set_source_rgba(.13,.12,.28,1);c.fill_preserve();c.set_source_rgb(*CREAM);c.set_line_width(8);c.stroke();sp_=1+3*ss(k2-.2,k2+.6,u);an=u*2.2*sp_*.7
    for q in range(12): z=q*math.pi/6;c.arc(x+math.cos(z)*r*.80,y+math.sin(z)*r*.80,5,0,7);c.set_source_rgba(*CREAM,.7);c.fill()
    for ln,wd,z,cc in((.42,11,an/12,CREAM),(.66,7,an,GOLD)): c.new_path();c.move_to(x,y);c.line_to(x+math.sin(z)*r*ln,y-math.cos(z)*r*ln);c.set_line_width(wd);c.set_line_cap(1);c.set_source_rgb(*cc);c.stroke()
    for X,g in((330,ga),(750,gb)):
        if g>0: bubble(c,X,730,['      '],50,(.90,.90,.98),PLUM,g,-60 if X<540 else 60,s=back(0,.4,g));dots(c,X,690,24,t+X,PLUM,g)
def misread(c,u,t,at,d):
    floor(c,GY,GOLD,.13);k=at(1);l=k+1.9;z=ss(l+.1,l+.6,u);rv=ss(at(2)-.1,at(2)+.6,u)
    a=P_(c,265,670,A,t,look=.75,lookv=-.35,smile=-.15+.1*rv,brow=.6,blush=.3,glowh=.6,hr=(.04,.13),br=1,hl=(-.05,.33));b=P_(c,820,670,B,t,look=-.75,lookv=-.1,smile=-.12,brow=.5*rv,blush=.7*rv,glowh=.9*rv,hl=(-.05,.33))
    e=ss(k+.4,k+.8,u);cloudt(c,300,600,360,130,e,CREAM,-.4);txt(c,'I’m scared',300,618,52,PLUM,e,'Uns Sans')
    o=z*(1-rv);cloudt(c,775,600,390,130,o,(.68,.68,.78),.6);txt(c,'they don’t care',775,618,48,(.24,.22,.34),o,'Uns Sans');cloudt(c,775,600,360,130,rv,CREAM,.6);txt(c,'I’m scared',775,618,52,PLUM,rv,'Uns Sans')
    if rv>0: thread(c,a['heart'],b['heart'],90,rv,t)
def door(c,u,t,at,d):
    floor(c,GY,(1,1,1),.10);k=at(2);op=ss(k+1.3,k+2.0,u);kn=ss(at(1),at(1)+.4,u);X,Y,wd,hh=560,GY,250,640
    if op>0: glow(c,X+80,1040,720,GOLD,.6*op)
    b=P_(c,mix(850,800,op),660,B,t,look=-.8,smile=mix(-.1,.55,op),shade=.45*(1-op),blush=.6*op,glowh=mix(.3,1,op),lookv=.4*(1-op),hl=(-.05,.33))
    c.set_source_rgb(.16,.13,.25);c.rectangle(X-wd/2-18,Y-hh-18,18,hh+18);c.rectangle(X+wd/2,Y-hh-18,18,hh+18);c.rectangle(X-wd/2-18,Y-hh-18,wd+36,18);c.fill()
    if op>0: g=C.LinearGradient(X-wd/2,0,X+wd/2,0);g.add_color_stop_rgba(0,1,.9,.65,.55*op);g.add_color_stop_rgba(1,1,.8,.5,.25*op);c.set_source(g);c.rectangle(X-wd/2,Y-hh,wd,hh);c.fill()
    w=wd*(1-.80*op);sk=-40*op;c.new_path();c.move_to(X+wd/2,Y-hh);c.line_to(X+wd/2-w,Y-hh+sk);c.line_to(X+wd/2-w,Y-sk*.5);c.line_to(X+wd/2,Y);c.close_path();c.set_source_rgb(*mix((.36,.27,.46),(.50,.35,.50),op));c.fill();c.arc(X+wd/2-w+22,Y-hh*.47,11,0,7);c.set_source_rgb(*GOLD);c.fill()
    kk=.03*math.sin(max(0,u-k)*22)*(1-ss(k+.7,k+.8,u))*(u>k);a=P_(c,230,670,A,t,look=.8,smile=mix(.05,.55,op),shade=.25*(1-op),blush=.4*op,glowh=mix(.35,1,op),hr=mix((.06,.33),(.20+kk,.06),kn),br=mix(-1.0,1.0,kn),hl=(-.05,.33))
    if u>k+.5: bubble(c,330,700,['you okay?'],52,GOLD,PLUM,1,-50,s=back(k+.5,k+.9,u))
    if op>0: thread(c,a['heart'],b['heart'],60,op,t,n=op)
# ------------------------------------------------ film: more attractive
def h_attr(c,u,t,at,d):
    floor(c,GY,GOLD,.18);k=at(1);x=mix(500,560,ss(0,3,u));e=ss(.2,1.4,u)
    for i,(X,g) in enumerate(((110,G(1)),(300,G(0)),(800,G(4)),(975,G(3)))): person(c,X,GY-95+(i%2)*20,540,g,t,look=mix(.5 if X>540 else -.5,(.9 if X<540 else -.9),ss(.2+i*.15,.6+i*.15,u)),smile=.3*e,shade=.12,shadow=.4)
    glow(c,x,1010,520,GOLD,.62);st=math.sin(t*5.5)*.03;a=P_(c,x,730,A,t,look=.25,lookv=-.1,smile=.6,glowh=.9,blush=.35,hl=(-.09,.31),hr=(.09,.31),fl=-.05-st,fr=.05+st,lean=.01)
    for i in range(10): z=i*.63+t*.5;r=300+30*math.sin(t*2+i);c.arc(x+math.cos(z)*r*.8,1000+math.sin(z)*r*1.1,5+i%3*2,0,7);c.set_source_rgba(*CREAM,.55);c.fill()
def aura(c,u,t,at,d):
    floor(c,GY,(1,1,1),.10);e=ss(at(0)+.5,at(0)+2.3,u);x=mix(80,540,ss(0,1.5,u));st=math.sin(t*6)*(1-ss(1.3,1.6,u));glow(c,x,1040,260+560*e,GOLD,.55)
    cols=[A,B,F,B]
    for i,X in enumerate((150,340,745,935)):
        g=dict(G(i));near=ss(.3+i*.35,1.0+i*.35,u);tg=[F,B,A,F][i]
        for q in('col','dk','skin','hair'): g[q]=mix(tuple(g[q]),tuple(tg[q]),.8*near)
        person(c,X,GY-90+(i%2)*20,540,g,t,look=.85 if X<540 else -.85,smile=mix(-.1,.55,near),shadow=.4,glowh=.6*near)
    P_(c,x,690,A,t,look=.5,smile=.6,glowh=1,blush=.4,fl=-.05-.07*st,fr=.05+.07*st,hl=(-.09+.05*st,.31),hr=(.09-.05*st,.31))
def phonedown(c,u,t,at,d):
    floor(c,GY,(.8,.9,1),.13);k=at(1);l=at(2);dn=ss(.7,1.4,u);gf=ss(k,k+.8,u);gv=ss(l,l+1.0,u);table(c,540,1085,300,(.13,.13,.26))
    a=P_(c,235,670,A,t,look=.8,smile=mix(-.12,.6,ss(1.2,2.0,u)),blush=.6*gv,glowh=gv,hr=mix((.06,.33),(.15,.17),gv),br=mix(-1.0,1.0,gv),hl=(-.05,.33))
    b=P_(c,850,670,B,t,look=-.8,lookv=mix(.75,0,dn),smile=mix(0,.45,dn),glowh=.9*gf,hl=mix((-.125,.175),(-.13,.19),dn),hr=mix((-.05,.21),(.05,.33),dn),bl=-1,br=-1)
    px,py=mix(b['handl'][0]-8,560,dn),mix(b['handl'][1]-34,1072,dn);c.save();c.translate(px,py);c.scale(1,mix(1,.22,dn));sp(c,0,0,mix(.12,1.57,dn),1-dn);c.restore()
    if gf>0:   # attention, wrapped like a present
        x=mix(b['handl'][0]-10,360,gv);y=mix(930,905,gv)-130*math.sin(gv*math.pi);s=back(k,k+.5,u);glow(c,x,y,240,GOLD,.7*gf);c.save();c.translate(x,y);c.scale(max(.05,s),max(.05,s));rr(c,-62,-44,124,104,10);c.set_source_rgb(.95,.47,.42);c.fill();rr(c,-72,-66,144,34,8);c.set_source_rgb(.99,.58,.48);c.fill();c.rectangle(-12,-66,24,126);c.set_source_rgb(*CREAM);c.fill()
        for q in(-1,1): c.save();c.translate(q*26,-84);c.rotate(q*.5);c.scale(1.5,1);c.arc(0,0,17,0,7);c.restore();c.set_line_width(9);c.stroke()
        c.restore()
def posture(c,u,t,at,d):
    floor(c,GY,GOLD,.15);o=ss(.75,1.6,u);k=at(1);l=at(2);wide=ss(k-.1,k+.7,u)*(1-ss(l+.1,l+.8,u)*.55);glow(c,540,980,300+420*o,GOLD,.10+.55*o)
    if o>0:
        for i in range(12):
            z=i*math.pi/6+t*.08;g=C.LinearGradient(540,960,540+math.cos(z)*560,960+math.sin(z)*560);g.add_color_stop_rgba(0,*GOLD,.0);g.add_color_stop_rgba(.45,*GOLD,.20*o);g.add_color_stop_rgba(1,*GOLD,0);c.set_source(g);c.new_path();c.move_to(540,960);c.line_to(540+math.cos(z-.09)*560,960+math.sin(z-.09)*560);c.line_to(540+math.cos(z+.09)*560,960+math.sin(z+.09)*560);c.close_path();c.fill()
    b=P_(c,540,mix(640,740,o),B,t,look=mix(.4,0,o),lookv=mix(.8,-.1,o),smile=mix(-.25,.6,o),brow=.6*(1-o),shade=.35*(1-o),tilt=.20*(1-o),lean=.05*(1-o),glowh=o,hl=mix(mix((.05,.15),(-.10,.31),o),(-.29,.10),wide),hr=mix(mix((-.05,.17),(.10,.31),o),(.29,.10),wide),bl=mix(-1.0,1.0,o)*(1-1.7*wide),br=mix(1.0,-1.0,o)*(1-1.7*wide))
    for i,(x,y) in enumerate(((205,760),(880,740),(170,960),(910,950),(240,1150),(850,1150))):
        s0=l+.9+i*.22;(u>s0) and msg(c,x-55,y-40,'yes',0,1,46,GOLD if i%2 else CREAM,k=back(s0,s0+.3,u))
def slowsmile(c,u,t,at,d):
    e=ss(at(0)+.5,at(0)+3.6,u);sy=mix(1500,930,e);glow(c,540,sy,900,(1,.80,.48),.75);c.arc(540,sy,330,0,7);c.set_source_rgba(1,.88,.60,.55);c.fill();floor(c,GY+90,GOLD,.18)
    c.save();c.translate(540,1120);c.scale(1.95,1.95);c.translate(-540,-(GY-520));P_(c,540,690,A,t,look=mix(-.55,.12,ss(.2,2.2,u)),lookv=mix(.45,-.03,ss(.2,2.0,u)),smile=mix(-.02,.399,min(1,e*1.1)) if e<.93 else .62,blush=.75*e,lids=.35*(1-e),tilt=.06*e,glowh=e,shadow=0);c.restore()
def kind(c,u,t,at,d):
    floor(c,GY,(.8,.9,1),.12);k1,k2,k3=at(1),at(1)+1.3,at(2);n=ss(.8,1.7,u);see=ss(k3,k3+.7,u)
    for i in range(70): x=(i*137)%1080+20*math.sin(i);y=(i*271+t*1500*(1+.2*(i%3)))%1500-60;(y<GY and not (330<x<700 and y>790)) and (c.new_path(),c.move_to(x,y),c.line_to(x-7,y+46),c.set_line_width(3),c.set_source_rgba(.75,.85,1,.28),c.stroke())
    old=dict(G(2));old.update(h='cap',hair=(.80,.80,.84),skin=(.86,.68,.58),col=(.56,.50,.46),dk=(.36,.30,.30),pants=(.30,.28,.32),tee=(.88,.86,.82))
    o_=P_(c,415,590,old,t,look=.8,lookv=-.2*n,smile=mix(-.25,.5,n),shade=.18*(1-n),lean=-.03,glowh=.5*n)
    b=P_(c,mix(660,600,n),670,B,t,look=-.75,smile=.45,shade=.30*n*0,glowh=.8*n,hl=mix((-.05,.20),(-.12,-.02),n),bl=-1,hr=(.05,.33));hx,hy=b['handl']
    c.save();c.translate(hx,hy);c.set_line_width(9);c.set_line_cap(1);c.set_source_rgb(.90,.86,.92);c.new_path();c.move_to(0,24);c.line_to(0,-196);c.stroke();c.new_path();c.arc(0,-168,190,math.pi,0);c.close_path();g=C.LinearGradient(-190,0,190,0);g.add_color_stop_rgb(0,.86,.36,.38);g.add_color_stop_rgb(1,1,.60,.48);c.set_source(g);c.fill()
    for q in(-1,0,1): c.new_path();c.arc(q*127,-168,63,math.pi,0);c.close_path();c.set_source_rgba(.40,.10,.20,.16);c.fill()
    c.restore();glow(c,480,1020,420,GOLD,.30*n);a=person(c,930,GY-40,560,A,t,look=-.85,smile=mix(.0,.6,see),blush=.8*see,glowh=see,shade=.25*(1-see),hl=mix((-.05,.33),(-.02,.12),see),bl=-1)
    if see>0: glow(c,*a['heart'],200,GOLD,.6*see)
def calm(c,u,t,at,d):
    floor(c,GY,(.7,.75,1),.12);moon(c,800,650,52);k=at(1);l=at(2);e=ss(l,l+1.2,u);r_=random.Random(3)
    for i in range(26): x,y=r_.random()*1080,520+r_.random()*430;c.arc(x,y,2+r_.random()*2,0,7);c.set_source_rgba(1,1,1,.35+.35*math.sin(t*1.4+i));c.fill()
    bench(c,540,640,(.15,.13,.29));glow(c,540,1080,520,GOLD,.15+.45*e)
    a=P_(c,mix(385,440,e),660,A,t,sit=1,look=mix(.1,.45,e),lookv=-.3*(1-e),smile=mix(.12,.45,e),blush=.5*e,glowh=.4+.6*e,hl=(.05,.235),hr=(.11,.235),lids=.25*e,tilt=.10*e);b=P_(c,mix(655,610,e),660,B,t,sit=1,look=mix(-.1,-.5,e),lookv=-.3*(1-e),smile=mix(.12,.45,e),blush=.5*e,glowh=.4+.6*e,hl=(.05,.235),hr=(.11,.235),tilt=-.08*e)
    thread(c,a['heart'],b['heart'],30,.4+.6*e,t,wob=.5)
    q=ss(at(0)+.8,at(0)+1.2,u)*(1-ss(k+.7,k+1.2,u));bubble(c,540,690,['        '],54,(.88,.88,.98),PLUM,.85*q,0,s=back(at(0)+.8,at(0)+1.2,u));dots(c,540,646,30,t*.5,(.4,.38,.55),q*.8)
def choose(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k=at(1);e=ss(k+.1,k+2.0,u);sh=.38*(1-e);glow(c,540,1010,300+480*e,GOLD,.2+.45*e);b=P_(c,665,690,B,t,look=-.35,smile=mix(-.02,.6,e),shade=sh,glowh=e,blush=.4*e,hr=(.07,.32),hl=(-.05,.33));a=P_(c,415,690,A,t,look=.35,smile=mix(-.02,.6,e),shade=sh,glowh=e,blush=.4*e,hl=(-.07,.32),hr=(.05,.33))
    for i in range(5):   # the five things, as five lights, coming home
        f=ss(k+.15+i*.28,k+1.0+i*.28,u);z=i*1.2566+t*.7;x0,y0=540+math.cos(z)*380,980+math.sin(z)*330;h_=a['heart'] if i%2 else b['heart'];x,y=mix(x0,h_[0],f),mix(y0,h_[1],f)-90*math.sin(f*math.pi)
        if f<1: glow(c,x,y,80,GOLD,.8);c.arc(x,y,24,0,7);c.set_source_rgb(*GOLD);c.fill();txt(c,str(i+1),x,y+11,32,PLUM,1,'Uns Sans')
    if e>0: thread(c,a['heart'],b['heart'],40,e,t)
# ------------------------------------------------ film: a friendship fading
def h_friend(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k=at(1);w=ss(.3,3.6,u);xa,xb=mix(330,255,w),mix(750,830,w);a=P_(c,xa,680,A,t,look=.8,smile=mix(.2,-.2,w),brow=.5*w,hr=mix((.15,.16),(.13,.20),w),br=1,hl=(-.05,.33));b=P_(c,xb,680,F,t,look=mix(-.7,.8,ss(1.2,1.8,u)),smile=.15,hl=(-.14,.18),bl=-1,hr=(.05,.33))
    p,q=a['hand'],b['handl']
    for i in range(6):   # a rope of six strands, letting go one by one
        br=ss(.5+i*.62,.85+i*.62,u) if i<5 else 0;sg=60+14*i;col_=[GOLD,(1,.6,.5),CREAM,(.55,.85,.78),(1,.72,.6),GOLD][i]
        for sd,(s,e) in enumerate(((0,.5-.38*br),(.5+.38*br,1))):
            c.new_path()
            for j in range(15): v=s+(e-s)*j/14;x=p[0]+(q[0]-p[0])*v;y=p[1]+(q[1]-p[1])*v+sg*4*v*(1-v)*.6+math.sin(v*22+i*1.05)*9*(1-br)+br*70*(abs(v-(0 if sd==0 else 1)))**1.3*2;(c.line_to if j else c.move_to)(x,y)
            c.set_line_width(6);c.set_line_cap(1);c.set_source_rgba(*col_,.95);c.stroke()
    glow(c,(p[0]+q[0])/2,p[1]+80,220,GOLD,.45*(1-w*.6))
def textfirst(c,u,t,at,d):
    k=at(1);S=['hey, how are you?','thinking of you','happy birthday!!','free this weekend?','miss you'];D_=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    def body(w,h):
        o=1-ss(k-.1,k+.3,u)
        for i,s in enumerate(S): s0=.05+i*.36;msg(c,w-26,60+i*150,s,1,o,42,k=back(s0,s0+.3,u));(u>s0+.2) and msg(c,26,60+i*150+88,'haha',0,.0,30)
        if u>k:
            for i,s in enumerate(D_): e=ss(k+.25+i*.30,k+.45+i*.30,u);y=70+i*112;txt(c,s,40,y+34,36,(.78,.80,.92),e,'Uns Sans','l');c.set_source_rgba(1,1,1,.14*e);c.set_line_width(3);c.new_path();c.move_to(130,y+22);c.line_to(w-40,y+22);c.stroke()
    big(c,540,1035,570,body)
def soon(c,u,t,at,d):
    floor(c,GY,GOLD,.13);k=at(1);n=max(0,u-k+.1)*2.6;i=int(n);f=n-i;M=['January','February','March','April','May','June','July','August','September','October'];x,y,w,h=540,950,470,470;a=P_(c,165,600,A,t,look=.8,smile=mix(.4,-.2,ss(k,k+1.4,u)),brow=.4*ss(k,k+1.4,u),hl=(-.05,.33));b=P_(c,925,600,F,t,look=-.6,smile=.4,hl=mix((-.05,.33),(-.12,.0),ss(.4,.8,u)*(1-ss(k,k+.5,u))),bl=-1)
    def page(m,sq=1,a_=1):
        c.save();c.translate(x,y-h/2);c.scale(1,max(.02,sq));rr(c,-w/2,0,w,h,26);c.set_source_rgba(.98,.96,.93,a_);c.fill();rr(c,-w/2,0,w,104,26);c.set_source_rgba(.93,.45,.42,a_);c.fill();c.rectangle(-w/2,60,w,44);c.fill();txt(c,M[m%10],0,70,56,CREAM,a_)
        for r in range(4):
            for q in range(6): rr(c,-w/2+34+q*70,140+r*78,50,52,10);c.set_source_rgba(.84,.80,.84,.55*a_);c.fill()
        c.restore()
    page(i+1 if u>k-.1 else 0);(u>k-.1) and page(i,math.cos(f*math.pi/2),1)
    for q in(-130,130): c.set_line_width(13);c.set_line_cap(1);c.set_source_rgb(.25,.18,.32);c.new_path();c.move_to(x+q,y-h/2-28);c.line_to(x+q,y-h/2+24);c.stroke()
    e=back(.55,.95,u);c.save();c.translate(x+(math.sin(i*2.1)*60 if u>k else 0),y+70+(math.cos(i*1.7)*50 if u>k else 0));c.rotate(-.12+.05*math.sin(i));c.scale(max(.02,e),max(.02,e));rr(c,-120,-54,240,108,20);c.set_source_rgb(*GOLD);c.fill();txt(c,'soon',0,20,70,PLUM,1,'Uns Ital');c.restore()
def news(c,u,t,at,d):
    floor(c,GY,(.8,.8,1),.12);k=at(1);l=ss(k,k+.8,u)
    def body(w,h):
        g=C.LinearGradient(0,0,0,h);g.add_color_stop_rgb(0,.35,.20,.46);g.add_color_stop_rgb(1,.98,.60,.44);c.set_source(g);c.paint();c.save();c.translate(w/2,h+70);c.scale(1.12,1.12);c.translate(0,-GY);person(c,0,GY,560,F,t,look=.1,smile=.65,hl=(-.17,-.17),hr=(.17,-.17),bl=-1,br=1,blush=.4);c.restore();r_=random.Random(7)
        for i in range(34): x=r_.random()*w;y=(r_.random()*h+t*170*(.6+r_.random()))%h;c.save();c.translate(x,y);c.rotate(t*3+i);c.rectangle(-7,-4,14,9);c.restore();c.set_source_rgba(*[GOLD,(1,.5,.5),CREAM,(.5,.85,.8)][i%4],.9);c.fill()
        rr(c,24,64,w-48,92,30);c.set_source_rgba(*CREAM,.96);c.fill();txt(c,'I got the job!',w/2,126,52,PLUM,1,'Uns Sans')
    big(c,700,985,450,body,.03,.5);a=P_(c,225,660,A,t,look=.8,lookv=0,smile=mix(.1,-.28,l),brow=.4+.4*l,shade=.22*l,glowh=.5*(1-.5*l),**hold_r);sp(c,a['hand'][0]+8,a['hand'][1]-30,.12,1-l*.7)
    if l>0: cloudt(c,235,650,280,120,l,(.90,.90,.98),-.3);c.save();c.translate(235,650);c.rotate(.12*math.sin(t*26)*(1-ss(k+.9,k+1.1,u)));c.set_line_width(20);c.set_line_cap(1);c.set_source_rgba(*mix((.93,.45,.42),GREY,ss(k+.9,k+1.4,u)),l);c.new_path();c.arc(0,34,58,math.pi*1.15,math.pi*1.85);c.stroke();c.restore();(u>k+1.2) and (c.set_source_rgba(.80,.25,.30,ss(k+1.2,k+1.5,u)),c.set_line_width(9),c.move_to(180,690),c.line_to(290,610),c.stroke())
def past(c,u,t,at,d):
    floor(c,GY,GOLD,.15);k=at(1);e=ss(k,k+.8,u);table(c,540,1110,330,(.24,.15,.16));memory.c=c
    for i,(x,y,r,s) in enumerate(((270,690,-.12,.62),(545,640,.05,.70),(815,690,.11,.62))):
        q=back(.25+i*.28,.7+i*.28,u);polaroid(c,x,y+10*math.sin(t*1.3+i),s*max(.03,q),r,memory(A,F,t,(.90,.72,.46),(.55,.36,.26)),1-.72*e)
    a=P_(c,235,640,A,t,look=.75,lookv=-.45*(1-e)+.5*e,smile=mix(.5,-.12,e),brow=.4*e,hr=mix((.14,.17),(.13,.22),e),br=1,hl=(-.05,.33),shade=.2*e);b=P_(c,845,640,F,t,look=mix(-.75,.6,e),lookv=-.45*(1-e)+.4*e,smile=mix(.5,0,e),hl=(-.13,.22),bl=-1,hr=(.05,.33),shade=.2*e)
    cup(c,450,1108,54,(.93,.84,.70),1-e,t);cup(c,620,1108,54,(.55,.80,.74),1-e,t)
    if e>0: bubble(c,540,960,['        '],52,(.95,.90,.84),PLUM,e,0,s=back(k,k+.4,u));dots(c,540,918,28,t*.6,(.55,.42,.42),e)
def lonely(c,u,t,at,d):
    floor(c,GY,(.6,.7,1),.10);k=at(0)+1.2;e=ss(k,k+2.0,u);bench(c,540,820,(.13,.13,.26));glow(c,810,1000,330,(.70,.82,1),.30)
    b=P_(c,mix(640,790,e),650,F,t,sit=1,look=.55,lookv=.6,smile=.3,hl=(.07,.19),hr=(.14,.17),bl=1,br=1);sp(c,b['hand'][0]+4,b['hand'][1]-30,.15,1)
    a=P_(c,mix(430,265,e),650,A,t,sit=1,look=mix(.75,-.3,ss(k+.9,k+1.6,u)),lookv=.55*e,smile=mix(.1,-.3,e),brow=.8*e,shade=.34*e,glowh=.35,hl=(.05,.235),hr=(.10,.235),tilt=-.06*e)
    x0,x1=a['heart'][0]+60,b['heart'][0]-60
    for i in range(int((x1-x0)/34)): c.arc(x0+i*34,a['heart'][1]+10*math.sin(i+t),5,0,7);c.set_source_rgba(.8,.85,1,.55*(1-.6*e));c.fill()
    for i in range(24): x=(i*i*37+i*113)%420+320+14*math.sin(t+i);y=(i*i*91+i*57+t*(34+i%5*7))%600+640;c.arc(x,y,3.5,0,7);c.set_source_rgba(.85,.92,1,.5*e);c.fill()
def water(c,u,t,at,d):
    floor(c,GY,(1,1,.9),.12);k=at(2);w=ss(at(1)+2.3,at(1)+2.8,u);g=ss(at(1)+2.7,k+1.2,u);lit=ss(k,k+1.0,u)
    if g: glow(c,540,1050,700,GOLD,.5*g)
    sh=.32*(1-g);a=P_(c,235,670,A,t,look=.8,lookv=.3*(1-lit),smile=mix(-.1,.6,g),shade=sh,glowh=mix(.3,1,g),hr=mix((.06,.33),(.20,.05),w),br=mix(-1.0,1.0,w),hl=(-.05,.33),blush=.4*lit);b=P_(c,850,670,F,t,look=mix(.7,-.8,ss(k-.3,k+.3,u)),smile=mix(0,.6,lit),shade=sh,glowh=lit,blush=.4*lit,hl=mix((-.05,.33),(-.12,.12),lit),bl=-1)
    x=540;c.new_path();c.move_to(x-74,GY-128);c.line_to(x+74,GY-128);c.line_to(x+54,GY);c.line_to(x-54,GY);c.close_path();c.set_source_rgb(.80,.42,.36);c.fill();rr(c,x-84,GY-150,168,36,8);c.set_source_rgb(.90,.50,.42);c.fill()
    hh=mix(170,330,g);bd=mix(120,6,g);tip=(x+bd,GY-150-hh+bd*1.0);gc=mix((.50,.46,.34),(.42,.78,.52),g);c.set_source_rgb(*gc);c.set_line_width(12);c.set_line_cap(1);c.new_path();c.move_to(x,GY-148);c.curve_to(x,GY-150-hh*.6,x+bd*.2,GY-150-hh*1.05,*tip);c.stroke()
    for i,(v,s) in enumerate(((.25,-1),(.42,1),(.60,-1),(.76,1))): lx,ly=x+bd*v*v,GY-150-hh*v*(1 if g>.5 else .95);c.save();c.translate(lx,ly);c.rotate(s*mix(1.9,.62,g) if s>0 else -mix(1.9,.62,g)+math.pi);c.scale(1,.42);c.arc(46*mix(.7,1,g),0,46*mix(.7,1,g),0,7);c.restore();c.set_source_rgb(*gc);c.fill()
    fl_=ss(.55,1,g)
    for i in range(6): z=i*1.047+t*.12;c.arc(tip[0]+math.cos(z)*34*fl_,tip[1]+math.sin(z)*34*fl_,30*fl_+4,0,7);c.set_source_rgb(*mix((.50,.40,.34),(1,.62,.56),g));c.fill()
    c.arc(*tip,20*fl_+6,0,7);c.set_source_rgb(*mix((.45,.36,.30),GOLD,g));c.fill()
    if w>0:   # a small watering can
        hx,hy=a['hand'];c.save();c.translate(hx+30,hy);c.rotate(.50*w*(1-ss(k+.8,k+1.4,u)));rr(c,-14,-30,92,78,12);c.set_source_rgb(.62,.74,.90);c.fill();c.new_path();c.move_to(76,26);c.line_to(134,-26);c.set_line_width(15);c.stroke();c.new_path();c.arc(-10,8,32,1.4,4.9);c.set_line_width(10);c.stroke();c.restore()
        if u<k+.9:
            for i in range(9): e=(t*1.7+i/9)%1;c.arc(hx+148+18*math.sin(i*2),hy+44+e*170,5,0,7);c.set_source_rgba(.72,.88,1,.9*w*(1-e*.5));c.fill()
    if lit>0: thread(c,(a['heart'][0]+20,a['heart'][1]),b['heart'],-60,lit,t,n=lit)
for _n in('h_miss typing sends photo asks watch reason hello h_quiet chatdrop pillars edit waiting misread door h_attr aura phonedown posture slowsmile kind calm choose h_friend textfirst soon news past lonely water').split(): SC[_n]=globals()[_n]
