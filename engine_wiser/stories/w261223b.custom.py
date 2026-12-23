def street(c,u,t,p,at):   # a night street of dark houses; one door lights up and the figure turns to it. p: lit=line (door lights), steps=line (already lit, worn amber footprints lead to it)
    bg(c,540,620,(.12,.19,.33),1);b=1000;st='steps' in p
    r=random.Random(4)
    for i in range(46): c.set_source_rgba(.8,.86,1,.15+.35*r.random()*abs(math.sin(t*.7+i)));c.arc(r.random()*W,170+r.random()*260,1.7,0,7);c.fill()
    v=1 if st else ss(at(p.get('lit',1))-.95,at(p.get('lit',1))+.1,u)
    if v>0: glow(c,800,800,620,AM,.55*v)
    for x,w,h in((-20,230,400),(215,215,470),(455,235,420),(800,330,520),(1090,200,430)):
        g=x==800;top=b-h;c.set_source_rgb(*((.022,.027,.044) if not g else (.026,.026,.038)));c.new_path();c.move_to(x-w/2,b);c.line_to(x-w/2,top);c.line_to(x-w/2-16,top);c.line_to(x,top-w*.46);c.line_to(x+w/2+16,top);c.line_to(x+w/2,top);c.line_to(x+w/2,b);c.close_path();c.fill()
        c.rectangle(x+w*.2,top-w*.42,w*.12,w*.3);c.fill()
        for q in(-.27,.27):
            c.set_source_rgb(.05,.066,.105);c.rectangle(x+q*w-w*.11,top+50,w*.22,w*.28);c.fill()
            if g and v>0: c.set_source_rgba(.97,.70,.36,.9*v);c.rectangle(x+q*w-w*.11,top+50,w*.22,w*.28);c.fill()
            c.set_source_rgb(.022,.027,.044);c.rectangle(x+q*w-2.5,top+50,5,w*.28);c.rectangle(x+q*w-w*.11,top+48+w*.14,w*.22,5);c.fill()
        dw,dh=(112,232) if g else (62,136);c.set_source_rgb(.045,.055,.085);c.rectangle(x-dw/2,b-dh,dw,dh);c.fill()
        if g and v>0: glow(c,x,b-110,300,(1,.80,.50),.7*v);c.set_source_rgba(1,.86,.60,v);c.rectangle(x-dw/2,b-dh,dw,dh);c.fill()
    floor(c,b,.25)
    if v>0:
        q=C.LinearGradient(0,b,0,1190);q.add_color_stop_rgba(0,1,.78,.46,.65*v);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(744,b);c.line_to(856,b);c.line_to(800,1190);c.line_to(520,1190);c.close_path();c.fill()
    if st:
        for i in range(9):
            a=ss(.3+i*.38,.8+i*.38,u);k=i/8;x=350+k*425+(9 if i%2 else -9);y=1165-k*150+(9 if i%2 else -9)*(1-.6*k);z=1-.55*k;glow(c,x,y,60*z,AM,.55*a);c.save();c.translate(x,y);c.rotate(-.3);c.scale(21*z,8.5*z);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(1,.84,.55,a);c.fill()
        glow(c,270,900,430,(.30,.40,.62),.75);person(c,270,1150,480,1,0,1)
    else:
        cone(c,330,262,24,330,1112,225,.50*(1-.45*v));glow(c,330,268,190,(1,.84,.58),.95);pool(c,330,1112,330,.65*(1-.4*v))
        c.set_source_rgb(.014,.016,.026);c.rectangle(92,250,11,900);c.fill();c.rectangle(92,244,250,10);c.fill();c.new_path();c.move_to(300,254);c.line_to(360,254);c.line_to(374,276);c.line_to(286,276);c.close_path();c.fill()
        person(c,330,1118,490,1,.25*(1-v),.95*(2*v-1) or .01,look=-1+2*v)
SC['street']=street
def pair(c,u,t,p,at):   # two portraits on a wall; line 1: the right one lights up, with an older face standing behind it
    bg(c,540,640,(.10,.14,.24),.9);v=ss(at(1),at(1)+1.4,u);e=ss(at(1)+.8,at(1)+2.8,u);glow(c,755,640,700,AM,.5*v)
    for x,f,k in((312,1,0),(768,-1,v)):
        w,h,y=384,640,330;a=ss(-.3+(.5 if x>540 else 0),.4+(.5 if x>540 else 0),u)
        q=C.RadialGradient(x,y+300,0,x,y+300,430);m=lambda A,B:tuple(A[i]+(B[i]-A[i])*k for i in range(3))
        q.add_color_stop_rgb(0,*(z*(.35+.65*a) for z in m((.20,.27,.42),(.95,.66,.34))));q.add_color_stop_rgb(1,*m((.05,.07,.12),(.22,.13,.085)));c.rectangle(x-w/2,y,w,h);c.set_source(q);c.fill()
        c.save();c.rectangle(x-w/2,y,w,h);c.clip()
        if k: c.push_group();head(c,x+15-85*0,y+95,300,f);c.set_source_rgb(.40,.22,.11);c.fill();c.pop_group_to_source();c.save();c.translate(-f*0-118*e,6*e);c.paint_with_alpha(.75*e);c.restore()
        head(c,x+(15 if f>0 else 30*e),y+150,300,f);c.set_source_rgb(*INK);c.fill();rim(c,x+(15 if f>0 else 30*e),y+150,300,f,.25+.9*k);c.restore()
        c.set_source_rgb(*m((.16,.17,.22),(.50,.34,.18)));c.set_line_width(18);c.rectangle(x-w/2,y,w,h);c.stroke();c.set_line_width(3);c.move_to(x-110,y-8);c.line_to(x,y-90);c.line_to(x+110,y-8);c.stroke()
SC['pair']=pair
