def bulbs(c,t,y0,sag,n,a=1,seed=1):   # a string of warm party lights
    c.set_source_rgb(.05,.045,.05);c.set_line_width(4);c.move_to(-40,y0);c.curve_to(300,y0+sag*1.35,780,y0+sag*1.35,1120,y0);c.stroke()
    for i in range(n):
        v=(i+.5)/n;x=-40+1160*v;y=y0+sag*4*v*(1-v)*1.01;k=a*(.85+.15*math.sin(t*1.7+i*2.1+seed));glow(c,x,y+22,95,AM,.55*k);c.set_source_rgba(1,.87,.62,.2+.8*k);c.arc(x,y+20,13,0,7);c.fill()
def tipped(c,x,y,s,f,r,k):   # a head tipped back by r (laughing)
    c.save();c.translate(x-f*.05*s,y+1.25*s);c.rotate(-f*r);c.translate(-(x-f*.05*s),-(y+1.25*s));head(c,x,y,s,f);c.set_source_rgb(*INK);c.fill()
    if k>0: rim(c,x,y,s,f,k)
    c.restore()
def glass(c,x,y,s,a=1):
    c.set_source_rgba(.98,.74,.40,a);c.new_path();c.move_to(x-.22*s,y);c.line_to(x+.22*s,y);c.line_to(x+.13*s,y+.62*s);c.line_to(x-.13*s,y+.62*s);c.close_path();c.fill();c.set_line_width(5);c.move_to(x,y+.6*s);c.line_to(x,y+s);c.move_to(x-.16*s,y+s);c.line_to(x+.16*s,y+s);c.stroke()
def party(c,u,t,p,at):   # two pairs laugh together; the one in the middle laughs a second late, then goes cold. line 1: cold
    v=ss(at(1)-.1,at(1)+.9,u)
    c.set_source_rgb(.055,.036,.032);c.paint();glow(c,540,520,1100,(.72,.42,.18),.85);glow(c,180,560,520,(1,.70,.36),.55);glow(c,900,560,520,(1,.70,.36),.55)
    bulbs(c,t,170,90,9);bulbs(c,t,60,150,7,.8,4)
    L=lambda a,b:ss(a,a+.18,u)*(1-ss(b,b+.4,u))
    e=L(.05,1.15);j=.05*math.sin(u*24)
    for x,f,s in((112,1,235),(392,-1,225),(690,1,225),(970,-1,235)): tipped(c,x,430-10*e*abs(math.sin(u*12)),s,f,(.20+j)*e,1.1)
    for x in(252,830): glass(c,x-34,770-30*e,96);glass(c,x+34,770-30*e,96)
    q=C.LinearGradient(0,868,0,1180);q.add_color_stop_rgb(0,.62,.38,.19);q.add_color_stop_rgb(.06,.26,.15,.09);q.add_color_stop_rgb(1,.03,.024,.028);c.set_source(q);c.rectangle(0,868,W,H-868);c.fill()
    m=L(1.35,1.95);glow(c,540,900,430,(.16,.24,.42),.75*v)
    tipped(c,522,600,330,1,(.17+.05*math.sin(u*24))*m,1.0*(1-.9*v))
    if v>0: c.save();head(c,522,600,330,1);c.clip();glow(c,640,820,300,(.40,.56,.90),.5*v);c.restore()
    q=C.LinearGradient(0,1080,0,1330);q.add_color_stop_rgba(0,.022,.018,.022,0);q.add_color_stop_rgba(1,.022,.018,.022,1);c.set_source(q);c.rectangle(0,1080,W,H-1080);c.fill()
SC['party']=party
def far(c,u,t,p,at):   # the bright room slides away from the one who is standing in it
    c.set_source_rgb(.016,.021,.036);c.paint();glow(c,540,900,1000,(.10,.15,.27),.7);v=ss(-.2,4.6,u);k=1.0-.60*v;cx,cy=540,560
    glow(c,cx,cy,900*k+160,AM,.60)
    c.save();c.translate(cx,cy);c.scale(k,k);c.rectangle(-430,-330,860,660);c.clip_preserve();q=C.LinearGradient(0,-330,0,330);q.add_color_stop_rgb(0,.88,.60,.30);q.add_color_stop_rgb(1,1,.82,.52);c.set_source(q);c.fill()
    c.save();c.translate(-540,0)
    c.set_source_rgb(.45,.26,.13);c.rectangle(0,300,1080,60);c.fill();c.restore()
    for i,(x,h,f) in enumerate(((-350,440,1),(-235,470,-1),(-90,430,1),(25,460,-1),(150,440,1),(265,475,-1),(370,430,-1))): person(c,x,318+4*math.sin(t*3+i*1.9),h,f,0)
    c.restore()
    # corridor lines that run to the room
    c.set_line_width(4)
    for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)):
        x0,y0=cx+sx*430*k,cy+sy*330*k;q=C.LinearGradient(x0,y0,540+sx*760,cy+sy*760);q.add_color_stop_rgba(0,*AM,.55);q.add_color_stop_rgba(1,*AM,0);c.set_source(q);c.move_to(x0,y0);c.line_to(540+sx*760,cy+sy*760);c.stroke()
    q=C.LinearGradient(0,cy+330*k,0,1300);q.add_color_stop_rgba(0,1,.75,.42,.42);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(cx-430*k,cy+330*k);c.line_to(cx+430*k,cy+330*k);c.line_to(980,1300);c.line_to(100,1300);c.close_path();c.fill()
    c.save();c.translate(0,0);bust(c,540,865,200);c.set_source_rgb(.016,.018,.028);c.rectangle(350,1150,380,500);c.fill();c.set_line_width(5);q=C.LinearGradient(0,780,0,960);q.add_color_stop_rgba(0,*AM,.95);q.add_color_stop_rgba(1,*AM,0);c.set_source(q);c.new_path();c.arc(540,865,72,3.5,5.93);c.stroke();c.restore()
SC['far']=far
def asked(c,u,t,p,at):   # two faces close together; after the answer, one of them turns away. line 2: turns
    a=at(2)-.1;v=ss(a,a+.7,u);bg(c,540,700,(.09,.13,.23),.9);glow(c,540,640,900,AM,.72*(1-.62*v),1.1);glow(c,540,640,330,(1,.8,.5),.45*(1-v),1.5)
    bulbs(c,t,110,60,8,.55)
    y=350+4*math.sin(t*1.3);head(c,258,y,560,1);c.set_source_rgb(*INK);c.fill();rim(c,258,y,560,1,.95*(1-.75*v))
    q=1-2*v;f=(1 if q<0 else -1);w=max(.12,abs(q));x=812
    c.save();c.translate(x,0);c.scale(w,1);c.translate(-x,0);head(c,x,y+6,560,f);c.set_source_rgb(*INK);c.fill();rim(c,x,y+6,560,f,.95);c.restore()
SC['asked']=asked
def coat(c,x,y,s,col,fl=1):
    c.new_path();c.move_to(x-.05*s,y);c.curve_to(x-.22*s,y+.05*s,x-.30*s,y+.10*s,x-.32*s,y+.22*s);c.line_to(x-.37*s,y+.80*s);c.line_to(x-.24*s,y+.82*s);c.line_to(x-.23*s,y+.55*s);c.line_to(x-.27*s,y+1.22*s);c.line_to(x+.27*s,y+1.22*s);c.line_to(x+.23*s,y+.55*s);c.line_to(x+.24*s,y+.82*s);c.line_to(x+.37*s,y+.80*s);c.line_to(x+.32*s,y+.22*s);c.curve_to(x+.30*s,y+.10*s,x+.22*s,y+.05*s,x+.05*s,y);c.close_path()
    q=C.LinearGradient(x-.37*s,0,x+.37*s,0);q.add_color_stop_rgb(0,*(z*.45 for z in col));q.add_color_stop_rgb(.8,*col);q.add_color_stop_rgb(1,*(min(1,z*1.9) for z in col));c.set_source(q);c.fill()
    c.set_source_rgba(0,0,0,.35);c.set_line_width(4);c.move_to(x-.05*s,y+.02*s);c.line_to(x,y+.26*s);c.line_to(x+.05*s,y+.02*s);c.move_to(x,y+.26*s);c.line_to(x,y+1.2*s);c.stroke()
def coats(c,u,t,p,at):   # somebody hiding in the hall among the coats, the party a crack of light behind the door. p: open=line (the door opens, somebody is there)
    o=ss(at(p['open'])-.1,at(p['open'])+1.2,u) if 'open' in p else 0;b=1050;dx=725;w=26+235*o
    c.set_source_rgb(.034,.038,.058);c.paint();glow(c,300,620,900,(.17,.21,.33),1);glow(c,dx+30,700,760+150*o,AM,.55+.25*o)
    if p.get('near'): c.save();c.translate(560,700);c.scale(1.12,1.12);c.translate(-590,-700)
    floor(c,b,.35)
    q=C.LinearGradient(0,b,0,1500);q.add_color_stop_rgba(0,1,.78,.46,.40);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(dx,b);c.line_to(dx+w,b);c.line_to(dx+w*1.1-60,1500);c.line_to(dx-190-160*o,1500);c.close_path();c.fill()
    c.set_source_rgb(.10,.075,.06);c.rectangle(-40,392,700,26);c.fill()
    cl=((.24,.20,.23),(.36,.20,.13),(.17,.22,.33),(.34,.26,.18),(.24,.18,.24))
    for i,x in enumerate((40,165,300,470,590)):
        c.set_source_rgb(.45,.30,.17);c.arc(x,412,9,0,7);c.fill()
        coat(c,x,424+6*(i%2),(400,440,410,430,400)[i],cl[i])
    # door frame, party light
    c.set_source_rgb(.07,.055,.055);c.rectangle(dx-22,340,306,b-340);c.fill();c.set_source_rgb(1,.82,.52);c.rectangle(dx,362,w,b-362);c.fill()
    if o>.05:
        c.save();c.rectangle(dx,362,w,b-362);c.clip();glow(c,dx+130,640,330,(1,.95,.80),.6);person(c,dx+118,b+4,560,-1,0,-.5);c.restore()
    c.set_source_rgb(.06,.052,.058);c.new_path();c.move_to(dx+w,362);c.line_to(dx+262,362-16*o);c.line_to(dx+262,b+18*o);c.line_to(dx+w,b);c.close_path();c.fill()
    if o<.6: c.set_source_rgba(.75,.52,.28,1-o/.6);c.arc(dx+w+24,745,11,0,7);c.fill()
    x=386;y=b+34;person(c,x,y,590,1,0,.75+.25*o,look=-1 if o<.25 else 1)
    if p.get('near'): c.restore()
SC['coats']=coats
def room(c,u,t,p,at):   # the whole party again; far on the other side one more person stands alone, and lights up. line 1: you walk over
    c.set_source_rgb(.04,.030,.032);c.paint();glow(c,540,560,1050,(.62,.36,.16),.75);bulbs(c,t,190,110,10);bulbs(c,t,90,130,8,.8,3);b=1000;floor(c,b,.9)
    v=ss(1.0,2.4,u);d=1-.62*v
    for i,(x,h,f) in enumerate(((330,330,1),(415,345,-1),(545,335,1),(632,350,-1))): person(c,x,b+6+3*math.sin(t*3+i*2),h,f,0,.75*d*f)
    X=890;cone(c,X+10,-20,24,X,b+30,140,.55*v,(1,.80,.50));pool(c,X,b+36,220,.9*v);glow(c,X,800,300,AM,.4*v)
    w=ss(at(1)-.2,at(1)+2.6,u);person(c,X,b+36,410,-1 if w>.3 else 1,0,.95 if w<=.3 else -.95)
    x=110+560*w;person(c,x,1105,500,1,.8*math.sin(u*6)*(1 if 0<w<1 else 0),.9)
SC['room']=room
