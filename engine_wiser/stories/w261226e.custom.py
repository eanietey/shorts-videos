def bubble(c,x,y,s,a,warm=1,tail=1,size=62):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+76;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.55,.60,.70)));c.fill()
    c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*46,y+h*.42);c.line_to(x+tail*20-tail*36,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
def steam(c,x,y,h,t,a,n=3,w=20):
    c.set_line_cap(1)
    for i in range(n):
        X=x+(i-(n-1)/2)*w*1.5
        for k in range(16):
            z=k/16;q=(z+t*.35+i*.3)%1;c.set_source_rgba(1,.92,.80,a*.30*math.sin(q*math.pi));c.arc(X+math.sin(q*6+t*1.3+i)*w*.55*q,y-q*h,5+7*q,0,7);c.fill()
def lampshade(c,x,y,w,a=1,top=0):
    c.set_source_rgb(.02,.02,.028);c.set_line_width(5);c.move_to(x,top);c.line_to(x,y-60);c.stroke()
    cone(c,x,y,w*.7,x,1130,w*2.6,.34*a,(1,.80,.50));glow(c,x,y+4,w*2.4,(1,.83,.56),.85*a)
    c.set_source_rgb(.025,.024,.032);c.new_path();c.move_to(x-w*.35,y-60);c.line_to(x+w*.35,y-60);c.line_to(x+w,y);c.line_to(x-w,y);c.close_path();c.fill()
def cafe(c,u,t,p,at):   # a bright counter: the cup comes sliding over, the customer smiles about it
    bg(c,560,560,(.62,.38,.19),.80)
    # shelves with cups
    for y in(420,560):
        c.set_source_rgb(.10,.065,.045);c.rectangle(380,y,340,12);c.fill()
        for i in range(5): c.set_source_rgb(.30+.05*(i%2),.19,.11);wrect(c,398+i*64,y-46,42,46,8);c.fill()
    for x in(300,790): lampshade(c,x,330,78)
    head(c,850,455,300,-1);c.set_source_rgb(*INK);c.fill();rim(c,850,455,300,-1,1)
    n=.012*math.sin(t*2)+.05*ss(at(1)+1.9,at(1)+2.5,u)
    c.save();c.translate(230,900);c.rotate(n);c.translate(-230,-900);head(c,230,425,325,1);c.set_source_rgb(*INK);c.fill();rim(c,230,425,325,1,1);c.restore()
    b=930;q=C.LinearGradient(0,b,0,b+330);q.add_color_stop_rgb(0,.62,.39,.21);q.add_color_stop_rgb(.14,.30,.18,.10);q.add_color_stop_rgb(1,.03,.024,.028);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgba(1,.85,.60,.7);c.rectangle(0,b,W,4);c.fill()
    x=720-205*ss(.35,1.25,u);y=b+34;c.set_source_rgba(0,0,0,.35);c.save();c.translate(x,y+4);c.scale(1,.16);c.arc(0,0,100,0,7);c.restore();c.fill()
    glow(c,x,y-60,190,(1,.86,.6),.45);c.set_source_rgb(.96,.88,.74);c.new_path();c.move_to(x-66,y-150);c.line_to(x+66,y-150);c.line_to(x+50,y);c.line_to(x-50,y);c.close_path();c.fill();c.set_source_rgb(.60,.36,.18);c.new_path();c.move_to(x-62,y-112);c.line_to(x+62,y-112);c.line_to(x+54,y-40);c.line_to(x-54,y-40);c.close_path();c.fill()
    c.set_source_rgb(.99,.95,.86);wrect(c,x-74,y-170,148,26,10);c.fill();steam(c,x,y-180,190,t,.9)
    e=at(-1);bubble(c,385,300,'no worries',ss(e-1.35,e-1.0,u),1,-1,72)
SC['cafe']=cafe
def bump(c,u,t,p,at):   # evening pavement: somebody looking at a phone walks into you, and you are the one who says sorry
    bg(c,560,600,(.14,.19,.31),1);b=1080
    r=random.Random(4)
    for i in range(6):
        x=-40+i*200;h=430+r.random()*330;c.set_source_rgb(.032,.040,.062);c.rectangle(x,b-h,180,h);c.fill()
        for k in range(5):
            if r.random()<.6: X=x+26+(k%2)*78;Y=b-h+50+k*74;c.set_source_rgba(1,.76,.42,.5);c.rectangle(X,Y,46,44);c.fill()
    c.set_source_rgb(.016,.018,.028);c.rectangle(530,330,14,b-330);c.fill();cone(c,537,350,40,537,b+20,340,.42,(1,.80,.50));glow(c,537,352,260,(1,.84,.58),.95)
    floor(c,b,.6);pool(c,540,b+20,430,.6);hit=.75;k=ss(hit,hit+.16,u);j=math.exp(-max(0,u-hit)*3.2)*k
    bx=1130-560*min(u,hit)/hit if u<hit else 640+30*j if u<hit+.55 else 640-(u-hit-.55)*235
    ax=420-46*k+18*(1-j)*k
    person(c,bx+30,b+30,560,-1,math.sin(u*8) if (u<hit or u>hit+.55) else 0,-.8)
    glow(c,bx-52,b-355,105,(.55,.75,1),.9);c.set_source_rgb(.80,.90,1);wrect(c,bx-68,b-385,26,46,5);c.fill()
    c.save();c.translate(ax,b+30);c.rotate(-.16*j);person(c,0,0,560,1,0,.8);c.restore()
    for i in range(6):   # papers leave your hands
        v=u-hit
        if v>0:
            f=min(v,1.05+.12*i);X=ax+70+(i-2.0)*(52+17*((i*7)%4))*f*1.1;Y=b-290-(300+75*((i*5)%4))*f+(380+40*((i*3)%4))*f*f;Y=min(Y,b+66+12*(i%3));c.save();c.translate(X,Y);c.rotate(i+(f*3.2 if Y<b+60 else 3.3));c.set_source_rgb(.93,.85,.70);c.rectangle(-28,-36,56,72);c.fill();c.set_source_rgba(.2,.14,.09,.5)
            for q in range(4): c.rectangle(-18,-24+q*14,36,4);c.fill()
            c.restore()
    bubble(c,330,455,'sorry!',ss(at(-1)-.55,at(-1)-.2,u),1,1,76)
SC['bump']=bump
def room_(c,dim):
    bg(c,640,560,(.52,.32,.17),.72*dim+.10);c.set_source_rgba(.03,.028,.036,.6);c.rectangle(0,1070,W,H);c.fill()
def pan(c,x,y,t,a):
    steam(c,x,y-60,230,t,a,4,24);c.set_source_rgb(.018,.018,.026);wrect(c,x-92,y-62,184,74,16);c.fill();c.set_line_width(16);c.set_line_cap(1);c.move_to(x+88,y-42);c.line_to(x+170,y-52);c.stroke();c.set_source_rgba(1,.72,.38,.6);c.rectangle(x-84,y-62,168,4);c.fill()
def smoke(c,x0,y0,x1,y1,v,a):   # a sigh: grey breath crossing the room
    r=random.Random(2)
    for i in range(34):
        z=min(1,max(0,v*1.5-i*.016));
        if z<=0: continue
        X=x0+(x1-x0)*z*(.55+.45*r.random())+math.sin(v*4+i)*14;Y=y0+(y1-y0)*z+(r.random()-.5)*150*z;glow(c,X,Y,46+74*z,(.60,.62,.68),.12*a)
def dinner(c,u,t,p,at):   # you in the doorway still in your coat; the one at the stove turns round and asks. line 1: the sigh crosses the kitchen
    v=max(0,u-at(1)+.1);d=1-.55*ss(.3,1.5,v);room_(c,d);b=1080
    c.set_source_rgb(.05,.065,.11);c.rectangle(70,330,330,b-330);c.fill();glow(c,235,600,300,(.25,.36,.58),.5);c.set_source_rgb(.13,.085,.06);c.set_line_width(22);c.rectangle(70,330,330,b-330);c.stroke()
    c.set_source_rgb(.075,.05,.04);c.rectangle(560,430,W-560,150);c.fill();c.set_source_rgba(1,.75,.42,.35*d);c.rectangle(560,580,W-560,4);c.fill()
    lampshade(c,690,400,86,d);floor(c,b,.8*d);pool(c,690,b+20,420,.6*d)
    person(c,240,b+34,640,1,0,.8*d)
    c.set_source_rgb(.10,.068,.052);c.rectangle(815,b-245,W,270);c.fill();c.set_source_rgba(1,.80,.50,.7*d);c.rectangle(815,b-248,W,5);c.fill()
    person(c,700,b+34,590,-1,0,-1*d);c.set_source_rgb(.62*d+.1,.40*d+.08,.22*d+.06);c.new_path();c.move_to(664,b-340);c.line_to(724,b-340);c.line_to(746,b-150);c.line_to(650,b-150);c.close_path();c.fill()
    pan(c,925,b-255,t,.9*d);bubble(c,885,470,p.get('ask','dinner?'),ss(at(0)+2.4,at(0)+2.8,u)*(1-ss(.3,1.1,v)),1,-1,76)
    if v>0: smoke(c,315,560,650,560,v,ss(0,.5,v))
SC['dinner']=dinner
def coat(c,u,t,p,at):   # the coat goes on its hook, and all the polite words of the day drop out of it
    bg(c,540,560,(.46,.29,.16),.85);sw=.10*math.exp(-u*.9)*math.sin(u*4.2);b=1090
    c.set_source_rgb(.14,.09,.06);c.rectangle(150,318,780,46);c.fill();c.set_source_rgba(1,.78,.45,.5);c.rectangle(150,318,780,4);c.fill()
    for x in(260,540,820): c.set_source_rgb(.70,.48,.25);c.set_line_width(13);c.set_line_cap(1);c.move_to(x,341);c.line_to(x,378);c.curve_to(x,402,x+32,402,x+34,376);c.stroke()
    floor(c,b,.8);pool(c,540,b+30,420,.5)
    c.save();c.translate(545,384);c.rotate(sw);q=C.LinearGradient(-170,0,190,0);q.add_color_stop_rgb(0,.055,.055,.075);q.add_color_stop_rgb(.62,.13,.10,.095);q.add_color_stop_rgb(1,.36,.23,.13);c.set_source(q)
    c.new_path();c.move_to(-34,14);c.curve_to(-90,34,-150,60,-160,120);c.curve_to(-196,260,-206,360,-200,470);c.line_to(-134,474);c.line_to(-128,250);c.curve_to(-134,400,-140,500,-146,590);c.line_to(150,590);c.curve_to(142,500,136,400,130,250);c.line_to(138,474);c.line_to(204,470);c.curve_to(208,360,198,260,162,120);c.curve_to(150,60,92,34,34,14);c.curve_to(14,40,-14,40,-34,14);c.close_path();c.fill()
    c.set_source_rgba(0,0,0,.45);c.set_line_width(6);c.move_to(0,60);c.line_to(4,588);c.stroke();c.new_path();c.move_to(-36,16);c.line_to(-70,120);c.line_to(-2,190);c.line_to(70,120);c.line_to(36,16);c.stroke()
    for i in range(3): c.set_source_rgb(.72,.50,.27);c.arc(-20,250+i*95,10,0,7);c.fill()
    for s_ in(-1,1): c.set_source_rgba(0,0,0,.4);c.move_to(s_*40,430);c.line_to(s_*108,418);c.stroke()
    c.restore()
    W_=('no worries','of course!','all good','sorry!','happy to');X_=(290,790,545,235,850);
    for i,s in enumerate(W_):
        v=u-.35-i*.62
        if v<=0: continue
        y0=690+30*(i%2);yl=(985,975,1015,1062,1055)[i];y=min(yl,y0+60*v+230*v*v);k=1 if y>=yl else 0;x=545+(X_[i]-545)*min(1,(y-y0)/(yl-y0));a=ss(0,.25,v)
        c.save();c.translate(x,y);c.rotate((-.12,.10,-.04,.09,-.08)[i]+(0 if k else .25*math.sin(v*5)));c.select_font_face('Wise Ital');c.set_font_size(54);w=c.text_extents(s)[4]+50;c.set_source_rgba(.90,.76,.54,a);wrect(c,-w/2,-42,w,78,8);c.fill();txt(c,s,0,14,54,(.12,.08,.05),a,'Wise Ital');c.restore()
SC['coat']=coat
def heard(c,u,t,p,at):   # close: the one at home, two warm plates; the breath reaches them and their light goes down
    k=ss(.5,2.6,u);d=1-.62*k;bg(c,600,560,(.55,.33,.17),.75*d+.08);glow(c,420,560,700,AM,.40*d)
    x,y,s=700,300,560;head(c,x,y,s,-1);c.set_source_rgb(*INK);c.fill();c.save();head(c,x,y,s,-1);c.clip();glow(c,x+20,y+s*1.18,330,AM,.95*(1-.85*k)+.05*math.sin(t*3));c.restore();rim(c,x,y,s,-1,1.15*d)
    b=1030;q=C.LinearGradient(0,b,0,b+300);q.add_color_stop_rgb(0,.42*d+.06,.26*d+.05,.14*d+.05);q.add_color_stop_rgb(1,.02,.018,.024);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    for i,X in enumerate((300,770)):
        c.set_source_rgba(0,0,0,.35);c.save();c.translate(X,b+76);c.scale(1,.2);c.arc(0,0,180,0,7);c.restore();c.fill();c.set_source_rgb(.90*d+.08,.80*d+.09,.62*d+.1);c.save();c.translate(X,b+58);c.scale(1,.22);c.arc(0,0,165,0,7);c.restore();c.fill();c.set_source_rgb(.55*d+.05,.30*d+.04,.13*d+.04);c.save();c.translate(X,b+50);c.scale(1,.24);c.arc(0,0,105,0,7);c.restore();c.fill();steam(c,X,b+30,190,t,1*(1-k if i==0 else d),3,24)
    smoke(c,-60,520,420,600,.2+u*.42,1)
SC['heard']=heard
def step(c,u,t,p,at):   # your own front door at night. you stand and breathe; on line 1 you go in
    o=ss(at(1)-.15,at(1)+.9,u);bg(c,540,640,(.12,.16,.27),1);b=1080
    c.set_source_rgb(.050,.052,.072);c.rectangle(110,190,860,b-190);c.fill();c.set_source_rgba(0,0,0,.28);c.set_line_width(4)
    for j in range(15):
        y=200+j*60;c.move_to(110,y);c.line_to(970,y);c.stroke()
        for i in range(8): X=110+i*124+(62 if j%2 else 0);c.move_to(X,y);c.line_to(X,min(b,y+60));c.stroke()
    glow(c,540,700,640,AM,.42+.28*o);floor(c,b,.7);c.set_source_rgb(.12,.095,.085);c.rectangle(300,b,480,30);c.fill()
    c.set_source_rgb(.18,.115,.075);c.rectangle(372,320,336,b-320);c.fill()
    c.set_source_rgb(.99,.80,.50);c.rectangle(394,342,292,b-342);c.fill()   # the light inside
    c.save();c.rectangle(394,342,292,b-342);c.clip();glow(c,540,640,330,(1,.95,.8),.8);c.restore()
    w=292*(1-.86*o);c.set_source_rgb(.115,.070,.052);c.rectangle(394,342,w,b-342);c.fill();c.save();c.translate(394,0);c.scale(w/292,1);q=C.LinearGradient(0,390,0,690);q.add_color_stop_rgb(0,1,.83,.54);q.add_color_stop_rgb(1,.86,.55,.27);c.set_source(q)
    for X in(42,156): c.rectangle(X,392,94,280);c.fill()
    c.set_source_rgb(.08,.05,.04)
    for X in(42,156): c.rectangle(X,740,94,250);c.fill()
    c.set_source_rgb(.85,.60,.30);c.arc(266,716,12,0,7);c.fill();c.restore()
    q=C.LinearGradient(0,b,0,1500);q.add_color_stop_rgba(0,1,.78,.46,.60*o);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(394,b);c.line_to(686,b);c.line_to(860,1500);c.line_to(220,1500);c.close_path();c.fill()
    v=max(0,u-at(1)-.75);s=ss(0,1.6,v);person(c,330+205*s,b+44-22*s,640-90*s,1,math.sin(v*6)*.7*(1 if 0<s<1 else 0),.95)
    z=(u*.42)%1   # breath
    if u<at(1):
        for i in range(9): glow(c,412+z*(70+i*13),b-505-z*30+math.sin(i*2)*20*z,16+48*z,(.75,.82,.95),.22*math.sin(z*math.pi))
SC['step']=step
