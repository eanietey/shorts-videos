def ten(c,u,t,p,at):   # ten people on a dark hill, each with a light; the tenth is cold. p: dim=line (nine fade), back=line (nine return, the tenth fades)
    c.set_source_rgb(.016,.019,.030);c.paint();glow(c,540,820,1000,(.10,.15,.28),.75);b=985
    d=ss(at(p['dim'])-.1,at(p['dim'])+1.3,u) if 'dim' in p else 0;k=ss(at(p['back'])-.2,at(p['back'])+2.4,u) if 'back' in p else 0
    if p.get('start')=='cold': d=1-k
    c.set_source_rgb(.022,.023,.034);c.new_path();c.move_to(0,b+60);c.curve_to(300,b-10,780,b-10,W,b+60);c.line_to(W,H);c.line_to(0,H);c.close_path();c.fill()
    X=[(78,300),(180,345),(283,315),(386,362),(488,330),(592,350),(694,318),(797,356),(900,322),(1002,304)]
    for i,(x,h) in enumerate(X):
        cold=i==6;y=b+26-.00014*(x-540)**2*-1
        a=ss(i*.1-.9,i*.1-.3,u) if p.get('start')!='cold' else 1
        if cold: lv=a*(.75+.55*d-.95*k);col=(.42,.62,1)
        else: lv=a*(1-.86*d);col=AM
        lv*=1+.05*math.sin(t*5+i)
        person(c,x,y+20,h,1 if i%2 else -1,0,(.8*lv if i%2 else -.8*lv) if not cold else 0)
        hx=x+(26 if i%2 else -26);hy=y-h*.47;glow(c,hx,hy,210 if not cold else 210+150*d*(1-k),col,.62*lv);glow(c,hx,hy,46,(1,.92,.76) if not cold else (.85,.92,1),.95*lv)
        c.set_source_rgba(*((1,.90,.70) if not cold else (.86,.93,1)),min(1,lv));c.arc(hx,hy,8,0,7);c.fill()
SC['ten']=ten
def pans(c,u,t,p,at):   # a balance: nine small lights against one cold stone, and the stone wins. p: tip=line
    bg(c,540,640,(.09,.13,.23),.9);glow(c,540,560,560,AM,.22);v=ss(at(p.get('tip',0))-.2,at(p.get('tip',0))+1.8,u);an=-.02+.20*v+.008*math.sin(t*1.4);x,y=540,420
    c.set_source_rgb(.40,.28,.16);c.set_line_cap(1);c.set_line_width(16);c.move_to(x,y);c.line_to(x,1050);c.stroke();c.set_line_width(20);c.move_to(x-120,1054);c.line_to(x+120,1054);c.stroke()
    L=330;A=(x-L*math.cos(an),y-L*math.sin(an));B=(x+L*math.cos(an),y+L*math.sin(an));c.set_line_width(13);c.move_to(*A);c.line_to(*B);c.stroke();c.set_source_rgb(.86,.62,.34);c.arc(x,y,17,0,7);c.fill()
    for (px,py),s in((A,0),(B,1)):
        q=py+300;c.set_source_rgba(.62,.45,.27,.8);c.set_line_width(3.5)
        for e in(-118,118): c.move_to(px,py);c.line_to(px+e,q);c.stroke()
        if s==0:
            for i in range(9):
                a=ss(i*.11,i*.11+.4,u);lx=px-88+i*22;ly=q-14-(24 if i%2 else 0);glow(c,lx,ly,95,AM,.42*a);c.set_source_rgba(1,.86,.6,a);c.arc(lx,ly,8,0,7);c.fill()
        else:
            glow(c,px,q-40,230,(.35,.52,.95),.5);c.set_source_rgb(.10,.14,.24);c.new_path();c.move_to(px-62,q-4);c.curve_to(px-76,q-58,px-34,q-104,px+8,q-98);c.curve_to(px+58,q-92,px+76,q-40,px+60,q-4);c.close_path();c.fill_preserve();c.set_source_rgba(.45,.62,1,.55);c.set_line_width(4);c.stroke()
        c.set_source_rgb(.44,.31,.18);c.new_path();c.move_to(px-130,q);c.line_to(px+130,q);c.curve_to(px+100,q+52,px-100,q+52,px-130,q);c.close_path();c.fill()
SC['pans']=pans
