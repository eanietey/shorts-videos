# film 007: someone you barely know
def O(c,col=(1,1,1),w=5): c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INKL);c.set_line_width(w);c.set_line_join(1);c.stroke()
def ln(c,p,w=5,col=INKL): c.new_path();[c.line_to(*z) for z in p];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
def say(c,x,y,rows,size,u,q,out=1,tail=0,col=(1,1,1)):
    if u>q-.05 and out>0: bubble(c,x,y,rows,size,(1,.97,.95) if col!=ROSE else GOLD,PLUM,out,tail,s=back(q,q+.35,u))
def h_laps(c,u,t,at,d):   # wide awake, and he keeps running laps around her head
    k=at(1);floor(c,GY);moon(c,930,640,44);H_=780;X=520;fr=ss(k+.6,k+1.3,u)
    c.save();rr(c,250,850,540,GY-856,40);O(c,PALE,6);c.restore();rr(c,330,960,380,190,60);O(c,(1,1,1),6)
    wv=u*3.1+.6;ex,ey=X,905;hx=lambda q:(ex+270*math.cos(q),ey+52*math.sin(q))
    def mini():
        x,y=hx(wv);d_=-1 if math.sin(wv)>0 else 1;st=math.sin(u*19)*.13;s=1+.18*math.sin(wv);h=262*s;gy=y+96;person(c,x,gy-6*abs(math.sin(u*19)),h,B,t,look=.8*d_,smile=.55,lean=.12*d_,fl=-st,fr=st,hl=(-.10*math.cos(u*19),.22),hr=(.10*math.cos(u*19),.22),shadow=0)
    def ring(b):
        c.new_path()
        for i in range(31): q=(math.pi if b else 0)+i/30*math.pi;x,y=hx(q);(c.line_to if i else c.move_to)(x,y+94)
        c.set_line_width(4);c.set_source_rgba(*DEEP,.45);c.set_dash([14,14],-u*90);c.stroke();c.set_dash([])
    ring(1)
    if math.sin(wv)<=0: mini()
    ea=wv%6.283;lk=math.cos(wv);c.save();c.rectangle(0,0,1080,1290);c.clip();c.new_path();a=person(c,X,GY+170,H_,A,t,look=.85*lk,lookv=.25*math.sin(wv)+.05,smile=mix(-.12,.12,fr),brow=.5,blush=.6,hl=(-.09,.30),hr=(.09,.30),glowh=.7,shadow=0);c.restore();c.new_path()
    ring(0)
    if math.sin(wv)>0: mini()
    c.save();c.new_path();c.move_to(196,1250);c.curve_to(330,1200,440,1236,540,1222);c.curve_to(660,1206,760,1238,884,1250);c.line_to(884,GY-2);c.line_to(196,GY-2);c.close_path();O(c,ROSE,6);c.restore()
    for i in range(5): heart(c,280+i*130,1320+(i%2)*22,15,(1,1,1))
    rr(c,905,1130,150,GY-1132,10);O(c,(1,1,1),5);rr(c,930,1052,100,78,12);O(c,(1,1,1),5);txt(c,'3:07',980,1104,40,PLUM,1,'Uns Sans')
def tv(c,x,y,w,h,draw):
    ln(c,[(x-60,y-h/2-70),(x,y-h/2),(x+70,y-h/2-84)],7);rr(c,x-w/2,y-h/2,w,h,40);O(c,(1,1,1),8);rr(c,x-w/2+26,y-h/2+26,w-52,h-52,24);O(c,(1,1,1),5);c.save();rr(c,x-w/2+29,y-h/2+29,w-58,h-58,22);c.clip();draw();c.restore();c.new_path()
def replay(c,u,t,at,d):
    floor(c,GY);k=at(1);a=P_(c,195,600,A,t,sit=0,look=.8,smile=mix(.1,.5,ss(k,k+1,u)),blush=.6,glowh=.6,hl=(-.05,.33),hr=(.05,.33));n=int(u/1.35);v=(u%1.35)/1.35;ch=ss(k,k+.3,u)*min(3,1+(u-k)/.8)
    def scr():
        c.save();c.translate(640,1270);c.scale(.58,.58);c.translate(0,-GY+0);gl=int(ch);b=person(c,60,GY,640,B,0,look=-.7,smile=mix(.2,.62,ss(.2,.6,v)),blush=.3+.25*ch,hl=(-.05,.33),hr=mix((.05,.33),(.15,-.10+.03*math.sin(v*25)),ss(.1,.4,v)),br=1,shadow=0)
        hx,hy,r=b['head'][0],b['head'][1],b['r']
        if ch>.6:
            for q in(-1,1): c.arc(hx-22+q*32,hy+2,27,0,7);c.set_source_rgb(*INKL);c.fill()   # sunglasses
            ln(c,[(hx-60,hy-4),(hx+20,hy-4)],7)
        if ch>1.6:
            c.new_path();c.move_to(hx-70,hy-r*.98);[c.line_to(hx-70+i*35,hy-r*.98-(70 if i%2 else 26)) for i in range(5)];c.line_to(hx+70,hy-r*.98);c.close_path();O(c,ROSE,6)   # a crown
        if ch>2.4:
            for i in range(7): an=i*.9+t;x_,y_=hx+math.cos(an)*r*2.0,hy+math.sin(an)*r*1.8;ln(c,[(x_-14,y_),(x_+14,y_)],6,DEEP);ln(c,[(x_,y_-14),(x_,y_+14)],6,DEEP)
        c.restore()
    tv(c,650,980,600,500,scr);ln(c,[(480,1232),(440,GY)],10);ln(c,[(820,1232),(860,GY)],10)
    rr(c,430,768,190,56,16);O(c,ROSE,4);txt(c,'replay '+str(41+n),525,807,36,PLUM,1,'Uns Sans')
    c.save();c.translate(870,1170);c.rotate(-u*4.65);c.new_path();c.arc(0,0,24,.5,5.6);c.set_line_width(7);c.set_source_rgb(*INKL);c.stroke();q=(24*math.cos(.5),24*math.sin(.5));c.new_path();c.move_to(q[0]-16,q[1]-2);c.line_to(q[0]+10,q[1]-14);c.line_to(q[0]+8,q[1]+14);c.close_path();c.fill();c.restore()
def busleaves(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);go=ss(k+1.5,k+2.6,u);inn=ss(k+.9,k+1.5,u);H_=600;bx=mix(mix(1500,770,inn),-1000,go*go)
    ln(c,[(120,GY),(120,760)],10);c.arc(120,740,46,0,7);O(c,ROSE,6);txt(c,'BUS',120,752,34,PLUM,1,'Uns Sans')
    if u<k+1.6: b=P_(c,720,H_,B,t,look=-.8,smile=mix(.1,.6,ss(k,k+.4,u)),blush=.5,glowh=.5,hr=(.05,.33))
    a=P_(c,300,H_,A,t,look=.75 if go<.4 else mix(-.7,.2,ss(l-.4,l+.3,u)),lookv=.6*ss(l,l+.5,u)*(1-ss(m,m+.6,u)),smile=mix(mix(.4,-.05,go),.1,ss(l,l+.6,u)),brow=.5*go,blush=.5,glowh=.6,hr=mix(mix((.05,.33),(.14,.0),ss(k+.1,k+.5,u)*(1-go)),(.13,.20),ss(l,l+.5,u)),br=1)
    if 0<inn and go<1:
        c.save();c.translate(bx,GY-20);rr(c,-420,-440,840,400,50);O(c,ROSE,8)
        for i in range(4): rr(c,-372+i*196,-396,160,150,18);O(c,(1,1,1),6)
        if u>k+1.55: c.save();c.rectangle(-176,-396,160,150);c.clip();person(c,-96,250,600,B,t,look=.6,smile=.5,shadow=0);c.restore();c.new_path()
        for q in(-250,250): c.arc(q,-34,58,0,7);O(c,INKL,4);c.arc(q,-34,22,0,7);O(c,(1,1,1),4)
        c.restore()
    e=ss(l-.05,l+.5,u)
    if e>0:   # the book of what happens next
        X,Y=720,980;c.save();c.translate(X,Y+60*(1-e));c.push_group()
        for q in(-1,1): c.new_path();c.move_to(0,-190);c.curve_to(q*90,-235,q*210,-225,q*270,-200);c.line_to(q*270,190);c.curve_to(q*210,165,q*90,155,0,200);c.close_path();O(c,(1,1,1),7)
        T=[(-1,'they'),(-1,'smiled.'),(-1,'the bus'),(-1,'came.')]
        for i,(q,s) in enumerate(T): txt(c,s,-140,-120+i*72,46,PLUM,1,'Uns Ital')
        N=['and then','we met','again…']
        for i,s in enumerate(N): a_=ss(l+.6+i*.55,l+1.0+i*.55,u)*(1-ss(m-.1,m+.3,u));txt(c,s,138,-120+i*72,46,DEEP,a_,'Uns Ital')
        a2=ss(m+.2,m+.7,u);txt(c,'the end?',138,-10,58,DEEP,a2,'Uns Ital')
        if u<m: i=min(2,int(max(0,u-l-.6)/.55));px,py=80+90*((max(0,u-l-.6)%.55)/.55),-130+i*72;c.save();c.translate(px+50,py);c.rotate(.6);rr(c,-9,-110,18,96,4);O(c,ROSE,4);c.new_path();c.move_to(-9,-14);c.line_to(9,-14);c.line_to(0,8);c.close_path();O(c,(1,1,1),4);c.restore()
        c.restore() if 0 else None;c.pop_group_to_source();c.paint_with_alpha(e);c.restore()
def drawin(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;p=ss(k+1.2,k+3.2,u);X=700;hx,hy,r=X,GY-.863*H_,.118*H_
    def ghost(a_):   # only a dotted line where a person should be
        c.set_dash([15,13],0);c.set_line_width(7);c.set_line_cap(1);c.set_source_rgba(*SOFT,a_);c.new_path();c.arc(hx,hy,r,0,7);c.stroke();S=GY-.70*H_;Q_=GY-.405*H_
        for q in([(X,S),(X,Q_),(X-28,GY)],[(X,Q_),(X+28,GY)],[(X,S),(X-55,Q_)],[(X,S),(X+55,Q_)]): c.new_path();[c.line_to(*z) for z in q];c.stroke()
        c.set_dash([])
    ghost(1);y0=mix(GY+10,hy-r*1.5,p)
    if p>0: c.save();c.rectangle(X-260,y0,520,GY+20-y0);c.clip();person(c,X,GY,H_,B,t,look=-.7,smile=.6,blush=.8,glowh=1);c.restore();c.new_path()
    ph=(X+92*math.sin(u*9),y0) if 0<p<1 else (520,1010);a=P_(c,mix(230,390,ss(k+.8,k+1.3,u)*(1-ss(l-.3,l+.2,u))),H_,A,t,look=.8,lookv=mix(.4,-.2,p),smile=mix(.05,.5,p),blush=.5,glowh=.5,hr=(.20,mix(.27,.0,p)) if k+.6<u<l else (.05,.33),br=1)
    if k+.6<u<l: x,y=a['hand'];c.save();c.translate(x,y);c.rotate(.9);rr(c,-9,-104,18,92,4);O(c,ROSE,4);c.new_path();c.move_to(-9,-104);c.line_to(0,-128);c.line_to(9,-104);c.close_path();O(c,(1,1,1),4);c.restore()
    for i,(s,x,y) in enumerate((('kind',910,740),('funny',930,900),('free on Friday',888,1052))):
        q=l+(0,.65,1.6)[i]
        if u>q: bubble(c,x,y,[s],42,GOLD,PLUM,1,-40,s=back(q,q+.35,u))
    if u<k+1.2:
        for i,s in enumerate(('?','?','?')): txt(c,s,X+(-150,150,130)[i],(790,740,1000)[i]+8*math.sin(t*2+i),84,DEEP,ss(.3+i*.2,.6+i*.2,u)*(1-ss(k+.9,k+1.2,u)),'Uns Ital')
def daisy(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;X,Y=690,860;fall=max(0,u-.5)/.72;n=9;maybe=ss(l+1.4,l+1.9,u)
    a=P_(c,250,H_,A,t,look=.8,lookv=-.05,smile=mix(.1,-.1,maybe),brow=.6,blush=.5,glowh=.5,lids=.5*maybe,hr=(.19,.16+.03*max(0,math.sin(u*8.7))*(fall<n-1)),br=1)
    ln(c,[(X,Y),(X+14,1100),(X-6,GY)],12);c.new_path();cr_=[(X+8,1190),(X+90,1130),(X+140,1150),(X+80,1210)];c.move_to(*cr_[0]);c.curve_to(*cr_[1],*cr_[2],*cr_[2]);c.curve_to(*cr_[3],*cr_[3],*cr_[0]);c.close_path();O(c,PALE,5)
    for i in range(n):
        an=i/n*6.2832-1.2;f=fall-i;yes=i%2==0
        if i==n-1: f=0
        if f<=0: x,y,r_=X+math.cos(an)*98,Y+math.sin(an)*98,an;o=1
        else: v=min(1,f/1.9);x,y,r_=X+math.cos(an)*98+60*math.sin(f*3+i)-60*v,Y+math.sin(an)*98+(GY-24-Y-math.sin(an)*98)*v*v,an+f*1.6*(v<1)+0;o=1
        c.save();c.translate(x,y);c.rotate(r_);c.scale(1.9,1);c.new_path();c.arc(0,0,33,0,7);c.restore();O(c,ROSE if yes else (1,1,1),5)
    c.arc(X,Y,50,0,7);O(c,(1,1,1),6);j=int(fall) if fall<n-1 else 0;w='maybe' if fall>=n-1 or maybe>.5 else ('yes' if j%2==0 else 'no');txt(c,w,X,Y+11,34 if w!='maybe' else 29,PLUM,1,'Uns Sans')
    for i,(s,q) in enumerate((('they do',.8),('they don’t',1.5))):
        pass
def window(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=650;o=ss(.7,1.5,u);m=ss(l+.8,l+1.8,u);w=ss(k,k+.6,u)
    a=P_(c,240,H_,A,t,look=.8,smile=mix(mix(.0,.4,o),.62,w),blush=.6*o,glowh=.3+.7*w,hl=(-.05,.33),hr=mix((.05,.33),(.13,.02+.02*math.sin(t*4)),m),br=1)
    # a mirror, first with him in it, then with her
    X,Y=720,980;c.save();c.translate(X,Y);c.scale(1,1.45);c.new_path();c.arc(0,0,225,0,7);c.restore();O(c,ROSE,9);c.save();c.translate(X,Y);c.scale(1,1.45);c.new_path();c.arc(0,0,198,0,7);c.restore();O(c,(1,1,1),6);ln(c,[(X-130,GY),(X-90,1262)],11);ln(c,[(X+130,GY),(X+90,1262)],11)
    c.save();c.save();c.translate(X,Y);c.scale(1,1.45);c.new_path();c.arc(0,0,194,0,7);c.restore();c.clip()
    if m<1: c.push_group();P_(c,X-420*0+0,H_,B,t,look=-.7,smile=.5,blush=.4,shadow=0);c.pop_group_to_source();c.paint_with_alpha(1-m)
    if m>0:
        c.push_group();P_(c,X,H_,A,t,look=-.7,smile=.65,blush=.8,glowh=1,hl=(-.13,.02+.02*math.sin(t*4)),bl=-1,shadow=0)
        for i in range(6): an=i*1.05+t*.5;x,y=X+math.cos(an)*140,830+math.sin(an)*110;ln(c,[(x-10,y),(x+10,y)],5,DEEP);ln(c,[(x,y-10),(x,y+10)],5,DEEP)
        c.pop_group_to_source();c.paint_with_alpha(m)
    for i in(0,1): ln(c,[(X+60+i*46,730+i*6),(X+130+i*30,820+i*20)],5,PALE)
    c.restore();c.new_path()
    for i,s in enumerate(('funny','noticed','new')):
        q=k+(0.55,1.35,1.95)[i]
        if u>q and m<1: bubble(c,(140,330,436)[i],(690,612,700)[i],[s],44,GOLD if i==1 else CREAM,PLUM,1-m,20,s=back(q,q+.35,u))
def realone(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=650;q=l+1.55;tip=ss(q,q+.55,u);g=ss(m,m+.8,u)
    a=P_(c,250,H_,A,t,look=.8,smile=mix(.1,.62,ss(q+.5,q+1.1,u)),brow=.4*(1-tip),blush=.4+.4*g,glowh=.4+.6*g,hr=mix((.05,.33),(.14,.02),ss(k+.2,k+.8,u)*(1-ss(l+1.2,l+1.6,u))),br=1)
    if tip>0: b=P_(c,800,H_,B,t,look=-.8,smile=mix(.2,.6,g),blush=.75,glowh=.4+.6*g,hl=(-.05,.33),hr=mix((.05,.33),(.10,-.03),ss(q+.4,q+.8,u)*(1-g)),br=1,brow=.5*(1-g))
    if tip<1:   # the one she drew: a cardboard hero that falls over
        c.save();c.translate(800,GY);c.scale(1,max(.02,1-tip));w=170;c.new_path();rr(c,-w,-.99*H_-60,2*w,.99*H_+58,30);O(c,ROSE,7);person(c,0,-14,H_*.92,B,0,look=-.6,smile=.62,blush=.6,shadow=0);y=-.92*H_*.985
        c.new_path();c.move_to(-60,y+8);[c.line_to(-60+i*30,y+8-(54 if i%2 else 22)) for i in range(5)];c.line_to(60,y+8);c.close_path();O(c,(1,1,1),5);c.restore()
    if l<u<q+.1: bubble(c,420,720,['how was your','Tuesday?'],50,CREAM,PLUM,1-ss(q-.15,q+.1,u),-90,s=back(l,l+.4,u))
    if u>q+.7: bubble(c,665,705,['honestly?','I lost my keys'],48,GOLD,PLUM,1-ss(m+1.1,m+1.4,u),70,s=back(q+.7,q+1.1,u))
    if g>0: thread(c,a['heart'],b['heart'],70,g,t,n=g)
    e=ss(m+1.2,m+1.7,u)
    if e>0: heart(c,525,800,70*e*(1+.05*math.sin(t*5)),ROSE,e)
for _n in 'h_laps replay busleaves drawin daisy window realone'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
