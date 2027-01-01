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

def eyes(c,x,y,s,dx=0,col=(.10,.05,.04)):
    for z in(-1,1): ell(c,x+z*s*.13+dx,y+s*.05,s*.035,s*.043);c.set_source_rgb(*col);c.fill()
def mouth(c,x,y,s,v,dx=0):   # v 1 smile .. -1 worried
    c.set_source_rgba(.30,.10,.07,.95);c.set_line_width(s*.033);c.set_line_cap(1);c.new_path();Y=y+s*.25;c.move_to(x+dx-s*.10,Y-v*s*.03);c.curve_to(x+dx-s*.04,Y+v*s*.035,x+dx+s*.04,Y+v*s*.035,x+dx+s*.10,Y-v*s*.03);c.stroke()
def city(c,y0,y1,t,seed=3,dx=0):
    r=random.Random(seed)
    for i in range(60):
        x=(r.random()*1300+dx)%1300-110;y=y0+r.random()*(y1-y0);k=r.random();a=.35+.30*math.sin(t*1.1+i);glow(c,x,y,18+34*r.random(),(1,.72,.36) if k<.62 else ((.55,.72,1) if k<.85 else (1,.35,.25)),.75*abs(a)+.15)
def taxi(c,u,t,p,at):   # a taxi at night, seen from the front. someone in the back leans forward and says it
    e=at(1);bg(c,540,420,(.13,.19,.38),1);city(c,200,640,t);Y=(.95,.66,.16);D=(.55,.31,.07)
    c.set_source_rgb(.045,.05,.085);c.rectangle(0,1010,W,H);c.fill();glow(c,540,1120,620,AM,.35)
    bob=3*math.sin(t*9);c.save();c.translate(0,bob)
    glow(c,540,262,330,(1,.86,.5),.85);wrect(c,390,212,300,104,26);c.set_source_rgb(1,.93,.72);c.fill();txt(c,'TAXI',540,291,84,(.13,.08,.05),1,'Wise Serif',track=10)
    c.new_path();c.move_to(255,345);c.curve_to(330,312,750,312,825,345);c.line_to(965,760);c.line_to(115,760);c.close_path();c.set_source_rgb(*Y);c.fill()
    def glass(): c.new_path();c.move_to(290,375);c.curve_to(360,350,720,350,790,375);c.line_to(905,745);c.line_to(175,745);c.close_path()
    glass();q=C.LinearGradient(0,350,0,745);q.add_color_stop_rgb(0,.10,.13,.25);q.add_color_stop_rgb(1,.34,.22,.15);c.set_source(q);c.fill();c.save();glass();c.clip();glow(c,540,400,420,(1,.80,.48),.60)
    k=ss(.15,.7,u);px,py,ps=395+20*k,560-18*k,112;face(c,px,py,ps,.1,1.5,look=.6,hair=0,col=(.18,.27,.46));eyes(c,px,py,ps,ps*.07);o=.3+.7*abs(math.sin(u*11))*(1 if .2<u<e-.1 else 0);ell(c,px+ps*.06,py+ps*.28,ps*.07,ps*.02+ps*.055*o);c.set_source_rgb(.30,.09,.07);c.fill()
    c.set_source_rgb(.15,.09,.07);wrect(c,520,560,270,300,40);c.fill()
    nd=.5*max(0,math.sin((u-e-.35)*5.5))*(1 if e+.35<u<e+1.5 else 0);dx,dy,ds=668,545,146;face(c,dx,dy,ds,nd,1.5,look=-.35*ss(.5,1,u),hair=3,col=(.35,.33,.20));dd=dy+nd*ds*.17;eyes(c,dx,dd,ds,-ds*.05*ss(.5,1,u));mouth(c,dx,dd,ds,.25+.9*ss(e,e+.5,u),-ds*.02)
    c.set_source_rgb(.04,.035,.045);c.set_line_width(20);c.save();c.translate(672,745);c.scale(1,.62);c.new_path();c.arc(0,0,112,3.0,6.43);c.restore();c.stroke()
    c.set_source_rgba(1,1,1,.07);c.new_path();c.move_to(300,360);c.line_to(430,350);c.line_to(300,760);c.line_to(160,760);c.close_path();c.fill();c.restore()
    glass();c.set_source_rgb(.10,.07,.05);c.set_line_width(12);c.stroke()
    q=C.LinearGradient(0,750,0,1040);q.add_color_stop_rgb(0,1,.76,.26);q.add_color_stop_rgb(1,*D);c.set_source(q);wrect(c,75,750,930,290,58);c.fill();c.set_source_rgba(.35,.18,.04,.6);c.set_line_width(5);c.move_to(300,765);c.line_to(250,880);c.move_to(780,765);c.line_to(830,880);c.stroke()
    for i in range(20): c.set_source_rgb(*((.09,.06,.05) if i%2 else (.98,.90,.72)));c.rectangle(290+i*25,800,25,24);c.fill()
    c.set_source_rgb(.09,.065,.06);wrect(c,330,890,420,90,24);c.fill();c.set_source_rgba(.95,.80,.50,.5);c.set_line_width(4)
    for i in range(3): c.move_to(350,912+i*23);c.line_to(730,912+i*23);c.stroke()
    for x in(190,890): glow(c,x,920,230,(1,.92,.70),.85);ell(c,x,920,62,54);c.set_source_rgb(1,.96,.82);c.fill()
    c.set_source_rgb(.05,.04,.045);wrect(c,95,1020,890,50,22);c.fill();c.restore()
    bubble(c,330,420,'nobody knows this',ss(.28,.5,u)*(1-ss(e+.2,e+.5,u)*0),1,1,58)
SC['taxi']=taxi
def sis(c,u,t,p,at):   # her message. the true answer is typed, then taken back, and a small bright lie goes out
    e=at(1);bg(c,540,600,(.14,.18,.36),.95);glow(c,540,620,760,(.45,.60,.95),.45);c.set_source_rgb(.032,.032,.05);wrect(c,215,205,650,860,74);c.fill_preserve();c.set_source_rgba(.60,.74,1,.55);c.set_line_width(6);c.stroke()
    c.save();c.new_path();c.arc(330,315,62,0,7);c.clip();c.set_source_rgb(.90,.58,.28);c.paint();face(c,330,302,58,0,1.5,hair=2,col=RST);eyes(c,330,302,58);mouth(c,330,302,58,1);c.restore();txt(c,'my sister',430,338,74,(.97,.94,.90),1,'Wise Serif','l')
    c.set_source_rgba(.6,.7,1,.25);c.rectangle(215,405,650,3);c.fill()
    def b(x,y,w,h,col,s,tc,a,sz):
        if a>0: c.push_group();wrect(c,x,y,w,h,h*.40);c.set_source_rgb(*col);c.fill();txt(c,s,x+w/2,y+h*.66,sz,tc,1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
    b(255,450,420,124,(.24,.30,.48),'you ok? really?',(.95,.97,1),ss(.0,.25,u),64)
    S='not really, I';q=at(-1)-.55;n=int(len(S)*ss(.5,1.5,u)) if u<1.75 else int(len(S)*(1-ss(1.75,max(2.1,e+.5),u)));sent=ss(q,q+.2,u)
    c.set_source_rgb(.12,.14,.23);wrect(c,255,925,570,96,46);c.fill();txt(c,S[:n],295,990,60,(.93,.95,1),1,'Wise Ital','l')
    if (t*2)%1<.55: c.select_font_face('Wise Ital');c.set_font_size(60);c.set_source_rgb(.96,.68,.34);c.rectangle(302+c.text_extents(S[:n])[4],945,5,56);c.fill()
    if sent: glow(c,690,700,260,AM,.4*sent)
    b(500,630,325,130,(.96,.68,.34),'all good!',(.14,.07,.04),sent,78)
SC['sis']=sis
def redstop(c,u,t,p,at):   # from the back seat: a red light, the back of a head
    bg(c,540,420,(.10,.12,.24),1);city(c,300,760,t,8);gr=ss(at(-1)-.2,at(-1),u)
    c.set_source_rgb(.07,.07,.10);c.rectangle(0,790,W,300);c.fill();rain(c,t,0,200,W,620,.9)
    c.set_source_rgb(.03,.03,.04);c.rectangle(318,200,16,620);c.fill();wrect(c,236,250,180,420,40);c.fill()
    for i,(k,on) in enumerate((((1,.20,.12),1-gr),((1,.72,.2),0),((.30,1,.55),gr))):
        Y=325+i*135;c.set_source_rgb(*[z*(.14+.86*on) for z in k]);c.new_path();c.arc(326,Y,50,0,7);c.fill();glow(c,326,Y,420,k,.75*on) if on else None
    wash=(1,.20,.12) if gr<.5 else (.30,1,.55);glow(c,540,820,700,wash,.25)
    c.set_source_rgb(.035,.032,.045);c.new_path();c.rectangle(0,900,W,H);c.fill();c.set_line_width(90);c.move_to(0,170);c.line_to(W,170);c.stroke()
    # mirror with his eyes
    wrect(c,590,232,360,118,40);c.set_source_rgb(.02,.02,.03);c.fill();c.save();wrect(c,604,244,332,94,32);c.clip();c.set_source_rgb(.32,.22,.18);c.paint();glow(c,770,300,230,(1,.70,.45),.6);c.set_source_rgb(.60,.36,.24);wrect(c,665,225,210,140,50);c.fill();c.set_source_rgb(.10,.055,.045)
    for z in(-1,1): ell(c,770+z*46,300,13,12 if (t%3.1)>.14 else 2);c.fill();c.set_line_width(9);c.move_to(770+z*28,264);c.line_to(770+z*70,271);c.stroke()
    c.restore();c.set_source_rgb(.02,.02,.03);c.rectangle(762,200,16,40);c.fill()
    # the back of the driver, rim-lit by the light
    x,y,s=705,690,205
    c.set_source_rgb(.15,.085,.07);wrect(c,x-235,850,470,520,70);c.fill()
    def sil():
        c.new_path();c.arc(x,y,s*.50,0,7);c.close_path();c.move_to(x-s*1.25,y+s*2.4);c.curve_to(x-s*1.2,y+s*.85,x-s*.35,y+s*.85,x-s*.22,y+s*.45);c.line_to(x+s*.22,y+s*.45);c.curve_to(x+s*.35,y+s*.85,x+s*1.2,y+s*.85,x+s*1.25,y+s*2.4);c.close_path()
    sil();c.set_source_rgb(.10,.075,.085);c.fill();c.save();sil();c.clip();sil();q=C.LinearGradient(x-s*1.2,0,x+s*.5,0);q.add_color_stop_rgba(0,*wash,.95);q.add_color_stop_rgba(1,*wash,0);c.set_source(q);c.set_line_width(26);c.stroke();c.restore()
    c.set_source_rgb(.20,.11,.085);wrect(c,x-120,850,240,150,46);c.fill();wrect(c,x-270,925,540,520,80);c.fill();wrect(c,-120,860,430,520,70);c.fill()
    for i,(s_,X,Y) in enumerate((('so, anyway…',250,815),('I never told anyone',345,935),)): bubble(c,X,Y,s_,ss(.25+i*1.0,.5+i*1.0,u),1,-1,58)
SC['redstop']=redstop
def names(c,u,t,p,at):   # twenty names, one small light each. line 1: nine of them (45%) turn out to be people nobody calls important
    e=at(1);bg(c,540,620,(.11,.15,.28),.95);glow(c,540,600,700,AM,.30);odd=[1,3,6,8,9,12,15,17,18];lab={1:'doctor',8:'coworker',15:'barber'}
    for i in range(20):
        x=213+(i%4)*218;y=280+(i//4)*192;a=ss(i*.10,i*.10+.35,u);k=odd.index(i) if i in odd else -1;v=ss(e+.2+k*.13,e+.5+k*.13,u) if k>=0 else 0
        glow(c,x,y,130,mix(AM,(.40,.60,1),v),.55*a);c.push_group();c.save();c.new_path();c.arc(x,y,74,0,7);c.clip();c.set_source_rgb(*mix((.80,.47,.20),(.20,.30,.54),v));c.paint();L=1.5-.5*v
        face(c,x,y-12,74,0,L,hair=(i*7+i//4)%4,col=mix((RST,GRN,(.36,.28,.16))[i%3],(.13,.18,.32),v),cold=v>.5,cut=1200);c.restore();c.new_path();c.arc(x,y,74,0,7);c.set_source_rgb(*mix((1,.80,.48),(.55,.72,1),v));c.set_line_width(5);c.stroke();c.pop_group_to_source();c.paint_with_alpha(a)
        if i in lab and v>0: c.push_group();wrect(c,x-98,y+36,196,58,26);c.set_source_rgb(.86,.91,1);c.fill();txt(c,lab[i],x,y+78,44,(.08,.11,.22),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(v)
SC['names']=names
def awake(c,u,t,p,at):   # two windows in the night. he sleeps. line 1: she would not
    e=at(1);k=ss(e-.1,e+.15,u);bg(c,540,500,(.10,.14,.27),1);c.set_source_rgb(.085,.07,.095);c.rectangle(0,200,W,H);c.fill();c.set_source_rgba(0,0,0,.22);c.set_line_width(4)
    for j in range(16):
        Y=230+j*58;c.move_to(0,Y);c.line_to(W,Y);c.stroke()
        for i in range(10): X=i*120+(60 if j%2 else 0);c.move_to(X,Y);c.line_to(X,Y+58);c.stroke()
    for n,(x,lt) in enumerate(((285,0),(795,1))):
        w,h=400,620;y=320;on=(k if lt else 0)
        if on: glow(c,x,y+300,640,AM,.75*on)
        c.save();c.rectangle(x-w/2,y,w,h);c.clip();c.set_source_rgb(*mix((.10,.14,.27),(.86,.55,.27),on));c.paint()
        if not lt:
            glow(c,x+60,y+120,380,(.50,.66,1),.50);c.set_source_rgb(.60,.68,.88);wrect(c,x-190,y+395,300,120,50);c.fill()
            c.save();c.translate(x-40,y+372);c.rotate(-1.35);ell(c,0,0,66,80);c.set_source_rgb(.10,.07,.08);c.fill();ell(c,-8,12,52,62);c.set_source_rgb(.46,.36,.38);c.fill();c.set_source_rgb(.10,.07,.08);c.set_line_width(6);c.set_line_cap(1)
            for z in(-1,1): c.new_path();c.arc(-8+z*21,12,9,.3,2.84);c.stroke()
            c.restore();br=5*math.sin(t*1.5)
            c.set_source_rgb(.36,.33,.17);c.new_path();c.move_to(x-210,y+500);c.curve_to(x-60,y+420-br,x+60,y+400-br,x+220,y+450);c.line_to(x+220,y+640);c.line_to(x-210,y+640);c.close_path();c.fill()
            for i in range(3): v=(t*.30+i/3)%1;txt(c,'z',x+20+90*v+10*math.sin(v*8),y+310-190*v,50+40*v,(.84,.90,1),.95*math.sin(v*math.pi),'Wise Ital')
        else:
            if on>0:
                c.push_group();glow(c,x+120,y+140,420,(1,.88,.6),.8);c.set_source_rgb(.98,.84,.56);c.new_path();c.move_to(x+90,y+110);c.line_to(x+150,y+110);c.line_to(x+185,y+210);c.line_to(x+55,y+210);c.close_path();c.fill();c.set_source_rgb(.30,.16,.10);c.rectangle(x+114,y+210,12,300);c.fill();c.set_source_rgb(.95,.82,.62);wrect(c,x-200,y+330,330,200,60);c.fill()
                X,Y=x-45,y+260;face(c,X,Y,122,.15,1.4,look=.3,hair=2,col=RST,cut=y+h);eyes(c,X,Y+3,122,4);mouth(c,X,Y+3,122,-.9,4);c.set_source_rgb(.46,.24,.17);c.new_path();c.move_to(x-210,y+520);c.curve_to(x-90,y+460,x+60,y+470,x+220,y+520);c.line_to(x+220,y+640);c.line_to(x-210,y+640);c.close_path();c.fill();c.pop_group_to_source();c.paint_with_alpha(on)
        c.restore();c.set_source_rgb(.32,.20,.14);c.set_line_width(22);c.rectangle(x-w/2,y,w,h);c.stroke();c.set_source_rgb(.40,.26,.18);c.rectangle(x-w/2-26,y+h,w+52,34);c.fill()
SC['awake']=awake
def herface(c,u,t,p,at):   # breakfast, across from her. line 1: you can already see it, the smile going out
    e=at(1);v=ss(e+.3,e+1.7,u);bg(c,540,520,mix((.56,.36,.22),(.20,.20,.30),v),1);sky(c,90,210,300,380,1-.25*v,t);glow(c,540,480,720,AM,.55*(1-.65*v))
    c.set_source_rgb(.20,.11,.08);wrect(c,760,300,210,16,4);c.fill()
    for i in range(3): c.set_source_rgb(*((.62,.24,.14),(.86,.74,.54),(.20,.36,.32))[i]);wrect(c,782+i*64,238,48,62,10);c.fill()
    x,y,s=540,590,265;face(c,x,y,s,.28*v,1.65-.55*v,look=0,hair=2,col=RST);Y=y+.28*v*s*.17;eyes(c,x,Y,s)
    c.set_source_rgb(.10,.05,.04);c.set_line_width(8);c.set_line_cap(1)
    for z in(-1,1): c.move_to(x+z*s*.07,Y-s*(.088+.018*v));c.line_to(x+z*s*.20,Y-s*(.080-.025*v));c.stroke()
    mouth(c,x,Y,s,1.3-1.85*v);tabletop(c,960)
    c.save();c.translate(0,0);cup(c,300,1030,1);steam(c,300,925,t,1.4);cup(c,790,1030,1);steam(c,790,925,t,1.4);c.restore()
SC['herface']=herface
def carside(c,u,t,p,at):   # two people in a small car at dusk, both looking ahead. it is easier to say it to a road
    q=C.LinearGradient(0,0,0,960);q.add_color_stop_rgb(0,.13,.17,.36);q.add_color_stop_rgb(.55,.62,.34,.34);q.add_color_stop_rgb(1,1,.68,.34);c.set_source(q);c.paint();glow(c,850,800,620,(1,.84,.50),.95);c.set_source_rgb(1,.93,.72);c.new_path();c.arc(850,800,72,0,7);c.fill()
    for lay,(sp,col,hh) in enumerate(((40,(.40,.22,.27),110),(95,(.24,.14,.19),70))):
        c.set_source_rgb(*col);c.new_path();c.move_to(-20,1000)
        for i in range(56): X=i*20-20;c.line_to(X,930-hh-45*math.sin((X+u*sp)*.006+lay*2)-18*math.sin((X+u*sp)*.017));
        c.line_to(1100,1000);c.close_path();c.fill()
    c.set_source_rgb(.11,.075,.10);c.rectangle(0,925,W,H);c.fill()
    for i in range(5): X=(i*300-u*520)%1500-250;c.set_source_rgba(1,.84,.56,.75);c.rectangle(X,1092,150,12);c.fill()
    for i in range(3): X=(i*620-u*330)%1860-380;c.set_source_rgb(.07,.05,.08);c.rectangle(X,470,13,460);c.fill();c.rectangle(X-45,500,104,9);c.fill()
    c.save();c.translate(-10,4*math.sin(t*8));K=(.20,.47,.44);Kd=(.09,.23,.24)
    c.new_path();c.move_to(90,1010);c.line_to(90,830);c.curve_to(95,790,150,782,205,776);c.curve_to(260,600,310,560,400,556);c.line_to(640,556);c.curve_to(740,560,790,680,830,772);c.curve_to(930,785,990,800,1000,860);c.line_to(1000,1010);c.close_path();q=C.LinearGradient(0,556,0,1010);q.add_color_stop_rgb(0,*K);q.add_color_stop_rgb(1,*Kd);c.set_source(q);c.fill()
    def win(): c.new_path();c.move_to(262,776);c.curve_to(300,640,335,596,410,594);c.line_to(632,594);c.curve_to(705,598,742,690,772,776);c.close_path()
    win();q=C.LinearGradient(262,0,772,0);q.add_color_stop_rgb(0,.55,.33,.28);q.add_color_stop_rgb(1,1,.76,.44);c.set_source(q);c.fill();c.save();win();c.clip()
    for x,hc,cc in((395,(.13,.065,.045),(.18,.27,.46)),(610,(.085,.05,.05),RST)):
        y=700;c.set_source_rgb(*cc);c.new_path();c.arc(x-4,y+122,72,math.pi,0);c.close_path();c.fill();c.set_source_rgb(.64,.38,.25);c.rectangle(x-14,y+30,28,40);c.fill();ell(c,x,y,39,47);c.fill();c.new_path();c.move_to(x+34,y-8);c.line_to(x+52,y+13);c.line_to(x+32,y+20);c.close_path();c.fill()
        c.set_source_rgb(*hc);c.new_path();c.arc(x-7,y-8,45,1.9,5.35);c.close_path();c.fill();ell(c,x+22,y-4,4.5,5.5);c.fill()
        if x==610: ell(c,x-46,y-38,20,19);c.fill()
        c.set_line_width(4);c.new_path();c.arc(x+22,y+16,10,.5,1.9);c.stroke()
    c.restore();win();c.set_source_rgb(.06,.14,.15);c.set_line_width(12);c.stroke();c.set_line_width(13);c.move_to(512,594);c.line_to(512,776);c.stroke();c.set_source_rgba(.03,.09,.10,.6);c.set_line_width(5);c.move_to(512,780);c.line_to(512,1000);c.move_to(262,790);c.line_to(270,1000);c.move_to(776,790);c.line_to(760,1000);c.stroke();c.set_source_rgb(.94,.80,.56);wrect(c,440,815,52,13,6);c.fill();wrect(c,690,815,52,13,6);c.fill()
    glow(c,1000,865,260,(1,.92,.66),.9);ell(c,980,865,24,32);c.set_source_rgb(1,.96,.80);c.fill();c.set_source_rgb(.85,.16,.10);wrect(c,88,845,22,52,8);c.fill()
    for x in(275,815):
        c.set_source_rgb(.03,.03,.045);c.new_path();c.arc(x,1010,82,0,7);c.fill();c.set_source_rgb(.62,.54,.46);c.new_path();c.arc(x,1010,44,0,7);c.fill();c.set_source_rgb(.10,.08,.09);c.set_line_width(8)
        for j in range(5): a=u*9+j*1.2566;c.move_to(x,1010);c.line_to(x+40*math.cos(a),1010+40*math.sin(a));c.stroke()
    c.restore();bubble(c,400,435,'can I tell you something?',ss(at(1)-.1,at(1)+.2,u),1,-1,64);
SC['carside']=carside
