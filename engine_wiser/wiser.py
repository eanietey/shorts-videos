"""The Wiser Dark film engine.
story.json -> narration, captions, music, film.   python3 wiser.py voice | stills [t t t] | full OUT.mp4
Run setup.sh once first. Scenes live in SC; a film may add its own in custom.py (def name(c,u,t,p,at): ..., then SC["name"]=name)."""
import cairocffi as C, numpy as np, cv2, json, math, sys, os, subprocess, random
HERE=os.path.dirname(os.path.abspath(__file__));W,H,FPS=1080,1920,30
AM=(.93,.66,.31); CW=(.965,.925,.86); INK=(.018,.022,.034)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
P=[(-.26,1.5),(-.25,1.22),(-.27,.98),(-.37,.80),(-.47,.55),(-.45,.28),(-.30,.08),(-.07,0),(.14,.04),(.28,.15),(.335,.28),(.345,.37),(.325,.435),(.375,.53),(.445,.625),(.425,.66),(.365,.675),(.40,.725),(.385,.755),(.355,.765),(.385,.80),(.365,.835),(.335,.865),(.355,.925),(.32,.985),(.22,1.0),(.10,1.01),(.055,1.08),(.06,1.24),(.09,1.5)]
def cat(pts,n=10):
    o=[]
    for i in range(len(pts)-1):
        p0=pts[max(0,i-1)];p1=pts[i];p2=pts[i+1];p3=pts[min(len(pts)-1,i+2)]
        for k in range(n):
            t=k/n;o.append(tuple(.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t**3) for j in(0,1)))
    return o+[pts[-1]]
HP=cat(P)
def head(c,x,y,s,f=1,bust=True):
    c.new_path()
    for i,(a,b) in enumerate(HP): (c.move_to if i==0 else c.line_to)(x+f*a*s,y+b*s)
    if bust:
        c.curve_to(x+f*.14*s,y+1.72*s,x+f*.52*s,y+1.72*s,x+f*.66*s,y+2.3*s); c.line_to(x-f*.95*s,y+2.3*s)
        c.curve_to(x-f*.86*s,y+1.66*s,x-f*.34*s,y+1.78*s,x-f*.26*s,y+1.5*s)
    c.close_path()
def glow(c,x,y,r,col,a,sy=1):
    c.save();c.translate(x,y);c.scale(1,sy);g=C.RadialGradient(0,0,0,0,0,r)
    for k in range(9):
        u=k/8;g.add_color_stop_rgba(u,*col,a*(1-u)**2.2)
    c.set_source(g);c.arc(0,0,r,0,7);c.fill();c.restore()
def bg(c,cx=540,cy=760,col=(.10,.16,.27),a=.9):
    c.set_source_rgb(.022,.028,.045);c.paint();glow(c,cx,cy,1250,col,a)
def rim(c,x,y,s,f,a):   # lit edge on the face side
    c.save();head(c,x,y,s,f);c.clip();
    for w,k in((34,.10),(18,.16),(7,.45)):
        c.new_path();st=False
        for (p,q) in HP[80:290]:
            (c.line_to if st else c.move_to)(x+f*p*s,y+q*s);st=True
        c.set_line_width(w);c.set_source_rgba(*AM,a*k);c.set_line_join(1);c.stroke()
    c.restore()
def flame(c,x,y,s,t,a=1):
    w=math.sin(t*7.1)*.05+math.sin(t*11.7+1)*.03
    glow(c,x,y-s*.5,s*7,AM,.34*a*(1+w));glow(c,x,y-s*.4,s*2.4,(1,.8,.5),.5*a)
    c.new_path();c.move_to(x,y);c.curve_to(x-s*.42,y-s*.12,x-s*.33,y-s*.62,x+s*w*3,y-s*(1.25+w));c.curve_to(x+s*.33,y-s*.62,x+s*.42,y-s*.12,x,y)
    g=C.LinearGradient(0,y,0,y-s*1.25);g.add_color_stop_rgba(0,.95,.5,.15,a*.85);g.add_color_stop_rgba(.35,1,.82,.5,a);g.add_color_stop_rgba(1,1,.96,.86,a);c.set_source(g);c.fill()
def candle(c,x,base,h,w,t,a=1):
    g=C.LinearGradient(0,base-h,0,base);g.add_color_stop_rgba(0,.93,.70,.42,a);g.add_color_stop_rgba(min(.99,90/max(h,91)),.50,.34,.21,a);g.add_color_stop_rgba(1,.10,.085,.09,a)
    c.set_source(g);c.new_path();c.rectangle(x-w/2,base-h,w,h);c.fill()
    c.save();c.translate(x,base-h);c.scale(1,.2);c.arc(0,0,w/2,0,7);c.restore();c.set_source_rgba(.98,.80,.52,a);c.fill()
    c.set_source_rgba(.1,.06,.04,a);c.set_line_width(4);c.move_to(x,base-h);c.line_to(x,base-h-16);c.stroke();flame(c,x,base-h-9,w*.62,t+x,a)
def txt(c,s,x,y,size,col,a,face='Wise Cor',al='c',track=0):
    c.select_font_face(face);c.set_font_size(size)
    if track:
        wd=sum(c.text_extents(q)[4]+track for q in s)-track;px=x-wd/2
        for q in s: c.set_source_rgba(*col,a);c.move_to(px,y);c.show_text(q);px+=c.text_extents(q)[4]+track
        return wd
    w=c.text_extents(s)[4];c.set_source_rgba(*col,a);c.move_to(x-w/2 if al=='c' else x,y);c.show_text(s);return w

def thoughts(c,x,y,s,f,t,a):
    c.save();head(c,x,y,s,f);c.clip();glow(c,x-f*.05*s,y+.42*s,s*.75,AM,.36*a)
    for i,(q,dx,ph,sz) in enumerate(TH):
        u=(ph+t*.05)%1;yy=y+(1.0-u*1.0)*s;al=math.sin(u*math.pi)*a
        txt(c,q,x+f*(-.07+dx*.5)*s,yy,sz*s/760,(1,.85,.62),.75*al,'Wise Ital')
    c.restore()
def rain(c,t,x0,y0,w,h,a):
    r=random.Random(9);c.save();c.rectangle(x0,y0,w,h);c.clip();c.set_line_width(2)
    for i in range(70):
        x=x0+r.random()*w;sp=700+r.random()*600;y=y0+((r.random()*h+t*sp)%(h+120))-60;l=30+r.random()*50
        c.set_source_rgba(.55,.68,.88,a*(.1+.25*r.random()));c.move_to(x,y);c.line_to(x-5,y+l);c.stroke()
    c.restore()
def wrect(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.142);c.arc(x+r,y+r,r,3.142,4.712);c.close_path()
def cone(c,x,y,w0,x2,y2,w1,a,col=AM):
    q=C.LinearGradient(0,y,0,y2);q.add_color_stop_rgba(0,*col,a);q.add_color_stop_rgba(1,*col,a*.08);c.set_source(q);c.new_path();c.move_to(x-w0,y);c.line_to(x+w0,y);c.line_to(x2+w1,y2);c.line_to(x2-w1,y2);c.close_path();c.fill()
def pool(c,x,y,r,a,col=AM): glow(c,x,y,r,col,a,.2)
def person(c,x,b,h,f=1,step=0,lit=0,look=None):   # standing figure in a coat; b=floor, h=height, f=facing, step=-1..1 walking
    k=h/100;lk=f if look is None else look
    c.save();c.translate(x,b);c.scale(k,k)
    def parts():
        def coat(): c.move_to(-9,-78);c.curve_to(-14,-74,-14,-58,-13.5,-29);c.line_to(13.5,-29);c.curve_to(14,-58,13,-74,8,-78);c.curve_to(4,-81,-5,-81,-9,-78);c.close_path()
        def leg(z):
            d=z*step*11;c.move_to(z*5-5.5,-34);c.line_to(z*5+5.5,-34);c.line_to(d+z*3+4,0);c.line_to(d+z*3+4+f*3,0);c.line_to(d+z*3-4,0);c.close_path()
        def hd(): c.save();c.translate(lk*1.5,-88);c.scale(6.6,8);c.arc(0,0,1,0,7);c.restore();c.close_path()
        def nose(): c.move_to(lk*7,-91);c.line_to(lk*10,-86.5);c.line_to(lk*6,-85);c.close_path()
        def neck(): c.move_to(-3,-84);c.line_to(4,-84);c.line_to(5,-76);c.line_to(-4,-76);c.close_path()
        return [lambda:leg(-1),lambda:leg(1),coat,neck,hd,nose]
    for q_ in parts(): c.new_path();q_();c.set_source_rgb(.014,.016,.024);c.fill()
    if lit:
        e=1 if lit>0 else -1
        for q_ in parts():
            c.save();c.new_path();q_();c.clip();q=C.LinearGradient(-14,0,14,0);q.add_color_stop_rgba(0,*AM,0 if e>0 else .75*abs(lit));q.add_color_stop_rgba(.72 if e>0 else .28,*AM,0);q.add_color_stop_rgba(1,*AM,.75*abs(lit) if e>0 else 0);c.set_source(q);c.paint();c.restore()
    c.restore()
def chair(c,x,b,s,f=1,col=(.02,.02,.028)):
    c.set_source_rgb(*col);c.set_line_width(s*.075);c.set_line_cap(1)
    for a in((-.28*f,-1.0,-.24*f,0),(.26*f,-.46,.28*f,0),(-.25*f,-.46,.27*f,-.46),(-.28*f,-.95,-.27*f,-.6)): c.move_to(x+a[0]*s,b+a[1]*s);c.line_to(x+a[2]*s,b+a[3]*s);c.stroke()
    c.set_line_width(s*.12);c.move_to(x-.27*f*s,b-.46*s);c.line_to(x+.27*f*s,b-.46*s);c.stroke();c.set_line_width(s*.15);c.move_to(x-.29*f*s,b-.96*s);c.line_to(x-.285*f*s,b-.72*s);c.stroke()
def bust(c,x,y,s,a=0):   # head and shoulders from behind
    c.new_path();c.arc(x,y,s*.36,0,7);c.close_path();c.move_to(x-s*.95,y+s*1.5);c.curve_to(x-s*.9,y+s*.55,x-s*.3,y+s*.55,x,y+s*.5);c.curve_to(x+s*.3,y+s*.55,x+s*.9,y+s*.55,x+s*.95,y+s*1.5);c.close_path()
    c.set_source_rgb(.016+.75*a,.018+.50*a,.028+.22*a);c.fill()
def bird(c,x,y,s,turn=1,a=1,egg=True):
    if a<1: c.push_group();bird(c,x,y,s,turn,1,egg);c.pop_group_to_source();c.paint_with_alpha(a);return   # sankofa: feet forward (right), head turned back
    c.save();c.translate(x,y);c.scale(s,s);g=C.LinearGradient(-1,-1,1,1);g.add_color_stop_rgba(0,1,.80,.48,a);g.add_color_stop_rgba(.55,.80,.50,.22,a);g.add_color_stop_rgba(1,.32,.18,.09,a);c.set_source(g)
    c.new_path();c.move_to(.62,-.02);c.curve_to(.55,.42,-.30,.50,-.62,.10);c.curve_to(-.80,-.02,-1.02,-.10,-1.18,-.34);c.curve_to(-.92,-.30,-.72,-.32,-.50,-.22);c.curve_to(-.20,-.12,.05,-.22,.25,-.28);c.curve_to(.5,-.34,.68,-.2,.62,-.02);c.close_path();c.fill()
    for i in range(3): c.new_path();c.move_to(-.55,-.02+i*.06);c.curve_to(-.9,-.10+i*.1,-1.05,-.2+i*.14,-1.22,-.36+i*.2);c.curve_to(-1.0,-.1+i*.12,-.8,.08+i*.05,-.5,.12+i*.03);c.close_path();c.fill()
    hx=.62-1.0*turn;hy=-.88+.10*turn   # head travels from forward to back
    c.set_line_cap(1);c.set_line_width(.21);c.move_to(.46,-.10);c.curve_to(.86,-.42,.74,-.98,hx+.18*turn,hy);c.stroke()
    c.new_path();c.arc(hx+.05,hy+.01,.155,0,7);c.fill();d=-1 if turn>.5 else 1
    c.new_path();c.move_to(hx+.05+d*.10,hy-.07);c.line_to(hx+.05+d*.42,hy+.10);c.line_to(hx+.05+d*.09,hy+.12);c.close_path();c.fill()
    if egg: c.save();c.translate(-.44,-.36);c.scale(.105,.135);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(1,.95,.84,a);c.fill()
    c.set_source_rgba(.05,.03,.02,a);c.arc(hx+.05+d*.03,hy-.03,.026,0,7);c.fill()
    c.set_source_rgba(.70,.43,.20,a);c.set_line_width(.055)
    for lx in(-.02,.20): c.move_to(lx,.36);c.line_to(lx+.03,.78);c.line_to(lx+.24,.80);c.stroke()
    c.restore()
def floor(c,b,warm=1):
    q=C.LinearGradient(0,b,0,b+520);q.add_color_stop_rgb(0,.035+.10*warm,.036+.045*warm,.05);q.add_color_stop_rgb(.3,.03,.026,.03);q.add_color_stop_rgb(1,.014,.013,.018);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
# ---------------------------------------------------------------- scenes: f(c,u,t,p,at)  u=seconds in scene, p=params, at(i)=start of its line i
SC={}
def scene(f): SC[f.__name__]=f;return f
@scene
def faces(c,u,t,p,at):
    bg(c,540,800);w=ss(0,2.5,u)*p.get('widen',0)
    L=470+w;glow(c,540,830,1200,AM,.62*(1+.05*math.sin(t*6.3)),1.25);glow(c,540,820,500,(1,.8,.5),.4,1.6)
    for x,f in((540-L,1),(540+L,-1)): head(c,x,300,860,f);c.set_source_rgb(*INK);c.fill();rim(c,x,300,860,f,.95)
@scene
def mind(c,u,t,p,at):   # thoughts drifting inside a head; p: thoughts[8], flip, fade
    global TH
    f=-1 if p.get('flip') else 1;q=p.get('thoughts') or ["What if?"]*8
    TH=[(z,(-.16,.14,-.05,.17,-.13,.06,-.1,.02)[i%8],i/len(q),(50,40,46,40,52,44,42,40)[i%8]) for i,z in enumerate(q)]
    bg(c,620,700);x,y,s=(520 if f>0 else 560),250,780;glow(c,x-120*f,y+330,820,(.16,.25,.42),.8);a=ss(.3,1.8,u)*(1-.8*ss(1.5,4.5,u) if p.get('fade') else 1)
    head(c,x,y,s,f);c.set_source_rgb(*INK);c.fill();thoughts(c,x,y,s,f,t,a);rim(c,x,y,s,f,.45+.2*math.sin(t*2))
@scene
def talk(c,u,t,p,at):   # two people under a lamp by a rainy window
    bg(c,540,560);c.set_source_rgba(.05,.085,.15,1);c.rectangle(210,250,660,560);c.fill();glow(c,540,520,420,(.2,.3,.5),.5);rain(c,t,210,250,660,560,1)
    c.set_source_rgb(.012,.016,.026);c.set_line_width(16);c.rectangle(210,250,660,560);c.move_to(540,250);c.line_to(540,810);c.stroke();c.set_line_width(5);c.move_to(540,0);c.line_to(540,330);c.stroke()
    cone(c,540,372,60,540,1130,390,.40);glow(c,540,380,190,(1,.82,.55),.75);c.set_source_rgb(.02,.02,.03);c.new_path();c.move_to(500,320);c.line_to(580,320);c.line_to(622,376);c.line_to(458,376);c.close_path();c.fill()
    for x,f in((285,1),(795,-1)): yy=585+4*math.sin(t*1.3+f);head(c,x,yy,250,f);c.set_source_rgb(*INK);c.fill();rim(c,x,yy,250,f,.9)
    c.set_source_rgb(.02,.022,.03);c.rectangle(330,985,420,16);c.fill()
@scene
def candles(c,u,t,p,at):   # p: left,right labels; a,b heights 0..1; grow = line index
    bg(c,540,760,(.09,.13,.22));b=1090;v=ss(at(p.get('grow',0))-.4,at(p.get('grow',0))+1.2,u);c.set_source_rgb(.03,.033,.045);c.rectangle(0,b,W,H-b);c.fill()
    A,B=p.get('a',.4)*640,p.get('b',1)*640;pool(c,540,b,620,.16);candle(c,340,b,A,104,t);candle(c,740,b,A+(B-A)*v,104,t+3)
    txt(c,p['left'].upper(),340,b+70,34,CW,.85*ss(.3,1,u),'Wise Serif',track=2.5);txt(c,p['right'].upper(),740,b+70,34,AM,.95*ss(.6,1.3,u),'Wise Serif',track=2.5)
@scene
def phone(c,u,t,p,at):   # p: time, msgs [[side,text],...]
    bg(c,540,640,(.10,.16,.28),.8);glow(c,540,640,620,(.35,.52,.85),.42);c.save();c.translate(540,650);c.rotate(-.05);wrect(c,-250,-470,500,940,62);c.set_source_rgb(.045,.06,.095);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(.45,.58,.82,.55);c.stroke()
    txt(c,p.get('time','23:48'),0,-285,120,(.86,.9,.98),.9,'Wise Serif');y=-150
    for i,(sd,m) in enumerate(p.get('msgs',[])):
        a=ss(at(i)+.2,at(i)+.7,u);c.select_font_face('Wise Serif');c.set_font_size(44);w=min(430,c.text_extents(m)[4]+64);x=-215 if sd=='l' else 215-w
        wrect(c,x,y,w,96,34);c.set_source_rgba(*((.17,.23,.36) if sd=='l' else (.80,.52,.24)),a);c.fill();txt(c,m,x+w/2,y+63,44,(.93,.95,1) if sd=='l' else (.08,.05,.03),a,'Wise Serif');y+=128
    c.restore()
@scene
def columns(c,u,t,p,at):   # an ancient thinker writing
    bg(c,540,600,(.12,.12,.17),.8);glow(c,560,820,760,AM,.42)
    for x in(110,330,750,970):
        q=C.LinearGradient(x-55,0,x+55,0);q.add_color_stop_rgb(0,.03,.03,.04);q.add_color_stop_rgb(.5 if x<540 else .35,.15,.115,.09);q.add_color_stop_rgb(1,.025,.025,.035);c.set_source(q);c.rectangle(x-52,170,104,900);c.fill();c.set_source_rgba(0,0,0,.35);c.set_line_width(5)
        for d in(-32,-11,11,32): c.move_to(x+d,190);c.line_to(x+d,1070);c.stroke()
        c.set_source_rgb(.10,.08,.07);c.rectangle(x-74,140,148,34);c.fill()
    floor(c,1090);head(c,335,640,300,1);c.set_source_rgb(*INK);c.fill();rim(c,335,640,300,1,1);c.set_source_rgb(.62,.47,.30);c.new_path();c.move_to(470,1090);c.line_to(815,1090);c.line_to(780,1040);c.line_to(505,1040);c.close_path();c.fill()
    c.set_source_rgba(.2,.12,.07,.7);c.set_line_width(4)
    for i in range(3): c.move_to(535+i*4,1053+i*11);c.line_to(535+i*4+210*ss(i*.8+.3,i*.8+1.6,u),1053+i*11);c.stroke()
    candle(c,880,1090,190,66,t)
@scene
def quote(c,u,t,p,at):   # p: name, source
    c.set_source_rgb(.02,.021,.030);c.paint();glow(c,540,820,980,(.50,.32,.16),.45);glow(c,540,430,420,AM,.20)
    if p.get('bird'): bird(c,560,760,250,1,.55)
    else: flame(c,540,760,120,t,.9)
    txt(c,p['name'].upper(),520,430,p.get('size',54),AM,ss(.2,1,u),'Wise Serif',track=p.get('track',16));c.set_source_rgba(*AM,.6*ss(.4,1.2,u));c.rectangle(440,470,160,3);c.fill()
@scene
def walker(c,u,t,p,at):   # a night road; p: stop (line index) turns the figure round
    bg(c,540,700,(.10,.15,.26),.9);st=at(p['stop']) if 'stop' in p else 99;d=min(u,st)*120;v=ss(st,st+.9,u)
    for i in range(-1,4):
        x=(i*560-d)%2240-280;c.set_source_rgb(.02,.022,.034);c.rectangle(x-6,360,12,760);c.fill();c.rectangle(x-6,360,96,9);c.fill();cone(c,x+86,376,22,x+86,1120,210,.34);glow(c,x+86,378,120,(1,.82,.55),.8);pool(c,x+86,1120,320,.40)
    r=random.Random(3)
    for i in range(14):
        x=(r.random()*2600-d*.35)%2600-600;h=140+r.random()*260;c.set_source_rgba(.03,.04,.065,1);c.rectangle(x,1118-h,150,h);c.fill()
    floor(c,1118,.25);person(c,500,1130,430,1,math.sin(min(u,st)*4.2)*(1-v),.9,look=1-2*v)
@scene
def door(c,u,t,p,at):   # a door opens and light falls in
    c.set_source_rgb(.018,.022,.034);c.paint();o=ss(.2,p.get('time',3),u);b=1080;floor(c,b,.1);w=300*o
    if w>2:
        glow(c,540,720,900,AM,.45*o);c.set_source_rgb(.98,.80,.52);c.rectangle(390,430,w,b-430);c.fill();q=C.LinearGradient(390,0,390+w+.1,0);q.add_color_stop_rgba(0,1,.95,.82,1);q.add_color_stop_rgba(1,.93,.64,.34,1);c.set_source(q);c.rectangle(390,430,w,b-430);c.fill()
        q=C.LinearGradient(0,b,0,1560);q.add_color_stop_rgba(0,1,.78,.46,.55*o);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.new_path();c.move_to(390,b);c.line_to(390+w,b);c.line_to(390+w*1.9,1560);c.line_to(300,1560);c.close_path();c.fill()
    c.set_source_rgb(.035,.036,.048);c.new_path();c.move_to(390+w,430);c.line_to(690+20*o,430-26*o);c.line_to(690+20*o,b+30*o);c.line_to(390+w,b);c.close_path();c.fill()
    c.set_source_rgb(.05,.045,.05);c.set_line_width(16);c.rectangle(382,422,316,b-414);c.stroke();person(c,p.get('x',800),1190,470,-1,0,-1.0*o)
@scene
def window(c,u,t,p,at):   # someone alone at a rainy window
    bg(c,700,560,(.12,.19,.33),1);c.set_source_rgb(.055,.09,.16);c.rectangle(420,170,560,840);c.fill();glow(c,720,520,460,(.25,.37,.60),.6)
    r=random.Random(8)
    for i in range(26): glow(c,430+r.random()*540,620+r.random()*360,18+r.random()*26,(1,.75,.42) if r.random()<.7 else (.5,.7,1),.5+.15*math.sin(t+i))
    rain(c,t,420,170,560,840,1.3);c.set_source_rgb(.016,.018,.028);c.set_line_width(20);c.rectangle(420,170,560,840);c.move_to(700,170);c.line_to(700,1010);c.move_to(420,560);c.line_to(980,560);c.stroke();c.rectangle(380,1000,640,30);c.fill()
    head(c,265,520,430,1);c.set_source_rgb(*INK);c.fill();c.save();head(c,265,520,430,1);c.clip();glow(c,560,720,340,(.45,.62,.95),.35);c.restore()
@scene
def spotlight(c,u,t,p,at):   # one person on a stage, everyone in front
    c.set_source_rgb(.014,.017,.027);c.paint();glow(c,540,760,900,(.12,.17,.30),.6);f=1+.03*math.sin(t*9);cone(c,540,0,46,540,960,250,.52*f,(1,.80,.50));pool(c,540,960,330,.75);floor(c,962,.25);pool(c,540,966,300,.6);person(c,540,968,430,1,0,.8)
    n=p.get('others',0);v=ss(at(p.get('reveal',0)),at(p.get('reveal',0))+1.5,u) if n else 0
    for r_,(y,s,k) in enumerate(((1010,62,8),(1085,84,6))):
        for i in range(k): bust(c,540+(i-(k-1)/2)*1180/k,y+3*math.sin(t*1.1+i*2+r_),s)
@scene
def count(c,u,t,p,at):   # p: total, guess, real; the lights show how many noticed. line g -> guess, line r -> real
    bg(c,540,640,(.08,.12,.21),.9);n=p.get('total',12);cols=4;g=ss(at(p.get('g',0))+.4,at(p.get('g',0))+1.6,u);r=ss(at(p.get('r',1))+.1,at(p.get('r',1))+1.3,u);order=[5,2,8,11,0,7,3,10,4,1,9,6]
    for i in range(n):
        x=222+(i%cols)*212;y=430+(i//cols)*250;k=order.index(i) if i<12 else i;a=0
        if k<p['guess']: a=ss(k*.09,k*.09+.4,g)
        if k>=p['real']: a*=1-r
        if a>.02: glow(c,x,y+20,190,AM,.55*a)
        bust(c,x,y,78,a*.95)
@scene
def spotlights(c,u,t,p,at):   # everyone has a light of their own
    c.set_source_rgb(.014,.017,.027);c.paint();glow(c,540,900,900,(.10,.15,.27),.7);b=1070;floor(c,b,.2)
    for i,(x,h) in enumerate(((540,330),(250,300),(830,310),(110,250),(970,255),(395,262),(690,265))):
        a=ss(i*.42,i*.42+.6,u);y=b-(0 if i<3 else 46);cone(c,x+(x-540)*.12,0,18,x,y,92,.40*a,(1,.80,.50));pool(c,x,y,130,.6*a);person(c,x,y+6,h,1 if i%2 else -1,0,.8*a if i%2 else -.8*a)
@scene
def birds(c,u,t,p,at):   # the sankofa bird turns its head. p: turn=line index
    c.set_source_rgb(.022,.024,.034);c.paint();glow(c,560,720,900,(.62,.38,.17),.55);glow(c,560,640,420,AM,.35);b=1060;floor(c,b,.6);v=ss(at(p.get('turn',0))+p.get('delay',.2),at(p.get('turn',0))+p.get('delay',.2)+1.3,u)
    c.save();c.translate(560,b+20);c.scale(1,-.16);c.translate(-560,-b);bird(c,560,b-260,330,v,.16);c.restore();bird(c,560,b-262+3*math.sin(t*1.6),330,v)
    if p.get('word'): txt(c,p['word'].upper(),520,330,p.get('size',92),AM,ss(at(p.get('wline',0)),at(p.get('wline',0))+.8,u),'Wise Serif',track=18)
@scene
def chairs(c,u,t,p,at):   # two chairs, one empty
    bg(c,540,620,(.09,.13,.22),.8);b=1070;c.set_source_rgb(.02,.02,.03);c.set_line_width(5);c.move_to(540,0);c.line_to(540,300);c.stroke();cone(c,540,352,56,540,b,370,.42);glow(c,540,352,190,(1,.82,.55),.8);c.new_path();c.move_to(502,296);c.line_to(578,296);c.line_to(620,354);c.line_to(460,354);c.close_path();c.set_source_rgb(.02,.02,.03);c.fill()
    floor(c,b,.5);pool(c,540,b+20,430,.55);chair(c,345,b+40,330,1,(.05,.035,.03));chair(c,735,b+40,330,-1,(.05,.035,.03));a=1-ss(at(p.get('leave',0))+.6,at(p.get('leave',0))+2.4,u) if p.get('leave') is not None else 0
    x,y,s=300,b-380,190;head(c,x,y,s,1);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s,1,.9)
    if a>.01: c.push_group();head(c,780,b-380,190,-1);c.set_source_rgb(*INK);c.fill();rim(c,780,b-380,190,-1,.9);c.pop_group_to_source();c.paint_with_alpha(a)
@scene
def mirror(c,u,t,p,at):   # the reflection is warmer than the person. p: merge=line index
    bg(c,540,640,(.08,.12,.22),.9);m=ss(at(p['merge']),at(p['merge'])+2,u) if 'merge' in p else 0
    wrect(c,470,210,470,890,235);q=C.RadialGradient(705,640,0,705,640,560);q.add_color_stop_rgb(0,.86,.58,.28);q.add_color_stop_rgb(.55,.42,.26,.14);q.add_color_stop_rgb(1,.10,.075,.075);c.set_source(q);c.fill()
    c.save();wrect(c,470,210,470,890,235);c.clip();head(c,790-30*m,480,430,-1);c.set_source_rgb(.09,.05,.035);c.fill();glow(c,640,690,260,(1,.88,.62),.55+.08*math.sin(t*3));rim(c,790-30*m,480,430,-1,1.4);c.restore()
    wrect(c,470,210,470,890,235);c.set_source_rgb(.30,.21,.13);c.set_line_width(16);c.stroke();head(c,250,480,430,1);c.set_source_rgb(*INK);c.fill();rim(c,250,480,430,1,.35+1.0*m)
    if m>0: c.save();head(c,250,480,430,1);c.clip();glow(c,330,690,300,AM,.55*m);c.restore()
@scene
def building(c,u,t,p,at):   # windows light up one line at a time
    bg(c,540,500,(.09,.13,.25),1);r=random.Random(2)
    for i in range(60): c.set_source_rgba(.8,.86,1,.15+.35*r.random()*abs(math.sin(t*.7+i)));c.arc(r.random()*W,r.random()*330,1.6,0,7);c.fill()
    c.set_source_rgb(.020,.024,.038);c.rectangle(130,250,820,1700);c.fill();lit={6:0,1:1,11:2,4:3,9:4}
    for i in range(12):
        x=210+(i%3)*240;y=330+(i//3)*200;k=lit.get(i,99);a=ss(at(k)+.1,at(k)+.8,u) if k<p.get('n',3) else 0;c.set_source_rgb(.035,.045,.07);c.rectangle(x,y,180,140);c.fill()
        if a>0:
            glow(c,x+90,y+70,230,AM,.45*a);c.set_source_rgba(.97,.72,.38,a);c.rectangle(x,y,180,140);c.fill();c.save();c.rectangle(x,y,180,140);c.clip();head(c,x+90,y+44,74,1 if k%2 else -1);c.set_source_rgba(.09,.05,.035,a);c.fill();c.restore()
        c.set_source_rgb(.020,.024,.038);c.rectangle(x+86,y,8,140);c.fill()
@scene
def sea(c,u,t,p,at):   # a small boat under the moon
    c.set_source_rgb(.018,.024,.042);c.paint();glow(c,540,420,900,(.18,.26,.42),.8);glow(c,540,430,230,(1,.90,.70),.55);c.set_source_rgb(.98,.92,.78);c.arc(540,430,86,0,7);c.fill();b=760;q=C.LinearGradient(0,b,0,H);q.add_color_stop_rgb(0,.05,.075,.12);q.add_color_stop_rgb(1,.012,.016,.026);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    r=random.Random(5)
    for i in range(70): y=b+6+(i/70)**1.5*560;w=(18+60*r.random())*(1+(y-b)/260);x=540+(r.random()-.5)*(60+(y-b)*.55)+14*math.sin(t*1.3+i);c.set_source_rgba(1,.86,.60,.10+.40*r.random()*abs(math.sin(t*1.1+i*1.7)));c.rectangle(x-w/2,y,w,3.4);c.fill()
    x=300+u*16;y=930+5*math.sin(t*1.2);c.save();c.translate(x,y);c.rotate(.03*math.sin(t*1.1));c.set_source_rgb(.012,.013,.02);c.new_path();c.move_to(-150,0);c.curve_to(-100,56,100,56,155,-8);c.close_path();c.fill();person(c,-20,20,190,1,0,.9);glow(c,90,-34,90,AM,.8);c.restore()
@scene
def tree(c,u,t,p,at):   # a tree losing its leaves
    bg(c,540,560,(.11,.14,.22),.9);glow(c,540,560,620,AM,.40);b=1090;r=random.Random(11);c.set_source_rgb(.018,.017,.022);c.set_line_cap(1);tips=[]
    def br(x,y,a,l,w,d):
        x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;c.set_line_width(w);c.move_to(x,y);c.line_to(x2,y2);c.stroke()
        if d==0: tips.append((x2,y2));return
        for q in(-.42,.36): br(x2,y2,a+q+(r.random()-.5)*.3+.008*math.sin(t*.9+d),l*.78,w*.66,d-1)
    br(540,b,-1.571,210,46,6);floor(c,b,.4)
    for i,(x,y) in enumerate(tips*2):
        s=r.random()*1.4*p.get('span',12);f=max(0,u-s*.6);yy=min(b+60+30*(i%5),y+f*120);xx=x+(math.sin(f*2+i)*36+f*22 if yy<b+60 else 60+30*math.sin(i));c.save();c.translate(xx,yy);c.rotate(i+f*1.6);c.scale(11,6);c.set_source_rgba(*((.95,.62,.26) if i%3 else (.78,.36,.16)),.92);c.arc(0,0,1,0,7);c.fill();c.restore()
@scene
def clock(c,u,t,p,at):   # p: speed
    bg(c,540,660,(.10,.13,.21),.9);glow(c,540,660,720,AM,.38);x,y,r=540,660,330;c.set_source_rgb(.07,.055,.055);c.arc(x,y,r,0,7);c.fill();c.set_source_rgb(.62,.42,.22);c.set_line_width(12);c.arc(x,y,r,0,7);c.stroke()
    for i in range(12): a=i*math.pi/6;c.set_line_width(9 if i%3==0 else 4);c.move_to(x+math.cos(a)*r*.84,y+math.sin(a)*r*.84);c.line_to(x+math.cos(a)*r*.93,y+math.sin(a)*r*.93);c.stroke()
    m=-1.0+u*p.get('speed',1.4);c.set_line_cap(1);c.set_source_rgb(*CW)
    for a,l,w in((m,.74,9),(m/12-2.2,.5,15)): c.set_line_width(w);c.move_to(x,y);c.line_to(x+math.cos(a)*r*l,y+math.sin(a)*r*l);c.stroke()
    c.arc(x,y,16,0,7);c.fill()
@scene
def final(c,u,t,p,at):   # the closing saying. p: obj = candle | bird | chairs | person | boat
    c.set_source_rgb(.013,.014,.021);c.paint();b=1385;o=p.get('obj','candle');glow(c,540,b-60,520,AM,.28);q=C.LinearGradient(300,0,780,0);q.add_color_stop_rgba(0,1,.7,.4,0);q.add_color_stop_rgba(.5,1,.7,.4,.5);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.rectangle(300,b,480,2);c.fill()
    if o=='bird': bird(c,470,b-82,102);candle(c,660,b,130,46,t)
    elif o=='chairs': chair(c,445,b,150,1,(.42,.27,.15));candle(c,630,b,130,46,t)
    elif o=='person': person(c,455,b,190,1,0,1);candle(c,610,b,130,46,t)
    else: candle(c,540,b,180,64,t)
    txt(c,p.get("invite","Follow, if this one was about you."),520,1472,48,AM,.95*ss(at(-1)-.5,at(-1)+.3,u),'Wise Serif')
    if not SIGN: txt(c,"THE WISER DARK",520,1532,34,CW,.8*ss(at(-1)+.1,at(-1)+.9,u),'Wise Serif',track=9)
SIGN=True
ROOM=[(-128,8,78,24,.0),(136,4,84,25,.12),(-242,-26,60,19,.24),(250,-30,58,18,.34),(-58,-52,46,14,.42),(66,-56,44,14,.5),(-172,-64,40,12,.6),(180,-68,38,12,.68),(-300,-74,34,11,.78),(310,-78,33,10,.84),(-356,-20,50,16,.92),(362,-16,52,16,1.0)]
def bell(c,x,y,s,col,a,w):   # small outlined bell, w = swing
    c.save();c.translate(x,y-s*.5);c.rotate(w);c.translate(0,s*.5);c.set_source_rgba(*col,a);c.set_line_width(s*.11);c.set_line_join(1);c.set_line_cap(1)
    c.new_path();c.move_to(-s*.46,s*.28);c.curve_to(-s*.28,s*.1,-s*.34,-s*.5,0,-s*.5);c.curve_to(s*.34,-s*.5,s*.28,s*.1,s*.46,s*.28);c.close_path();c.stroke()
    c.arc(0,s*.40,s*.11,0,7);c.fill();c.restore()
def sign(c,u,t,p,at):   # the channel's signature, on every film: the candle stays, others light up around it
    c.set_source_rgb(.013,.014,.021);c.paint();b=1385;w=at(2);e=at(-1);g=ss(w-.1,w+1.5,u)
    glow(c,540,b-80,560+300*g,AM,.26+.10*g)
    q=C.LinearGradient(300-160*g,0,780+160*g,0);q.add_color_stop_rgba(0,1,.7,.4,0);q.add_color_stop_rgba(.5,1,.7,.4,.5);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.rectangle(300-160*g,b,480+320*g,2);c.fill()
    for dx,dy,h,wd,d in sorted(ROOM,key=lambda r:r[1]):
        a=ss(w-.15+d*1.1,w+.35+d*1.1,u)
        if a>0: candle(c,540+dx,b+dy,h,wd,t,a*(.62 if dy<-40 else .85))
    candle(c,540,b,180,64,t)
    dim=1-.32*ss(w,w+.6,u)
    for i,(l,r,y) in enumerate((('See ','deeper.',420),('Think ','wiser.',545))):
        a=ss(at(i)-.1,at(i)+.45,u)*dim;c.select_font_face('Wise Cor');c.set_font_size(108);wl=c.text_extents(l)[4];x=520-(wl+c.text_extents(r)[4])/2;yy=y+(1-ss(at(i)-.1,at(i)+.6,u))*12
        txt(c,l,x,yy,108,CW,a,'Wise Cor','l');txt(c,r,x+wl,yy,108,AM,a,'Wise Cor','l')
    txt(c,'Welcome to',520,752,58,CW,.85*ss(w-.1,w+.4,u),'Wise Ital')
    a=ss(w+.25,w+1.0,u);trk=13+5*(1-ss(w+.25,w+2.2,u));c.select_font_face('Wise Serif');c.set_font_size(82);full=sum(c.text_extents(z)[4]+trk for z in 'THE WISER DARK.')-trk;sz=82*min(1,850/full)
    txt(c,'THE WISER DARK.',520,862,sz,CW,a,'Wise Serif',track=trk*sz/82)
    # subscribe: a quiet amber outline that is pressed once and stays lit
    a=ss(w+.5,w+1.0,u);pr=max(e-.15,w+1.6);on=ss(pr,pr+.18,u);k=1-.06*max(0,1-abs(u-pr)/.12);hw,hh=(222,46)
    if a>0:
        c.save();c.translate(520,1478);c.scale(k,k);glow(c,0,0,330,AM,.30*on*a,.4);wrect(c,-hw,-hh,2*hw,2*hh,hh);c.set_source_rgba(.95,.64,.30,(.06+.94*on)*a);c.fill_preserve();c.set_source_rgba(1,.76,.46,.95*a);c.set_line_width(3);c.stroke()
        col=tuple(CW[i]*(1-on)+(.09,.06,.03)[i]*on for i in range(3));c.select_font_face('Wise Serif');c.set_font_size(48);lab='Subscribed' if on>.5 else 'Subscribe';tw=c.text_extents(lab)[4]
        txt(c,lab,-tw/2-28,15,48,col,a,'Wise Serif','l');bell(c,tw/2+16,-1,38,col,a,.42*math.sin((u-pr)*22)*math.exp(-max(0,u-pr)*3.2) if u>pr else 0);c.restore()
SC['sign']=sign
# ---------------------------------------------------------------- story, voice, music, film
if os.path.exists('custom.py'): exec(open('custom.py').read())
ST=json.load(open(os.environ.get('STORY','story.json')));SIGN=ST.get('sign',True)
if SIGN and ST['scenes'][-1]['type']!='sign':   # the signature ending is added to every film by itself; never write it in story.json
    ST['scenes'][-1]['lines'][-1]['pause']=1.15
    ST['scenes'].append({'type':'sign','lines':[{'t':'See deeper.','cap':[['See deeper.']],'pause':.26},{'t':'Think wiser.','cap':[['Think wiser.']],'pause':.34},{'t':'Welcome to The Wiser Dark.','cap':[['Welcome to The Wiser Dark.']],'pause':1.9}]})
LN=[(i,l) for i,s in enumerate(ST['scenes']) for l in s['lines']]
def voice():
    from kokoro_onnx import Kokoro
    import soundfile as sf
    from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
    M=os.environ.get('WISER_MODEL',HERE);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');S=k.get_voice_style;sr=48000;rg=np.random.default_rng(5);st=S('bm_george')*.7+S('bm_lewis')*.3;p=.94   # the channel's voice: never change it
    ir=rg.normal(0,1,int(.9*sr))*np.exp(-np.arange(int(.9*sr))/sr*7);ir/=np.sqrt((ir**2).sum());seg=[np.zeros(int(.12*sr))];T=[];t=.12
    for i,(_,l) in enumerate(LN):
        a,_=k.create(l['t'],voice=st,speed=.87/p,lang='en-gb');a=resample_poly(np.asarray(a,float),200,int(100*p));z=np.where(abs(a)>.01)[0];a=a[max(0,z[0]-900):z[-1]+4500];pa=l.get('pause',.7) if i<len(LN)-1 else (1.6 if SIGN else 3.1)
        T.append((t,t+len(a)/sr));seg+=[a,np.zeros(int(pa*sr))];t+=len(a)/sr+pa
    a=np.concatenate(seg);a=sosfilt(butter(2,70,'high',fs=sr,output='sos'),a);lo=sosfilt(butter(1,200,fs=sr,output='sos'),a);hi=sosfilt(butter(1,5500,'high',fs=sr,output='sos'),a);a=a+.5*lo+.2*hi;a/=abs(a).max()
    e=np.sqrt(np.convolve(a*a,np.ones(1200)/1200,'same'))+1e-4;a*=np.minimum(1,(.16/e)**.4);a=np.tanh(1.4*a)/np.tanh(1.4);a=a+.08*fftconvolve(a,ir)[:len(a)];v=a/abs(a).max();D=len(v)/sr;json.dump({'T':T,'end':D},open('t.json','w'))
    # music: slow pads and felt piano, quiet under the voice. ST['music'] = am | dm | em | cm | fmaj
    CH={'am':[(45,52,57,60,64),(41,53,57,60,65),(48,52,55,60,64),(43,50,55,59,62)],'dm':[(38,50,57,62,65),(46,53,58,62,65),(41,53,57,60,65),(45,52,57,61,64)],'em':[(40,52,55,59,64),(48,52,55,60,64),(43,50,55,59,62),(47,54,57,59,63)],'cm':[(36,51,55,60,63),(44,51,56,60,63),(39,51,55,58,63),(43,50,55,59,62)],'fmaj':[(41,53,57,60,65),(38,50,57,62,65),(46,53,58,62,65),(48,52,55,60,64)]}[ST.get('music','am')]
    N=len(v);tt=np.arange(N)/sr;hz=lambda m:440*2**((m-69)/12);L=np.zeros(N);R=np.zeros(N);rr=random.Random(ST.get('title','x'))
    def key(m,a,q):
        k0=int(a*sr);n=min(int(4.5*sr),N-k0)
        if n<=0 or k0<0: return
        uu=np.arange(n)/sr;x=sum(g*np.sin(2*np.pi*hz(m)*h*uu)*np.exp(-uu*(1.1+.8*h)) for h,g in((1,1),(2,.34),(3,.1),(4,.04)))*(1-np.exp(-uu*160));L[k0:k0+n]+=x*.15*(1-q);R[k0:k0+n]+=x*.15*q
    for i in range(int(D//5)+1):
        s0=i*5;env=(np.clip((tt-s0+1.2)/2.2,0,1)*np.clip((s0+6.4-tt)/2.4,0,1))**1.5;ch=CH[i%4]
        for m in ch:
            for d,o in((-.4,L),(.4,R)): w=hz(m)+d*.35;o+=env*(np.sin(2*np.pi*w*tt+m)+.28*np.sin(4*np.pi*w*tt)+.1*np.sin(6*np.pi*w*tt))*(.05 if m>50 else .085)
        for j in range(2): key(rr.choice(ch[2:])+12,s0+.4+j*2.3,.35+.3*j)
    key(CH[0][2]+24,D-2.6,.5);ir=rg.normal(0,1,(int(2.8*sr),2))*np.exp(-np.arange(int(2.8*sr))/sr*2.1)[:,None];ir/=np.sqrt((ir**2).sum(0));m=np.stack([L,R],1);m=m*.7+.45*np.stack([fftconvolve(m[:,c],ir[:,c])[:N] for c in(0,1)],1);m=sosfilt(butter(2,3800,fs=sr,output='sos'),m,axis=0)
    e=np.convolve(abs(v),np.ones(12000)/12000,'same');duck=1-.45*np.clip(e/.06,0,1);m/=abs(m).max();x=v[:,None]*.8+.035*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)+m*.30*duck[:,None];x*=(np.clip((D-tt)/1.6,0,1)*np.clip(tt/.05,0,1))[:,None];sf.write('mix.wav',x/abs(x).max()*.89,sr);print('length %.1f s'%D)
def load():
    global T,END,CUT,CH_,AT
    j=json.load(open('t.json'));T=j['T'];END=j['end'];CUT=[];n=0
    for s in ST['scenes']: CUT.append(0 if n==0 else max(0,T[n][0]-({'final':.7,'sign':.75}.get(s['type'],.36))));n+=len(s['lines'])
    CUT.append(END+1);CH_=[]
    for (a,b),(_,l) in zip(T,LN):
        cp=l['cap'];n=[sum(len(r.replace('*','')) for r in ch) for ch in cp];tot=sum(n);p=0
        for ch,m in zip(cp,n): CH_.append([a+(b-a)*p/tot,a+(b-a)*(p+m)/tot,ch]);p+=m
    for i in range(len(CH_)-1): CH_[i].append(min(CH_[i+1][0]-.04,CH_[i][1]+.9))
    CH_[-1].append(END+1);AT=[];n=0
    if SIGN: CH_=[x for x in CH_ if x[0]<T[-3][0]-.01];CH_[-1][3]=CUT[-2]+.1
    for i,s in enumerate(ST['scenes']): AT.append(lambda q,n=n,k=len(s['lines']),z=CUT[i]:(T[n+k-1][1] if q==-1 else T[n+min(q,k-1)][0])-z);n+=len(s['lines'])
def caption(c,t):
    fin=CUT[-3] if SIGN else CUT[-2]
    for i,(a,b,rows,off) in enumerate(CH_):
        if t<a-.12 or t>off+.22: continue
        last=a>=fin;size=(100 if last else (112 if i==0 else 92));lh=size*1.12;out=1-ss(off,off+.22,t);y0=(750 if last else 1330)-lh*(len(rows)-1)/2;tot=sum(len(r) for r in rows);p=0;c.select_font_face('Wise Cor')
        for k,r in enumerate(rows):
            c.set_font_size(size);ws=r.split(' ');sp=size*.25;wid=[c.text_extents(w.replace('*',''))[4] for w in ws];full=sum(wid)+sp*(len(ws)-1);sc=min(1,860/full);c.set_font_size(size*sc);x=520-full*sc/2
            for w,wd in zip(ws,wid):
                tw=a+(b-a)*p/tot*.92;al=(1 if i==0 else ss(tw-.12,tw+.22,t))*out;p+=len(w)+1;am=w.startswith('*');q=w.replace('*','');y=y0+k*lh+(1-al)*8
                c.set_source_rgba(0,0,0,.55*al);c.move_to(x+2,y+4);c.show_text(q);c.set_source_rgba(*(AM if am else CW),al);c.move_to(x,y);c.show_text(q);x+=(wd+sp)*sc
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.5*np.clip((((xx-540)/760)**2+((yy-900)/1250)**2),0,1)**1.4;VG=cv2.merge([VG]*3).astype(np.float32)
rg=np.random.default_rng(1);GR=[cv2.resize(rg.normal(0,7.5,(H//2+20,W//2+20)).astype(np.float32),(W+40,H+40),interpolation=cv2.INTER_CUBIC) for _ in range(5)]

def layer(k,t):
    sc=ST['scenes'][k];s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);SC[sc['type']](c,t-CUT[k],t,sc.get('p',{}),AT[k])
    if sc.get('source'): txt(c,sc['source'],520,1575,33,(.80,.79,.78),.85*ss(.7,1.5,t-CUT[k]),'Wise Serif')
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3].copy()
    if sc['type'] not in('final','sign'): z=1+.011*max(0,t-CUT[k])+(.13*(1-min(1,t/1.1))**3+.05*ss(.6,3.2,t) if k==0 else 0);   # the opening pulls you in
    if sc['type'] not in('final','sign'):a=cv2.warpAffine(a,np.float32([[z,0,540*(1-z)],[0,z,760*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
    return a
def frame(n):
    t=n/FPS;k=max(i for i in range(len(ST['scenes'])) if t>=CUT[i]);a=layer(k,t)
    xf=.8 if ST['scenes'][k]['type']=='sign' else .4
    if k and t-CUT[k]<xf: u=ss(0,xf,t-CUT[k]);a=cv2.addWeighted(layer(k-1,t),1-u,a,u,0)
    f=a.astype(np.float32)*VG;g=GR[n%5];o=(n*13)%40;f+=g[o:o+H,(o*3)%40:(o*3)%40+W,None];f=np.clip(f,0,255).astype(np.uint8);b=np.dstack([f,np.full((H,W),255,np.uint8)]);s=C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_RGB24,W,H);c=C.Context(s)
    if ST['scenes'][k]['type'] not in('final','sign'): g=C.LinearGradient(0,1080,0,1500);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.5,0,0,0,.42);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.rectangle(0,1080,W,420);c.fill()
    caption(c,t);r=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3].copy();fd=1-ss(END-.7,END-.05,t);return (r*fd).astype(np.uint8) if fd<1 else r
def part(a,b,out):
    p=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','ultrafast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(np.ascontiguousarray(frame(n)).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    m=sys.argv[1] if len(sys.argv)>1 else 'stills'
    if m=='voice': voice()
    elif m=='stills':
        load();ts=[float(x) for x in sys.argv[2:]] or [0.0]+[t0+(t1-t0)*.8 for t0,t1 in T];q=[cv2.resize(frame(min(int(x*30),int(END*30)-1)),(324,576),interpolation=cv2.INTER_AREA) for x in ts]
        while len(q)%5: q.append(q[0]*0)
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(q[i:i+5]) for i in range(0,len(q),5)]));print('sheet.jpg',len(ts),'frames')
    elif m=='part': load();part(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif m=='full':
        load();N=int(END*30);k=max(1,os.cpu_count() or 2);e=[N*i//k for i in range(k+1)];ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'part',str(e[i]),str(e[i+1]),f'p{i}.mp4']) for i in range(k)]
        assert all(p.wait()==0 for p in ps);open('l.txt','w').write(''.join(f'file p{i}.mp4\n' for i in range(k)));out=sys.argv[2] if len(sys.argv)>2 else 'out.mp4'
        subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-i','l.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','24','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],check=True)
        for i in range(k): os.remove(f'p{i}.mp4')
        print(out,'%.1f s'%END)
