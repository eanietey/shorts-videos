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
def hang(c,x,y,w,a=1):   # a wide hanging lamp
    c.set_source_rgb(.03,.027,.035);c.set_line_width(6);c.move_to(x,0);c.line_to(x,y-90);c.stroke()
    glow(c,x,y+30,620,AM,.60*a);glow(c,x,y+16,230,(1,.86,.58),.85*a)
    c.new_path();c.move_to(x-w*.30,y-90);c.line_to(x+w*.30,y-90);c.line_to(x+w,y);c.line_to(x-w,y);c.close_path();q=C.LinearGradient(0,y-90,0,y);q.add_color_stop_rgb(0,.16,.09,.06);q.add_color_stop_rgb(1,.18+.55*a,.10+.33*a,.06+.14*a);c.set_source(q);c.fill()
    c.save();c.translate(x,y);c.scale(1,.12);c.arc(0,0,w,0,7);c.restore();c.set_source_rgb(.2+.8*a,.15+.72*a,.1+.48*a);c.fill()
def plate(c,x,y,r,k,food=0):
    for z,q in((1,(.92,.84,.72)),(.70,(.78,.68,.56))): c.save();c.translate(x,y);c.scale(1,.30);c.new_path();c.arc(0,0,r*z,0,7);c.restore();c.set_source_rgb(*(v*(.30+.70*k) for v in q));c.fill()
    if food: c.save();c.translate(x-r*.1,y-6);c.scale(1,.42);c.new_path();c.arc(0,0,r*.42,0,7);c.restore();c.set_source_rgb(.55*(.3+.7*k),.26*(.3+.7*k),.10);c.fill()
def glass(c,x,y,k):
    c.set_source_rgba(1,.84,.60,.34*(.3+.7*k));c.new_path();c.move_to(x-20,y-74);c.line_to(x+20,y-74);c.line_to(x+15,y);c.line_to(x-15,y);c.close_path();c.fill();c.set_source_rgba(.72,.20,.12,.85*(.35+.65*k));c.new_path();c.move_to(x-18,y-44);c.line_to(x+18,y-44);c.line_to(x+15,y);c.line_to(x-15,y);c.close_path();c.fill()

def mixface(c,x,y,s,v,hair,col,look=0,lit=1.1,nod=0):   # a face whose light goes from warm (v=0) to cold (v=1)
    face(c,x,y,s,nod,lit,look=look,hair=hair,col=col)
    if v>.01: c.push_group();face(c,x,y,s,nod,lit*.75,look=look,cold=1,hair=hair,col=tuple(z*.8 for z in col));c.pop_group_to_source();c.paint_with_alpha(v)
def haha(c,u,xs,y,a=1,sp=.42):
    for i,x in enumerate(xs): ph=(u*sp+i*.37)%1;txt(c,'ha',x,y-ph*170,(60,50,56,46)[i%4],(1,.86,.58),math.sin(ph*math.pi)*a,'Wise Ital')
def opposite(c,u,t,p,at):   # across the table from you: three friends, and the light leaves the one in the middle
    v=ss(.75,1.7,u);bg(c,540,560,(.32,.20,.15),.95);hang(c,540,300,180,1-.12*v)
    for x,s,h,cl,lk in((190,142,3,(.105,.045,.035),1),(890,142,2,(.050,.070,.080),-1)):
        j=-10*abs(math.sin(t*5+x));face(c,x,600+j,s,0,1.25,look=lk*(1-.4*math.sin(t*1.1+x)),hair=h,col=cl)
    q=C.RadialGradient(540,640,40,540,640,300);q.add_color_stop_rgba(0,.02,.03,.07,.62*v);q.add_color_stop_rgba(1,.02,.03,.07,0);c.set_source(q);c.arc(540,640,300,0,7);c.fill()
    mixface(c,540,622+8*v,160,v,1,(.085,.055,.050),nod=.55*v,lit=1.25);glow(c,540,660,250,BL,.20*v)
    haha(c,u,(135,930,285,800),440,.95)
    b=930;q=C.LinearGradient(0,b,0,b+200);q.add_color_stop_rgb(0,.56,.32,.17);q.add_color_stop_rgb(1,.07,.045,.04);c.set_source(q);c.new_path();c.move_to(20,b);c.line_to(1060,b);c.line_to(1180,b+200);c.line_to(-100,b+200);c.close_path();c.fill();pool(c,540,b+70,480,.45)
    for x in(190,540,890): plate(c,x,b+70,92,1-.35*v*(x==540),1);glass(c,x+120,b+52,1-.4*v*(x==540))
SC['opposite']=opposite
def turning(c,u,t,p,at):   # a hand keeps turning a glass. behind it a face, and a smile that stays on after the light has gone
    e=at(1);d=ss(e+1.6,e+2.5,u);bg(c,400,520,(.22,.16,.15),.9);glow(c,380,480,520,AM,.42*(1-.7*d))
    mixface(c,370,520,300,.15+.7*ss(e-.2,e+1.2,u),1,(.075,.050,.050),lit=1.0)
    k=ss(e-.4,e+.3,u);X,Y=370,520+66;bend=38*(1-d);c.set_line_cap(1);c.set_line_width(10);c.set_source_rgba(.16,.05,.04,.9*k);c.new_path();c.move_to(X-50,Y-bend*.35);c.curve_to(X-25,Y+bend*.75,X+25,Y+bend*.75,X+50,Y-bend*.35);c.stroke()
    b=1000;q=C.LinearGradient(0,b,0,b+190);q.add_color_stop_rgb(0,.46,.26,.14);q.add_color_stop_rgb(1,.05,.034,.034);c.set_source(q);c.rectangle(0,b,W,H);c.fill()
    x,y,w,h=770,b+78,125,360;a=u*1.5+.25*math.sin(u*3)
    glow(c,x,y-150,330,AM,.55);pool(c,x,y,210,.7)
    def body(z=1,top=0): c.new_path();c.move_to(x-w*z,y-h*(1-top));c.line_to(x+w*z,y-h*(1-top));c.line_to(x+w*.84*z,y);c.line_to(x-w*.84*z,y);c.close_path()
    body();c.set_source_rgba(1,.88,.68,.26);c.fill()
    c.save();body(.96,.36);c.clip();q=C.LinearGradient(0,y-h*.64,0,y);q.add_color_stop_rgb(0,.96,.58,.20);q.add_color_stop_rgb(1,.52,.20,.07);c.set_source(q);c.paint();c.restore()
    c.save();body();c.clip()
    for i in range(16):   # cut facets travel round as it turns
        an=a+i*2*math.pi/16;f=math.cos(an)
        if f>0: X=x+math.sin(an)*w*.95;c.set_source_rgba(1,.94,.78,.40*f);c.set_line_width(5+9*f);c.move_to(X,y-h*.60);c.line_to(x+(X-x)*.86,y-22);c.stroke()
    c.restore()
    for yy,ry,al in((y-h,.17,.9),(y-h*.64,.15,.5)): c.save();c.translate(x,yy);c.scale(1,ry);c.new_path();c.arc(0,0,w*(1 if al>.6 else .95),0,7);c.restore();c.set_source_rgba(1,.92,.74,al);c.set_line_width(5);c.stroke()
    # the hand: a sleeve from the right, four fingers round the glass
    m=9*math.sin(a*1.0);c.set_line_join(1);c.set_line_cap(1);c.set_source_rgb(.10,.055,.055);c.set_line_width(150);c.move_to(1180,y+20);c.line_to(1010,y-90);c.stroke()
    c.set_source_rgb(.60,.36,.22);c.set_line_width(110);c.move_to(965,y-118);c.line_to(925,y-140);c.stroke()
    for i in range(4):
        fy=y-232+i*50;L=(66,40,46,74)[i];c.set_source_rgb(.40,.21,.13);c.set_line_width(47);c.move_to(925,fy+22);c.line_to(x-w+L+m+60,fy+3);c.stroke();c.set_source_rgb(.74,.46,.29);c.set_line_width(40);c.move_to(925,fy+20);c.line_to(x-w+L+m+60,fy);c.stroke()
SC['turning']=turning
def tap(c,u,t,p,at):   # two people at the kitchen sink, from behind. on line 1 the words come out, over the running water
    e=at(1);v=ss(e-.2,e+1.6,u);bg(c,540,520,(.26,.17,.13),.95);glow(c,540,420,620,AM,.35+.2*v)
    c.set_source_rgb(.15,.10,.085)
    for i in range(7): c.rectangle(0,300+i*82,W,3);c.fill()
    c.set_source_rgb(.05,.075,.14);c.rectangle(340,250,400,360);c.fill();glow(c,540,420,230,(.3,.42,.7),.5);r=random.Random(4);c.save();c.rectangle(340,250,400,360);c.clip()
    for i in range(34): X=340+r.random()*400;Y=250+(r.random()*400+t*(26+20*r.random()))%380;c.set_source_rgba(.92,.95,1,.75);c.arc(X+8*math.sin(t+i),Y,2+2.6*r.random(),0,7);c.fill()
    c.restore();c.set_source_rgb(.34,.21,.13);c.set_line_width(16);c.rectangle(340,250,400,360);c.stroke();c.set_line_width(9);c.move_to(540,250);c.line_to(540,610);c.stroke()
    q=C.LinearGradient(0,800,0,860);q.add_color_stop_rgb(0,.66,.42,.24);q.add_color_stop_rgb(1,.28,.16,.10);c.set_source(q);c.rectangle(0,800,W,46);c.fill();c.set_source_rgb(.12,.075,.065);c.rectangle(0,846,W,340);c.fill()
    c.set_source_rgb(.05,.04,.045);c.save();c.translate(540,812);c.scale(1,.16);c.new_path();c.arc(0,0,135,0,7);c.restore();c.fill()
    c.set_source_rgb(.86,.74,.58);c.set_line_width(20);c.set_line_cap(0);c.new_path();c.move_to(592,800);c.line_to(592,700);c.curve_to(592,630,520,630,520,694);c.stroke()
    for i in range(4): c.set_source_rgba(.80,.90,1,.55);c.set_line_width(4);X=513+i*4.6+1.3*math.sin(t*21+i*2);c.move_to(X,700);c.line_to(X+1.5*math.sin(t*17+i),810);c.stroke()
    for i in range(5): ph=(t*1.7+i/5)%1;c.set_source_rgba(.85,.93,1,.5*(1-ph));c.arc(520+(i-2)*22*ph,808-24*math.sin(ph*3.14),4,0,7);c.fill()
    for x,s,h,cl,f in((262,190,1,(.115,.060,.060),1),(822,196,3,(.055,.070,.095),-1)):   # from behind
        y=560+3*math.sin(t*1.3+x);x+=f*14*v;c.set_source_rgb(*cl);c.new_path();c.move_to(x-s*.86,1190);c.curve_to(x-s*.95,y+s*1.05,x-s*.72,y+s*.86,x-s*.16,y+s*.66);c.line_to(x-s*.16,y);c.line_to(x+s*.16,y);c.line_to(x+s*.16,y+s*.66);c.curve_to(x+s*.72,y+s*.86,x+s*.95,y+s*1.05,x+s*.86,1190);c.close_path();c.fill_preserve();c.save();c.clip();glow(c,540,700,430,AM,.68+.2*v);c.restore()
        hc=(.13,.065,.040) if h==1 else (.045,.038,.045)
        c.save();c.translate(x+f*s*.04*v,y+(s*.12 if h==1 else 0));c.scale(1,1.30 if h==1 else 1.16);c.new_path();c.arc(0,0,s*(.45 if h==1 else .40),0,7);c.restore();c.set_source_rgb(*hc);c.fill_preserve();c.save();c.clip();glow(c,540,520,460,AM,.72);c.restore()
    for i in range(12):   # what comes out, at last: small warm lights crossing over
        ph=(u-e)*.40-i*.10
        if 0<ph<1: X=330+ph*420;Y=600-120*math.sin(ph*math.pi)+16*math.sin(i*2.1+t);a=math.sin(ph*math.pi);glow(c,X,Y,46,(1,.84,.5),.9*a);c.set_source_rgba(1,.95,.78,a);c.arc(X,Y,6,0,7);c.fill()
SC['tap']=tap
def landing(c,u,t,p,at):   # a child in a dark hall, listening at a door before going in. light under the door, somebody pacing
    c.set_source_rgb(.030,.036,.058);c.paint();glow(c,600,640,900,(.13,.18,.32),.9);b=1070;c.set_source_rgb(.022,.024,.038);c.rectangle(0,b,W,H-b);c.fill()
    c.set_source_rgba(.10,.13,.22,.55);c.rectangle(0,860,W,8);c.fill()
    for i in range(7): c.rectangle(i*180-20,868,4,b-868);c.fill()
    x0,x1,y0=520,900,250;fl=1+.03*math.sin(t*8);glow(c,710,b-10,620,AM,.55*fl)
    c.set_source_rgb(1,.80,.46);c.rectangle(x0-9,y0-9,x1-x0+18,b-y0+9);c.fill();c.set_source_rgb(.105,.082,.085);c.rectangle(x0,y0,x1-x0,b-y0-26);c.fill()
    c.set_source_rgb(.070,.056,.064)
    for yy,h in((300,300),(650,330)): c.rectangle(x0+50,yy,x1-x0-100,h);c.fill()
    c.set_source_rgb(.90,.62,.32);c.arc(x0+36,690,15,0,7);c.fill()
    q=C.LinearGradient(0,b,0,b+330);q.add_color_stop_rgba(0,1,.74,.40,.80);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(x0,b);c.line_to(x1,b);c.line_to(x1+130,b+330);c.line_to(x0-130,b+330);c.close_path();c.fill()
    px=710+120*math.sin(t*1.15)
    for d in(-34,34):   # the shadow of two feet, pacing
        c.set_source_rgb(.05,.035,.04);c.rectangle(px+d-20,b-26,40,26);c.fill();q=C.LinearGradient(0,b,0,b+300);q.add_color_stop_rgba(0,.02,.02,.035,.9);q.add_color_stop_rgba(1,.02,.02,.035,0);c.set_source(q);c.new_path();c.move_to(px+d-20,b);c.line_to(px+d+20,b);c.line_to(px+d*2.1+34,b+300);c.line_to(px+d*2.1-34,b+300);c.close_path();c.fill()
    # hooks and grown-up coats, high above the child
    c.set_source_rgb(.09,.075,.085);c.rectangle(70,430,330,18);c.fill()
    for i,(x,h) in enumerate(((130,330),(240,280),(345,310))): c.set_source_rgb(*((.050,.050,.070),(.075,.050,.055),(.045,.055,.080))[i]);c.new_path();c.move_to(x,440);c.curve_to(x+62,470,x+58,560,x+54,440+h);c.line_to(x-54,440+h);c.curve_to(x-58,560,x-62,470,x,440);c.close_path();c.fill()
    x,s=432,1.0;l=6*math.sin(t*.9);B_=b+34   # the child, in pyjamas, one hand on the frame
    def lim(col,off):
        c.set_source_rgb(*col);c.set_line_cap(1);c.set_line_width(38);c.move_to(x-20+off,B_-120);c.line_to(x-22+off,B_-12);c.move_to(x+22+off,B_-120);c.line_to(x+24+off,B_-12);c.stroke()
        c.new_path();c.move_to(x-32+off,B_-270);c.curve_to(x-58+off,B_-230,x-56+off,B_-150,x-54+off,B_-100);c.line_to(x+52+off,B_-100);c.curve_to(x+56+off,B_-160,x+54+off,B_-230,x+34+off,B_-270);c.close_path();c.fill()
        c.set_line_width(28);c.move_to(x+34+off,B_-240);c.line_to(x+84+off,B_-300);c.stroke();c.save();c.translate(x+10+l+off,B_-318);c.scale(1,1.08);c.new_path();c.arc(0,0,58,0,7);c.restore();c.fill()
    lim((1,.72,.40),8);lim((.27,.165,.150),0);c.set_source_rgb(.10,.055,.045);c.new_path();c.arc(x+6+l,B_-326,63,1.9,5.6);c.close_path();c.fill()
SC['landing']=landing
def unseen(c,u,t,p,at):   # the same dinner from outside, through a window in the snow. everybody is warm, and one of them has gone quiet: you
    e=at(1);v=ss(1.0,2.6,u);c.set_source_rgb(.035,.045,.078);c.paint();r=random.Random(6)
    c.set_source_rgba(.055,.068,.11,1)
    for i in range(13):
        for j in range(8): c.rectangle(j*156-(78 if i%2 else 0),150+i*80,148,72);c.fill()
    X,Y,ww,hh=120,300,840,640;glow(c,540,640,820,AM,.55);c.set_source_rgb(.55,.33,.18);c.rectangle(X,Y,ww,hh);c.fill();c.save();c.rectangle(X,Y,ww,hh);c.clip();glow(c,440,440,620,(1,.80,.48),.85)
    c.set_source_rgb(.10,.06,.05);c.set_line_width(5);c.move_to(440,300);c.line_to(440,360);c.stroke();c.new_path();c.move_to(400,360);c.line_to(480,360);c.line_to(530,420);c.line_to(350,420);c.close_path();c.fill();c.set_source_rgb(1,.93,.72);c.rectangle(350,420,180,9);c.fill()
    for x,s,h,cl,lk in((225,84,3,(.105,.045,.035),1),(390,88,2,(.050,.070,.080),1),(560,86,0,(.090,.070,.035),-1)): face(c,x,610-9*abs(math.sin(t*4.6+x)),s,0,1.25,look=lk,hair=h,col=cl)
    q=C.LinearGradient(640,0,960,0);q.add_color_stop_rgba(0,.03,.045,.10,0);q.add_color_stop_rgba(.5,.03,.045,.10,.80*v);q.add_color_stop_rgba(1,.03,.045,.10,.85*v);c.set_source(q);c.rectangle(640,Y,330,hh);c.fill()
    mixface(c,815,625,92,v,1,(.075,.055,.070),look=-1,nod=.4*v);haha(c,u,(185,290,585,650),520,.9)
    c.set_source_rgb(.30,.16,.09);c.rectangle(X,800,ww,150);c.fill();c.set_source_rgb(.62,.38,.20);c.rectangle(X,796,ww,12);c.fill()
    for x in(225,390,560,815): plate(c,x,818,46,1-.4*v*(x>800),0)
    c.restore();c.set_source_rgb(.085,.070,.080);c.set_line_width(26);c.rectangle(X,Y,ww,hh);c.move_to(690,Y);c.line_to(690,Y+hh);c.stroke();c.set_source_rgb(.70,.76,.88);c.new_path();c.move_to(X-46,Y+hh+44);c.curve_to(X+100,Y+hh-20,X+500,Y+hh+4,X+ww+46,Y+hh+44);c.close_path();c.fill();c.set_source_rgb(.10,.085,.095);c.rectangle(X-46,Y+hh+40,ww+92,26);c.fill()
    for i in range(80): sp=60+r.random()*90;x=(r.random()*W+26*math.sin(t*.7+i));y=150+(r.random()*1010+t*sp)%1010;c.set_source_rgba(.94,.96,1,(.35+.5*r.random())*(1-ss(1080,1160,y)));c.arc(x,y,2+4.5*r.random(),0,7);c.fill()
SC['unseen']=unseen
def porch(c,u,t,p,at):   # two people on the back step, from behind. one of them says it, and the other moves closer
    c.set_source_rgb(.020,.028,.055);c.paint();glow(c,540,420,950,(.17,.25,.46),.9);r=random.Random(15);e=at(1);v=ss(at(-1)+.0,at(-1)+1.0,u)
    for i in range(80): c.set_source_rgba(.86,.91,1,(.25+.6*r.random())*(.7+.3*math.sin(t*1.5+i)));c.arc(r.random()*W,150+r.random()*620,1.4+1.8*r.random(),0,7);c.fill()
    c.set_source_rgb(.030,.040,.070);c.new_path();c.move_to(0,800);c.curve_to(260,730,420,790,620,745);c.curve_to(800,715,950,770,W,735);c.line_to(W,1200);c.line_to(0,1200);c.close_path();c.fill()
    for x,y in((150,752),(860,742),(930,748)): c.set_source_rgb(1,.78,.44);c.rectangle(x,y,14,14);c.fill();glow(c,x+7,y+7,60,AM,.6)
    glow(c,540,1150,760,AM,.75)
    for x,s,h,cl,f in((770-105*v,176,3,(.075,.090,.125),-1),(330,168,1,(.150,.080,.075),1)):
        y=640+3*math.sin(t*1.2+f);c.save();c.translate(x,1100);c.rotate(-.055*v if f<0 else .02*v);c.translate(-x,-1100)
        def bd(): c.new_path();c.move_to(x-s*1.0,1110);c.curve_to(x-s*1.05,y+s*1.2,x-s*.80,y+s*.82,x-s*.17,y+s*.62);c.line_to(x-s*.16,y);c.line_to(x+s*.16,y);c.line_to(x+s*.17,y+s*.62);c.curve_to(x+s*.80,y+s*.82,x+s*1.05,y+s*1.2,x+s*1.0,1110);c.close_path()
        bd();c.set_source_rgb(*cl);c.fill();bd();c.save();c.clip();q=C.LinearGradient(0,1130,0,700);q.add_color_stop_rgba(0,1,.66,.34,.55);q.add_color_stop_rgba(1,1,.66,.34,.06);c.set_source(q);c.paint();c.restore()
        c.save();c.translate(x,y+(s*.10 if h==1 else 0));c.scale(1,1.32 if h==1 else 1.16);c.new_path();c.arc(0,0,s*(.46 if h==1 else .40),0,7);c.restore();c.set_source_rgb(*((.16,.080,.050) if h==1 else (.060,.052,.062)));c.fill_preserve();c.set_source_rgba(.62,.74,1,.35);c.set_line_width(4);c.stroke();c.restore()
    q=C.LinearGradient(0,1090,0,1190);q.add_color_stop_rgb(0,.64,.40,.22);q.add_color_stop_rgb(1,.14,.08,.06);c.set_source(q);c.rectangle(0,1090,W,110);c.fill()
    bubble(c,500,400,'lately, the quiet one is me',ss(e-.05,e+.35,u),1,-1,62)
SC['porch']=porch
