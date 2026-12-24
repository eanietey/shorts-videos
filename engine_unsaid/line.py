"""The Unsaid's second look: ONE LINE. Everything is drawn by a single glowing line that never leaves the screen: it flows from
one picture into the next. Same voice, tunes, captions and ending as unsaid.py; no characters.
python3 line.py voice | stills [t t] | full OUT.mp4 | cover OUT.png     (STORY=stories/x.json)
A picture is P['name']=f(v,t,at,d): v = seconds in the scene, t = seconds in the film, at(i) = start of line i; it gives up to NS strokes,
each a list of points (or (points, width)). S(points) makes a soft curve, L(points) straight pieces, O(x,y,rx,ry) an oval, RR() a rounded box."""
import sys,os;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
_a=sys.argv;sys.argv=['x'];import unsaid as U;sys.argv=_a
import numpy as np,cv2,math,json,subprocess,cairocffi as C
W,H=1080,1920;NS,NP=9,220;ss=U.ss;mix=U.mix
CORAL,GOLD,BLUE=np.array((1.0,.56,.50)),np.array((1.0,.80,.44)),np.array((.52,.66,1.0))
def even(p,n=NP):
    p=np.asarray(p,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];
    return np.repeat(p[:1],n,0) if d[-1]<1e-6 else np.c_[np.interp(np.linspace(0,d[-1],n),d,p[:,0]),np.interp(np.linspace(0,d[-1],n),d,p[:,1])]
def S(q,closed=False,n=NP):
    q=[np.array(z,float) for z in q];q=[q[-1]]+q+[q[0],q[1]] if closed else [2*q[0]-q[1]]+q+[2*q[-1]-q[-2]];o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for k in range(14):
            u=k/14;o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-3*c+d-a)*u**3))
    o.append(q[-2]);return even(o,n)
def L(q): return even(q)
def O(x,y,rx,ry=None,a0=-90,a1=270):
    ry=ry or rx;a=np.radians(np.linspace(a0,a1,NP));return np.c_[x+np.cos(a)*rx,y+np.sin(a)*ry]
def RR(x,y,w,h,r,rot=0):
    o=[]
    for cx,cy,a in((x+w/2-r,y-h/2+r,-90),(x+w/2-r,y+h/2-r,0),(x-w/2+r,y+h/2-r,90),(x-w/2+r,y-h/2+r,180)): o+=[(cx+math.cos(math.radians(a+k*9))*r,cy+math.sin(math.radians(a+k*9))*r) for k in range(11)]
    o=np.array([(x,y-h/2)]+o+[(x,y-h/2)]);c,s=math.cos(rot),math.sin(rot);o=(o-(x,y))@np.array(((c,s),(-s,c)))+(x,y);return even(o)
def HT(x,y,s):
    a=np.linspace(0,2*math.pi,NP);return np.c_[x+s*16*np.sin(a)**3/16,y-s*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/16]
def INF(x,y,s,off=0):
    a=np.linspace(0,2*math.pi,NP)+math.pi+off;q=1+np.sin(a)**2;return np.c_[x+s*np.cos(a)/q,y-s*1.25*np.sin(a)*np.cos(a)/q]
def FL(p,x=540): return np.c_[2*x-p[:,0],p[:,1]]
def AT(p,x,y,s=1,flip=1): p=np.asarray(p,float);return np.c_[x+p[:,0]*s*flip,y+p[:,1]*s]
P={}
# ---------------------------------------------------------------- the pictures
FACE=S([(-390,486),(-330,440),(-236,400),(-196,344),(-196,276),(-236,204),(-284,110),(-300,-20),(-262,-138),(-160,-218),(-30,-236),(66,-192),(112,-112),(118,-56),(108,-22),(130,20),(166,72),(156,92),(122,100),(118,122),(140,142),(128,160),(116,166),(136,184),(126,208),(108,224),(112,256),(92,300),(30,318),(-22,334),(-34,384),(-6,436),(70,474)],n=460)
def faces(v,t,at,d):
    b=math.sin(t*1.5)*5;a=even(AT(FACE,316-8*ss(0,2,v),1010+b,.90));z=even(AT(FACE,764+8*ss(0,2,v),1010-b,.90,-1))
    k=1+.10*max(0,math.sin(t*5.2))**6;m=ss(0,.7,v)*.6+.4;y=1070
    return [a,z,(HT(540,y-12,34*m*k),5),(S([(478-50*(1-m),1140),(508,1164),(540,1172),(572,1164),(602+50*(1-m),1140)]),4)]
P['faces']=faces
def home(v,t,at,d):
    r=math.sin(t*2)*.012;p=ss(.35,.85,v);q=ss(1.0,1.5,v);y=1050+math.sin(t*1.4)*6
    hs=S;X,Y=540,1130
    house=L([(X-92,Y+92),(X-92,Y-8),(X-124,Y+16),(X,Y-104),(X+124,Y+16),(X+92,Y-8),(X+92,Y+92),(X-92,Y+92)])
    glow_=1+.08*math.sin(t*4)
    return [RR(540,y,430,760,64,r),(L([(490,y-338),(590,y-338)]),6),house,(L([(X-26,Y+92),(X-26,Y+22),(X+26,Y+22),(X+26,Y+92)]),4),(even(AT(RR(0,0,250,84,42),500,y-218,max(.01,p))),4),(np.vstack([L([(436,y-218),(436,y-218)])])if p<.5 else S([(420,y-216),(446,y-228),(472,y-206),(498,y-228),(524,y-206),(550,y-228),(578,y-216)]),4),(HT(X+178,Y-150,30*q*glow_),5)]
P['home']=home
def flower(cx,cy,s,t):
    a=np.linspace(0,2*math.pi,NP);r=58*s*(1+.42*np.cos(5*a))
    return [np.c_[cx+r*np.sin(a),cy-r*np.cos(a)],(O(cx,cy,17*s),4),(S([(cx,cy+34*s),(cx+8+4*math.sin(t*2),cy+90*s),(cx-6,cy+165*s)]),4),(S([(cx+3,cy+130*s),(cx+34*s,cy+96*s),(cx+74*s,cy+84*s),(cx+52*s,cy+124*s),(cx+3,cy+138*s)]),4)]
def note(v,t,at,d):   # one small thing you said, kept in their head like a flower
    k=ss(.9,1.8,v);b=math.sin(t*1.5)*5;head=even(AT(FACE,470,1010+b,1.12));o=1-ss(1.0,1.9,v)
    bub=S([(832,800),(930,808),(980,858),(964,922),(888,944),(800,968),(812,930),(742,900),(730,850),(772,808)],1);bub=(bub-(840,880))*(.35+.65*o)+(840-420*(1-o),880+20*(1-o))
    f=flower(840-452*k,872+30*k+b,(.42+1.08*ss(1.0,2.3,v)),t)
    rays=[(L([(388+math.cos(q)*r0,900+b+math.sin(q)*r0) for r0 in(150,176+10*math.sin(t*3+q))]),4*ss(1.9,2.3,v)) for q in(-2.5,-1.57,-.64)]
    return [head]+f+[(bub,5*o)]+rays
P['note']=note
def man(x,y,s,ph,her):   # someone walking, seen from behind
    w=math.sin(ph)*24*s;b=abs(math.cos(ph))*8*s;y=y-b;q=lambda *z:S([(x+a*s+e*w,y+c*s) for a,c,e in z])
    if her: return q((-30,-452,0),(-74,-452,0),(-80,-520,0),(-58,-600,0),(0,-622,0),(58,-600,0),(80,-520,0),(74,-452,0),(30,-452,0)),q((-26,-452,0),(-36,-424,0),(-84,-398,0),(-104,-300,0),(-98,-214,0),(-78,-300,0),(-62,-300,0),(-104,-138,0),(-40,-128,.4),(-36,-60,1),(-34,0,1),(-14,0,1),(-10,-126,0),(12,-126,0),(16,0,-1),(36,0,-1),(38,-60,-1),(42,-128,-.4),(104,-138,0),(62,-300,0),(78,-300,0),(98,-214,0),(104,-300,0),(84,-398,0),(36,-424,0),(26,-452,0))
    return O(x,y-530*s,58*s,66*s),q((-24,-468,0),(-30,-436,0),(-104,-410,0),(-128,-310,0),(-122,-196,0),(-98,-190,0),(-86,-300,0),(-78,-300,0),(-74,-196,0),(-56,-80,.8),(-48,0,1),(-20,0,1),(-4,-176,0),(4,-176,0),(20,0,-1),(48,0,-1),(56,-80,-.8),(74,-196,0),(78,-300,0),(86,-300,0),(98,-190,0),(122,-196,0),(128,-310,0),(104,-410,0),(30,-436,0),(24,-468,0))
def street(v,t,at,d):
    ph=t*5.2;h1,b1=man(236,1400,1.02,ph,1);h2,b2=man(486,1400,1.10,ph+2.8,0)
    X=1560-630*ss(.2,1.9,v);Y=1392
    car=S([(X-226,Y-42),(X-262,Y-60),(X-258,Y-124),(X-206,Y-158),(X-110,Y-174),(X-44,Y-252),(X+30,Y-268),(X+120,Y-262),(X+196,Y-178),(X+262,Y-160),(X+280,Y-96),(X+262,Y-44),(X+226,Y-42)]);win=S([(X-78,Y-178),(X-26,Y-234),(X+40,Y-242),(X+104,Y-236),(X+158,Y-178),(X+40,Y-172),(X-78,Y-178)])
    return [h1,b1,h2,b2,(L([(60,1412),(610,1412)]),4),(car,5.5),(O(X-150,Y-42,42),5),(O(X+150,Y-42,42),5),(win,3.5)]
P['street']=street
def wave(v,t,at,d):
    k=at(1)-.05;x=np.linspace(60,1020,NP);n=ss(k+1.0,k+1.9,v);amp=(1-ss(.9,1.7,v)*.92)
    y=1030+amp*190*np.exp(-((x-540)/300)**2)*np.sin(x*.052+t*7)*np.cos(x*.017-t*2.2)
    p=max(0,math.sin(t*4.6))**8;g=1+.07*p;hx=HT(540,1030,250*g)
    base=np.c_[x,y];q=np.linspace(0,1,NP);e=np.clip(n*1.6-.6*np.abs(q-.5)*2,0,1);e=(e*e*(3-2*e))[:,None]
    h2=np.roll(hx[:-1],0,0);h2=even(np.vstack([h2[NP//2:],h2[:NP//2+1]]))
    rip=[(HT(540,1030,250+230*((t*.42+j*.5)%1)*n+.01),2.5*(1-((t*.42+j*.5)%1))*n) for j in(0,1)]
    return [base*(1-e)+h2*e,(rip[0][0],rip[0][1]),(rip[1][0],rip[1][1])]
P['wave']=wave
def sign(v,t,at,d):
    s=420+8*math.sin(t*1.6);return [INF(540,1000,s),(INF(540,1000,s*.86),2.2),(INF(540,1000,s*.72),1.4)]
P['sign']=sign
_ex=os.path.join(os.getcwd(),'custom_line.py')
if os.path.exists(_ex): exec(compile(open(_ex).read(),_ex,'exec'))
# ---------------------------------------------------------------- the line
def pic(k,t):
    sc=U.ST['scenes'][k];at=lambda q:U.AT[k](q);o=P[sc['type']](t-U.CUT[k],t,at,U.CUT[k+1]-U.CUT[k]);X=[];Z=[]
    for s in o:
        p,w=s if isinstance(s,tuple) else (s,6.5);X.append(p if len(p)==NP else even(p));Z.append(w)
    m=X[0]
    while len(X)<NS: j=len(X);X.append(m[(np.arange(NP)//NS+NP*j//NS)%NP]);Z.append(0)
    return np.array(X[:NS]),np.array(Z[:NS],float)
def strokes(t):
    k=max(i for i in range(len(U.ST['scenes'])) if t>=U.CUT[i]);A_,wa=pic(k,t);D=1.05;v=t-U.CUT[k]
    if k and v<D:   # the main line flows from the old picture into the new one; the small lines are taken back and drawn afresh
        B_,wb=pic(k-1,t);p,q=B_[0],A_[0]
        if np.hypot(*(q[0]-q[-1]))<3:   # a closed shape may start anywhere: pick the start that tangles least
            z=q[:-1];r=min(range(0,NP-1,6),key=lambda r:float(((np.roll(z,-r,0)-p[:-1])**2).sum()));z=np.roll(z,-r,0);q=np.vstack([z,z[:1]])
        u=np.linspace(0,1,NP)*.50;e=np.clip((v/D*1.5-u)/1.0,0,1);e=(e*e*e*(e*(6*e-15)+10))[:,None];M=p*(1-e)+q*e+np.sin(e*math.pi)*np.array((0,-60.))*np.sin(np.linspace(0,3.14,NP))[:,None]
        o=ss(0,.42*D,v);n=ss(.50*D,D,v);X=[M];Z=[wb[0]*(1-ss(0,D,v))+wa[0]*ss(0,D,v)]
        for a in range(1,NS):
            old=v<.46*D;src=(B_ if old else A_)[a];f=(1-o) if old else n;m=max(2,int(f*NP));X.append(even(src[:m]));Z.append((wb if old else wa)[a]*min(1,f*6))
        return np.array(X),np.array(Z),k
    return A_,wa,k
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);BG={}
def backdrop(t):
    a=np.array((.055,.035,.075));b=np.array((.10,.055,.13));y=(yy/(H//4))[:,:,None];g=a*(1-y)+b*y
    for x,yc,r,col,k in((270+math.sin(t*.25)*60,980,560,CORAL,.13),(820+math.cos(t*.21)*60,1040,560,BLUE,.12),(540,1500,520,GOLD,.05)): q=np.clip(1-np.hypot(xx*4-x,yy*4-yc)/r,0,1)**2;g=g+q[:,:,None]*col*k
    return g.astype(np.float32)
def draw(X,w,t,scale,off=1.0):
    s=C.ImageSurface(C.FORMAT_ARGB32,W//scale,H//scale);c=C.Context(s);c.scale(1/scale,1/scale);c.set_line_cap(1);c.set_line_join(1)
    g=C.LinearGradient(120,0,960,0)
    for q,col in((0,CORAL),(.5,GOLD),(1,BLUE)): g.add_color_stop_rgb(q,*col)
    for p,z in zip(X,w):
        if z<.3: continue
        c.new_path();[c.line_to(*q) for q in p];c.set_source(g);c.set_line_width(z*off);c.stroke()
    s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(H//scale,W//scale,4)[:,:,:3].copy()
DOT=None
def frame(n,ui=1):
    global DOT
    t=n/30;X,w,k=strokes(t)
    if t<1.1 and 0:pass
    g=backdrop(t)
    gl=draw(X,w,t,4,2.4).astype(np.float32)/255;b1=cv2.GaussianBlur(gl,(0,0),4);b2=cv2.GaussianBlur(gl,(0,0),15);g=g[:,:,::-1]+b1*.62+b2*1.25
    fl=1440//4;m=g.shape[0]-fl;rf=cv2.GaussianBlur((b1*.5+b2*.9)[fl-m:fl][::-1],(0,0),7);g[fl:]+=rf*(np.linspace(.42,0,m)**1.0)[:,None,None];big=cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR)
    if DOT is None:
        DOT=np.zeros((H,W,1),np.float32)
        for y in range(40,H,60): DOT[y:y+2,30:W:60]=1;DOT[y:y+2,31:W:60]=1
        DOT*=np.clip(1-np.abs(np.mgrid[0:H,0:W][0][:,:,None]-1000)/760,0,1).astype(np.float32)*.10
    big=big+DOT;big=np.clip(big*255+U.GR[n%4],0,255).astype(np.uint8)
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);a[:,:,:3]=big;a[:,:,3]=255;s.mark_dirty();c=C.Context(s)
    c.set_line_cap(1);c.set_line_join(1);gr=C.LinearGradient(120,0,960,0)
    for q,col in((0,CORAL),(.5,GOLD),(1,BLUE)): gr.add_color_stop_rgb(q,*mix(tuple(col),(1,1,1),.12))
    for p,z in zip(X,w):
        if z<.3: continue
        c.new_path();[c.line_to(*q) for q in p];c.set_source(gr);c.set_line_width(z);c.stroke_preserve();c.set_source_rgba(1,.98,.95,.55);c.set_line_width(z*.32);c.stroke()
    for j in range(2):   # light running along the line
        q=X[min(j,NS-1)] if w[min(j,NS-1)]>1 else X[0];u=(t*.16+j*.5)%1;i=int(u*(NP-1));U.glow(c,*q[i],58,(1,.95,.85),.85);c.new_path();c.arc(*q[i],5.5,0,7);c.set_source_rgb(1,1,1);c.fill()
    for i in range(18):
        x=(i*197+t*(5+i%5*3))%1180-50;y=(i*331-t*(12+i%4*6))%1500+140;U.glow(c,x,y,6+i%4*3,(1,.93,.88),.16+.12*math.sin(t*1.1+i))
    if ui:
        U.title(c,t);U.caption(c,t)
        if U.ST['scenes'][k]['type']=='sign': ending(c,t-U.CUT[k],U.AT[k])
    s.flush();r=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3];fd=1-ss(U.END-.35,U.END-.02,t);return (r*fd).astype(np.uint8) if fd<1 else r.copy()
def ending(c,u,at):   # the same last words and button on every film
    for i,(s,y) in enumerate((('Understand people.',372),('Understand yourself.',466))): e=ss(at(i)-.08,at(i)+.4,u);U.txt(c,s,540,y+(1-e)*16,86,U.CREAM,e,sh=.25)
    f=at(2);e=U.back(f-.05,f+.4,u);on=ss(f+.72,f+.9,u);pr=1-.07*max(0,1-abs(u-f-.76)/.12)
    if u>f-.05: c.save();c.translate(540,1392);c.scale(max(.02,e*pr),max(.02,e*pr));U.rr(c,-205,-52,410,104,52);c.set_source_rgba(*mix(U.CREAM,(.26,.13,.27),on),1);c.fill();U.txt(c,'Following' if on>.5 else 'Follow for more',0,17,48,mix((.26,.13,.27),U.CREAM,on),1,'Uns Sans');c.restore()
U.frame=frame
if __name__=='__main__':
    m=sys.argv[1]
    if m=='voice': import sound;sound.make(U.ST,U.LN)
    elif m=='stills':
        U.load();ts=[float(x) for x in sys.argv[2:]] or [(a+b)/2 for a,b in U.T];q=[cv2.resize(frame(min(int(x*30),int(U.END*30)-1)),(324,576),interpolation=cv2.INTER_AREA) for x in ts]
        while len(q)%6: q.append(q[0]*0)
        cv2.imwrite('sheet.jpg',np.vstack([np.hstack(q[i:i+6]) for i in range(0,len(q),6)]))
    elif m=='cover': U.load();cv2.imwrite(sys.argv[2],frame(int(float(sys.argv[3] if len(sys.argv)>3 else 1.6)*30)))
    elif m=='part': U.load();U.part(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
    elif m=='full':
        U.load();N=int(U.END*30);k=max(1,os.cpu_count() or 2);e=[N*i//k for i in range(k+1)];ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'part',str(e[i]),str(e[i+1]),f'p{i}.mp4']) for i in range(k)];assert all(p.wait()==0 for p in ps)
        open('l.txt','w').write(''.join(f'file p{i}.mp4\n' for i in range(k)));subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-i','l.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','fast','-crf','19','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True)
