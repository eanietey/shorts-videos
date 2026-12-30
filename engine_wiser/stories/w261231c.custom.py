def face(c,x,y,s,nod=0,lit=.8,col=(.030,.026,.034),look=0,cold=0,hair=None):   # head and shoulders from the front, features lost in the warm half light; nod 0..1 tips it down
    d=nod*s*.17;hair=int(x*7+s)%4 if hair is None else hair;K=(.40,.55,.90) if cold else (1,.70,.38)
    def body(): c.new_path();c.move_to(x-s*1.02,y+s*4);c.line_to(x-s*.98,y+s*1.5);c.curve_to(x-s*.92,y+s*.84,x-s*.42,y+s*.78,x-s*.17,y+s*.60);c.line_to(x-s*.16,y+s*.2);c.line_to(x+s*.16,y+s*.2);c.line_to(x+s*.17,y+s*.60);c.curve_to(x+s*.42,y+s*.78,x+s*.92,y+s*.84,x+s*.98,y+s*1.5);c.line_to(x+s*1.02,y+s*4);c.close_path()
    def el(X,Y,a,b): c.save();c.translate(X,Y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
    def lite(f,w,a):   # lamp light along the upper edge
        c.save();f();c.clip();f();q=C.LinearGradient(0,y-s*.6,0,y+s*1.5);q.add_color_stop_rgba(0,*K,a);q.add_color_stop_rgba(1,*K,0);c.set_source(q);c.set_line_width(w);c.stroke();c.restore()
    body();c.set_source_rgb(*col);c.fill();lite(body,s*.05,.55*lit)
    H=tuple(v*.8 for v in col);X=x+look*s*.05;Y=y+d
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
def glass(c,x,y,k):
    c.set_source_rgba(1,.84,.60,.34*(.3+.7*k));c.new_path();c.move_to(x-20,y-74);c.line_to(x+20,y-74);c.line_to(x+15,y);c.line_to(x-15,y);c.close_path();c.fill();c.set_source_rgba(.72,.20,.12,.85*(.35+.65*k));c.new_path();c.move_to(x-18,y-44);c.line_to(x+18,y-44);c.line_to(x+15,y);c.line_to(x-15,y);c.close_path();c.fill()
def chback(c,x,y,w,h,kind,k):   # the back of an empty chair, seen over the table
    c.set_source_rgb(.09+.33*k,.06+.17*k,.05+.08*k);c.set_line_width(15);c.set_line_cap(1);c.set_line_join(1)
    if kind==0: wrect(c,x-w/2,y,w,h,20);c.stroke();[(c.move_to(x+d*w/4,y),c.line_to(x+d*w/4,y+h),c.stroke()) for d in(-1,0,1)]
    if kind==1: c.move_to(x-w/2,y+h);c.line_to(x-w/2,y);c.stroke();c.move_to(x+w/2,y+h);c.line_to(x+w/2,y);c.stroke();[(c.move_to(x-w/2,y+34+i*62),c.line_to(x+w/2,y+34+i*62),c.stroke()) for i in range(3)]
    if kind==2: c.new_path();c.move_to(x-w/2,y+h);c.curve_to(x-w/2,y-40,x+w/2,y-40,x+w/2,y+h);c.fill()
SEATS=[(128,650,96,3),(330,602,104,1),(540,618,106,3),(750,598,102,0),(952,652,96,2)]
def gone(c,u,t,p,at):   # five friends round one table. one after the other their place goes empty; the lamp stays on
    O=[3,0,4,1,2];st=[.75,1.35,2.05,2.9,3.9];k=1-.50*ss(1.0,5.2,u)
    bg(c,540,560,(.34*k+.06,.22*k+.06,.15),.9);hang(c,540,330,190,.45+.55*k)
    for i,(x,y,s,h) in enumerate(SEATS):
        z=st[O.index(i)];a=1-ss(z,z+.42,u);chback(c,x,y+30,150,300,i%2,.45+.4*k)
        if a>0:
            c.push_group();face(c,x,y+4*math.sin(t*1.6+i*2)-9*abs(math.sin(t*5+i*1.7))*(i in(1,2)),s,0,1.15,look=(1,1,0,-1,-1)[i],hair=h,col=((.085,.050,.045),(.115,.045,.035),(.050,.055,.080),(.095,.070,.045),(.070,.040,.060))[i]);c.pop_group_to_source();c.paint_with_alpha(a)
    b=930;q=C.LinearGradient(0,b,0,b+190);q.add_color_stop_rgb(0,.50*(.3+.7*k),.28*(.3+.7*k),.15*(.3+.7*k));q.add_color_stop_rgb(1,.06,.04,.04);c.set_source(q);c.new_path();c.move_to(40,b);c.line_to(1040,b);c.line_to(1140,b+190);c.line_to(-60,b+190);c.close_path();c.fill()
    pool(c,540,b+60,460,.42*k)
    for i,(x,y,s,h) in enumerate(SEATS): X=540+(x-540)*1.02;plate(c,X,b+66,74,k,0);glass(c,X+(86 if i<4 else -92),b+50,k)
    c.set_source_rgb(.05,.034,.034);c.rectangle(-60,b+190,1200,60);c.fill()
SC['gone']=gone
def crowd(c,u,t,p,at):   # the same table from above: too many people, chairs that do not match, somebody on a crate
    bg(c,540,640,(.20,.13,.10),.8);X,Y,R=540,650,235
    c.save();c.translate(X,Y)
    c.set_source_rgba(1,.8,.5,.05);c.set_line_width(3)
    for i in range(-9,10): c.move_to(-620,i*78);c.line_to(620,i*78)
    c.stroke();glow(c,0,0,760,AM,.95)
    n=6;e=at(0)+2.6
    for i in range(n):
        a=-1.2+i*2*math.pi/n+.05*math.sin(i*2.3);v=ss(i*.16-.5,i*.16+.1,u);r=325+300*(1-v);c.save();c.rotate(a);c.translate(r+5*math.sin(t*1.7+i),0);c.rotate(1.571)
        # seat
        col=[(.42,.22,.12),(.20,.25,.32),(.46,.36,.24),(.34,.15,.12),(.55,.38,.18),(.22,.28,.22),(.36,.24,.17)][i]
        c.set_source_rgb(*col)
        if i==4: c.rectangle(-62,-52,124,112);c.fill();c.set_source_rgba(.1,.05,.03,.8);c.set_line_width(7);[(c.move_to(-62,z),c.line_to(62,z),c.stroke()) for z in(-24,4,32)]   # a crate
        elif i%2: c.new_path();c.arc(0,0,66,0,7);c.fill()
        else: wrect(c,-62,-54,124,112,18);c.fill();wrect(c,-66,-72,132,22,10);c.set_source_rgb(*(z*.7 for z in col));c.fill()
        # person from above: shoulders, arms, head
        jg=6*math.sin(t*11+i)*ss(e,e+.4,u)*(1 if i==2 else .15)
        c.translate(jg,0);S=[(.13,.10,.12),(.30,.13,.09),(.12,.15,.21),(.24,.18,.13),(.10,.09,.12),(.19,.10,.12),(.13,.16,.15)][i]
        c.set_line_cap(1);c.set_line_width(27);c.set_source_rgb(*(z*1.15 for z in S));rx=92+16*abs(math.sin(t*1.3+i));c.move_to(-60,-4);c.line_to(-52,rx*.75);c.stroke();c.move_to(60,-4);c.line_to(38,rx);c.stroke()
        c.set_source_rgb(.72,.46,.29);c.arc(-52,rx*.75+8,14,0,7);c.fill();c.arc(38,rx+8,14,0,7);c.fill()
        c.save();c.scale(1,.46);c.new_path();c.arc(0,0,84,0,7);c.restore();c.set_source_rgb(*S);c.fill_preserve();c.set_source_rgba(1,.72,.40,.45);c.set_line_width(4);c.stroke()
        c.save();c.translate(0,-12);c.scale(1,1.12);c.new_path();c.arc(0,0,41,0,7);c.restore();c.set_source_rgb(*[(.09,.06,.05),(.32,.17,.08),(.05,.05,.07),(.45,.30,.15),(.12,.08,.06),(.22,.11,.06),(.38,.36,.35)][i]);c.fill_preserve();c.set_source_rgba(1,.76,.45,.5);c.set_line_width(4);c.stroke();c.restore()
    q=C.RadialGradient(0,-20,0,0,0,R);q.add_color_stop_rgb(0,.80,.52,.28);q.add_color_stop_rgb(1,.44,.24,.13);c.set_source(q);c.arc(0,0,R,0,7);c.fill()
    for i in range(n):
        a=-1.2+i*2*math.pi/n;x,y=math.cos(a)*158,math.sin(a)*158;c.set_source_rgb(.95,.88,.76);c.arc(x,y,44,0,7);c.fill();c.set_source_rgb(.80,.70,.57);c.arc(x,y,31,0,7);c.fill();c.set_source_rgb(.55,.24,.10);c.arc(x+5,y-3,17,0,7);c.fill()
        x,y=math.cos(a+.42)*188,math.sin(a+.42)*188;c.set_source_rgb(.62,.16,.10);c.arc(x,y,14,0,7);c.fill();c.set_source_rgba(1,.9,.7,.7);c.set_line_width(4);c.arc(x,y,16,0,7);c.stroke()
    c.set_source_rgb(.16,.10,.09);c.arc(0,0,66,0,7);c.fill();c.set_source_rgb(.80,.40,.14);c.arc(0,0,54,0,7);c.fill();r=random.Random(3)
    for i in range(12): c.set_source_rgb(.96,.70,.30);c.arc((r.random()-.5)*70,(r.random()-.5)*70,6,0,7);c.fill()
    c.restore()
    if u>e:
        for i in range(4): ph=((u-e)*.45+i/4)%1;txt(c,'ha',(845,905,810,880)[i],620-ph*230,(58,48,54,44)[i],(1,.84,.56),math.sin(ph*math.pi)*.95,'Wise Ital')
SC['crowd']=crowd
def frames(c,u,t,p,at):   # a wall of pictures. the biggest frame has nothing in it
    c.set_source_rgb(.050,.044,.052);c.paint();e=at(1);v=ss(.2,1.2,u);k=1-.45*ss(.8,2.2,u);glow(c,540,600,900,AM,.34)
    def fr(x,y,w,h,kind,l):
        c.set_source_rgba(0,0,0,.4);c.rectangle(x-w/2+12,y-h/2+16,w,h);c.fill();c.set_source_rgb(.38*l,.23*l,.12*l);c.rectangle(x-w/2,y-h/2,w,h);c.fill();c.save();c.rectangle(x-w/2+20,y-h/2+20,w-40,h-40);c.clip();c.set_source_rgb(.74*l,.52*l,.30*l);c.paint();q=(.17*l,.09*l,.06*l)
        if kind=='cake': c.set_source_rgb(*q);c.rectangle(x-55,y+10,110,60);c.fill();c.rectangle(x-3,y-26,7,36);c.fill();glow(c,x,y-34,50,(1,.95,.7),1);c.set_source_rgb(1,.96,.8);c.arc(x,y-34,7,0,7);c.fill()
        if kind=='sea': c.set_source_rgb(.98*l,.86*l,.62*l);c.arc(x+30,y-26,26,0,7);c.fill();c.set_source_rgb(.30*l,.24*l,.24*l);c.rectangle(x-w,y+22,2*w,h);c.fill()
        if kind=='dog': c.set_source_rgb(*q);c.new_path();c.arc(x,y+6,34,0,7);c.fill();c.new_path();c.move_to(x-36,y-34);c.line_to(x-8,y-22);c.line_to(x-34,y+10);c.fill();c.new_path();c.move_to(x+36,y-34);c.line_to(x+8,y-22);c.line_to(x+34,y+10);c.fill();bust(c,x,y+90,0)
        if kind=='two':
            c.set_source_rgb(*q)
            for d in(-34,34): c.new_path();c.arc(x+d,y-14,27,0,7);c.fill();c.save();c.translate(x+d,y+88);c.scale(1,1.35);c.new_path();c.arc(0,0,50,0,7);c.restore();c.fill()
        if kind=='baby': c.set_source_rgb(*q);c.new_path();c.arc(x,y-6,36,0,7);c.fill();c.save();c.translate(x,y+78);c.scale(1.2,1);c.new_path();c.arc(0,0,46,0,7);c.restore();c.fill()
        c.restore()
    fr(170,370,210,250,'cake',k);fr(175,690,220,200,'sea',k);fr(170,970,200,230,'baby',k);fr(910,370,210,240,'two',k);fr(912,680,200,230,'dog',k);fr(908,975,220,200,'sea',k)
    x,y,w,h=540,650,460,620;c.set_source_rgba(0,0,0,.5);c.rectangle(x-w/2+16,y-h/2+22,w,h);c.fill();glow(c,x,y,460,AM,.5*v);q=C.LinearGradient(x-w/2,0,x+w/2,0);q.add_color_stop_rgb(0,1,.72,.38);q.add_color_stop_rgb(.5,.70,.44,.20);q.add_color_stop_rgb(1,.90,.60,.28);c.set_source(q);c.rectangle(x-w/2,y-h/2,w,h);c.fill()
    c.set_source_rgb(.075,.066,.076);c.rectangle(x-w/2+34,y-h/2+34,w-68,h-68);c.fill();c.save();c.rectangle(x-w/2+34,y-h/2+34,w-68,h-68);c.clip();glow(c,x-60,y-190,330,(.8,.75,.8),.16);c.set_source_rgba(1,1,1,.05);c.new_path();c.move_to(x-60,y-300);c.line_to(x+80,y-300);c.line_to(x-90,y+300);c.line_to(x-230,y+300);c.close_path();c.fill();c.restore()
    txt(c,'another Friday',x,y+16,58,(1,.86,.62),.9*ss(e+.5,e+1.3,u)*(1-ss(at(-1)+.05,at(-1)+.9,u)),'Wise Ital')
SC['frames']=frames
DOT=[(215,330,'moved for work'),(850,300,'new baby'),(150,690,'busy'),(905,650,'night shifts'),(300,985,'soon'),(800,990,'soon')]
def scatter(c,u,t,p,at):   # a dark land from above: one bright table, and its lights drive off in six directions
    c.set_source_rgb(.026,.032,.050);c.paint();glow(c,540,640,900,(.14,.20,.34),.8);r=random.Random(12)
    for i in range(46): x,y=r.random()*W,160+r.random()*980;c.set_source_rgba(.20,.27,.40,.22);c.save();c.translate(x,y);c.rotate(.35);c.rectangle(-50-60*r.random(),-34,90+90*r.random(),60);c.restore();c.fill()
    for i in range(60): c.set_source_rgba(.7,.8,1,.25+.25*r.random());c.arc(r.random()*W,160+r.random()*980,2.2,0,7);c.fill()
    X,Y=540,650;c.set_line_cap(1)
    for i,(x,y,l) in enumerate(DOT):
        z=ss(.1+i*.42,1.5+i*.42,u);mx,my=(X+x)/2+(60 if i%2 else -60),(Y+y)/2+40
        f=lambda s:((1-s)**2*X+2*s*(1-s)*mx+s*s*x,(1-s)**2*Y+2*s*(1-s)*my+s*s*y)
        c.new_path();c.move_to(X,Y)
        for k in range(1,25): c.line_to(*f(k/24))
        c.set_source_rgba(.36,.42,.55,.45);c.set_line_width(9);c.stroke()
        c.new_path();c.move_to(X,Y)
        for k in range(1,25): c.line_to(*f(z*k/24))
        c.set_source_rgba(*AM,.55);c.set_line_width(5);c.stroke();px,py=f(z);glow(c,px,py,95,AM,.85);c.set_source_rgb(1,.90,.66);c.arc(px,py,15,0,7);c.fill()
        txt(c,l,min(max(x,190),890),y+(-46 if i<2 else 78),50,CW,.95*ss(1.0+i*.42,1.6+i*.42,u),'Wise Ital')
    k=1-ss(.2,4.6,u);glow(c,X,Y,250,AM,.25+.7*k);c.set_source_rgb(.20+.75*k,.14+.55*k,.12+.28*k);c.arc(X,Y,44,0,7);c.fill();c.set_source_rgb(.10+.3*k,.07+.12*k,.07);c.set_line_width(6);c.arc(X,Y,44,0,7);c.stroke()
SC['scatter']=scatter
def seat(c,u,t,p,at):   # one chair keeps somebody's cardigan. on line 1 the light widens, and the other chairs are only empty
    e=at(1);v=ss(e-.2,e+1.6,u);bg(c,540,560,(.12+.14*v,.14+.06*v,.20-.05*v),.8);b=1075;floor(c,b,.35+.4*v);cone(c,540,240,70,540,b,250+260*v,.40);pool(c,540,b+20,330+230*v,.5)
    for x,s,f in((205,350,1),(880,350,-1),(372,300,1),(716,300,-1)):
        if v>0: k=v;chair(c,x,b+(26 if s==350 else -34),s,f,(.02+.50*k,.02+.28*k,.03+.12*k))
    hang(c,540,250,120,.75+.25*v)
    # their chair, from the front
    S=(.40,.23,.13);c.set_source_rgb(*S);c.set_line_cap(1);c.set_line_width(24)
    for d in(-1,1): c.move_to(540+d*112,b+44);c.line_to(540+d*104,560);c.stroke()
    c.set_line_width(20);c.move_to(436,610);c.line_to(644,610);c.stroke();c.set_source_rgb(.52,.31,.17);wrect(c,412,838,256,40,14);c.fill()
    q=C.LinearGradient(0,560,0,900);q.add_color_stop_rgb(0,.86,.56,.32);q.add_color_stop_rgb(1,.40,.19,.12);c.set_source(q)   # the cardigan over its back
    c.new_path();c.move_to(424,592);c.curve_to(470,556,610,556,656,592);c.curve_to(692,640,700,740,696,850);c.line_to(650,856);c.curve_to(646,790,650,740,640,700);c.line_to(636,800);c.line_to(444,800);c.line_to(440,700);c.curve_to(430,740,434,790,430,856);c.line_to(384,850);c.curve_to(380,740,388,640,424,592);c.close_path();c.fill()
    c.set_source_rgba(.25,.10,.06,.7);c.set_line_width(5);c.move_to(540,566);c.line_to(540,800);c.stroke()
    for y in(640,690,740): c.set_source_rgb(.98,.82,.55);c.arc(556,y,7,0,7);c.fill()
    c.set_source_rgba(.25,.10,.06,.28);c.set_line_width(3)
    for i in range(9): c.move_to(450+i*22,600);c.line_to(450+i*22,796)
    c.stroke()
SC['seat']=seat
def tonight(c,u,t,p,at):   # the last night of the year: six windows in six towns. one line goes out, and they light up
    c.set_source_rgb(.018,.022,.040);c.paint();glow(c,540,330,900,(.18,.25,.44),.8);r=random.Random(3);e=at(1)
    for j,(x,y,q) in enumerate(((190,215,0),(880,240,.5),(540,190,.25))):
        ph=(t*.38+q)%1;a=(1-ph)*ss(0,.08,ph)
        for i in range(16): an=i*math.pi/8;R=30+120*ss(0,.6,ph);c.set_source_rgba(1,.78,.45,.75*a);c.set_line_width(4);c.set_line_cap(1);c.move_to(x+math.cos(an)*R*.72,y+math.sin(an)*R*.72+30*ph);c.line_to(x+math.cos(an)*R,y+math.sin(an)*R+34*ph);c.stroke()
    for i in range(6):
        x=60+(i%3)*330;y=330+(i//3)*400;w,h=300,350;c.set_source_rgb(*((.055,.060,.085) if i%2 else (.070,.062,.080)));c.rectangle(x,y,w,h);c.fill()
        me=i==4;v=1 if me else ss(e+.9+[0,2,1,3,0,4][i]*.42,e+1.35+[0,2,1,3,0,4][i]*.42,u)
        X,Y=x+34,y+34;ww,hh=w-68,h-68;c.save();c.rectangle(X,Y,ww,hh);c.clip();c.set_source_rgb(.09+.42*v,.12+.20*v,.20-.06*v);c.paint();glow(c,X+ww/2,Y+hh*.4,230,AM,.75*v);glow(c,X+ww/2,Y+hh-10,170,BL,.65*(1-v)+.1)
        face(c,X+ww/2,Y+118,82,.9*(1-.7*v),.9,cold=v<.5,hair=(0,3,2,3,1,0)[i],col=(.045,.036,.042))
        c.restore();px,py=X+ww/2,Y+hh-46;glow(c,px,py,80,(1,.86,.6) if v>.5 else BL,.7);wrect(c,px-25,py-40,50,80,9);c.set_source_rgb(.03,.03,.045);c.fill_preserve();c.set_source_rgba(*((1,.84,.56) if v>.5 else (.6,.72,1)),.9);c.set_line_width(4);c.stroke()
        c.set_source_rgb(.02,.022,.034);c.set_line_width(14);c.rectangle(X,Y,ww,hh);c.stroke()
    bubble(c,540,712,'same table, in January?',ss(e+.15,e+.55,u),1,-1,62)
SC['tonight']=tonight
