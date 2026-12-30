def arm(c,pts,w,lit=.8,hand=1):
    c.set_line_cap(1);c.set_line_join(1)
    for col,lw,dy in(((.014,.016,.024),w,0),((.52*lit,.35*lit,.17*lit),w*.14,-w*.38)):
        c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(pts[0][0],pts[0][1]+dy);[c.line_to(x,y+dy) for x,y in pts[1:]];c.stroke()
    if hand:
        (x0,y0),(x,y)=pts[-2:];a=math.atan2(y-y0,x-x0);c.save();c.translate(x,y);c.rotate(a);c.set_source_rgb(.80,.55,.33);wrect(c,-6,-w*.42,w*1.05,w*.8,w*.36);c.fill();c.set_line_width(w*.24);c.move_to(w*.25,-w*.28);c.line_to(w*.75,-w*.55);c.stroke();c.restore()
def lamp(c,x,y,b,w,a=.40):
    c.set_source_rgb(.02,.02,.028);c.set_line_width(5);c.move_to(x,0);c.line_to(x,y-40);c.stroke();cone(c,x,y+4,58,x,b,w,a,(1,.80,.50));glow(c,x,y+6,230,(1,.84,.56),.9);c.new_path();c.move_to(x-34,y-54);c.line_to(x+34,y-54);c.line_to(x+92,y);c.line_to(x-92,y);c.close_path();c.set_source_rgb(.03,.028,.035);c.fill()
def table(c,b,k=1):
    q=C.LinearGradient(0,b,0,b+300);q.add_color_stop_rgb(0,.56*k,.35*k,.185*k);q.add_color_stop_rgb(.35,.25*k,.155*k,.092*k);q.add_color_stop_rgb(1,.022,.02,.026);c.set_source(q);c.rectangle(-200,b,W+400,H-b);c.fill();c.set_source_rgba(1,.82,.52,.6*k);c.rectangle(-200,b,W+400,4);c.fill()
def oval(c,x,y,rx,ry,col,a=1):
    c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*col,a);c.fill()
def bubble(c,x,y,s,a,warm=1,tail=1,size=62):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+76;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.56,.62,.74)));c.fill();c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*50,y+h*.42);c.line_to(x+tail*64,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
def bill(c,u,t,p,at):   # the bill comes. they reach with money; your hand is faster, and takes it
    bg(c,540,560,(.46,.29,.16),.85);b=960;lamp(c,540,270,b+80,430)
    g=ss(.45,1.15,u);k=ss(1.15,1.9,u)
    for x,f,yy in((205,1,470),(875,-1,470)): y=yy+3*math.sin(t*1.3+f);head(c,x,y,340,f);c.set_source_rgb(*INK);c.fill();rim(c,x,y,340,f,1)
    table(c,b)
    bx=560-230*k;by=b+92
    oval(c,bx,by+16,150,36,(0,0,0),.35);oval(c,bx,by,142,34,(.93,.82,.64));oval(c,bx,by-3,112,25,(.70,.50,.30))
    c.save();c.translate(bx,by-14);c.rotate(-.06);c.new_path();c.move_to(-58,8);c.line_to(62,8);c.line_to(46,-128);c.line_to(-46,-128);c.close_path();c.set_source_rgb(.99,.95,.86);c.fill();c.set_source_rgba(.25,.17,.12,.75);c.set_line_width(5)
    for i in range(4): c.move_to(-32,-104+i*22);c.line_to(8,-104+i*22);c.move_to(22,-104+i*22);c.line_to(36,-104+i*22);c.stroke()
    c.set_line_width(8);c.move_to(-34,-10);c.line_to(40,-10);c.stroke();c.restore()
    hx=790-85*min(1,u/.5)*(1-ss(1.2,1.9,u))+45*ss(1.3,2.3,u);hy=b+40
    c.save();c.translate(hx-46,hy+4);c.rotate(.10);c.set_source_rgb(.55,.66,.42);c.rectangle(-92,-34,130,66);c.fill();c.set_source_rgba(.15,.22,.10,.8);c.set_line_width(4);c.rectangle(-84,-26,114,50);c.stroke();c.arc(-27,-1,15,0,7);c.stroke();c.restore()
    arm(c,[(1130,b-60),(960,b+66),(hx+34,hy)],78,.9)
    lx=-60+510*g-218*k;arm(c,[(-60,b-40),(20+90*g-60*k,b+90),(lx,b+44+90*(1-g))],78,.9)
SC['bill']=bill
def cakes(c,x,y,lit,t,n=7):
    oval(c,x,y+4,170,30,(.88,.78,.62));q=C.LinearGradient(x-130,0,x+130,0);q.add_color_stop_rgb(0,.60,.36,.24);q.add_color_stop_rgb(.5,.97,.80,.62);q.add_color_stop_rgb(1,.52,.30,.20);c.set_source(q);c.rectangle(x-130,y-96,260,96);c.fill();oval(c,x,y,130,20,(.62,.40,.27));oval(c,x,y-96,130,24,(1,.92,.80));c.set_source_rgb(.72,.24,.16);c.set_line_width(12);c.move_to(x-130,y-46);c.curve_to(x-60,y-24,x+60,y-24,x+130,y-46);c.stroke()
    for i in range(n):
        X=x-96+i*192/(n-1);Y=y-92+8*math.sin(i/(n-1)*3.14);c.set_source_rgb(.98,.88,.70);c.rectangle(X-5,Y-50,10,52);c.fill()
        if lit>.02: flame(c,X,Y-52,26,t+i,lit)
        else:
            z=(t*.5+i*.13)%1;c.set_source_rgba(.75,.75,.80,.25*(1-z));c.set_line_width(4);c.move_to(X,Y-56-z*40);c.curve_to(X+12,Y-80-z*50,X-12,Y-100-z*50,X+4,Y-120-z*50);c.stroke()
def cake(c,u,t,p,at):   # you bring the cake, all lit. line 1: they ask about yours, and it goes dark
    e=at(1);v=1-.72*ss(e+1.5,e+2.2,u);fl=1-ss(e+1.5,e+2.0,u);bg(c,560,640,(.40,.25,.15),.45+.4*v);b=1010
    g=ss(-.4,1.3,u);cx=470+90*g;glow(c,cx,b-150,640,AM,.65*v)
    for x,s in((960,215),(760,195)): y=b-245-s*.5+(4*math.sin(t*2+x));head(c,x,y,s*1.25,-1);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s*1.25,-1,.25+.75*v)
    y=420;head(c,210+30*g,y,400,1);c.set_source_rgb(*INK);c.fill();rim(c,210+30*g,y,400,1,.3+.8*v)
    table(c,b,.35+.65*v);cakes(c,cx,b+54,fl,t);arm(c,[(60,b-60),(170+40*g,b+104),(cx-150,b+58)],70,.3+.6*v)
    bubble(c,770,470,'and yours?',ss(e+.1,e+.5,u),1,1,72);bubble(c,330,300,'oh, nothing.',ss(e+1.75,e+2.15,u),0,-1,72)
SC['cake']=cake
def wig(c,x,y,s,f,a,tail=1):   # a head of the 1730s: rolled curls over the ear, a ribbon and a tail
    head(c,x,y,s,f);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s,f,a)
    w=(.60,.53,.45);d=(.30,.25,.22)
    c.new_path();c.move_to(x+f*.24*s,y+.08*s);c.curve_to(x+f*.10*s,y-.06*s,x-f*.30*s,y-.08*s,x-f*.46*s,y+.20*s);c.curve_to(x-f*.56*s,y+.50*s,x-f*.46*s,y+.78*s,x-f*.32*s,y+.92*s);c.line_to(x-f*.12*s,y+.88*s);c.curve_to(x-f*.02*s,y+.60*s,x+f*.02*s,y+.36*s,x+f*.24*s,y+.08*s);c.close_path()
    q=C.LinearGradient(x+f*.25*s,0,x-f*.55*s,0);q.add_color_stop_rgb(0,*(z*(.55+.6*a) for z in w));q.add_color_stop_rgb(1,*(z*.55 for z in d));c.set_source(q);c.fill()
    c.set_line_width(s*.012);c.set_source_rgba(.10,.08,.08,.5)
    for i in range(4): c.move_to(x+f*(.17-.05*i)*s,y+(.06+.02*i)*s);c.curve_to(x-f*(.05+.06*i)*s,y+(.02+.05*i)*s,x-f*(.25+.03*i)*s,y+(.1+.08*i)*s,x-f*(.33+.02*i)*s,y+(.42+.08*i)*s);c.stroke()
    for i in range(3):
        X,Y=x-f*(.10+.02*i)*s,y+(.56+.135*i)*s;c.save();c.translate(X,Y);c.rotate(-f*.12);wrect(c,-.13*s,-.06*s,.26*s,.12*s,.06*s);c.restore();c.set_source_rgb(*(z*(.45+.55*a) for z in w));c.fill_preserve();c.set_source_rgba(.10,.08,.08,.7);c.set_line_width(s*.012);c.stroke();c.arc(X+f*.09*s,Y,.03*s,0,7);c.stroke()
    if tail:
        X,Y=x-f*.36*s,y+.92*s;c.set_source_rgb(*(z*.6 for z in w));c.new_path();c.move_to(X-.05*s,Y);c.curve_to(X-f*.12*s-.05*s,Y+.2*s,X-f*.08*s,Y+.35*s,X-f*.10*s,Y+.48*s);c.curve_to(X+.05*s,Y+.35*s,X+.06*s,Y+.2*s,X+.05*s,Y);c.close_path();c.fill()
        c.set_source_rgb(.55,.17,.10);c.new_path();c.move_to(X,Y);c.line_to(X-.11*s,Y-.06*s);c.line_to(X-.11*s,Y+.07*s);c.close_path();c.move_to(X,Y);c.line_to(X+.11*s,Y-.06*s);c.line_to(X+.11*s,Y+.07*s);c.close_path();c.fill()
def hall(c,t):   # tall panelled room with night windows
    bg(c,540,560,(.34,.22,.13),.75)
    for x in(180,540,900):
        c.set_source_rgb(.06,.095,.165);c.rectangle(x-88,150,176,400);c.fill();glow(c,x,330,220,(.25,.36,.58),.30);c.set_source_rgb(.13,.085,.06);c.set_line_width(12);c.rectangle(x-88,150,176,400);c.stroke();c.set_line_width(6)
        for i in range(1,4): c.move_to(x-88,150+i*100);c.line_to(x+88,150+i*100)
        c.move_to(x,150);c.line_to(x,550);c.stroke()
    c.set_source_rgba(.10,.065,.05,.8);c.rectangle(0,640,W,14);c.fill()
def rival(c,u,t,p,at):   # two men of the 1730s, back to back. met=1: they turn, and speak
    hall(c,t);m=p.get('met');b=1080
    if not m:
        d=30+36*ss(.3,3.5,u);wig(c,330-d,440,480,-1,.75);wig(c,750+d,440,480,1,.75)
        c.set_source_rgba(.01,.012,.02,.35);c.rectangle(530,0,20,0);c.fill()
    else:
        glow(c,540,700,760,AM,.55*ss(.2,1.6,u));e=at(0);d=36*ss(.2,2.2,u);y=440+3*math.sin(t*1.7);wig(c,170+d,440,480,1,1);wig(c,910-d,y,480,-1,1)
        z=ss(e+1.35,e+1.8,u);bubble(c,640,300,' … ',z,1,1,92)
    table(c,b,.7)
    for x in((540,) if m else (540,)): candle(c,x,b+40,150,50,t)
SC['rival']=rival
def tome(c,x,y,s,a=0):   # a thick old leather book lying flat, seen a little from above
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.set_source_rgba(0,0,0,.4);c.rectangle(-150,-180,330,400);c.fill()
    c.set_source_rgb(.90,.79,.58);c.rectangle(-146,-196,316,404);c.fill();c.set_source_rgba(.45,.32,.18,.7);c.set_line_width(2)
    for i in range(5): c.move_to(168-i*4,-190);c.line_to(168-i*4,206-i*2);c.move_to(-140,206-i*4);c.line_to(168,206-i*4);c.stroke()
    q=C.LinearGradient(-160,-200,160,200);q.add_color_stop_rgb(0,.62,.25,.13);q.add_color_stop_rgb(1,.30,.10,.06);c.set_source(q);wrect(c,-160,-206,312,396,10);c.fill();c.set_source_rgb(.24,.08,.05);c.rectangle(-160,-206,40,396);c.fill()
    c.set_source_rgb(.90,.66,.30);c.set_line_width(5);wrect(c,-100,-184,230,352,6);c.stroke();c.set_line_width(2.5);wrect(c,-86,-170,202,324,4);c.stroke()
    c.save();c.translate(15,-8);c.rotate(.785);c.rectangle(-42,-42,84,84);c.set_line_width(5);c.stroke();c.restore();c.arc(15,-8,20,0,7);c.fill()
    for yy in(-150,-60,40,130): c.rectangle(-160,yy,40,7);c.fill()
    c.restore()
def book(c,u,t,p,at):   # a desk from above. the book slides in; at line 1 it goes back, with a note on top
    c.set_source_rgb(.03,.025,.03);c.paint();q=C.LinearGradient(0,0,0,1400);q.add_color_stop_rgb(0,.17,.105,.065);q.add_color_stop_rgb(.5,.36,.22,.125);q.add_color_stop_rgb(1,.05,.034,.034);c.set_source(q);c.paint();c.set_line_width(3)
    for i in range(10): y=60+i*140;c.set_source_rgba(0,0,0,.25);c.move_to(-20,y);c.curve_to(300,y-14,700,y+18,1100,y-4);c.stroke()
    glow(c,820,330,900,(1,.76,.42),.55)
    # his letter
    e=at(0);f=at(1);out=ss(f-.2,f+.4,u)
    c.save();c.translate(300-520*out,640);c.rotate(-.10);c.set_source_rgba(0,0,0,.35);c.rectangle(-196,-250,420,560);c.fill();c.set_source_rgb(.96,.88,.72);c.rectangle(-210,-270,420,560);c.fill();c.set_source_rgba(.16,.10,.08,.85);c.set_line_width(4);r=random.Random(3)
    for i in range(8):
        w=330 if i<7 else 150;n=int(w/9*ss(.05+i*.22,.35+i*.22,u))
        for k in range(n):
            x=-165+k*9
            if r.random()<.0: continue
            if (k*5+i*2)%8==6 or (k+i*3)%11==4: continue
            c.move_to(x,-200+i*52);c.curve_to(x+3,-200+i*52-(16 if (k*7+i*3)%5 else 32),x+6,-200+i*52+8,x+9,-200+i*52)
        c.stroke()
    c.restore()
    g=ss(e+1.6,e+2.5,u);h=ss(f+1.9,f+2.9,u);X=1500-790*g;Y=690
    X+=ss(f-.1,f+.7,u)*(-170)+0*h
    tome(c,X,Y,1.12,.07)
    n=ss(f+1.1,f+1.7,u)
    if n>0:
        c.save();c.translate(X+16,Y+10+(1-n)*-560);c.rotate(-.05);c.set_source_rgba(0,0,0,.35);c.rectangle(-140,-82,300,190);c.fill();c.set_source_rgb(.98,.91,.76);c.rectangle(-150,-95,300,190);c.fill();txt(c,'Thank you',0,16,62,(.20,.11,.07),1,'Wise Ital');c.restore()
    candle(c,935,330,120,64,t)
SC['book']=book
def kitchen(c,t,k=1):
    bg(c,430,560,(.44,.28,.16),.85*k);c.set_source_rgb(.10,.065,.05);c.rectangle(90,330,500,14);c.fill()
    for i,x in enumerate((130,215,300,400,490)):
        c.set_source_rgb(*((.50,.31,.18),(.62,.44,.28),(.36,.24,.17))[i%3]);wrect(c,x,330-(70+18*(i%2)),62,70+18*(i%2),8);c.fill()
def steam(c,x,y,t,a=1):
    for i in range(3):
        c.set_source_rgba(.95,.88,.78,.16*a);c.set_line_width(9);c.set_line_cap(1);X=x-34+i*34;z=math.sin(t*1.3+i);c.move_to(X,y);c.curve_to(X+18*z,y-50,X-18*z,y-90,X+10*z,y-140);c.stroke()
def guest(c,u,t,p,at):   # you, at the stove, busy; they stand by the door with empty hands. line 1: the light by them sinks
    kitchen(c,t);b=1085;v=ss(at(1)-.2,at(1)+1,u)
    c.set_source_rgb(.10,.13,.20);c.rectangle(810,330,230,b-330);c.fill();c.set_source_rgb(.05,.04,.045);c.set_line_width(16);c.rectangle(810,330,230,b-330);c.stroke()
    lamp(c,330,250,b,330,.42);floor(c,b,.7);pool(c,330,b+20,430,.6)
    c.set_source_rgb(.16,.10,.075);c.rectangle(60,b-250,330,250);c.fill();c.set_source_rgb(.62,.41,.24);c.rectangle(48,b-262,356,16);c.fill()
    c.set_source_rgb(.34,.35,.38);wrect(c,120,b-350,170,90,14);c.fill();c.set_source_rgb(.62,.60,.58);c.rectangle(112,b-356,186,12);c.fill();steam(c,205,b-366,t)
    person(c,465,b+30,640,-1,0,-.95);arm(c,[(452,b-385),(385,b-290+6*math.sin(t*4)),(300,b-352+8*math.sin(t*4))],44,.8)
    c.set_source_rgb(.75,.52,.30);c.set_line_width(9);c.move_to(302+0,b-372+8*math.sin(t*4));c.line_to(250,b-330);c.stroke()
    person(c,850,b+36,590,-1,.18*math.sin(t*.9),-.75*(1-.7*v))
    for s in(-1,1): arm(c,[(850+s*52,b-370),(850+s*66,b-290),(850+s*54,b-215)],34,.3*(1-.5*v),1)
SC['guest']=guest
def towel(c,u,t,p,at):   # the same kitchen, side by side at the sink. the towel goes across, and their side lights up
    v=ss(at(0)+1.0,at(0)+2.1,u);bg(c,540,560,(.44,.28,.16),.9)
    c.set_source_rgb(.055,.09,.16);c.rectangle(340,230,400,330);c.fill();r=random.Random(5)
    for i in range(24): c.set_source_rgba(.85,.9,1,.7*r.random());c.arc(350+r.random()*380,240+r.random()*300,2,0,7);c.fill()
    c.set_source_rgb(.30,.19,.11);c.set_line_width(18);c.rectangle(340,230,400,330);c.move_to(540,230);c.line_to(540,560);c.stroke()
    lamp(c,300,190,900,300,.36);glow(c,780,620,620,AM,.55*v);table(c,850,.9)
    c.set_source_rgb(.55,.56,.60);wrect(c,380,846,280,20,8);c.fill();c.set_line_width(16);c.set_source_rgb(.62,.62,.66);c.move_to(520,850);c.line_to(520,740);c.arc(552,740,32,3.14,6.28);c.line_to(584,764);c.stroke()
    for i in range(int(4)): oval(c,905,846-i*17,92,17,(.90-.05*(i%2),.80-.05*(i%2),.64))
    for x,s,a in((270,235,1),(800,215,v)):
        y=560+3*math.sin(t*1.1+x);bust(c,x,y,s);c.rectangle(x-s*.95,y+s*1.48,s*1.9,700);c.set_source_rgb(.016,.018,.028);c.fill()
        c.save();c.new_path();c.arc(x,y,s*.36,0,7);c.clip();c.new_path();c.arc(x,y,s*.36,0,7);c.set_line_width(9);c.set_source_rgba(*AM,.85*(.15+.85*a));c.stroke();c.restore()
        c.new_path();c.move_to(x-s*.95,y+s*1.5);c.curve_to(x-s*.9,y+s*.55,x-s*.3,y+s*.55,x,y+s*.5);c.curve_to(x+s*.3,y+s*.55,x+s*.9,y+s*.55,x+s*.95,y+s*1.5);c.set_line_width(5);c.set_source_rgba(*AM,.7*(.15+.85*a));c.stroke()
    g=ss(at(0)+.5,at(0)+1.6,u);hx=455+75*g;hy=960-50*g;gx=690-90*g+0;arm(c,[(470-10,1110),(hx-20,1040),(hx,hy)],58,.9);arm(c,[(640,1110),(gx+24,1040),(gx,hy+4)],56,.3+.6*v)
    X=hx+20;c.new_path();c.move_to(X-46,hy-20);c.curve_to(X,hy-40,X+30,hy-38,X+62,hy-18);c.curve_to(X+74+5*math.sin(t*2),hy+70,X+58,hy+130,X+66+6*math.sin(t*2),hy+190);c.line_to(X-38+6*math.sin(t*2),hy+196);c.curve_to(X-54,hy+120,X-36,hy+60,X-46,hy-20);c.close_path();c.set_source_rgb(.97,.90,.78);c.fill_preserve();c.save();c.clip();c.set_source_rgb(.78,.32,.18);c.rectangle(X-90,hy+130,200,12);c.rectangle(X-90,hy+154,200,12);c.fill();c.restore()
SC['towel']=towel
