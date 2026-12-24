def letter(c,u,t,p,at):   # an apology writes itself on a sheet of paper, then the ink fades away. line 1: fade
    c.set_source_rgb(.030,.026,.030);c.paint();glow(c,540,640,1050,(.62,.38,.18),.75)
    c.save();c.translate(540,665);c.rotate(-.045)
    c.set_source_rgba(0,0,0,.45);c.rectangle(-352,-412,740,860);c.fill()
    q=C.RadialGradient(0,-120,60,0,-60,680);q.add_color_stop_rgb(0,1,.90,.70);q.add_color_stop_rgb(.55,.86,.66,.42);q.add_color_stop_rgb(1,.42,.27,.16);c.rectangle(-370,-430,740,860);c.set_source(q);c.fill()
    c.set_source_rgba(.35,.2,.1,.16);c.set_line_width(2)
    for i in range(6): c.move_to(-310,-210+i*118);c.line_to(310,-210+i*118);c.stroke()
    f0=at(1)+1.9;tip=None
    for i,(s,a,b) in enumerate((("I’m sorry.",-.9,.5),("I knew it hurt you.",.6,1.6),("You didn’t imagine it.",1.75,2.9))):
        sz=(128,80,80)[i];y=(-222,-104,14)[i]+(0,0,0)[i];c.select_font_face('Wise Ital');c.set_font_size(sz);w=c.text_extents(s)[4];k=min(1,max(0,(u-a)/(b-a)))
        fd=1-.93*ss(f0+i*.22,f0+1.1+i*.22,u)
        if k>0:
            c.save();c.rectangle(-320,y-150,w*k+12 if k<1 else 700,210);c.clip();txt(c,s,-305,y,sz,(.13,.07,.05),fd,'Wise Ital','l');c.restore()
            if k<1 or i==2: tip=(-305+w*k,y-8+7*math.sin(u*23)*(k<1))
    if tip:   # the pen
        r=ss(2.9,3.7,u);x,y=tip[0]+r*40,tip[1]+r*150
        c.save();c.translate(x,y);c.rotate(.62+.03*math.sin(u*17)*(1-r)+r*.75);c.set_source_rgb(.72,.46,.22);c.new_path();c.move_to(0,0);c.line_to(-13,-46);c.line_to(13,-46);c.close_path();c.fill()
        g=C.LinearGradient(-17,0,17,0);g.add_color_stop_rgb(0,.05,.045,.055);g.add_color_stop_rgb(.7,.10,.08,.08);g.add_color_stop_rgb(1,.35,.22,.13);c.set_source(g);wrect(c,-17,-330,34,286,14);c.fill();c.set_source_rgb(.72,.46,.22);c.rectangle(-17,-205,34,9);c.fill();c.restore()
    c.restore()
SC['letter']=letter
def table(c,u,t,p,at):   # a table for two under two lamps, one chair empty. p: on=line (the empty side's lamp comes on), off=line (it goes out)
    bg(c,540,560,(.09,.13,.23),.9);b=1130;L=1.0
    R=ss(at(p['on'])+.25,at(p['on'])+.75,u) if 'on' in p else 1-ss(at(p['off'])+.35,at(p['off'])+1.0,u) if 'off' in p else 1
    floor(c,b,.25)
    for x,k in((300,L),(780,R)):
        c.set_source_rgb(.03,.032,.045);c.set_line_width(5);c.move_to(x,0);c.line_to(x,300);c.stroke()
        if k>0: cone(c,x,356,60,x,b,225,.50*k,(1,.78,.46));glow(c,x,362,210,(1,.82,.55),.9*k);glow(c,x,760,430,AM,.30*k);pool(c,x,b+10,300,.5*k)
        c.new_path();c.move_to(x-36,298);c.line_to(x+36,298);c.line_to(x+82,358);c.line_to(x-82,358);c.close_path();c.set_source_rgb(.045,.04,.048);c.fill()
        if k>0: c.save();c.translate(x,358);c.scale(1,.13);c.arc(0,0,80,0,7);c.restore();c.set_source_rgba(1,.88,.62,k);c.fill()
    z=lambda A,B:tuple(A[i]+(B[i]-A[i])*R for i in range(3))
    chair(c,850,b+20,440,-1,z((.050,.058,.082),(.20,.125,.07)));chair(c,212,b+20,440,1,(.085,.055,.04))
    yb=560+3*math.sin(t*1.2);hx=238;s=185
    def body():
        c.move_to(hx-.27*s,yb+1.30*s);c.curve_to(158,yb+262,132,860,126,930);c.line_to(120,1000);c.curve_to(124,1022,140,1018,156,1018);c.line_to(384,1012);c.line_to(384,1158);c.line_to(474,1158);c.curve_to(488,1158,494,1152,486,1140);c.line_to(432,1128);c.line_to(446,1000);c.curve_to(452,960,440,938,380,936);c.line_to(306,934);c.curve_to(318,870,312,yb+290,hx+.16*s,yb+1.34*s);c.close_path()
    c.new_path();body();c.set_source_rgb(*INK);c.fill();head(c,hx,yb+34,s,1,False);c.set_source_rgb(*INK);c.fill();rim(c,hx,yb+34,s,1,1)
    c.save();c.new_path();body();c.clip();c.new_path();body();c.set_line_width(9);g=C.LinearGradient(210,0,330,0);g.add_color_stop_rgba(0,*AM,0);g.add_color_stop_rgba(1,*AM,.5);c.set_source(g);c.stroke();c.restore()
    c.set_source_rgb(.035,.028,.030);c.rectangle(322,905,30,b-885);c.rectangle(728,905,30,b-885);c.fill()   # table
    q=C.LinearGradient(270,0,810,0);q.add_color_stop_rgb(0,.66,.43,.23);q.add_color_stop_rgb(.5,.20+.14*R,.14+.07*R,.10+.02*R);q.add_color_stop_rgb(1,*z((.075,.075,.095),(.66,.43,.23)));c.set_source(q);c.rectangle(270,882,540,24);c.fill()
    for x,k in((400,1),(680,R)):   # two cups
        m=lambda A,B:tuple(A[i]+(B[i]-A[i])*k for i in range(3))
        c.set_source_rgb(*m((.10,.11,.15),(.93,.74,.48)));c.new_path();c.move_to(x-34,826);c.line_to(x+34,826);c.curve_to(x+32,872,x+20,882,x+14,882);c.line_to(x-14,882);c.curve_to(x-20,882,x-32,872,x-34,826);c.close_path();c.fill()
        e=-1 if x<540 else 1;c.set_line_width(8);c.arc(x+e*36,846,14,0,7);c.set_source_rgb(*m((.10,.11,.15),(.80,.60,.36)));c.stroke()
    c.set_source_rgb(*INK);c.set_line_join(1);c.set_line_cap(1);c.set_line_width(42);c.move_to(242,yb+305);c.line_to(286,872);c.line_to(350,862);c.stroke()   # arm resting by the cup
    c.set_line_width(5);c.set_line_cap(1)
    for j in(-9,9):   # steam, only from the cup of the one who is here
        c.new_path()
        for i in range(22): v=i/21;(c.line_to if i else c.move_to)(400+j+9*math.sin(v*6+t*1.6+j)*v,816-v*92)
        c.set_source_rgba(1,.88,.68,.20);c.stroke()
SC['table']=table
