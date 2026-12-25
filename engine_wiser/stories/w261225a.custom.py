def frost(c,u,t,p,at):   # before dawn: someone brushes the snow off a car while the house sleeps
    q=C.LinearGradient(0,0,0,1120);q.add_color_stop_rgb(0,.045,.07,.13);q.add_color_stop_rgb(.7,.12,.17,.27);q.add_color_stop_rgb(1,.22,.20,.24);c.set_source(q);c.paint()
    # house
    c.set_source_rgb(.028,.034,.055);c.new_path();c.move_to(90,1010);c.line_to(90,500);c.line_to(50,500);c.line_to(330,270);c.line_to(610,500);c.line_to(570,500);c.line_to(570,1010);c.close_path();c.fill()
    c.set_source_rgb(.72,.78,.90);c.set_line_width(20);c.set_line_join(1);c.set_line_cap(1);c.move_to(48,494);c.line_to(330,262);c.line_to(612,494);c.stroke()
    c.set_source_rgb(.09,.13,.22);c.rectangle(262,440,136,130);c.fill();c.set_source_rgb(.028,.034,.055);c.rectangle(326,440,8,130);c.fill()
    # street lamp
    c.set_source_rgb(.02,.024,.036);c.rectangle(884,330,14,720);c.fill();c.rectangle(770,326,128,12);c.fill()
    cone(c,776,346,30,700,1090,430,.46);glow(c,776,350,330,(1,.82,.55),.95);glow(c,740,800,620,AM,.5)
    # ground snow
    q=C.LinearGradient(0,1010,0,1500);q.add_color_stop_rgb(0,.50,.44,.42);q.add_color_stop_rgb(.35,.17,.18,.25);q.add_color_stop_rgb(1,.02,.022,.032);c.set_source(q);c.rectangle(0,1010,W,H-1010);c.fill();pool(c,690,1060,520,.6)
    # car
    def body():
        c.new_path();c.move_to(292,1020);c.line_to(292,925);c.curve_to(300,880,400,872,476,866);c.curve_to(520,810,560,752,610,740);c.line_to(800,738);c.curve_to(860,745,890,820,916,862);c.curve_to(990,868,1012,890,1012,940);c.line_to(1012,1020);c.close_path()
    body();q=C.LinearGradient(0,740,0,1020);q.add_color_stop_rgb(0,.16,.12,.11);q.add_color_stop_rgb(1,.03,.032,.045);c.set_source(q);c.fill()
    c.new_path();c.move_to(520,866);c.line_to(612,768);c.line_to(792,766);c.line_to(872,862);c.close_path();q=C.LinearGradient(520,0,880,0);q.add_color_stop_rgb(0,.95,.70,.40);q.add_color_stop_rgb(1,.40,.30,.24);c.set_source(q);c.fill()
    c.set_source_rgb(.06,.05,.055);c.rectangle(694,764,14,102);c.fill()
    for x in(430,880): c.set_source_rgb(.014,.015,.022);c.arc(x,1018,62,0,7);c.fill();c.set_source_rgb(.20,.17,.16);c.arc(x,1018,26,0,7);c.fill()
    v=ss(-.6,7.2,u);px=330+430*v;wip=22*math.sin(t*4.6);sx=px+126+wip
    # snow still on the car, right of the brush
    c.save();c.rectangle(sx,600,W,500);c.clip();c.new_path();c.move_to(286,918);c.curve_to(290,850,400,838,470,832);c.curve_to(520,770,550,704,610,696);c.curve_to(700,680,760,684,806,696);c.curve_to(872,710,905,790,926,828);c.curve_to(1000,834,1024,860,1020,926);c.curve_to(960,900,930,905,900,900);c.curve_to(870,925,840,870,800,890);c.curve_to(740,850,700,905,650,880);c.curve_to(600,870,560,915,500,892);c.curve_to(420,900,340,900,286,918);c.close_path()
    q=C.LinearGradient(0,690,0,920);q.add_color_stop_rgb(0,1,.92,.80);q.add_color_stop_rgb(1,.56,.56,.66);c.set_source(q);c.fill();c.restore()
    r=random.Random(int(t*4.6/6.283*2+99))   # flying powder
    ph=(t*4.6/3.1416)%1
    for i in range(26): a=r.random();c.set_source_rgba(1,.93,.82,.8*(1-ph));c.arc(sx+20+a*130*ph+r.random()*24,800-r.random()*110+130*ph*ph,2+3.5*r.random(),0,7);c.fill()
    person(c,px,1135,470,1,.35*math.sin(t*1.5),.95)
    c.set_line_cap(1);c.set_source_rgb(*INK);c.set_line_width(30);c.move_to(px+22,800);c.line_to(px+78+wip*.7,806);c.stroke();c.set_line_width(9);c.set_source_rgb(.55,.36,.2);c.move_to(px+70+wip*.7,812);c.line_to(sx+4,782);c.stroke();c.set_line_width(20);c.move_to(sx+2,752);c.line_to(sx+10,812);c.stroke()
    r=random.Random(6)
    for i in range(90): x=(r.random()*W+30*math.sin(t*.7+i)+t*14)%W;y=(r.random()*1300+t*(50+50*r.random()))%1300;c.set_source_rgba(1,.97,.92,.25+.45*r.random());c.arc(x,y,1.5+2.6*r.random(),0,7);c.fill()
SC['frost']=frost
def pie(c,x,y,s):
    c.new_path();c.move_to(x-s,y);c.line_to(x+s*.75,y-s*.34);c.line_to(x+s*.98,y+s*.06);c.close_path();c.set_source_rgb(.98,.76,.44);c.fill()
    c.new_path();c.move_to(x-s,y);c.line_to(x+s*.98,y+s*.06);c.line_to(x+s*.98,y+s*.52);c.line_to(x-s,y+s*.36);c.close_path();c.set_source_rgb(.60,.24,.13);c.fill()
    c.set_source_rgb(.88,.60,.32);c.rectangle(x-s,y+s*.30,0,0);c.new_path();c.move_to(x-s,y+s*.28);c.line_to(x+s*.98,y+s*.42);c.line_to(x+s*.98,y+s*.56);c.line_to(x-s,y+s*.40);c.close_path();c.fill()
    c.new_path();c.arc(x+s*.88,y-s*.10,s*.2,0,7);c.set_source_rgb(.93,.66,.35);c.fill()
def slice_(c,u,t,p,at):   # the last piece slides across the table to the other person
    bg(c,540,600,(.10,.13,.22),.9);b=930;v=ss(.35,2.3,u);glow(c,540,700,800,AM,.5)
    c.set_source_rgb(.03,.032,.045);c.set_line_width(5);c.move_to(540,0);c.line_to(540,250);c.stroke();cone(c,540,306,58,540,b,390,.45);glow(c,540,306,200,(1,.82,.55),.85);c.new_path();c.move_to(502,250);c.line_to(578,250);c.line_to(622,308);c.line_to(458,308);c.close_path();c.set_source_rgb(.045,.04,.048);c.fill()
    for x,f in((205,1),(875,-1)): head(c,x,480+3*math.sin(t*1.2+f),270,f);c.set_source_rgb(*INK);c.fill();rim(c,x,480+3*math.sin(t*1.2+f),270,f,1)
    q=C.LinearGradient(0,b,0,1220);q.add_color_stop_rgb(0,.56,.35,.19);q.add_color_stop_rgb(.25,.22,.13,.085);q.add_color_stop_rgb(1,.02,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    x=390+290*v;y=990
    c.save();c.translate(x,y+20);c.scale(1,.24);c.arc(0,0,158,0,7);c.restore();c.set_source_rgba(0,0,0,.4);c.fill()
    for r_,cl in((150,(.93,.80,.60)),(108,(.80,.65,.46))): c.save();c.translate(x,y);c.scale(1,.24);c.arc(0,0,r_,0,7);c.restore();c.set_source_rgb(*cl);c.fill()
    pie(c,x-4,y-38,84)
    h=ss(2.4,3.4,u);hx=x-150-150*h   # the hand that pushes it
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_width(46);c.move_to(-80,1100);c.line_to(hx-30,1004);c.stroke();c.set_source_rgba(*AM,.5);c.set_line_width(3);c.move_to(-80,1075);c.line_to(hx-32,980);c.stroke();c.set_source_rgb(*INK);c.set_line_width(30);c.move_to(hx-30,1000);c.line_to(hx+14,994);c.stroke()
SC['slice']=slice_
def sink(c,u,t,p,at):   # someone washing up, seen from behind, a dark window in front of them
    bg(c,540,560,(.12,.13,.19),.9);glow(c,540,560,820,AM,.55)
    c.set_source_rgb(.06,.09,.16);c.rectangle(270,300,540,400);c.fill();glow(c,540,470,330,(.25,.36,.58),.55)
    r=random.Random(4);c.save();c.rectangle(270,300,540,400);c.clip()
    for i in range(50): c.set_source_rgba(.85,.90,1,.5);c.arc(270+(r.random()*540+t*10)%540,300+(r.random()*400+t*(26+24*r.random()))%400,2.4,0,7);c.fill()
    c.restore();c.set_source_rgb(.30,.20,.13);c.set_line_width(18);c.rectangle(270,300,540,400);c.move_to(540,300);c.line_to(540,700);c.stroke()
    c.set_source_rgb(.03,.032,.045);c.set_line_width(5);c.move_to(540,0);c.line_to(540,190);c.stroke();cone(c,540,246,58,540,1120,420,.42);glow(c,540,246,230,(1,.84,.58),1);c.new_path();c.move_to(500,190);c.line_to(580,190);c.line_to(626,248);c.line_to(454,248);c.close_path();c.set_source_rgb(.05,.043,.05);c.fill()
    b=860;q=C.LinearGradient(0,b,0,1240);q.add_color_stop_rgb(0,.34,.22,.13);q.add_color_stop_rgb(1,.03,.028,.034);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgb(.80,.55,.30);c.rectangle(0,b-14,W,18);c.fill()
    for i in range(5): c.set_source_rgb(*((.92,.76,.54) if i%2 else (.70,.53,.35)));wrect(c,110+i%2*4,b-36-i*21,190,18,8);c.fill()
    n=1+int(u>2.4)+int(u>4.6)
    for i in range(3):
        a=1 if i==0 else ss((0,1.9,4.2)[i],(0,2.4,4.7)[i],u)
        if a>0: x=815+i*84;c.set_source_rgba(.93,.74,.48,a);wrect(c,x-28,b-74,56,60,10);c.fill();c.set_line_width(7);c.set_source_rgba(.80,.60,.36,a);c.arc(x+30,b-46,12,0,7);c.stroke()
    for j in (0,1,4,5):
        c.new_path()
        for i in range(24): z=i/23;(c.line_to if i else c.move_to)(375+j*66+16*math.sin(z*6+t*1.4+j)*z,830-z*230)
        c.set_source_rgba(1,.9,.72,.16);c.set_line_width(12);c.stroke()
    k=6*math.sin(t*3.6)
    c.set_source_rgb(*INK);c.new_path();c.move_to(425,1240);c.curve_to(410,1000,405,800,440,700);c.curve_to(470,652,515,655,520,630);c.line_to(560,630);c.curve_to(565,655,610,652,640,700);c.curve_to(675,800,670,1000,655,1240);c.close_path();c.fill()
    c.save();c.translate(540,566+k*.2);c.scale(62,78);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*INK);c.fill()
    c.set_line_cap(1);c.set_line_join(1);c.set_line_width(52)
    for e in(-1,1): c.set_source_rgb(*INK);c.move_to(540+e*84,722);c.line_to(540+e*(152+k*e*.6),842);c.line_to(540+e*(96+k*.5),884);c.stroke()
    c.set_line_width(5)
    for e in(-1,1): q=C.LinearGradient(0,640,0,860);q.add_color_stop_rgba(0,*AM,.95);q.add_color_stop_rgba(1,*AM,.1);c.set_source(q);c.move_to(540+e*30,652);c.curve_to(540+e*60,664,540+e*100,684,540+e*122,740);c.line_to(540+e*(176+k*e*.6),836);c.stroke()
    c.set_source_rgba(*AM,.9);c.save();c.translate(540,566+k*.2);c.scale(62,78);c.arc(0,0,1,3.5,5.93);c.restore();c.stroke()
SC['sink']=sink
def longtable(c,u,t,p,at):   # a full table; one person still carries dishes, one chair is empty. line 1: the chair is pulled out and lights up
    bg(c,540,600,(.10,.12,.20),.9);glow(c,470,720,860,AM,.62);b=900;X=655;v=ss(at(1)-.1,at(1)+1.2,u);w=ss(.2,3.4,u)
    for i,(x,f,s) in enumerate(((125,1,190),(322,-1,180),(478,1,186))):
        y=610+4*math.sin(t*1.4+i*1.7);head(c,x,y,s,f);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s,f,.95)
    # the empty chair (front view, back rest)
    dx=-14*v;c.set_line_cap(1);cl=tuple(a+(e-a)*v for a,e in zip((.10,.08,.08),(.92,.62,.32)))
    if v>0: cone(c,X+dx,150,30,X+dx,b+120,170,.42*v);glow(c,X+dx,800,300,AM,.55*v)
    c.set_source_rgb(*cl);c.set_line_width(17);c.move_to(X-60+dx,650);c.line_to(X-60+dx,b+30);c.move_to(X+60+dx,650);c.line_to(X+60+dx,b+30);c.stroke();c.set_line_width(26);c.move_to(X-60+dx,662);c.line_to(X+60+dx,662);c.move_to(X-60+dx,742);c.line_to(X+60+dx,742);c.stroke()
    q=C.LinearGradient(0,b,0,1240);q.add_color_stop_rgb(0,.66,.43,.24);q.add_color_stop_rgb(.10,.30,.18,.11);q.add_color_stop_rgb(1,.02,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    for x in(215,560): candle(c,x,b+34,120,34,t+x);glow(c,x,b-110,170,(1,.82,.55),.4)
    for x in(110,300,440,X+dx):
        for r_,cl in((62,(.93,.80,.60)),(40,(.78,.62,.43))): c.save();c.translate(x,b+58);c.scale(1,.22);c.arc(0,0,r_,0,7);c.restore();c.set_source_rgb(*cl);c.fill()
    # the one still standing walks in along the front with a dish
    x=1090-150*w;person(c,x,1235,600,-1,.55*math.sin(t*3.6)*(1-w),-.95)
    c.set_source_rgb(*INK);c.set_line_width(36);c.move_to(x-18,820);c.line_to(x-62,880);c.line_to(x-120,872);c.stroke()
    c.new_path();c.move_to(x-232,838);c.line_to(x-84,838);c.curve_to(x-92,884,x-128,894,x-158,894);c.curve_to(x-188,894,x-224,884,x-232,838);c.close_path();c.set_source_rgb(.95,.74,.46);c.fill()
    for j in(-26,0,26):
        c.new_path()
        for i in range(20): z=i/19;(c.line_to if i else c.move_to)(x-158+j+10*math.sin(z*6+t*1.7+j)*z,826-z*96)
        c.set_source_rgba(1,.9,.72,.28);c.set_line_width(6);c.stroke()
SC['longtable']=longtable
