def lampk(c,x,y,a):   # hanging kitchen lamp, a = how alive it is
    c.set_source_rgb(.03,.032,.045);c.set_line_width(5);c.move_to(x,0);c.line_to(x,y-56);c.stroke()
    if a>0: cone(c,x,y,60,x,1010,360,.42*a);glow(c,x,y+4,210,(1,.83,.56),.9*a)
    c.new_path();c.move_to(x-38,y-58);c.line_to(x+38,y-58);c.line_to(x+84,y+2);c.line_to(x-84,y+2);c.close_path();c.set_source_rgb(.05,.043,.05);c.fill()
def backfig(c,x,y,k,lit,col=AM):   # someone standing with their back to us
    c.save();c.translate(x,y);c.scale(k,k)
    def body(): c.new_path();c.move_to(-118,560);c.curve_to(-128,330,-140,170,-104,78);c.curve_to(-74,30,-24,34,-20,4);c.line_to(20,4);c.curve_to(24,34,74,30,104,78);c.curve_to(140,170,128,330,118,560);c.close_path()
    body();c.set_source_rgb(*INK);c.fill();c.save();c.translate(0,-58);c.scale(62,78);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*INK);c.fill()
    if lit>0:
        c.set_line_width(5);c.set_line_cap(1);c.set_source_rgba(*col,.9*lit);c.save();c.translate(0,-58);c.scale(62,78);c.arc(0,0,1,3.6,5.82);c.restore();c.stroke()
        for e in(-1,1): q=C.LinearGradient(0,20,0,260);q.add_color_stop_rgba(0,*col,.9*lit);q.add_color_stop_rgba(1,*col,0);c.set_source(q);c.move_to(e*26,27);c.curve_to(e*60,36,e*92,50,e*108,88);c.curve_to(e*130,150,e*132,200,e*130,260);c.stroke()
    c.restore()
def sorry(c,u,t,p,at):   # a kitchen: one says a word that hangs in the air; the other never turns round, and the lamp over them goes out
    v=ss(.6,.95,u);fl=1-v*(1-.35*(math.sin(u*60)>0)*(u<1.0));bg(c,300,560,(.13,.13,.18),.9);glow(c,230,640,760,AM,.62);glow(c,820,600,600,(.16,.25,.44),.6*v)
    lampk(c,800,250,1.15*fl);glow(c,800,520,520,AM,.45*fl)
    backfig(c,800,470,1.45,1.0*fl+.45*v,tuple(a+(e-a)*v for a,e in zip(AM,(.42,.56,.88))))
    x,y=215,470+4*math.sin(t*1.3);head(c,x,y,400,1);c.set_source_rgb(*INK);c.fill();rim(c,x,y,400,1,1.15)
    a=(1-.75*ss(2.4,4.0,u));txt(c,'sorry',498,560-7*u,92,(1,.88,.66),a,'Wise Ital')
    q=C.LinearGradient(0,1080,0,1330);q.add_color_stop_rgba(0,.022,.022,.030,0);q.add_color_stop_rgba(1,.022,.022,.030,1);c.set_source(q);c.rectangle(0,1080,W,H-1080);c.fill()
SC['sorry']=sorry
def cup(c,x,y,s,col):
    c.new_path();c.move_to(x-s,y-1.5*s);c.line_to(x+s,y-1.5*s);c.curve_to(x+.95*s,y-.3*s,x+.6*s,y,x+.4*s,y);c.line_to(x-.4*s,y);c.curve_to(x-.6*s,y,x-.95*s,y-.3*s,x-s,y-1.5*s);c.close_path();c.set_source_rgb(*col);c.fill();c.set_line_width(s*.2);c.arc(x+1.12*s,y-.95*s,.36*s,0,7);c.stroke()
def cupdown(c,u,t,p,at):   # a cup is put down on the counter, very slowly, by someone who will not look round
    bg(c,540,560,(.10,.13,.21),.9);lampk(c,540,250,.75);b=930;glow(c,540,700,700,AM,.35)
    backfig(c,330,470,1.35,.8)
    q=C.LinearGradient(0,b,0,1240);q.add_color_stop_rgb(0,.50,.31,.17);q.add_color_stop_rgb(.06,.24,.15,.095);q.add_color_stop_rgb(1,.02,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    a=at(p.get('put',1));v=ss(a-.1,a+2.1,u);y=790+(b+36-790)*v;x=735
    pool(c,x,b+40,40+110*v,.0);c.save();c.translate(x,b+40);c.scale(1,.2);c.arc(0,0,60+30*v,0,7);c.restore();c.set_source_rgba(0,0,0,.25+.35*v);c.fill()
    r=ss(a+2.2,a+3.2,u);hx=x-74-170*r;hy=y-42-40*r   # the arm that lowers it, then lets go
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_join(1);c.set_line_width(56);c.move_to(462,620);c.line_to(560-60*r,790);c.line_to(hx,hy);c.stroke();c.set_source_rgba(*AM,.55);c.set_line_width(4);c.move_to(488,612);c.line_to(586-60*r,770);c.line_to(hx+8,hy-28);c.stroke()
    cup(c,x,y,52,(.95,.76,.50))
    c.set_source_rgb(*INK);c.set_line_width(26);c.move_to(hx,hy);c.line_to(hx+36*(1-r)+10,hy+4);c.stroke()
SC['cupdown']=cupdown
def ball(c,u,t,p,at):   # the ball game: two throw to each other and to you, then only to each other. p: stop=line
    c.set_source_rgb(.020,.026,.044);c.paint();glow(c,540,560,900,(.12,.20,.36),.8)
    wrect(c,120,220,840,860,40);c.set_source_rgb(.045,.06,.095);c.fill_preserve();c.set_line_width(8);c.set_source_rgba(.45,.58,.82,.5);c.stroke();glow(c,540,560,430,(.30,.45,.75),.25)
    P3=((290,470),(790,470),(540,880));st=at(p['stop'])-.2;T0=.78
    n=int(u/T0);k=(u/T0)%1;before=[0,2,1,2,0,1,2,0,2,1];s0=int(st/T0)
    def who(i):
        if i<=s0: return (0,1,2)[i%3]
        j=(0,1,2)[s0%3];j=0 if j==2 else j
        return j if (i-s0)%2==0 else 1-j
    A,B=P3[who(n)],P3[who(n+1)]
    v=ss(.25,1,k);x=A[0]+(B[0]-A[0])*v;y=A[1]+(B[1]-A[1])*v-(110*math.sin(math.pi*v) if A!=B else 0)-50
    cold=ss(st+.6,st+2.4,u)
    for i,(px,py) in enumerate(P3):
        you=i==2;col=tuple(a+(e-a)*cold for a,e in zip((.93,.66,.31),(.30,.40,.60))) if you else (.62,.70,.86)
        glow(c,px,py,170,col,.35 if not you else .5*(1-.6*cold));c.set_source_rgb(*col);c.arc(px,py-34,44,0,7);c.fill();c.new_path();c.move_to(px-78,py+110);c.curve_to(px-76,py+24,px-40,py+18,px,py+18);c.curve_to(px+40,py+18,px+76,py+24,px+78,py+110);c.close_path();c.fill()
    txt(c,'YOU',540,1046,36,tuple(a+(e-a)*cold for a,e in zip((.96,.76,.46),(.62,.70,.86))),.95,'Wise Serif',track=6)
    glow(c,x,y-60,90,AM,.8);c.set_source_rgb(1,.84,.55);c.arc(x,y-60,24,0,7);c.fill()
SC['ball']=ball
def kitchen(c,u,t,p,at):   # two people in one kitchen, a long way apart: one at the table, one at the sink. p: note=line (a slip of paper lights up on the table)
    bg(c,300,600,(.10,.13,.22),.9);b=1040;n=ss(at(p['note'])+.1,at(p['note'])+1.0,u) if 'note' in p else 0;lampk(c,330,250,.85);floor(c,b,.4)
    c.set_source_rgb(.05,.075,.13);c.rectangle(720,300,230,270);c.fill();glow(c,835,430,190,(.26,.38,.62),.7);c.set_source_rgb(.09,.07,.065);c.set_line_width(13);c.rectangle(720,300,230,270);c.move_to(835,300);c.line_to(835,570);c.stroke()
    c.set_source_rgb(.10,.075,.062);c.rectangle(650,768,430,b-768);c.fill();c.set_source_rgb(.42,.27,.16);c.rectangle(640,756,440,16);c.fill()
    c.set_source_rgb(*INK);c.rectangle(772,890,52,b-884);c.rectangle(846,890,52,b-884);c.fill();backfig(c,835,480,.80,.75,tuple(a+(e-a)*n for a,e in zip((.45,.60,.92),AM)))
    chair(c,190,b+30,380,1,(.09,.058,.042))
    y=530+3*math.sin(t*1.2);head(c,215,y,170,1,False);c.set_source_rgb(*INK);c.fill();rim(c,215,y,170,1,1)
    c.set_source_rgb(*INK);c.new_path();c.move_to(172,y+215);c.curve_to(120,y+240,112,y+330,112,y+390);c.line_to(118,920);c.line_to(330,920);c.line_to(330,b+26);c.line_to(402,b+26);c.line_to(396,b+4);c.line_to(384,b);c.line_to(386,870);c.curve_to(384,846,350,844,276,842);c.curve_to(290,790,284,y+250,232,y+222);c.close_path();c.fill()
    c.set_source_rgb(.62,.40,.22);c.rectangle(330,800,270,18);c.fill();c.set_source_rgb(.05,.04,.045);c.rectangle(560,818,20,b-810);c.fill();c.rectangle(352,818,20,b-810);c.fill()
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_join(1);c.set_line_width(38);c.move_to(222,y+262);c.line_to(280,790);c.line_to(362,784);c.stroke()
    if n<1: cup(c,455,800,30,(.80,.60,.38))
    if n>0:
        glow(c,480,690,330,AM,.65*n);c.save();c.translate(480,660);c.rotate(-.05+.012*math.sin(t*1.4));c.scale(.7+.3*n,.7+.3*n);c.set_source_rgba(0,0,0,.35*n);c.rectangle(-162,-92,336,200);c.fill();c.set_source_rgba(1,.88,.66,n);c.rectangle(-168,-100,336,200);c.fill();txt(c,'Give me',0,-12,74,(.16,.08,.05),n,'Wise Ital');txt(c,'an hour.',0,64,74,(.16,.08,.05),n,'Wise Ital');c.restore()
SC['kitchen']=kitchen
def guess(c,u,t,p,at):   # a dark hall: the other one is a strip of light under a shut door, you stand outside it with the questions
    c.set_source_rgb(.020,.025,.042);c.paint();glow(c,540,620,900,(.12,.18,.32),.8);b=1070
    c.set_source_rgb(.055,.048,.056);c.rectangle(560,300,330,b-300);c.fill();c.set_source_rgb(.095,.075,.07);c.set_line_width(16);c.rectangle(552,292,346,b-284);c.stroke();c.set_line_width(5);c.set_source_rgb(.10,.082,.08)
    for y0,h in((350,270),(680,330)): c.rectangle(610,y0,230,h);c.stroke()
    c.set_source_rgb(.72,.48,.25);c.arc(596,690,13,0,7);c.fill();floor(c,b,.2)
    k=.9+.1*math.sin(t*2);glow(c,725,b,330,AM,.65*k,.35);c.set_source_rgba(1,.82,.52,k);c.rectangle(562,b-9,326,11);c.fill()
    person(c,330,b+36,560,1,0,.55)
    for i,(s,x,y,z) in enumerate((('What did I do?',330,360,62),('Was it the joke?',300,250,54),('Is it over?',720,215,54))): txt(c,s,x+6*math.sin(t*.8+i),y-5*u,z,(1,.86,.64),.85*ss(.2+i*.75,.9+i*.75,u),'Wise Ital')
SC['guess']=guess
