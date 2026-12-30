BL=(.45,.62,1)
def bubble(c,x,y,s,a,warm=1,tail=1,size=62):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+76;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.56,.62,.74)));c.fill();c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*50,y+h*.42);c.line_to(x+tail*64,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
def limb(c,pts,w,col,k):
    c.set_line_cap(1);c.set_line_join(1)
    for q,lw,d in(((.014,.016,.024),w,0),(tuple(z*k for z in col),w*.12,-w*.40)):
        c.set_source_rgb(*q);c.set_line_width(lw);c.move_to(pts[0][0],pts[0][1]+d);[c.line_to(x,y+d) for x,y in pts[1:]];c.stroke()
def sitter(c,x,b,f,on,warm,look,t,ph):   # somebody on a sofa, seen from the front. f = which way they lean, look 0 = at the phone .. 1 = towards the other
    y=b-300+2.5*math.sin(t*1.2+ph);hx=x+f*(6+16*look);hy=y-128+14*(1-look)
    c.new_path();c.move_to(x-104,b);c.curve_to(x-112,y+70,x-104,y-18,x-40,y-34);c.line_to(x+40,y-34);c.curve_to(x+104,y-18,x+112,y+70,x+104,b);c.close_path();c.set_source_rgb(.020,.022,.034);c.fill_preserve()
    c.save();c.clip();glow(c,x-20,y+130,150,BL,.55*on);glow(c,x+f*110,y+60,240,AM,.75*warm);c.restore()
    c.set_source_rgb(.020,.022,.034);c.rectangle(x-22,y-70,44,50);c.fill()
    def hd(): c.save();c.translate(hx,hy);c.rotate(f*.10*look);c.scale(58,72);c.new_path();c.arc(0,0,1,0,7);c.restore()
    hd();c.set_source_rgb(.026,.028,.042);c.fill();c.save();hd();c.clip();glow(c,hx-8,hy+95,150,BL,.85*on);glow(c,hx+f*75,hy+20,120,AM,.95*warm);c.restore()
    # hair
    c.save();hd();c.clip();c.set_source_rgb(.012,.013,.02);c.new_path();c.move_to(hx-80,hy-90);c.line_to(hx+80,hy-90);c.line_to(hx+80,hy-22 if ph else hy-34);c.curve_to(hx+30,hy-50,hx-20,hy-30,hx-80,hy-(10 if ph else 30));c.close_path();c.fill();c.restore()
    if ph: c.set_source_rgb(.012,.013,.02);c.new_path();c.arc(hx-f*10,hy-78,30,0,7);c.fill()
def slab(c,x,y,on,a=0):
    c.save();c.translate(x,y);c.rotate(a);glow(c,0,-6,190,BL,.65*on);wrect(c,-34,-54,68,108,12);c.set_source_rgb(.045,.05,.07);c.fill_preserve();c.set_source_rgba(.55,.68,1,.25+.6*on);c.set_line_width(5);c.stroke();c.restore()
def sofa(c,u,t,p,at):   # one sofa, two people, two cold lights, a lamp nobody sits under. back=1: phones down, the lamp comes up, they turn
    bk=p.get('back');e=at(0);v=ss(e+.9,e+2.0,u) if bk else 0;w=ss(e+2.3,e+3.4,u) if bk else 0;b=1010
    lamp=.55+.45*v if bk else 1-.45*ss(.3,1.5,u)
    bg(c,540,520,(.40+.10*v,.25+.05*v,.15),.45+.45*lamp*.8);c.set_source_rgba(.02,.02,.03,.5);c.rectangle(0,1090,W,20);c.fill();floor(c,1100,.7*lamp)
    # lamp between them, behind the sofa
    c.set_source_rgb(.03,.027,.035);c.rectangle(535,390,10,420);c.fill();glow(c,540,360,620,AM,.62*lamp);glow(c,540,370,230,(1,.84,.56),.8*lamp);c.new_path();c.move_to(478,290);c.line_to(602,290);c.line_to(650,430);c.line_to(430,430);c.close_path();q=C.LinearGradient(0,290,0,430);q.add_color_stop_rgb(0,.80*lamp,.52*lamp,.27*lamp);q.add_color_stop_rgb(1,1*lamp,.80*lamp,.50*lamp);c.set_source(q);c.fill()
    # sofa
    def cush(x,y,w_,h_,r,k): q=C.LinearGradient(0,y,0,y+h_);q.add_color_stop_rgb(0,.42*k,.20*k,.13*k);q.add_color_stop_rgb(1,.13*k,.065*k,.055*k);c.set_source(q);wrect(c,x,y,w_,h_,r);c.fill()
    k=.55+.6*lamp;cush(70,650,940,330,46,k*.8)
    for i in range(4): c.set_source_rgba(0,0,0,.35);c.set_line_width(5);x=290+i*167;(c.move_to(x,670),c.line_to(x,900),c.stroke()) if i in(0,3) or True else 0
    glow(c,540,760,330,AM,.30*lamp)
    dx=(26*ss(0,4,u) if not bk else 26-75*w)
    sitter(c,235-dx,b,1,1-v,.15*lamp+.85*v,w,t,0);sitter(c,845+dx,b,-1,1-v,.15*lamp+.85*v,w,t,1)
    for i in range(4): cush(118+i*212,900,206,120,26,k)
    cush(76,1000,928,76,16,k*.62);cush(20,800,120,270,44,k*.9);cush(940,800,120,270,44,k*.9)
    c.set_source_rgb(.03,.022,.025)
    for x in(110,950): c.rectangle(x-12,1074,24,40)
    c.fill()
    dn=v
    for x,f,ph in((235-dx,1,0),(845+dx,-1,1)):
        px=x-6*f;py=b-150+(70*dn);qx=px+f*(95*dn)
        limb(c,[(x-86,b-235),(x-92,b-130),(px-30,py+34)] if not dn>.6 else [(x-86,b-235),(x-98,b-140),(x-50,b-70)],40,AM if dn>.5 else BL,.5);limb(c,[(x+86,b-235),(x+92,b-130),(px+30,py+34)] if not dn>.6 else [(x+86,b-235),(x+98,b-140),(x+50,b-70)],40,AM if dn>.5 else BL,.5)
        slab(c,qx,py+(6*dn),1-dn,0 if dn<.5 else 1.45)
    if bk: bubble(c,268,415,'what’s new in there?',ss(e+3.0,e+3.5,u),1,-1,50)
SC['sofa']=sofa
OLD=[('l','are you still awake?','01:12'),('r','always',''),('l','tell me something true',''),('r','I practised saying hi to you',''),('l','twice?',''),('r','eleven times',''),('l','it’s nearly light out','04:47'),('r','don’t hang up yet','')]
MID=[('r','ok',''),('l','did you pay it',''),('r','yes','')]
NEW=[('l','milk?','today'),('r','ok',''),('l','running late',''),('r','k',''),('l','bins','')]
def scroll(c,u,t,p,at):   # your chat: milk, late, bins. at line 1 it scrolls up through the years, and grows warm
    e=at(1);z=ss(e+.2,e+2.5,u);warm=ss(e+1.0,e+2.6,u);bg(c,540,620,(.10+.30*warm,.16+.09*warm,.28-.13*warm),.85);glow(c,540,640,820,tuple(BL[i]*(1-warm)+AM[i]*warm for i in range(3)),.42)
    c.save();c.translate(540,615);c.rotate(-.025);c.set_source_rgba(0,0,0,.4);wrect(c,-300,-460,640,980,70);c.fill();wrect(c,-320,-490,640,980,70);c.set_source_rgb(.03,.034,.05);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(.62,.62,.68,.55);c.stroke()
    c.save();wrect(c,-300,-470,600,940,54);c.clip();c.set_source_rgb(.055+.05*warm,.07,.115-.04*warm);c.paint()
    P_=OLD+MID*4+NEW;H_=138;tot=len(P_)*H_;top=-430;bot=440-tot;off=bot+(top+20-bot)*z   # y of first message
    sp=abs(math.sin(math.pi*min(1,max(0,(u-e-.2)/2.3))))
    for i,(sd,m,d) in enumerate(P_):
        y=off+i*H_
        if y<-650 or y>560: continue
        old=i<len(OLD);a=1
        if i>=len(P_)-len(NEW): j=i-(len(P_)-len(NEW));a=ss(j*.55-.2,j*.55+.15,u) if j else 1
        if d: txt(c,d,0,y-12,30,(.80,.82,.90),.8*a,'Wise Serif')
        c.select_font_face('Wise Serif');c.set_font_size(48);w=c.text_extents(m)[4]+56;fs=48
        if w>560: fs=48*560/w*.98;w=560
        x=-280 if sd=='l' else 280-w;wrect(c,x,y,w,94,36)
        c.set_source_rgba(*(((.97,.80,.52) if sd=='r' else (.55,.34,.20)) if old else ((.62,.68,.80) if sd=='r' else (.17,.22,.33))),a);c.fill();txt(c,m,x+w/2,y+62,fs,((.09,.05,.03) if sd=='r' else (1,.93,.80)) if old else ((.05,.06,.1) if sd=='r' else (.90,.93,1)),a,'Wise Serif')
    c.restore();c.restore()
SC['scroll']=scroll
def boat(c,x,y,s,f,lit,t,ph):
    c.save();c.translate(x,y+4*math.sin(t*1.1+ph));c.rotate(.02*math.sin(t*.9+ph));c.scale(s*f,s)
    c.save();c.translate(0,34);c.scale(1,-.35);glow(c,40,-60,190,AM,.40*lit);c.restore()
    glow(c,64,-70,240,AM,.70*lit)
    c.save();c.translate(-46,30);person(c,0,0,205,1,0,.95*lit);c.restore()
    c.set_source_rgb(.45,.30,.17);c.set_line_width(9);c.set_line_cap(1);c.move_to(-20,-22);c.line_to(-150,-46);c.stroke()
    q=C.LinearGradient(0,-20,0,50);q.add_color_stop_rgb(0,.46*lit+.04,.28*lit+.04,.16*lit+.05);q.add_color_stop_rgb(1,.04,.03,.035);c.set_source(q);c.new_path();c.move_to(-175,-22);c.curve_to(-130,56,120,56,180,-34);c.curve_to(90,-14,-90,-10,-175,-22);c.close_path();c.fill()
    c.set_source_rgb(.99,.82,.50);wrect(c,50,-88,28,44,6);c.fill();flame(c,64,-52,17,t+ph);c.set_source_rgb(.04,.035,.04);c.rectangle(46,-46,36,8);c.rectangle(46,-94,36,8);c.fill();c.restore()
def boats(c,u,t,p,at):   # two small boats, no wind, slowly further apart
    c.set_source_rgb(.018,.024,.042);c.paint();glow(c,540,420,1000,(.18,.27,.46),.95);r=random.Random(5)
    for i in range(70): c.set_source_rgba(.85,.9,1,(.2+.6*r.random())*abs(math.sin(t*.5+i)));c.arc(r.random()*W,150+r.random()*470,1.9,0,7);c.fill()
    b=690;c.set_source_rgb(.025,.033,.055);c.new_path();c.move_to(0,b);c.curve_to(160,b-80,300,b-50,430,b);c.curve_to(620,b-30,800,b-110,1080,b-40);c.line_to(1080,b+4);c.line_to(0,b+4);c.close_path();c.fill()
    q=C.LinearGradient(0,b,0,H);q.add_color_stop_rgb(0,.10,.15,.25);q.add_color_stop_rgb(.35,.04,.06,.10);q.add_color_stop_rgb(1,.012,.016,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    d=ss(-1,11,u)*215
    for x in(395-d,685+d):
        for i in range(26): y=950+i*9;w=(80-i*2)*(.5+.5*r.random());c.set_source_rgba(1,.74,.40,.34*(1-i/26)*abs(math.sin(t*1.2+i*1.7)));c.rectangle(x-w/2+10*math.sin(t+i),y,w,3.4);c.fill()
    for i in range(36): y=b+10+r.random()*440;w=40+r.random()*150;c.set_source_rgba(.6,.75,1,.10);c.rectangle(r.random()*W-60+8*math.sin(t*.7+i),y,w,2.5);c.fill()
    boat(c,395-d,930,1.0,1,1,t,0);boat(c,685+d,930,1.0,-1,1,t,2)
SC['boats']=boats
def rooms(c,u,t,p,at):   # somebody's head as a house at night: the rooms you know are lit. at line 1 another one lights up, high at the back
    bg(c,560,640,(.13,.19,.33),1);x,y,s=560,215,800;glow(c,x-60,y+330,760,(.18,.26,.42),.6);head(c,x,y,s,1);c.set_source_rgb(.030,.033,.050);c.fill();c.save();head(c,x,y,s,1);c.clip();e=at(1);v=ss(e+1.4,e+2.5,u);m=ss(e-.1,e+1.3,u)
    c.set_source_rgba(.30,.36,.52,.13);c.set_line_width(3)
    for yy in range(int(y),int(y+s*1.4),34): c.move_to(x-s*.6,yy);c.line_to(x+s*.6,yy);c.stroke()
    G=[(-250,250),(-95,250),(60,250),(-250,430),(-95,430),(60,430),(-165,610)]
    def win(X,Y,a,kind,ws=112,hs=128):
        if a>.02: glow(c,X+ws/2,Y+hs/2,210,AM,.42*a)
        c.set_source_rgb(.045+.93*a,.055+.67*a,.085+.32*a);c.rectangle(X,Y,ws,hs);c.fill()
        if a>.3:
            c.set_source_rgba(.30,.14,.07,.85*a)
            if kind==0: c.rectangle(X+20,Y+hs-46,70,34);c.fill();c.set_line_width(7);c.arc(X+94,Y+hs-30,11,-1.5,1.5);c.stroke()   # a cup
            if kind==1: c.rectangle(X+24,Y+hs-20,64,8);c.rectangle(X+52,Y+hs-62,7,44);c.fill();c.new_path();c.move_to(X+40,Y+hs-92);c.line_to(X+72,Y+hs-92);c.line_to(X+86,Y+hs-58);c.line_to(X+26,Y+hs-58);c.close_path();c.fill()   # a lamp
            if kind==2:
                for i in range(6): c.rectangle(X+16+i*14,Y+hs-52-(i*7)%20,10,40+(i*7)%20)
                c.fill()   # books
            if kind==3: c.rectangle(X+12,Y+hs-34,88,18);c.rectangle(X+12,Y+hs-62,9,50);c.fill();wrect(c,X+24,Y+hs-48,30,16,6);c.fill()   # a bed
            if kind==4: c.set_line_width(6);c.arc(X+56,Y+58,26,0,7);c.stroke();c.move_to(X+56,Y+58);c.line_to(X+56,Y+42);c.move_to(X+56,Y+58);c.line_to(X+68,Y+62);c.stroke()   # a clock
            if kind==5: bust(c,X+56,Y+66,40)
        c.set_source_rgb(.020,.022,.034);c.set_line_width(9);c.rectangle(X,Y,ws,hs);c.stroke();c.set_line_width(5);c.move_to(X+ws/2,Y);c.line_to(X+ws/2,Y+hs*.34);c.move_to(X,Y+hs*.34);c.line_to(X+ws,Y+hs*.34);c.stroke()
    for i,(gx,gy) in enumerate(G): win(x+gx,y+gy,(ss(-.3+i*.22,.2+i*.22,u))*(1-.55*m),(0,2,1,3,4,2,0)[i])
    if m>0:   # the new room: a small attic window, someone inside, and a stair that goes up to it
        X,Y=x-85,y+70;win(X,Y,v,5,130,138);glow(c,X+65,Y+70,330,(1,.86,.58),.50*v)
    c.restore();rim(c,x,y,s,1,.55+.5*v)
SC['rooms']=rooms
