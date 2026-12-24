# film 006: they feel safe
SKY.update({'h_safe':((.05,.09,.20),(.17,.21,.42),(.86,.55,.46)),'drive':((.02,.04,.13),(.06,.11,.29),(.22,.26,.50)),'receipt':((.12,.09,.22),(.34,.22,.42),(.96,.68,.48)),'mess':((.05,.14,.18),(.12,.31,.35),(.72,.66,.50)),'lift':((.13,.07,.13),(.42,.20,.26),(.96,.62,.42)),'film':((.05,.03,.14),(.20,.09,.33),(.62,.27,.46)),'mask':((.06,.07,.17),(.24,.19,.36),(.90,.60,.46))})
def sofa(c,x,w,col,dk,top=1000,seat=1225):
    c.set_source_rgb(*dk)
    for q in(-.42,.42): rr(c,x+w*q-13,GY-34,26,36,8);c.fill()
    rr(c,x-w*.46,top,w*.92,GY-20-top,56);g=C.LinearGradient(0,top,0,GY);g.add_color_stop_rgb(0,*mix(col,(1,.9,.8),.14));g.add_color_stop_rgb(1,*dk);c.set_source(g);c.fill()
    c.set_source_rgba(*dk,.7);c.set_line_width(5);c.new_path();c.move_to(x,top+22);c.line_to(x,seat);c.stroke()
    for q in(-1,1): rr(c,x+(q*w*.215)-w*.21,seat,w*.42,92,26);c.set_source_rgb(*mix(col,(1,.9,.8),.10));c.fill()
    rr(c,x-w*.44,seat+84,w*.88,62,18);c.set_source_rgb(*mix(col,dk,.55));c.fill()
    for q in(-1,1): rr(c,x+q*w*.47-46,seat-78,92,GY-26-seat+78,42);c.set_source_rgb(*mix(col,dk,.28));c.fill()
def lamp(c,x,y0,a=1,t=0):
    c.set_source_rgb(.16,.12,.24);c.rectangle(x-5,y0+90,10,GY-y0-92);c.fill();rr(c,x-52,GY-14,104,14,7);c.fill();glow(c,x,y0+80,330,(1,.80,.50),.55*a)
    c.new_path();c.move_to(x-42,y0);c.line_to(x+42,y0);c.line_to(x+78,y0+104);c.line_to(x-78,y0+104);c.close_path();c.set_source_rgb(*mix((.45,.36,.44),(1,.86,.60),a));c.fill()
def h_safe(c,u,t,at,d):
    floor(c,GY,(1,.85,.65),.16);k=at(1);f=ss(.25,1.05,u);tv=.5+.18*math.sin(t*7)+.12*math.sin(t*11.3);glow(c,540,1180,700,(.55,.75,1),.30*tv);lamp(c,955,700,.9)
    sofa(c,520,830,(.36,.50,.62),(.16,.23,.36));w=ss(.75,1.3,u);cz=ss(k,k+1.2,u);h=760;zz=1+.10*ss(k-.2,k+2.6,u);c.save();c.translate(540,1050);c.scale(zz,zz);c.translate(-540,-1050)
    a=P_(c,360,h,A,t,sit=1,look=mix(-.15,.62,w),lookv=mix(-.1,.5,w),smile=mix(.05,.38,ss(1.3,2.1,u)),brow=.7*w*(1-ss(1.6,2.2,u)),blush=.55*w,glowh=.25+.6*w,hl=(.03,.235),hr=(.09,.24),tilt=.10*ss(1.5,2.3,u))
    br=.012*math.sin(t*1.7)
    b=P_(c,mix(655,628,f),h,B,t,sit=1,look=mix(-.1,-.35,f),lookv=.3*f,smile=mix(-.05,.22,f),mouth_o=1.1*(1-ss(.15,.5,u)),lids=mix(.75,1.25,ss(.1,.6,u)),lean=-.17*f+br*.4,tilt=-.34*f+br,glowh=.45+.55*f,blush=.35,hl=(-.01,.24),hr=(.07,.25))
    thread(c,a['heart'],b['heart'],46,.9*f,t,n=max(.02,f))
    for i in range(3):   # asleep
        e=((u-.9)*.36+i/3)%1
        if u>.9+i*.45: txt(c,'z',b['head'][0]+70+e*120+12*math.sin(t*2+i),b['head'][1]-50-e*150,44+34*e,CREAM,.95*math.sin(e*math.pi),'Uns Ital')
    if cz>0:   # a blanket, pulled over both
        y=mix(1330,1140,cz);g=C.LinearGradient(0,y,0,1360);g.add_color_stop_rgb(0,1,.74,.50);g.add_color_stop_rgb(1,.80,.40,.38);hm=1318
        c.new_path();c.move_to(250,y+70);c.curve_to(300,y+10,400,y+42,470,y+40);c.curve_to(560,y+36,600,y+58,680,y+52);c.curve_to(780,y+44,872,y+40,884,y+110)
        c.curve_to(892,y+140,900,hm-60,892,hm)
        for i in range(8): x1=892-i*82;c.curve_to(x1-20,hm+26,x1-62,hm+26,x1-82,hm+8*(i%2))
        c.curve_to(232,hm-60,236,y+130,250,y+70);c.close_path();c.push_group();c.set_source(g);c.fill_preserve();c.clip()
        for i in range(7): c.set_source_rgba(1,.93,.80,.35);c.rectangle(250+i*96,y-40,26,460);c.fill()
        for i in range(3): c.set_source_rgba(.55,.18,.26,.20);c.rectangle(230,y+44+i*66,700,20);c.fill()
        c.reset_clip();c.pop_group_to_source();c.paint_with_alpha(ss(0,.25,cz))
    c.restore()
def drive(c,u,t,at,d):   # a car at night, coming towards us
    k=at(2);l=at(3);e=ss(k,k+1.4,u);hz=900
    g=C.LinearGradient(0,hz,0,1560);g.add_color_stop_rgba(0,.07,.08,.18,.2);g.add_color_stop_rgba(1,.05,.05,.13,1);c.set_source(g);c.new_path();c.move_to(480,hz);c.line_to(600,hz);c.line_to(1500,1920);c.line_to(-420,1920);c.close_path();c.fill()
    moon(c,900,610,34)
    for i in range(6):   # street lights slide away behind the car
        z=(1-((t*.22+i/6)%1));s=z**2.2
        for q in(-1,1): x=540+q*(70+760*s);y=hz-20-430*s;a_=min(1,s*5)*(1-ss(.85,1,z)*.6);c.set_source_rgba(.24,.24,.40,a_);c.set_line_width(2+12*s);c.new_path();c.move_to(x,hz+20+560*s);c.line_to(x,y);c.stroke();glow(c,x,y,30+190*s,(1,.80,.50),.85*a_);c.arc(x,y,4+15*s,0,7);c.set_source_rgba(1,.92,.72,a_);c.fill()
    by=3*math.sin(t*9)+2*math.sin(t*5.3);c.save();c.translate(0,by)
    glow(c,540,1440,560,(0,0,.03),.7,.16)
    for q in(-1,1): rr(c,540+q*318-58,1300,116,150,26);c.set_source_rgb(.05,.05,.10);c.fill()
    def ws(): c.new_path();c.move_to(262,712);c.curve_to(400,684,680,684,818,712);c.curve_to(870,820,905,960,922,1088);c.line_to(158,1088);c.curve_to(175,960,210,820,262,712);c.close_path()
    ws();c.set_source_rgb(.62,.27,.32);c.set_line_width(60);c.set_line_join(1);c.stroke_preserve();c.set_source_rgb(.10,.11,.24);c.fill()
    c.save();ws();c.clip();glow(c,540,960,520,(1,.78,.50),.24+.40*e)
    for x in(352,728): rr(c,x-105,800,210,330,60);c.set_source_rgb(.19,.16,.30);c.fill();rr(c,x-58,742,116,86,30);c.fill()
    h=770;gy=880+.864*h;b=person(c,352,gy,h,B,t,look=.12+.45*e,lookv=-.05,smile=mix(.12,.38,e),glowh=.35+.6*e,blush=.3*e,hl=(-.09,.20),hr=(.10,.20),bl=-1,br=1,shadow=0);a=person(c,728,gy,h,A,t,look=mix(.75,-.5,ss(k+.1,k+.9,u)),lookv=-.1,smile=mix(.12,.42,e),tilt=mix(.10,-.06,e),glowh=.35+.6*e,blush=.3*e,hl=(-.03,.30),hr=(.05,.30),shadow=0)
    thread(c,b['heart'],a['heart'],22,.35+.6*e,t,wob=.5)
    c.new_path();c.save();c.translate(352,1090);c.scale(1,.62);c.arc(0,0,122,0,7);c.restore();c.set_line_width(20);c.set_source_rgb(.07,.07,.13);c.stroke()
    q=((t*.55)%2.2);g=C.LinearGradient(100+q*560,700,420+q*560,1100);g.add_color_stop_rgba(0,1,1,1,0);g.add_color_stop_rgba(.5,1,.95,.85,.13);g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.paint();c.restore()
    c.new_path();c.move_to(140,1090);c.curve_to(400,1068,680,1068,940,1090);c.curve_to(985,1130,992,1250,985,1350);c.curve_to(980,1385,960,1392,930,1392);c.line_to(150,1392);c.curve_to(120,1392,100,1385,95,1350);c.curve_to(88,1250,95,1130,140,1090);c.close_path();g=C.LinearGradient(0,1080,0,1392);g.add_color_stop_rgb(0,.93,.47,.42);g.add_color_stop_rgb(1,.52,.20,.30);c.set_source(g);c.fill()
    c.set_source_rgba(1,.85,.75,.35);c.set_line_width(5);c.new_path();c.move_to(190,1120);c.curve_to(420,1096,660,1096,890,1120);c.stroke()
    rr(c,380,1226,320,70,26);c.set_source_rgb(.20,.09,.17);c.fill()
    for i in range(4): c.rectangle(404,1240+i*13,272,4);c.set_source_rgba(1,.8,.7,.28);c.fill()
    rr(c,90,1330,900,42,20);c.set_source_rgb(.80,.78,.86);c.fill();rr(c,452,1318,176,60,10);c.set_source_rgb(*CREAM);c.fill();txt(c,'SHHH',540,1362,42,PLUM,1,'Uns Sans')
    for q in(-1,1): glow(c,540+q*318,1240,270,(1,.92,.70),.75);c.arc(540+q*318,1240,56,0,7);c.set_source_rgb(1,.97,.86);c.fill();c.arc(540+q*318,1240,56,0,7);c.set_source_rgb(.80,.78,.86);c.set_line_width(9);c.stroke()
    c.restore()
def receipt(c,u,t,at,d):   # the whole ordinary day, printed out
    floor(c,GY,GOLD,.16);k=at(1);l=at(2);R=['the bus was late','lost one sock','sandwich: fine','saw a dog','another dog'];n=ss(.5,k+2.6,u);got=ss(l,l+.9,u)
    a=P_(c,170,620,A,t,look=.8,lookv=mix(0,.25,ss(k,k+1,u)*(1-got)),smile=mix(.25,.62,ss(k+1.2,k+2.2,u)),blush=.5*got,glowh=.3+.7*got,hr=(.25,.10),br=1,hl=(-.05,.33))
    b=P_(c,910,620,B,t,look=-.8,smile=.38,mouth_o=.75*max(0,math.sin(t*8))*(1-ss(k+2.6,k+2.8,u)),blush=.3,glowh=.6+.4*got,hl=(-.25,.02),bl=-1,hr=mix((.05,.33),(.17,.03+.025*math.sin(t*5)),ss(.3,.8,u)*(1-got)),br=mix(-1.0,1.0,ss(.3,.8,u)*(1-got)))
    w=372;y0=mix(790,610,ss(.5,2.2,u));H_=130+n*565;c.save();c.translate(540,y0);c.rotate(.012*math.sin(t*1.4));glow(c,0,H_/2,430,(1,.9,.7),.35+.3*got)
    c.new_path();c.move_to(-w/2,0)
    for i in range(12): c.line_to(-w/2+(i+.5)*w/12,-13);c.line_to(-w/2+(i+1)*w/12,0)
    c.line_to(w/2,H_)
    for i in range(12): c.line_to(w/2-(i+.5)*w/12,H_+13);c.line_to(w/2-(i+1)*w/12,H_)
    c.close_path();c.set_source_rgb(.99,.97,.93);c.fill_preserve();c.save();c.clip();txt(c,'my day',0,74,62,PLUM,1,'Uns Ital')
    def dash(y):
        for i in range(12): c.rectangle(-w/2+28+i*27,y,15,4);c.set_source_rgba(*PLUM,.45);c.fill()
    dash(104)
    for i,s in enumerate(R): txt(c,s,-w/2+30,174+i*76,41,PLUM,ss(172+i*76,190+i*76,H_),'Uns Sans','l')
    dash(526);txt(c,'total:',-w/2+30,596,42,PLUM,1,'Uns Sans','l')
    e=back(l+.15,l+.6,u)
    if u>l+.15: heart(c,w/2-74,586,46*max(.02,e),(.95,.42,.42))
    elif u>k+2.3: txt(c,'nothing',w/2-30-tw(c,'nothing',42,'Uns Sans'),596,42,(.80,.30,.32),ss(k+2.3,k+2.5,u)*(1-ss(l-.05,l+.15,u)),'Uns Sans','l')
    c.restore();c.new_path();c.restore()
    if got: thread(c,(a['heart'][0]+16,a['heart'][1]),b['heart'],-150,0*got,t)
def cloth(c,x,y,w,h,col,r=0,a=1):
    c.save();c.translate(x,y);c.rotate(r);c.new_path();c.move_to(-w/2,h*.2);c.curve_to(-w*.55,-h*.5,-w*.15,-h*.75,w*.08,-h*.5);c.curve_to(w*.30,-h*.8,w*.58,-h*.3,w/2,h*.25);c.curve_to(w*.52,h*.75,w*.30,h*.45,w*.16,h*.62);c.curve_to(0,h*.8,-w*.15,h*.42,-w*.30,h*.62);c.curve_to(-w*.48,h*.75,-w*.5,h*.5,-w/2,h*.2);c.close_path();c.set_source_rgba(*col,a);c.fill()
    c.set_source_rgba(*mix(col,(.1,.05,.2),.5),.5*a);c.set_line_width(4);c.new_path();c.move_to(-w*.22,-h*.25);c.curve_to(-w*.10,0,-w*.2,h*.2,-w*.12,h*.4);c.move_to(w*.18,-h*.3);c.curve_to(w*.10,0,w*.25,h*.1,w*.2,h*.4);c.stroke();c.restore()
def mess(c,u,t,at,d):   # the curtain opens on a real room
    floor(c,GY,(1,.95,.8),.16);k=at(1);l=at(2);op=ss(.75,1.7,u);ok=ss(l+.2,l+1.0,u)
    rr(c,392,560,300,330,14);c.set_source_rgb(.90,.86,.80);c.fill();c.rectangle(408,576,268,298);g=C.LinearGradient(0,576,0,874);g.add_color_stop_rgb(0,.98,.70,.50);g.add_color_stop_rgb(1,.99,.86,.62);c.set_source(g);c.fill();c.set_source_rgb(.90,.86,.80);c.rectangle(536,576,12,298);c.fill();c.rectangle(408,716,268,12);c.fill();glow(c,540,730,380,(1,.85,.6),.4)
    X=545;c.set_source_rgb(.42,.25,.24)
    rr(c,X-150,960,26,GY-960,10);c.fill();rr(c,X-150,1170,290,30,10);c.fill();rr(c,X+112,1190,24,GY-1190,8);c.fill();rr(c,X-150,960,150*0+26,20,8);c.fill()
    P=[(0,1150,270,110,(.93,.90,.86),0),(-26,1092,240,110,(.45,.62,.90),.1),(34,1040,220,104,(.95,.56,.46),-.12),(-14,986,190,100,(.98,.80,.46),.1),(22,934,150,90,(.52,.76,.68),-.1)]
    for i,(x,y,w,h,cl,r) in enumerate(P):
        e=1 if i<3 else ss(k+.25+(i-3)*.5,k+.65+(i-3)*.5,u)
        if e>0: cloth(c,X+x+5*math.sin(t*2+i)*(i>2),mix(y-420,y,e),w,h,cl,r+.5*(1-e),min(1,e*4))
    cloth(c,330,1372,150,62,(.62,.52,.86),.05);cloth(c,712,1376,120,54,(.95,.56,.46),-.1)   # on the floor
    for i in range(3): rr(c,404+4*(i%2),1378-i*17,96,13,6);c.set_source_rgb(*[(.95,.93,.90),(.70,.80,.92),(.95,.93,.90)][i]);c.fill()
    a=P_(c,890,650,A,t,look=mix(-.7,-.85,op),lookv=.1,smile=mix(.2,.58,ok),brow=.6*op*(1-ok),blush=.4*ok,glowh=.3+.6*ok,hl=(-.05,.33),hr=mix((.05,.33),(.03,.02),op*(1-ok)),br=mix(-1.0,-1.0,0))
    b=P_(c,195,650,B,t,look=.75,lookv=-.45*ss(k+1.5,k+1.9,u)*(1-ss(l-.2,l,u)),smile=mix(.05,.5,ss(k+.3,k+1,u)),blush=.7*op,glowh=.4+.6*ok,hl=mix((-.05,.33),(-.075,.19),ss(k,k+.5,u)*(1-ok)),bl=1,hr=mix((.05,.33),(.075,.19),ss(k,k+.5,u)*(1-ok)),br=-1)
    c.save();c.translate(*b['head']);r=b['r'];wild=ss(k+1.3,k+1.8,u);c.set_line_cap(1)   # hair with a will of its own
    for i,(an,ln) in enumerate(((-2.5,.55),(-2.0,.75),(-1.55,.62),(-1.1,.80),(-.65,.55))):
        q=an+.10*math.sin(t*5+i);x0,y0=math.cos(an)*r*1.10,math.sin(an)*r*1.28;s=ln*r*wild;c.new_path();c.move_to(x0,y0);c.curve_to(x0+math.cos(q)*s*.6,y0+math.sin(q)*s*.6,x0+math.cos(q+.5)*s,y0+math.sin(q+.5)*s,x0+math.cos(q+.9)*s*1.05,y0+math.sin(q+.9)*s*1.05);c.set_line_width(r*.17);c.set_source_rgba(*B['hair'],min(1,wild*4));c.stroke()
    c.restore()
    if ok: thread(c,b['heart'],a['heart'],-40,.9*ok,t,n=ok)
    if op<1:   # curtain
        w=mix(560,30,op);x0=300;c.rectangle(x0-20,528,620,14);c.set_source_rgba(.93,.80,.55,1-ss(.8,1,op));c.fill();c.push_group();n=9
        for i in range(n):
            g=C.LinearGradient(x0+i*w/n,0,x0+(i+1)*w/n,0);g.add_color_stop_rgb(0,.56,.27,.38);g.add_color_stop_rgb(.5,.86,.46,.48);g.add_color_stop_rgb(1,.52,.24,.36);c.set_source(g);c.rectangle(x0+i*w/n,540,w/n+1,GY-546+6*math.sin(i*2+t*3));c.fill()
        c.pop_group_to_source();c.paint_with_alpha(1-ss(.8,1,op))
def lift(c,u,t,at,d):   # a sofa has two ends
    floor(c,GY,GOLD,.16);k=at(1);l=at(2);g_=ss(k+2.0,k+2.8,u);st=(1-g_);wb=.010*math.sin(t*13)*st;X0,Y0=752,mix(1160,1120,g_);rot=mix(-.20,0,g_)+wb;bob=6*math.sin(t*4)*g_
    c.set_source_rgba(1,.9,.75,.16)   # a doorway behind
    rr(c,410,590,270,GY-590,20);c.fill();glow(c,545,900,420,(1,.80,.55),.30+.35*g_)
    c.save();c.translate(X0,Y0+bob);c.rotate(rot);c.scale(.95,.95)
    for x in(-420,-40): rr(c,x,92,24,40,7);c.set_source_rgb(.28,.14,.20);c.fill()
    rr(c,-430,-130,425,190,46);g=C.LinearGradient(0,-130,0,100);g.add_color_stop_rgb(0,.45,.72,.70);g.add_color_stop_rgb(1,.20,.42,.46);c.set_source(g);c.fill()
    for q in(0,1): rr(c,-402+q*188,-20,182,66,20);c.set_source_rgb(.52,.79,.75);c.fill()
    rr(c,-440,38,450,62,20);c.set_source_rgb(.26,.50,.53);c.fill()
    for q in(-474,-26): rr(c,q,-62,72,160,32);c.set_source_rgb(.34,.61,.62);c.fill()
    c.restore()
    ex,ey=X0+math.cos(rot)*-440,Y0+math.sin(rot)*-440
    b=P_(c,898,660,B,t,look=-.8,lookv=mix(.2,0,g_),smile=mix(-.22,.55,g_),brow=.8*st,blush=.75,lean=mix(.13,.02,g_)+wb,glowh=.4+.6*g_,hl=mix((-.21,.19),(-.18,.16),g_),bl=-1,hr=mix((-.13,.21),(-.10,.18),g_),br=1)
    if st>.02:
        for i in range(3): e=(t*1.3+i/3)%1;c.arc(b['head'][0]+80+e*46,b['head'][1]-40+i*26-20*e+50*e*e,7*(1-e*.4),0,7);c.set_source_rgba(.75,.90,1,st*(1-e));c.fill()
    x=mix(132,176,ss(k+1.2,k+2.1,u));r_=ss(k+1.7,k+2.2,u);a=P_(c,x,650,A,t,look=.8,lookv=.15*r_*(1-g_),smile=mix(.05,.55,g_),brow=.35*(1-g_),glowh=.3+.7*g_,blush=.4*g_,hl=mix((-.05,.33),(.14,.24),r_),bl=1,hr=mix((.05,.33),(.20,mix(.32,.18,g_)),r_),br=mix(-1.0,1.0,ss(.2,.7,r_)))
    q=k+.55
    if q-.1<u<l: bubble(c,628,770,['can you take','the other end?'],50,GOLD,PLUM,1-ss(l-.3,l-.05,u),150,s=back(q,q+.4,u))
    e1=ss(l+.1,l+.5,u);m=l+(at(-1)-l)*.42;e2=ss(m,m+.4,u)
    cloudt(c,800,612,410,116,e1,(.72,.70,.80),.3);txt(c,'this is awkward',800,630,48,(.26,.22,.34),e1,'Uns Sans')
    cloudt(c,275,612,400,116,e2,CREAM,-.3);txt(c,'glad you asked',275,630,48,PLUM,e2,'Uns Sans')
def film(c,u,t,at,d):   # outside the cinema
    floor(c,GY,(1,.6,.7),.20);k=at(1);l=at(2);ps=k+1.75;p=ss(ps,ps+.8,u);e=ss(l+.5,l+1.3,u)
    rr(c,235,700,610,GY-700,10);c.set_source_rgb(.15,.08,.25);c.fill()   # doors
    for x in(262,556): c.rectangle(x,800,262,GY-804);g=C.LinearGradient(0,800,0,GY);g.add_color_stop_rgb(0,.98,.70,.44);g.add_color_stop_rgb(1,.72,.34,.38);c.set_source(g);c.fill()
    glow(c,540,1080,480,(1,.75,.45),.35)
    rr(c,165,534,750,140,20);c.set_source_rgb(.78,.26,.34);c.fill();rr(c,192,556,696,96,10);c.set_source_rgb(1,.95,.84);c.fill();txt(c,'LOVE AND LOBSTERS',540,623,57,(.30,.12,.24),1,'Uns Serif')
    for i in range(20):
        for y in(545,663): on=(i+int(t*5))%3==0;x=184+i*37.5;c.arc(x,y,7,0,7);c.set_source_rgba(1,.90,.60,1 if on else .45);c.fill();on and glow(c,x,y,34,GOLD,.6)
    a=P_(c,215,650,A,t,look=.8,smile=mix(mix(.25,-.12,ss(.7,1.1,u)),.6,max(p,e)),brow=.7*ss(.7,1.1,u)*(1-p),glowh=.35+.65*e,blush=.45*p,hr=mix((.05,.33),(.13,.13),ss(ps+.3,ps+.9,u)),br=mix(-1.0,1.0,ss(ps+.3,ps+.7,u)),hl=mix((-.05,.33),(-.06,.19),ss(1.0,1.4,u)*(1-p)),bl=1)
    ta=(u<1.9)*max(0,math.sin(t*9))+(k<u<k+1.4)*max(0,math.sin(t*9))
    b=P_(c,865,650,B,t,look=-.8,lookv=0,smile=mix(.05,.5,p),brow=-.4*(1-p),mouth_o=.8*ta if p<.05 else 0,glowh=.35+.65*e,blush=.3*p,hl=mix((-.13,.15),mix((-.27,.10),(-.05,.33),ss(.75,1,p)),ss(0,.5,p)),bl=-1,hr=mix((.05,.33),(.17,-.02+.02*math.sin(t*8)),ss(.4,.8,u)*(1-p)),br=mix(-1.0,1.0,ss(.4,.8,u)*(1-p)))
    x,y=mix(865-.13*650-14,215+.13*650+24,p),mix(b['sh'][1]+.13*650,a['sh'][1]+.12*650,p)-26*math.sin(p*math.pi)
    c.save();c.translate(x,y);c.scale(1.25,1.25);r_=random.Random(5)
    for i in range(16): c.arc(-42+r_.random()*84,-54-r_.random()*26,15,0,7);c.set_source_rgb(*mix((1,.96,.82),(1,.84,.50),r_.random()*.6));c.fill()
    c.new_path();c.move_to(-52,-52);c.line_to(52,-52);c.line_to(38,62);c.line_to(-38,62);c.close_path();c.set_source_rgb(*CREAM);c.fill()
    for i in(-1,0,1): c.new_path();c.move_to(i*34-9,-52);c.line_to(i*34+9,-52);c.line_to(i*25+7,62);c.line_to(i*25-7,62);c.close_path();c.set_source_rgb(.90,.30,.34);c.fill()
    c.restore()
    o=1-ss(k-.25,k,u)
    if .5<u<k: bubble(c,545,905,['no. I don’t','agree.'],52,CREAM,PLUM,o,120,s=back(.55,.95,u))
    if k-.05<u<ps+.2: bubble(c,545,905,['that film','was terrible'],52,CREAM,PLUM,1-ss(ps-.05,ps+.2,u),120,s=back(k,k+.4,u))
    if e>0: thread(c,a['heart'],b['heart'],60,e,t,n=e)
def maskd(c,x,y,r,rot,a=1,t=0):   # the best face, painted and shiny
    glow(c,x,y,r*2.6,(1,1,1),.35*a);c.save();c.translate(x,y);c.rotate(rot);c.scale(r,r);c.set_source_rgb(.88,.70,.42);c.rectangle(-.05,.9,.10,1.25);c.fill()
    c.new_path();c.move_to(0,-1.12);c.curve_to(.85,-1.12,1.08,-.5,.98,.1);c.curve_to(.9,.75,.45,1.15,0,1.18);c.curve_to(-.45,1.15,-.9,.75,-.98,.1);c.curve_to(-1.08,-.5,-.85,-1.12,0,-1.12);c.close_path();g=C.LinearGradient(-1,-1,1,1);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(1,.84,.80,.94);c.set_source(g);c.fill_preserve();c.set_source_rgb(.93,.76,.44);c.set_line_width(.08);c.stroke()
    c.set_line_cap(1);c.set_source_rgb(.22,.14,.30);c.set_line_width(.11)
    for q in(-1,1): c.new_path();c.arc(q*.42,-.05,.21,3.5,5.9);c.stroke()
    c.new_path();c.move_to(-.52,.38);c.curve_to(-.3,.95,.3,.95,.52,.38);c.close_path();c.set_source_rgb(.86,.28,.34);c.fill()
    for q in(-1,1): c.arc(q*.66,.30,.15,0,7);c.set_source_rgba(1,.45,.50,.6);c.fill()
    c.restore()
    for i in range(4): z=i*1.57+.6;s=max(0,math.sin(t*3+i*1.7))*r*.30;X,Y=x+math.cos(z)*r*1.35,y+math.sin(z)*r*1.3;c.new_path();c.move_to(X,Y-s);c.line_to(X+s*.22,Y-s*.22);c.line_to(X+s,Y);c.line_to(X+s*.22,Y+s*.22);c.line_to(X,Y+s);c.line_to(X-s*.22,Y+s*.22);c.line_to(X-s,Y);c.line_to(X-s*.22,Y-s*.22);c.close_path();c.set_source_rgba(1,1,1,a);c.fill()
def mask(c,u,t,at,d):
    floor(c,GY,GOLD,.17);k=at(1);l=at(2);m=at(3);dn=ss(k+1.9,k+3.2,u);q=m+1.0;w=ss(q,q+.8,u);tir=ss(k,k+.8,u)*(1-dn);lamp(c,978,690,.25+.75*dn)
    glow(c,540,1050,720,GOLD,.12+.45*w);rr(c,505,1180,190,20,9);c.set_source_rgb(.36,.21,.26);c.fill()
    for x in(522,664): c.rectangle(x,1198,14,GY-1200);c.fill()
    a=P_(c,250,680,A,t,look=.8,lookv=mix(0,.1,tir),smile=mix(.1,.6,w),brow=.4*tir,blush=.5*w,glowh=.35+.65*w,hr=mix((.05,.33),(.17,.13),w),br=mix(-1.0,1.0,ss(.2,.7,w)),hl=(-.05,.33))
    sh=.02*math.sin(t*15)*tir;H_=680;x=790;hd=(x,GY-.864*H_);tx,ty=598,1010   # hand carries the mask from face to table
    up=(-.075,.055+.02*tir);b=P_(c,x,H_,B,t,look=mix(-.35,-.8,dn),lookv=.2*(1-w)*dn,smile=mix(-.15,.58,w),brow=.5*(1-w),shade=.22*(1-dn),blush=.6*w,glowh=mix(.2,1,max(dn*.5,w)),hl=mix(mix(up,(-.29,.12),ss(0,.7,dn)),(-.05,.33),ss(.8,1,dn)),bl=-1,hr=(.05,.33),lean=.03*tir,tilt=mix(.0,-.05,w))
    e=ss(0,.75,dn);mx,my=mix(hd[0]-14,tx,e)+sh*90,mix(hd[1]+6+18*tir,ty,e)-30*math.sin(e*math.pi)
    maskd(c,mx,my,mix(82,80,e),mix(-.03,-.14,e)+sh,1,t)
    if u>q: bubble(c,455,735,['you can be','boring here'],56,GOLD,PLUM,1,-130,s=back(q,q+.4,u))
    if w>0: thread(c,(a['heart'][0]+16,a['heart'][1]),b['heart'],-95,w,t,n=w)
for _n in 'h_safe drive receipt mess lift film mask'.split(): SC[_n]=globals()[_n]
