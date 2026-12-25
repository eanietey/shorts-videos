RED=(1,.27,.12)
def backfig(c,x,y,k,lit,col=AM):   # someone standing with their back to us
    c.save();c.translate(x,y);c.scale(k,k)
    c.new_path();c.move_to(-118,1100);c.line_to(-118,560);c.curve_to(-128,330,-140,170,-104,78);c.curve_to(-74,30,-24,34,-20,4);c.line_to(20,4);c.curve_to(24,34,74,30,104,78);c.curve_to(140,170,128,330,118,560);c.line_to(118,1100);c.close_path();c.set_source_rgb(*INK);c.fill()
    c.save();c.translate(0,-58);c.scale(62,78);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*INK);c.fill()
    if lit>0:
        c.set_line_width(5);c.set_line_cap(1);c.set_source_rgba(*col,.9*lit);c.save();c.translate(0,-58);c.scale(62,78);c.arc(0,0,1,3.6,5.82);c.restore();c.stroke()
        for e in(-1,1): q=C.LinearGradient(0,20,0,260);q.add_color_stop_rgba(0,*col,.9*lit);q.add_color_stop_rgba(1,*col,0);c.set_source(q);c.move_to(e*26,27);c.curve_to(e*60,36,e*92,50,e*108,88);c.curve_to(e*130,150,e*132,200,e*130,260);c.stroke()
    c.restore()
def snow(c,t,a=1,n=70,y1=1300):
    r=random.Random(4)
    for i in range(n):
        s=1.5+r.random()*3.5;x=(r.random()*1200+18*math.sin(t*.8+i)-t*14)%1200-60;y=(r.random()*y1+t*(38+s*16))%y1;c.set_source_rgba(.95,.93,.92,a*(.25+.45*r.random()));c.arc(x,y,s,0,7);c.fill()
def car(c,x,b,s,tail,cab,driver=True):   # a car from behind. b=ground, s=half width, tail=brake light 0..1, cab=inside light 0..1
    c.save();c.translate(x,b);c.scale(s/200,s/200)
    c.save();c.scale(1,.12);c.arc(0,0,235,0,7);c.restore();c.set_source_rgba(0,0,0,.5);c.fill()
    for e in(-1,1): wrect(c,e*150-34,-70,68,72,14);c.set_source_rgb(.012,.012,.018);c.fill()
    c.new_path();c.move_to(-196,-40);c.line_to(-200,-150);c.curve_to(-196,-196,-172,-200,-160,-206);c.curve_to(-140,-300,-122,-330,-96,-334);c.line_to(96,-334);c.curve_to(122,-330,140,-300,160,-206);c.curve_to(172,-200,196,-196,200,-150);c.line_to(196,-40);c.close_path()
    q=C.LinearGradient(0,-334,0,-40);q.add_color_stop_rgb(0,.13,.15,.21);q.add_color_stop_rgb(.45,.085,.10,.15);q.add_color_stop_rgb(1,.03,.034,.05);c.set_source(q);c.fill()
    c.new_path();c.move_to(-132,-212);c.curve_to(-118,-290,-104,-312,-86,-314);c.line_to(86,-314);c.curve_to(104,-312,118,-290,132,-212);c.close_path();c.save();c.clip()
    c.set_source_rgb(.05,.07,.12);c.paint();glow(c,0,-290,240,(1,.80,.50),1.0*cab)
    for hx in(-62,62): wrect(c,hx-34,-246,68,70,14);c.set_source_rgb(.03,.028,.036);c.fill()
    if driver: c.arc(-62,-262,25,0,7);c.set_source_rgb(.02,.018,.024);c.fill()
    c.restore();c.set_source_rgba(.55,.62,.78,.28);c.set_line_width(4);c.move_to(-150,-226);c.curve_to(-134,-310,-118,-332,-96,-334);c.line_to(96,-334);c.curve_to(118,-332,134,-310,150,-226);c.stroke()
    wrect(c,-52,-128,104,38,6);c.set_source_rgb(.30,.27,.24);c.fill()
    for e in(-1,1):
        wrect(c,e*154-36,-172,72,36,10);c.set_source_rgb(.25+.75*tail,.05+.30*tail,.04+.14*tail);c.fill();glow(c,e*154,-154,190,RED,.75*tail)
    c.restore()
def leave(c,u,t,p,at):   # the goodbye: warm porch, one person on the step, the car already running. line 1: brake lights come on, the cabin goes dark
    c.set_source_rgb(.026,.034,.056);c.paint();glow(c,700,500,900,(.16,.23,.38),.9);b=1090
    # house wall and open door
    c.set_source_rgb(.050,.044,.054);c.rectangle(-40,120,440,b-120);c.fill();glow(c,170,700,760,AM,.75)
    c.set_source_rgb(1,.82,.52);c.rectangle(70,420,215,b-420);c.fill();c.set_source_rgb(.09,.065,.055);c.set_line_width(18);c.rectangle(62,412,231,b-404);c.stroke()
    floor(c,b,.5);q=C.LinearGradient(0,b,0,1500);q.add_color_stop_rgba(0,1,.78,.46,.55);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(70,b);c.line_to(285,b);c.line_to(620,1500);c.line_to(40,1500);c.close_path();c.fill()
    v=ss(.55,.8,u);w=ss(at(1)-.1,at(1)+.5,u)
    car(c,715,b+20,262,.30+.70*v,.85*(1-w));r=random.Random(2)
    for i in range(7): z=(u*.55+i/7)%1;glow(c,560-90*z+20*math.sin(i),b-10-150*z,40+90*z,(.75,.72,.72),.16*(1-z)*v)
    person(c,330,b+30,600,1,0,-1.0);snow(c,t,.9)
SC['leave']=leave
def away(c,u,t,p,at):   # the road from the doorstep: the car gets smaller. p: back=line (brake lights flare, it stops, the figure steps out)
    c.set_source_rgb(.022,.030,.052);c.paint();glow(c,540,470,1000,(.17,.24,.40),.95);hz=520;r=random.Random(6)
    for i in range(16): x=i*74-30;h=40+r.random()*110;c.set_source_rgb(.030,.038,.062);c.rectangle(x,hz-h,76,h+4);c.fill()
    for i in range(9):
        x=60+r.random()*960;y=hz-20-r.random()*40;glow(c,x,y,26,AM,.5);c.set_source_rgba(1,.8,.5,.7);c.rectangle(x-4,y-5,8,10);c.fill()
    q=C.LinearGradient(0,hz,0,H);q.add_color_stop_rgb(0,.10,.115,.16);q.add_color_stop_rgb(.4,.075,.08,.11);q.add_color_stop_rgb(1,.03,.03,.04);c.set_source(q);c.rectangle(0,hz,W,H-hz);c.fill()
    c.new_path();c.move_to(636,hz);c.line_to(664,hz);c.line_to(1390,H);c.line_to(-250,H);c.close_path();c.set_source_rgb(.035,.040,.060);c.fill()
    c.set_source_rgba(.75,.72,.70,.20)
    for i in range(7):
        z=.03*1.75**i;y=hz+980*z*.55;c.rectangle(650-9*z*3,y,18*z*3+1,30*z+2);c.fill()
    if 'back' in p: a=at(p['back']);v=ss(a-.1,a+.3,u);d=.13+.015*ss(0,a,-u+a)+.24*ss(a+.5,a+2.6,u);tail=.35+.65*v
    else: d=.62*(1-ss(0,4.6,u))**1.5+.045;v=0;tail=.8*(1-ss(2.45,2.95,u))
    cy=hz+640*d;cx=650-10*d
    q=C.LinearGradient(0,cy,0,cy+420*d+120);q.add_color_stop_rgba(0,*RED,.35*tail);q.add_color_stop_rgba(1,*RED,0);c.set_source(q);c.new_path();c.move_to(cx-330*d,cy);c.line_to(cx+330*d,cy);c.line_to(cx+420*d,cy+420*d+120);c.line_to(cx-420*d,cy+420*d+120);c.close_path();c.fill()
    car(c,cx,cy,330*d+6,tail,.0 if v==0 else .8*v);glow(c,cx,cy-150*d,120+200*d,RED,.30*tail+.35*v)
    # us, on the step, waving
    glow(c,250,1000,560,AM,.42);wv=(math.sin(u*7)*.22)*(1-ss(2.6,3.6,u));up=(1-ss(3.1,4.3,u)) if 'back' not in p else ss(at(p['back'])+.5,at(p['back'])+1.2,u)*.9
    if 'back' in p: wv=math.sin(u*8)*.24
    x=255+(60*v if 'back' in p else 0);y=640
    ang=-1.25*up+wv*up+1.25*(1-up);ex,ey=x+128+62*up,y+190-60*up;hx=ex+150*math.cos(ang)*.75;hy=ey+165*math.sin(ang)
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_join(1);c.set_line_width(56);c.move_to(x+92,y+118);c.line_to(ex,ey);c.line_to(hx,hy);c.stroke();c.arc(hx,hy,34,0,7);c.fill()
    c.set_source_rgba(*AM,.6);c.set_line_width(4);c.move_to(x+100,y+88);c.line_to(ex+4,ey-28);c.stroke()
    backfig(c,x,y,1.32,.95);snow(c,t,.9)
SC['away']=away
def swap(c,u,t,p,at):   # two candles: what we did burns high first and sinks; what we did not do grows. p: g=line, r=line
    bg(c,540,640,(.10,.13,.22),.95);b=1040;g=ss(at(p['g'])-.1,at(p['g'])+1.1,u);r=ss(at(p['r'])-.1,at(p['r'])+2.0,u);w=ss(at(3)+.2,at(3)+1.6,u)
    c.set_source_rgb(.045,.042,.052);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgba(*AM,.35);c.rectangle(120,b,840,3);c.fill()
    A=300+300*g-400*r+70*w;B=300-90*g+400*r-90*w;glow(c,330,b-A,520,AM,.22+.15*g-.15*r);glow(c,750,b-B,520,AM,.22-.05*g+.22*r);pool(c,540,b+6,560,.25)
    candle(c,330,b,A,118,t);candle(c,750,b,B,118,t+3)
    txt(c,'DID',330,b+78,50,tuple(a+(e-a)*r for a,e in zip(AM,CW)),.5+.5*g-.3*r,'Wise Serif',track=5);txt(c,'DIDN’T',750,b+78,50,tuple(a+(e-a)*r for a,e in zip(CW,AM)),.6+.4*r,'Wise Serif',track=5)
SC['swap']=swap
def redlight(c,u,t,p,at):   # from the back seat: a driver, a red light in the rain, an empty seat. line 1: the empty seat lights up
    e=ss(at(1)+.9,at(1)+2.0,u)
    c.set_source_rgb(.030,.040,.066);c.paint();glow(c,560,470,800,(.18,.25,.42),.9);r=random.Random(12)
    for i in range(22): x=r.random()*W;y=560+r.random()*170;glow(c,x,y,22+r.random()*34,(1,.74,.40) if r.random()<.6 else (.55,.70,1),.55+.12*math.sin(t+i))
    x,y=600,330;c.set_source_rgb(.02,.022,.034);c.rectangle(x-7,-10,14,130);c.fill();wrect(c,x-66,y-215,132,360,34);c.set_source_rgb(.035,.038,.052);c.fill_preserve();c.set_line_width(4);c.set_source_rgba(.5,.56,.7,.4);c.stroke()
    for i,col in enumerate((RED,(.20,.13,.05),(.05,.15,.09))): c.set_source_rgb(*col);c.arc(x,y-145+i*110,42,0,7);c.fill()
    k=.95+.05*math.sin(t*2);glow(c,x,y-145,620,RED,.55*k);glow(c,x,y-145,110,(1,.55,.35),.6);rain(c,t,0,60,W,720,1.5)
    # frame of the windscreen, dashboard, mirror
    c.set_source_rgb(.016,.018,.027);c.set_line_width(80);c.move_to(-20,860);c.curve_to(20,300,60,60,150,-20);c.stroke();c.move_to(1100,860);c.curve_to(1060,300,1020,60,930,-20);c.stroke();c.rectangle(0,0,W,60);c.fill()
    c.new_path();c.move_to(0,800);c.curve_to(300,745,780,745,W,800);c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source_rgb(.030,.030,.042);c.fill();c.set_source_rgba(*RED,.35);c.set_line_width(4);c.move_to(0,800);c.curve_to(300,745,780,745,W,800);c.stroke();glow(c,300,850,230,AM,.35)
    c.set_source_rgb(.016,.018,.027);c.set_line_width(26);c.arc(300,860,150,3.3,6.1);c.stroke()
    def seat(x,l,col):
        wrect(c,x-92,730,184,130,44);c.set_source_rgb(.050+.10*l,.044+.060*l,.052+.03*l);c.fill_preserve();c.set_line_width(5);c.set_source_rgba(*col,.35+.6*l);c.stroke()
        for d in(-36,36): c.set_source_rgb(.10,.10,.12);c.rectangle(x+d-6,858,12,40);c.fill()
        c.new_path();c.move_to(x-170,2000);c.line_to(x-172,1400);c.curve_to(x-185,1050,x-175,890,x-110,890);c.line_to(x+110,890);c.curve_to(x+175,890,x+185,1050,x+172,1400);c.line_to(x+170,2000);c.close_path();c.set_source_rgb(.045+.11*l,.040+.065*l,.048+.03*l);c.fill_preserve();c.set_source_rgba(*col,.30+.6*l);c.stroke()
    if e>0: glow(c,800,960,430,AM,.55*e)
    seat(800,e,AM);j=3*math.sin(t*1.4)
    backfig(c,285,690+j,1.18,1,(1,.42,.22));seat(285,0,RED)
SC['redlight']=redlight
