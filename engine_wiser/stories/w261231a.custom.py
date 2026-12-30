BL=(.45,.62,1)
def bubble(c,x,y,s,a,warm=1,tail=1,size=54):
    if a<=0: return
    c.select_font_face('Wise Ital');c.set_font_size(size);w=c.text_extents(s)[4]+70;h=size*1.75
    c.push_group();wrect(c,x-w/2,y-h/2,w,h,h*.48);c.set_source_rgb(*((.97,.86,.66) if warm else (.56,.62,.74)));c.fill();c.new_path();c.move_to(x+tail*10,y+h*.42);c.line_to(x+tail*50,y+h*.42);c.line_to(x+tail*64,y+h*.86);c.close_path();c.fill()
    txt(c,s,x,y+size*.28,size,(.10,.07,.05),1,'Wise Ital');c.pop_group_to_source();c.paint_with_alpha(a)
MD=[31,28,31,30,31,30,31,31,30,31,30,31];MN='JFMAMJJASOND'
KEEP={(0,0),(1,13),(4,22),(6,17),(7,8),(9,30),(11,24)}
def year(c,u,t,p,at):   # the whole of 2026 as 365 small windows. they go dark until only the few you remember are left
    bg(c,540,640,(.12,.15,.24),.9);k0=1-ss(.5,3.6,u);glow(c,540,640,900,AM,.10+.42*k0,.9);r=random.Random(4)
    for m,n in enumerate(MD):
        y=262+m*66;txt(c,MN[m],104,y+36,36,AM,.75,'Wise Serif')
        for d in range(n):
            x=142+d*27;w=.45+.0062*(m*31+d)*.9+r.random()*.7;a=1 if (m,d) in KEEP else 1-ss(w,w+.4,u)
            if (m,d) in KEEP: glow(c,x+9,y+22,62,AM,.75*(1-k0)+.1)
            tw=.86+.14*math.sin(t*2+m*3+d*1.7);c.set_source_rgb(.050+.90*a*tw,.062+.62*a*tw,.10+.28*a*tw);c.rectangle(x,y,18,44);c.fill()
            if a>.05: c.set_source_rgba(1,.93,.74,.5*a*tw);c.rectangle(x+4,y+8,10,22);c.fill()
SC['year']=year
V1=[.50,.78,.34,.62,.90,.42,.66];V2=[.72,.66,.74,.36,.50,.80,.90]
def curve(c,V,g,X,Y):
    pts=cat([(X(i),Y(v)) for i,v in enumerate(V)],16);n=max(2,int(len(pts)*g));c.new_path()
    for i,q in enumerate(pts[:n]): (c.line_to if i else c.move_to)(*q)
    return pts[n-1]
def lines(c,u,t,p,at):   # a sheet of paper: what they texted, day by day, and then what they drew from memory
    bg(c,540,640,(.16,.13,.14),.8);glow(c,540,600,820,AM,.42);c.save();c.translate(540,650);c.rotate(-.018)
    c.set_source_rgba(0,0,0,.45);c.rectangle(-410,-395,850,830);c.fill();q=C.LinearGradient(-430,-420,430,420);q.add_color_stop_rgb(0,.93,.82,.63);q.add_color_stop_rgb(1,.68,.53,.36);c.set_source(q);c.rectangle(-430,-415,850,830);c.fill()
    X=lambda i:-335+i*110;Y=lambda v:240-v*400;c.set_line_cap(1);c.set_line_join(1)
    c.set_source_rgba(.25,.15,.09,.20);c.set_line_width(2)
    for i in range(7): c.move_to(X(i),-190);c.line_to(X(i),262)
    c.stroke();c.set_source_rgba(.25,.15,.09,.75);c.set_line_width(4);c.move_to(-372,262);c.line_to(372,262);c.stroke()
    for i in range(7): txt(c,str(i+1),X(i),316,42,(.22,.13,.08),.9,'Wise Serif')
    txt(c,'day',0,356,38,(.22,.13,.08),.8,'Wise Ital');txt(c,'drawn as an example',0,390,28,(.22,.13,.08),.7,'Wise Ital')
    g=ss(0,1,(u+.6)/4.6);e=at(1);h=ss(0,1,(u-e-.6)/2.6);DK=(.70,.27,.06);MB=(.12,.20,.42)
    c.set_source_rgba(*DK,1-.35*h);c.set_line_width(12);curve(c,V1,g,X,Y);c.stroke()
    for i,v in enumerate(V1):
        a=ss(i/6-.04,i/6+.02,g)
        if a>0: c.set_source_rgba(*DK,a);c.arc(X(i),Y(v),17*a,0,7);c.fill()
    txt(c,'what they texted',-350,-325,52,DK,ss(.3,.9,u),'Wise Ital','l')
    if h>0:
        c.set_source_rgba(*MB,.95);c.set_line_width(10);c.set_dash([26,20]);x,y=curve(c,V2,h,X,Y);c.stroke();c.set_dash([])
        if h<1: c.save();c.translate(x,y);c.rotate(-.75);c.set_source_rgb(.10,.07,.06);c.new_path();c.move_to(0,0);c.line_to(34,-13);c.line_to(34,13);c.close_path();c.fill();c.set_source_rgb(.55,.30,.12);c.rectangle(34,-13,210,26);c.fill();c.restore()
    txt(c,'what they remembered',-350,-262,52,MB,ss(e+.4,e+1.0,u),'Wise Ital','l');c.restore()
SC['lines']=lines
def back(c,x,y,s,tilt,hair,warm,f,sh):   # someone on a bench seen from behind, shoulders shaking
    c.save();c.translate(x,y+sh)
    c.new_path();c.move_to(-s*1.0,s*2.7);c.curve_to(-s*1.12,s*1.1,-s*.95,s*.62,-s*.30,s*.50);c.line_to(s*.30,s*.50);c.curve_to(s*.95,s*.62,s*1.12,s*1.1,s*1.0,s*2.7);c.close_path();c.set_source_rgb(.024,.022,.032);c.fill_preserve();c.save();c.clip();glow(c,f*s*.9,s*1.0,s*1.3,AM,.75*warm);c.restore()
    c.new_path();c.translate(0,s*.45);c.rotate(tilt);c.set_source_rgb(.024,.022,.032);c.rectangle(-s*.17,-s*.35,s*.34,s*.5);c.fill()
    def hd(): c.save();c.translate(0,-s*.62);c.scale(s*.42,s*.52);c.new_path();c.arc(0,0,1,0,7);c.restore()
    hd();c.fill_preserve();c.save();c.clip();glow(c,f*s*.45,-s*.6,s*.55,AM,.95*warm);c.restore()
    if hair: c.set_source_rgb(.018,.017,.026);c.new_path();c.arc(0,-s*1.17,s*.23,0,7);c.fill()
    c.restore()
def laugh(c,u,t,p,at):   # two people on a bench outside a lit cafe window, laughing until they lean on each other
    bg(c,540,560,(.14,.16,.25),.8);e=at(-1);dm=ss(e+.1,e+1.1,u);k=1-.62*dm;glow(c,540,560,900,AM,.45*k)
    q=C.LinearGradient(0,250,0,900);q.add_color_stop_rgb(0,.98*k,.75*k,.44*k);q.add_color_stop_rgb(1,.66*k,.36*k,.16*k);c.set_source(q);c.rectangle(150,250,780,640);c.fill()
    c.set_source_rgba(.24,.11,.05,.85)
    for x in(300,760): c.rectangle(x-4,250,8,95);c.fill();c.new_path();c.move_to(x-26,340);c.line_to(x+26,340);c.line_to(x+62,395);c.line_to(x-62,395);c.close_path();c.fill();glow(c,x,425,170,(1,.93,.72),.6*k);c.set_source_rgba(.24,.11,.05,.85)
    c.set_source_rgb(.026,.024,.034);c.set_line_width(22);c.rectangle(150,250,780,640);c.move_to(540,250);c.line_to(540,890);c.stroke()
    floor(c,1080,.5*k)
    A_=abs(math.sin(t*9.5))*(.65+.35*math.sin(t*1.7))*(1-.92*dm);l=ss(.3,1.8,u);lean=.20*l+.05*math.sin(t*3.1)*(1-dm)
    back(c,400+34*l,650,150,lean,1,k,1,-9*A_);back(c,690-34*l,640,158,-lean*.9,0,k,-1,-10*abs(math.sin(t*8.3+1))*(1-.92*dm))
    c.set_source_rgb(.055,.036,.03)
    for y in(872,934,996): c.rectangle(170,y,740,42)
    c.fill();c.rectangle(215,860,26,290);c.rectangle(839,860,26,290);c.fill()
    for i in range(6):
        ph=(t*.42+i/6)%1;a=math.sin(ph*math.pi)*(1-dm)*.95;txt(c,'ha',(300,800,365,735,270,840)[i]+18*math.sin(t+i),500-ph*200,(66,58,50,70,54,48)[i],(.24,.10,.04),a,'Wise Ital')
SC['laugh']=laugh
def ask(c,u,t,p,at):   # two people over one candle. the other one hands you back the days, one light at a time
    bg(c,540,640,(.13,.14,.22),.9);glow(c,540,800,820,AM,.55);b=1010
    for x,f in((205,1),(875,-1)): yy=560+4*math.sin(t*1.2+f);head(c,x,yy,300,f);c.set_source_rgb(*INK);c.fill();rim(c,x,yy,300,f,1)
    c.set_source_rgb(.045,.032,.034);c.rectangle(0,b,W,H-b);c.fill();c.set_source_rgba(1,.72,.42,.35);c.rectangle(120,b,840,3);c.fill();pool(c,540,b+30,440,.5);candle(c,540,b+10,150,56,t)
    bubble(c,330,395,'what did I forget?',ss(2.7,3.1,u),0,-1,52);bubble(c,740,290,'the Tuesday with the soup',ss(4.6,5.0,u),1,1,50)
    for i in range(9):
        z=(u-4.9-i*.13)/1.5;a=ss(0,.15,z)
        if a<=0: continue
        v=ss(0,1,z);x=790-(790-(255+i*18))*v;y=700-150*math.sin(math.pi*v)+(i%3)*30*v;glow(c,x,y,60,AM,.8*a);c.set_source_rgba(1,.88,.60,a);c.rectangle(x-7,y-16,14,32);c.fill()
SC['ask']=ask
