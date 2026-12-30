BL=(.45,.62,1)
def porc(c,x,b,s,f,q,t,warm=.8,ph=0,wf=None,sleep=0):   # a porcupine. b=ground, f=facing, q=quills 0 flat .. 1 up, wf=side the light is on
    r=random.Random(7+int(ph*10));wf=f if wf is None else wf;y0=math.sin(t*1.5+ph)*.012
    c.save();c.translate(x,b);c.scale(f*s,s);wl=wf*f
    c.set_line_cap(1)
    c.set_source_rgb(.030,.024,.028)
    for lx in(-.42,.34): wrect(c,lx-.10,-.22,.22,.22,.08);c.fill()   # feet
    def body(): c.new_path();c.move_to(-1.02,-.10);c.curve_to(-1.05,-.55,-.62,-.92,-.10,-.90-y0);c.curve_to(.35,-.88,.62,-.70,.78,-.55);c.curve_to(.98,-.50,1.12,-.34,1.20,-.20);c.curve_to(1.22,-.10,1.10,-.08,1.0,-.09);c.curve_to(.80,-.05,.60,-.05,.40,-.08);c.curve_to(0,-.02,-.6,-.02,-1.02,-.10);c.close_path()
    def quills(n,ln,back):
        Q=[]
        for i in range(n):
            v=(i+r.random()*.8)/n;a=math.pi*(1.02-.80*v);lay=r.random()*(.5 if not back else .12);R=1-lay
            px=-.20+math.cos(a)*.82*R;py=-.10-math.sin(a)*.78*R-y0;up=math.atan2(-math.sin(a)*1.0,math.cos(a)*.95);fl=math.pi*1.0+.42*(v-.35)*1.1+(.32 if v<.25 else 0)
            up=up%(2*math.pi)
            fl=(math.pi+.10+.40*v-(.55*(1-v/.35) if v<.35 else 0));ang=fl+(up-fl)*q+(r.random()-.5)*.16;l=ln*(.7+.5*r.random())*(.8+.2*q);Q.append((lay,px,py,ang,l))
        Q.sort()
        for lay,px,py,ang,l in Q:
            ex,ey=px+math.cos(ang)*l,py+math.sin(ang)*l
            if ey>-.03: ey=-.03
            lit=max(.12,min(1,.55+.55*wl*(px+.2)))*warm
            c.set_line_width(.020);c.set_source_rgb(.10+.20*lit,.075+.11*lit,.07+.05*lit);c.move_to(px,py);c.line_to(ex,ey);c.stroke()
            mx,my=px+(ex-px)*.55,py+(ey-py)*.55;c.set_line_width(.015);c.set_source_rgb(.26+.72*lit,.21+.55*lit,.19+.30*lit);c.move_to(mx,my);c.line_to(ex,ey);c.stroke()
    quills(120,.50,1);body();c.set_source_rgb(.050,.038,.040);c.fill_preserve();c.save();c.clip();glow(c,.9*wl,-.45,1.0,AM,.55*warm);c.restore();quills(210,.40,0)
    c.set_source_rgb(.09+.14*warm,.06+.075*warm,.055+.035*warm);c.new_path();c.move_to(.55,-.56);c.curve_to(.86,-.62,1.10,-.38,1.21,-.22);c.curve_to(1.23,-.11,1.08,-.09,.96,-.10);c.curve_to(.74,-.08,.54,-.26,.55,-.56);c.close_path();c.fill()
    c.set_source_rgb(.02,.015,.02);c.new_path();c.arc(1.19,-.20,.040,0,7);c.fill();c.set_line_width(.022)
    if sleep: c.new_path();c.arc(.90,-.37,.048,.2,2.9);c.stroke()
    else: c.new_path();c.arc(.90,-.37,.040,0,7);c.fill();c.set_source_rgb(1,.93,.78);c.new_path();c.arc(.915,-.385,.014,0,7);c.fill()
    c.set_source_rgb(.06,.04,.04);c.new_path();c.arc(.63,-.50,.075,0,7);c.fill();c.restore()
def snow(c,t,a=1,n=80):
    r=random.Random(21)
    for i in range(n): sp=60+r.random()*90;x=(r.random()*1180+30*math.sin(t*.6+i))%1180-50;y=(r.random()*1300+t*sp)%1300;c.set_source_rgba(.88,.92,1,a*(.25+.5*r.random()));c.arc(x,y,2+3.2*r.random(),0,7);c.fill()
def field(c,t,lum=1):   # a snowfield at night with a big low moon
    c.set_source_rgb(.020,.028,.050);c.paint();glow(c,540,520,1050,(.24,.36,.60),.95);glow(c,540,470,420,(1,.86,.62),.70*lum);c.set_source_rgb(.99,.90,.70);c.arc(540,470,150,0,7);c.fill();c.set_source_rgba(.80,.66,.46,.35)
    for a,b_,r_ in((490,430,34),(585,500,46),(520,550,22)): c.arc(a,b_,r_,0,7);c.fill()
    r=random.Random(6);c.set_source_rgb(.018,.026,.044)
    for i in range(13):
        x=i*92-20;h=150+r.random()*170
        if 330<x<760: h*=.45
        for k in range(3): w=62-k*14;yy=925-h*k/3.2;c.new_path();c.move_to(x-w,yy);c.line_to(x+w,yy);c.line_to(x,yy-h*.55);c.close_path();c.fill()
    q=C.LinearGradient(0,900,0,1500);q.add_color_stop_rgb(0,.42,.47,.58);q.add_color_stop_rgb(.35,.17,.21,.31);q.add_color_stop_rgb(1,.03,.04,.07);c.set_source(q);c.new_path();c.move_to(0,925);c.curve_to(300,885,700,945,1080,905);c.line_to(1080,H);c.line_to(0,H);c.close_path();c.fill();glow(c,540,1010,430,(1,.80,.52),.38*lum,.3)
def shade(c,x,b,w): c.save();c.translate(x,b);c.scale(1,.12);c.arc(0,0,w,0,7);c.restore();c.set_source_rgba(.02,.03,.06,.55);c.fill()
def apart(c,u,t,p,at):   # two porcupines in the snow. one takes a step, the quills go up, it steps back
    field(c,t);s=142;g=ss(.35,1.1,u)*(1-ss(1.5,2.0,u));k=.10+.90*ss(1.0,1.45,u)*(1-.55*ss(4.2,5.4,u));bk=ss(1.5,2.1,u)*34
    xa=258+95*g-bk*.6;xb=822+bk*.3;hop=-14*abs(math.sin(u*14))*(1 if .35<u<1.1 else 0)
    shade(c,xa,1052,190);shade(c,xb,1052,190);porc(c,xa,1050+hop,s,1,k,t,.85,0);porc(c,xb,1050,s,-1,k,t,.85,1.3);snow(c,t,.9)
SC['apart']=apart
def huddle(c,u,t,p,at):   # close for warmth, pricked, apart; close again; then a distance they can bear
    field(c,t);e1=at(1);e2=at(2)
    d=250-0*u;close=lambda a,b:ss(a,b,u)
    D=285-128*close(e1-.1,e1+1.3)+118*close(e1+2.15,e1+2.5)-90*close(e2-.2,e2+.7)+46*close(e2+1.3,e2+2.2)
    q=.15+.85*close(e1+1.8,e1+2.15)-.75*close(e2-.4,e2+.4)+.35*close(e2+.9,e2+1.3)
    hop=-26*math.sin(math.pi*min(1,max(0,(u-e1-2.15)/.4)));s=142
    for sg,ph in((-1,0),(1,1.3)): shade(c,540+sg*D,1052,190);porc(c,540+sg*D,1050+hop,s,-sg,max(0,min(1,q)),t,.85,ph)
    w=ss(e1+1.8,e1+2.1,u)*(1-ss(e1+2.3,e1+2.7,u))
    if w>0:
        c.set_source_rgba(1,.90,.62,w);c.set_line_width(7);c.set_line_cap(1)
        for i in range(7): a=-math.pi*(i+.5)/7;c.move_to(540+math.cos(a)*60,860+math.sin(a)*60);c.line_to(540+math.cos(a)*115,860+math.sin(a)*115);c.stroke()
    snow(c,t,1,120)
SC['huddle']=huddle
def chain(c,u,t,p,at):   # a front door on its chain: a strip of light, somebody outside. open=1: the chain drops and the door opens
    op=p.get('open');v=ss(3.6,5.6,u) if op else 0;sl=ss(2.9,3.4,u) if op else 0;b=1090;w=120+250*v+(0 if op else -34*ss(1.7,2.3,u))
    c.set_source_rgb(.030,.030,.042);c.paint();glow(c,430,650,1000,AM,.30+.25*v);floor(c,b,.4+.4*v)
    X=290;c.set_source_rgb(.10,.13,.21);c.rectangle(X,250,w,b-250);c.fill()   # outside: snowy night and a porch lamp
    c.save();c.rectangle(X,250,w,b-250);c.clip();glow(c,X+w*.5,470,560,(1,.78,.46),1.0);glow(c,X+w*.5,400,170,(1,.92,.70),.9);c.set_source_rgb(.50,.46,.44);c.rectangle(X,1010,w,90);c.fill();person(c,X+58+90*v,1070,560,1,0,.8);snow(c,t,.8,60);c.restore()
    q=C.LinearGradient(0,b,0,1500);q.add_color_stop_rgba(0,1,.78,.46,.50);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(X,b);c.line_to(X+w,b);c.line_to(X+w*1.7,1500);c.line_to(X-30,1500);c.close_path();c.fill()
    # the door leaf, seen from inside, with panels
    x2=X+w;dw=470-150*v;q=C.LinearGradient(x2,0,x2+dw,0);q.add_color_stop_rgb(0,.40,.24,.14);q.add_color_stop_rgb(.25,.21,.13,.09);q.add_color_stop_rgb(1,.085,.060,.055);c.set_source(q);c.new_path();c.move_to(x2,250);c.line_to(x2+dw,250-50*(.3+v));c.line_to(x2+dw,b+50*(.3+v));c.line_to(x2,b);c.close_path();c.fill()
    c.set_source_rgba(.03,.02,.02,.65);c.set_line_width(7)
    for y,h in((330,290),(720,290)): c.rectangle(x2+dw*.20,y,dw*.60,h);c.stroke()
    c.set_source_rgb(.050,.044,.050);c.set_line_width(30);c.move_to(X-15,b);c.line_to(X-15,235);c.line_to(x2+dw+10,235);c.stroke()
    c.set_source_rgb(.90,.64,.32);c.arc(x2+44,700,22,0,7);c.fill();glow(c,x2+40,700,80,AM,.5)
    # chain
    ax,ay=X-15,560;bx,by=x2+62,560;c.set_source_rgb(.85,.62,.33);wrect(c,ax-20,ay-30,34,60,8);c.fill();wrect(c,x2+34,by-15,130*(1-.3*v),30,12);c.fill()
    n=9;c.set_line_width(7)
    for i in range(n):
        z=(i+.5)/n;x=ax+(bx-ax)*z;y=ay+ (18+ (34*ss(1.7,2.3,u) if not op else 0))*math.sin(z*math.pi)+2*math.sin(t*2+i);xd=ax+4*math.sin(t*3+i*.5)*(1-ss(3.4,5,u));yd=ay+30+i*22;xx=x+(xd-x)*sl;yy=y+(yd-y)*sl
        c.save();c.translate(xx,yy);c.rotate(1.57*sl+(.25 if i%2 else -.25));c.scale(1.35 if i%2 else 1.2,.62 if i%2 else .85);c.new_path();c.arc(0,0,13,0,7);c.restore();c.set_source_rgb(.98,.76,.44);c.stroke()
SC['chain']=chain
def manners(c,u,t,p,at):   # one very long table, one person at each end, two candles, all that polite space
    bg(c,540,560,(.13,.15,.24),.9);b=930
    for x in(150,930): glow(c,x,680,420,AM,.55)
    for x,f in((120,1),(960,-1)): yy=560+3*math.sin(t*1.2+f);head(c,x,yy,215,f);c.set_source_rgb(*INK);c.fill();rim(c,x,yy,215,f,1)
    q=C.LinearGradient(0,b,0,b+150);q.add_color_stop_rgb(0,.80,.72,.62);q.add_color_stop_rgb(1,.30,.24,.22);c.set_source(q);c.rectangle(60,b,960,120);c.fill();c.set_source_rgba(.1,.07,.07,.25)
    for i in range(9): c.new_path();c.move_to(90+i*112,b+120);c.line_to(110+i*112,b+14);c.line_to(126+i*112,b+120);c.close_path();c.fill()
    c.set_source_rgb(.03,.025,.03)
    for x in(110,940): c.rectangle(x,b+120,28,170)
    c.fill()
    for x in(330,750): candle(c,x,b+4,150,40,t+x)
    for x in(215,865): c.save();c.translate(x,b+6);c.scale(1,.18);c.arc(0,0,64,0,7);c.restore();c.set_source_rgb(.97,.92,.83);c.fill();
    # a ruler of dots: the distance
    v=ss(1.0,2.6,u);n=17
    for i in range(n):
        z=abs(i-(n-1)/2)/((n-1)/2)
        if z<=v: c.set_source_rgba(*AM,.85);c.arc(300+i*30,640,5,0,7);c.fill()
SC['manners']=manners
def den(c,u,t,p,at):   # a hollow under the roots, snow above, two porcupines asleep side by side. the quills go down
    c.set_source_rgb(.020,.028,.050);c.paint();glow(c,540,260,700,(.22,.32,.54),.9);snow(c,t,.9,90)
    q=C.LinearGradient(0,400,0,1500);q.add_color_stop_rgb(0,.085,.060,.052);q.add_color_stop_rgb(1,.018,.014,.018);c.set_source(q);c.new_path();c.move_to(0,440);c.curve_to(250,380,420,330,540,335);c.curve_to(700,330,860,400,1080,430);c.line_to(1080,H);c.line_to(0,H);c.close_path();c.fill()
    c.set_source_rgb(.72,.77,.88);c.new_path();c.move_to(0,440);c.curve_to(250,380,420,330,540,335);c.curve_to(700,330,860,400,1080,430);c.line_to(1080,462);c.curve_to(860,425,700,358,540,366);c.curve_to(420,360,250,415,0,474);c.close_path();c.fill()
    c.set_source_rgb(.040,.032,.036);c.new_path();c.move_to(455,350);c.curve_to(490,250,480,160,470,60);c.line_to(620,60);c.curve_to(605,170,610,260,650,350);c.close_path();c.fill()
    c.save();c.new_path();c.move_to(95,1075);c.curve_to(70,700,280,505,540,505);c.curve_to(800,505,1010,700,985,1075);c.close_path();c.set_source_rgb(.17,.095,.055);c.fill_preserve();c.clip();glow(c,540,800,620,AM,.85);glow(c,540,900,330,(1,.84,.55),.50);c.restore()
    c.set_source_rgb(.055,.036,.032);c.set_line_cap(1)
    for x0,x1,x2,y2,w in((470,330,210,760,24),(520,480,430,640,18),(600,690,820,720,24),(570,600,640,620,14)): c.set_line_width(w);c.move_to(x0,400);c.curve_to(x0,500,x1,520,x2,y2);c.stroke()
    e=at(1);q_=.62*(1-ss(e+.7,e+3.0,u));br=.012*math.sin(t*1.3)
    q=C.LinearGradient(0,1040,0,1130);q.add_color_stop_rgb(0,.34,.19,.09);q.add_color_stop_rgb(1,.05,.035,.03);c.set_source(q);c.rectangle(95,1050,890,70);c.fill()
    s=172;sl=1 if u>e+2.0 else 0;porc(c,345,1064,s,1,q_,t,1,0,sleep=sl);porc(c,742,1064,s*(1+br),-1,q_,t,1,1.3,sleep=sl)
SC['den']=den
