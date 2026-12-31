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

def back(c,x,y,s,cl,hc,long=0,bot=1200,rimc=(1,.72,.40),ra=.5):   # somebody from behind
    def bd(): c.new_path();c.move_to(x-s*.92,bot);c.curve_to(x-s*1.0,y+s*1.2,x-s*.78,y+s*.84,x-s*.17,y+s*.62);c.line_to(x-s*.16,y);c.line_to(x+s*.16,y);c.line_to(x+s*.17,y+s*.62);c.curve_to(x+s*.78,y+s*.84,x+s*1.0,y+s*1.2,x+s*.92,bot);c.close_path()
    bd();c.set_source_rgb(*cl);c.fill();c.save();c.rectangle(-200,0,1500,min(bot-8,1215));c.clip();bd();c.set_source_rgba(*rimc,ra);c.set_line_width(5);c.stroke();c.restore()
    c.save();c.translate(x,y+(s*.10 if long else 0));c.scale(1,1.32 if long else 1.16);c.new_path();c.arc(0,0,s*(.46 if long else .40),0,7);c.restore();c.set_source_rgb(*hc);c.fill_preserve();c.set_source_rgba(*rimc,ra);c.set_line_width(5);c.stroke()
def liftcar(c,o,t,num,inside,hand=0):   # an elevator seen from the corridor. o = how open the doors are, 0..1
    c.set_source_rgb(.050,.048,.066);c.paint();glow(c,540,640,1000,(.15,.16,.26),.7);x0,x1,y0,b=230,850,330,1120;hw=(x1-x0)/2*o
    glow(c,540,700,820,AM,.10+.55*o);c.set_source_rgb(.17,.12,.10);c.rectangle(x0-50,y0-50,x1-x0+100,b-y0+50);c.fill();c.set_source_rgb(.30,.20,.14);c.set_line_width(5);c.rectangle(x0-50,y0-50,x1-x0+100,b-y0+50);c.stroke()
    wrect(c,470,196,140,70,14);c.set_source_rgb(.03,.025,.03);c.fill();txt(c,num,540,248,52,(1,.66,.30),1,'Wise Serif')
    c.save();c.rectangle(540-hw,y0,2*hw,b-y0);c.clip();q=C.LinearGradient(0,y0,0,b);q.add_color_stop_rgb(0,1,.86,.58);q.add_color_stop_rgb(.55,.84,.56,.30);q.add_color_stop_rgb(1,.50,.28,.15);c.set_source(q);c.paint()
    c.set_source_rgba(.40,.20,.10,.45);c.set_line_width(5)
    for x in(385,695): c.move_to(x,y0);c.line_to(x,b-90);c.stroke()
    c.set_line_width(12);c.move_to(x0,800);c.line_to(x1,800);c.stroke();c.set_source_rgba(.30,.15,.09,.8);c.rectangle(x0,b-90,x1-x0,90);c.fill();glow(c,540,y0,360,(1,.95,.76),.8);inside();c.restore()
    for f in(-1,1):   # sliding doors
        xa=x0 if f<0 else 540+hw;w=(x1-x0)/2-hw
        if w>1:
            q=C.LinearGradient(xa,0,xa+w,0);A,B=(.20,.17,.18),(.42,.32,.26);q.add_color_stop_rgb(0,*(A if f<0 else B));q.add_color_stop_rgb(1,*(B if f<0 else A));c.set_source(q);c.rectangle(xa,y0,w,b-y0);c.fill();c.set_source_rgba(1,.76,.45,.25+.6*o);c.rectangle(540-hw-5 if f<0 else 540+hw,y0,5,b-y0);c.fill()
    q=C.LinearGradient(0,b,0,b+420);q.add_color_stop_rgb(0,.085,.07,.08);q.add_color_stop_rgb(1,.02,.02,.03);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    if o>.01: q=C.LinearGradient(0,b,0,b+360);q.add_color_stop_rgba(0,1,.76,.42,.75);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(540-hw,b);c.line_to(540+hw,b);c.line_to(540+hw*1.8,b+360);c.line_to(540-hw*1.8,b+360);c.close_path();c.fill()
YOU=(.115,.050,.045)
def lift(c,u,t,p,at):   # you, in a bright elevator. they ask, you say fine, and the doors close
    o=1-ss(1.35,3.9,u)*.975
    liftcar(c,o,t,'3',lambda:face(c,540,640,150,.25*ss(1.5,2.8,u),1.3,hair=1,col=YOU))
    x=930+190*ss(1.7,4.2,u);back(c,x,690+5*math.sin(u*5),190,(.060,.070,.105),(.040,.036,.045),0,1960,(1,.74,.42),.65*o+.1)
    bubble(c,470,452,'fine!',ss(-.4,-.1,u)*(1-ss(1.9,2.4,u)),1,1,84)
SC['lift']=lift
def sheetshape(c,pts,x,b,l=1):   # furniture under a dust sheet
    def pa():
        c.new_path();c.move_to(x+pts[0][0],b+pts[0][1])
        for k in range(1,len(pts)-1,3) if False else []: pass
        for a,d in zip(pts[1:-1],pts[2:]): c.curve_to(x+a[0],b+a[1],x+a[0],b+a[1],x+(a[0]+d[0])/2,b+(a[1]+d[1])/2)
        c.line_to(x+pts[-1][0],b+pts[-1][1])
        n=7;xa,xb=pts[-1][0],pts[0][0]
        for i in range(n): X0=xa+(xb-xa)*i/n;X1=xa+(xb-xa)*(i+1)/n;c.curve_to(x+X0+(X1-X0)*.3,b+16,x+X0+(X1-X0)*.7,b+16,x+X1,b+pts[0][1])
        c.close_path()
    pa();q=C.LinearGradient(x+pts[0][0],0,x+pts[-1][0],0);q.add_color_stop_rgb(0,.46*l,.45*l,.50*l);q.add_color_stop_rgb(.45,.90*l,.82*l,.70*l);q.add_color_stop_rgb(1,.40*l,.37*l,.40*l);c.set_source(q);c.fill();c.save();pa();c.clip();c.set_line_width(11);r=random.Random(int(abs(pts[1][1])))
    top=min(p_[1] for p_ in pts);xa,xb=pts[0][0],pts[-1][0]
    for i in range(1,8): X=xa+(xb-xa)*i/8;c.set_source_rgba(.20*l,.17*l,.20*l,.22);c.new_path();c.move_to(x+X*.72,b+top*.72+30*r.random());c.curve_to(x+X*.80,b+top*.4,x+X*.95,b+top*.3,x+X,b+20);c.stroke()
    c.restore()
ARMC=[(-205,0),(-205,-215),(-190,-265),(-175,-420),(0,-470),(175,-420),(190,-265),(205,-215),(205,0)]
LAMP=[(-100,0),(-92,-200),(-100,-380),(-125,-500),(-80,-690),(80,-690),(125,-500),(100,-380),(92,-200),(100,0)]
CHAIR=[(-150,0),(-150,-190),(-158,-400),(-140,-500),(-20,-470),(0,-260),(110,-250),(155,-190),(158,0)]
def roomz(c,t):
    bg(c,540,560,(.15,.17,.27),.95);b=1060;c.set_source_rgb(.10,.13,.22);c.rectangle(390,200,300,420);c.fill();glow(c,540,400,330,(.42,.54,.85),.55);c.set_source_rgb(.045,.045,.062);c.set_line_width(16);c.rectangle(390,200,300,420);c.move_to(540,200);c.line_to(540,620);c.move_to(390,400);c.line_to(690,400);c.stroke();floor(c,b,.25)
    q=C.LinearGradient(0,b,0,b+240);q.add_color_stop_rgba(0,.45,.55,.85,.22);q.add_color_stop_rgba(1,.45,.55,.85,0);c.set_source(q);c.new_path();c.move_to(400,b);c.line_to(680,b);c.line_to(860,b+240);c.line_to(220,b+240);c.close_path();c.fill()
    r=random.Random(2)
    for i in range(30): c.set_source_rgba(1,.92,.8,.10+.3*r.random());c.arc(120+r.random()*840+18*math.sin(t*.4+i),220+(r.random()*820+t*9)%820,1.5+2*r.random(),0,7);c.fill()
def sheets(c,u,t,p,at):   # a shut-up room. one sheet after the other comes down, until everything is the same shape of white
    roomz(c,t);b=1060;e=at(1);c.set_line_cap(1)
    glow(c,540,820,640,AM,.35)
    for i,(P_,x,bb,z,l) in enumerate(((LAMP,865,b+6,.2,.82),(CHAIR,185,b+18,.75,.82),(ARMC,520,b+74,1.5,1.0))):
        v=ss(z,z+.75,u)
        if i==0: c.set_source_rgb(.34,.21,.12);c.set_line_width(14);c.move_to(x,bb-10);c.line_to(x,bb-430);c.stroke();c.new_path();c.move_to(x-38,bb-600);c.line_to(x+38,bb-600);c.line_to(x+80,bb-420);c.line_to(x-80,bb-420);c.close_path();c.set_source_rgb(1-.4*v,.74-.3*v,.40-.1*v);c.fill();glow(c,x,bb-480,360,AM,.8*(1-v))
        if i==1: chair(c,x,bb,380,1,(.50,.29,.16))
        if i==2: c.set_source_rgb(.56,.20,.11);wrect(c,x-125,bb-390,250,330,60);c.fill();c.set_source_rgb(.66,.26,.14);wrect(c,x-160,bb-205,70,195,30);c.fill();wrect(c,x+90,bb-205,70,195,30);c.fill();c.set_source_rgb(.48,.16,.09);wrect(c,x-95,bb-160,190,140,20);c.fill()
        if v>0: c.push_group();c.save();c.translate(0,-(1-v)*340);sheetshape(c,P_,x,bb,l);c.restore();c.pop_group_to_source();c.paint_with_alpha(min(1,v*2.2))
        a=ss(e+.2+i*.3,e+.7+i*.3,u);txt(c,'fine',x,bb-(300,150,205)[i],(68,72,84)[i],(.20,.13,.14),.85*a,'Wise Ital')
SC['sheets']=sheets
def under(c,u,t,p,at):   # line 0: a sheet lifts off a small chair, turned to the wall. line 1: another lifts off a lamp that has nearly burnt down
    roomz(c,t);b=1070;v0=ss(.25,1.5,u);e=at(1);v1=ss(e+.1,e+1.3,u)
    x=310;glow(c,x,880,430,AM,.75*v0);pool(c,x,b,260,.6*v0);chair(c,x,b+14,330,-1,(.10+.52*v0,.07+.28*v0,.06+.12*v0))
    c.save();c.translate(-150*v0,-560*v0);c.rotate(-.10*v0);c.push_group();sheetshape(c,[(-z[0],z[1]) for z in CHAIR][::-1],x,b+16,.95);c.pop_group_to_source();c.paint_with_alpha(1-ss(.45,1,v0));c.restore()
    x=780;c.set_source_rgb(.36,.22,.13);c.rectangle(x-120,b-250,240,22);c.fill();c.rectangle(x-96,b-230,18,240);c.fill();c.rectangle(x+78,b-230,18,240);c.fill();c.set_source_rgb(.62,.44,.24);c.save();c.translate(x,b-252);c.scale(1,.25);c.new_path();c.arc(0,0,78,0,7);c.restore();c.fill()
    for dx,w,h in((-46,30,26),(40,36,20),(-10,70,36)): wrect(c,x+dx-w/2,b-256-h*.6,w,h,h*.45);c.set_source_rgb(.86,.68,.44);c.fill()
    candle(c,x,b-268,36,58,t,.35+.65*v1);glow(c,x,b-320,420,AM,.45*v1)
    c.save();c.translate(150*v1,-560*v1);c.rotate(.10*v1);c.push_group();sheetshape(c,[(-150,0),(-142,-180),(-128,-268),(-70,-300),(-46,-410),(0,-440),(46,-410),(70,-300),(128,-268),(142,-180),(150,0)],x,b+10,.95);c.pop_group_to_source();c.paint_with_alpha(1-ss(.45,1,v1));c.restore()
    txt(c,'left out',235,600,74,(1,.82,.52),ss(at(0)+2.1,at(0)+2.8,u),'Wise Ital');txt(c,'worn out',845,560,74,(1,.82,.52),ss(e+1.4,e+2.0,u),'Wise Ital')
SC['under']=under
def alarm(c,u,t,p,at):   # a head in profile with an alarm ringing in it, in front of an angry face on a card. line 1: a word is picked, and the rings get smaller
    e=at(1);v=ss(e-.4,e+1.5,u);bg(c,420,560,(.12,.15,.26),.95);x,y,s=360,330,600;head(c,x,y,s,1);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s,1,.8)
    X,Y=x-.02*s,y+.44*s;k=1-.66*v;c.save();head(c,x,y,s,1);c.clip()
    glow(c,X,Y,330*k+40,(1,.42,.16),.95*k)
    for i in range(4): ph=(t*(1.5-.8*v)+i/4)%1;c.set_source_rgba(1,.55-.0*v,.25,(1-ph)*.95*(.35+.65*k));c.set_line_width(9*k+2);c.new_path();c.arc(X,Y,18+ph*250*k,0,7);c.stroke()
    c.restore();c.set_source_rgb(1,.80,.52);c.new_path();c.arc(X,Y,20*(.6+.4*k)*(1+.12*math.sin(t*9)*k),0,7);c.fill()
    cx,cy=830,470;c.save();c.translate(cx,cy);c.rotate(.03);c.set_source_rgba(0,0,0,.45);c.rectangle(-142,-178,310,390);c.fill();c.set_source_rgb(.93,.85,.72);c.rectangle(-155,-195,310,390);c.fill();c.set_source_rgb(.62,.34,.20);c.rectangle(-132,-172,264,344);c.fill()
    c.save();c.rectangle(-132,-172,264,344);c.clip();face(c,0,-20,140,0,1.35,hair=0,col=(.07,.04,.045));c.set_source_rgb(.13,.04,.03);c.set_line_cap(1);c.set_line_width(10)
    for d in(-1,1): c.move_to(d*46,-32);c.line_to(d*13,-16);c.stroke();c.new_path();c.arc(d*26,2,6,0,7);c.fill()
    c.new_path();c.arc(0,56,24,3.6,5.82);c.stroke();c.restore();c.restore()
    for i,w in enumerate(('scared','angry')):
        yy=770+i*112;a=ss(1.4,1.9,u);on=ss(2.9,3.1,u) if i else 0
        if a>0: wrect(c,cx-130,yy-46,260,92,46);c.set_source_rgba(.95,.66,.32,(.10+.90*on)*a);c.fill_preserve();c.set_source_rgba(1,.78,.48,.9*a);c.set_line_width(4);c.stroke();txt(c,w,cx,yy+18,58,tuple(CW[j]*(1-on)+(.12,.06,.03)[j]*on for j in range(3)),a,'Wise Ital')
SC['alarm']=alarm
def hold(c,u,t,p,at):   # the same elevator, the doors nearly shut, and a hand comes through. they open again, and somebody is still there
    e=at(1);o=.24-.13*ss(-.3,.55,u)+.86*ss(1.25,2.5,u);h=ss(.35,.75,u)*(1-ss(2.1,2.8,u))
    liftcar(c,min(1,o),t,'3',lambda:face(c,540,640,150,0,1.3,hair=1,col=YOU))
    if h>0:
        hx=540-310*min(1,o);c.set_line_cap(1);c.set_source_rgb(.66,.40,.25);y=730
        for i in range(4): c.set_source_rgb(.36,.19,.12);c.set_line_width(35);c.move_to(hx+16,y+i*36);c.line_to(hx-20-(50,64,58,40)[i]*h,y+i*36-3);c.stroke();c.set_source_rgb(.80,.51,.33);c.set_line_width(28);c.move_to(hx+16,y+i*36);c.line_to(hx-20-(50,64,58,40)[i]*h,y+i*36-3);c.stroke()
    v=ss(1.7,3.0,u);
    if v>0: back(c,1130-175*v,690,190,(.060,.070,.105),(.040,.036,.045),0,1960,(1,.74,.42),.7)
    bubble(c,480,440,'I’m scared about Thursday',ss(e+.7,e+1.1,u),1,1,64)
SC['hold']=hold
def thursday(c,u,t,p,at):   # the two of you in a car before dawn, seen from the back seat, on the way to it
    c.set_source_rgb(.030,.042,.085);c.paint();hy=560;q=C.LinearGradient(0,200,0,hy);q.add_color_stop_rgb(0,.045,.065,.14);q.add_color_stop_rgb(1,.62,.34,.24);c.set_source(q);c.rectangle(0,150,W,hy-150);c.fill();glow(c,540,hy,520,(1,.66,.36),.75)
    r=random.Random(5);c.set_source_rgb(.050,.048,.075);c.new_path();c.move_to(0,hy)
    for i in range(23): c.line_to(i*49,hy-20-60*r.random()*abs(i-11)/11)
    c.line_to(W,hy);c.close_path();c.fill();c.set_source_rgb(.040,.042,.062);c.rectangle(0,hy,W,500);c.fill();c.set_source_rgb(.075,.072,.092);c.new_path();c.move_to(525,hy);c.line_to(555,hy);c.line_to(1120,960);c.line_to(-40,960);c.close_path();c.fill();cone(c,540,hy+20,60,540,960,460,.05);glow(c,540,800,520,(1,.85,.58),.40,.5)
    for i in range(7): z=((i+u*1.5)/7)%1;zz=z**2.4;y=hy+zz*400;c.set_source_rgba(1,.88,.62,.35+.6*z);w=3+15*zz;c.new_path();c.move_to(540-w/2,y);c.line_to(540+w/2,y);c.line_to(540+w*.7,y+8+50*zz);c.line_to(540-w*.7,y+8+50*zz);c.close_path();c.fill()
    for i in range(4): z=((i+u*.9)/4)%1;zz=z**2.2;X=560+zz*640;yb=hy+zz*330;c.set_source_rgb(.03,.03,.045);c.set_line_width(2+13*zz);c.move_to(X,yb);c.line_to(X,yb-60-420*zz);c.line_to(X-60*zz,yb-60-420*zz);c.stroke();glow(c,X-60*zz,yb-56-420*zz,20+110*zz,(1,.82,.5),.9)
    # the car: roof, pillars, dash, mirror, seats
    D=(.026,.022,.032);c.set_source_rgb(*D);c.new_path();c.rectangle(0,0,W,1920);c.move_to(120,250);c.curve_to(300,215,780,215,960,250);c.line_to(1050,840);c.line_to(30,840);c.close_path();c.set_fill_rule(1);c.fill();c.set_fill_rule(0)
    c.set_source_rgb(.050,.040,.050);wrect(c,430,238,220,74,30);c.fill();c.set_source_rgb(.36,.24,.20);wrect(c,440,248,200,54,22);c.fill()
    q=C.LinearGradient(0,830,0,1000);q.add_color_stop_rgb(0,.12,.085,.085);q.add_color_stop_rgb(1,.03,.025,.034);c.set_source(q);c.rectangle(0,830,W,370);c.fill();glow(c,800,905,150,(1,.60,.26),.75)
    c.set_source_rgb(.055,.045,.055);c.set_line_width(24);c.save();c.translate(800,930);c.scale(1,.72);c.new_path();c.arc(0,0,170,3.0,6.4);c.restore();c.stroke()
    wrect(c,470,868,140,62,10);c.set_source_rgb(.16,.08,.05);c.fill();txt(c,'THU',540,914,44,(1,.68,.34),1,'Wise Serif')
    m=ss(at(1),at(1)+1.2,u)
    for x,cl,hc,lg in((270,YOU,(.13,.060,.042),1),(805,(.075,.090,.130),(.055,.048,.060),0)):
        back(c,x+(16*m if x<500 else -10*m),660+3*math.sin(t*2.1+x),150,cl,hc,lg,1200,(1,.70,.42),.55);wrect(c,x-128,915,256,320,46);c.set_source_rgb(.050,.040,.050);c.fill_preserve();c.set_source_rgba(1,.66,.36,.30);c.set_line_width(4);c.stroke()
SC['thursday']=thursday
