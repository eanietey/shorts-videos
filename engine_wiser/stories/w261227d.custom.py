def reasons(c,u,t,p,at):   # late, a list on the kitchen table. line 1 writes the reasons, line 2 strikes them out one by one
    bg(c,540,560,(.50,.31,.17),.75);b=250
    q=C.LinearGradient(0,150,0,1300);q.add_color_stop_rgb(0,.12,.075,.05);q.add_color_stop_rgb(.45,.40,.25,.14);q.add_color_stop_rgb(1,.03,.022,.026);c.set_source(q);c.rectangle(0,0,W,H);c.fill();c.set_line_width(3)
    for i in range(9): c.set_source_rgba(0,0,0,.22);c.move_to(0,130+i*150);c.curve_to(300,120+i*150,700,146+i*150,1080,128+i*150);c.stroke()
    glow(c,540,560,700,(1,.80,.50),.55)
    c.save();c.translate(505,645);c.rotate(-.035);c.set_source_rgba(0,0,0,.45);c.rectangle(-300,-420,640,880);c.fill();q=C.LinearGradient(-320,-430,320,430);q.add_color_stop_rgb(0,.99,.92,.78);q.add_color_stop_rgb(1,.80,.64,.44);c.set_source(q);c.rectangle(-320,-440,640,880);c.fill()
    c.set_source_rgba(.35,.22,.12,.28);c.set_line_width(2)
    for i in range(6): c.move_to(-280,-210+i*124);c.line_to(280,-210+i*124);c.stroke()
    ink=(.11,.075,.07);k=ss(-.45,.7,u);c.save();c.rectangle(-320,-440,60+600*k,260);c.clip();txt(c,'Why me?',0,-262,142,ink,1,'Wise Ital');c.restore()
    e1=at(1);e2=at(2);d=e2-e1-.5;ws=(('funny',.30),('useful',.48),('easy to be around',.70));pen=(-250+500*k,-300) if u<1.6 else None
    for i,(s,z) in enumerate(ws):
        y=-104+i*170;a=ss(e1+d*z,e1+d*z+(.45 if i<2 else .8),u);c.save();c.rectangle(-262,y-100,56+502*a,150);c.clip();txt(c,'%d.  %s'%(i+1,s),-262,y,74,ink,1,'Wise Ital','l');c.restore()
        if 0<a<1: pen=(-250+540*a,y-20)
        st=e2+.5+i*.85;h=ss(st,st+.35,u);c.select_font_face('Wise Ital');c.set_font_size(74);w=c.text_extents('%d.  %s'%(i+1,s))[4]
        if h>0: c.set_source_rgb(.60,.17,.09);c.set_line_width(8);c.set_line_cap(1);c.move_to(-180,y-18);c.curve_to(-180+(w-90)*h*.3,y-32,-180+(w-90)*h*.7,y-10,-180+(w-80)*h,y-26);c.stroke()
        if 0<h<1: pen=(-180+(w-80)*h,y-24)
    P=pen or (250,300);c.save();c.translate(*P);c.rotate(.62 if pen else 1.1);c.set_source_rgba(0,0,0,.3);c.rectangle(10,-292,26,290);c.fill();c.new_path();c.move_to(0,0);c.line_to(13,-46);c.line_to(-13,-46);c.close_path();c.set_source_rgb(.85,.66,.42);c.fill();c.set_source_rgb(.10,.10,.14);c.rectangle(-13,-300,26,254);c.fill();c.set_source_rgba(1,.75,.42,.7);c.rectangle(-13,-300,5,254);c.fill();c.restore()
    c.restore()
SC['reasons']=reasons
def ruff(c,x,y,s,f):   # the pleated collar of the fifteen hundreds
    c.save();c.translate(x,y);c.rotate(.10*f)
    for i in range(13): z=(i-6)/6;c.save();c.translate(z*s*.52,abs(z)**2*-s*.05);c.scale(s*.075,s*.15);c.arc(0,0,1,0,7);c.restore();q=.42+.45*max(0,z*f);c.set_source_rgb(q,q*.86,q*.66);c.fill()
    c.restore()
def tower(c,u,t,p,at):   # a round library at night: two friends at one table, then one chair is empty
    bg(c,540,600,(.40,.25,.14),.85);b=1080
    r=random.Random(6)
    for j in range(4):   # curved shelves of books
        y=lambda x,j=j:260+j*150+70*((x-540)/540)**2
        x=0
        while x<W:
            w=18+r.random()*26;h=70+r.random()*48;k=max(.16,1-abs(x-540)/620);cl=r.choice([(.40,.20,.11),(.30,.20,.13),(.22,.20,.19),(.46,.31,.16)]);c.set_source_rgb(*(q*k for q in cl));c.rectangle(x,y(x)+112-h,w-3,h);c.fill();x+=w
        c.set_source_rgb(.07,.045,.035);c.set_line_width(14);c.move_to(0,y(0)+118);c.curve_to(300,y(300)+100,780,y(780)+100,1080,y(1080)+118);c.stroke()
    c.set_source_rgba(.02,.018,.026,.45);c.rectangle(0,0,W,b);c.fill();glow(c,540,820,620,AM,.60)
    a=1-ss(at(0)+1.6,at(0)+3.6,u)
    c.set_source_rgb(.10,.065,.045)   # tall chair backs
    for x in(150,930): wrect(c,x-70,560,140,560,26);c.fill();c.set_source_rgba(1,.72,.40,.5);c.set_line_width(4);c.move_to(x+(70 if x<540 else -70),590);c.line_to(x+(70 if x<540 else -70),1000);c.stroke();c.set_source_rgb(.10,.065,.045)
    head(c,265,575,260,1);c.set_source_rgb(*INK);c.fill();rim(c,265,575,260,1,1);ruff(c,262,858,260,1)
    if a>.01: c.push_group();head(c,815,575,260,-1);c.set_source_rgb(*INK);c.fill();rim(c,815,575,260,-1,1);ruff(c,818,858,260,-1);c.pop_group_to_source();c.paint_with_alpha(a)
    q=C.LinearGradient(0,1030,0,1300);q.add_color_stop_rgb(0,.48,.29,.15);q.add_color_stop_rgb(1,.03,.022,.026);c.set_source(q);c.rectangle(0,1030,W,H);c.fill();candle(c,540,1062,190,60,t)
    c.set_source_rgb(.80,.64,.42);c.new_path();c.move_to(330,1100);c.line_to(470,1100);c.line_to(450,1062);c.line_to(346,1062);c.close_path();c.fill()
SC['tower']=tower
def margin(c,u,t,p,at):   # his printed book; years later the pen adds the missing words by hand
    c.set_source_rgb(.05,.034,.030);c.paint();glow(c,540,600,900,AM,.55)
    c.save();c.translate(540,640);c.rotate(.02);c.set_source_rgba(0,0,0,.5);c.rectangle(-446,-440,930,940);c.fill();q=C.LinearGradient(-460,-450,460,450);q.add_color_stop_rgb(0,.80,.65,.44);q.add_color_stop_rgb(.45,.97,.86,.66);q.add_color_stop_rgb(1,.72,.54,.34);c.set_source(q);c.rectangle(-460,-460,920,920);c.fill()
    r=random.Random(3);c.set_source_rgba(.13,.085,.06,.62)
    for i in range(19):
        y=-392+i*44;x=-404
        if i in(8,9,10): continue
        while x<96: w=min(20+r.random()*70,100-x);c.rectangle(x,y,w,13);c.fill();x+=w+13
    c.set_source_rgba(.95,.62,.26,.30);c.rectangle(-414,-62,524,126);c.fill()
    txt(c,'I feel this cannot',-152,-14,62,(.10,.065,.05),1,'Wise Serif');txt(c,'be expressed',-152,46,62,(.10,.065,.05),1,'Wise Serif')
    s=at(0)+1.2;L_=(('parce que',-60),('c’estoit luy,',10),('parce que',104),('c’estoit moy.',174));ink=(.27,.12,.05);pen=(210,-60)
    c.set_source_rgba(*ink,.8*ss(s-.3,s,u));c.set_line_width(4);c.move_to(112,30);c.line_to(136,-60);c.stroke()
    for i,(w,y) in enumerate(L_):
        a=ss(s+i*.62,s+i*.62+.56,u);c.save();c.rectangle(140,y-60,(8+300*a)*(a>0),90);c.clip();txt(c,w,146,y,54,ink,1,'Wise Ital','l');c.restore()
        if a>0: pen=(150+(150 if i%2==0 else 205)*a,y-6)
    if u<s: pen=(150+60*(1-ss(s-1.2,s,u)),-60-160*(1-ss(s-1.2,s,u)))
    c.save();c.translate(*pen);c.rotate(.55+.03*math.sin(t*14)*(1 if s<u<s+2.45 else 0))   # quill
    c.set_source_rgba(0,0,0,.18);c.new_path();c.move_to(12,0);c.curve_to(70,-160,90,-300,60,-420);c.curve_to(10,-300,0,-160,12,0);c.fill()
    c.new_path();c.move_to(0,0);c.curve_to(6,-60,10,-90,22,-120);c.curve_to(80,-200,84,-330,40,-440);c.curve_to(-20,-350,-30,-210,4,-116);c.curve_to(2,-80,-2,-40,0,0);c.close_path();q=C.LinearGradient(-20,0,80,0);q.add_color_stop_rgb(0,.55,.44,.34);q.add_color_stop_rgb(1,.98,.92,.82);c.set_source(q);c.fill();c.set_source_rgba(.3,.2,.12,.7);c.set_line_width(3);c.move_to(0,0);c.curve_to(10,-120,36,-280,40,-436);c.stroke();c.restore();c.restore()
SC['margin']=margin
def hat(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.set_source_rgb(.36,.22,.12);c.save();c.scale(s,s*.17);c.arc(0,0,1,0,7);c.restore();c.fill();c.set_source_rgb(.46,.29,.16);c.new_path();c.move_to(-s*.60,0);c.curve_to(-s*.60,-s*.78,-s*.32,-s*.80,0,-s*.66);c.curve_to(s*.32,-s*.80,s*.60,-s*.78,s*.60,0);c.close_path();c.fill();c.set_source_rgb(.10,.06,.05);c.rectangle(-s*.60,-s*.19,s*1.2,s*.15);c.fill();c.set_source_rgba(1,.80,.5,.5);c.set_line_width(4);c.move_to(-s*.55,-s*.3);c.curve_to(-s*.52,-s*.75,-s*.3,-s*.77,0,-s*.66);c.stroke();c.restore()
def bench(c,u,t,p,at):   # seen from behind: somebody has kept the place next to them with a hat. on line 1 you arrive
    k=at(1);bg(c,540,560,(.13,.17,.29),1);r=random.Random(12)
    for i in range(34): glow(c,r.random()*W,520+r.random()*320,16+r.random()*30,(1,.74,.42) if r.random()<.7 else (.5,.68,1),.42+.14*math.sin(t+i))
    c.set_source_rgb(.018,.02,.032);c.rectangle(533,230,14,870);c.fill();glow(c,540,236,330,(1,.84,.58),1);c.set_source_rgb(1,.92,.74);c.arc(540,232,34,0,7);c.fill();cone(c,540,250,30,540,1130,470,.36,(1,.80,.50))
    floor(c,1010,.7);pool(c,540,1080,480,.6)
    v=u-k;a=ss(0,1.3,v);on=ss(-.5,.25,v)   # hat goes back on the head
    bust(c,345,640+4*math.sin(t*1.2),215)
    if v>-.0: x=1230-(1230-735)*a;y=640+26*(1-a)-(10*abs(math.sin(v*6)) if a<1 else 0)+4*math.sin(t*1.1+1);bust(c,x,y,215)
    c.set_line_cap(1)
    for y in(830,910,990): c.set_source_rgb(.30,.19,.11);c.set_line_width(46);c.move_to(150,y);c.line_to(930,y);c.stroke();c.set_source_rgba(1,.78,.46,.55);c.set_line_width(4);c.move_to(140,y-22);c.line_to(940,y-22);c.stroke()
    c.set_source_rgb(.03,.03,.04)
    for x in(210,870): c.rectangle(x-14,790,28,330);c.fill()
    X=735+(345-735)*on;Y=806+(582-806)*on-120*math.sin(on*math.pi);hat(c,X,Y,118,-.10+.10*on+.25*math.sin(on*math.pi))
SC['bench']=bench
