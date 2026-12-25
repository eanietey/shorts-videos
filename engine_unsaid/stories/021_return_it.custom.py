# film 021: you can return it
def O(c,col=(1,1,1),w=5): c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INKL);c.set_line_width(w);c.set_line_join(1);c.stroke()
def ln(c,p,w=5,col=INKL): c.new_path();[c.line_to(*z) for z in p];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.stroke()
def say(c,x,y,rows,size,u,q,out=1,tail=0,col=(1,1,1)):
    if u>q-.05 and out>0: bubble(c,x,y,rows,size,(1,.97,.95) if col!=ROSE else GOLD,PLUM,out,tail,s=back(q,q+.35,u))
def band(c,p,w,col=ROSE): ln(c,p,w+10,INKL);ln(c,p,w,col)   # a strip of cloth with an ink edge
def curve(p,q,sag,n=16,wob=0,t=0): return [(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n+sag*4*(i/n)*(1-i/n)+wob*math.sin(i*.8+t*5)*math.sin(i/n*3.14)) for i in range(n+1)]
def rays(c,x,y,r0,r1,n,e,col=DEEP,w=7,a0=-3.0,a1=-.14):
    if e<=0.02: return
    for i in range(n): an=a0+(a1-a0)*i/(n-1);ln(c,[(x+math.cos(an)*r0,y+math.sin(an)*r0),(x+math.cos(an)*(r0+(r1-r0)*e),y+math.sin(an)*(r0+(r1-r0)*e))],w,col)

def box(c,x,y,w,h,lid=0,rot=0,open_=0):   # x,y = middle of the bottom
    c.save();c.translate(x,y);c.rotate(rot);rr(c,-w/2,-h,w,h,8);O(c,(1,1,1),6);c.rectangle(-w*.09,-h,w*.18,h);O(c,ROSE,4.5)
    if not open_:
        c.save();c.translate(0,-h-lid);c.rotate(.10*min(1,lid/30));rr(c,-w*.56,-h*.26,w*1.12,h*.28,7);O(c,ROSE,6)
        for q in(-1,1): c.save();c.translate(q*w*.14,-h*.36);c.rotate(q*.5);c.scale(1.5,1);c.new_path();c.arc(0,0,w*.085,0,7);c.restore();O(c,(1,1,1),5)
        c.restore()
    c.restore()
def jumper(c,x,y,s,face=0,col=ROSE):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();[c.line_to(*z) for z in((-34,-70),(-66,-60),(-112,34),(-78,50),(-54,4),(-54,76),(54,76),(54,4),(78,50),(112,34),(66,-60),(34,-70))];c.curve_to(20,-50,-20,-50,-34,-70);c.close_path();O(c,col,6/s if s<1 else 6);ln(c,[(-54,60),(54,60)],4);heart(c,0,8,26,(1,1,1) if col==ROSE else ROSE);c.restore()
def wearj(c,o,h):   # the jumper, worn: drawn over the body
    x,y=o['sh'];R_=[(.022,-.022),(.060,.012),(.112,.165),(.066,.186),(.050,.10),(.052,.29)];c.new_path();[c.line_to(x+p*h,y+q*h) for p,q in R_];[c.line_to(x-p*h,y+q*h) for p,q in R_[::-1]];c.close_path();O(c,ROSE,6);ln(c,[(x-.05*h,y+.265*h),(x+.05*h,y+.265*h)],4);heart(c,x,y+.12*h,.04*h,(1,1,1))
def h_return(c,u,t,at,d):   # she holds it out and cannot quite let go
    floor(c,GY);k=at(1);H_=630;m=ss(1.35,1.75,u);tr=math.sin(t*32)*5*(1-ss(k+3,k+3.4,u)*.4);l=k+3.3;pk=ss(l,l+.35,u);pull=ss(k+.2,k+1.6,u)
    a=P_(c,255,H_,A,t,look=.85,lookv=-.05,smile=mix(.40,-.10,ss(.6,1.3,u))+.05*math.sin(t*7),brow=.9,blush=.9,glowh=1,hl=(.10,.19),hr=(.19,.19),bl=1,br=1,lean=.03,tilt=.0)
    b=P_(c,835,H_,B,t,look=-.8,lookv=.25,smile=mix(.45,.15,pk),mouth_o=.8*pk,brow=.5*pk,blush=.35,glowh=.4,hl=mix((-.20,.17),(-.17,.02),pull*(1-pk)),bl=-1)
    bx,by=492+tr,1128;box(c,bx,by,230,190,48*pk+3*abs(math.sin(t*14)))
    if pull>0 and pk<1:   # a ribbon end on its way out
        band(c,curve((bx+30,by-250),b['handl'],36,14,8,t),8)
    if pk>0:   # somebody is in there
        c.new_path();c.arc(*a['hand'],13,0,7);c.set_source_rgb(*INKL);c.fill();rr(c,bx-92,by-190-40*pk,184,42*pk+4,4);c.set_source_rgb(*INKL);c.fill()
        for q in(-1,1): c.new_path();c.arc(bx+q*24,by-190-18*pk,12*pk,0,7);c.set_source_rgb(1,1,1);c.fill()
    for q in(0,1): e=((u*1.2)+q/2)%1;x=a['head'][0]-92-22*e;y=a['head'][1]-30+50*e;c.new_path();c.arc(x,y,7*(1-e*.4),0,7);c.set_source_rgba(*SOFT,math.sin(e*3.14));c.fill()
    out=1-ss(k-.25,k,u)
    if m<1: bubble(c,330,735,['you can return it'],46,(1,.97,.95),PLUM,(1-m)*out,-60)
    if m>0 and out>0: heart(c,560,770+4*math.sin(t*4),200*back(1.35,1.85,u)*(1+.04*math.sin(t*9)),ROSE,out);txt(c,'please',560,750+4*math.sin(t*4),46,PLUM,m*out,'Uns Ital');txt(c,'love it',560,800+4*math.sin(t*4),46,PLUM,m*out,'Uns Ital')
def cactus(c,x,y,s,rude=0):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-26,-86,52,70,26);O(c,(1,1,1),6);rr(c,-52,-70,20,34,10);O(c,(1,1,1),5);rr(c,32,-80,20,36,10);O(c,(1,1,1),5)
    for z in((-10,-66),(8,-54),(-6,-40)): ln(c,[z,(z[0]+5,z[1]-8)],3.5)
    c.new_path();c.arc(0,-90,9,0,7);O(c,ROSE,4);c.new_path();c.move_to(-36,-30);c.line_to(36,-30);c.line_to(26,0);c.line_to(-26,0);c.close_path();O(c,ROSE,6);c.restore()
def candle(c,x,y,s,t): c.save();c.translate(x,y);c.scale(s,s);rr(c,-26,-66,52,66,6);O(c,(1,1,1),6);ln(c,[(0,-66),(0,-76)],4);c.new_path();c.move_to(0,-104-3*math.sin(t*8));c.curve_to(15,-86,10,-74,0,-74);c.curve_to(-10,-74,-15,-86,0,-104-3*math.sin(t*8));c.close_path();O(c,ROSE,4);c.restore()
def socks(c,x,y,s):
    for q in(0,1): c.save();c.translate(x-22+q*34,y-q*4);c.scale(s,s);c.new_path();c.move_to(-14,-84);c.line_to(16,-84);c.line_to(16,-34);c.curve_to(20,-24,46,-22,44,-8);c.curve_to(42,2,10,2,-6,-2);c.curve_to(-18,-6,-14,-30,-14,-34);c.close_path();O(c,ROSE if q else (1,1,1),6);ln(c,[(-14,-70),(16,-70)],4);c.restore()
def book(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);rr(c,-34,-92,68,92,5);O(c,ROSE,6);ln(c,[(-22,-92),(-22,0)],4);heart(c,8,-48,15,(1,1,1));c.restore()
def pot(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);c.save();c.translate(0,-36);c.scale(1.2,1);c.new_path();c.arc(0,0,36,0,7);c.restore();O(c,(1,1,1),6);ln(c,[(42,-32),(66,-58)],9);c.new_path();c.arc(-46,-36,20,1.6,4.7);c.set_line_width(8);c.set_source_rgb(*INKL);c.stroke();c.new_path();c.arc(0,-78,8,0,7);O(c,ROSE,4);c.restore()
def guess(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=640;sh_=ss(l-.2,l+.4,u);w=ss(m,m+.7,u)
    # him, as she imagines him: one hat after another
    X=770;h=mix(H_,H_,1);vis=1-sh_+w
    if vis>.02:
        c.push_group();b=P_(c,X,H_,B,t,look=-.5,smile=mix(.35,-.05,w),lookv=.0,brow=.5*w,hl=(-.05,.33));hx,hy,r=b['head'][0],b['head'][1],b['r'];i=int(max(0,u-.5)/.75)%3 if u<l else 2
        top=hy-r
        if i==0: c.new_path();c.move_to(hx-r*.95,top+34);c.curve_to(hx-r*.9,top-60,hx+r*.9,top-60,hx+r*.95,top+34);c.close_path();O(c,ROSE,6);rr(c,hx-r*1.05,top+18,r*2.1,28,12);O(c,(1,1,1),6);c.new_path();c.arc(hx,top-48,17,0,7);O(c,(1,1,1),5)
        elif i==1: c.save();c.translate(hx,top+22);c.scale(1,.22);c.new_path();c.arc(0,0,r*1.7,0,7);c.restore();O(c,(1,1,1),6);rr(c,hx-r*.8,top-54,r*1.6,74,22);O(c,(1,1,1),6);c.rectangle(hx-r*.8,top-4,r*1.6,20);O(c,ROSE,5)
        else: c.new_path();c.move_to(hx-52,top+16);c.line_to(hx,top-112);c.line_to(hx+52,top+16);c.close_path();O(c,ROSE,6);c.new_path();c.arc(hx,top-114,15,0,7);O(c,(1,1,1),5);[ln(c,[(hx-34+q*12,top-18-q*32),(hx+30-q*10,top-34-q*32)],4) for q in range(2)]
        for j in range(3): txt(c,'?',X+(-190,185,200)[j],(790,760,980)[j]+8*math.sin(t*2+j),84,DEEP,ss(.4+j*.25,.7+j*.25,u)*(1-w)+w*0,'Uns Ital')
        if w>0: cactus(c,X+100,b['sh'][1]+.33*H_+10,1.0)
        c.pop_group_to_source();c.paint_with_alpha(min(1,vis))
    if sh_>0 and w<1:   # an hour in the shop
        c.push_group()
        for j,y in enumerate((800,1010,1220)): ln(c,[(520,y),(1010,y)],12)
        ln(c,[(520,700),(520,GY)],12);ln(c,[(1010,700),(1010,GY)],12);j1,j2=l+1.95,l+2.75
        candle(c,620,794,1.15+.35*ss(j1,j1+.25,u)*(1-ss(j2,j2+.2,u)),t);book(c,765,794,1);pot(c,900,794,1)
        socks(c,620,1004,1);cactus(c,765+5*math.sin(t*20)*(u>j2+1),1004,1.1+.5*ss(j2,j2+.3,u));book(c,905,1004,1)
        pot(c,620,1214,1);candle(c,770,1214,1,t);socks(c,905,1214,1)
        c.new_path();c.arc(930,612,58,0,7);O(c,(1,1,1),6);an=u*3;ln(c,[(930,612),(930+math.sin(an)*40,612-math.cos(an)*40)],6);ln(c,[(930,612),(930+math.sin(an/12)*26,612-math.cos(an/12)*26)],7)
        c.pop_group_to_source();c.paint_with_alpha(sh_*(1-w))
    r_=ss(l+1.8,l+2.3,u)*(1-w)
    a=P_(c,260,H_,A,t,look=.8,lookv=mix(0,-.15,sh_),smile=mix(mix(.35,-.02,sh_),-.22,w),brow=.3+.6*max(sh_,w),blush=.5+.3*w,glowh=.6,hl=(-.055,.33),hr=mix(mix((.05,.33),(.14,.06),r_),(.07,-.04),0),br=1,tilt=.08*sh_*math.sin(t*1.6))
    if w>0: 
        for j in range(2): txt(c,'…',500,760,90,PLUM,w)
def oneface(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=640;tear=ss(k+.05,k+.9,u);mo=l+2.75;wr=ss(mo-.2,mo+.3,u);nice=ss(m,m+.4,u)
    hold=ss(k+.8,k+1.1,u)*(1-ss(l+2.4,l+2.9,u))
    b=P_(c,820,H_,B,t,look=-.8,lookv=.45*(1-wr),smile=mix(.05,mix(.25,.66,ss(mo+1,mo+1.6,u)),wr),blush=.3+.4*wr,glowh=.4+.6*wr,hl=mix(mix((-.15,.21),(-.21,.16),tear),(-.12,.33),wr),hr=mix(mix((-.08,.22),(-.03,.17),tear),(.12,.33),wr),bl=-1,br=-1)
    if wr<1:
        x,y=mix(b['sh'][0]-.115*H_,b['sh'][0]-.12*H_,tear),b['sh'][1]+.25*H_;c.push_group();rr(c,x-84,y-60,168,110,8);O(c,PALE,6);jumper(c,x,y-30-36*tear,.62*tear+.01)
        for q in(-1,1):   # paper, tearing in two
            c.save();c.translate(x+q*tear*74,y+8+tear*26);c.rotate(q*.5*tear);c.new_path();c.move_to(0,-70);[c.line_to(q*(8 if j%2 else -6),-70+j*20) for j in range(7)];c.line_to(q*88,52);c.line_to(q*88,-70);c.close_path();O(c,ROSE,6);[heart(c,q*46,-36+j*46,11,(1,1,1)) for j in range(2)];c.restore()
        c.pop_group_to_source();c.paint_with_alpha(1-wr)
        c.new_path();[ (c.arc(*b[z],13,0,7),c.set_source_rgb(*INKL),c.fill()) for z in('hand','handl')]
    if wr>0: c.push_group();wearj(c,b,H_);c.pop_group_to_source();c.paint_with_alpha(wr)
    a=P_(c,230,H_,A,t,look=.85,lookv=mix(.05,-.02,hold),smile=mix(mix(.2,.0,hold),.55,nice),brow=.95*max(.5,hold)*(1-nice),blush=.4+.6*hold,glowh=.5+.5*hold,lean=.07*(1-wr),tilt=.03,hl=mix((-.05,.33),(.012,.15),max(hold,.0)),hr=mix((.05,.33),(.028,.15),max(hold,0)),bl=1,br=-1)
    if hold>0:   # the whole world is this one second
        for q in range(12): an=q*math.pi/6+u*.4;ln(c,[(a['head'][0]+math.cos(an)*112,a['head'][1]+math.sin(an)*112),(a['head'][0]+math.cos(an)*126,a['head'][1]+math.sin(an)*126)],5,DEEP) if hold>.5 else None
    e=ss(l+.6,l+1.0,u)
    if e>0:   # her one dot, his three months
        y=632;x0=230;ln(c,[(x0,y),(mix(x0,960,ss(mo-.3,mo+1.4,u)),y)],5,SOFT);c.new_path();c.arc(x0,y,34*back(l+.6,l+1,u)+.1,0,7);O(c,ROSE,6);txt(c,'now',x0,y-52,42,PLUM,e,'Uns Sans')
        for j,s in enumerate(('Jan','Feb','Mar')):
            q=mo+.1+j*.45;z=back(q,q+.35,u)
            if u>q: c.save();c.translate(480+j*220,y);c.scale(z,z);rr(c,-62,-58,124,124,12);O(c,(1,1,1),6);rr(c,-62,-58,124,38,10);O(c,ROSE,5);txt(c,s,0,-29,30,PLUM,1,'Uns Sans');jumper(c,0,22,.40*(1+.15*(j==2)*nice));c.restore()
    say(c,560,900,['oh, nice'],50,u,m+.3,1-ss(m+2.2,m+2.5,u),60)
def inbox(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);dn=ss(l-.2,l+.4,u);shr=ss(l+1.6,l+2.8,u)*(1-ss(m+.9,m+1.7,u));bx=540;H_=640
    if dn<1:
        c.push_group();c.translate(0,0);c.rectangle(bx-140,1150,280,60);O(c,PALE,6)
        for i,(x,y,q,kd) in enumerate(((bx-20,560,.5,'h'),(bx-150,600,k+.35,'c'),(bx+140,600,k+1.75,'b'))):   # what really goes in
            v=(u-q)/1.0
            if 0<v<1:
                Y=mix(y,1190,v*v);s=back(q,q+.3,u);c.save();c.translate(mix(x,bx,v),Y);c.rotate((.3-.6*v)*(1 if i%2 else -1)*.6);c.scale(s,s)
                if kd=='h': heart(c,0,0,96,ROSE);heart(c,0,0,96,DEEP,1,7)
                elif kd=='c': rr(c,-66,-60,132,128,12);O(c,(1,1,1),6);rr(c,-66,-60,132,42,10);O(c,ROSE,5);txt(c,'June',0,-28,32,PLUM,1,'Uns Sans');txt(c,'“I’m always',0,14,20,PLUM,1,'Uns Sans');txt(c,'cold”',0,40,22,PLUM,1,'Uns Sans')
                else:
                    for j in range(4): X=-105+j*70;rr(c,X-28,-30+(j%2)*10,56,70,4);O(c,ROSE if j%2 else (1,1,1),5);c.new_path();c.arc(X,-30+(j%2)*10,13,3.14,6.28);c.set_line_width(5);c.set_source_rgb(*INKL);c.stroke()
                c.restore()
        rr(c,bx-140,1190,280,GY-1190,8);O(c,(1,1,1),7);c.rectangle(bx-22,1190,44,GY-1190);O(c,ROSE,5);c.pop_group_to_source();c.paint_with_alpha(1-dn)
        gl=ss(k+2.2,k+2.8,u)*(1-dn);gl>0 and heart(c,bx,1290,46*(1+.08*math.sin(t*6)),DEEP,gl)
    hh=mix(H_,300,shr)
    a=P_(c,250,hh,A,t,look=.85,lookv=mix(.25*(1-dn),-.55,shr),smile=mix(.45,-.25,max(shr,.7*ss(l,l+.8,u)*(1-ss(m+.9,m+1.7,u)))),brow=.9*dn*(1-ss(m+1,m+1.7,u)),blush=.6,glowh=mix(1,.3,shr),hl=(-.055,.33),hr=mix((.17,.12+.03*math.sin(t*4)),(.055,.33),dn),bl=1,br=1)
    if dn>0:
        x=mix(1250,790,dn);b=P_(c,x,H_,B,t,look=-.35,lookv=.35,smile=mix(.05,.5,ss(m+.9,m+1.6,u)),brow=.35*(1-ss(m+.9,m+1.6,u)),blush=.3,glowh=.5,hl=(-.135,.13),hr=(.135,.13),bl=-1,br=1)
        jumper(c,x,b['sh'][1]+.19*H_,1.12);[(c.new_path(),c.arc(*b[z],13,0,7),c.set_source_rgb(*INKL),c.fill()) for z in('hand','handl')]
        e=ss(l+2.4,l+2.7,u)*(1-ss(m-.1,m+.2,u));cloudt(c,330,850,360,130,e,CREAM,-.4);txt(c,'they hate me',330,868,48,PLUM,e,'Uns Sans')
        e=ss(m+.05,m+.4,u);cloudt(c,775,640,400,120,e,CREAM,.2);txt(c,'arms go… here?',775,657,46,PLUM,e,'Uns Sans')
DAD=dict(G(1));DAD['key']='g2'
def torch(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);m=at(3);H_=640;g=ss(k+1.7,k+2.4,u);on=ss(m-.1,m+.25,u);sp_=k+3.2;tu=ss(l+1.2,l+1.9,u)
    x=880;b=P_(c,x,H_,DAD,t,look=-.75,lookv=.1,smile=mix(-.02,.45,on),brow=.3,blush=.7*on,glowh=.3+.7*on,hl=mix(mix((-.055,.33),(-.20,.13),g),(-.055,.33),ss(l-.2,l+.4,u)),bl=-1,hr=(.055,.33))
    hx,hy,r=b['head'][0],b['head'][1],b['r'];gx=hx-20
    for q in(-1,1): c.new_path();c.arc(gx+q*27,hy+7,23,0,7);c.set_source_rgb(*INKL);c.set_line_width(5);c.stroke()   # glasses, a moustache, a flat cap
    ln(c,[(gx-4,hy+5),(gx+4,hy+5)],5);c.new_path();c.move_to(gx-2,hy+30);c.curve_to(gx-20,hy+22,gx-44,hy+32,gx-50,hy+46);c.curve_to(gx-30,hy+44,gx-14,hy+46,gx-2,hy+39);c.curve_to(gx+12,hy+46,gx+26,hy+44,gx+46,hy+46);c.curve_to(gx+40,hy+32,gx+16,hy+22,gx-2,hy+30);c.close_path();c.set_source_rgb(*SOFT);c.fill()
    c.new_path();c.move_to(hx-r*1.0,hy-r*.42);c.curve_to(hx-r*.9,hy-r*1.45,hx+r*.9,hy-r*1.45,hx+r*1.02,hy-r*.42);c.close_path();O(c,PALE,6);c.new_path();c.move_to(hx-r*.6,hy-r*.44);c.line_to(hx-r*1.55,hy-r*.30);c.curve_to(hx-r*1.5,hy-r*.58,hx-r*1.1,hy-r*.66,hx-r*.7,hy-r*.62);c.close_path();O(c,PALE,6)
    tk=ss(l-.2,l+.4,u)   # she takes it
    a=P_(c,240,H_,A,t,look=.8,lookv=mix(.1,-.3,on),smile=mix(.1,.62,max(.5*g,on)),brow=.6*on,blush=.3+.6*on,glowh=.3+.7*on,hr=mix((.05,.33),mix((.16,.16),(.13,.10),on),ss(k+2.2,k+2.8,u)),br=1)
    if g>0:
        p0=b['handl'];p1=(a['hand'][0]+10,a['hand'][1]);X,Y=mix(p0[0]-14,p1[0],tk),mix(p0[1],p1[1],tk);an=mix(math.pi,math.pi*2-1.02,tu);LX,LY=560,672
        if on>0:
            c.save();c.new_path();vx,vy=X+math.cos(an)*70,Y+math.sin(an)*70;c.move_to(vx,vy);c.line_to(LX-250,LY-30);c.line_to(LX+250,LY+60);c.close_path();c.set_source_rgba(*ROSE,.45*on);c.fill();c.restore();c.save();c.translate(LX,LY);c.scale(1,.40);c.new_path();c.arc(0,0,262,0,7);c.restore();O(c,ROSE,6);txt(c,'I love you',LX,LY+22,84,PLUM,on,'Uns Ital')
        c.save();c.translate(X,Y);c.rotate(an);c.scale(ss(0,1,g),ss(0,1,g));rr(c,-52,-17,96,34,8);O(c,(1,1,1),6);c.new_path();c.move_to(42,-17);c.line_to(72,-32);c.line_to(72,32);c.line_to(42,17);c.close_path();O(c,ROSE,6);c.restore()
        if tk>.9: c.new_path();c.arc(*a['hand'],13,0,7);c.set_source_rgb(*INKL);c.fill()
    e=back(sp_,sp_+.35,u)
    if u>sp_:   # spare batteries, of course
        for j in range(4): z=back(sp_+j*.12,sp_+.3+j*.12,u);X=478+j*52;h_=92*max(.01,z);rr(c,X-19,GY-h_-6,38,h_,6);O(c,(1,1,1),5);h_>40 and (rr(c,X-8,GY-h_-18,16,12,3),O(c,INKL,2),txt(c,'+',X,GY-52,38,DEEP,1,'Uns Sans'))
    if u<k+1.6: e=ss(k+.1,k+.5,u)*(1-ss(k+1.3,k+1.6,u));cloudt(c,800,640,240,110,e,CREAM,.3);dots(c,800,648,28,t,INKL,e)
    say(c,770,600+90,['for the dark'],48,u,l+.2,1-ss(m-.4,m-.1,u),60)
def plant(c,x,t,s=1):
    c.save();c.translate(x,GY);c.scale(s,s)
    for i,(an,lnk) in enumerate(((-2.55,250),(-2.15,340),(-1.85,400),(-1.57,430),(-1.28,400),(-.98,340),(-.6,250))):
        c.save();c.translate(0,-170);c.rotate(an+.02*math.sin(t*1.5+i));c.new_path();c.move_to(0,0);c.curve_to(lnk*.4,-60,lnk*.8,-46,lnk,0);c.curve_to(lnk*.8,46,lnk*.4,60,0,0);c.close_path();O(c,PALE if i%2 else (1,1,1),6);ln(c,[(20,0),(lnk*.8,0)],4);c.restore()
    c.new_path();c.move_to(-105,-190);c.line_to(105,-190);c.line_to(78,0);c.line_to(-78,0);c.close_path();O(c,ROSE,7);rr(c,-118,-212,236,42,8);O(c,ROSE,7);c.restore()
def lookup(c,u,t,at,d):
    floor(c,GY);k=at(1);l=at(2);H_=640;up=ss(1.75,2.3,u);out=ss(l+.2,l+1.3,u);op=ss(.3,.8,u);pk=ss(.9,1.5,u)
    st=math.sin(u*10)*.07*(0<out<1);x=mix(mix(905,868,pk),640,out)
    bf=lambda: P_(c,x,H_,A,t,look=-.85,lookv=0,smile=mix(-.12,.68,ss(k+1.3,k+2.1,u)),brow=.9*(1-ss(k+1.3,k+2,u)),blush=.5+.5*ss(k+1.3,k+2,u),glowh=mix(.4,1,ss(k+1.3,k+2,u)),lean=-.17*pk*(1-out),fl=-.042-st,fr=.042+st,hl=mix((-.055,.33),(-.15,.16),out),bl=-1)
    if out<.35: a=bf();plant(c,925,t,1.0)
    else: plant(c,925,t,1.0);a=bf()
    b=P_(c,mix(270,300,out),H_,B,t,look=.75,lookv=mix(.55,-.02,up),smile=mix(.2,.66,ss(k+.2,k+1,u)),brow=.4*up*(1-ss(k,k+.6,u)),blush=.4+.4*out,glowh=.4+.6*ss(k+.8,k+1.5,u),hl=mix((.10,.20),(-.055,.33),out),hr=mix((.18,.20),(.17,.16),out),bl=1,br=1)
    ho=1-ss(l,l+.5,u)
    if ho>0:
        c.push_group();X,Y=b['sh'][0]+.14*H_,b['sh'][1]+.34*H_;jumper(c,X,Y-92-30*op,.6*op+.01);rr(c,X-78,Y-88,156,96,8);O(c,(1,1,1),6);c.rectangle(X-14,Y-88,28,96);O(c,ROSE,5)
        c.save();c.translate(X+150*op,Y-96-230*op);c.rotate(.9*op);c.scale(max(.01,1-op**3),max(.01,1-op**3));rr(c,-88,-18,176,34,7);O(c,ROSE,6);c.restore();c.pop_group_to_source();c.paint_with_alpha(ho)
        [(c.new_path(),c.arc(*b[z],13,0,7),c.set_source_rgba(*INKL,ho),c.fill()) for z in('hand','handl')]
    say(c,400,725,['you thought','of me'],56,u,k+1.25,1,-90,ROSE)
    e=ss(l+.6,l+1.4,u)
    if e>0: thread(c,b['heart'],a['heart'],50,e,t,n=e)
for _n in 'h_return guess oneface inbox torch lookup'.split(): SC[_n]=globals()[_n];SKY[_n]=SKY['hook']
