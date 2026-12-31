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
    c.new_path();c.arc(f*.2,-90,8.0,2.1 if f>0 else -1.25,(2.1 if f>0 else -1.25)+3.3);c.close_path();c.set_source_rgb(*hair);c.fill()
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
def leaving(c,u,t,p,at):   # dinner is on the table. somebody waits. you are at the open door in your coat, then you are gone
    g=ss(.45,1.9,u);cl=ss(1.6,2.35,u);bg(c,380,520,(.34,.20,.13),1);hang(c,330,310,170,1-.18*cl)
    b=1050;c.set_source_rgb(.075,.050,.048);c.rectangle(0,b,W,H);c.fill()
    x0,x1,y0=700,1000,330;c.set_source_rgb(.085,.14,.27);c.rectangle(x0,y0,x1-x0,b-y0);c.fill()
    c.save();c.rectangle(x0,y0,x1-x0,b-y0);c.clip();glow(c,860,560,330,(.42,.58,.95),.6);r=random.Random(5)
    c.set_source_rgb(.04,.06,.11);c.rectangle(x0,930,400,200);c.fill()
    for i in range(16): c.set_source_rgba(1,.82,.5,.6);c.rectangle(x0+r.random()*300,850+r.random()*70,7,9);c.fill()
    fig(c,825+70*g,b+22-110*g,560-230*g,1,.5*math.sin(u*7)*(1-cl)*ss(.3,.6,u),GRN,1.25-.6*g,-1)
    c.restore()
    if cl>0:   # the door swings to
        w=(x1-x0)*cl;c.new_path();c.move_to(x1,y0);c.line_to(x1-w,y0-26*(1-cl));c.line_to(x1-w,b+34*(1-cl));c.line_to(x1,b);c.close_path();c.set_source_rgb(.26,.135,.085);c.fill();c.set_source_rgb(.18,.09,.06);c.rectangle(x1-w*.84,y0+60,w*.68,250);c.fill();c.rectangle(x1-w*.84,y0+370,w*.68,270);c.fill();c.set_source_rgb(.95,.70,.36);c.new_path();c.arc(x1-w*.90,b-370,13,0,7);c.fill()
    c.set_source_rgb(.20,.105,.07);c.set_line_width(24);c.move_to(x0,b);c.line_to(x0,y0);c.line_to(x1,y0);c.line_to(x1,b);c.stroke()
    c.set_source_rgba(.45,.62,1,.22*(1-cl));c.new_path();c.move_to(x0,b);c.line_to(x1,b);c.line_to(x1+40,b+130);c.line_to(x0-150,b+130);c.close_path();c.fill()
    face(c,215,590+10*cl,152,.45*ss(2.4,3.4,u),1.35,look=1-.6*ss(2.6,3.4,u),hair=1,col=RST)
    c.set_source_rgb(.22,.12,.08);wrect(c,440,690,150,300,24);c.fill();c.set_source_rgb(.33,.18,.11);wrect(c,452,702,126,60,16);c.fill();c.set_source_rgb(.10,.06,.05);c.rectangle(470,775,16,200);c.rectangle(507,775,16,200);c.rectangle(544,775,16,200);c.fill()
    tabletop(c,930,-60,690,200);pool(c,320,970,330,.5)
    for x in(215,505): bowl(c,x,955,74);steam(c,x,940,t,1.3)
SC['leaving']=leaving
def drawer(c,u,t,p,at):   # a cup made the way you like it, and a drawer emptied for you. line 2: a cold torch goes looking for what is wrong with it
    e1=at(1);e2=at(2);d=ss(e1-.2,e1+1.0,u);v=ss(e2-.2,e2+.6,u);bg(c,540,460,(.30,.19,.13),.95);glow(c,300,330,620,AM,.62)
    c.set_source_rgb(.03,.025,.03);c.rectangle(812,330,12,130);c.fill();ell(c,818,462,70,14);c.fill();c.new_path();c.move_to(765,190);c.line_to(871,190);c.line_to(918,335);c.line_to(718,335);c.close_path();c.set_source_rgb(1,.80,.48);c.fill();glow(c,818,290,380,(1,.82,.5),.7)
    q=C.LinearGradient(0,460,0,1200);q.add_color_stop_rgb(0,.40,.21,.12);q.add_color_stop_rgb(1,.14,.075,.055);c.set_source(q);c.rectangle(110,480,860,900);c.fill();c.set_source_rgb(.62,.36,.19);wrect(c,80,455,920,40,8);c.fill()
    # the cup, with a note
    x,y=330,456;glow(c,x,y-60,240,AM,.4);steam(c,x,y-130,t,1.6,150);c.set_source_rgb(.90,.80,.64);c.set_line_width(17);c.new_path();c.arc(x+78,y-66,34,0,7);c.stroke();q=C.LinearGradient(x-75,0,x+75,0);q.add_color_stop_rgb(0,.72,.58,.44);q.add_color_stop_rgb(1,.99,.91,.76);c.set_source(q);wrect(c,x-76,y-132,152,132,18);c.fill();ell(c,x,y-130,76,15);c.set_source_rgb(.55,.28,.12);c.fill()
    a=ss(.25,.8,u);c.save();c.translate(560,y-62);c.rotate(-.05);c.set_source_rgba(.98,.92,.76,a);c.rectangle(-104,-58,208,112);c.fill();txt(c,'two sugars,',0,-12,46,(.28,.13,.08),a,'Wise Ital');txt(c,'like always',0,34,46,(.28,.13,.08),a,'Wise Ital');c.restore()
    c.set_source_rgb(.21,.11,.07);c.rectangle(150,530,780,96);c.fill();c.set_source_rgb(.90,.64,.32);ell(c,540,578,17,17);c.fill()
    # the open drawer, seen from above
    D=330*d;Y=665
    c.set_source_rgb(.05,.03,.03);c.rectangle(150,Y,780,130);c.fill()
    if D>4:
        c.save();c.new_path();c.move_to(165,Y+8);c.line_to(915,Y+8);c.line_to(915+45*d,Y+8+D);c.line_to(165-45*d,Y+8+D);c.close_path();q=C.LinearGradient(0,Y,0,Y+D);q.add_color_stop_rgb(0,.20,.11,.07);q.add_color_stop_rgb(1,.66,.42,.24);c.set_source(q);c.fill_preserve();c.clip()
        oy=Y+8+D-330
        for i,(cx,cl) in enumerate(((230,(.46,.20,.13)),(390,(.62,.50,.36)))):
            for j in range(3): k=1-.16*(2-j);c.set_source_rgb(*[z*k for z in ((cl if j!=1 else (.30,.34,.42)))]);wrect(c,cx-72+(j%2)*6,oy+50+j*78,146,96,20);c.fill();c.set_source_rgba(0,0,0,.25);c.set_line_width(3);c.move_to(cx-60,oy+98+j*78);c.line_to(cx+60,oy+98+j*78);c.stroke()
        c.set_source_rgb(.36,.20,.12);c.rectangle(492,oy,16,330);c.fill();glow(c,730,oy+190,260,(1,.80,.46),.75*(1-v))
        c.save();c.translate(728,oy+175);c.rotate(.06);c.set_source_rgb(.99,.93,.78);c.rectangle(-104,-62,208,124);c.fill();txt(c,'yours',0,22,82,(.30,.14,.08),1,'Wise Ital');c.restore();c.restore()
    F=Y+8+D;w=780+90*d;q=C.LinearGradient(0,F,0,F+150);q.add_color_stop_rgb(0,.60,.34,.18);q.add_color_stop_rgb(1,.32,.17,.10);c.set_source(q);wrect(c,540-w/2,F,w,140,8);c.fill();c.set_source_rgb(.96,.72,.38);ell(c,540,F+70,20,20);c.fill()
    if v>0:   # lights down, a torch
        k=(u-e2);X=700+170*math.sin(k*2.1+.4);YY=Y+185+95*math.sin(k*3.1)
        q=C.RadialGradient(X,YY,90,X,YY,250);q.add_color_stop_rgba(0,.02,.03,.06,0);q.add_color_stop_rgba(.55,.015,.022,.05,.80*v);q.add_color_stop_rgba(1,.015,.022,.05,.88*v);c.set_source(q);c.paint();glow(c,X,YY,230,(.70,.84,1),.40*v)
SC['drawer']=drawer
def facedown(c,u,t,p,at):   # the phone goes face down and keeps glowing. line 1: a fight about a plate
    e=at(1);f=ss(.55,1.15,u);v=ss(e-.3,e+.3,u);bg(c,540,560,(.13,.16,.27),.8)
    q=C.LinearGradient(0,300,0,1250);q.add_color_stop_rgb(0,.10,.062,.055);q.add_color_stop_rgb(1,.25,.14,.09);c.set_source(q);c.rectangle(0,300,W,H);c.fill();glow(c,540,150,800,AM,.30)
    c.set_source_rgba(0,0,0,.16);c.set_line_width(4)
    for i in range(6): c.move_to(540+(i-2.5)*150,300);c.line_to(540+(i-2.5)*290,1300);c.stroke()
    x,y=540-235*v,690+10*v;s=1-.22*v;bz=5*math.sin(t*60)*(1 if (u*0.62)%1<.30 and u>1.4 else 0);sx=abs(math.cos(f*math.pi));back=f>.5
    c.save();c.translate(x+bz,y);c.rotate(-.07);c.scale(s,s)
    pu=.65+.35*math.sin(t*3)
    if back: glow(c,0,0,470,(.62,.78,1),.75*pu)
    c.scale(max(.03,sx),1);wrect(c,-205,-370,410,740,54)
    if not back:
        c.set_source_rgb(.04,.04,.055);c.fill();wrect(c,-188,-352,376,704,42);q=C.LinearGradient(0,-350,0,350);q.add_color_stop_rgb(0,.98,.80,.50);q.add_color_stop_rgb(1,.84,.50,.25);c.set_source(q);c.fill()
        for i,(m,w) in enumerate((('soup’s on',250),('home soon?',290),('I miss you',280))): c.set_source_rgb(.99,.95,.85);wrect(c,-168,-250+i*130,w+20,100,34);c.fill();txt(c,m,-168+(w+20)/2,-184+i*130,56,(.20,.10,.07),1,'Wise Ital')
    else:
        q=C.LinearGradient(-200,-370,200,370);q.add_color_stop_rgb(0,.17,.17,.21);q.add_color_stop_rgb(1,.055,.055,.075);c.set_source(q);c.fill_preserve();c.set_source_rgba(.74,.87,1,.45+.55*pu);c.set_line_width(9);c.stroke();c.set_source_rgb(.03,.03,.04);wrect(c,-170,-335,120,120,30);c.fill();c.set_source_rgb(.14,.17,.24);ell(c,-135,-300,20,20);c.fill();ell(c,-88,-252,20,20);c.fill()
    c.restore()
    if v>0:
        c.push_group();X,Y=760,800;glow(c,X,Y-20,360,AM,.55);ell(c,X+8,Y+16,212,150);c.set_source_rgba(0,0,0,.35);c.fill();ell(c,X,Y,208,146);c.set_source_rgb(.93,.85,.71);c.fill();ell(c,X,Y,142,98);c.set_source_rgb(.80,.70,.56);c.fill();r=random.Random(3)
        for i in range(13): ell(c,X-90+180*r.random(),Y-55+110*r.random(),5+6*r.random(),4+3*r.random());c.set_source_rgb(.50,.27,.12);c.fill()
        c.pop_group_to_source();c.paint_with_alpha(v)
        bubble(c,335,300,'you ALWAYS do this',ss(e+.25,e+.5,u),0,-1,58);bubble(c,770,465,'it’s a plate',ss(e+.95,e+1.2,u),1,1,58)
SC['facedown']=facedown
def pairs(c,u,t,p,at):
    pairs_(c,u,t,p,lambda i:(at(0)+(at(-1)-at(0))*.50 if i==1 else at(i)))
def pairs_(c,u,t,p,at):   # eight couples, the days passing over them. line 1: most of the ones who come apart are the ones with the coat on
    e=at(1);bg(c,540,600,(.12,.16,.27),.95)
    n=14;pr=u/max(.1,at(-1)+.3)
    for i in range(n): a=ss(i/n,i/n+.05,pr);X=540+(i-(n-1)/2)*62;c.set_source_rgba(.95,.68,.34,.16+.84*a);wrect(c,X-20,212,40,46,8);c.fill()
    split={0:.35,5:1.0,2:1.6}
    grn={0,3,5,6}
    for row in(0,1):
        c.set_source_rgb(.10,.065,.06);c.rectangle(0,650+row*430,W,10);c.fill()
    for i in range(8):
        x=165+(i%4)*250;b=650+(i//4)*430;s=ss(e+split[i],e+split[i]+1.3,u) if i in split else 0
        glow(c,x,b-140,190,AM,.75*(1-s));pool(c,x,b,125,.6*(1-s))
        L=1.15-.70*s;g=GRN if i in grn else (.36,.30,.28);dx=30+26*s;f=-1 if s>.5 else 1
        fig(c,x-dx,b,250,f,0,g,L,1);fig(c,x+dx,b+0,238 if i%2 else 262,-1 if s<.5 else 1,0,((.44,.19,.11),(.24,.27,.38),(.42,.30,.14))[i%3],L,-1,hair=((.20,.10,.06),(.08,.05,.05))[i%2])
SC['pairs']=pairs
def evening(c,u,t,p,at):   # a sofa, somebody reading. on the wall behind you, a door and somebody going. line 1: only the clock, and you listening, coat on
    e=at(1);v=ss(e-.5,e+.5,u);bg(c,330,520,(.24,.17,.15),.95);m=1-v
    if m>0:   # the old door, thrown on the wall like a memory
        c.push_group();X,Y0,b=545,250,760;glow(c,X,520,420,(.50,.66,1),.55);c.set_source_rgb(.55,.68,.92);c.rectangle(X-105,Y0,210,b-Y0);c.fill();g=ss(.3,3.6,u);c.save();c.rectangle(X-105,Y0,210,b-Y0);c.clip();h=430-190*g;x=X-20+30*g;bb=b+4-70*g;person(c,x,bb,h,1,.8*math.sin(u*5));c.set_source_rgb(.014,.016,.024);wrect(c,x+h*.15,bb-h*.27,h*.24,h*.19,6);c.fill();c.restore();c.pop_group_to_source();c.paint_with_alpha(m*ss(0,.5,u))
    if v>0:
        X,Y=790,360;c.set_source_rgba(.80,.55,.30,v);c.set_line_width(12);c.new_path();c.arc(X,Y,92,0,7);c.stroke();c.set_source_rgba(.95,.86,.70,v);c.new_path();c.arc(X,Y,86,0,7);c.fill();c.set_source_rgba(.12,.07,.05,v);c.set_line_cap(1)
        for a,l,w in((math.floor(t)*.105-1,66,5),(-2.4,42,9)): c.set_line_width(w);c.move_to(X,Y);c.line_to(X+math.cos(a)*l,Y+math.sin(a)*l);c.stroke()
        for i in range(3): k=(u-e)-.2-i*1.0;a=ss(0,.2,k)*(1-ss(.6,1.2,k));txt(c,'tick',(610,960,620)[i],(330,300,470)[i],62,(.80,.86,1),.95*a,'Wise Ital')
        for i in range(3): R=((u-e)*.45+i/3)%1;c.set_source_rgba(.6,.76,1,.55*v*(1-R));c.set_line_width(4);c.new_path();c.arc(760,690,120+190*R,-2.7,-.45);c.stroke()
    # floor lamp by the reader
    c.set_source_rgb(.03,.025,.03);c.rectangle(94,330,10,800);c.fill();glow(c,100,330,560,AM,.75);c.new_path();c.move_to(52,230);c.line_to(148,230);c.line_to(190,345);c.line_to(10,345);c.close_path();c.set_source_rgb(1,.80,.48);c.fill()
    c.set_source_rgb(.30,.13,.10);wrect(c,80,700,920,420,70);c.fill()
    face(c,330,650,138,.5,1.5,look=1,hair=1,col=RST)
    face(c,760,646,138,0,1.0,look=1,hair=3,col=GRN)
    c.set_source_rgb(.05,.17,.135);c.new_path();c.move_to(760-52,735);c.line_to(760,800);c.line_to(760-86,860);c.close_path();c.move_to(760+52,735);c.line_to(760,800);c.line_to(760+86,860);c.close_path();c.fill();c.set_line_width(4);c.move_to(760,800);c.line_to(760,1000);c.stroke()
    for i in(0,1): c.set_source_rgb(.92,.68,.36);c.new_path();c.arc(782,850+i*70,8,0,7);c.fill()
    # the open book
    c.new_path();c.move_to(330,905);c.curve_to(290,870,220,872,190,892);c.line_to(178,1000);c.curve_to(220,980,290,984,330,1015);c.curve_to(370,984,440,980,482,1000);c.line_to(470,892);c.curve_to(440,872,370,870,330,905);c.close_path();c.set_source_rgb(.62,.20,.12);c.fill();c.set_source_rgb(.98,.90,.72);c.set_line_width(10);c.move_to(190,886);c.curve_to(220,864,290,862,330,897);c.curve_to(370,862,440,864,470,886);c.stroke();c.set_source_rgba(.2,.05,.04,.7);c.set_line_width(5);c.move_to(330,905);c.line_to(330,1012);c.stroke()
    q=C.LinearGradient(0,1010,0,1150);q.add_color_stop_rgb(0,.42,.19,.13);q.add_color_stop_rgb(1,.12,.055,.05);c.set_source(q);wrect(c,60,1015,960,170,46);c.fill();c.set_source_rgb(.46,.21,.14);wrect(c,30,860,110,330,50);c.fill();wrect(c,940,860,110,330,50);c.fill()
SC['evening']=evening
def staying(c,u,t,p,at):   # the same table. this time you are in the chair. you say it, they answer, and the coat comes off
    e=at(1);k=ss(at(-1)+.2,at(-1)+.85,u);bg(c,540,540,(.34,.21,.14),1);hang(c,540,235,190,1);glow(c,540,700,600,AM,.25+.2*k)
    c.set_source_rgb(.24,.13,.085);wrect(c,652,560,300,470,30);c.fill();c.set_source_rgb(.15,.08,.06)
    for i in range(3): c.rectangle(700+i*78,690,36,330);c.fill()
    if k>0:   # the coat, on the chair back
        c.push_group();c.new_path();c.move_to(640,625);c.curve_to(690,585,910,585,962,625);c.line_to(990,1000);c.line_to(612,1000);c.close_path();c.set_source_rgb(*[v*1.05 for v in GRN]);c.fill();c.set_source_rgb(.05,.17,.135);c.set_line_width(5);c.move_to(690,625);c.line_to(676,1000);c.move_to(912,625);c.line_to(926,1000);c.stroke();c.pop_group_to_source();c.paint_with_alpha(k)
    face(c,278,600,160,.12,1.5,look=1,hair=1,col=RST)
    y=590+14*(1-ss(0,.8,u));face(c,802,y,160,.25*(1-k),1.4,look=-1,hair=3,col=(.40,.31,.20))
    if k<1:
        c.push_group();face(c,802,y,160,.25*(1-k),1.4,look=-1,hair=3,col=GRN);c.set_source_rgb(.05,.17,.135)
        for z in(-1,1): c.new_path();c.move_to(802+z*56,y+104);c.line_to(802,y+185);c.line_to(802+z*100,y+245);c.close_path();c.fill()
        c.pop_group_to_source();c.paint_with_alpha(1-k)
    tabletop(c,930);pool(c,540,980,480,.5)
    for x in(278,802): bowl(c,x,962,86);steam(c,x,945,t,1.3)
    bubble(c,655,338,'I get scared when it’s good',ss(e+.05,e+.4,u),1,1,60);bubble(c,205,452,'me too',ss(at(-1)-.05,at(-1)+.2,u),1,1,54)
SC['staying']=staying
