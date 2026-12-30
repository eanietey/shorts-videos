def rings(c,x,y,u,a,n=3,r=150,a0=-2.6,a1=-.5):
    for i in range(n):
        z=u-i*.13
        if 0<z<1: c.new_path();c.arc(x,y,30+r*z,a0,a1);c.set_line_width(7*(1-z)+1);c.set_line_cap(1);c.set_source_rgba(1,.80,.50,a*(1-z));c.stroke()
def step_t(u,t0,dt): return (u-t0)/dt
def stairs(c,u,t,p,at):   # someone climbing toward the light
    c.set_source_rgb(.03,.028,.036);c.paint();q=C.LinearGradient(0,150,0,1200);q.add_color_stop_rgb(0,.34,.22,.13);q.add_color_stop_rgb(1,.07,.05,.05);c.set_source(q);c.rectangle(0,0,W,1250);c.fill()
    glow(c,770,330,900,AM,.75);x0,y0,sw,sh=-60,1190,140,88;f=1+.03*math.sin(t*8)
    c.set_source_rgba(1,.86,.6,.9);c.set_line_width(5);c.move_to(770,0);c.line_to(770,205);c.stroke();c.new_path();c.move_to(715,275);c.line_to(745,205);c.line_to(795,205);c.line_to(825,275);c.close_path();c.set_source_rgb(.05,.04,.04);c.fill();glow(c,770,290,170*f,(1,.86,.6),1);c.arc(770,284,20,0,7);c.set_source_rgb(1,.95,.82);c.fill()
    # the steps
    c.new_path();c.move_to(x0,1300)
    for i in range(9): c.line_to(x0+i*sw,y0-i*sh);c.line_to(x0+(i+1)*sw,y0-i*sh)
    c.line_to(W+80,1300);c.close_path();c.set_source_rgb(.018,.02,.03);c.fill()
    for i in range(9): c.move_to(x0+i*sw,y0-i*sh);c.line_to(x0+(i+1)*sw,y0-i*sh);c.set_line_width(6);c.set_source_rgba(1,.76,.45,.35+.06*i);c.stroke()
    # rail
    c.set_line_width(13);c.set_source_rgb(.02,.02,.03);[ (c.move_to(x0+(i+.5)*sw,y0-i*sh),c.line_to(x0+(i+.5)*sw,y0-i*sh-190),c.stroke()) for i in range(9)];c.set_line_width(20);c.move_to(x0+.3*sw,y0-185);c.line_to(x0+8.9*sw,y0-8.6*sh-185);c.stroke()
    s=max(0,min(5.2,(u+.35)/.62));k=int(s);z=s-k;e=ss(.25,.95,z);X=x0+(1.5+k+e)*sw;Y=y0-(1+k+e)*sh-14*math.sin(e*math.pi)
    person(c,X,Y,390,1,math.sin(z*math.pi)*.8,.9);rings(c,X,Y,z*1.25,.95 if s<5.2 else 0,3,190,-2.9,-.25)
    c.set_line_width(20);c.set_source_rgba(.02,.02,.03,1)
def shoe(c,x,y,s,a,rot,col,side=1):   # one shoe print, seen from above, toe up
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*side,s);c.set_source_rgba(*col,a)
    c.new_path();c.move_to(-14,-62);c.curve_to(18,-72,34,-40,27,-6);c.curve_to(24,10,20,16,17,22);c.line_to(-17,22);c.curve_to(-26,-4,-34,-46,-14,-62);c.close_path();c.fill();c.new_path();c.move_to(-17,34);c.line_to(16,34);c.curve_to(22,74,-22,76,-17,34);c.close_path();c.fill();c.restore()
def pair(c,x,y,s,a,col): shoe(c,x-34*s,y,s,a,-.08,col,-1);shoe(c,x+34*s,y-10*s,s,a,.08,col,1)
def prints(c,u,t,p,at):   # one of eight, then two of three
    bg(c,540,640,(.16,.17,.25),.9);k=at(1);o=ss(k-.25,k+.15,u);DIM=(.42,.45,.55)
    if o<1:
        l=at(0)+7.4
        for i in range(8):
            x=180+(i%4)*240;y=430+(i//4)*380;e=ss(.1+i*.16,.4+i*.16,u)*(1-o);on=i==5;g=ss(l,l+.4,u) if on else 0
            if g>0: glow(c,x,y,230,AM,.6*g*(1-o))
            pair(c,x,y,1.45,e*(.95 if on else .95-.55*ss(l,l+.4,u)),tuple(DIM[j]+(AM[j]-DIM[j])*g for j in range(3)))
    if o>0:
        for i in range(3):
            x=215+i*325;y=640;g=ss(k+.55+i*.35,k+.9+i*.35,u) if i<2 else 0
            if g>0: glow(c,x,y,340,AM,.7*g)
            pair(c,x,y,1.95,o*(.95 if i<2 else .55),tuple(DIM[j]+(AM[j]-DIM[j])*g for j in range(3)))
def ear(c,u,t,p,at):   # sound arriving at someone in the dark
    bg(c,300,660,(.36,.23,.14),.8);x,y,s=640,250,760;glow(c,150,700,620,AM,.55+.1*math.sin(t*5))
    for i in range(6):
        z=((u*.55+i/6)%1);r=60+620*z;c.new_path();c.arc(60,650,r,-.62,.62);c.set_line_width(10*(1-z)+2);c.set_source_rgba(1,.80,.50,.75*(1-z)*ss(0,.4,u));c.stroke()
    head(c,x,y,s,-1);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s,-1,.9);a=ss(2.4,3.6,u)
    c.save();head(c,x,y,s,-1);c.clip();glow(c,x+20,y+400,420,AM,.55*a);c.restore();pair(c,x+15,y+350,1.5,a,(1,.88,.66))
def walks(c,u,t,p,at):   # three ways of coming home, seen from above
    c.set_source_rgb(.05,.036,.032);c.paint();k,l=at(1),at(2)
    for i in range(9): c.set_source_rgba(.62,.38,.21,.20 if i%2 else .27);c.rectangle(i*122,0,118,1500);c.fill()
    glow(c,540,560,900,AM,.45)
    a=1-ss(k-.3,k,u);b=ss(k-.1,k+.1,u)*(1-ss(l-.3,l,u));d=ss(l-.1,l+.1,u);PC=(.03,.025,.03)
    if a>0:   # tired: small, close, dragging
        for i in range(8):
            e=ss(.05+i*.21,.22+i*.21,u)*a;y=1080-i*112;sd=1 if i%2 else -1;c.set_source_rgba(.03,.025,.03,.35*e);c.rectangle(540+sd*52-16,y+60,32,54);c.fill();shoe(c,540+sd*52,y,1.25,e,sd*.22,PC,sd)
    if b>0:   # good news: big jumps, light around every one
        for i in range(5):
            e=ss(k+.1+i*.30,k+.2+i*.30,u)*b;y=1090-i*215;sd=1 if i%2 else -1;glow(c,540+sd*80,y,210,(1,.85,.55),.75*e*(1-.5*ss(k+.4+i*.3,k+1.2+i*.3,u)));shoe(c,540+sd*80,y,1.65,e,sd*.06,PC,sd)
    if d>0:   # stops at the door
        q=.5+.5*math.sin((u-l)*2.0);c.set_source_rgba(.02,.02,.028,d);c.rectangle(0,0,W,470);c.fill();c.set_source_rgba(.10,.07,.06,d);c.rectangle(240,0,600,470);c.fill();c.set_source_rgba(1,.84,.55,d);c.rectangle(240,462,600,13);c.fill();glow(c,540,480,520,(1,.8,.5),.75*d,.5)
        for i in range(4):
            e=ss(l+.1+i*.42,l+.28+i*.42,u);sd=1 if i%2 else -1;y=1130-i*150
            if i<2: shoe(c,540+sd*62,y,1.4,e*(1-.6*ss(l+1.6,l+2.2,u)),sd*.08,PC,sd)
            else: shoe(c,540+sd*62,640,1.55+.05*q,e,sd*.08,PC,sd)
        g=ss(l+2.0,l+2.6,u);glow(c,540,640,330+90*q,(1,.86,.62),.35*g)
def home(c,u,t,p,at):   # you at the gate. the window hears you
    k=at(1);o=ss(k+1.35,k+1.6,u);q=C.LinearGradient(0,0,0,1200);q.add_color_stop_rgb(0,.05,.08,.16);q.add_color_stop_rgb(1,.12,.17,.28);c.set_source(q);c.paint()
    r=random.Random(3);[ (c.arc(r.random()*W,r.random()*520,1.5+r.random()*2,0,7),c.set_source_rgba(.85,.9,1,.4+.4*r.random()),c.fill()) for i in range(60)]
    b=1120;glow(c,640,700,760,AM,.75*o);c.set_source_rgb(.022,.026,.042);c.new_path();c.move_to(330,b);c.line_to(330,560);c.line_to(290,560);c.line_to(650,300);c.line_to(1010,560);c.line_to(970,560);c.line_to(970,b);c.close_path();c.fill();c.rectangle(840,320,64,150);c.fill()
    def win(x,y,w,h,on):
        a,z=(.10,.14,.22),(1,.82,.50);c.set_source_rgb(*(a[i]+(z[i]-a[i])*on for i in range(3)));c.rectangle(x,y,w,h);c.fill()
        if on>.05: glow(c,x+w/2,y+h/2,300,(1,.82,.5),.55*on);c.save();c.rectangle(x,y,w,h);c.clip();bust(c,x+w*.5,y+h*.62,62);c.restore()
        c.set_source_rgb(.018,.02,.03);c.set_line_width(9);c.rectangle(x,y,w,h);c.move_to(x+w/2,y);c.line_to(x+w/2,y+h);c.stroke() if on<.05 else (c.new_path(),c.rectangle(x,y,w,h),c.stroke())
    win(420,650,180,200,o);win(720,650,180,200,0);c.set_source_rgb(.045,.045,.06);c.rectangle(590,890,130,230);c.fill();win(560,430,170,110,0) if 0 else None
    floor(c,b,.1+.35*o);
    if o>0: q=C.LinearGradient(0,b,0,1330);q.add_color_stop_rgba(0,1,.8,.5,.45*o);q.add_color_stop_rgba(1,1,.8,.5,0);c.set_source(q);c.new_path();c.move_to(420,b);c.line_to(600,b);c.line_to(560,1330);c.line_to(180,1330);c.close_path();c.fill()
    s=max(0,min(3.6,(u+.2)/.62));kk=int(s);z=s-kk;X=20+min(s,3.6)*52;person(c,X,1180,350,1,math.sin(z*math.pi)*(1 if kk%2 else -1) if s<3.6 else 0,.25+.7*o);rings(c,X,1180,z*1.2,.7 if s<3.6 else 0,2,120)
    c.set_source_rgb(.02,.022,.032);[ (c.rectangle(270+i*0,960,18,240),c.fill()) for i in(0,)];[ (c.rectangle(288+i*26,1000,8,180),c.fill()) for i in range(0)]
for n_ in('stairs','prints','ear','walks','home'): SC[n_]=globals()[n_]
