def photo(c,u,t,p,at):   # an old photograph that quietly changes: dusk turns gold, the lamp comes on, two people end up closer. p: edit=line (it changes) or worn=line (already gold; the touched places wear bright)
    c.set_source_rgb(.020,.021,.032);c.paint();ed='edit' in p
    k=ss(at(p['edit'])+.45,at(p['edit'])+2.1,u) if ed else 1;wn=ss(at(p.get('worn',0))+.3,at(p.get('worn',0))+5,u) if not ed else 0
    m=lambda A,B:tuple(A[i]+(B[i]-A[i])*k for i in range(3))
    glow(c,540,640,980,m((.40,.45,.60),AM),.50);c.save();c.translate(540,628);c.rotate(-.035 if ed else .028);c.scale(.94+.010*math.sin(t*.5),.94+.010*math.sin(t*.5))
    c.set_source_rgba(0,0,0,.5);c.rectangle(-352,-438,740,920);c.fill();c.set_source_rgb(.90,.84,.72);c.rectangle(-370,-460,740,920);c.fill()
    c.save();c.rectangle(-332,-422,664,760);c.clip()
    q=C.LinearGradient(0,-422,0,240);q.add_color_stop_rgb(0,*m((.16,.21,.32),(.50,.27,.12)));q.add_color_stop_rgb(1,*m((.42,.48,.58),(1,.76,.40)));c.set_source(q);c.paint()
    glow(c,-190,-10,330,m((.6,.68,.8),(1,.86,.52)),.25+.6*k)
    D=m((.07,.09,.14),(.17,.085,.045));c.set_source_rgb(*D);c.rectangle(-332,236,664,110);c.fill()
    c.new_path();c.move_to(-20,240);c.line_to(-20,-150);c.line_to(-60,-150);c.line_to(150,-330);c.line_to(360,-150);c.line_to(340,-150);c.line_to(340,240);c.close_path();c.fill()
    L=m((.13,.17,.25),(1,.82,.48))
    for x,y,w,h in((66,-20,104,256),(214,-20,90,120)):
        if k: glow(c,x+w/2,y+h/2,230,AM,.5*k)
        c.set_source_rgb(*L);c.rectangle(x,y,w,h);c.fill()
    c.set_source_rgb(*D);c.rectangle(256,-20,6,120);c.rectangle(214,38,90,6);c.fill();c.rectangle(-46,-72,390,20);c.rectangle(-28,-60,14,300);c.fill()
    e=1-.96*math.sin(math.pi*min(1,max(0,k))) if ed else 1   # one of them fades and comes back closer
    c.push_group();person(c,-245+118*ss(.45,.55,k),262,330,1,0,.55*k);c.pop_group_to_source();c.paint_with_alpha(max(.02,e))
    person(c,22,262,350,-1,0,-.55*k)
    c.set_source_rgba(1,.95,.82,.05);c.paint()
    if wn>0:
        for x,y,r in((-60,60,215),(118,110,120)): glow(c,x,y,r,(1,.93,.74),.40*wn)
    c.restore()
    if not ed:   # creases and soft corners from handling
        c.set_source_rgba(1,.96,.86,.55);c.set_line_width(3);c.move_to(-370,300);c.line_to(-230,460);c.move_to(370,-330);c.line_to(262,-460);c.stroke()
        q=random.Random(5);c.set_line_width(2)
        for i in range(26):
            x=-190+q.random()*330;y=-60+q.random()*300;l=14+q.random()*34;c.set_source_rgba(1,.95,.82,(.12+.3*q.random())*wn);c.move_to(x,y);c.line_to(x+l*.5,y+l);c.stroke()
    c.restore()
SC['photo']=photo
def grid(c,u,t,p,at):   # a dark board; a picture card lies at its real place (left), then is remembered elsewhere, and the last answer lands beside that. p: last=line
    bg(c,540,640,(.10,.15,.26),.9);x0,y0,s,n=120,270,120,7;z=at(p.get('last',1))
    c.set_source_rgb(.030,.037,.058);c.rectangle(x0,y0,s*n,s*n-0);c.fill();c.set_source_rgba(.50,.62,.85,.20);c.set_line_width(2.5)
    for i in range(n+1): c.move_to(x0+i*s,y0);c.line_to(x0+i*s,y0+n*s);c.move_to(x0,y0+i*s);c.line_to(x0+n*s,y0+i*s)
    c.stroke()
    def card(x,y,a,lit):
        if a<=0: return
        glow(c,x,y,230,AM,.6*a*lit);c.push_group();wrect(c,x-54,y-54,108,108,14);c.set_source_rgb(*((.95,.72,.40) if lit>.5 else (.42,.47,.58)));c.fill()
        c.set_source_rgb(.10,.07,.06);c.new_path();c.move_to(x-26,y+34);c.line_to(x-26,y-2);c.line_to(x-36,y-2);c.line_to(x,y-36);c.line_to(x+36,y-2);c.line_to(x+26,y-2);c.line_to(x+26,y+34);c.close_path();c.fill();c.set_source_rgb(1,.88,.6);c.rectangle(x-8,y+8,16,26);c.fill();c.pop_group_to_source();c.paint_with_alpha(a)
    R=(290,850);M=(770,520);F=(620,690)
    g=ss(z-.7,z+.2,u);card(*R,ss(.2,.8,u)*(1-g),1)
    if g>0:
        c.set_dash([16,12]);c.set_source_rgba(.70,.80,1,.85*g);c.set_line_width(5);wrect(c,R[0]-54,R[1]-54,108,108,14);c.stroke();c.set_dash([]);txt(c,"REAL PLACE",R[0],R[1]+100,32,(.76,.84,1),.95*g,'Wise Serif',track=3)
        a=ss(z+.9,z+1.7,u);card(*M,a*.62,0);txt(c,"LAST REMEMBERED",M[0],M[1]-82,32,CW,.95*a,'Wise Serif',track=3)
        v=ss(z+2.0,z+3.3,u);card(F[0]+90*(1-v),F[1]+150*(1-v),v,1);txt(c,"NEW ANSWER",F[0],F[1]+100,32,AM,ss(z+2.8,z+3.5,u),'Wise Serif',track=3)
SC['grid']=grid
