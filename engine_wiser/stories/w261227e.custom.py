def wood(c,y0,y1,k=1):
    q=C.LinearGradient(0,y0,0,y1);q.add_color_stop_rgb(0,.16*k,.10*k,.065*k);q.add_color_stop_rgb(.45,.36*k,.22*k,.125*k);q.add_color_stop_rgb(1,.05*k,.034*k,.034*k);c.set_source(q);c.rectangle(-200,y0,W+400,y1-y0);c.fill();c.set_line_width(3)
    for i in range(int((y1-y0)/140)+1): y=y0+60+i*140;c.set_source_rgba(0,0,0,.25);c.move_to(-200,y);c.curve_to(300,y-14,700,y+18,1280,y-4);c.stroke()
def slab_(c,w,h,on,warm=0):   # a phone centred on 0,0. on = screen brightness
    c.set_source_rgba(0,0,0,.45);wrect(c,-w/2+18,-h/2+26,w,h,70);c.fill();wrect(c,-w/2,-h/2,w,h,70);c.set_source_rgb(.025,.028,.038);c.fill_preserve();c.set_line_width(6);c.set_source_rgba(.62,.60,.62,.55);c.stroke()
    wrect(c,-w/2+18,-h/2+18,w-36,h-36,54);a=(.075,.105,.17);b=(.012,.014,.021);c.set_source_rgb(*(b[i]+(a[i]-b[i])*on for i in range(3)));c.fill()
def msg(c,s,x,y,side,a,size=48,warm=1):   # y = top. x = the edge it hangs on
    if a<=0: return 0
    c.select_font_face('Wise Serif');c.set_font_size(size);w=c.text_extents(s)[4]+size*1.3;h=size*2.0;X=x if side=='l' else x-w
    wrect(c,X,y,w,h,h*.36);c.set_source_rgba(*((.95,.66,.32) if warm else (.66,.72,.84)),a);c.fill();txt(c,s,X+w/2,y+h*.65,size,(.09,.055,.03) if warm else (.04,.05,.09),a,'Wise Serif');return h
def quiet(c,u,t,p,at):   # your chat: every message is yours. you delete the next one, and the screen goes dark
    e=at(1);on=1-.96*ss(e+.25,e+.95,u);c.set_source_rgb(.03,.025,.03);c.paint();wood(c,0,1500,.55+.25*on);glow(c,540,640,820,(1,.74,.42),.16+.34*on)
    c.save();c.translate(540,610);c.rotate(-.035);c.scale(.89,.89);slab_(c,640,1010,on)
    y=-440
    c.set_source_rgba(.75,.80,.92,.9*on);c.arc(0,y+28,34,0,7);c.fill();c.save();c.arc(0,y+28,34,0,7);c.clip();bust(c,0,y+22,30);c.restore()
    for i,(s,d) in enumerate((('happy birthday!!','June'),('how’s the new place?','August'),('miss your face','October'))):
        yy=-318+i*192;txt(c,d,0,yy,34,(.70,.76,.88),.8*on,'Wise Serif');msg(c,s,276,yy+22,'r',on,50)
    s='hey stranger…';k=len(s)-int(max(0,min(1,(u-.35)/1.15))*len(s));wrect(c,-282,322,564,112,50);c.set_source_rgba(.17,.22,.33,on);c.fill();c.select_font_face('Wise Serif');c.set_font_size(50)
    txt(c,s[:k],-246,394,50,(.95,.96,1),on,'Wise Serif','l');x=-246+c.text_extents(s[:k])[4]+8
    if (u*2.2)%1<.6 or u<1.5: c.set_source_rgba(1,.75,.4,on);c.rectangle(x,346,5,62);c.fill()
    c.save();wrect(c,-302,-487,604,974,54);c.clip();q=C.LinearGradient(-300,-480,300,300);q.add_color_stop_rgba(0,.6,.7,.95,.22*(1-on));q.add_color_stop_rgba(.45,.6,.7,.95,0);c.set_source(q);c.paint();c.restore();c.restore()
SC['quiet']=quiet
def weeks(c,u,t,p,at):   # a wall calendar: four crosses, then three full weeks. the phone under it stays dark
    bg(c,540,520,(.42,.27,.16),.85);glow(c,540,470,760,(1,.80,.50),.5);c.save();c.translate(540,520);c.rotate(.012*math.sin(t*.8))
    c.set_source_rgba(0,0,0,.45);c.rectangle(-352,-318,740,740);c.fill();q=C.LinearGradient(-370,-340,370,400);q.add_color_stop_rgb(0,.99,.92,.79);q.add_color_stop_rgb(1,.78,.62,.43);c.set_source(q);c.rectangle(-370,-340,740,740);c.fill();c.set_source_rgb(.50,.19,.10);c.rectangle(-370,-340,740,120);c.fill()
    for x in(-252,252): c.set_source_rgb(.06,.045,.045);c.arc(x,-322,10,0,7);c.fill()
    for i,d in enumerate('MTWTFSS'): txt(c,d,-303+i*101,-250,54,(1,.90,.74),.95,'Wise Serif')
    f=at(1);n1=[f-.05+i*.16 for i in range(4)];g=f+1.25;n2=[g+i*.052 for i in range(17)];X=n1+n2;c.set_line_cap(1)
    for i in range(28):
        x=-303+(i%7)*101;y=-140+(i//7)*150;c.set_source_rgba(.25,.16,.10,.35);c.set_line_width(2.5);c.rectangle(x-46,y-64,92,138);c.stroke();txt(c,str(i+1),x,y+22,50,(.20,.13,.10),.75,'Wise Serif')
        if i<21:
            a=ss(X[i],X[i]+.22,u);r=33;c.set_source_rgba(.68,.17,.08,.95);c.set_line_width(10)
            if a>0: z=min(1,a*2);c.move_to(x-r,y-r+5);c.line_to(x-r+2*r*z,y-r+5+2*r*z);c.stroke()
            if a>.5: z=a*2-1;c.move_to(x+r,y-r+5);c.line_to(x+r-2*r*z,y-r+5+2*r*z);c.stroke()
    c.restore();q=C.LinearGradient(0,1060,0,1180);q.add_color_stop_rgb(0,.50,.31,.17);q.add_color_stop_rgb(1,.06,.04,.036);c.set_source(q);c.rectangle(0,1060,W,60);c.fill();c.set_source_rgba(0,0,0,.4);c.rectangle(0,1120,W,300);c.fill()
    c.save();c.translate(540,1040);wrect(c,-120,-24,240,42,16);c.set_source_rgb(.02,.022,.032);c.fill_preserve();c.set_source_rgba(.85,.70,.52,.6);c.set_line_width(4);c.stroke();c.restore();candle(c,880,1062,110,56,t)
    c.set_source_rgb(.60,.36,.21);wrect(c,165,960,96,100,16);c.fill();c.set_source_rgb(.60,.36,.21);c.set_line_width(12);c.arc(268,1005,25,-1.4,1.4);c.stroke()
SC['weeks']=weeks
def cord(c,P_,w=17):   # a thick twisted rope along points
    for col,lw in(((.05,.035,.03),w+8),((.70,.49,.27),w),((.93,.72,.44),w*.35)):
        c.set_source_rgb(*col);c.set_line_width(lw);c.set_line_join(1);c.set_line_cap(1)
        for i,(x,y) in enumerate(P_): (c.move_to if i==0 else c.line_to)(x,y-(w*.2 if lw<w else 0))
        c.stroke()
    d=0;c.set_source_rgba(.16,.09,.05,.75);c.set_line_width(4)
    for (x0,y0),(x1,y1) in zip(P_,P_[1:]):
        L=math.hypot(x1-x0,y1-y0);d+=L
        if d>21 and L>0: d=0;ux,uy=(x1-x0)/L,(y1-y0)/L;c.move_to(x1-uy*w*.45-ux*5,y1+ux*w*.45-uy*5);c.line_to(x1+uy*w*.45+ux*5,y1-ux*w*.45+uy*5);c.stroke()
def arm(c,pts,w,lit=.8):
    c.set_line_cap(1);c.set_line_join(1)
    for col,lw,dy in(((.014,.016,.024),w,0),((.52*lit,.35*lit,.17*lit),w*.16,-w*.36)):
        c.set_source_rgb(*col);c.set_line_width(lw);c.move_to(pts[0][0],pts[0][1]+dy);[c.line_to(x,y+dy) for x,y in pts[1:]];c.stroke()
def lantern(c,x,b,s,t):
    glow(c,x,b-s*.5,s*6,AM,.55);glow(c,x,b-s*.5,s*2,(1,.84,.56),.7);c.set_source_rgb(.99,.80,.48);wrect(c,x-s*.3,b-s*.85,s*.6,s*.75,s*.1);c.fill();flame(c,x,b-s*.2,s*.34,t);c.set_source_rgb(.03,.028,.035);c.rectangle(x-s*.38,b-s*.14,s*.76,s*.14);c.rectangle(x-s*.38,b-s*.95,s*.76,s*.13);c.fill();c.set_line_width(s*.06);c.arc(x,b-s*.95,s*.26,3.14,6.28);c.stroke()
def fog(c,x0,x1,b):   # the dark swallows whatever is beyond x0..x1
    q=C.LinearGradient(x0,0,x1,0);q.add_color_stop_rgba(0,.020,.026,.042,0);q.add_color_stop_rgba(1,.020,.026,.042,1);c.set_source(q);c.rectangle(min(x0,x1),0,W*2,H);c.fill()
def rope(c,u,t,p,at):   # you, a lantern, and a rope that runs off into the dark. on line 1 you stop, and it falls
    bg(c,330,700,(.13,.19,.32),1);b=1075;floor(c,b,.55);pool(c,330,b+20,560,.6);e=at(1);v=ss(e+.35,e+1.0,u);f=ss(e+.75,e+1.7,u);lantern(c,120,b+34,120,t)
    lean=.10*(1-v)+.018*math.sin(u*2.6)*(1-v);Hx,Hy=470,b-400
    pull=math.sin(u*2.6);hx=Hx-34*pull*(1-v)-90*v;hy=Hy+250*v
    P_=[]
    for i in range(121):
        z=i/120;x=hx+z*(1130-hx);tz=min(1,z*9)
        up=hy+z*(b-430-hy)+70*math.sin(z*math.pi)+30*math.sin(z*15-u*7)*(1-z*.35)*tz
        dn=b+52+22*math.sin(z*13+.6)*tz
        q=f if i else f;P_.append((x,up+(dn-up)*q))
    cord(c,P_,20)
    c.save();c.translate(330,b+20);c.rotate(-lean);c.translate(-330,-b-20);person(c,330,b+20,590,1,.55,-.9);c.restore()
    sx,sy=330-lean*430,b-400
    arm(c,[(sx+22,sy+4),((sx+hx)/2+10,(sy+hy)/2+50*(1-v)+20),(hx,hy)],46);arm(c,[(sx+10,sy+30),((sx+hx)/2-4,(sy+hy)/2+84*(1-v)+20),(hx-34*(1-v)-16*v,hy+12)],42,.5)
    fog(c,690,1060,b)
SC['rope']=rope
def otherend(c,u,t,p,at):   # the other end of it: they are there, looking at something else. the rope was never in their hands
    bg(c,640,640,(.13,.18,.31),1);b=1075;c.set_source_rgb(.02,.022,.034);c.rectangle(716,270,14,820);c.fill();c.rectangle(610,270,120,12);c.fill();cone(c,625,290,26,600,b,300,.50,(1,.80,.50));glow(c,625,290,190,(1,.86,.6),.95);floor(c,b,.6);pool(c,600,b+20,470,.7)
    P_=[(-30+i*5.2,b+66+24*math.sin(i*.105+.4)) for i in range(94)];cord(c,P_,22);x,y=P_[-1];c.set_source_rgb(.90,.68,.42);c.set_line_width(4)
    for i in range(7): c.move_to(x,y);c.line_to(x+30+6*(i%3),y-20+i*7);c.stroke()
    person(c,640,b+18,600,1,0,.9);sx,sy=640,b-395;hx,hy=742,b-330+3*math.sin(t*1.4);arm(c,[(sx+10,sy),(sx+34,sy+126),(hx,hy)],44,.9)
    glow(c,hx+4,hy-60,210,(.45,.62,1),.55);c.save();c.translate(hx+8,hy-30);c.rotate(.28);wrect(c,-14,-46,28,92,8);c.set_source_rgb(.75,.85,1);c.fill();c.restore()
    q=C.LinearGradient(-20,0,330,0);q.add_color_stop_rgba(0,.020,.026,.042,.95);q.add_color_stop_rgba(1,.020,.026,.042,0);c.set_source(q);c.rectangle(0,0,330,H);c.fill()
SC['otherend']=otherend
NM=('how did it go?','saw this, thought of you','dinner Sunday?')
def later(c,u,t,p,at):   # someone else keeps lighting the screen. on line 1 the phone is turned face down
    e=at(1);f=ss(e+.15,e+.85,u);ar=[.9,2.0,3.1];lit=max([0]+[ss(a,a+.2,u) for a in ar]);on=(.35+.65*lit)*(1 if f<.5 else 0)
    c.set_source_rgb(.02,.022,.034);c.paint();q=C.LinearGradient(0,0,0,1500);q.add_color_stop_rgb(0,.07,.09,.145);q.add_color_stop_rgb(.6,.14,.16,.23);q.add_color_stop_rgb(1,.02,.024,.036);c.set_source(q);c.paint()
    r=random.Random(4)
    for i in range(9): y=60+i*150;c.set_source_rgba(0,0,0,.20);c.set_line_width(26);c.move_to(-20,y);c.curve_to(300,y+90*r.random(),700,y-120*r.random(),1100,y+60);c.stroke();c.set_source_rgba(.6,.7,.95,.06);c.set_line_width(10);c.move_to(-20,y-20);c.curve_to(300,y+90*r.random()-20,700,y-120*r.random()-20,1100,y+40);c.stroke()
    glow(c,540,650,850,AM,.62*lit*(1-f));c.save();c.translate(540,650);c.rotate(.07);k=max(.02,abs(math.cos(f*math.pi)));c.scale(k,1)
    slab_(c,660,960,on)
    if f<.5:
        txt(c,'21:11',0,-270,150,(.90,.93,1),.95,'Wise Serif')
        for i,(s,a0) in enumerate(zip(NM,ar)):
            a=ss(a0,a0+.3,u);y=-205+i*205+(1-a)*40
            if a>0: wrect(c,-290,y,580,184,34);c.set_source_rgba(.95,.68,.35,a);c.fill();txt(c,'Nina',-258,y+66,50,(.30,.16,.07),a,'Wise Serif','l');txt(c,s,-258,y+136,50,(.07,.045,.03),a,'Wise Serif','l')
    else:
        wrect(c,-330,-480,660,960,70);c.set_source_rgb(.055,.062,.085);c.fill_preserve();c.set_source_rgba(.6,.68,.85,.4);c.set_line_width(5);c.stroke();wrect(c,120,-440,170,230,44);c.set_source_rgb(.03,.034,.05);c.fill()
        for y in(-378,-272): c.set_source_rgb(.10,.12,.17);c.arc(205,y,40,0,7);c.fill();c.set_source_rgb(.01,.012,.02);c.arc(205,y,25,0,7);c.fill()
    c.restore()
SC['later']=later
def theirs(c,u,t,p,at):   # Nina, on her side: three messages of her own. on line 1 an answer comes, and her face warms
    e=at(1);v=ss(e+.75,e+1.1,u);bg(c,300,560,(.12,.17,.30),1);glow(c,640,620,760,(.35,.48,.80),.34*(1-v));glow(c,560,620,900,AM,.75*v)
    x,y,s=280,390,420;head(c,x,y,s,1);c.set_source_rgb(*INK);c.fill();c.save();head(c,x,y,s,1);c.clip();glow(c,520,640,330,(.42,.56,.90),.50*(1-v));glow(c,520,640,420,AM,.80*v);c.restore();rim(c,x,y,s,1,.45+1.0*v)
    c.save();c.arc(100,640,64,0,7);c.set_source_rgb(*INK);c.fill();c.restore()
    c.save();c.translate(742,680);c.rotate(.04);c.scale(.84,.84);slab_(c,640,860,1);txt(c,'you',0,-345,54,(.90,.93,1),.95,'Wise Serif')
    for i,s_ in enumerate(NM): msg(c,s_,288,-295+i*140,'r',1,47)
    if v>0: msg(c,'yes. I missed you.',-288,150+(1-v)*30,'l',v,52,0)
    c.restore()
SC['theirs']=theirs
