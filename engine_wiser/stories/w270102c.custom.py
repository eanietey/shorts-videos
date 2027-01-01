def face(c,x,y,s,*z,cut=1000,**k): c.save();c.rectangle(-300,0,1700,cut);c.clip();face_(c,x,y,s,*z,**k);c.restore()
def face_(c,x,y,s,nod=0,lit=.8,col=(.030,.026,.034),look=0,cold=0,hair=None):   # head and shoulders from the front, features lost in the warm half light; nod 0..1 tips it down
    d=nod*s*.17;hair=int(x*7+s)%4 if hair is None else hair;K=(.40,.55,.90) if cold else (1,.70,.38)
    def body(): c.new_path();c.move_to(x-s*1.02,y+s*4);c.line_to(x-s*.98,y+s*1.5);c.curve_to(x-s*.92,y+s*.84,x-s*.42,y+s*.78,x-s*.17,y+s*.60);c.line_to(x-s*.16,y+s*.2);c.line_to(x+s*.16,y+s*.2);c.line_to(x+s*.17,y+s*.60);c.curve_to(x+s*.42,y+s*.78,x+s*.92,y+s*.84,x+s*.98,y+s*1.5);c.line_to(x+s*1.02,y+s*4);c.close_path()
    def el(X,Y,a,b): c.save();c.translate(X,Y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
    def lite(f,w,a):   # lamp light along the upper edge
        c.save();f();c.clip();f();q=C.LinearGradient(0,y-s*.6,0,y+s*1.5);q.add_color_stop_rgba(0,*K,a);q.add_color_stop_rgba(1,*K,0);c.set_source(q);c.set_line_width(w);c.stroke();c.restore()
    body();c.set_source_rgb(*col);c.fill();lite(body,s*.05,.55*lit)
    H=(.115,.060,.045) if hair==1 else (.075,.050,.050);X=x+look*s*.05;Y=y+d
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
def hang(c,x,y,w,a=1):   # a wide hanging lamp
    c.set_source_rgb(.03,.027,.035);c.set_line_width(6);c.move_to(x,0);c.line_to(x,y-90);c.stroke()
    glow(c,x,y+30,620,AM,.60*a);glow(c,x,y+16,230,(1,.86,.58),.85*a)
    c.new_path();c.move_to(x-w*.30,y-90);c.line_to(x+w*.30,y-90);c.line_to(x+w,y);c.line_to(x-w,y);c.close_path();q=C.LinearGradient(0,y-90,0,y);q.add_color_stop_rgb(0,.16,.09,.06);q.add_color_stop_rgb(1,.18+.55*a,.10+.33*a,.06+.14*a);c.set_source(q);c.fill()
    c.save();c.translate(x,y);c.scale(1,.12);c.arc(0,0,w,0,7);c.restore();c.set_source_rgb(.2+.8*a,.15+.72*a,.1+.48*a);c.fill()
def plate(c,x,y,r,k,food=0):
    for z,q in((1,(.92,.84,.72)),(.70,(.78,.68,.56))): c.save();c.translate(x,y);c.scale(1,.30);c.new_path();c.arc(0,0,r*z,0,7);c.restore();c.set_source_rgb(*(v*(.30+.70*k) for v in q));c.fill()
    if food: c.save();c.translate(x-r*.1,y-6);c.scale(1,.42);c.new_path();c.arc(0,0,r*.42,0,7);c.restore();c.set_source_rgb(.55*(.3+.7*k),.26*(.3+.7*k),.10);c.fill()

GRN=(.10,.34,.27);RST=(.40,.17,.10)
def ell(c,x,y,a,b): c.save();c.translate(x,y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore()
def fig(c,x,b,h,f,step,coat,lit=1,L=-1,hair=(.09,.05,.045)):   # a standing figure in a coloured coat. L = side the light comes from
    k=h/100;c.save();c.translate(x,b);c.scale(k,k);dk=tuple(v*.45 for v in coat);lt=tuple(min(1,v*1.7+.10) for v in coat)
    for z in(-1,1): d=z*step*11;c.new_path();c.move_to(z*5-5.5,-34);c.line_to(z*5+5.5,-34);c.line_to(d+z*3+4,0);c.line_to(d+z*3+4+f*3,0);c.line_to(d+z*3-4,0);c.close_path();c.set_source_rgb(.05,.045,.06);c.fill()
    ell(c,f*1.5,-88,6.6,8);c.set_source_rgb(.62,.37,.23);c.fill();c.new_path();c.move_to(f*7,-91);c.line_to(f*9.6,-86.5);c.line_to(f*6,-85);c.close_path();c.fill();c.rectangle(-3.5,-84,8,8);c.fill()
    c.new_path();c.arc(f*.2,-90,8.0,2.1 if f>0 else -2.26,(2.1 if f>0 else -2.26)+3.3);c.close_path();c.set_source_rgb(*hair);c.fill()
    c.new_path();c.move_to(-9,-78);c.curve_to(-14,-74,-14,-58,-14.5,-27);c.line_to(14.5,-27);c.curve_to(14,-58,13,-74,8,-78);c.curve_to(4,-81,-5,-81,-9,-78);c.close_path()
    q=C.LinearGradient(-14,0,14,0);A,B=(lt,dk) if L<0 else (dk,lt);q.add_color_stop_rgb(0,*[v*lit for v in A]);q.add_color_stop_rgb(.55,*[v*lit*.8 for v in coat]);q.add_color_stop_rgb(1,*[v*lit for v in B]);c.set_source(q);c.fill()
    c.set_source_rgba(.02,.03,.03,.6);c.set_line_width(1);c.move_to(f*2.5,-76);c.line_to(f*2.5,-28);c.stroke();c.set_line_width(5.5);c.set_line_cap(1);c.set_source_rgb(*[v*.72*lit for v in coat]);c.move_to(-f*4,-70);c.line_to(-f*5-step*5,-46);c.stroke();c.restore()
def steam(c,x,y,t,a,h=120):
    c.set_line_cap(1)
    for i in(-1,0,1):
        for j in range(12):
            v=j/12;w=(v+t*.22+i*.3)%1;X=x+i*20+12*math.sin(w*7+i+t);Y=y-w*h;c.set_source_rgba(1,.93,.80,.20*a*math.sin(w*math.pi));c.new_path();c.arc(X,Y,8+8*w,0,7);c.fill()
def bowl(c,x,y,r,k=1):
    c.new_path();c.move_to(x-r,y);c.curve_to(x-r*.85,y+r*.75,x-r*.4,y+r*.8,x,y+r*.8);c.curve_to(x+r*.4,y+r*.8,x+r*.85,y+r*.75,x+r,y);c.close_path();q=C.LinearGradient(x-r,0,x+r,0);q.add_color_stop_rgb(0,.93*k,.84*k,.70*k);q.add_color_stop_rgb(1,.52*k,.42*k,.34*k);c.set_source(q);c.fill()
    ell(c,x,y,r,r*.24);c.set_source_rgb(.98*k,.90*k,.76*k);c.fill();ell(c,x,y+2,r*.86,r*.18);c.set_source_rgb(.78*k,.36*k,.13*k);c.fill()
def tabletop(c,b,x0=-60,x1=1140,h=250):
    q=C.LinearGradient(0,b,0,b+h);q.add_color_stop_rgb(0,.56,.32,.17);q.add_color_stop_rgb(1,.07,.045,.04);c.set_source(q);c.new_path();c.move_to(x0+40,b);c.line_to(x1-40,b);c.line_to(x1+60,b+h);c.line_to(x0-60,b+h);c.close_path();c.fill()

def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
def sky(c,x,y,w,h,d,t):   # a window; d 0 night .. 1 day
    c.save();c.rectangle(x,y,w,h);c.clip();q=C.LinearGradient(0,y,0,y+h);q.add_color_stop_rgb(0,*mix((.05,.09,.22),(.50,.68,.86),d));q.add_color_stop_rgb(1,*mix((.12,.19,.36),(.98,.80,.56),d));c.set_source(q);c.paint()
    r=random.Random(4)
    for i in range(16): c.set_source_rgba(.9,.94,1,(1-d)*(.3+.6*r.random()));c.new_path();c.arc(x+r.random()*w,y+r.random()*h*.6,2.4,0,7);c.fill()
    c.new_path();c.arc(x+w*.27,y+h*.30,26,0,7);c.set_source_rgba(1,.94,.78,1-d);c.fill()
    for i in range(7): hh=50+70*r.random();c.set_source_rgb(*mix((.03,.045,.09),(.40,.42,.48),d));c.rectangle(x+i*w/7,y+h-hh,w/7+1,hh);c.fill()
    c.restore();c.set_source_rgb(*mix((.34,.22,.15),(.60,.42,.28),d));c.set_line_width(18);c.rectangle(x,y,w,h);c.stroke();c.set_line_width(9);c.move_to(x+w/2,y);c.line_to(x+w/2,y+h);c.stroke()
def faucet(c,x,y,s,t,run=1):   # base at x,y; spout to the left
    for w,col in((s*.34,(.30,.32,.36)),(s*.20,(.66,.68,.70)),(s*.06,(.98,.95,.88))):
        c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.new_path();c.move_to(x,y);c.line_to(x,y-s*1.5);c.curve_to(x,y-s*2.5,x-s*1.4,y-s*2.5,x-s*1.4,y-s*1.45);c.stroke()
    c.set_source_rgb(.72,.36,.20);wrect(c,x+s*.18,y-s*.95,s*.62,s*.24,s*.1);c.fill()
    if run:
        X=x-s*1.4;c.set_line_cap(0);q=C.LinearGradient(0,y-s*1.3,0,y+s*.7);q.add_color_stop_rgba(0,.80,.92,1,.95);q.add_color_stop_rgba(1,.55,.76,1,.75);c.set_source(q);c.set_line_width(s*.2);c.new_path();c.move_to(X,y-s*1.3);c.line_to(X,y+s*.7);c.stroke()
        for i in range(6): v=(t*2.4+i/6)%1;c.set_source_rgba(1,1,1,.8*(1-v));c.set_line_width(s*.045);c.move_to(X+(i%3-1)*s*.05,y-s*1.25+v*s*1.8);c.line_to(X+(i%3-1)*s*.05,y-s*1.05+v*s*1.8);c.stroke()
def kitchen(c,t,d,lamp,run=1,x=0):   # tiles, window, counter with the tap
    c.set_source_rgb(*mix((.085,.075,.10),(.30,.25,.22),d));c.paint();glow(c,470,250,900,AM,.55*lamp)
    c.set_line_width(3);c.set_source_rgba(0,0,0,.20)
    for i in range(12): c.move_to(0,640+i*56);c.line_to(W,640+i*56);c.stroke()
    for i in range(14): c.move_to(i*84,640);c.line_to(i*84,1000);c.stroke()
    sky(c,80,270,330,330,d,t)
    c.set_source_rgb(.10,.065,.06);c.rectangle(0,1100,W,H);c.fill()
def counter(c,t,x0,x1,y,run=1,k=1):
    c.set_source_rgb(.15*k,.25*k,.27*k);c.rectangle(x0+14,y,x1-x0-28,260);c.fill();c.set_source_rgba(0,0,0,.35);c.set_line_width(5)
    for i in(0,1): w=(x1-x0-28)/2;c.rectangle(x0+30+i*w,y+56,w-34,180);c.stroke();c.set_source_rgb(.85*k,.58*k,.28*k);c.new_path();c.arc(x0+(w-26 if i==0 else w+52),y+120,9,0,7);c.fill();c.set_source_rgba(0,0,0,.35)
    c.set_source_rgb(.66*k,.44*k,.27*k);wrect(c,x0,y-18,x1-x0,36,8);c.fill()
SAY='here we go again'
def stillthere(c,u,t,p,at):   # the other one walks off and the light goes out. the sentence stays. line 1: days pass in the window, you have not moved
    e=at(1);out=ss(.25,1.9,u);off=ss(1.55,1.85,u);z=max(0,u-e-.1);d=.5-.5*math.cos(z*3.3) if z>0 else 0
    kitchen(c,t,d*.95,1-.62*off)
    hx,hy,b=760,330,1100;c.set_source_rgb(*mix((.98,.74,.42),(.035,.04,.075),off));c.rectangle(hx,hy,250,b-hy);c.fill()
    c.save();c.rectangle(hx,hy,250,b-hy);c.clip();fig(c,hx+70+330*out,b+6-50*out,600-60*out,1,.7*math.sin(u*7.5)*(1-off),RST,1.15-.5*off,-1,hair=(.22,.11,.06));c.restore()
    c.set_source_rgb(.24,.13,.085);c.set_line_width(24);c.move_to(hx,b);c.line_to(hx,hy);c.line_to(hx+250,hy);c.line_to(hx+250,b);c.stroke()
    counter(c,t,30,420,880,k=.9+.5*d);faucet(c,300,866,74,t)
    glow(c,585,820,420,AM,.42);pool(c,585,1110,230,.5);fig(c,585,1122,640,1,0,GRN,1.35,-1)
    g=.55+.45*ss(1.6,2.4,u);glow(c,590,330,330,AM,.35*g);c.new_path();c.move_to(640,380);c.line_to(700,380);c.line_to(748,452);c.close_path();c.set_source_rgb(.97,.86,.66);c.fill();bubble(c,548,345,SAY,1,1,0,58)
SC['stillthere']=stillthere
def panel(c,x,y,w,h,f):
    c.save();wrect(c,x,y,w,h,26);c.clip();f();c.restore();wrect(c,x,y,w,h,26);c.set_source_rgba(.95,.72,.42,.55);c.set_line_width(5);c.stroke()
def twomem(c,u,t,p,at):   # the same minute, kept twice: one sharp, one fog
    e=at(1);v=ss(e-.25,e+.5,u);c.set_source_rgb(.03,.03,.045);c.paint();glow(c,540,420,800,AM,.25)
    def A():
        c.set_source_rgb(.20,.14,.12);c.paint();glow(c,330,330,620,AM,.8);c.set_line_width(3);c.set_source_rgba(0,0,0,.22)
        for i in range(9): c.move_to(60,210+i*70);c.line_to(1020,210+i*70);c.move_to(80+i*120,170);c.line_to(80+i*120,700);c.stroke()
        c.set_source_rgb(.60,.40,.25);c.rectangle(60,590,960,120);c.fill();ell(c,330,622,190,34);c.set_source_rgb(.16,.20,.24);c.fill()
        for i in range(3): R=(t*1.1+i/3)%1;ell(c,302,622,26+110*R,6+22*R);c.set_source_rgba(.75,.90,1,.75*(1-R));c.set_line_width(4);c.stroke()
        faucet(c,470,592,120,t);bubble(c,765,330,SAY,ss(.9,1.25,u),1,-1,62)
        c.set_source_rgb(.80,.28,.16);wrect(c,760,486,110,112,14);c.fill();c.set_line_width(14);c.set_source_rgb(.80,.28,.16);c.new_path();c.arc(880,540,26,-1.5,1.5);c.stroke();c.set_source_rgba(1,.8,.6,.5);c.rectangle(774,496,8,88);c.fill()
    panel(c,70,190,940,500,A)
    if v>0:
        c.push_group()
        def B():
            c.set_source_rgb(.10,.13,.21);c.paint();glow(c,540,900,520,(.40,.52,.80),.5)
            for i in range(9): glow(c,120+i*115+26*math.sin(t*.5+i),900+70*math.sin(i*2.1),210,(.55,.64,.82),.15)
            X,Y=300,920;c.set_source_rgba(.78,.84,.95,.85);c.new_path();c.arc(X,Y,92,0,7);c.fill();c.set_source_rgb(.12,.15,.24);c.set_line_cap(1)
            for a,l,w in((-1.571,62,9),(-1.571-.55,44,13)): c.set_line_width(w);c.move_to(X,Y);c.line_to(X+math.cos(a)*l,Y+math.sin(a)*l);c.stroke()
            txt(c,'it was late',680,944,96,(.86,.90,1),.9*ss(e+.2,e+.8,u),'Wise Ital')
        panel(c,70,730,940,370,B);c.pop_group_to_source();c.paint_with_alpha(v)
SC['twomem']=twomem
def script_(c,x,y,w,n,pr,seed=1,col=(.20,.11,.08)):   # handwriting, n lines, pr = lines written so far
    r=random.Random(seed)
    for i in range(n):
        k=min(1,max(0,pr-i));L=w*(.86+.14*r.random());ph=r.random()*9
        if k<=0: continue
        c.set_source_rgb(*col);c.set_line_width(5);c.set_line_cap(1);c.set_line_join(1);c.new_path();st=False;X=0
        while X<L*k:
            gap=math.sin(X*.045+ph)>.86
            if gap: c.stroke();c.new_path();st=False
            else: yy=y+i*58+10*math.sin(X*.33+ph)+5*math.sin(X*.13);(c.line_to if st else c.move_to)(x+X+4*math.sin(X*.33),yy);st=True
            X+=3
        c.stroke()
def pages(c,u,t,p,at):   # two stories on a desk. line 1: the left one keeps going, off the table. line 2: the right one is one sentence, and folded shut
    e1=at(1);e2=at(2);q=C.LinearGradient(0,150,0,1250);q.add_color_stop_rgb(0,.34,.19,.11);q.add_color_stop_rgb(1,.12,.07,.055);c.set_source(q);c.paint();glow(c,540,420,760,AM,.45)
    c.set_source_rgba(0,0,0,.16);c.set_line_width(4)
    for i in range(8): c.move_to(i*154,0);c.line_to(i*154,H);c.stroke()
    a=ss(e1-.3,e1+2.6,u);h=430+400*a;x,y=80,220
    c.set_source_rgba(0,0,0,.35);c.rectangle(x+12,y+14,440,h);c.fill();c.set_source_rgb(.97,.90,.76);c.rectangle(x,y,440,h);c.fill()
    c.save();c.rectangle(x,y,440,h);c.clip();txt(c,'what they did',x+220,y+72,60,(.62,.20,.11),1,'Wise Ital');pr=1.6*ss(.2,1.6,u)+max(0,u-e1+.2)*3.6;script_(c,x+40,y+135,350,12,pr);c.restore()
    X,Y=590,220;f=ss(at(-1)-.45,at(-1)+.25,u);hh=430
    c.set_source_rgba(0,0,0,.35);c.rectangle(X+12,Y+14,410,hh*(1-.5*f));c.fill();c.set_source_rgb(.84,.84,.84);c.rectangle(X,Y,410,hh*(1-.5*f));c.fill()
    txt(c,'what I did',X+205,Y+72,60,(.20,.28,.46),1,'Wise Ital');k=.6*ss(.5,1.6,u)+1.1*ss(e2,e2+1.6,u);script_(c,X+40,Y+135,300,2,k,5,(.16,.18,.26))
    g=ss(e2+1.5,e2+1.8,u);c.set_source_rgba(.16,.18,.26,g);c.new_path();c.arc(X+340,Y+200,13,0,7);c.fill()
    if f>0:   # the lower half folds up and over
        s=1-2*f;yf=Y+hh/2;top=yf+hh/2*s;c.new_path();c.move_to(X,yf);c.line_to(X+410,yf);w=18*math.sin(f*math.pi);c.line_to(X+410+w,top);c.line_to(X-w,top);c.close_path();c.set_source_rgb(*((.70,.70,.72) if s>0 else (.76,.77,.80)));c.fill()
        if s<-.9: txt(c,'closed',X+205,Y+132,74,(.20,.28,.46),ss(.95,1,f),'Wise Ital')
SC['pages']=pages
def hallway(c,u,t,p,at):   # now you are the one walking out. line 1: your light is gone, the kitchen behind you is still lit and somebody is in it
    e=at(1);v=ss(e-.3,e+.6,u);z=1+.42*ss(e-.2,at(-1)+.3,u);bg(c,540,640,(.16,.12,.14),.8)
    c.save();c.translate(540,640);c.scale(z,z);c.translate(-540,-640)
    for i,(w,k) in enumerate(((1.0,.15),(.74,.115),(.52,.08))): c.set_source_rgb(k*(1.15-.5*v),k*(.72-.25*v),k*(.62-.1*v));c.rectangle(540-620*w,640-640*w,1240*w,1130*w);c.fill()
    x0,x1,y0,b=380,700,400,985;glow(c,540,690,640,AM,.55+.2*v)
    c.set_source_rgb(.62,.40,.22);c.rectangle(x0,y0,x1-x0,b-y0);c.fill();c.save();c.rectangle(x0,y0,x1-x0,b-y0);c.clip();glow(c,540,520,330,(1,.84,.54),.8)
    counter(c,t,360,535,800,k=1.1);faucet(c,498,792,32,t);fig(c,612,b-2,400,-1,0,RST,1.25,-1,hair=(.22,.11,.06));bubble(c,540,500,SAY,1,1,-1,33);c.restore()
    c.set_source_rgb(.25,.14,.09);c.set_line_width(20);c.move_to(x0,b);c.line_to(x0,y0);c.line_to(x1,y0);c.line_to(x1,b);c.stroke()
    q=C.LinearGradient(0,b,0,1300);q.add_color_stop_rgba(0,1,.76,.44,.6);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(x0,b);c.line_to(x1,b);c.line_to(x1+170,1300);c.line_to(x0-170,1300);c.close_path();c.fill();c.restore()
    if v<1:
        c.push_group();g=ss(0,2.4,u);face(c,250-50*g,560+10*abs(math.sin(u*4)),250+70*g,.25,1.2,look=-1,hair=3,col=GRN,cut=1920);q=C.LinearGradient(0,1020,0,1330);q.add_color_stop_rgba(0,.02,.022,.032,0);q.add_color_stop_rgba(1,.02,.022,.032,1);c.set_source(q);c.rectangle(0,1020,W,H);c.fill();c.pop_group_to_source();c.paint_with_alpha(1-v)
SC['hallway']=hallway
def asking(c,u,t,p,at):   # the same kitchen, sitting on the floor against the counter. a short question, a long answer
    e=at(1);d=.10;kitchen(c,t,d,1.0,0);glow(c,540,760,640,AM,.35)
    counter(c,t,0,1080,760,k=1.0);faucet(c,590,746,44,t,0)
    k=u/.9;dr=(u*.7)%1;c.set_source_rgba(.75,.90,1,.9*(1-dr));c.new_path();c.arc(528,690+56*dr*dr,5,0,7);c.fill()
    face(c,270,830,150,.10+.18*ss(e,e+1,u),1.4,look=1,hair=3,col=GRN,cut=1250);face(c,810,830,150,.05,1.5,look=-1,hair=1,col=RST,cut=1250)
    q=C.LinearGradient(0,1080,0,1240);q.add_color_stop_rgba(0,.04,.028,.032,0);q.add_color_stop_rgba(1,.04,.028,.032,1);c.set_source(q);c.rectangle(0,1080,W,H);c.fill();bubble(c,285,606,'what do you remember?',ss(.35,.7,u),1,-1,46)
    a=ss(e-.35,e+.05,u);L=('the tap was on','you went upstairs','I stood there','for an hour')
    if a>0:
        n=1+2.99*ss(e+.1,at(-1)-.1,u);h=70+70*n;x,w,y1=560,460,610;y=y1-h
        c.push_group();wrect(c,x,y,w,h,46);c.set_source_rgb(.97,.86,.66);c.fill();c.new_path();c.move_to(780,y1-12);c.line_to(836,y1-12);c.line_to(800,y1+46);c.close_path();c.fill()
        for i,l in enumerate(L): txt(c,l,x+w/2,y+76+i*70,52,(.20,.10,.07),ss(i-.1,i+.35,n-.9+(.3 if i==0 else 0)),'Wise Ital')
        c.pop_group_to_source();c.paint_with_alpha(a)
SC['asking']=asking
