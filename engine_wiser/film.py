import cairocffi as C, numpy as np, cv2, json, math, sys, subprocess, random
W,H,FPS=1080,1920,30
T=json.load(open('t.json'));END=json.load(open('end.json'))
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
# captions: per line, chunks = rows; *word* = amber
CAP=[[["They liked you","*more* than you think."]],
[["You leave a conversation,"],["and your mind","begins the *trial.*"]],
[["Why did I say that?"],["Why did I laugh","like that?"]],
[["In 2018, psychologists","paired up *strangers*"],["and let them talk."]],
[["Then each person *guessed*"],["how much the other","had liked them."]],
[["On average,","they guessed *too* *low.*"]],
[["It\u2019s called the","*liking* *gap.*"]],
[["You heard every one","of *your* *doubts.*"],["The other person","never did."]],
[["So when tonight\u2019s","replay begins,"],["remember who is","telling the *story.*"]],
[["You are the only one","in the room","who can hear","your *critic.*"]]]
CH=[]
for (a,b,s),chs in zip(T,CAP):
    n=[sum(len(r.replace('*','')) for r in ch) for ch in chs];tot=sum(n);p=0
    for ch,m in zip(chs,n):
        CH.append([a+(b-a)*p/tot,a+(b-a)*(p+m)/tot,ch]);p+=m
for i in range(len(CH)-1): CH[i].append(min(CH[i+1][0]-.04,CH[i][1]+.9))
CH[-1].append(END+1)
def caption(c,t):
    for i,(a,b,rows,off) in enumerate(CH):
        if t<a-.12 or t>off+.22: continue
        last=i==len(CH)-1;size=104 if last else (112 if i==0 else 92);lh=size*1.12
        out=1-ss(off,off+.22,t);y0=(860 if last else 1330)-lh*(len(rows)-1)/2
        tot=sum(len(r) for r in rows);p=0
        c.select_font_face('Wise Cor')
        for k,r in enumerate(rows):
            c.set_font_size(size);ws=r.split(' ');sp=size*.25;wid=[c.text_extents(w.replace('*',''))[4] for w in ws]
            full=sum(wid)+sp*(len(ws)-1);sc=min(1,860/full);c.set_font_size(size*sc);x=520-full*sc/2
            for w,wd in zip(ws,wid):
                tw=a+(b-a)*p/tot*.92;al=1 if (i==0) else ss(tw-.12,tw+.22,t);al*=out;p+=len(w)+1
                am=w.startswith('*');q=w.replace('*','');yy=y0+k*lh+(1-al)*8
                c.set_source_rgba(0,0,0,.55*al);c.move_to(x+2,yy+4);c.show_text(q)
                c.set_source_rgba(*(AM if am else CW),al);c.move_to(x,yy);c.show_text(q);x+=(wd+sp)*sc
QS=["Why did I say that?","They noticed.","I talked too much.","Was that rude?","Why did I laugh?","So awkward.","I should have left.","They were only polite."]
TH=[(q,(-.16,.14,-.05,.17,-.13,.06,-.1,.02)[i],i/8,(50,40,46,40,52,44,42,40)[i]) for i,q in enumerate(QS)]
def thoughts(c,x,y,s,f,t,a):
    c.save();head(c,x,y,s,f);c.clip();glow(c,x-f*.05*s,y+.42*s,s*.75,AM,.36*a)
    for i,(q,dx,ph,sz) in enumerate(TH):
        u=(ph+t*.05)%1;yy=y+(1.0-u*1.0)*s;al=math.sin(u*math.pi)*a
        txt(c,q,x+f*(-.07+dx*.5)*s,yy,sz*s/760,(1,.85,.62),.75*al,'Wise Ital')
    c.restore()
def faces(c,t,gap,s,y,lit,t0):
    L=540-gap;R=540+gap
    glow(c,540,y+.62*s,s*1.5,AM,.62*lit*(1+.05*math.sin(t*6.3)),1.25);glow(c,540,y+.6*s,s*.6,(1,.8,.5),.4*lit,1.6)
    for x,f in((L,1),(R,-1)):
        head(c,x,y,s,f);c.set_source_rgb(*INK);c.fill();rim(c,x,y,s,f,.95*lit)
def rain(c,t,x0,y0,w,h,a):
    r=random.Random(9);c.save();c.rectangle(x0,y0,w,h);c.clip();c.set_line_width(2)
    for i in range(70):
        x=x0+r.random()*w;sp=700+r.random()*600;y=y0+((r.random()*h+t*sp)%(h+120))-60;l=30+r.random()*50
        c.set_source_rgba(.55,.68,.88,a*(.1+.25*r.random()));c.move_to(x,y);c.line_to(x-5,y+l);c.stroke()
    c.restore()
CUT=[0]+[T[i][0]-.33 for i in(1,3,4,6,8)]+[T[9][0]-.6,END]
def scene(c,k,t):
    u=t-CUT[k]
    if k==0: bg(c,540,800);faces(c,t,470,860,300,1,0)
    if k==1:
        bg(c,620,700);x,y,s=520,250,780;glow(c,x-120,y+330,820,(.16,.25,.42),.8)
        head(c,x,y,s);c.set_source_rgb(*INK);c.fill();thoughts(c,x,y,s,1,t,ss(.6,2.4,u));rim(c,x,y,s,1,.35+.2*math.sin(t*2))
    if k==2:
        bg(c,540,560);c.set_source_rgba(.05,.085,.15,1);c.rectangle(210,250,660,560);c.fill();glow(c,540,520,420,(.2,.3,.5),.5);rain(c,t,210,250,660,560,1)
        c.set_source_rgb(.012,.016,.026);c.set_line_width(16);c.rectangle(210,250,660,560);c.move_to(540,250);c.line_to(540,810);c.stroke()
        c.set_source_rgb(.01,.012,.02);c.set_line_width(5);c.move_to(540,0);c.line_to(540,330);c.stroke()
        g=C.LinearGradient(0,370,0,1130);g.add_color_stop_rgba(0,*AM,.40);g.add_color_stop_rgba(1,*AM,0);c.set_source(g);c.move_to(480,372);c.line_to(600,372);c.line_to(930,1130);c.line_to(150,1130);c.fill()
        glow(c,540,380,190,(1,.82,.55),.75);c.set_source_rgb(.02,.02,.03);c.new_path();c.move_to(500,320);c.line_to(580,320);c.line_to(622,376);c.line_to(458,376);c.close_path();c.fill()
        for x,f in((285,1),(795,-1)):
            yy=585+4*math.sin(t*1.3+f);head(c,x,yy,250,f);c.set_source_rgb(*INK);c.fill();rim(c,x,yy,250,f,.9)
        c.set_source_rgb(.02,.022,.03);c.rectangle(330,985,420,16);c.fill();c.rectangle(530,985,20,180);c.fill()
        txt(c,"Boothby et al., Psychological Science, 2018",520,1560,33,(.75,.78,.84),.8*ss(.8,1.6,u),'Wise Serif')
    if k==3:
        bg(c,540,760,(.09,.13,.22));b=1090;v=ss(T[5][0]-CUT[3]-.5,T[5][0]-CUT[3]+1.1,u);c.set_source_rgb(.03,.033,.045);c.rectangle(0,b,W,H-b);c.fill()
        glow(c,540,b,620,AM,.16,.12);candle(c,340,b,250,104,t);candle(c,740,b,250+360*v,104,t+3,1)
        txt(c,"THEIR GUESS",340,b+70,34,CW,.85*ss(.4,1.1,u),'Wise Serif',track=2.5);txt(c,"THE TRUTH",740,b+70,34,AM,.95*ss(.8,1.5,u),'Wise Serif',track=2.5)
        if v>.05:
            c.set_source_rgba(*AM,.7*v);c.set_line_width(3);c.set_dash([10,10]);c.move_to(340+80,b-250);c.line_to(660,b-250);c.stroke();c.set_dash([])
    if k==4:
        bg(c,540,760);w=ss(0,2.2,u);faces(c,t,500+60*w,760,330,.95-.35*ss(2.4,3.4,u),0)
        thoughts(c,540-(500+60*w),330,760,1,t,ss(T[7][0]-CUT[4],T[7][0]-CUT[4]+.9,u))
    if k==5:
        bg(c,520,700);a=1-.75*ss(1.8,4.2,u);x,y,s=560,260,780;glow(c,x+130,y+330,820,(.16,.25,.42),.7)
        head(c,x,y,s,-1);c.set_source_rgb(*INK);c.fill();thoughts(c,x,y,s,-1,t,a);rim(c,x,y,s,-1,.4+.5*(1-a))
    if k==6:
        c.set_source_rgb(.012,.015,.024);c.paint();candle(c,540,1560,200,84,t,ss(0,.8,u))
        g=C.LinearGradient(0,1430,0,1640);g.add_color_stop_rgba(0,.012,.015,.024,0);g.add_color_stop_rgba(1,.012,.015,.024,1);c.set_source(g);c.rectangle(0,1430,W,500);c.fill()
        txt(c,"THE WISER DARK",520,1650,36,CW,.8*ss(3.8,4.6,u),'Wise Serif',track=9)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VG=1-.5*np.clip((((xx-540)/760)**2+((yy-900)/1250)**2),0,1)**1.4;VG=cv2.merge([VG]*3).astype(np.float32)
rg=np.random.default_rng(1);GR=[cv2.resize(rg.normal(0,7.5,(H//2+20,W//2+20)).astype(np.float32),(W+40,H+40),interpolation=cv2.INTER_CUBIC) for _ in range(5)]
def layer(k,t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);scene(C.Context(s),k,t);a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
    if k!=6:
        z=1.0+.012*(t-CUT[k]);a=cv2.warpAffine(a,np.float32([[z,0,540*(1-z)],[0,z,760*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
    return a
def frame(n):
    t=n/FPS;k=max(i for i in range(7) if t>=CUT[i]);a=layer(k,t)
    if k and t-CUT[k]<.4: u=ss(0,.4,t-CUT[k]);a=cv2.addWeighted(layer(k-1,t),1-u,a,u,0)
    f=a.astype(np.float32)*VG;g=GR[n%5];o=(n*13)%40;f+=g[o:o+H,(o*3)%40:(o*3)%40+W,None];f=np.clip(f,0,255).astype(np.uint8)
    b=np.dstack([f,np.full((H,W),255,np.uint8)]).copy();s=C.ImageSurface.create_for_data(memoryview(b).cast('B') if False else bytearray(b.tobytes()),C.FORMAT_RGB24,W,H);c=C.Context(s)
    g=C.LinearGradient(0,1080,0,1500)
    if k!=6:
        g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.5,0,0,0,.42);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.rectangle(0,1080,W,420);c.fill()
    caption(c,t);r=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
    fade=1-ss(END-.7,END-.05,t);return (r*fade).astype(np.uint8) if fade<1 else r
if __name__=='__main__':
    if sys.argv[1]=='s':
        ims=[cv2.resize(frame(int(float(x)*FPS)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]
        q=len(ims)//2;cv2.imwrite('sheet.jpg',np.vstack([np.hstack(ims[:q]),np.hstack(ims[q:2*q])]))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(np.ascontiguousarray(frame(n)).tobytes())
        p.stdin.close();p.wait()
