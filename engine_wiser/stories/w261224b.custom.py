def mug(c,u,t,p,at):   # a mug with a famous line on it; the famous name under it burns away
    c.set_source_rgb(.030,.026,.032);c.paint();b=1010;glow(c,540,560,1000,AM,.75);glow(c,560,620,520,(1,.80,.50),.55)
    q=C.LinearGradient(0,b,0,1250);q.add_color_stop_rgb(0,.23,.14,.08);q.add_color_stop_rgb(1,.03,.024,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill();pool(c,540,b+46,470,.6)
    k=1+.02*ss(0,3,u);c.save();c.translate(520,b);c.scale(k,k)
    c.set_source_rgba(0,0,0,.5);c.save();c.scale(1,.12);c.arc(20,60,330,0,7);c.restore();c.fill()
    c.new_path();c.arc(272,-270,112,-1.35,1.45);c.set_line_width(48);g=C.LinearGradient(260,0,400,0);g.add_color_stop_rgb(0,.60,.44,.29);g.add_color_stop_rgb(1,.95,.78,.54);c.set_source(g);c.stroke()
    c.new_path();c.move_to(-270,-500);c.line_to(-246,-34);c.curve_to(-240,6,-190,14,0,14);c.curve_to(190,14,240,6,246,-34);c.line_to(270,-500);c.close_path();g=C.LinearGradient(-270,0,270,0);g.add_color_stop_rgb(0,.34,.23,.16);g.add_color_stop_rgb(.55,.90,.74,.52);g.add_color_stop_rgb(.8,1,.88,.68);g.add_color_stop_rgb(1,.74,.55,.36);c.set_source(g);c.fill()
    c.save();c.translate(0,-500);c.scale(1,.15);c.new_path();c.arc(0,0,270,0,7);c.restore();c.set_source_rgb(.99,.86,.64);c.fill();c.save();c.translate(0,-496);c.scale(1,.14);c.new_path();c.arc(0,0,244,0,7);c.restore();c.set_source_rgb(.09,.05,.035);c.fill()
    I=(.15,.08,.055)
    for s,y in(("Be the change",-352),("you wish to see",-282),("in the world.",-212)): txt(c,s,0,y,64,I,1,'Wise Ital')
    f=ss(.75,1.55,u);nm="GANDHI";c.select_font_face('Wise Cor');c.set_font_size(50);w=c.text_extents(nm)[4]+40
    if f<1: c.save();c.rectangle(-w/2+w*f,-160,w,90);c.clip();txt(c,nm,0,-98,50,I,1,'Wise Cor','c',6);c.restore();c.new_path()
    if 0<f<1: x=-w/2+w*f;glow(c,x,-116,120,(1,.55,.20),1);glow(c,x,-116,40,(1,.92,.7),1)
    for i in range(16):   # ash rising from the name
        s0=.78+i*.05;v=(u-s0)/2.1
        if 0<v<1: glow(c,-w/2+w*((i+.5)/16)+26*math.sin(i*2+v*5),-118-230*v,9-5*v,(1,.62,.28),.9*(1-v))
    if f>=1: txt(c,"—  ?",0,-98,54,I,ss(at(1)-.1,at(1)+.4,u)*.75,'Wise Ital')
    for j in(-70,10,84):
        c.new_path()
        for i in range(26): v=i/25;(c.line_to if i else c.move_to)(j+24*math.sin(v*5+t*1.3+j)*v,-512-v*190)
        c.set_source_rgba(1,.88,.68,.13);c.set_line_width(12);c.set_line_cap(1);c.stroke()
    c.restore()
SC['mug']=mug
def paper(c,u,t,p,at):   # an old newspaper under a lamp; one small line of it lights up
    c.set_source_rgb(.030,.026,.030);c.paint();glow(c,540,600,1000,(.62,.38,.18),.7);c.save();c.translate(540,632);c.rotate(.035);z=1+.03*u/6;c.scale(z,z)
    c.set_source_rgba(0,0,0,.45);c.rectangle(-372,-470,770,930);c.fill();q=C.RadialGradient(-30,-40,60,0,-20,690);q.add_color_stop_rgb(0,.95,.80,.56);q.add_color_stop_rgb(.5,.72,.53,.33);q.add_color_stop_rgb(1,.28,.18,.11);c.rectangle(-390,-490,770,930);c.set_source(q);c.fill();I=(.13,.075,.05)
    txt(c,"INDIAN OPINION",0,-392,70,I,.95,'Wise Cor');c.set_source_rgba(*I,.8)
    for y in(-368,-316): c.rectangle(-350,y,690,4);c.fill()
    txt(c,"9 August 1913",0,-331,30,I,.85,'Wise Cor')
    g=ss(at(1)+.6,at(1)+1.5,u);rg=__import__('random').Random(4)
    for k in range(3):
        x=-350+k*238
        for i in range(27):
            y=-280+i*26
            if k==1 and 11<=i<=13: continue
            c.set_source_rgba(*I,.42-.14*g);c.rectangle(x,y,(205 if rg.random()>.18 else 120),7);c.fill()
    glow(c,-10,28,190,(1,.82,.45),.95*g);c.set_source_rgba(1,.90,.62,.55*g);c.rectangle(-122,-2,226,74);c.fill()
    for i in range(3): c.set_source_rgba(*I,.45+.5*g);c.rectangle(-112,6+i*24,(205,205,130)[i],8);c.fill()
    c.restore()
SC['paper']=paper
def across(c,u,t,p,at):   # two windows on two sides of a street, somebody waiting in each. p: on=line (one lamp comes on, then the other answers)
    q=C.LinearGradient(0,0,0,H);q.add_color_stop_rgb(0,.055,.080,.145);q.add_color_stop_rgb(.6,.085,.115,.185);q.add_color_stop_rgb(1,.02,.022,.032);c.set_source(q);c.paint();glow(c,540,520,620,(.28,.40,.62),.8)
    a1=ss(at(p['on'])+.10,at(p['on'])+.55,u) if 'on' in p else 0;a2=ss(at(p['on'])+1.0,at(p['on'])+1.6,u) if 'on' in p else 0
    for i in range(26): x=(i*167)%1080;y=(i*113)%560;glow(c,x,y,5,(.8,.88,1),.35+.2*math.sin(t+i))
    for side,a,f in((-1,a1,1),(1,a2,-1)):
        X=0 if side<0 else 600;c.set_source_rgb(.016,.020,.034);c.rectangle(X,150,480,1090);c.fill()
        c.set_source_rgb(.030,.036,.054)
        for r in range(9):
            for k in range(5): c.rectangle(X+8+k*96+(r%2)*40,170+r*118,80,3);c.fill()
        wx=X+90;wy=400;w,h=300,520;c.set_source_rgb(.050,.058,.082);c.rectangle(wx-18,wy-18,w+36,h+36);c.fill()
        c.save();c.rectangle(wx,wy,w,h);c.clip();c.set_source_rgb(.10+.46*a,.145+.20*a,.23-.08*a);c.paint();glow(c,wx+w*.5,wy+120,430,(1,.76,.42),1.0*a);glow(c,wx+w*.5,wy+300,330,(.42,.56,.85),.75*(1-a))
        person(c,wx+w*(.44 if side<0 else .56),wy+h+250,690,f,0,0);c.restore();c.new_path()
        c.set_source_rgb(.050,.058,.082);c.rectangle(wx+w/2-5,wy,10,h);c.rectangle(wx,wy+h*.40,w,10);c.fill();c.rectangle(wx-34,wy+h+14,w+68,22);c.fill()
        if a>0: glow(c,wx+w/2,wy+h*.45,560,AM,.34*a);cone(c,wx+w/2,wy+h,150,540,1240,250,.16*a)
    rain(c,t,0,0,1080,1240,.30)
    c.set_source_rgb(.020,.022,.032);c.rectangle(0,1196,W,H-1196);c.fill();pool(c,540,1210,430,.55*max(a1*.5,a2))
SC['across']=across
