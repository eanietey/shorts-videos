SH=(.115,.062,.040)
def wall(c,x,y,r,a=1):   # a warm lit wall
    c.set_source_rgb(.030,.028,.040);c.paint();glow(c,x,y,r,(.95,.62,.30),.80*a);glow(c,x,y,r*.5,(1,.80,.50),.35*a)
def shape(c,x,b,h,f,col,arm=0,ang=0,lean=0):   # a coat figure as a flat shadow, arm 0..1 lifted to point
    k=h/100;c.save();c.translate(x,b);c.rotate(lean);c.scale(k,k);c.set_source_rgb(*col)
    c.new_path();c.move_to(-9,-78);c.curve_to(-16,-74,-16,-58,-15,-20);c.line_to(-14,0);c.line_to(14,0);c.line_to(15,-20);c.curve_to(16,-58,14,-74,8,-78);c.curve_to(4,-81,-5,-81,-9,-78);c.close_path();c.fill()
    c.rectangle(-3.4,-86,7,10);c.fill();c.save();c.translate(f*1.5,-89);c.scale(6.6,8);c.arc(0,0,1,0,7);c.restore();c.fill()
    c.new_path();c.move_to(f*7,-92);c.line_to(f*10,-87.5);c.line_to(f*6,-86);c.close_path();c.fill()
    if arm>0:
        c.set_line_cap(1);c.set_line_join(1);a=1.35-(1.35+.12)*arm+ang;ex,ey=f*(9+11*math.cos(a)),-73+11*math.sin(a);hx,hy=ex+f*14*math.cos(a-.25*arm),ey+14*math.sin(a-.25*arm)
        c.set_line_width(5.6);c.move_to(f*8,-73);c.line_to(ex,ey);c.line_to(hx,hy);c.stroke();c.set_line_width(2);c.move_to(hx,hy);c.line_to(hx+f*7*math.cos(a-.25),hy+7*math.sin(a-.25));c.stroke()
    c.restore()
def shade(c,u,t,p,at):   # one small person, one enormous shadow: it lifts its arm and points back. 
    wall(c,470,560,980);b=1090;v=ss(.35,1.0,u);w=math.sin(max(0,u-at(1))*9)*.07*ss(at(1)-.1,at(1)+.1,u)*(1-ss(at(1)+1.2,at(1)+1.6,u))
    shape(c,350,b+10,900+26*math.sin(t*.9),1,SH,v,w,.02)
    floor(c,b,.8);pool(c,760,b+40,380,.45);person(c,800,b+44,390,-1,0,-.95)
SC['shade']=shade
def cup(c,x,y,s,col,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.new_path();c.move_to(-s,-1.9*s);c.line_to(s,-1.9*s);c.line_to(.78*s,0);c.line_to(-.78*s,0);c.close_path();c.set_source_rgb(*col);c.fill()
    c.set_line_width(s*.2);c.new_path();c.arc(-1.0*s,-1.0*s,.42*s,1.4,4.9);c.stroke();c.save();c.translate(0,-1.9*s);c.scale(1,.16);c.arc(0,0,s,0,7);c.restore();c.set_source_rgb(col[0]*.55,col[1]*.5,col[2]*.45);c.fill();c.restore()
def table(c,b):
    q=C.LinearGradient(0,b,0,b+420);q.add_color_stop_rgb(0,.44,.27,.145);q.add_color_stop_rgb(.35,.20,.125,.08);q.add_color_stop_rgb(1,.022,.02,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    c.set_source_rgba(1,.80,.50,.5);c.rectangle(0,b,W,3);c.fill()
def lamp(c,x,y,a):
    c.set_source_rgb(.03,.032,.045);c.set_line_width(5);c.move_to(x,0);c.line_to(x,y-56);c.stroke();cone(c,x,y,60,x,1000,420,.40*a);glow(c,x,y+4,210,(1,.83,.56),.9*a)
    c.new_path();c.move_to(x-38,y-58);c.line_to(x+38,y-58);c.line_to(x+84,y+2);c.line_to(x-84,y+2);c.close_path();c.set_source_rgb(.05,.043,.05);c.fill()
def puddle(c,x,y,r,a=1,hole=None):
    c.save();c.translate(x,y);c.scale(1,.24);c.new_path()
    for i in range(61):
        q=i/60*2*math.pi;d=r*(1+.13*math.sin(3*q+1)+.08*math.sin(5*q)+.05*math.sin(2*q+2));(c.move_to if i==0 else c.line_to)(math.cos(q)*d,math.sin(q)*d)
    c.close_path();c.restore();c.set_source_rgba(.97,.93,.86,a);c.fill()
def spill(c,u,t,p,at):   # a cup goes over; the milk runs to the edge of the table; then the words hang in the air
    bg(c,540,560,(.11,.13,.20),.95);lamp(c,540,250,.95);b=800;table(c,b)
    v=ss(.25,.62,u);k=ss(.55,3.6,u);x=350
    if k>0:
        puddle(c,x+215+70*k,b+110,70+215*k)
    c.save();c.translate(x+60*v,b+100);c.scale(1,.2);c.arc(0,0,86,0,7);c.restore();c.set_source_rgba(0,0,0,.35);c.fill()
    hop=26*math.sin(math.pi*v)+5*math.sin(u*9)*math.exp(-max(0,u-.6)*2)*(v==1)
    cup(c,x+70*v,b+104-hop-38*v,74,(.86,.58,.30),1.62*v)
    a=ss(at(1)-.15,at(1)+.5,u);txt(c,'Look what you did.',540,560-6*max(0,u-at(1)),96,(1,.86,.62),a,'Wise Ital')
SC['spill']=spill
def child(c,u,t,p,at):   # a small child at a big table, and the shadow of somebody grown behind. line 1: the shadow leans in
    wall(c,500,520,1000,.95);v=ss(at(1)-.2,at(1)+1.2,u);b=960
    shape(c,770-20*v,1240,1010+50*v+8*math.sin(t*1.1),-1,SH,.95*ss(.2,1.4,u),.10+.03*math.sin(t*2.2),-.03-.05*v)
    # child: big head, small shoulders behind the table
    x=330;y=800+8*v+2*math.sin(t*1.4)
    c.set_source_rgb(*INK);c.new_path();c.move_to(x-118,b+10);c.curve_to(x-112,y+92,x-70,y+78,x,y+74);c.curve_to(x+70,y+78,x+112,y+92,x+118,b+10);c.close_path();c.fill()
    c.save();c.translate(x,y);c.scale(66,72);c.arc(0,0,1,0,7);c.restore();c.fill();c.new_path();c.move_to(x+58,y-26);c.line_to(x+82,y+10);c.line_to(x+56,y+26);c.close_path();c.fill()
    for e in(-34,-8,16): c.set_line_width(12);c.set_line_cap(1);c.move_to(x+e,y-62);c.line_to(x+e+14,y-92);c.stroke()
    c.set_source_rgba(1,.80,.48,.8);c.set_line_width(5);c.save();c.translate(x,y);c.scale(66,72);c.arc(0,0,1,3.5,5.2);c.restore();c.stroke()
    table(c,b);cup(c,560,b+52,44,(.86,.58,.30),1.62);puddle(c,690,b+70,120)
SC['child']=child
def passed(c,u,t,p,at):   # the same words go down a line of people, bigger to smaller
    bg(c,540,560,(.10,.13,.21),.95);b=1080;floor(c,b,.4)
    X=((215,800),(560,610),(850,400));n=3
    for i,(x,h) in enumerate(X):
        a=ss(.1+i*1.25,.9+i*1.25,u);glow(c,x,b-h*.75,300,AM,.45*a);cone(c,x,-20,20,x,b+20,130+h*.06,.34*a,(1,.80,.50));pool(c,x,b+30,200,.7*a);person(c,x,b+30,h,1,0,-(.25+.7*a))
    for i,(x0,y0,x1,y1) in enumerate(((330,400,470,545),(655,590,775,745))):
        a=ss(.9+i*1.25,1.5+i*1.25,u);z=ss(.9+i*1.25,2.3+i*1.25,u);txt(c,'Look what',x0+(x1-x0)*z*.35+40,y0-60+30*z,(54,46)[i],(1,.86,.62),.95*a,'Wise Ital');txt(c,'you did.',x0+(x1-x0)*z*.35+40,y0-4+30*z,(54,46)[i],(1,.86,.62),.95*a,'Wise Ital')
SC['passed']=passed
def shift(c,u,t,p,at):   # alone at the table: the shadow on the wall is somebody else's, then it is your own
    wall(c,560,520,1000,.95);v=ss(at(p['own'])-.2,at(p['own'])+1.3,u);b=1000
    g=1-ss(.6,2.3,u)
    if g>0: c.push_group();shape(c,760,1250,1010,-1,SH,.95,.10,-.05);c.pop_group_to_source();c.paint_with_alpha(g)
    if v>0: c.push_group();head(c,770,330-10*v,520,-1);c.set_source_rgb(*SH);c.fill();c.pop_group_to_source();c.paint_with_alpha(v)
    x,y=285,560+3*math.sin(t*1.3);head(c,x,y,290,1);c.set_source_rgb(*INK);c.fill();rim(c,x,y,290,1,1);table(c,b);cup(c,600,b+70,50,(.86,.58,.30))
SC['shift']=shift
def wipe(c,u,t,p,at):   # a hand and a cloth; the milk goes, the cup stands again
    bg(c,540,560,(.11,.13,.20),.95);lamp(c,540,250,1.05);b=800;table(c,b);T_=at(-1);k=ss(.5,T_+.4,u);
    cx=360+520*k+70*math.sin(u*4.2)*(1-k);r=300*(1-k)
    if r>6: puddle(c,620+120*k,b+115,r,1)
    cup(c,250,b+92,74,(.86,.58,.30));glow(c,250,b,220,AM,.25+.3*k)
    cy=b+112
    c.save();c.translate(cx,cy);c.scale(1,.36);wrect(c,-120,-80,240,160,40);c.restore();c.set_source_rgb(.60,.42,.26);c.fill()
    c.set_source_rgb(*INK);c.set_line_cap(1);c.set_line_join(1);c.set_line_width(72);c.move_to(1140,b-150);c.line_to(cx+170,cy-70);c.line_to(cx+20,cy-24);c.stroke();c.set_line_width(4);c.set_source_rgba(*AM,.7);c.move_to(1140,b-186);c.line_to(cx+160,cy-107);c.line_to(cx+20,cy-60);c.stroke()
    a=ss(T_-1.5,T_-.7,u);txt(c,'It’s only milk.',540,560,104,(1,.88,.66),a,'Wise Ital')
SC['wipe']=wipe
