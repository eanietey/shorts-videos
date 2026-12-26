def bub(c,x,y,s,a,warm=1,tail=1,size=66):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+76;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.50,.56,.68)));c.fill()
    c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*50,y+h*.42);c.line_to(x+tail*64,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
def blades(c,x0,x1,y0,y1,n,seed,t,skip=None):   # tufts of grass, bigger towards us
    r=random.Random(seed);c.set_line_cap(1);L=sorted((r.random(),r.random(),r.random()) for _ in range(n))
    for v,h,z in L:
        y=y0+(y1-y0)*v;x=x0+(x1-x0)*h;s=.45+.9*v
        if skip and skip(x,y): continue
        c.set_source_rgba(.16+.16*z+.10*v,.25+.16*z+.08*v,.12+.05*z,.9);c.set_line_width(2.2*s+.6)
        for d in(-1,0,1): c.move_to(x+d*4*s,y);c.curve_to(x+d*5*s,y-10*s,x+d*9*s,y-16*s,x+d*12*s+2*math.sin(t*1.2+x),y-(24+6*z)*s);c.stroke()
def house(c,lit,who=1,t=0):   # a small house at night, one window
    c.set_source_rgb(.055,.062,.090);c.rectangle(230,330,620,430);c.fill();c.new_path();c.move_to(180,340);c.line_to(540,165);c.line_to(900,340);c.close_path();c.set_source_rgb(.030,.034,.052);c.fill();c.rectangle(720,195,56,90);c.fill()
    c.set_source_rgba(0,0,0,.25);c.set_line_width(3)
    for y in range(372,760,34): c.move_to(230,y);c.line_to(850,y);c.stroke()
    c.set_source_rgb(.10,.075,.065);c.rectangle(640,500,140,260);c.fill();c.set_source_rgb(.75,.52,.28);c.arc(760,640,7,0,7);c.fill()
    glow(c,430,560,520,AM,.62*lit);c.set_source_rgb(.05+.93*lit,.06+.70*lit,.09+.35*lit);c.rectangle(310,430,240,220);c.fill()
    if lit>.02:
        c.save();c.rectangle(310,430,240,220);c.clip();glow(c,430,520,190,(1,.96,.82),.7*lit)
        if who: bust(c,430,530+2*math.sin(t*1.2),92)
        c.restore()
    c.set_source_rgb(.030,.034,.052);c.set_line_width(12);c.rectangle(310,430,240,220);c.stroke()
    if not who: c.set_line_width(7);c.move_to(430,430);c.line_to(430,650);c.stroke()
def ground(c,lit,t,track=0):
    q=C.LinearGradient(0,760,0,1330);q.add_color_stop_rgb(0,.075,.115,.070);q.add_color_stop_rgb(.55,.12,.175,.095);q.add_color_stop_rgb(1,.02,.028,.03);c.set_source(q);c.rectangle(0,760,W,H);c.fill()
    # worn track crossing the grass
    on=lambda x,y:abs(y-(1075-.235*x+18*math.sin(x/150)))<26+x*-.004
    if track:
        c.set_source_rgba(.50,.375,.235,.9*track);c.new_path();P_=[(x,1075-.235*x+18*math.sin(x/150)) for x in range(-20,1121,30)]
        for i,(x,y) in enumerate(P_): (c.move_to if i==0 else c.line_to)(x,y-26+.006*x)
        for x,y in P_[::-1]: c.line_to(x,y+28-.006*x)
        c.close_path();c.fill()
    c.save();c.new_path();c.move_to(310,770);c.line_to(550,770);c.line_to(780,1130);c.line_to(150,1130);c.close_path();q=C.LinearGradient(0,770,0,1130);q.add_color_stop_rgba(0,1,.80,.45,.42*lit);q.add_color_stop_rgba(1,1,.8,.45,0);c.set_source(q);c.fill();c.restore()
    blades(c,-10,1090,785,1190,520,4,t,on if track else None)
def lawn(c,u,t,p,at):   # you, at your window; somebody walks straight across your grass, then another
    bg(c,430,520,(.16,.22,.38),1);r=random.Random(1)
    for i in range(40): c.set_source_rgba(.85,.9,1,.5*r.random());c.arc(r.random()*W,r.random()*300,1.8,0,7);c.fill()
    house(c,1,1,t);ground(c,1,t,.0)
    for d,h in((0,430),(2.15,400)):
        x=215+(u-d)*280 if d==0 else -120+(u-d)*300
        if x<-110: continue
        y=1080-.235*x
        for k in range(12):   # flattened prints left behind
            X=k*95+(20 if d else 0)
            if X<x-20: Y=1080-.235*X+(10 if k%2 else -8);c.save();c.translate(X,Y);c.scale(1,.42);c.new_path();c.arc(0,0,24,0,7);c.restore();c.set_source_rgba(.03,.045,.03,.75);c.fill()
        person(c,x,y+10,h,1,math.sin((u-d)*7.5),-.8)
SC['lawn']=lawn
def dine(c,t,d,cold,tilt=0):   # a table of friends under a lamp. cold: your own light goes out
    bg(c,430,560,(.50,.31,.17),.85);c.set_source_rgb(.02,.02,.028);c.set_line_width(5);c.move_to(540,0);c.line_to(540,250);c.stroke();cone(c,540,300,60,540,1100,430,.34,(1,.80,.50));glow(c,540,300,240,(1,.84,.56),.9)
    c.new_path();c.move_to(505,240);c.line_to(575,240);c.line_to(640,300);c.line_to(440,300);c.close_path();c.set_source_rgb(.03,.028,.035);c.fill()
    y=590+4*math.sin(t*2.1);head(c,500,y,225,1);c.set_source_rgb(.035,.028,.034);c.fill();rim(c,500,y,225,1,.7)
    c.save();c.translate(210,900);c.rotate(tilt);c.translate(-210,-900);y=490+(6*math.sin(t*5.5) if d else 0);head(c,210,y,330,1);c.set_source_rgb(*INK);c.fill();rim(c,210,y,330,1,1);c.restore()
    y=500+2*math.sin(t*1.2);head(c,870,y,320,-1);c.set_source_rgb(*INK);c.fill();c.save();head(c,870,y,320,-1);c.clip();glow(c,880,y+300,330,AM,.95*(1-cold));glow(c,900,y+300,330,(.30,.46,.80),.60*cold);c.restore();rim(c,870,y,320,-1,1-.35*cold)
    b=990;q=C.LinearGradient(0,b,0,b+300);q.add_color_stop_rgb(0,.52,.32,.17);q.add_color_stop_rgb(.3,.24,.15,.09);q.add_color_stop_rgb(1,.022,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgba(1,.82,.52,.6);c.rectangle(0,b,W,4);c.fill()
    for x in(230,540,850):
        c.save();c.translate(x,b+66);c.scale(1,.2);c.arc(0,0,118,0,7);c.restore();c.set_source_rgb(.90,.79,.62);c.fill();c.save();c.translate(x,b+62);c.scale(1,.2);c.arc(0,0,78,0,7);c.restore();c.set_source_rgb(.62,.42,.24);c.fill()
    for x in(385,700): candle(c,x,b+50,96,30,t)
def joke(c,u,t,p,at):
    e=at(-1);dine(c,t,1,ss(.6,2.0,u));bub(c,300,400,'classic you!',ss(.2,.5,u),1,-1,70);bub(c,790,415,'ha… yeah',ss(e-1.1,e-.7,u),0,1,58)
SC['joke']=joke
def say(c,u,t,p,at):   # the same table, later: this time your light stays on
    e=at(-1);v=ss(e-1.9,e-1.4,u);dine(c,t,0,1-ss(.3,1.6,u),.10*ss(e-.7,e+.3,u));glow(c,850,800,460,AM,.35*v);bub(c,740,395,'not that one.',v,1,1,78)
SC['say']=say
def shoe(c,x,y,a,s,al):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s);c.set_source_rgba(.05,.05,.035,al)
    c.save();c.translate(0,-9);c.scale(8,14);c.arc(0,0,1,0,7);c.restore();c.fill();c.save();c.translate(0,15);c.scale(6.5,8);c.arc(0,0,1,0,7);c.restore();c.fill();c.restore()
def path(c,u,t,p,at):   # from above: the pavement goes round the corner; the footprints do not
    c.set_source_rgb(.10,.15,.085);c.paint();r=random.Random(7)
    A,B=(60,985),(845,250);L=math.hypot(B[0]-A[0],B[1]-A[1]);ux,uy=(B[0]-A[0])/L,(B[1]-A[1])/L
    w=.12*ss(at(1),at(1)+1.4,u)+.88*ss(at(1)+1.2,at(2)+1.2,u)
    c.set_line_cap(1)
    for i in range(2300):
        x=r.random()*850;y=r.random()*985;z=r.random();dd=abs((x-A[0])*uy-(y-A[1])*ux)+z*26;k=1-w*max(0,1-dd/78)
        c.set_source_rgba(.17+.15*z,.27+.17*z,.12+.06*z,.85*k);c.set_line_width(3);a=-1.57+(z-.5)*1.6;c.move_to(x,y);c.line_to(x+math.cos(a)*20,y+math.sin(a)*20);c.stroke()
    if w>.1:   # bare earth
        for i in range(70):
            z=i/69;j=r.random();x=A[0]+(B[0]-A[0])*z+(j-.5)*26;y=A[1]+(B[1]-A[1])*z+(j-.5)*26;c.save();c.translate(x,y);c.arc(0,0,38+16*r.random(),0,7);c.restore();c.set_source_rgba(.56,.42,.26,.16*(w-.1)*1.1);c.fill()
    def slab(x,y,ww,hh,z): c.set_source_rgb(.40+.06*z,.36+.05*z,.31+.04*z);wrect(c,x+3,y+3,ww-6,hh-6,6);c.fill()
    c.set_source_rgb(.13,.115,.10);c.rectangle(0,985,W,170);c.rectangle(845,0,175,1155);c.fill()
    for i in range(6): slab(i*146-30,985,146,170,r.random())
    for i in range(8): slab(845,i*146-13,175,146,r.random())
    c.set_source_rgb(.045,.045,.055);c.rectangle(0,1155,W,H);c.rectangle(1020,0,60,H);c.fill()
    n=16;an=math.atan2(uy,ux)+1.571
    def walk(z0,off,al):
        for k in range(n):
            if k/n<=z0: s=1 if k%2 else -1;d=(k+.5)/n*L;shoe(c,A[0]+ux*d-uy*(s*17+off),A[1]+uy*d+ux*(s*17+off),an,1.55,al)
    f=at(0)+2.2;walk(ss(f-.1,f+2.6,u)*1.0 if u>f-.1 else -1,0,.80*(1-.75*w))
    walk((u-at(1)-.1)/1.3 if u>at(1)+.1 else -1,24,.75*(1-.6*w))
    if u>at(1)+1.3: walk((u-at(1)-1.3)/1.3,-26,.70*(1-.5*w))
    glow(c,800,960,760,(1,.80,.46),.42);q=C.RadialGradient(620,700,250,560,680,1000);q.add_color_stop_rgba(0,0,0,.02,0);q.add_color_stop_rgba(1,0,0,.02,.80);c.set_source(q);c.paint()
SC['path']=path
def around(c,u,t,p,at):   # the house was dark. on line 1 a light comes on; the walker stops, and takes the pavement
    v=ss(at(1)-.1,at(1)+.7,u);bg(c,430,520,(.14,.20,.35),.9+.1*v);house(c,.0+v,ss(.1,.4,v),t);ground(c,.0+v,t,1)
    q=C.LinearGradient(0,1105,0,1300);q.add_color_stop_rgb(0,.36,.31,.26);q.add_color_stop_rgb(1,.03,.028,.032);c.set_source(q);c.rectangle(0,1110,W,300);c.fill();c.set_source_rgba(0,0,0,.35);c.set_line_width(4)
    for x in range(-100,1200,170): c.move_to(x,1110);c.line_to(x-60,1300);c.stroke()
    s=at(1)+.9;x0=930-min(u,at(1)+.2)*105;xs=930-(at(1)+.2)*105;y0=lambda x:1088-.235*x
    if u<s: x,y,f,st=x0,y0(x0),-1,math.sin(u*6)*(u<at(1)+.2)
    else: z=ss(s,s+1.1,u);x=xs-60*z-max(0,u-s-.7)*150;y=y0(xs)+(1138-y0(xs))*z;f=-1;st=math.sin(u*6)
    person(c,x,y+12,430+(1138-y0(xs))*.25*ss(s,s+1.1,u),f,st,.8*v if u>s-.6 else .25)
SC['around']=around
