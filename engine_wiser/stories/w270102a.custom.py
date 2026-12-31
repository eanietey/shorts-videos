def back(c,x,y,s,cl,hc,long=0,bot=1200,rimc=(1,.72,.40),ra=.5):   # somebody from behind
    def bd(): c.new_path();c.move_to(x-s*.92,bot);c.curve_to(x-s*1.0,y+s*1.2,x-s*.78,y+s*.84,x-s*.17,y+s*.62);c.line_to(x-s*.16,y);c.line_to(x+s*.16,y);c.line_to(x+s*.17,y+s*.62);c.curve_to(x+s*.78,y+s*.84,x+s*1.0,y+s*1.2,x+s*.92,bot);c.close_path()
    bd();c.set_source_rgb(*cl);c.fill();c.save();c.rectangle(-200,0,1500,min(bot-8,1215));c.clip();bd();c.set_source_rgba(*rimc,ra);c.set_line_width(5);c.stroke();c.restore()
    c.save();c.translate(x,y+(s*.10 if long else 0));c.scale(1,1.32 if long else 1.16);c.new_path();c.arc(0,0,s*(.46 if long else .40),0,7);c.restore();c.set_source_rgb(*hc);c.fill_preserve();c.set_source_rgba(*rimc,ra);c.set_line_width(5);c.stroke()
RED=(.62,.20,.12);YOU=(.115,.050,.045)
def ell(c,x,y,a,b): c.save();c.translate(x,y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
def drops(c,t,a,x0=0,y0=0,w=1080,h=1130,n=130,seed=4):
    r=random.Random(seed);c.save();c.rectangle(x0,y0,w,h);c.clip();c.set_line_width(2.4)
    for i in range(n):
        x=x0+r.random()*w;sp=900+r.random()*700;y=y0+((r.random()*h+t*sp)%(h+120))-60;l=34+r.random()*50
        c.set_source_rgba(.62,.74,.95,a*(.15+.35*r.random()));c.move_to(x,y);c.line_to(x-6,y+l);c.stroke()
    c.restore()
def hand(c,x,y,s):   # a pointing hand coming in from the lower right, fingertip at (x,y)
    c.set_line_cap(1);c.set_line_join(1);K=(.70,.43,.27);D=(.36,.19,.12)
    for w,col in((1.16,D),(1,K)):
        c.set_source_rgb(*col);c.set_line_width(s*.36*w);c.move_to(x+s*.10,y+s*.14);c.line_to(x+s*.72,y+s*.86);c.stroke()
        c.set_line_width(s*.80*w);c.move_to(x+s*.98,y+s*1.10);c.line_to(x+s*1.22,y+s*1.36);c.stroke()
        c.set_line_width(s*.30*w);c.move_to(x+s*.62,y+s*1.32);c.line_to(x+s*1.0,y+s*1.42);c.stroke()
    c.set_source_rgb(*D);c.set_line_width(4)
    for i in(0,1): c.move_to(x+s*(.92+.17*i),y+s*(.76+.10*i));c.line_to(x+s*(1.08+.15*i),y+s*(.94+.09*i));c.stroke()
    c.set_source_rgb(.20,.075,.06);c.set_line_width(s*.98);c.set_line_cap(0);c.move_to(x+s*1.42,y+s*1.58);c.line_to(x+s*4,y+s*4.5);c.stroke()
    c.set_source_rgb(.40,.16,.11);c.set_line_width(s*.98);c.move_to(x+s*1.40,y+s*1.56);c.line_to(x+s*1.52,y+s*1.70);c.stroke()
def snooze(c,u,t,p,at):   # the phone on the night table keeps your promise for you. a finger puts it off. line 1: somebody else asks, and the answer is yes at once
    e=at(1);off=ss(1.15,1.4,u);m=ss(e-.35,e-.05,u);L=1-.72*off+.72*m
    bg(c,540,560,(.12,.15,.26),.8);c.set_source_rgb(.10,.058,.040);c.rectangle(0,985,W,H);c.fill();q=C.LinearGradient(0,985,0,1200);q.add_color_stop_rgba(0,1,.66,.34,.42*L);q.add_color_stop_rgba(1,1,.6,.3,0);c.set_source(q);c.rectangle(0,985,W,215);c.fill()
    glow(c,540,600,860,AM,.80*L);wrect(c,255,205,570,800,64);c.set_source_rgb(.035,.028,.036);c.fill()
    wrect(c,275,225,530,760,48);q=C.LinearGradient(0,225,0,985);k=lambda a,b:tuple(a[i]*(1-off)+b[i]*off for i in range(3));q.add_color_stop_rgb(0,*k((1,.80,.46),(.13,.12,.17)));q.add_color_stop_rgb(1,*k((.86,.46,.20),(.07,.065,.10)));c.set_source(q);c.fill()
    c.save();wrect(c,275,225,530,760,48);c.clip();a=1-off
    if a>0:
        sh=5*math.sin(t*46)*a;txt(c,'7:00',540+sh,430,190,(.13,.06,.035),a,'Wise Serif');txt(c,'a walk. just me.',540,535,66,(.22,.10,.05),a,'Wise Ital')
        wrect(c,355,670,370,120,60);c.set_source_rgba(.13,.06,.035,a);c.fill();txt(c,'later',540,750,68,(1,.84,.56),a,'Wise Ital')
        wrect(c,355,820,370,100,50);c.set_source_rgba(.13,.06,.035,.8*a);c.set_line_width(4);c.stroke();txt(c,'get up',540,888,58,(.13,.06,.035),.9*a,'Wise Ital')
    b=off*(1-ss(e-.7,e-.38,u))
    if b>0: txt(c,'later',540,620,96,(.62,.64,.76),b*ss(1.4,1.9,u),'Wise Ital')
    if m>0:
        txt(c,'Sam',540,320,60,(.90,.88,.86),m,'Wise Serif')
        wrect(c,305,400,410,190,40);c.set_source_rgba(.24,.27,.38,m);c.fill();txt(c,'could you drive',510,476,56,(.94,.95,1),m,'Wise Ital');txt(c,'me at 5 am?',510,546,56,(.94,.95,1),m,'Wise Ital')
        y=ss(e+.45,e+.75,u);wrect(c,415,640+20*(1-y),360,120,40);c.set_source_rgba(.95,.66,.32,y);c.fill();txt(c,'of course!',595,718+20*(1-y),66,(.12,.06,.03),y,'Wise Ital')
    c.restore()
    h=ss(.35,1.05,u)*(1-ss(1.35,2.0,u))
    if h>0: d=(1-h)*620;hand(c,600+d,735+d,150)
SC['snooze']=snooze
def carside(c,x,b,s,t):   # a small car from the side, nose to the left, lights on
    c.save();c.translate(x,b);c.scale(s,s)
    cone(c,-2.02,-.55,.05,-2.02,-.55,.05,0)
    c.new_path();c.move_to(-2.05,-.25);c.curve_to(-2.10,-.62,-1.95,-.72,-1.25,-.80);c.curve_to(-.95,-1.22,-.70,-1.36,-.25,-1.36);c.line_to(.70,-1.36);c.curve_to(1.15,-1.34,1.35,-1.05,1.55,-.80);c.curve_to(1.95,-.74,2.0,-.60,1.98,-.25);c.close_path()
    q=C.LinearGradient(0,-1.4,0,-.2);q.add_color_stop_rgb(0,.62,.24,.14);q.add_color_stop_rgb(.5,.42,.13,.085);q.add_color_stop_rgb(1,.16,.05,.045);c.set_source(q);c.fill()
    for P_ in([(-1.02,-.82),(-.62,-1.22),(.02,-1.24),(.02,-.82)],[(.14,-.82),(.14,-1.24),(.72,-1.24),(1.18,-.82)]):
        c.new_path();[c.line_to(*z) for z in P_];c.close_path();q=C.LinearGradient(0,-1.25,0,-.8);q.add_color_stop_rgb(0,.98,.76,.44);q.add_color_stop_rgb(1,.72,.42,.20);c.set_source(q);c.fill()
    c.save();c.new_path();c.move_to(-1.02,-.82);c.line_to(-.62,-1.22);c.line_to(.02,-1.24);c.line_to(.02,-.82);c.close_path();c.clip();head(c,-.38,-1.20,.30,-1);c.set_source_rgb(.10,.04,.035);c.fill();c.restore()
    c.set_source_rgb(.10,.035,.03);c.set_line_width(.02);c.move_to(.08,-1.25);c.line_to(.08,-.25);c.stroke();c.set_line_width(.045);c.move_to(-.16,-.68);c.line_to(-.0,-.68);c.stroke()
    for X in(-1.25,1.22):
        c.set_source_rgb(.02,.02,.028);c.new_path();c.arc(X,-.24,.33,0,7);c.fill();c.set_source_rgb(.36,.32,.32);c.new_path();c.arc(X,-.24,.15,0,7);c.fill()
    c.set_source_rgb(1,.93,.72);ell(c,-1.98,-.55,.07,.10);c.fill();c.set_source_rgb(1,.30,.16);ell(c,1.94,-.58,.05,.09);c.fill();c.restore()
    glow(c,x-1.98*s,b-.55*s,210,(1,.86,.58),.95)
def airport(c,u,t,p,at):   # before dawn, in the rain: your car already waiting, and a friend coming out with a suitcase
    bg(c,700,480,(.13,.18,.32),1);b=1040
    c.set_source_rgb(.048,.050,.074);c.rectangle(600,250,480,b-250);c.fill();c.new_path();c.move_to(560,262);c.line_to(850,120);c.line_to(1130,262);c.close_path();c.set_source_rgb(.036,.036,.055);c.fill()
    o=ss(.4,1.3,u);glow(c,905,800,460,AM,.25+.5*o);c.set_source_rgb(.15+.80*o,.10+.62*o,.08+.32*o);c.rectangle(835,690,140,b-690);c.fill()
    c.set_source_rgb(.055,.065,.10);c.rectangle(660,360,120,150);c.rectangle(890,360,120,150);c.fill()
    q=C.LinearGradient(0,b,0,b+300);q.add_color_stop_rgb(0,.075,.078,.11);q.add_color_stop_rgb(1,.02,.02,.03);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    c.set_source_rgba(1,.76,.45,.35*o);c.new_path();c.move_to(835,b);c.line_to(975,b);c.line_to(1000,b+130);c.line_to(760,b+130);c.close_path();c.fill()
    x=905-125*ss(1.2,4.6,u);w=ss(1.2,1.5,u)*(1-ss(4.2,4.6,u));fx=x+62
    person(c,x,b+34,330,-1,.8*math.sin(u*6)*w,-.95)
    c.set_source_rgb(.86,.56,.26);wrect(c,fx,b-88,82,112,12);c.fill();c.set_source_rgb(.5,.28,.13);c.set_line_width(5);c.move_to(fx+27,b-84);c.line_to(fx+27,b+20);c.move_to(fx+55,b-84);c.line_to(fx+55,b+20);c.stroke();c.move_to(fx+12,b-88);c.line_to(fx+6,b-140);c.stroke();c.set_source_rgb(.03,.03,.04)
    for d in(16,66): c.new_path();c.arc(fx+d,b+28,8,0,7);c.fill()
    glow(c,360,b+66,420,AM,.55,.18);carside(c,375,b+74,150,t)
    wrect(c,120,300,330,140,26);c.set_source_rgb(.03,.024,.03);c.fill();c.set_source_rgba(1,.6,.28,.4);c.set_line_width(3);wrect(c,120,300,330,140,26);c.stroke();glow(c,285,370,300,AM,.35);txt(c,'4:50',285,405,104,(1,.68,.32),1,'Wise Serif')
    drops(c,t,1.1)
SC['airport']=airport
def dog(c,x,b,s,t,step,f=1):   # a small dog, trotting, tail up. shoulder height s
    c.save();c.translate(x,b);c.scale(s*f,s);K=(.88,.55,.27);D=(.52,.28,.13);c.set_line_cap(1);c.set_line_join(1)
    for X,ph,col in((-.42,0,D),(.40,3.1,D),(-.52,3.1,K),(.50,0,K)):
        d=.20*math.sin(t*8+ph)*step;c.set_source_rgb(*col);c.set_line_width(.13);c.move_to(X,-.55);c.line_to(X+d*.4,-.28);c.line_to(X+d,-.05);c.stroke()
    c.set_source_rgb(*K);w=.10*math.sin(t*11);c.set_line_width(.12);c.new_path();c.move_to(-.62,-.82);c.curve_to(-.85,-.95,-.95,-1.15,-.84+w,-1.34);c.stroke()
    c.new_path();c.move_to(-.70,-.78);c.curve_to(-.70,-1.02,-.3,-1.0,.1,-.98);c.curve_to(.45,-.98,.62,-1.0,.68,-.80);c.curve_to(.72,-.5,.45,-.42,.2,-.46);c.curve_to(-.1,-.5,-.35,-.46,-.55,-.46);c.curve_to(-.70,-.5,-.72,-.62,-.70,-.78);c.close_path();c.fill()
    c.set_line_width(.30);c.move_to(.52,-.84);c.line_to(.72,-1.20);c.stroke();ell(c,.80,-1.30,.23,.20);c.fill();c.set_line_width(.17);c.move_to(.88,-1.25);c.line_to(1.10,-1.20);c.stroke()
    c.set_source_rgb(*D);c.new_path();c.move_to(.62,-1.44);c.curve_to(.46,-1.38,.46,-1.12,.58,-1.04);c.curve_to(.70,-1.1,.74,-1.3,.74,-1.46);c.close_path();c.fill();c.set_source_rgb(.06,.03,.03);ell(c,1.17,-1.23,.05,.045);c.fill();ell(c,.90,-1.35,.028,.03);c.fill()
    c.set_source_rgb(.70,.14,.10);c.set_line_width(.085);c.set_line_cap(0);c.move_to(.44,-1.08);c.line_to(.74,-.96);c.stroke();c.restore()
def dogwalk(c,u,t,p,at):   # you, wrapped up, sneezing, in the rain; the dog is delighted
    bg(c,560,560,(.13,.18,.31),.95);b=1080;st=u*105;r=random.Random(3)
    for i in range(12):
        x=(i*230-st*.35)%2300-400;h=260+r.random()*300;c.set_source_rgb(.040,.048,.076);c.rectangle(x,b-h,190,h);c.fill()
        for j in range(3):
            if r.random()<.45: c.set_source_rgba(1,.72,.38,.55);c.rectangle(x+30+45*j,b-h+50+60*(j%2),24,34);c.fill()
    for i in range(3):
        x=(i*760-st+520)%2280-300;c.set_source_rgb(.02,.022,.034);c.rectangle(x-7,300,14,b-300);c.fill();c.rectangle(x-7,300,100,10);c.fill();cone(c,x+90,318,24,x+90,b,250,.36);glow(c,x+90,320,150,(1,.84,.56),.9);pool(c,x+90,b,340,.45)
    floor(c,b,.4);glow(c,520,840,520,AM,.42)
    sn=max(0,1-abs(u-1.0)/.22);x=330;by=b+18;s=math.sin(u*5.4)
    c.save();c.translate(x,by);c.rotate(.10*sn);c.translate(-x,-by);person(c,x,by,560,1,.75*s,.95)
    c.set_line_cap(1);c.set_source_rgb(*RED);c.set_line_width(44);c.move_to(x-36,by-428);c.line_to(x+38,by-424);c.stroke();c.set_line_width(32);c.move_to(x-34,by-424);c.curve_to(x-80,by-400,x-104,by-396+8*s,x-140,by-372+16*s);c.stroke()
    ell(c,x+6,by-524,46,34);c.set_source_rgb(*RED);c.fill();c.set_source_rgb(.76,.30,.18);wrect(c,x-44,by-526,100,24,12);c.fill();ell(c,x+2,by-562,15,15);c.fill();c.restore()
    hx,hy=x+92,by-262;c.set_source_rgb(.030,.030,.042);c.set_line_width(40);c.move_to(x+40,by-392);c.line_to(x+64,by-300);c.line_to(hx,hy);c.stroke();c.set_source_rgb(.70,.43,.27);ell(c,hx+8,hy,17,17);c.fill()
    dx=735+10*math.sin(u*1.7);db=b+30-abs(6*math.sin(t*8));dog(c,dx,db,165,t,1);c.set_source_rgb(.80,.24,.15);c.set_line_width(6);c.new_path();c.move_to(hx+10,hy);c.curve_to(hx+90,hy+120,dx+10,db-120,dx+92,db-168);c.stroke()
    a=ss(.82,1.0,u)*(1-ss(1.9,2.4,u));txt(c,'achoo',565,470,88,(1,.86,.60),a,'Wise Ital')
    drops(c,t,1.1,seed=8)
SC['dogwalk']=dogwalk
def hooks(c,u,t,p,at):   # three hooks by the door, all in use: the car key, the lead, the lunch bag. the fourth, for you, is empty. line 1: the name over them changes
    e=at(1);v=ss(e+.35,e+1.0,u);bg(c,540,560,(.22,.14,.10),.85);glow(c,540,420,900,AM,.50+.18*v)
    c.set_source_rgba(.05,.03,.03,.55);c.set_line_width(3)
    for i in range(9): c.move_to(i*135,150);c.line_to(i*135,1200);c.stroke()
    a=ss(.1,.6,u);txt(c,'discipline',540,355,140,(1,.84,.55),a*(1-v),'Wise Ital');txt(c,'love',540,355,160,(1,.76,.40),v,'Wise Ital')
    c.set_source_rgba(0,0,0,.4);c.rectangle(96,568,900,70);c.fill();q=C.LinearGradient(0,550,0,622);q.add_color_stop_rgb(0,.62,.37,.19);q.add_color_stop_rgb(1,.36,.19,.10);c.set_source(q);wrect(c,86,550,908,72,10);c.fill()
    X=(200,427,654,880)
    for i,x in enumerate(X):
        c.set_line_cap(1);c.set_source_rgb(.96,.74,.40);c.set_line_width(13);c.new_path();c.move_to(x,590);c.line_to(x,650);c.curve_to(x,692,x+40,692,x+38,656);c.stroke();c.new_path();c.arc(x,588,13,0,7);c.fill()
    sw=lambda i:.05*math.sin(t*1.5+i)+.16*math.exp(-u*1.4)*math.sin(u*7+i)
    def at_(x,i): c.save();c.translate(x+18,680);c.rotate(sw(i))
    at_(X[0],0);c.set_source_rgb(.88,.66,.36);c.set_line_width(9);c.new_path();c.arc(0,34,38,0,7);c.stroke();c.save();c.translate(0,72);c.rotate(.12);wrect(c,-38,0,76,104,24);c.set_source_rgb(.10,.055,.05);c.fill();c.set_source_rgb(.70,.24,.14);ell(c,0,38,17,17);c.fill();c.set_source_rgb(.90,.78,.60);c.rectangle(-13,104,26,106);c.fill();c.set_source_rgb(.22,.15,.12)
    for j in range(3): c.rectangle(4,122+j*27,9,13);c.fill()
    c.restore();c.restore()
    at_(X[1],1);c.set_source_rgb(.74,.20,.13);c.set_line_width(17);c.new_path();c.move_to(0,2);c.curve_to(-90,90,-66,270,0,274);c.curve_to(66,270,90,90,0,2);c.stroke();c.set_line_width(13);c.new_path();c.move_to(4,4);c.curve_to(-34,90,-34,200,20,330);c.stroke();c.set_source_rgb(.95,.78,.48);c.set_line_width(8);c.new_path();c.arc(24,348,16,0,7);c.stroke();c.restore()
    at_(X[2],2);c.set_source_rgb(.26,.36,.52);c.set_line_width(15);c.new_path();c.move_to(-46,100);c.curve_to(-44,-22,44,-22,46,100);c.stroke();wrect(c,-88,94,176,200,24);q=C.LinearGradient(-88,0,88,0);q.add_color_stop_rgb(0,.36,.48,.66);q.add_color_stop_rgb(1,.20,.28,.44);c.set_source(q);c.fill();c.set_source_rgb(.13,.18,.30);c.rectangle(-88,150,176,7);c.fill();wrect(c,-56,184,112,66,8);c.set_source_rgb(.95,.88,.72);c.fill();txt(c,'Mia',0,230,44,(.25,.12,.08),1,'Wise Ital');c.restore()
    for x,s,k in zip(X,('Sam','the dog','Mia','me'),(0,0,0,1)): z=ss(.3,.8,u);txt(c,s,x+16,1118,50 if not k else 58,(.96,.86,.70) if not k else (1,.72,.36),z,'Wise Ital')
SC['hooks']=hooks
def boot(c,x,b,s,f,cl,sole):
    c.save();c.translate(x,b);c.scale(s*f,s);c.new_path();c.move_to(-.42,-1.15);c.curve_to(-.2,-1.22,0,-1.2,.12,-1.12);c.line_to(.14,-.66);c.curve_to(.30,-.50,.70,-.50,.80,-.22);c.line_to(.80,-.10);c.line_to(-.46,-.10);c.curve_to(-.50,-.5,-.38,-.8,-.42,-1.15);c.close_path();q=C.LinearGradient(-.4,0,.8,0);q.add_color_stop_rgb(0,*[v*.6 for v in cl]);q.add_color_stop_rgb(1,*cl);c.set_source(q);c.fill();wrect(c,-.50,-.13,1.34,.14,.05);c.set_source_rgb(*sole);c.fill()
    c.set_source_rgba(.90,.75,.55,.9);c.set_line_width(.035)
    for i in range(3): c.move_to(-.06,-1.0+i*.17);c.line_to(.13,-.94+i*.17);c.stroke()
    r=random.Random(4);c.set_source_rgba(.52,.38,.25,.9)
    for i in range(16): ell(c,-.42+1.2*r.random(),-.05-.22*r.random(),.03+.04*r.random(),.025);c.fill()
    c.restore()
def runner(c,x,b,s,f):
    c.save();c.translate(x,b);c.scale(s*f,s);c.new_path();c.move_to(-.62,-.72);c.curve_to(-.55,-.60,-.30,-.52,-.12,-.70);c.curve_to(0,-.76,.06,-.74,.10,-.68);c.curve_to(.30,-.46,.62,-.42,.82,-.30);c.curve_to(.92,-.22,.90,-.14,.86,-.10);c.line_to(-.66,-.10);c.curve_to(-.72,-.3,-.70,-.5,-.62,-.72);c.close_path();q=C.LinearGradient(-.6,-.7,.8,0);q.add_color_stop_rgb(0,1,.92,.76);q.add_color_stop_rgb(1,.96,.74,.46);c.set_source(q);c.fill()
    c.new_path();c.move_to(-.42,-.14);c.curve_to(-.2,-.2,.05,-.3,.12,-.52);c.line_to(.24,-.46);c.curve_to(.16,-.26,.0,-.14,-.12,-.12);c.close_path();c.set_source_rgb(.88,.40,.16);c.fill()
    c.new_path();c.move_to(-.70,-.14);c.curve_to(-.2,-.10,.4,-.16,.90,-.16);c.curve_to(.98,-.05,.92,0,.80,0);c.line_to(-.62,0);c.curve_to(-.74,-.02,-.74,-.1,-.70,-.14);c.close_path();c.set_source_rgb(1,.97,.90);c.fill()
    c.set_source_rgb(.62,.30,.14);c.set_line_width(.045);c.set_line_cap(1)
    for i in range(3): c.move_to(.04+i*.13,-.60+i*.075);c.line_to(.17+i*.13,-.68+i*.075);c.stroke()
    c.restore()
def shoes(c,u,t,p,at):   # by the front door: the boots you wear for everyone, worn through. beside them, in an open box, the ones for you
    bg(c,540,560,(.13,.15,.23),.8);c.set_source_rgb(.062,.050,.058);c.rectangle(330,120,420,820);c.fill();c.set_source_rgb(.12,.085,.075);c.set_line_width(12);c.rectangle(330,120,420,820);c.stroke();c.set_line_width(5);c.rectangle(385,190,310,290);c.rectangle(385,540,310,330);c.stroke();c.set_source_rgb(.90,.62,.30);c.new_path();c.arc(712,560,15,0,7);c.fill()
    b=940;q=C.LinearGradient(0,b,0,b+260);q.add_color_stop_rgb(0,.17,.095,.065);q.add_color_stop_rgb(1,.03,.024,.03);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    v=ss(1.0,2.0,u);glow(c,720,880,560,AM,.35+.65*v);glow(c,250,900,330,AM,.42);pool(c,720,1085,460,.5+.3*v)
    boot(c,190,1035,190,1,(.38,.23,.15),(.13,.09,.08));boot(c,268,1085,205,1,(.46,.28,.18),(.16,.11,.09))
    x,y=720,1090;c.set_source_rgb(.30,.13,.08);c.new_path();c.move_to(x-235,y-150);c.line_to(x+235,y-150);c.line_to(x+255,y-330);c.line_to(x-215,y-330);c.close_path();c.fill();c.set_source_rgb(.20,.085,.055);c.rectangle(x-235,y-160,470,60);c.fill()
    c.set_source_rgb(.93,.88,.78)
    for i in range(9): c.new_path();c.move_to(x-225+i*52,y-110);c.line_to(x-195+i*50,y-222-24*(i%2));c.line_to(x-150+i*47,y-110);c.close_path();c.fill()
    runner(c,x-30,y-128,190,1);runner(c,x+25,y-92,205,1)
    q=C.LinearGradient(0,y-120,0,y);q.add_color_stop_rgb(0,.66,.29,.15);q.add_color_stop_rgb(1,.40,.16,.09);c.set_source(q);c.rectangle(x-240,y-118,480,118);c.fill();c.set_source_rgba(1,.75,.45,.6);c.rectangle(x-240,y-118,480,4);c.fill();txt(c,'for me',x,y-38,62,(1,.86,.62),1,'Wise Ital')
    g=.16*math.sin(t*2.0)+.35*math.exp(-max(0,u-1.2)*1.1)*math.sin(max(0,u-1.2)*6);c.save();c.translate(x-100,y-262);c.set_source_rgb(.95,.86,.70);c.set_line_width(4);c.rotate(g*.4-.0);c.move_to(0,0);c.line_to(-62,-88);c.stroke();c.translate(-62,-88);c.rotate(-.12+g*.5);c.new_path();c.move_to(18,8);c.line_to(-20,-22);c.line_to(-190,-22);c.line_to(-190,74);c.line_to(-20,74);c.line_to(18,44);c.close_path();c.set_source_rgb(.98,.92,.78);c.fill();c.set_source_rgb(.30,.15,.10);c.new_path();c.arc(-8,25,7,0,7);c.fill();txt(c,'new',-104,46,64,(.60,.22,.12),1,'Wise Ital');c.restore()
SC['shoes']=shoes
def corner(c,u,t,p,at):   # your own street in the rain, one lamp at the corner. you walk to it. line 1: you are there, and turn round with the light on you
    e=at(1);bg(c,540,470,(.13,.18,.32),1);hy=640;c.set_source_rgb(.030,.034,.055);c.rectangle(0,hy,W,H-hy);c.fill()
    for f in(-1,1):
        for i,(d0,d1) in enumerate(((1.0,.62),(.60,.38),(.36,.24))):
            X=lambda d:540+f*(70+560*d);Y=lambda d:hy-60-520*d;B=lambda d:hy+20+560*d
            c.new_path();c.move_to(X(d0),Y(d0));c.line_to(X(d1),Y(d1));c.line_to(X(d1),B(d1));c.line_to(X(d0),B(d0));c.close_path();k=.75+.25*i;c.set_source_rgb(.060*k,.062*k,.092*k);c.fill()
            dm=(d0+d1)/2
            if (i+(f>0))%2==0: wx=X(dm);ww=70*dm+10;wy=hy-190*dm-40;c.set_source_rgb(.95,.66,.32);c.rectangle(wx-ww/2,wy,ww,110*dm+14);c.fill();glow(c,wx,wy+50*dm,190*dm+50,AM,.6)
    q=C.LinearGradient(0,hy,0,1200);q.add_color_stop_rgb(0,.15,.115,.12);q.add_color_stop_rgb(1,.05,.05,.07);c.set_source(q);c.new_path();c.move_to(480,hy+20);c.line_to(600,hy+20);c.line_to(1000,1210);c.line_to(80,1210);c.close_path();c.fill()
    lx,ly=620,300;v=ss(e-.5,e+.7,u);c.set_source_rgb(.02,.02,.03);c.rectangle(lx-6,ly,12,440);c.fill();c.rectangle(lx-80,ly,86,10);c.fill();cone(c,lx-76,ly+14,20,lx-76,765,170,.50+.2*v);glow(c,lx-76,ly+14,240+80*v,(1,.86,.58),.95);pool(c,lx-76,760,260,.85)
    r=random.Random(6)
    for i in range(34): y=770+i*12;w=(20+70*r.random())*(1+(y-770)/300);x=544+(r.random()-.5)*(60+(y-770)*.5);c.set_source_rgba(1,.80,.48,(.10+.35*r.random())*abs(math.sin(t*2+i)));c.rectangle(x-w/2,y,w,4);c.fill()
    k=ss(-.6,e+.0,u);b=1130-355*k**.85;h=560-300*k**.85;w=1-ss(e-.3,e+.1,u);x=510+34*k
    person(c,x,b,h,1,.42*math.sin(u*6.2)*w,.8,look=.25)
    c.set_source_rgb(1,.86,.62)   # the new shoes, at last
    s=.42*math.sin(u*6.2)*w
    for z in(-1,1): d=z*s*11;wrect(c,x+(d+z*3-4)*h/100,b-3.4*h/100,11*h/100,4.4*h/100,2*h/100);c.fill()
    drops(c,t,1.1,seed=12)
SC['corner']=corner
