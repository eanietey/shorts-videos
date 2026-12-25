def flakes(c,t,a=1,n=120,b=1160,seed=3,x0=0,x1=1080,skip=None):
    r=random.Random(seed)
    for i in range(n):
        z=r.random();x=x0+r.random()*(x1-x0)+26*math.sin(t*.8+i);y=-40+((r.random()*1300+t*(70+90*z))%(b+40))
        if skip and skip(x,y): continue
        c.set_source_rgba(.88,.92,1,a*(.25+.55*z));c.arc(x,y,2+4.2*z,0,7);c.fill()
def snowfloor(c,b,warm=.4):
    q=C.LinearGradient(0,b,0,b+420);q.add_color_stop_rgb(0,.30+.22*warm,.33+.10*warm,.42);q.add_color_stop_rgb(.3,.13,.14,.19);q.add_color_stop_rgb(1,.014,.014,.02);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
def cap(c,x,y,w,h,a=1):   # a soft lying of snow on top of something: w wide, h thick
    if h<1: return
    c.new_path();c.move_to(x-w/2,y+3);c.curve_to(x-w*.48,y-h*1.1,x-w*.2,y-h,x,y-h*1.05);c.curve_to(x+w*.25,y-h,x+w*.48,y-h*1.0,x+w/2,y+3);c.close_path();c.set_source_rgba(.88,.91,.98,a);c.fill()
def shelter(c,b,sn=20,lit=1,x0=130,x1=740):   # a bus stop at night
    top=470;c.set_source_rgba(.10,.15,.24,.55);c.rectangle(x0+20,top+20,x1-x0-40,b-top-20);c.fill()
    cone(c,(x0+x1)/2,top+16,230,(x0+x1)/2,b+10,330,.42*lit,(1,.80,.50));glow(c,(x0+x1)/2,top+40,330,(1,.82,.54),.55*lit)
    c.set_source_rgb(.022,.026,.038)
    for x in(x0+16,x1-30): c.rectangle(x,top,14,b-top);c.fill()
    c.rectangle(x0-24,top-22,x1-x0+48,30);c.fill();c.set_source_rgba(1,.86,.60,.9*lit);c.rectangle((x0+x1)/2-170,top+8,340,9);c.fill()
    cap(c,(x0+x1)/2,top-22,x1-x0+44,sn);c.set_source_rgb(.03,.03,.042);c.rectangle(x0+50,b-150,210,16);c.fill();c.rectangle(x0+74,b-140,12,140);c.fill();c.rectangle(x0+224,b-140,12,140);c.fill()
def signpost(c,x,b):   # the bus sign
    c.set_source_rgb(.03,.034,.05);c.rectangle(x-6,400,12,b-400);c.fill();wrect(c,x-68,330,136,150,20);c.set_source_rgb(.78,.50,.23);c.fill();txt(c,'BUS',x,424,52,(.10,.06,.04),1,'Wise Serif',track=4)
def stop(c,u,t,p,at):   # four people wait for a bus in the snow. three of them give up and walk away; one stays
    bg(c,430,640,(.12,.17,.29),1);b=1090;snowfloor(c,b,.6);shelter(c,b,26);signpost(c,890,b);pool(c,440,b+30,400,.55)
    for i,(x,h,s) in enumerate(((230,425,.35),(330,440,.6),(560,425,.12))):
        v=max(0,u-s);k=ss(0,.3,v);X=x-(v*250)*k
        if X>-120: person(c,X,b+26,h,-1 if v>0 else 1,math.sin(v*8)*k,-.7 if v>0 else .7)
    person(c,655,b+30,470,1,0,-.95);cap(c,660,b+30-450,62,10);flakes(c,t,1,150,skip=lambda x,y:130<x<740 and y>450)
SC['stop']=stop
def hour(c,u,t,p,at):   # close: the one who waits, snow growing on them, the clock going round forty minutes. clock runs from line 0 to the end of line 1
    bg(c,700,520,(.12,.17,.30),1);k=ss(at(0)-.2,at(1)+.9,u);x,y,r=735,520,215
    c.set_source_rgb(.025,.03,.044);c.rectangle(x-13,y+r-10,26,900);c.fill();glow(c,x,y,520,AM,.40);c.set_source_rgb(.93,.80,.58);c.arc(x,y,r,0,7);c.fill();c.set_source_rgb(.05,.045,.055);c.set_line_width(20);c.arc(x,y,r+8,0,7);c.stroke()
    a0=-math.pi/2;a1=a0+k*math.pi*2*40/60;c.new_path();c.move_to(x,y);c.arc(x,y,r-22,a0,a1);c.close_path();c.set_source_rgba(.78,.38,.12,.55);c.fill()
    for i in range(12): a=i*math.pi/6;c.set_source_rgb(.10,.07,.06);c.set_line_width(10 if i%3==0 else 5);c.move_to(x+math.cos(a)*r*.80,y+math.sin(a)*r*.80);c.line_to(x+math.cos(a)*r*.91,y+math.sin(a)*r*.91);c.stroke()
    c.set_line_cap(1);c.set_line_width(12);c.move_to(x,y);c.line_to(x+math.cos(a1)*r*.76,y+math.sin(a1)*r*.76);c.stroke();h=math.pi/2+math.pi*.67+k*math.pi/9;c.set_line_width(18);c.move_to(x,y);c.line_to(x+math.cos(h)*r*.48,y+math.sin(h)*r*.48);c.stroke();c.arc(x,y,17,0,7);c.fill();cap(c,x,y-r-16+10,230,34+22*k)
    hx,hy=270,560+3*math.sin(t*1.3);head(c,hx,hy,400,1);c.set_source_rgb(*INK);c.fill();rim(c,hx,hy,400,1,1)
    c.save();c.new_path();head(c,hx,hy,400,1);c.clip()   # snow lying on the hair and shoulders
    c.restore();g=12+40*k;c.set_source_rgba(.88,.91,.98,.96)
    c.new_path();pts=[HP[i] for i in range(0,len(HP))];top=[(a,q) for a,q in pts if q<.13 and -.36<a<.30]
    top.sort();c.move_to(hx+top[0][0]*400,hy+top[0][1]*400)
    for a,q in top: c.line_to(hx+a*400,hy+q*400+2)
    for a,q in reversed(top): e=1-min(1,abs((a+.03)/.34))**3;c.line_to(hx+a*400,hy+q*400-g*e)
    c.close_path();c.fill();flakes(c,t,1.1,130,b=1300,seed=8)
SC['hour']=hour
def ticket(c,x,y,rot,price,sub,a,s=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);glow(c,0,0,420,AM,.42*a);wrect(c,-300,-120,600,240,22);k=.30+.70*a;c.set_source_rgb(.90*k,.72*k,.46*k);c.fill()
    c.set_source_rgb(.06,.055,.075)
    for yy in(-120,120): c.arc(130,yy,20,0,7);c.fill()
    c.set_dash([10,12]);c.set_line_width(4);c.set_source_rgba(.12,.07,.04,.7);c.move_to(130,-92);c.line_to(130,92);c.stroke();c.set_dash([])
    # a small mountain
    c.set_source_rgba(.14,.085,.05,.9);c.new_path();c.move_to(152,62);c.line_to(200,-28);c.line_to(222,8);c.line_to(240,-14);c.line_to(284,62);c.close_path();c.fill()
    txt(c,'SKI TRIP',-86,-46,40,(.14,.085,.05),.95,'Wise Serif',track=6);txt(c,price,-86,38,84,(.14,.085,.05),1,'Wise Serif');txt(c,sub,-86,94,50,(.14,.085,.05),.95,'Wise Ital');c.restore()
def tickets(c,u,t,p,at):   # two paid tickets for the same weekend. line 1: more than half reach for the dearer, duller one
    bg(c,540,600,(.10,.13,.21),.9);v=ss(at(1)-.1,at(1)+1.1,u);a=ss(-.3,.5,u);b=ss(2.0,2.8,u)
    c.set_source_rgb(.03,.032,.045);c.set_line_width(5);c.move_to(540,0);c.line_to(540,215);c.stroke();cone(c,540,262,60,540,1160,420,.24);glow(c,540,266,170,(1,.83,.56),.8);c.new_path();c.move_to(502,212);c.line_to(578,212);c.line_to(620,266);c.line_to(460,266);c.close_path();c.fill()
    ticket(c,540+(1-a)*90,520-10*v,-.05,'$100','less fun',a*(.72+.28*v),1+.07*v);ticket(c,540-(1-b)*90,895+15*v,.04,'$50','more fun',b*(1-.72*v),1-.05*v)
    txt(c,'the same weekend',540,718,54,CW,.9*ss(3.2,3.9,u),'Wise Ital')
SC['tickets']=tickets
def well(c,u,t,p,at):   # somebody stands at a dark well and keeps throwing coins in after the first one
    bg(c,600,560,(.10,.14,.24),1);b=1080;glow(c,430,700,560,AM,.34);floor(c,b,.5);pool(c,440,b+30,430,.55)
    x=350;person(c,x,b+30,560,1,0,.95);wx=740
    for j in range(12):
        z=(u-(-.25+j*.72))/.95
        if 0<z<1:
            X=x+175+(wx-x-175)*z;Y=b-405-250*math.sin(math.pi*min(1,z*.92))*1.0+330*z**2.2;glow(c,X,Y,70,AM,.6);c.save();c.translate(X,Y);c.scale(abs(math.cos(z*9+j))*.8+.2,1);c.arc(0,0,21,0,7);c.restore();c.set_source_rgb(1,.80,.42);c.fill()
    d=(u+.25)%.72;s=math.sin(min(1,d/.72)*math.pi);c.set_source_rgb(.014,.016,.024);c.set_line_width(36);c.set_line_cap(1);c.set_line_join(1);c.move_to(x+26,b-395);c.line_to(x+100,b-330-20*s);c.line_to(x+165,b-355-60*s);c.stroke();c.set_line_width(4);c.set_source_rgba(*AM,.8);c.move_to(x+108,b-352-20*s);c.line_to(x+165,b-375-60*s);c.stroke()
    # the well
    c.save();c.translate(wx,b-190);c.scale(1,.22);c.arc(0,0,190,0,7);c.restore();c.set_source_rgb(.008,.008,.012);c.fill_preserve();c.set_line_width(20);c.set_source_rgb(.30,.215,.15);c.stroke()
    q=C.LinearGradient(wx-190,0,wx+190,0);q.add_color_stop_rgb(0,.34,.23,.14);q.add_color_stop_rgb(.5,.13,.10,.09);q.add_color_stop_rgb(1,.035,.035,.05);c.set_source(q);c.new_path();c.move_to(wx-200,b-190);c.curve_to(wx-190,b-134,wx+190,b-134,wx+200,b-190);c.line_to(wx+190,b+40);c.curve_to(wx+150,b+84,wx-150,b+84,wx-190,b+40);c.close_path();c.fill()
    c.set_source_rgba(0,0,0,.45);c.set_line_width(5)
    for r_ in range(4):
        y=b-146+r_*52
        c.move_to(wx-194,y-22);c.curve_to(wx-150,y+26,wx+150,y+26,wx+194,y-22);c.stroke()
        for k in range(5): X=wx-150+k*75+(38 if r_%2 else 0)-18;e=30*math.sqrt(max(0,1-((X-wx)/200)**2));c.move_to(X,y-22+e*1.15);c.line_to(X,y+28+e*1.15);c.stroke()
SC['well']=well
def desk(c,u,t,p,at):   # late, a fat book you do not like, still a long way to the end
    bg(c,540,560,(.11,.13,.20),.95);b=860;q=C.LinearGradient(0,b,0,b+420);q.add_color_stop_rgb(0,.44,.27,.145);q.add_color_stop_rgb(.35,.20,.125,.08);q.add_color_stop_rgb(1,.022,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    glow(c,700,640,620,AM,.45);hx,hy=250,455+8*ss(.5,3,u)+3*math.sin(t*1.2);head(c,hx,hy,330,1);c.set_source_rgb(*INK);c.fill();rim(c,hx,hy,330,1,1)
    c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgba(1,.80,.50,.4);c.rectangle(0,b,W,3);c.fill()
    X=690;Y=b+70   # open book, thin left, fat right
    c.set_source_rgba(0,0,0,.4);c.save();c.translate(X,Y+18);c.scale(1,.12);c.arc(0,0,330,0,7);c.restore();c.fill()
    for sgn,th in((-1,26),(1,120)):
        for i in range(int(th/6),-1,-1):
            y=Y-i*6;k=.55+.45*(1-i%2*.5);c.new_path();c.move_to(X,y);c.curve_to(X+sgn*90,y-46,X+sgn*220,y-34,X+sgn*(292-i*.6),y-10);c.line_to(X+sgn*(292-i*.6),y-4);c.curve_to(X+sgn*220,y-28,X+sgn*90,y-40,X,y+6);c.close_path();c.set_source_rgb(.86*k,.72*k,.52*k);c.fill()
    # a page that will not finish turning
    z=(u*.42)%1;an=math.pi*(1-ss(.1,.8,z));ex=X-math.cos(an)*0+math.cos(math.pi-an)*285;ey=Y-60-math.sin(an)*230
    if .1<z<.8: c.new_path();c.move_to(X,Y-18);c.curve_to(X+(ex-X)*.3,Y-90-(Y-60-ey)*.5,X+(ex-X)*.7,ey-30,ex,ey);c.line_to(ex,ey+26);c.curve_to(X+(ex-X)*.7,ey+10,X+(ex-X)*.3,Y-60-(Y-60-ey)*.4,X,Y);c.close_path();c.set_source_rgba(1,.88,.66,.92);c.fill()
    candle(c,965,b+20,170,60,t)
SC['desk']=desk
def go(c,u,t,p,at):   # the bus stop again. line 1: one window lights up at the end of the street, and the one who waited steps out into the snow
    bg(c,560,620,(.12,.17,.29),1);b=1090;v=max(0,u-at(1)-.1);w=ss(at(1)-.3,at(1)+.7,u);c.save()
    c.set_source_rgb(.030,.038,.060);c.new_path();c.move_to(760,b);c.line_to(760,790);c.line_to(880,690);c.line_to(1000,790);c.line_to(1000,b);c.close_path();c.fill();cap(c,880,722,150,16,.5);glow(c,880,880,330,AM,.65*w);c.set_source_rgb(.05+.93*w,.06+.72*w,.09+.36*w);c.rectangle(835,840,90,100);c.fill();c.set_source_rgb(.03,.036,.055);c.rectangle(876,840,8,100);c.rectangle(835,886,90,8);c.fill();c.restore()
    snowfloor(c,b,.6);c.save();c.translate(-90,0);shelter(c,b,58,1-.25*w,130,600);c.restore();pool(c,280,b+30,330,.5)
    d=min(v,5)*62*ss(0,.4,v);x=400+d
    for i in range(int(d//34)): c.save();c.translate(392+i*34,b+44+(8 if i%2 else 0));c.scale(12,4.5);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.05,.06,.10,.75);c.fill()
    m=ss(0,.4,v);person(c,x,b+30,470,1,math.sin(v*5.2)*m*.9,.35+.6*w);cap(c,x+6,b+30-450,62,20*(1-.5*w))
    flakes(c,t,1,150,skip=lambda X,y:40<X<510 and y>450)
SC['go']=go
