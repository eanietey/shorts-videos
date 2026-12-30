def face(c,x,y,s,nod=0,lit=.8,col=(.030,.026,.034),look=0,cold=0,hair=None):   # head and shoulders from the front, features lost in the warm half light; nod 0..1 tips it down
    d=nod*s*.17;hair=int(x*7+s)%4 if hair is None else hair;K=(.40,.55,.90) if cold else (1,.70,.38)
    def body(): c.new_path();c.move_to(x-s*1.02,y+s*4);c.line_to(x-s*.98,y+s*1.5);c.curve_to(x-s*.92,y+s*.84,x-s*.42,y+s*.78,x-s*.17,y+s*.60);c.line_to(x-s*.16,y+s*.2);c.line_to(x+s*.16,y+s*.2);c.line_to(x+s*.17,y+s*.60);c.curve_to(x+s*.42,y+s*.78,x+s*.92,y+s*.84,x+s*.98,y+s*1.5);c.line_to(x+s*1.02,y+s*4);c.close_path()
    def el(X,Y,a,b): c.save();c.translate(X,Y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
    def lite(f,w,a):   # lamp light along the upper edge
        c.save();f();c.clip();f();q=C.LinearGradient(0,y-s*.6,0,y+s*1.5);q.add_color_stop_rgba(0,*K,a);q.add_color_stop_rgba(1,*K,0);c.set_source(q);c.set_line_width(w);c.stroke();c.restore()
    body();c.set_source_rgb(*col);c.fill();lite(body,s*.05,.55*lit)
    H=tuple(v*.8 for v in col);X=x+look*s*.05;Y=y+d
    if hair==1: el(X,Y+s*.10,s*.46,s*.56);c.set_source_rgb(*H);c.fill()      # long
    if hair==2: el(X,Y-s*.56,s*.17,s*.16);c.set_source_rgb(*H);c.fill();lite(lambda:el(X,Y-s*.56,s*.17,s*.16),s*.04,.6*lit)   # bun
    el(X,Y-s*.05,s*.395,s*.48);c.set_source_rgb(*H);c.fill();lite(lambda:el(X,Y-s*.05,s*.395,s*.48),s*.045,.75*lit)
    c.save();el(X,Y-s*.05,s*.395,s*.48);c.clip();el(X+look*s*.10,Y+s*(.09+.07*nod),s*.30,s*.375);q=C.RadialGradient(X+look*s*.14,Y+s*.16,0,X,Y+s*.10,s*.42);q.add_color_stop_rgba(0,*K,.62*lit);q.add_color_stop_rgba(.6,*K,.40*lit);q.add_color_stop_rgba(1,*K,.20*lit);c.set_source(q);c.fill();c.restore()
    if hair==3: el(X-s*.10,Y-s*.32,s*.30,s*.17);c.set_source_rgb(*H);c.fill()
BL=(.45,.62,1)
def bubble(c,x,y,s,a,warm=1,tail=1,size=54):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+70;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.56,.62,.74)));c.fill();c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*50,y+h*.42);c.line_to(x+tail*64,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
import math as _m
def hairdo(c,x,y,s,k,col):   # hair on a front face: 0 spikes, 1 long, 2 big curls, 3 neat bun
    c.set_source_rgb(*col)
    if k==0:
        c.new_path();c.move_to(x-s*.40,y-s*.10)
        for i in range(7): a=-2.75+i*.40;c.line_to(x+math.cos(a-.10)*s*.46,y-s*.10+math.sin(a-.10)*s*.50);c.line_to(x+math.cos(a+.08)*s*.86,y-s*.10+math.sin(a+.08)*s*.96)
        c.line_to(x+s*.42,y-s*.12);c.curve_to(x+s*.2,y-s*.36,x-s*.2,y-s*.36,x-s*.40,y-s*.10);c.close_path();c.fill()
    if k==2:
        for i in range(13): a=2.75+i*.3127;c.new_path();c.arc(x+math.cos(a)*s*.46,y-s*.02+math.sin(a)*s*.50,s*.21,0,7);c.fill()
def por(c,x,y,s,k,lit=1,look=0):   # one person at different ages
    K=[(.10,.045,.035),(.05,.06,.09),(.10,.075,.045),(.075,.045,.06)][k];HC=[(.42,.12,.07),(.10,.065,.05),(.20,.11,.06),(.13,.09,.08)][k]
    if k==1: c.set_source_rgb(*HC);c.save();c.translate(x,y+s*.22);c.scale(1,1.45);c.new_path();c.arc(0,0,s*.50,0,7);c.restore();c.fill()
    if k==2: hairdo(c,x,y,s,2,HC)
    face(c,x,y,s,0,lit,look=look,hair=2 if k==3 else 0,col=K)
    if k==0: hairdo(c,x,y,s,0,HC)
    if k==2:
        c.set_source_rgb(*HC)
        for i in range(6): c.new_path();c.arc(x-s*.35+i*s*.14,y-s*.42-s*.05*math.sin(i),s*.15,0,7);c.fill()
    if k==3:
        c.set_source_rgba(.05,.03,.03,.9);c.set_line_width(s*.028)
        for d in(-1,1): c.new_path();c.arc(x+d*s*.15,y+s*.06,s*.105,0,7);c.stroke()
        c.move_to(x-s*.045,y+s*.05);c.line_to(x+s*.045,y+s*.05);c.stroke()
def canvas(c,x,y,w,h,k,l):   # a framed portrait on an easel
    c.set_source_rgb(.24*l+.03,.14*l+.025,.08*l+.03);c.set_line_width(w*.045);c.set_line_cap(1)
    for d in(-1,1): c.move_to(x+d*w*.12,y-h*.62);c.line_to(x+d*w*.46,y+h*.92);c.stroke()
    c.set_source_rgba(0,0,0,.45);c.rectangle(x-w/2+14,y-h/2+18,w,h);c.fill();q=C.LinearGradient(x-w/2,0,x+w/2,0);q.add_color_stop_rgb(0,.98*l,.70*l,.36*l);q.add_color_stop_rgb(.5,.62*l,.38*l,.18*l);q.add_color_stop_rgb(1,.88*l,.58*l,.27*l);c.set_source(q);c.rectangle(x-w/2,y-h/2,w,h);c.fill()
    b=w*.075;c.save();c.rectangle(x-w/2+b,y-h/2+b,w-2*b,h-2*b);c.clip();q=C.LinearGradient(0,y-h/2,0,y+h/2);q.add_color_stop_rgb(0,.66*l,.47*l,.30*l);q.add_color_stop_rgb(1,.34*l,.18*l,.11*l);c.set_source(q);c.paint();glow(c,x-w*.1,y-h*.15,w*.6,(1,.86,.58),.5*l);por(c,x,y-h*.02,w*.36,k,1.1*l);c.restore()
    c.set_source_rgb(.24*l+.03,.14*l+.025,.08*l+.03);c.rectangle(x-w*.56,y+h/2,w*1.12,h*.035);c.fill()
def tag(c,x,y,s,a,sw=0,l=1):   # a paper tag hung on the frame
    if a<=0: return
    c.save();c.translate(x,y);c.rotate(sw);c.set_source_rgba(.9,.7,.45,a);c.set_line_width(4);c.move_to(0,0);c.line_to(0,s*.5);c.stroke();c.select_font_face('Wise Ital');c.set_font_size(s);w=c.text_extents('finished')[4]+s*.8
    wrect(c,-w/2,s*.5,w,s*1.5,s*.18);c.set_source_rgba(.98*l,.90*l,.74*l,a);c.fill();txt(c,'finished',0,s*1.52,s,(.32,.11,.05),a,'Wise Ital');c.restore()
def easel(c,u,t,p,at):   # your portrait, and somebody hangs a tag on it: finished. line 1: older portraits light up behind it, with the same tag
    e=at(1);v=ss(e-.1,e+.8,u);v2=ss(e+.5,e+1.4,u);bg(c,540,560,(.24,.15,.12),.9);floor(c,1060,.7);glow(c,540,560,760,AM,.55)
    m=ss(e-.4,e+.7,u);
    for x,k,a in((208,0,v),(872,1,v2)):
        l=.10+.80*a;canvas(c,x,575,270,350,k,l);tag(c,x,770,46,a,.05*math.sin(t*1.7+k),.9)
    X=540;W_=520-150*m;canvas(c,X,600+20*m,W_,W_*1.28,3,1)
    d=u-.55;sw=.55*math.exp(-max(0,d)*1.5)*math.cos(max(0,d)*6.5) if d>0 else 0
    tag(c,X,600+20*m+W_*.44,74-18*m,ss(.45,.65,u),sw)
SC['easel']=easel
def strip(c,u,t,p,at):   # a photo booth strip: the same person, four times, four haircuts
    bg(c,540,640,(.16,.13,.18),.9);glow(c,540,620,800,AM,.36);n=u
    c.save();c.translate(540,655);c.rotate(-.045);c.set_source_rgba(0,0,0,.5);c.rectangle(-430,-440,900,930);c.fill()
    c.set_source_rgb(.90,.84,.74);c.rectangle(-450,-460,900,930);c.fill()
    L=['19','26','33','now'];S=[(-222,-232),(222,-232),(-222,222),(222,222)]
    ts=[0,at(0)+1.3,at(1)-.1,at(2)-.1]
    for i,(x,y) in enumerate(S):
        a=ss(ts[i],ts[i]+.35,u) if i else 1;fl=max(0,1-abs(u-ts[i]-.12)/.22) if i else 0
        c.save();c.rectangle(x-205,y-210,410,366);c.clip();q=C.LinearGradient(0,y-210,0,y+160);B=[(.74,.36,.20),(.34,.40,.50),(.70,.52,.28),(.50,.32,.24)][i];q.add_color_stop_rgb(0,*(z*(.12+.88*a) for z in B));q.add_color_stop_rgb(1,*(z*(.08+.42*a) for z in B));c.set_source(q);c.paint()
        if a>.05: c.push_group();por(c,x,y-20,148,i,1.25,look=(-.5,.4,0,0)[i]);c.pop_group_to_source();c.paint_with_alpha(a)
        if fl>0: c.set_source_rgba(1,.97,.88,.8*fl);c.paint()
        c.restore();txt(c,L[i],x,y+206,52,(.25,.13,.08),.25+.75*a,'Wise Ital')
    c.restore()
SC['strip']=strip
def ages(c,u,t,p,at):   # six people from 18 to 68. a tall candle for the change behind them, a short one for the change ahead. line 1: tall, line 2: short
    bg(c,540,620,(.10,.13,.22),.9);A=[18,28,38,48,58,68];e1,e2=at(1),at(2)
    for r_ in range(2):
        for j in range(3):
            i=r_*3+j;x=540+(j-1)*292;b=600+r_*400;a=ss(.1+i*.22,.5+i*.22,u);v=ss(e1-.1+i*.10,e1+.9+i*.10,u);w=ss(e2-.1+i*.10,e2+.7+i*.10,u)
            pool(c,x,b,150,.35*a);glow(c,x,b-110,120,AM,.80*a);c.push_group();person(c,x,b,205,1,0,.9);c.pop_group_to_source();c.paint_with_alpha(.25+.75*a)
            glow(c,x,b-115,175,AM,.42*a)
            if v>.02: candle(c,x-86,b,20+225*v,40,t+i,min(1,v*2))
            if w>.02: candle(c,x+86,b,14+62*w,40,t+i+9,min(1,w*2))
            c.set_source_rgba(1,.7,.4,.35*a);c.rectangle(x-125,b,250,3);c.fill();txt(c,str(A[i]),x,b+56,54,AM,a,'Wise Serif')
    txt(c,'tall: change behind    short: change ahead',540,285,46,CW,.8*ss(e2+.2,e2+.9,u),'Wise Ital')
SC['ages']=ages
def breath(c,u,t,p,at):   # words written with a finger on a cold window. line 1: one more word
    c.set_source_rgb(.030,.036,.055);c.paint();c.set_source_rgb(.10,.14,.23);c.rectangle(90,210,900,900);c.fill();c.save();c.rectangle(90,210,900,900);c.clip();r=random.Random(8);e=at(1)
    glow(c,540,900,700,(.30,.42,.66),.55)
    for i in range(22): glow(c,110+r.random()*860,560+r.random()*520,34+r.random()*60,(1,.75,.42) if r.random()<.65 else (.5,.7,1),.60+.12*math.sin(t+i))
    glow(c,540,560,560,(.62,.70,.84),.55);glow(c,540,560,470,(.70,.77,.90),.40)
    for i in range(50): sp=50+r.random()*70;x=(r.random()*940+20*math.sin(t*.6+i))+80;y=210+(r.random()*900+t*sp)%900;c.set_source_rgba(.9,.94,1,.28);c.arc(x,y,2.5+3*r.random(),0,7);c.fill()
    def wr(s,x,y,sz,z,col):
        c.select_font_face('Wise Ital');c.set_font_size(sz);w=c.text_extents(s)[4]
        c.save();c.rectangle(x-w/2-20,y-sz,(w+50)*z,sz*1.5);c.clip();c.set_line_join(1);c.move_to(x-w/2,y);c.text_path(s);c.set_source_rgba(.04,.07,.13,.80);c.set_line_width(8);c.stroke_preserve();c.set_source_rgba(*col);c.fill();c.restore();return w
    wr('that’s just',540,460,150,ss(-.3,1.0,u),(.06,.10,.18,.95));wr('how I am',540,630,150,ss(.8,2.2,u),(.06,.10,.18,.95))
    z=ss(e+.35,e+1.15,u);glow(c,560,790,330,AM,.55*z)
    wr('today',600,830,170,z,(1,.80,.46,1))
    for i,(x,y0) in enumerate(((300,660),(705,655),(450,480))): L_=30+44*max(0,u-1.2-i*.5);c.set_source_rgba(.05,.09,.16,.6);c.set_line_width(7);c.set_line_cap(1);c.move_to(x,y0);c.line_to(x,min(1100,y0+L_));c.stroke();c.arc(x,min(1100,y0+L_),7,0,7);c.fill()
    c.restore();c.set_source_rgb(.050,.044,.052);c.set_line_width(38);c.rectangle(90,210,900,900);c.stroke();c.rectangle(50,1110,980,44);c.fill()
SC['breath']=breath
def ahead(c,u,t,p,at):   # ten years on: an older you by a lamp, holding today's picture, and laughing
    bg(c,480,560,(.30,.19,.13),.9);l=ss(3.4,4.3,u);b=1085
    glow(c,860,430,600,AM,.75);c.set_source_rgb(.05,.04,.045);c.rectangle(853,440,14,b-440);c.fill();c.new_path();c.move_to(800,300);c.line_to(920,300);c.line_to(985,460);c.line_to(735,460);c.close_path();q=C.LinearGradient(0,300,0,460);q.add_color_stop_rgb(0,.80,.52,.27);q.add_color_stop_rgb(1,1,.80,.50);c.set_source(q);c.fill()
    y=360+3*math.sin(t*1.2)-9*l*abs(math.sin(t*8));x=372;s=540
    c.save();c.translate(x,y+s);c.rotate(-.05*l);c.translate(-x,-y-s);head(c,x,y,s,1);c.set_source_rgb(.050,.036,.040);c.fill();rim(c,x,y,s,1,1.1)
    c.set_source_rgb(.16,.13,.13);c.new_path();c.arc(x-.40*s,y+.24*s,.135*s,0,7);c.fill();c.set_source_rgba(.95,.72,.42,.35);c.set_line_width(4);c.arc(x-.40*s,y+.24*s,.135*s,3.6,5.8);c.stroke()   # a grey bun
    c.set_source_rgb(.92,.66,.36);c.set_line_width(6);c.new_path();c.arc(x+.265*s,y+.445*s,.075*s,0,7);c.stroke();c.move_to(x+.19*s,y+.44*s);c.line_to(x-.04*s,y+.40*s);c.stroke();c.restore()
    X,Y=782,825+4*math.sin(t*1.2);c.save();c.translate(X,Y);c.rotate(.07);c.set_source_rgba(0,0,0,.4);c.rectangle(-138,-168,300,350);c.fill();c.set_source_rgb(.94,.87,.75);c.rectangle(-150,-180,300,350);c.fill();c.save();c.rectangle(-128,-158,256,256);c.clip();c.set_source_rgb(.62,.42,.27);c.paint();por(c,0,-30,102,3,1.2);c.restore();txt(c,'2027',0,146,46,(.28,.13,.07),1,'Wise Ital')
    c.restore()
    c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(.060,.040,.042);c.set_line_width(92);c.move_to(430,1230);c.line_to(530,1160);c.line_to(622,1045);c.stroke();c.set_source_rgb(.70,.43,.26);c.set_line_width(36);c.move_to(628,1025);c.line_to(660,985);c.stroke()
    for i in range(3): ph=((u-3.6)*.42+i/3);a=math.sin((ph%1)*math.pi)*l;txt(c,'ha',(560,630,590)[i],560-(ph%1)*230,(56,48,62)[i],(1,.86,.58),a,'Wise Ital')
SC['ahead']=ahead
