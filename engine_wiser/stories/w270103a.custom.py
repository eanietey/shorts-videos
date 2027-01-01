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
def latenight(c,u,t,p,at):   # sitting up in bed at midnight, a phone lights the face. line 1: the same bed by day, your own message and no answer
    e=at(1);d=ss(e-.35,e+.75,u);on=1-d;buzz=ss(.28,.42,u)
    a,b2=(.10,.15,.32),(.52,.36,.24);bg(c,540,560,mix(a,b2,d),1)
    sky(c,90,215,330,470,d,t)
    if d>0:
        c.set_source_rgba(1,.82,.52,.16*d);c.new_path();c.move_to(110,690);c.line_to(410,690);c.line_to(760,1150);c.line_to(330,1150);c.close_path();c.fill()
    txt(c,'00:47',870,300,92,(.72,.84,1),.9*on,'Wise Serif');txt(c,'12:40',870,300,92,(1,.84,.58),.9*d,'Wise Serif')
    c.set_source_rgb(*mix((.16,.19,.33),(.62,.48,.38),d));wrect(c,395,560,500,330,90);c.fill()
    face(c,640,600,170,.25+.35*d,1.0+.55*on,look=-.5,hair=1,col=mix((.16,.22,.40),RST,d),cold=d<.5)
    if d<1:
        c.save();face_mask(c,640,600,170);glow(c,560,760,330,(.62,.80,1),.55*on*(.55+.45*buzz));c.restore()
    quilt(c,905,d);sh=5*math.sin(t*52)*buzz*(1-ss(.75,1.0,u))
    handset(c,500+sh,850,1.0,(.45+.55*buzz)*on+.10*d)
    bubble(c,330,765-20,'I miss you',ss(.30,.50,u)*on,0,1,74)
    v=ss(e+.35,e+.75,u);bubble(c,330,735,'how’s your day?',v,1,1,60);txt(c,'seen 9:05',250,838,40,(1,.90,.74),.95*ss(e+1.0,e+1.5,u),'Wise Ital')
def face_mask(c,x,y,s): c.save();c.translate(x,y+s*.08);c.scale(s*.34,s*.44);c.new_path();c.arc(0,0,1,0,7);c.restore();c.clip()
SC['latenight']=latenight
def selfie(c,u,t,p,at):   # the phone as a mirror. 'you up?' drops in; line 2: the wild hair is smoothed down, for a phone
    e=at(p.get('fix',2));k=ss(e+.3,e+1.3,u);bg(c,540,600,(.12,.17,.34),.95);glow(c,540,620,760,(.45,.60,.95),.42)
    c.set_source_rgb(.035,.035,.05);wrect(c,255,205,570,850,70);c.fill();c.save();wrect(c,277,227,526,806,52);c.clip()
    q=C.LinearGradient(0,227,0,1033);q.add_color_stop_rgb(0,.13,.18,.33);q.add_color_stop_rgb(1,.30,.22,.24);c.set_source(q);c.paint();glow(c,540,640,420,(1,.76,.48),.38)
    x,y,s=540,690+6*math.sin(t*1.1),205;c.set_line_cap(1)
    HC=(.20,.105,.07)
    for i in range(17):   # hair that has been on a pillow
        A=-3.05+i*2.96/16;r0=s*.40;r1=s*(.66+.20*((i*7)%5)/4)*(1-k)+s*.46*k;w=A+.35*math.sin(i*2.3)*(1-k)
        X0,Y0=x+math.cos(A)*r0,y-s*.06+math.sin(A)*s*.47;X1,Y1=x+math.cos(w)*r1,y-s*.06+math.sin(w)*r1*1.15
        c.set_source_rgb(*HC);c.set_line_width(13);c.new_path();c.move_to(X0,Y0);c.curve_to(X0+(X1-X0)*.5+14*math.sin(i),Y0+(Y1-Y0)*.4,X1-10*math.cos(i),Y1+8,X1,Y1);c.stroke()
    face(c,x,y,s,.05,1.75,hair=1,col=(.24,.30,.46),cut=1040)
    c.set_source_rgb(.10,.05,.04)
    for z in(-1,1):   # a small hopeful smile, eyes
        ell(c,x+z*25,y+6,7,8.5);c.fill()
    c.set_source_rgba(.30,.10,.07,.9);c.set_line_width(6);c.new_path();c.arc(x,y+38,22+7*k,.45,2.69);c.stroke()
    if 0<k<1 or (u>e+.1 and k<1):   # the hand going over the hair
        hx=x-s*.50+s*.15*math.sin(k*3);hy=y-s*.55+s*.95*k;c.set_source_rgb(.62,.38,.25);c.set_line_width(21)
        for i in range(4): c.move_to(hx-48,hy+34+i*7);c.line_to(hx+20-i*5,hy-12+i*23);c.stroke()
        c.set_line_width(56);c.move_to(hx-62,hy+58);c.line_to(277-60,1060);c.stroke()
    c.restore()
    a=ss(.12,.34,u);yy=250-60*(1-a);c.push_group();wrect(c,300,yy,480,128,38);c.set_source_rgb(.90,.93,1);c.fill();txt(c,'you up?',335,yy+84,74,(.08,.10,.18),1,'Wise Ital','l');txt(c,'now',742,yy+60,34,(.35,.40,.52),1,'Wise Serif','c');c.pop_group_to_source();c.paint_with_alpha(a)
SC['selfie']=selfie
def blackout(c,u,t,p,at):   # the lamp dies, three faces lean in to one candle. line 1: the lamp is back; somebody blows, and they all turn away
    e=at(1);b=at(-1);off=ss(.25,.40,u);back=ss(e-.05,e+.10,u);L=1-off*(1-back);puff=b-.75;out=ss(puff,puff+.22,u);fl=1-out
    bg(c,540,540,mix((.035,.045,.085),(.34,.21,.14),L),1);hang(c,540,235,190,max(.02,L))
    near=ss(.5,1.5,u)*(1-ss(e+.1,e+.9,u));gone=ss(e+.5,e+2.2,u);lit=.25+.95*max(L,.95*near*fl)
    if fl>0 and u>.45: glow(c,540,800,620,AM,.55*ss(.45,.9,u)*fl)
    face(c,210+75*near-20*gone,620-10*near,140,.25*near,lit,look=1-1.9*gone,hair=3,col=mix((.10,.13,.12),GRN,max(L,near*.7)))
    face(c,870-75*near+20*gone,620-10*near,140,.25*near,lit,look=-1+1.9*gone,hair=2,col=mix((.11,.10,.13),(.30,.27,.44),max(L,near*.7)))
    face(c,540,560+14*near,140,.30*near+.55*ss(puff-.5,puff,u)*(1-ss(puff+.5,puff+1,u)),lit,hair=0,col=mix((.13,.08,.07),RST,max(L,near*.7)))
    tabletop(c,930)
    if L<1: c.set_source_rgba(.01,.014,.03,.72*(1-L)*(1-.5*near));c.rectangle(0,925,W,400);c.fill();pool(c,540,965,430,.75*near*fl)
    h=150;x=540;base=985;ell(c,x,base,92,22);c.set_source_rgb(.55,.38,.20);c.fill()
    on=ss(.42,.6,u)*fl
    if on>0: candle(c,x,base,h,62,t,1) if on>.98 else (waxen(c,x,base,h,62),flame(c,x,base-h-9,38*on,t,on))
    else: waxen(c,x,base,h,62)
    if u>puff-.1 and u<puff+.35:
        for i in range(3): c.set_source_rgba(1,.95,.85,.5*(1-abs(u-puff-.1)/.25) if abs(u-puff-.1)<.25 else 0);c.set_line_width(4);c.move_to(520+i*20,700);c.line_to(528+i*12,770);c.stroke()
    if out>.5: steam(c,x,base-h-12,t,2.0*(1-.5*ss(puff+2,puff+4,u)),230)
def waxen(c,x,base,h,w):
    q=C.LinearGradient(x-w/2,0,x+w/2,0);q.add_color_stop_rgb(0,.55,.43,.32);q.add_color_stop_rgb(.4,.86,.74,.58);q.add_color_stop_rgb(1,.42,.32,.25);c.set_source(q);c.rectangle(x-w/2,base-h,w,h);c.fill();ell(c,x,base-h,w/2,w*.1);c.set_source_rgb(.92,.82,.66);c.fill();c.set_source_rgb(.08,.05,.04);c.set_line_width(5);c.move_to(x,base-h);c.line_to(x,base-h-18);c.stroke()
SC['blackout']=blackout
def snuffed(c,u,t,p,at):   # the cold candle, close, under electric light
    bg(c,540,560,(.27,.18,.14),.95);glow(c,540,150,760,AM,.5);tabletop(c,960,-60,1140,320);x,base,h=540,1040,470;ell(c,x,base,230,50);c.set_source_rgb(.20,.12,.07);c.fill();ell(c,x,base-8,222,46);c.set_source_rgb(.62,.42,.22);c.fill();waxen(c,x,base-10,h,170)
    steam(c,x,base-h-40,t,2.2*(1-.6*ss(1,4,u)),300)
SC['snuffed']=snuffed
def noon(c,u,t,p,at):   # the middle of an ordinary day: somebody stops for a dog in a hat and thinks of you. line 2: nothing more, they wave and go on
    e=at(1);f=at(2);q=C.LinearGradient(0,0,0,1060);q.add_color_stop_rgb(0,.25,.36,.50);q.add_color_stop_rgb(1,.92,.66,.40);c.set_source(q);c.paint();glow(c,800,300,520,(1,.90,.62),.85);c.set_source_rgb(1,.95,.80);c.new_path();c.arc(800,300,62,0,7);c.fill()
    r=random.Random(6)
    for i in range(6):
        h=330+r.random()*300;x=i*190-40;c.set_source_rgb(.40-.03*(i%3),.27,.22);c.rectangle(x,1060-h,184,h);c.fill()
        for a in range(3):
            for b in range(int(h//110)): c.set_source_rgba(.98,.80,.52,.45);c.rectangle(x+24+a*52,1060-h+30+b*100,30,50);c.fill()
    q=C.LinearGradient(0,1040,0,1400);q.add_color_stop_rgb(0,.50,.32,.21);q.add_color_stop_rgb(1,.05,.035,.035);c.set_source(q);c.rectangle(0,1040,W,H);c.fill()
    for x,w in((300,150),(740,190)): ell(c,x+40,1090,w,18);c.set_source_rgba(.10,.05,.04,.45);c.fill()
    fig(c,300,1092,540,1,0,(.16,.38,.44),1.25,1,hair=(.10,.055,.045))
    # the arm with the phone
    c.set_line_cap(1);c.set_source_rgb(.11,.27,.32);c.set_line_width(34);c.move_to(318,715);c.line_to(372,790);c.line_to(428,742);c.stroke();c.set_source_rgb(.66,.41,.27);ell(c,436,736,18,18);c.fill();c.set_source_rgb(.05,.05,.07);wrect(c,424,668,38,78,8);c.fill()
    fk=max(0,1-abs(u-e+.05)/.14);glow(c,450,690,260,(1,1,1),.9*fk) if fk>0 else None
    dog(c,720,1092,185,t,0,-1)
    bubble(c,560,420,'saw this dog.',ss(e-.05,e+.2,u),1,-1,72);bubble(c,620,560,'thought of you',ss(e+1.25,e+1.25+.25,u),1,-1,72)
SC['noon']=noon
def morning(c,u,t,p,at):   # a cafe window in the early light: two cups, one chair still empty, somebody coming up the street
    e=at(-2) if p.get('late') else at(1);k=ss(.6,max(2,at(-1)+.2),u);bg(c,540,520,(.50,.33,.21),1)
    X,Y,w,h=130,205,820,560;c.save();c.rectangle(X,Y,w,h);c.clip();q=C.LinearGradient(0,Y,0,Y+h);q.add_color_stop_rgb(0,.36,.50,.68);q.add_color_stop_rgb(1,1,.80,.52);c.set_source(q);c.paint();glow(c,700,560,460,(1,.90,.62),1)
    r=random.Random(9)
    for i in range(7): hh=170+190*r.random();c.set_source_rgb(.62,.42,.31);c.rectangle(X+i*120-10,Y+h-90-hh,116,hh+20);c.fill()
    c.set_source_rgb(.46,.31,.23);c.rectangle(X,Y+h-90,w,100);c.fill()
    x=X+w-60-250*k;fig(c,x,Y+h-22+14*k,250+70*k,-1,.55*math.sin(u*6)*(1-ss(.97,1,k)),(.16,.38,.44),1.1,-1)
    c.restore();c.set_source_rgb(.22,.12,.08);c.set_line_width(26);c.rectangle(X,Y,w,h);c.stroke();c.set_line_width(12);c.move_to(540,Y);c.line_to(540,Y+h);c.stroke()
    c.set_source_rgba(1,.84,.54,.20);c.new_path();c.move_to(X,Y+h);c.line_to(X+w,Y+h);c.line_to(X+w-60,1000);c.line_to(X-120,1000);c.close_path();c.fill()
    c.set_source_rgb(.20,.11,.075);wrect(c,690,690,230,330,26);c.fill();c.set_source_rgb(.34,.20,.13);wrect(c,708,706,194,70,18);c.fill();c.set_source_rgb(.10,.06,.045)
    for i in range(3): c.rectangle(728+i*62,800,28,200);c.fill()
    face(c,270,650,150,.05,1.7,look=1,hair=1,col=RST);tabletop(c,950)
    for z in(300,800): cup(c,z,1010,1);steam(c,z,905,t,1.5)
def cup(c,x,y,s):
    ell(c,x,y,105,24);c.set_source_rgb(.72,.60,.47);c.fill();c.set_source_rgb(.90,.80,.64);c.set_line_width(14);c.new_path();c.arc(x+66,y-52,25,0,7);c.stroke();q=C.LinearGradient(x-62,0,x+62,0);q.add_color_stop_rgb(0,.99,.91,.76);q.add_color_stop_rgb(1,.66,.53,.40);c.set_source(q);wrect(c,x-62,y-100,124,98,22);c.fill();ell(c,x,y-98,62,13);c.set_source_rgb(.45,.24,.12);c.fill()
SC['morning']=morning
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
def latenight(c,u,t,p,at):   # sitting up in bed at midnight, a phone lights the face. line 1: by day, at a table, your own message and no answer
    e=at(1);d=ss(e-.35,e+.6,u);on=1-d;buzz=ss(.22,.36,u);bg(c,560,560,mix((.11,.17,.36),(.52,.36,.24),d),1)
    sky(c,130,215,320,400,d,t);tm='00:47' if d<.5 else '12:40';k=abs(1-2*d)
    txt(c,tm,800,330,120,(.74,.85,1) if d<.5 else (1,.84,.58),.95*k,'Wise Serif')
    c.push_group();c.set_source_rgb(.17,.20,.36);wrect(c,480,570,520,330,90);c.fill();c.pop_group_to_source();c.paint_with_alpha(on)
    face(c,745,600,180,.25+.1*d,1.0+.55*on,look=-.5,hair=1,col=mix((.16,.22,.40),RST,d),cold=d<.5)
    if d<1: c.save();face_mask(c,745,600,180);glow(c,660,760,330,(.62,.80,1),.55*on*(.55+.45*buzz));c.restore()
    c.push_group();quilt(c,905,0);c.pop_group_to_source();c.paint_with_alpha(on)
    if d>0: c.push_group();tabletop(c,930);cup(c,880,1010,1);c.pop_group_to_source();c.paint_with_alpha(d)
    sh=6*math.sin(t*52)*buzz*(1-ss(.7,.95,u));handset(c,600+sh,850,1.1,(.45+.55*buzz)*on+.10*d)
    bub2(c,325,735,'I miss you',ss(.24,.42,u)*on,76);bubble(c,300,735,'how’s your day?',ss(e+.3,e+.6,u),1,1,58);txt(c,'seen 9:05',270,850,44,(1,.90,.74),.95*ss(e+.9,e+1.3,u),'Wise Ital')
SC['latenight']=latenight
def selfie(c,u,t,p,at):   # the phone as a mirror. 'you up?' drops in; line 2: the pillow hair is smoothed down, for a phone
    e=at(p.get('fix',2));k=ss(e+.3,e+1.3,u);bg(c,540,600,(.12,.17,.34),.95);glow(c,540,620,760,(.45,.60,.95),.42)
    c.set_source_rgb(.035,.035,.05);wrect(c,255,205,570,850,70);c.fill();c.save();wrect(c,277,227,526,806,52);c.clip()
    q=C.LinearGradient(0,227,0,1033);q.add_color_stop_rgb(0,.15,.20,.36);q.add_color_stop_rgb(1,.34,.25,.26);c.set_source(q);c.paint();glow(c,540,640,420,(1,.76,.48),.42)
    x,y,s=540,690+6*math.sin(t*1.1),215;c.set_line_cap(1);rr=random.Random(12);c.set_source_rgb(.115,.060,.045)
    for i in range(58):   # soft loose strands, all over the place, then lying down
        A=-3.3+i*3.46/57;l=s*(.12+.24*rr.random())*(1-k);b=(rr.random()-.5)*1.5*(1-k);X0,Y0=x+math.cos(A)*s*.37,y-s*.04+math.sin(A)*s*.46;X1,Y1=X0+math.cos(A+b)*l,Y0+math.sin(A+b)*l
        c.set_line_width(7);c.new_path();c.move_to(X0,Y0);c.curve_to(X0+math.cos(A)*l*.6,Y0+math.sin(A)*l*.6,X1+math.cos(A+b+1.4)*l*.2,Y1+math.sin(A+b+1.4)*l*.2,X1,Y1);c.stroke()
    face(c,x,y,s,.05,1.75,hair=1,col=(.24,.30,.46),cut=1040);c.set_source_rgb(.10,.05,.04)
    for z in(-1,1): ell(c,x+z*27,y+6,7,8.5);c.fill()
    c.set_source_rgba(.30,.10,.07,.9);c.set_line_width(6);c.new_path();c.arc(x,y+38,22+8*k,.45,2.69);c.stroke()
    h=ss(e+.05,e+.35,u)*(1-ss(e+1.35,e+1.7,u))
    if h>0:   # the hand going over the hair
        hx=x-s*.55-260*(1-h);hy=y-s*.50+s*.80*k;c.set_source_rgb(.62,.38,.25);c.set_line_width(20)
        for i in range(4): c.move_to(hx-44,hy+34+i*7);c.line_to(hx+22-i*5,hy-10+i*21);c.stroke()
        c.set_line_width(54);c.move_to(hx-60,hy+56);c.line_to(hx-190,hy+420);c.stroke()
    c.restore();a=ss(.12,.34,u);yy=250-60*(1-a);c.push_group();wrect(c,300,yy,480,128,38);c.set_source_rgb(.90,.93,1);c.fill();txt(c,'you up?',335,yy+84,74,(.08,.10,.18),1,'Wise Ital','l');txt(c,'now',728,yy+78,38,(.35,.40,.52),1,'Wise Serif');c.pop_group_to_source();c.paint_with_alpha(a)
SC['selfie']=selfie
def reply(c,u,t,p,at):   # midnight again. this time you answer with a question, and the dots begin to move
    e=at(1);bg(c,540,600,(.12,.17,.34),.95);glow(c,540,620,760,(.45,.60,.95),.42+.06*math.sin(t*2));c.set_source_rgb(.030,.030,.045);wrect(c,225,205,630,850,72);c.fill_preserve();c.set_source_rgba(.60,.74,1,.55);c.set_line_width(6);c.stroke()
    txt(c,'00:47',540,370,130,(.86,.91,1),.95,'Wise Serif')
    def b(x,y,w,h,col,s,tc,a,sz):
        if a>0: c.push_group();wrect(c,x,y,w,h,h*.42);c.set_source_rgb(*col);c.fill();txt(c,s,x+w/2,y+h*.66,sz,tc,1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
    b(265,450,310,130,(.24,.30,.48),'you up?',(.94,.96,1),ss(.1,.35,u),76)
    k=ss(e-.1,e+.15,u)
    if k>0: glow(c,620,685,330,AM,.45*k)
    b(410,620,405,140,(.96,.68,.34),'breakfast?',(.14,.07,.04),k,88);d=ss(e+.9,e+1.15,u)
    if d>0:
        wrect(c,265,805,200,100,48);c.set_source_rgba(.24,.30,.48,d);c.fill()
        for i in range(3): c.set_source_rgba(.94,.96,1,d*(.35+.65*max(0,math.sin(t*6-i*.9))));ell(c,318+i*47,855,13,13);c.fill()
SC['reply']=reply
