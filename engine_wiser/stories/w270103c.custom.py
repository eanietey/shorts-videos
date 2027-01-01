def face(c,x,y,s,*z,cut=1000,**k): c.save();c.rectangle(-300,0,1700,cut);c.clip();face_(c,x,y,s,*z,**k);c.restore()
def face_(c,x,y,s,nod=0,lit=.8,col=(.030,.026,.034),look=0,cold=0,hair=None):   # head and shoulders from the front, features lost in the warm half light; nod 0..1 tips it down
    d=nod*s*.17;hair=int(x*7+s)%4 if hair is None else hair;K=(.40,.55,.90) if cold else (1,.70,.38)
    def body(): c.new_path();c.move_to(x-s*1.02,y+s*4);c.line_to(x-s*.98,y+s*1.5);c.curve_to(x-s*.92,y+s*.84,x-s*.42,y+s*.78,x-s*.17,y+s*.60);c.line_to(x-s*.16,y+s*.2);c.line_to(x+s*.16,y+s*.2);c.line_to(x+s*.17,y+s*.60);c.curve_to(x+s*.42,y+s*.78,x+s*.92,y+s*.84,x+s*.98,y+s*1.5);c.line_to(x+s*1.02,y+s*4);c.close_path()
    def el(X,Y,a,b): c.save();c.translate(X,Y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
    def lite(f,w,a):   # lamp light along the upper edge
        c.save();f();c.clip();f();q=C.LinearGradient(0,y-s*.6,0,y+s*1.5);q.add_color_stop_rgba(0,*K,a);q.add_color_stop_rgba(1,*K,0);c.set_source(q);c.set_line_width(w);c.stroke();c.restore()
    body();c.set_source_rgb(*col);c.fill();lite(body,s*.05,.55*lit)
    H=(.115,.060,.045) if hair==1 else (.075,.050,.050);X=x+look*s*.05;Y=y+d
    if hair==1: el(X,Y+s*.10,s*.46,s*.56);c.set_source_rgb(*H);c.fill()      # long
    if hair==2: el(X,Y-s*.56,s*.17,s*.16);c.set_source_rgb(*H);c.fill();lite(lambda:el(X,Y-s*.56,s*.17,s*.16),s*.04,.6*lit)   # bun
    el(X,Y-s*.05,s*.395,s*.48);c.set_source_rgb(*H);c.fill();lite(lambda:el(X,Y-s*.05,s*.395,s*.48),s*.045,.75*lit)
    c.save();el(X,Y-s*.05,s*.395,s*.48);c.clip();el(X+look*s*.10,Y+s*(.09+.07*nod),s*.30,s*.375);q=C.RadialGradient(X+look*s*.14,Y+s*.16,0,X,Y+s*.10,s*.42);q.add_color_stop_rgba(0,*K,.62*lit);q.add_color_stop_rgba(.6,*K,.40*lit);q.add_color_stop_rgba(1,*K,.20*lit);c.set_source(q);c.fill();c.restore()
    if hair==3: el(X-s*.10,Y-s*.32,s*.30,s*.17);c.set_source_rgb(*H);c.fill()
BL=(.45,.62,1)
def bubble(c,x,y,s,a,warm=1,tail=1,size=54):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+70;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.56,.62,.74)));c.fill();c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*50,y+h*.42);c.line_to(x+tail*64,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
def hang(c,x,y,w,a=1):   # a wide hanging lamp
    c.set_source_rgb(.03,.027,.035);c.set_line_width(6);c.move_to(x,0);c.line_to(x,y-90);c.stroke()
    glow(c,x,y+30,620,AM,.60*a);glow(c,x,y+16,230,(1,.86,.58),.85*a)
    c.new_path();c.move_to(x-w*.30,y-90);c.line_to(x+w*.30,y-90);c.line_to(x+w,y);c.line_to(x-w,y);c.close_path();q=C.LinearGradient(0,y-90,0,y);q.add_color_stop_rgb(0,.16,.09,.06);q.add_color_stop_rgb(1,.18+.55*a,.10+.33*a,.06+.14*a);c.set_source(q);c.fill()
    c.save();c.translate(x,y);c.scale(1,.12);c.arc(0,0,w,0,7);c.restore();c.set_source_rgb(.2+.8*a,.15+.72*a,.1+.48*a);c.fill()
def plate(c,x,y,r,k,food=0):
    for z,q in((1,(.92,.84,.72)),(.70,(.78,.68,.56))): c.save();c.translate(x,y);c.scale(1,.30);c.new_path();c.arc(0,0,r*z,0,7);c.restore();c.set_source_rgb(*(v*(.30+.70*k) for v in q));c.fill()
    if food: c.save();c.translate(x-r*.1,y-6);c.scale(1,.42);c.new_path();c.arc(0,0,r*.42,0,7);c.restore();c.set_source_rgb(.55*(.3+.7*k),.26*(.3+.7*k),.10);c.fill()

GRN=(.10,.34,.27);RST=(.40,.17,.10)
def ell(c,x,y,a,b): c.save();c.translate(x,y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
def fig(c,x,b,h,f,step,coat,lit=1,L=-1,hair=(.09,.05,.045)):   # a standing figure in a coloured coat. L = side the light comes from
    k=h/100;c.save();c.translate(x,b);c.scale(k,k);dk=tuple(v*.45 for v in coat);lt=tuple(min(1,v*1.7+.10) for v in coat)
    for z in(-1,1): d=z*step*11;c.new_path();c.move_to(z*5-5.5,-34);c.line_to(z*5+5.5,-34);c.line_to(d+z*3+4,0);c.line_to(d+z*3+4+f*3,0);c.line_to(d+z*3-4,0);c.close_path();c.set_source_rgb(.05,.045,.06);c.fill()
    ell(c,f*1.5,-88,6.6,8);c.set_source_rgb(.62,.37,.23);c.fill();c.new_path();c.move_to(f*7,-91);c.line_to(f*9.6,-86.5);c.line_to(f*6,-85);c.close_path();c.fill();c.rectangle(-3.5,-84,8,8);c.fill()
    c.new_path();c.arc(f*.2,-90,8.0,2.1 if f>0 else -2.26,(2.1 if f>0 else -2.26)+3.3);c.close_path();c.set_source_rgb(*hair);c.fill()
    c.new_path();c.move_to(-9,-78);c.curve_to(-14,-74,-14,-58,-14.5,-27);c.line_to(14.5,-27);c.curve_to(14,-58,13,-74,8,-78);c.curve_to(4,-81,-5,-81,-9,-78);c.close_path()
    q=C.LinearGradient(-14,0,14,0);A,B=(lt,dk) if L<0 else (dk,lt);q.add_color_stop_rgb(0,*[v*lit for v in A]);q.add_color_stop_rgb(.55,*[v*lit*.8 for v in coat]);q.add_color_stop_rgb(1,*[v*lit for v in B]);c.set_source(q);c.fill()
    c.set_source_rgba(.02,.03,.03,.6);c.set_line_width(1);c.move_to(f*2.5,-76);c.line_to(f*2.5,-28);c.stroke();c.set_line_width(5.5);c.set_line_cap(1);c.set_source_rgb(*[v*.72*lit for v in coat]);c.move_to(-f*4,-70);c.line_to(-f*5-step*5,-46);c.stroke();c.restore()
def steam(c,x,y,t,a,h=120):
    c.set_line_cap(1)
    for i in(-1,0,1):
        for j in range(12):
            v=j/12;w=(v+t*.22+i*.3)%1;X=x+i*20+12*math.sin(w*7+i+t);Y=y-w*h;c.set_source_rgba(1,.93,.80,.20*a*math.sin(w*math.pi));c.new_path();c.arc(X,Y,8+8*w,0,7);c.fill()
def bowl(c,x,y,r,k=1):
    c.new_path();c.move_to(x-r,y);c.curve_to(x-r*.85,y+r*.75,x-r*.4,y+r*.8,x,y+r*.8);c.curve_to(x+r*.4,y+r*.8,x+r*.85,y+r*.75,x+r,y);c.close_path();q=C.LinearGradient(x-r,0,x+r,0);q.add_color_stop_rgb(0,.93*k,.84*k,.70*k);q.add_color_stop_rgb(1,.52*k,.42*k,.34*k);c.set_source(q);c.fill()
    ell(c,x,y,r,r*.24);c.set_source_rgb(.98*k,.90*k,.76*k);c.fill();ell(c,x,y+2,r*.86,r*.18);c.set_source_rgb(.78*k,.36*k,.13*k);c.fill()
def tabletop(c,b,x0=-60,x1=1140,h=250):
    q=C.LinearGradient(0,b,0,b+h);q.add_color_stop_rgb(0,.56,.32,.17);q.add_color_stop_rgb(1,.07,.045,.04);c.set_source(q);c.new_path();c.move_to(x0+40,b);c.line_to(x1-40,b);c.line_to(x1+60,b+h);c.line_to(x0-60,b+h);c.close_path();c.fill()

def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def sky(c,x,y,w,h,d,t):   # a window; d 0 night .. 1 day
    c.save();c.rectangle(x,y,w,h);c.clip();q=C.LinearGradient(0,y,0,y+h);q.add_color_stop_rgb(0,*mix((.05,.09,.22),(.50,.68,.86),d));q.add_color_stop_rgb(1,*mix((.12,.19,.36),(.98,.80,.56),d));c.set_source(q);c.paint()
    r=random.Random(4)
    for i in range(16): c.set_source_rgba(.9,.94,1,(1-d)*(.3+.6*r.random()));c.new_path();c.arc(x+r.random()*w,y+r.random()*h*.6,2.4,0,7);c.fill()
    c.new_path();c.arc(x+w*.27,y+h*.30,26,0,7);c.set_source_rgba(1,.94,.78,1-d);c.fill()
    for i in range(7): hh=50+70*r.random();c.set_source_rgb(*mix((.03,.045,.09),(.40,.42,.48),d));c.rectangle(x+i*w/7,y+h-hh,w/7+1,hh);c.fill()
    c.restore();c.set_source_rgb(*mix((.34,.22,.15),(.60,.42,.28),d));c.set_line_width(18);c.rectangle(x,y,w,h);c.stroke();c.set_line_width(9);c.move_to(x+w/2,y);c.line_to(x+w/2,y+h);c.stroke()
def dog(c,x,b,s,t,step,f=1):   # a small dog, trotting, tail up. shoulder height s
    c.save();c.translate(x,b);c.scale(s*f,s);K=(.88,.55,.27);D=(.52,.28,.13);c.set_line_cap(1);c.set_line_join(1)
    for X,ph,col in((-.42,0,D),(.40,3.1,D),(-.52,3.1,K),(.50,0,K)):
        d=.20*math.sin(t*8+ph)*step;c.set_source_rgb(*col);c.set_line_width(.13);c.move_to(X,-.55);c.line_to(X+d*.4,-.28);c.line_to(X+d,-.05);c.stroke()
    c.set_source_rgb(*K);w=.10*math.sin(t*11);c.set_line_width(.12);c.new_path();c.move_to(-.62,-.82);c.curve_to(-.85,-.95,-.95,-1.15,-.84+w,-1.34);c.stroke()
    c.new_path();c.move_to(-.70,-.78);c.curve_to(-.70,-1.02,-.3,-1.0,.1,-.98);c.curve_to(.45,-.98,.62,-1.0,.68,-.80);c.curve_to(.72,-.5,.45,-.42,.2,-.46);c.curve_to(-.1,-.5,-.35,-.46,-.55,-.46);c.curve_to(-.70,-.5,-.72,-.62,-.70,-.78);c.close_path();c.fill()
    c.set_line_width(.30);c.move_to(.52,-.84);c.line_to(.72,-1.20);c.stroke();ell(c,.80,-1.30,.23,.20);c.fill();c.set_line_width(.17);c.move_to(.88,-1.25);c.line_to(1.10,-1.20);c.stroke()
    c.set_source_rgb(*D);c.new_path();c.move_to(.62,-1.44);c.curve_to(.46,-1.38,.46,-1.12,.58,-1.04);c.curve_to(.70,-1.1,.74,-1.3,.74,-1.46);c.close_path();c.fill();c.set_source_rgb(.06,.03,.03);ell(c,1.17,-1.23,.05,.045);c.fill();ell(c,.90,-1.35,.028,.03);c.fill()
    c.set_source_rgb(.70,.14,.10);c.set_line_width(.085);c.set_line_cap(0);c.move_to(.44,-1.08);c.line_to(.74,-.96);c.stroke();c.restore()
CRM=(.80,.62,.42)
def quilt(c,y,d):   # the bed: a pillow behind, a quilt in front
    q=C.LinearGradient(0,y,0,y+420);a=mix((.17,.20,.36),(.52,.36,.30),d);q.add_color_stop_rgb(0,*a);q.add_color_stop_rgb(1,*[v*.25 for v in a]);c.set_source(q)
    c.new_path();c.move_to(-60,y+60);c.curve_to(200,y-30,420,y+30,560,y+6);c.curve_to(760,y-30,950,y+10,1140,y+40);c.line_to(1140,H);c.line_to(-60,H);c.close_path();c.fill()
    c.set_source_rgba(0,0,0,.18);c.set_line_width(5)
    for x in(150,390,690,930): c.move_to(x,y+40);c.curve_to(x-20,y+150,x+30,y+220,x-10,y+400);c.stroke()
def handset(c,x,y,s,lit,warm=0):   # the back of a phone held up, light spilling round it
    glow(c,x,y-10,330*s,mix((.55,.74,1),AM,warm),.85*lit);c.set_source_rgb(.045,.045,.065);wrect(c,x-62*s,y-112*s,124*s,224*s,22*s);c.fill_preserve();c.set_source_rgba(.78,.90,1,.25+.7*lit);c.set_line_width(5);c.stroke()
    c.set_source_rgb(.16,.17,.22);wrect(c,x-46*s,y-96*s,44*s,44*s,10*s);c.fill()
    for i in range(4): c.set_source_rgb(.60,.37,.25);wrect(c,x+46*s,y-28*s+i*29*s,38*s,25*s,12*s);c.fill()
def face_mask(c,x,y,s): c.save();c.translate(x,y+s*.08);c.scale(s*.34,s*.44);c.new_path();c.arc(0,0,1,0,7);c.restore();c.clip()
def cup(c,x,y,s):
    ell(c,x,y,105,24);c.set_source_rgb(.72,.60,.47);c.fill();c.set_source_rgb(.90,.80,.64);c.set_line_width(14);c.new_path();c.arc(x+66,y-52,25,0,7);c.stroke();q=C.LinearGradient(x-62,0,x+62,0);q.add_color_stop_rgb(0,.99,.91,.76);q.add_color_stop_rgb(1,.66,.53,.40);c.set_source(q);wrect(c,x-62,y-100,124,98,22);c.fill();ell(c,x,y-98,62,13);c.set_source_rgb(.45,.24,.12);c.fill()
def wisp(c,x,y,t,a,h):   # soft smoke, one thread that widens
    for j in range(60):
        v=j/60;X=x+(10+46*v)*math.sin(v*5.2-t*1.3)*v**.6;glow(c,X,y-v*h,16+34*v,(.95,.90,.84),.16*a*(1-v)**.8)
steam_=steam
def steam(c,x,y,t,a,h=120):
    if h>200: wisp(c,x,y,t,min(1.6,a*.8),h*1.25)
    else:
        for i in(-1,0,1):
            for j in range(26): v=j/26;glow(c,x+i*22+11*math.sin(v*5-t*1.4+i),y-v*h,13+9*v,(1,.93,.80),.13*a*math.sin(v*math.pi)**.7)
def bub2(c,x,y,s,a,size=74):   # a cold message, bright enough to read at once
    if a>0:
        c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+70;h=size*1.7;c.push_group();glow(c,x,y,320,(.6,.78,1),.5);wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(.90,.94,1);c.fill();c.new_path();c.move_to(x+70,y+h*.40);c.line_to(x+120,y+h*.40);c.line_to(x+150,y+h*.82);c.close_path();c.fill();txt(c,s,x,y+size*.28,size,(.07,.09,.18),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)

def note(c,x,y,s,a,col=(1,.86,.55)):   # a music note
    c.save();c.translate(x,y);c.rotate(.12);c.set_source_rgba(*col,a);ell(c,0,0,s*.30,s*.22);c.fill();c.set_line_width(s*.09);c.set_line_cap(1);c.move_to(s*.26,-s*.02);c.line_to(s*.26,-s*.95);c.curve_to(s*.34,-s*.70,s*.66,-s*.66,s*.56,-s*.34);c.stroke();c.restore()
def slab(c,x,y,w,h,burn,rot=0):   # a slice of toast
    c.save();c.translate(x,y);c.rotate(rot);o=mix((.80,.50,.22),(.085,.055,.05),burn);e=mix((.45,.24,.10),(.03,.022,.022),burn)
    c.new_path();c.move_to(-w*.42,0);c.line_to(-w*.42,-h*.62);c.curve_to(-w*.62,-h*.72,-w*.52,-h*1.02,-w*.25,-h);c.line_to(w*.25,-h);c.curve_to(w*.52,-h*1.02,w*.62,-h*.72,w*.42,-h*.62);c.line_to(w*.42,0);c.close_path();c.set_source_rgb(*o);c.fill_preserve();c.set_source_rgb(*e);c.set_line_width(9);c.stroke()
    r=random.Random(7)
    for i in range(9): ell(c,-w*.30+w*.6*r.random(),-h*.15-h*.7*r.random(),4+5*r.random(),3+3*r.random());c.set_source_rgba(.95,.55,.25,.30);c.fill()
    c.restore()
def toast(c,u,t,p,at):   # a morning kitchen: somebody sings into a wooden spoon while the toast burns. p join: you come and stand beside them
    J=p.get('join');q=C.LinearGradient(0,0,0,1000);q.add_color_stop_rgb(0,.42,.27,.17);q.add_color_stop_rgb(1,.72,.45,.25);c.set_source(q);c.paint()
    c.set_source_rgba(.25,.13,.08,.20);c.set_line_width(4)
    for i in range(7): c.move_to(0,300+i*95);c.line_to(W,300+i*95);c.stroke()
    sky(c,60,205,330,400,1,t);c.set_source_rgba(1,.86,.55,.26);c.new_path();c.move_to(75,605);c.line_to(390,605);c.line_to(900,1130);c.line_to(330,1130);c.close_path();c.fill();glow(c,225,400,620,(1,.86,.55),.55)
    c.set_source_rgb(.30,.16,.10);c.rectangle(600,330,480,20);c.fill()   # a shelf
    for i,(x,w,h,k) in enumerate(((650,62,84,(.62,.24,.14)),(735,50,64,(.86,.74,.54)),(950,58,92,(.20,.36,.32)),(1030,62,70,(.86,.62,.28)))): wrect(c,x-w/2,330-h,w,h,10);c.set_source_rgb(*k);c.fill()
    sw=math.sin(t*4.2);x=735+16*sw;y=600+8*abs(sw);s=180
    if J:
        k=ss(.1,1.3,u);X=-150+445*k;face(c,X,y+34+5*math.sin(t*5),158,.05,1.5,look=1,hair=3,col=(.17,.24,.42));c.set_source_rgb(.10,.05,.04)
        for z in(-1,1): c.set_line_width(6);c.set_line_cap(1);c.new_path();c.arc(X+6+z*22,y+48,9,3.5,5.95);c.stroke()
        c.set_source_rgba(.30,.10,.07,.95);c.new_path();c.arc(X+6,y+66,22,.35,2.79);c.stroke()
    face(c,x,y,s,-.35,1.65,look=-.4,hair=2,col=RST);yy=y-12
    c.set_source_rgb(.10,.05,.04);c.set_line_width(7);c.set_line_cap(1)
    for z in(-1,1): c.new_path();c.arc(x-8+z*27,yy+8,11,3.45,5.97);c.stroke()
    o=.45+.55*abs(math.sin(t*5.3));ell(c,x-8,yy+56,17,10+17*o);c.set_source_rgb(.24,.06,.05);c.fill();ell(c,x-8,yy+62+10*o,10,4+4*o);c.set_source_rgb(.80,.34,.27);c.fill()
    # the spoon and the hand
    c.save();c.translate(x-88,yy+118);c.rotate(.55);c.set_source_rgb(.80,.54,.29);ell(c,0,-44,27,38);c.fill();c.set_line_width(17);c.move_to(0,-20);c.line_to(0,170);c.stroke();c.restore()
    c.set_source_rgb(.66,.40,.27);ell(c,x-128,yy+196,40,34);c.fill();c.set_source_rgb(*[v*.85 for v in RST]);c.set_line_width(74);c.move_to(x-122,yy+250);c.line_to(x-60,yy+440);c.stroke()
    for i in range(4):
        v=(t*.34+i*.25)%1;note(c,x-165-190*v+24*math.sin(v*9+i) if not J else x-60+(i%2*2-1)*(40+80*v),yy-10-265*v if not J else yy-190-130*v,66,.95*math.sin(v*math.pi))
    c.set_source_rgb(.05,.033,.032);c.rectangle(0,935,W,H);c.fill();tabletop(c,935,-60,1140,330)
    # the toaster
    T=(300 if not J else 500);e=.45 if not J else .9;pop=ss(e,e+.16,u);hop=pop*(1+.9*max(0,math.sin(min(1,max(0,(u-e)/.5))*math.pi)));b=1085
    for z in(-1,1): slab(c,T+z*52-4,b-150-85*hop+70*(1-pop),112,128,1,.05*z*pop)
    q=C.LinearGradient(T-150,0,T+150,0);q.add_color_stop_rgb(0,.97,.90,.78);q.add_color_stop_rgb(.5,.72,.62,.52);q.add_color_stop_rgb(1,.38,.28,.24);c.set_source(q);wrect(c,T-155,b-170,310,172,44);c.fill();c.set_source_rgb(.12,.07,.06);wrect(c,T-120,b-172,240,15,7);c.fill();c.set_source_rgb(.15,.09,.08);wrect(c,T+132,b-118+56*(1-pop),40,20,8);c.fill();c.set_source_rgba(1,.35,.12,.95);ell(c,T-112,b-40,9,9);c.fill()
    for z in(-1,1):
        for j in range(40): v=j/40;glow(c,T+z*50+(14+60*v)*math.sin(v*5-t*1.5+z),b-290-v*330,20+46*v,(.16,.13,.13),.30*(1-v)**.8*pop)
SC['toast']=toast
def icon(c,i,t):   # small pictures of a life, in a 200x220 card, centre 0,0
    c.set_line_cap(1);c.set_line_join(1)
    if i==0:   # birthday cake
        c.set_source_rgb(.66,.26,.16);wrect(c,-62,5,124,62,10);c.fill();c.set_source_rgb(1,.92,.78);wrect(c,-62,0,124,24,10);c.fill()
        for z in(-32,0,32): c.set_source_rgb(.98,.80,.45);c.rectangle(z-4,-34,8,34);c.fill();flame(c,z,-34,20,t+z)
    if i==1:   # rain and an umbrella
        c.set_source_rgba(.75,.86,1,.75);c.set_line_width(4)
        for k in range(9): x=-80+k*20;y=-80+((k*47+t*120)%150);c.move_to(x,y);c.line_to(x-4,y+18);c.stroke()
        c.set_source_rgb(.08,.11,.20);c.new_path();c.arc(0,10,62,math.pi,0);c.close_path();c.fill();c.set_line_width(7);c.move_to(0,10);c.line_to(0,68);c.stroke()
    if i==2:   # a bicycle
        c.set_source_rgb(.30,.13,.08);c.set_line_width(8)
        for z in(-40,40): c.new_path();c.arc(z,34,30,0,7);c.stroke()
        c.move_to(-40,34);c.line_to(-14,-14);c.line_to(28,-14);c.line_to(0,34);c.line_to(-14,-14);c.move_to(0,34);c.line_to(-40,34);c.move_to(40,34);c.line_to(24,-38);c.line_to(42,-44);c.move_to(-26,-22);c.line_to(-4,-22);c.stroke()
    if i==3:   # an empty chair by a window
        c.set_source_rgb(.60,.74,.95);c.rectangle(-70,-78,70,90);c.fill();c.set_source_rgb(.07,.10,.18);c.set_line_width(6);c.move_to(-35,-78);c.line_to(-35,12);c.stroke();chair(c,34,78,108,-1,(.07,.10,.18))
    if i==4:   # two people close
        for z,k in((-26,(.50,.18,.11)),(26,(.14,.34,.30))): c.set_source_rgb(*k);c.new_path();c.arc(z,78,40,math.pi,0);c.close_path();c.fill();c.set_source_rgb(.48,.27,.17);ell(c,z*.72,12,23,28);c.fill();c.set_source_rgb(.15,.07,.05);ell(c,z*.78,-4,24,17);c.fill()
    if i==5:   # a suitcase
        c.set_source_rgb(.10,.14,.25);wrect(c,-58,-18,116,88,12);c.fill();c.set_line_width(9);wrect(c,-22,-44,44,40,10);c.stroke();c.set_source_rgb(.55,.66,.88);c.rectangle(-36,-18,8,88);c.rectangle(28,-18,8,88);c.fill()
def carousel(c,u,t,p,at):   # the same life going round: warm cards, cold cards, always in the same order
    on=ss(.05,.7,u);bg(c,540,640,(.13,.17,.34),1);r=random.Random(3)
    for i in range(40): c.set_source_rgba(.9,.94,1,.3+.5*r.random());c.new_path();c.arc(r.random()*W,r.random()*420,2.2,0,7);c.fill()
    glow(c,540,640,760,AM,.75*on);A=u*.62
    def disc(y,rx,ry,col): ell(c,540,y,rx,ry);c.set_source_rgb(*col);c.fill()
    disc(1040,452,92,(.10,.05,.045));disc(1012,452,92,(.62,.30,.15));disc(1006,410,76,(.80,.47,.24))
    q=C.LinearGradient(470,0,610,0);q.add_color_stop_rgb(0,.99,.84,.56);q.add_color_stop_rgb(.5,.84,.52,.26);q.add_color_stop_rgb(1,.34,.17,.11);c.set_source(q);c.rectangle(478,420,124,590);c.fill()
    R=sorted(range(6),key=lambda i:math.cos(A+i*math.pi/3))
    def canopy():
        n=14
        for i in range(n):
            a,b=-430+i*860/n,-430+(i+1)*860/n;c.new_path();c.move_to(540,205);c.line_to(540+a,425);c.line_to(540+b,425);c.close_path();c.set_source_rgb(*((.66,.20,.13) if i%2 else (.97,.85,.64)));c.fill()
            c.new_path();c.arc(540+(a+b)/2,425,430/n,0,math.pi);c.close_path();c.fill()
        for i in range(15): X=540-430+i*860/14;on2=.55+.45*math.sin(t*4+i*1.7);glow(c,X,425,46,(1,.86,.55),.8*on*on2);c.set_source_rgba(1,.95,.78,.5+.5*on*on2);c.new_path();c.arc(X,425,8,0,7);c.fill()
        c.set_source_rgb(.96,.72,.38);c.new_path();c.arc(540,200,13,0,7);c.fill()
    for i in R:
        a=A+i*math.pi/3;d=math.cos(a);x=540+345*math.sin(a);k=.78+.30*(d+1)/2;y=715+45*d+22*math.sin(t*1.9+i*2);cold=i%2
        c.set_source_rgb(.95,.74,.42);c.set_line_width(9*k);c.move_to(x,430);c.line_to(x,985+50*d);c.stroke()
        c.save();c.translate(x,y);c.scale(k,k);wrect(c,-112,-124,224,248,18);c.set_source_rgb(.97,.91,.78);c.fill();wrect(c,-98,-110,196,206,10);q=C.LinearGradient(0,-110,0,96);A0,B0=(((.34,.48,.78),(.20,.28,.50)) if cold else ((1,.80,.44),(.90,.55,.26)));q.add_color_stop_rgb(0,*A0);q.add_color_stop_rgb(1,*B0);c.set_source(q);c.fill();icon(c,i,t)
        sh=.50*(1-d)/2;wrect(c,-112,-124,224,248,18);c.set_source_rgba(.05,.03,.05,sh);c.fill();c.restore()
    canopy()
    if on<1: c.set_source_rgba(.01,.014,.03,.72*(1-on));c.paint()
SC['carousel']=carousel
PIX={}
def _pix():
    two=["..XX......XX..","..XX......XX..",".XXXX....XXXX.","XXXXXXXXXXXXXX",".XXXX....XXXX.",".XXXX....XXXX.",".X..X....X..X.",".X..X....X..X."]
    for j,l in enumerate(two):
        for i,z in enumerate(l):
            if z=='X': PIX[(5+i,17+j)]=1
_pix()
def knit(c,u,t,p,at):   # a knitted scarf, one band for each year. line 1: the cold year is pulled out, and the two people in it come loose too
    e=at(1)+.15;v=min(1,max(0,(u-e)/2.6));v=v*v*(3-2*v);bg(c,540,560,(.30,.20,.15),1);glow(c,300,330,700,AM,.5)
    n,mr=24,40;cw,ch=23,21;x0=540-n*cw/2-40;y0=225
    bands=[(0,7,(.72,.30,.16)),(7,11,(.93,.78,.52)),(11,15,(.20,.42,.36)),(15,27,(.24,.31,.50)),(27,31,(.88,.58,.24)),(31,36,(.60,.22,.15)),(36,40,(.93,.80,.58))]
    tot=12*n;gone=v*tot;drop=34*ss(.25,1,v)
    pul=.10*math.sin(t*4)*(1-ss(e-.2,e,u))
    def col(j): return next(k for a,b,k in bands if a<=j<b)
    for j in range(mr):
        kc=col(j);dark=15<=j<27
        for i in range(n):
            if dark:
                o=(26-j)*n+(i if (26-j)%2 else n-1-i)
                if o<gone: continue
            x=x0+i*cw+5*math.sin(j*.22+t*.9);y=y0+j*ch+(drop if j>=27 else 0);k=(1,.80,.42) if (i,j) in PIX else kc;sh=.82+.18*math.sin(i*.45+1)+pul*(1 if dark else 0);k=[min(1,z*sh) for z in k]
            c.set_source_rgb(*k);c.set_line_width(10.5);c.set_line_cap(1);c.move_to(x+2,y);c.line_to(x+cw/2,y+ch*.80);c.stroke();c.set_source_rgb(*[z*.80 for z in k]);c.move_to(x+cw-2,y);c.line_to(x+cw/2+1,y+ch*.80);c.stroke()
    for i in range(0,n,2): c.set_source_rgb(.88,.75,.54);c.set_line_width(7);X=x0+i*cw+12;yb=y0+mr*ch+drop;c.move_to(X,yb);c.curve_to(X+5,yb+20,X-6+6*math.sin(t+i),yb+34,X+4*math.sin(t*1.2+i),yb+56);c.stroke()
    if u>e-.5:   # the loose thread and the hand
        k=ss(e-.5,e,u);rw=26-int(min(tot-1,gone)//n);pos=int(gone)%n;i=(pos if (26-rw)%2 else n-1-pos);X=x0+i*cw+cw/2;Y=y0+rw*ch+10;hx=985+60*math.sin(u*5)*min(1,v*6)*(1-v)+(1-k)*200;hy=700+50*math.cos(u*5)*min(1,v*6)
        if v>=1: X,Y=840,1010
        c.set_source_rgb(.42,.52,.78);c.set_line_width(8);c.new_path();c.move_to(X,Y);c.curve_to(X+120,Y+70,hx-120,hy-50,hx-20,hy);c.stroke()
        r=random.Random(4);m=int(46*v);c.new_path()   # the yarn it leaves behind
        for z in range(m):
            a=z*1.1;px,py=895+math.cos(a)*(50+45*r.random()),1010+math.sin(a)*(22+30*r.random());(c.line_to if z else c.move_to)(px,py)
        c.set_line_join(1);c.stroke()
        c.set_source_rgb(.64,.39,.26);ell(c,hx+22,hy+10,52,40);c.fill();c.set_line_width(26);c.move_to(hx,hy-14);c.line_to(hx-34,hy-4);c.move_to(hx,hy+18);c.line_to(hx-34,hy+8);c.stroke();c.set_source_rgb(.17,.24,.42);c.set_line_width(92);c.move_to(hx+95,hy+40);c.line_to(hx+300,hy+150);c.stroke()
SC['knit']=knit
def waiting(c,u,t,p,at):   # a corridor at ten past three in the morning. two chairs, one tired head finding a shoulder
    fl=1-.25*(1 if (t*1.7)%1<.06 else 0);q=C.LinearGradient(0,0,0,1100);q.add_color_stop_rgb(0,.34*fl,.44*fl,.50*fl);q.add_color_stop_rgb(1,.13,.18,.24);c.set_source(q);c.paint()
    for x in(200,720): glow(c,x+80,215,420,(.80,.94,1),.50*fl);c.set_source_rgb(.93*fl,.99*fl,1*fl);wrect(c,x-70,200,300,26,10);c.fill()
    c.set_source_rgba(.06,.10,.14,.45);c.rectangle(0,690,W,16);c.fill()
    c.set_source_rgb(.95,.96,.94);c.new_path();c.arc(300,390,88,0,7);c.fill();c.set_source_rgb(.10,.13,.17);c.set_line_width(10);c.new_path();c.arc(300,390,88,0,7);c.stroke();c.set_line_cap(1)
    for a,l,w in((-1.571+math.pi/3,62,7),(-1.571+math.pi/2+.087,42,10)): c.set_line_width(w);c.move_to(300,390);c.line_to(300+math.cos(a)*l,390+math.sin(a)*l);c.stroke()
    c.set_source_rgb(.10,.13,.17);c.set_line_width(12);c.rectangle(660,300,240,330);c.stroke();c.set_source_rgb(.07,.10,.19);c.rectangle(660,300,240,330);c.fill();r=random.Random(2)
    for i in range(14): c.set_source_rgba(1,.80,.45,.8);c.rectangle(676+r.random()*200,420+r.random()*195,8,11);c.fill()
    k=ss(.5,1.8,u)
    for x in(355,725): c.set_source_rgb(.62,.28,.14);wrect(c,x-165,690,330,400,44);c.fill()
    glow(c,560,800,420,AM,.50*k)
    face(c,715,640,165,.05,1.5,look=-.5,hair=3,col=(.50,.30,.13))
    c.save();a=.30*k;c.translate(400,1000);c.rotate(a*.55);c.translate(-400,-1000);face(c,400+28*k,668+14*k,158,.45*k,1.2,look=.4,hair=1,col=(.20,.27,.44),cut=1160);c.restore()
    # an arm round the back, a hand on the far shoulder
    if k>.3: c.set_source_rgba(.66,.41,.27,ss(.3,.7,k));ell(c,310,880,50,28);c.fill()
    q=C.LinearGradient(0,1010,0,1220);q.add_color_stop_rgb(0,.30,.34,.38);q.add_color_stop_rgb(1,.05,.06,.09);c.set_source(q);c.rectangle(0,1020,W,H);c.fill()
    for x in(450,640):
        c.new_path();c.move_to(x-44,960);c.line_to(x+44,960);c.line_to(x+33,1068);c.line_to(x-33,1068);c.close_path();c.set_source_rgb(.95,.91,.83);c.fill();c.set_source_rgb(.76,.42,.20);c.new_path();c.move_to(x-40,990);c.line_to(x+40,990);c.line_to(x+35,1040);c.line_to(x-35,1040);c.close_path();c.fill();ell(c,x,960,44,10);c.set_source_rgb(.30,.16,.09);c.fill();steam(c,x,945,t,1.3)
SC['waiting']=waiting
