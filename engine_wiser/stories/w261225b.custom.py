def box(c,x,b,w,h,lid=0,cold=0,a=1):   # wrapped gift standing on b; lid 0..1 lifts, cold 0..1 greys it
    z=lambda A,B:tuple(i+(j-i)*cold for i,j in zip(A,B))
    g=C.LinearGradient(x-w/2,0,x+w/2,0);A=z((.58,.27,.15),(.10,.12,.17));B=z((.30,.13,.09),(.05,.06,.09));g.add_color_stop_rgba(0,*A,a);g.add_color_stop_rgba(1,*B,a);R=z((.98,.76,.44),(.24,.28,.38))
    c.set_source(g);c.rectangle(x-w/2,b-h,w,h);c.fill();c.set_source_rgba(*R,a);c.rectangle(x-w*.07,b-h,w*.14,h);c.fill()
    c.save();c.translate(x+w*.12*lid,b-h-h*.75*lid);c.rotate(.28*lid);lh=h*.2;c.set_source(g) if 0 else c.set_source_rgba(*z((.70,.34,.19),(.13,.15,.21)),a);c.rectangle(-w*.55,-lh,w*1.1,lh);c.fill();c.set_source_rgba(*R,a);c.rectangle(-w*.07,-lh,w*.14,lh);c.fill()
    c.set_line_width(max(4,w*.045));c.set_line_join(1)
    for e in(-1,1): c.new_path();c.move_to(0,-lh);c.curve_to(e*w*.08,-lh-w*.34,e*w*.42,-lh-w*.30,e*w*.30,-lh-w*.07);c.curve_to(e*w*.2,-lh,e*w*.1,-lh,0,-lh);c.set_source_rgba(*R,a);c.stroke()
    c.restore()
def gift(c,u,t,p,at):   # a small gift between two big ones; on line 1 the big ones go dark and the small one fills the room with light
    v=ss(at(1)-.1,at(1)+1.1,u);k=ss(.15,.9,u)
    c.set_source_rgb(.030,.028,.036);c.paint();b=1050;glow(c,540,700,1050,AM,.50+.45*v);glow(c,540,900,420,(1,.80,.5),.35+.6*v)
    q=C.LinearGradient(0,b,0,1300);q.add_color_stop_rgb(0,.34,.21,.12);q.add_color_stop_rgb(1,.024,.022,.028);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();pool(c,540,b+40,480,.4+.5*v)
    d=30*(1-k)
    box(c,212-60*v-d,b+10,350,560,0,.15+.85*v);box(c,868+60*v+d,b+10,350,640,0,.15+.85*v)
    if v>0:
        for i in range(14):
            a=i*6.283/14+.1*t;c.new_path();c.move_to(540,960);c.line_to(540+900*math.cos(a-.06),960+900*math.sin(a-.06));c.line_to(540+900*math.cos(a+.06),960+900*math.sin(a+.06));c.close_path()
            if math.sin(a)<.05: g=C.RadialGradient(540,960,60,540,960,700);g.add_color_stop_rgba(0,1,.82,.5,.28*v);g.add_color_stop_rgba(1,1,.8,.5,0);c.set_source(g);c.fill()
    s=1-.12*k+.22*v;box(c,540,b+36,190*s,150*s)
SC['gift']=gift
def unwrap(c,u,t,p,at):   # one opens the box, the other one watches
    bg(c,540,620,(.09,.13,.22),.9);v=ss(.5,2.4,u);b=1010;glow(c,600,800,780,AM,.28+.5*v)
    q=C.LinearGradient(0,b,0,1240);q.add_color_stop_rgb(0,.42,.27,.15);q.add_color_stop_rgb(1,.022,.021,.027);c.set_source(q)
    for x,f,a in((225,1,.35),(845,-1,.4+.6*v)): head(c,x,420+3*math.sin(t*1.2+f),320,f);c.set_source_rgb(*INK);c.fill();rim(c,x,420+3*math.sin(t*1.2+f),320,f,a)
    c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    if v>0: cone(c,560,b-120,84,600,250,240,.0);g=C.LinearGradient(0,b-130,0,380);g.add_color_stop_rgba(0,1,.84,.55,.75*v);g.add_color_stop_rgba(1,1,.8,.5,0);c.set_source(g);c.new_path();c.move_to(478,b-130);c.line_to(642,b-130);c.line_to(780,380);c.line_to(400,380);c.close_path();c.fill()
    box(c,560,b+24,180,150,v)
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_width(44);c.move_to(930,1010);c.line_to(700,985);c.stroke();c.set_line_width(28);c.move_to(700,985);c.line_to(660,965);c.stroke()
    a=ss(at(-1)-1.9,at(-1)-1.3,u)   # the price only the giver can see
    if a>0:
        c.save();c.translate(270,300-10*a);c.rotate(-.08+.04*math.sin(t*1.8));wrect(c,-110,-54,220,108,18);c.set_source_rgba(.93,.80,.58,a);c.fill();c.arc(-84,0,10,0,7);c.set_source_rgba(.12,.08,.06,a);c.fill();txt(c,"$14.99",20,17,52,(.15,.08,.05),a,'Wise Serif');c.restore()
SC['unwrap']=unwrap
def shelf(c,u,t,p,at):   # five gifts from cheap to expensive, a candle over each. line 1: candles climb with the price; line 2: they stand level
    bg(c,540,640,(.09,.12,.21),.9);v=ss(at(1)+.2,at(1)+2.2,u);w=ss(at(2)+.1,at(2)+1.7,u);b=770;glow(c,540,640,720,AM,.35)
    X=[190,357,524,691,858];up=[70,125,195,275,365]
    c.set_source_rgb(.30,.19,.11);c.rectangle(110,b,860,16);c.rectangle(110,1090,860,16);c.fill()
    for i,x in enumerate(X):
        h=150;h=h+(up[i]-h)*v;h=h+(205-h)*w;glow(c,x,b-h-40,150,(1,.80,.5),.4);candle(c,x,b,h,58,t+i*1.3)
        s=(54,76,100,126,152)[i];box(c,x,1090,s,s*1.02)
    for s,a in(("WHAT GIVERS EXPECTED",v*(1-w)),("WHAT RECEIVERS REPORTED",w)):
        if a>.01: txt(c,s,520,268,42,AM,a,'Wise Serif',track=4)
SC['shelf']=shelf
def shop(c,u,t,p,at):   # a shop window at night: the big one on the upper shelf, the small one below. line 1: only the small one stays lit
    v=ss(at(1)-.1,at(1)+1.2,u);bg(c,540,560,(.10,.15,.27),1);b=1090
    c.set_source_rgb(.026,.030,.046);c.rectangle(60,150,960,b-150);c.fill()
    q=C.LinearGradient(0,240,0,960);A=1-.72*v;q.add_color_stop_rgb(0,.62*A,.40*A,.21*A);q.add_color_stop_rgb(1,.36,.22,.12);c.set_source(q);c.rectangle(330,240,620,720);c.fill();glow(c,715,400,420,(1,.82,.55),.6*(1-v));glow(c,715,850,360,(1,.82,.55),.25+.6*v)
    c.set_source_rgb(.12,.08,.06);c.rectangle(330,596,620,18);c.fill()
    box(c,715,596,260,240,0,.75*v);box(c,715,952,130,104)
    c.set_source_rgb(.09,.065,.06);c.set_line_width(22);c.rectangle(330,240,620,720);c.stroke()
    c.set_source_rgb(.45,.17,.10)
    for i in range(8): c.new_path();c.move_to(310+i*82.5,170);c.line_to(310+(i+1)*82.5,170);c.line_to(310+(i+1)*82.5,250);c.arc(310+(i+.5)*82.5,250,41.2,0,3.1416);c.close_path();c.set_source_rgb(*((.40,.17,.10) if i%2 else (.72,.52,.32)));c.fill()
    floor(c,b,.4);q=C.LinearGradient(0,b,0,1300);q.add_color_stop_rgba(0,1,.75,.42,.4);q.add_color_stop_rgba(1,1,.75,.42,0);c.set_source(q);c.new_path();c.move_to(330,b);c.line_to(950,b);c.line_to(1060,1300);c.line_to(200,1300);c.close_path();c.fill()
    person(c,395,1160,560,1,0,.95)
SC['shop']=shop
