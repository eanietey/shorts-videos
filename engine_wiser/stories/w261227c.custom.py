def cloud(c,x,y,s,a,size=60,d=1,warm=1):   # a thought nobody hears
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+66;h=size*1.6;col=(.97,.84,.62) if warm else (.60,.68,.84)
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.49);c.set_source_rgb(*col);c.fill()
    for i,(q,r) in enumerate(((.72,.15),(1.02,.09))): c.new_path();c.arc(x+d*(12+i*12),y+h*q,h*r,0,7);c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.06),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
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
def nd(u,ph,sp=1.9): return max(0,math.sin(u*sp*2+ph))**2
def lampb(c,x,y,w,a=1):
    c.set_source_rgb(.02,.02,.028);c.set_line_width(5);c.move_to(x,0);c.line_to(x,y-50);c.stroke();cone(c,x,y,w*.7,x,1130,w*3.2,.30*a,(1,.80,.50));glow(c,x,y+4,w*2.4,(1,.83,.56),.85*a);c.set_source_rgb(.03,.028,.036);c.new_path();c.move_to(x-w*.35,y-50);c.line_to(x+w*.35,y-50);c.line_to(x+w,y);c.line_to(x-w,y);c.close_path();c.fill()
def desk(c,b):
    q=C.LinearGradient(0,b,0,b+300);q.add_color_stop_rgb(0,.52,.32,.17);q.add_color_stop_rgb(.3,.24,.15,.09);q.add_color_stop_rgb(1,.022,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgba(1,.82,.52,.6);c.rectangle(0,b,W,4);c.fill()
ROW=((190,560,170),(420,530,160),(660,530,160),(890,560,170))
def room_(c,t,u,k,a=1,mid=1,cold=0):
    bg(c,540,560,(.46,.29,.17),.85)
    lampb(c,540,250,92,a)
    for i,(x,y,s) in enumerate(ROW): face(c,x,y+70,s,nd(u,i*1.1)*k,.62*a,(.050,.036,.040),(540-x)/400*.0)
    if mid: face(c,540,680,280,nd(u,-.2)*k,1*a,cold=cold)
def nod(c,u,t,p,at):   # a meeting: five calm faces nodding, and what is going on behind yours
    v=ss(at(1)-.2,at(1)+.6,u);room_(c,t,u,1);c.set_source_rgba(.02,.018,.026,.0);desk(c,1030)
    for x in(250,540,830): c.save();c.translate(x,1090);c.transform(C.Matrix(1,0,-.18,.42,0,0));c.set_source_rgb(.86,.76,.60);c.rectangle(-70,-70,140,130);c.fill();c.restore()
    cloud(c,560,400,'…what?',ss(.25,.55,u),96,-1)
SC['nod']=nod
def ajar(c,u,t,p,at):   # one door with help behind it; a row of people with the same page. nobody gets up. line 1: what you think of the others
    bg(c,540,480,(.13,.17,.28),.95);b=880;floor(c,b,.5)
    glow(c,820,560,520,AM,.55);c.set_source_rgb(1,.84,.55);c.rectangle(730,300,200,b-300);c.fill();c.set_source_rgb(.16,.105,.075);c.new_path();c.move_to(780,300);c.line_to(930,300);c.line_to(930,b);c.line_to(780,b+34);c.close_path();c.fill();c.set_source_rgb(.85,.62,.32);c.arc(806,610,9,0,7);c.fill()
    c.set_source_rgb(.07,.055,.055);c.set_line_width(18);c.rectangle(722,292,216,b-292);c.stroke()
    q=C.LinearGradient(0,b,0,1130);q.add_color_stop_rgba(0,1,.80,.48,.55);q.add_color_stop_rgba(1,1,.8,.48,0);c.set_source(q);c.new_path();c.move_to(730,b);c.line_to(782,b);c.line_to(690,1130);c.line_to(520,1130);c.close_path();c.fill()
    txt(c,'questions?',830,266,48,(1,.86,.62),.9,'Wise Ital')
    v=ss(at(1)-.1,at(1)+.6,u);g=ss(at(1)+1.9,at(1)+2.6,u)
    for i,x in enumerate((180,385,590)):
        y=560+5*math.sin(t*1.1+i);me=(i==0);f=1
        head(c,x,y,175,f);c.set_source_rgb(*INK);c.fill();rim(c,x,y,175,f,1 if me else .75)
    for i,x in enumerate((180,385,590)):
        me=(i==0);c.save();c.translate(x+62,985);c.rotate(-.10);c.set_source_rgb(.92,.82,.64);c.rectangle(-62,-76,124,150);c.fill();c.set_source_rgba(.2,.14,.1,.6)
        for j in range(6): c.rectangle(-46,-56+j*21,92-(j%3)*18,6);c.fill()
        c.restore()
        if me: cloud(c,x+5,470,'what?',ss(.4,.9,u),54,-1)
        else: cloud(c,x+5,470,'clear.',g,54,-1,0)
SC['ajar']=ajar
def pram(c,x,b,s,f,t):
    c.save();c.translate(x,b);c.scale(s*f,s);c.set_source_rgb(.05,.045,.06)
    c.new_path();c.move_to(-95,-150);c.line_to(95,-150);c.curve_to(90,-70,40,-55,0,-55);c.curve_to(-40,-55,-90,-70,-95,-150);c.close_path();c.fill();c.new_path();c.move_to(10,-150);c.line_to(95,-150);c.curve_to(95,-235,40,-250,0,-245);c.close_path();c.set_source_rgb(.50,.32,.18);c.fill()
    c.set_source_rgb(.03,.03,.04);c.set_line_width(9);c.set_line_cap(1);c.move_to(-90,-145);c.line_to(-150,-205);c.stroke();c.move_to(-50,-65);c.line_to(50,-20);c.move_to(50,-65);c.line_to(-50,-20);c.stroke()
    for X in(-60,60): c.new_path();c.arc(X,-24,25,0,7);c.stroke()
    c.restore()
def prams(c,u,t,p,at):   # two tired parents pass each other under a street lamp and nod
    bg(c,540,560,(.14,.20,.36),1);b=1060;r=random.Random(5)
    for i in range(9): x=i*135-20;h=230+r.random()*240;c.set_source_rgb(.035,.044,.070);c.rectangle(x,b-h,125,h);c.fill();c.set_source_rgba(1,.76,.42,.55);[(c.rectangle(x+22+(j%2)*46,b-h+34+(j//2)*66,30,38),c.fill()) for j in range(6) if r.random()<.35]
    c.set_source_rgb(.018,.02,.03);c.rectangle(533,240,14,b-240);c.fill();cone(c,540,262,34,540,b+10,430,.44,(1,.80,.50));glow(c,540,254,290,(1,.86,.6),1)
    floor(c,b,.7);pool(c,540,b+20,480,.65);v=min(u,2.2)/2.2;v=v*(2-v)
    for x,f,q in((70+95*v,1,0),(1010-95*v,-1,1)):
        n=nd(u,-2.4+q*.3,1.2);person(c,x,b+30,620,f,math.sin(u*5+q)*.55*(1-v),.95*f);pram(c,x+f*200,b+36,1.12,f,t)
    cloud(c,330,345,'is this normal?',ss(1.0,1.5,u),56,-1);cloud(c,760,440,'is this normal?',ss(1.7,2.2,u),56,1)
SC['prams']=prams
def party(c,u,t,p,at):   # friends with glasses by a bright window, all very sure
    bg(c,540,520,(.52,.32,.18),.95);r=random.Random(8)
    c.set_source_rgb(.06,.085,.15);c.rectangle(150,190,780,520);c.fill()
    for i in range(30): glow(c,160+r.random()*760,470+r.random()*230,14+r.random()*22,(1,.76,.44),.6+.15*math.sin(t+i))
    c.set_source_rgb(.10,.07,.055);c.set_line_width(18);c.rectangle(150,190,780,520);c.move_to(540,190);c.line_to(540,710);c.stroke()
    for x in(290,790): glow(c,x,215,260,(1,.82,.52),.5)
    for i,(x,y,s) in enumerate(((225,560,215),(540,525,225),(855,560,215))):
        face(c,x,y,s,nd(u,i*1.6,1.3)*.6,.9,look=(-1,0,1)[i]*-.7)
    for i,x in enumerate((330,650,960)):
        Y=930-34*ss(.2+.2*i,1.0+.2*i,u)-6*math.sin(t*1.3+i);c.set_source_rgba(1,.90,.70,.50);c.new_path();c.move_to(x-38,Y-80);c.line_to(x+38,Y-80);c.line_to(x+27,Y+60);c.line_to(x-27,Y+60);c.close_path();c.fill();c.set_source_rgba(.95,.60,.22,1);c.new_path();c.move_to(x-34,Y-30);c.line_to(x+34,Y-30);c.line_to(x+27,Y+60);c.line_to(x-27,Y+60);c.close_path();c.fill();glow(c,x,Y,110,AM,.4)
        c.set_source_rgb(.03,.026,.034);c.set_line_cap(1);c.set_line_width(70);c.move_to(x+70,1130);c.line_to(x+16,Y+62);c.stroke();c.set_line_width(20)
        for k in range(4): c.set_source_rgb(.03,.026,.034);c.move_to(x+36,Y+6+k*19);c.line_to(x-30,Y+10+k*19);c.stroke();c.set_source_rgba(1,.70,.38,.35);c.set_line_width(3);c.move_to(x+34,Y-3+k*19);c.line_to(x-30,Y+1+k*19);c.stroke();c.set_line_width(20)
    desk(c,1035)
SC['party']=party
def seen(c,u,t,p,at):   # the same meeting from their side: one of them, lost, turns to look at you. and you nod
    e=at(0)+1.9;bg(c,540,560,(.46,.29,.17),.85);lampb(c,760,250,92,1)
    face(c,770,560,300,nd(max(0,u-e),0,1.7)*(u>e),1.05,hair=0);desk(c,1030)
    x,y,s=240,430,470;head(c,x,y,s,1);c.set_source_rgb(*INK);c.fill();c.save();head(c,x,y,s,1);c.clip();glow(c,x-10,y+210,250,(.35,.52,.90),.55);c.restore();rim(c,x,y,s,1,1)
    cloud(c,300,330,'only me?',ss(.3,.8,u),78,-1)
SC['seen']=seen
def hand(c,u,t,p,at):   # one hand goes up; then every head carries the same question, and shoulders drop
    e=.95;h=ss(e-.5,e+.2,u);g=at(0)+2.7;bg(c,540,560,(.46,.29,.17),.85+.15*ss(g,g+1,u));lampb(c,540,250,92,1+.35*ss(g,g+1,u))
    k=ss(g,g+.8,u);z=16*k
    for i,(x,y,s) in enumerate(ROW): face(c,x,y+110+z,s,0,.62+.35*k,(.050,.036,.040),(540-x)/350)
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_join(1);c.set_line_width(60);Y=1010-560*h;c.move_to(770,1040);c.line_to(792,1040-250*h);c.line_to(770,Y+60);c.stroke()
    c.set_line_width(17)
    for i,a in enumerate((-.42,-.16,.08,.32)): L=(74,88,86,70)[i];c.move_to(770+a*50,Y+36);c.line_to(770+a*50+math.sin(a)*L,Y+36-math.cos(a)*L);c.stroke()
    c.move_to(752,Y+66);c.line_to(712,Y+24);c.stroke()
    face(c,540,720+z,280,0,1)
    desk(c,1030)
    cloud(c,480,385,'sorry, I’m lost',ss(e-.1,e+.3,u)*(1-ss(g-.4,g,u)),70,1)
    for i,(x,y,w) in enumerate(((165,500,'me too'),(400,415,'same'),(935,500,'me too'))): cloud(c,x,y,w,ss(g+i*.25,g+.4+i*.25,u),56,1)
SC['hand']=hand
