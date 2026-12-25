def umb(c,x,y,r,h,tilt=0,lit=1,col=(.80,.47,.20)):   # open umbrella: (x,y)=rim centre, r=half width, h=pole length below the rim
    c.save();c.translate(x,y);c.rotate(tilt);c.set_source_rgb(.10,.07,.06);c.set_line_width(max(5,r*.035));c.set_line_cap(1);c.move_to(0,-r*.7);c.line_to(0,h);c.stroke()
    def dome():
        c.new_path();c.move_to(-r,0);c.curve_to(-r*.92,-r*.46,-r*.45,-r*.72,0,-r*.74);c.curve_to(r*.45,-r*.72,r*.92,-r*.46,r,0)
        for i in range(4): a=r-i*r/2;c.curve_to(a-r*.12,-r*.12,a-r*.38,-r*.12,a-r*.5,0)
        c.close_path()
    dome();q=C.LinearGradient(0,-r*.74,0,0);k=.25+.75*lit;q.add_color_stop_rgb(0,.05+col[0]*.35*k,.05+col[1]*.35*k,.07+col[2]*.35*k);q.add_color_stop_rgb(1,.03+col[0]*k,.03+col[1]*k,.05+col[2]*k);c.set_source(q);c.fill()
    c.set_source_rgba(.04,.025,.02,.55);c.set_line_width(max(2,r*.012))
    for e in(-.5,0,.5): c.move_to(0,-r*.74);c.curve_to(e*r*.7,-r*.62,e*r*1.0,-r*.3,e*r,0);c.stroke()
    c.set_source_rgb(.08,.06,.06);c.set_line_width(max(4,r*.03));c.move_to(0,-r*.74);c.line_to(0,-r*.84);c.stroke();c.restore()
def drops(c,t,a,dry=(),n=170,b=1120,sl=-.07,col=(.62,.72,.90),seed=4,lines=()):   # rain; dry = [(x,y,r)] nothing falls under these
    r=random.Random(seed);c.set_line_cap(1)
    for i in range(n):
        x=-200+r.random()*1480;sp=1000+r.random()*600;yy=-80+((r.random()*1500+t*sp)%(b+100));l=34+r.random()*46;x=x+sl*yy;z=r.random()
        if any(abs(x-ux)<ur and yy+l>uy-ur*.74*math.sqrt(max(0,1-((x-ux)/ur)**2)) for ux,uy,ur in dry) or any(f(x,yy) for f in lines): continue
        c.set_line_width(1.6+1.8*z);c.set_source_rgba(*col,a*(.12+.34*z));c.move_to(x,yy);c.line_to(x+sl*l,yy+l);c.stroke()
def street(c,x,b,a=1):   # a lamp post, its light, the wet ground
    c.set_source_rgb(.02,.022,.034);c.rectangle(x-8,250,16,b-250);c.fill();c.new_path();c.move_to(x-60,262);c.line_to(x+60,262);c.line_to(x+26,214);c.line_to(x-26,214);c.close_path();c.fill()
    cone(c,x,268,50,x,b,400,.42*a,(1,.80,.50));glow(c,x,272,210,(1,.84,.56),.95*a)
def wet(c,u,t,p,at):   # rain; somebody comes with an umbrella; you do not turn round. line 1: they go
    bg(c,540,640,(.12,.18,.31),1);b=1100;street(c,560,b);floor(c,b,.45);pool(c,560,b+30,470,.8)
    v=ss(-.5,1.25,u)*(1-ss(at(1)-.1,at(1)+1.6,u));x=-190+450*v;mv=math.sin(u*7)*(1-ss(1.0,1.4,u)) if u<1.5 else math.sin(u*6)*ss(at(1),at(1)+.4,u)*(1-ss(at(1)+1.4,at(1)+1.8,u))
    out=u>at(1)-.05;f=-1 if out else 1
    ux=x+(150 if not out else -60);glow(c,ux-30,760,380,AM,.55*v)
    person(c,x,b+34,590,f,mv,1.0*f);umb(c,ux,505,205,215,.05 if not out else -.05)
    c.set_source_rgb(.016,.018,.026);c.set_line_width(34);c.set_line_cap(1);c.move_to(x+f*30,b+34-440);c.line_to(ux-4,712);c.stroke()
    person(c,665,b+34,640,1,0,-.95);c.set_source_rgba(1,.80,.5,.6)
    c.save();c.set_line_width(4)
    for i in range(7): z=(t*2.3+i*.37)%1;X=628+i*13;c.set_source_rgba(.85,.88,1,.7*(1-z));c.move_to(X,b+34-618-z*14+abs(i-3)*7);c.line_to(X+(i-3)*3,b+34-630-z*22+abs(i-3)*7);c.stroke()
    c.restore();drops(c,t,1.25,[(ux,505,205)],n=230,b=1180)
SC['wet']=wet
def boxes(c,u,t,p,at):   # far too many boxes. a hand is offered. line 1: the top one goes
    bg(c,560,640,(.10,.14,.24),.95);b=1090
    c.set_source_rgb(.95,.72,.42);c.rectangle(760,330,250,b-330);c.fill();q=C.LinearGradient(760,0,1010,0);q.add_color_stop_rgba(0,1,.92,.74,.9);q.add_color_stop_rgba(1,.80,.50,.24,.9);c.set_source(q);c.rectangle(760,330,250,b-330);c.fill();c.set_source_rgb(.035,.03,.035);c.set_line_width(18);c.rectangle(752,322,266,b-314);c.stroke();glow(c,880,700,640,AM,.42)
    floor(c,b,.6);pool(c,830,b+40,420,.7);x=430+16*u;st=math.sin(u*3.4)*.7;w=.035*math.sin(u*3.4)+.02*math.sin(u*5.3)
    g=ss(.4,1.2,u)*(1-.8*ss(at(1)-.2,at(1)+.8,u));person(c,150,b+30,560,1,0,.95);c.set_source_rgb(.014,.016,.024);c.set_line_width(36);c.set_line_cap(1);c.move_to(180,b-395);c.line_to(192+83*g,b-205-145*g);c.stroke();c.set_line_width(4);c.set_source_rgba(*AM,.8);c.move_to(188,b-414);c.line_to(212+63*g,b-225-145*g);c.stroke()
    person(c,x,b+30,560,1,st,1.0)
    hx,hy=x+185,b-235+4*math.sin(u*6.8);c.save();c.translate(hx,hy);c.rotate(w)
    B=((210,120,0),(180,105,-10),(196,92,12),(150,96,-6),(120,84,10));y=0;fl=ss(at(1)+.35,at(1)+1.45,u)
    for i,(bw,bh,dx) in enumerate(B):
        y-=bh;c.save();sx=dx+i*i*2.2*math.sin(u*3.4+.6)
        if i==4: z=fl**1.7;c.translate(sx+170*fl,y+bh/2+z*(-y+190));c.rotate(2.0*fl);c.translate(-sx,-y-bh/2)
        c.rectangle(sx-bw/2,y,bw,bh-4);q=C.LinearGradient(sx-bw/2,0,sx+bw/2,0);q.add_color_stop_rgb(0,.20,.125,.075);q.add_color_stop_rgb(1,.62,.40,.21);c.set_source(q);c.fill();c.rectangle(sx-9,y,18,bh-4);c.set_source_rgba(.92,.70,.42,.55);c.fill();c.restore()
    c.restore();c.set_source_rgb(.014,.016,.024);c.set_line_width(36);c.set_line_join(1);c.move_to(x+20,b-395);c.line_to(x+62,b-270);c.line_to(hx-10,hy+16);c.stroke();c.set_line_width(4);c.set_source_rgba(*AM,.6);c.move_to(x+82,b-256);c.line_to(hx+40,hy+32);c.stroke()
SC['boxes']=boxes
def shadowof(c,x,b,h,f): person(c,x,b,h,f)
def word(c,u,t,p,at):   # one word, two meanings: a shadow on a wall, and then the shadow opens an umbrella over somebody small. word at line 1, umbrella at line 2
    c.set_source_rgb(.030,.028,.040);c.paint();glow(c,540,790,760,(.95,.62,.30),.85);glow(c,540,800,380,(1,.80,.50),.40);b=1090
    SHD=(.10,.055,.036);v=ss(at(2)-.75,at(2)+.35,u);k=ss(at(2)-.2,at(2)+1.0,u)
    def fig(x,h,f):
        c.push_group();person(c,x,b+20,h,f);s=c.pop_group();c.set_source_rgb(*SHD);c.mask(s)
    fig(440,540+7*math.sin(t),1)
    glow(c,610,b-230,260,(1,.86,.58),.40*k)
    if k>0: c.push_group();fig(640,300,-1);c.pop_group_to_source();c.paint_with_alpha(k)
    # arm and umbrella as flat shadow
    if v>0:
        c.set_source_rgb(*SHD);c.set_line_cap(1);c.set_line_width(34);c.set_line_join(1);c.move_to(472,b-370);hy=b-370+110-90*v;c.line_to(478+92*v,hy);c.stroke()
        X=478+92*v;c.push_group();umb(c,X,b-508,max(30,235*v),145,.0,1);s=c.pop_group();c.set_source_rgb(*SHD);c.mask(s)
    floor(c,b,.9)
    a=ss(at(1)-.1,at(1)+.6,u);txt(c,p['word'],520,345,150,(1,.83,.55),a,'Wise Serif',track=22);txt(c,'Irish',520,208,50,CW,.8*a,'Wise Ital')
    drops(c,t,.55*ss(at(2)-.1,at(2)+.8,u),[(570,b-508,235)],n=120,b=1090,sl=0,col=(.12,.07,.05),seed=7)
SC['word']=word
def lee(c,u,t,p,at):   # hard slanted rain, one big person in it, one small person behind them. line 1: you see how dry it is there
    v=ss(at(1)-.2,at(1)+1.2,u);bg(c,300,560,(.13,.19,.33),1);b=1100;floor(c,b,.25+.4*v)
    glow(c,745,850,430,AM,.20+.55*v);pool(c,760,b+30,300,.2+.7*v)
    person(c,430,b+40,860+6*math.sin(t*1.2),1,0,.35+.55*v)
    person(c,745,b+40,420,-1,0,-(.25+.75*v))
    sl=.42
    dryf=lambda x,y:x>430+(y-330)*sl*1.0-20 and y>330 and x<1200 and (x-430)<(y-300)*1.05+90
    drops(c,t,1.5,[],n=420,b=1180,sl=sl,seed=6,lines=(dryf,lambda x,y:300<x+20<560 and y>330))
    r=random.Random(2)   # splashes on the back that takes it
    for i in range(16):
        z=(t*2.6+r.random())%1;y=360+r.random()*520;x=430-46-(60 if y>470 else 0)+r.random()*14;c.set_source_rgba(.80,.87,1,(.35+.5*v)*(1-z));c.set_line_width(3);c.move_to(x,y);c.line_to(x-14-26*z,y-10-16*z);c.stroke()
SC['lee']=lee
def above(c,u,t,p,at):   # you, dry, the rain only far away; then the picture widens: somebody has been holding an umbrella over you. line 1: wide
    v=ss(at(1)-.45,at(1)+1.1,u);bg(c,540,640,(.12,.18,.31),1);b=1100;z=1.62-.62*v;c.save();c.translate(620,880);c.scale(z,z);c.translate(-620,-880)
    floor(c,b,.35+.3*v);glow(c,600,800,420,AM,.45+.35*v);pool(c,590,b+30,400,.5+.4*v)
    ux=540;uy=430
    if v>0:
        c.push_group();person(c,330,b+36,600,1,0,.95);umb(c,ux,uy,330,330,0,1);c.set_source_rgb(.016,.018,.026);c.set_line_cap(1);c.set_line_width(36);c.set_line_join(1);c.move_to(362,b-398);c.line_to(450,b-330);c.line_to(ux-4,b-385);c.stroke();c.set_source_rgba(*AM,.75);c.set_line_width(4);c.move_to(456,b-350);c.line_to(ux-10,b-405);c.stroke();c.pop_group_to_source();c.paint_with_alpha(ss(0,.55,v))
    person(c,700,b+36,520,1,0,-.95,look=1)
    drops(c,t,1.3,[(ux,uy,345)],n=300,b=1200,sl=0);c.restore()
SC['above']=above
