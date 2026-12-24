import sys,json,math,random,subprocess,os,numpy as np,cv2,cairocffi as cairo,soundfile as sf
from t1 import ren,ch
J=json.load(open('t.json'));LN=J['L'];T=J['T']+.25;W,H=720,1280;FPS=24;ST=2
A=lambda i:LN[i]['a'];B=lambda i:LN[i]['b']
vx,SR=sf.read('voice.wav');env=np.sqrt(np.convolve(vx**2,np.ones(1300)/1300,'same'));env=env/np.percentile(env[env>.01],88)
def E(t):i=int(t*SR);return float(min(1.15,env[i])) if 0<=i<len(env) else 0
def cv_(w,h):s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);return s,cairo.Context(s)
def arr(s,w,h):return np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4)[...,:3].astype(np.float32)/255
BW,BH=960,1706
def grad(c,x0,y0,x1,y1,*st):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for o,r,gg,b,a in st:g.add_color_stop_rgba(o,b,gg,r,a)   # stored BGR -> give RGB
    return g
def rg(c,x,y,r,col,a):
    g=cairo.RadialGradient(x,y,0,x,y,r)
    for i in range(7):q=i/6;g.add_color_stop_rgba(q,col[0],col[1],col[2],a*(1-q)**2.2)
    c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def box(c,x,y,w,h,col,r=0):
    c.set_source_rgb(*col)
    if r:c.new_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.142);c.arc(x+r,y+r,r,3.142,4.712);c.close_path()
    else:c.rectangle(x,y,w,h)
    c.fill()
def lin(c,x,y,w,h,a,b):
    g=cairo.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.rectangle(x,y,w,h);c.fill()
def flower(c,x,y,s,col):
    c.set_source_rgb(.13,.30,.12);c.set_line_width(5*s);c.move_to(x,y);c.curve_to(x+4*s,y+40*s,x-6*s,y+70*s,x,y+120*s);c.stroke()
    for i in range(6):a=i*1.05;c.set_source_rgb(*[v*(.8+.06*i) for v in col]);c.arc(x+math.cos(a)*11*s,y+math.sin(a)*9*s,13*s,0,7);c.fill()
    c.set_source_rgb(*[v*.7 for v in col]);c.arc(x,y,9*s,0,7);c.fill()
def bg(n):
    s,c=cv_(BW,BH);r=random.Random(5)
    if n=='bed':
        lin(c,0,0,BW,BH,(.075,.095,.19),(.05,.055,.115));box(c,90,230,470,720,(.13,.14,.22),8);lin(c,112,252,426,676,(.02,.035,.11),(.13,.13,.27))
        for i in range(60):
            x,y=r.uniform(120,530),r.uniform(560,920);col=r.choice([(1,.72,.35),(1,.55,.30),(.6,.75,1),(1,.9,.7)]);c.set_source_rgba(*col,r.uniform(.25,.8));c.arc(x,y,r.uniform(4,13),0,7);c.fill()
        box(c,318,252,14,676,(.13,.14,.22));box(c,112,560,426,14,(.13,.14,.22));box(c,60,200,80,820,(.17,.17,.29));box(c,515,200,95,820,(.17,.17,.29))
        rg(c,800,900,520,(1,.55,.24),.62);box(c,762,860,76,120,(1,.80,.50),14);box(c,792,980,16,90,(.3,.2,.14));box(c,690,1070,260,640,(.16,.11,.10));box(c,690,430,150,190,(.20,.16,.18),4);box(c,706,446,118,158,(.32,.28,.32));box(c,0,1180,640,540,(.16,.17,.30),60);return s,26
    if n=='kit':
        lin(c,0,0,BW,BH,(.40,.25,.13),(.20,.12,.07))
        for y in range(0,1000,90):
            for x in range(0,BW,120):c.set_source_rgba(1,.8,.5,.05);c.rectangle(x+(y//90%2)*60,y,112,82);c.fill()
        box(c,560,300,330,420,(.30,.18,.10),6);lin(c,580,320,290,380,(.03,.05,.12),(.09,.10,.20));box(c,718,320,14,380,(.30,.18,.10))
        for i in range(12):c.set_source_rgba(1,.75,.4,.5);c.arc(r.uniform(590,860),r.uniform(560,690),r.uniform(4,10),0,7);c.fill()
        for y in(430,690):
            box(c,40,y,430,20,(.24,.13,.07))
            for x in range(60,440,74):h=r.uniform(60,110);col=r.choice([(.75,.32,.14),(.82,.66,.38),(.34,.42,.22),(.60,.22,.14),(.85,.80,.68)]);box(c,x,y-h,54,h,col,10);box(c,x+6,y-h-12,42,14,(.30,.2,.12),4)
        rg(c,300,150,640,(1,.70,.32),.75);box(c,292,0,8,110,(.15,.1,.07));c.set_source_rgb(1,.86,.58);c.move_to(210,190);c.line_to(382,190);c.line_to(330,100);c.line_to(262,100);c.close_path();c.fill()
        box(c,0,1120,BW,600,(.26,.14,.08));box(c,0,1105,BW,26,(.48,.28,.15));box(c,700,960,120,150,(.72,.30,.16),30);flower(c,735,850,1.3,(.85,.20,.24));flower(c,785,830,1.3,(.92,.36,.34));flower(c,762,890,1.2,(.80,.16,.22));return s,22
    if n=='hall':
        lin(c,0,0,BW,BH,(.50,.30,.15),(.24,.13,.07))
        for x in range(0,BW,64):c.set_source_rgba(1,.85,.6,.07);c.rectangle(x,0,30,1200);c.fill()
        rg(c,720,470,620,(1,.72,.36),.9);box(c,672,400,96,120,(1,.88,.62),18);box(c,712,520,16,60,(.3,.18,.1))
        for x,y,w,h in((90,300,170,220),(300,360,130,160),(120,590,140,120)):box(c,x,y,w,h,(.24,.13,.07),4);box(c,x+16,y+16,w-32,h-32,(.75,.62,.44))
        box(c,0,1180,BW,540,(.20,.11,.06));box(c,560,900,400,22,(.32,.18,.10));box(c,800,560,34,340,(.30,.17,.09));box(c,0,860,20,30,(.3,.2,.1));return s,24
    if n=='rain':
        lin(c,0,0,BW,BH,(.035,.055,.12),(.055,.07,.13))
        for i in range(46):
            col=r.choice([(1,.70,.32),(1,.45,.28),(.55,.72,1),(1,.88,.65),(.4,.9,.75)]);x,y=r.uniform(-40,BW+40),r.uniform(330,1150);R=r.uniform(24,66);c.set_source_rgba(*col,r.uniform(.45,.95));c.arc(x,y,R,0,7);c.fill()
        lin(c,0,1150,BW,560,(.05,.06,.11),(.09,.09,.14));return s,9
    if n=='door':
        lin(c,0,0,BW,BH,(.20,.12,.11),(.12,.08,.085))
        for y in range(0,1500,46):
            for x in range(-60,BW,110):v=r.uniform(.8,1.2);c.set_source_rgb(.21*v,.115*v,.10*v);c.rectangle(x+(y//46%2)*55,y,102,38);c.fill()
        box(c,270,330,420,1010,(.72,.68,.62));lin(c,300,362,360,980,(.10,.28,.62),(.05,.15,.38))
        for x,y,w,h in((335,560,130,300),(495,560,130,300),(335,920,130,340),(495,920,130,340)):box(c,x,y,w,h,(.05,.16,.40),4);box(c,x+9,y+9,w-18,h-18,(.09,.25,.56),3)
        lin(c,335,400,290,110,(1,.80,.45),(1,.66,.30));box(c,474,400,10,110,(.10,.28,.62));c.set_source_rgb(.85,.66,.28);c.arc(628,890,13,0,7);c.fill()
        c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(52);c.set_source_rgb(.9,.74,.36);c.move_to(462,548);c.show_text('9')
        rg(c,780,470,420,(1,.72,.34),.85);box(c,758,430,46,76,(1,.88,.6),8)
        for x,s2,cc in((160,1.6,(.86,.16,.24)),(215,1.4,(.92,.34,.36)),(110,1.4,(.80,.12,.20)),(815,1.5,(.86,.16,.24)),(870,1.4,(.92,.34,.36))):flower(c,x,1130-20*s2,s2,cc)
        box(c,90,1260,170,150,(.50,.24,.14),14);box(c,770,1260,170,150,(.50,.24,.14),14);lin(c,0,1390,BW,330,(.16,.15,.20),(.08,.08,.12));return s,4
    if n=='clock':
        lin(c,0,0,BW,BH,(.055,.07,.15),(.035,.04,.09));rg(c,860,420,560,(1,.55,.24),.40);lin(c,0,1010,BW,700,(.20,.12,.10),(.09,.055,.05));box(c,0,1000,BW,16,(.34,.21,.16))
        c.set_source_rgba(0,0,0,.45);c.save();c.translate(480,1050);c.scale(1,.12);c.arc(0,0,330,0,7);c.restore();c.fill()
        box(c,200,740,560,300,(.13,.12,.15),44);box(c,232,772,496,236,(.03,.02,.03),24);return s,2
    if n=='wall':
        lin(c,0,0,BW,BH,(.42,.26,.14),(.22,.13,.08));rg(c,480,650,760,(1,.72,.36),.55)
        for x in range(0,BW,64):c.set_source_rgba(1,.85,.6,.06);c.rectangle(x,0,30,BH);c.fill()
        return s,6
BGS={}
def BG(n):
    if n not in BGS:
        s,b=bg(n);a=arr(s,BW,BH)[...,::-1];a=cv2.GaussianBlur(a,(0,0),b) if b else a;BGS[n]=np.clip(a,0,1)**2.2*1.15
    return BGS[n]
rr=np.random.default_rng(2)
RAIN=np.zeros((1024,512),np.float32)
for i in range(420):x,y=rr.integers(0,512),rr.integers(0,1024);l=int(rr.integers(26,80));cv2.line(RAIN,(int(x),int(y)),(int(x-l*.10),int(y+l)),float(rr.uniform(.12,.5)),1)
RAIN=cv2.GaussianBlur(RAIN,(0,0),.7);RAIN=np.tile(RAIN,(3,2))
# lights: key dir, key col, rim dir, rim col, ambient top, ambient bottom
WARM=[-.55,.75,.70,1.55,1.05,.60,.85,.25,-.55,.45,.55,.85,.20,.16,.14,.17,.09,.05]
BLUE=[.75,.35,.75,1.35,.80,.45,-.85,.35,-.45,.55,.80,1.5,.12,.15,.28,.05,.06,.12]
GLOW=[.35,-.30,.95,1.02,.88,.92,.85,.35,-.5,1.5,.75,.32,.13,.15,.27,.06,.08,.16]
OUT=[.55,.40,.75,1.50,.98,.55,-.85,.45,-.5,.45,.70,1.35,.10,.13,.24,.06,.07,.12]
TWO=[.05,.85,.55,1.55,1.06,.62,0,.35,-.9,1.0,.65,.35,.20,.17,.15,.14,.09,.06]
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def blink(t,s):
    q=0
    for b in range(-1,30):
        x=b*2.9+s+.9*math.sin(b*2.3+s);d=abs(t-x);q=max(q,1-d/.11 if d<.11 else 0)
    return q
def act(k,t,sp,**o):   # breathing, blinking, speaking
    e=E(t) if sp else 0;s={0:.7,1:1.9,2:.2}[k];up=o.pop('up',.10 if k==1 else .20);lo=o.pop('lo',.0);sm=o.pop('sm',.25);yaw,pit,rol=o.pop('yaw',0),o.pop('pit',0),o.pop('rol',0)
    yaw+=.030*math.sin(t*.9+s)+.02*math.sin(t*2.1+s);pit+=.018*math.sin(t*1.3+s)+.05*e*math.sin(t*5.1);rol+=.022*math.sin(t*.7+s*2)
    bl=blink(t,s);up=up+(1.02-up)*bl
    m=dict(p5=yaw,p6=pit,p7=rol,p10=min(up,1.02),p11=lo+.2*bl,p14=.155*max(0,e-.12)**.85,p15=(.235 if k==1 else .215)*(1+.16*math.sin(t*13)*min(1,e*1.4)),p16=sm)
    pos=o.pop('pos',(0,0,0));m['p1']=[pos[0],pos[1]+.018*math.sin(t*1.9+s),pos[2]];m['p4']=o.pop('body',0);m['p8']=[o.pop('gx',0)+.03*math.sin(t*1.7),o.pop('gy',0)]
    m.update({k_:v_ for k_,v_ in o.items()});return ch(k,**m)
EAR=dict(p25=[1.30,-2.35,.30],p28=[1.17,-.30,.36],p31=1)
COAT=[.78,.42,.03,1,1,1]
S=[]   # start, background, function(t,u) -> (chars, light, cam, props), background shift
def shot(a,n,f,rain=0,txt=None,z=(1.0,1.045)):S.append((a,n,f,rain,txt,z))
tear=lambda t,a,d=2.6:min(1,(t-a)/d) if t>a else -1
shot(0,'bed',lambda t,u:([act(1,t,1,yaw=.10,pit=.02,up=.06,sm=.02,gx=-.08,gy=.02,p12=[.05,-.02],p25=[.95,-2.2,.75],p28=[.62,-1.55,1.05],p31=2)],GLOW,[0,-.30,9,3.95],()))
shot(A(1)-.28,'kit',lambda t,u:([act(0,t,1,yaw=-.22,sm=.55,gx=.15,rol=-.05,**EAR)],WARM,[.15,-.62,9,3.35],()))
shot(A(2)-.10,'bed',lambda t,u:([act(1,t,1,yaw=-.28,sm=.5,gx=.1,rol=-.06,**EAR)],BLUE,[.15,-.35,9,3.6],()))
shot(A(3)-.10,'kit',lambda t,u:([act(0,t,1,yaw=-.10,sm=.15,gx=.2,gy=-.1,rol=.04,p12=[-.03,.03],**EAR)],WARM,[.1,-.15,9,4.4],()))
shot(A(4)-.30,'bed',lambda t,u:([act(1,t,0,yaw=.26,pit=.08,sm=.15+.35*ease((u-3.4)/1.2),up=.16,gx=-.15,gy=-.12,p12=[.06*(1-ease((u-3.4)/1)),-.01],**EAR)],GLOW,[.1,-.32,9,3.75],()))
shot(A(5)-.22,'kit',lambda t,u:([act(0,t,0,yaw=.18,sm=.65,up=.30,lo=.25,gx=-.2,rol=.05,p14=.05+.03*math.sin(t*9)*(math.sin(t*1.7)>0),**EAR)],WARM,[.25,-.55,9,3.1],()))
q=A(5)+(B(5)-A(5))*.62
shot(q,'bed',lambda t,u:([act(1,t,0,yaw=-.12,pit=.06,sm=.05,up=.18,gx=.12,gy=-.18,p12=[.07,-.03],**EAR)],BLUE,[.1,-.10,9,4.5],()))
shot(A(6)-.25,'clock',lambda t,u:([],BLUE,[0,0,9,3],()),txt='clock')
q=A(6)+(B(6)-A(6))*.60
shot(q,'bed',lambda t,u:([act(1,t,0,yaw=.05-.2*ease((u-.6)/.8),pit=.10-.12*ease((u-.6)/.8),sm=-.35,up=.05,gx=.2*ease((u-.6)/.6),gy=-.25+.25*ease((u-.6)/.6),p12=[.10,-.04],p25=[.95,-2.2,.75],p28=[.62,-1.75,1.0],p31=2)],GLOW,[0,-.30,9,3.9],()))
shot(A(7)-.18,'door',lambda t,u:([act(1,t,0,body=math.pi,pos=(0,-1.05-.02*abs(math.sin(u*5))*(u<1.2),-1.0),p32=COAT,p38=1)],OUT,[0,.35,13.5+1.6*(1-ease(u/1.4)),3.0],()),rain=1,z=(1.0,1.07))
shot(A(8)-.42,'hall',lambda t,u:([act(0,t,1,yaw=.12-.12*ease(u/.7),sm=.05,up=.12,p12=[.03,.02])],WARM,[0,-.62,9,3.35],()))
shot(A(9)-.20,'rain',lambda t,u:([act(1,t,1,yaw=-.10,pit=-.03,sm=-.2,up=.02,gx=.05,p12=[.11,-.05],p32=COAT,p38=1)],OUT,[0,-.28,9,3.9],()),rain=1)
shot(A(10)-.48,'hall',lambda t,u:([act(0,t,1,yaw=.05,pit=.02,sm=.05+.1*ease((u-1.4)/1),up=.10-.10*ease((u-.1)/.4),p12=[.09*ease(u/.5),-.02])],WARM,[0,-.08,9,4.7],()))
shot(A(11)-.30,'rain',lambda t,u:([act(1,t,1,yaw=-.08,pit=.10-.04*u/3,sm=-.45,up=.14,lo=.22,gx=.03,gy=-.10+.10*ease((u-1)/.8),p12=[.13,-.06],p17=tear(t,A(11)+.9),p32=COAT,p38=1)],OUT,[0,-.10,9,4.5],()),rain=1)
shot(A(12)-.25,'hall',lambda t,u:([act(0,t,1,yaw=.04,pit=.03+.09*ease((u-1.4)/.8)*(1-ease((u-4)/.7)),sm=.12,up=.22,lo=.15,gy=-.22*ease((u-1.4)/.8)*(1-ease((u-4)/.7)),p12=[.09,-.05])],WARM,[0,-.20,9,4.1],()))
q=A(12)+1.55
shot(q,'wall',lambda t,u:([act(2,t*.0+1.7,0,sm=.95,p14=.05,up=.04,yaw=-.08,rol=-.06,p12=[.05,.0],p32=[.80,.62,.18,1,1,1])],WARM,[0,-.15,9,2.75],()),txt='photo',z=(1.0,1.06))
q=A(12)+3.05
shot(q,'hall',lambda t,u:([act(0,t,1,yaw=.03,pit=.04-.04*ease(u/.6),sm=.18,up=.22,lo=.2,gy=-.2+.2*ease(u/.5),p12=[.09,-.05],p18=tear(t,A(12)+3.3,3.2))],WARM,[0,-.08,9,4.6],()))
shot(A(13)-.22,'rain',lambda t,u:([act(1,t,1,yaw=-.06,sm=-.25,up=.03,lo=.15,p12=[.13,-.06],p17=.98,p18=tear(t,A(13)+.6),p32=COAT,p38=1)],OUT,[0,-.18,9,4.2],()),rain=1)
shot(A(14)-.25,'hall',lambda t,u:([act(0,t,1,yaw=.14,pit=.06,sm=.22,up=.24,lo=.15,gx=-.12,gy=-.14*(1-ease((u-3)/.8)),p12=[.07,-.03],p18=.95)],WARM,[0,-.34,9,3.8],()))
q=A(14)+(B(14)-A(14))*.66
shot(q,'rain',lambda t,u:([act(1,t,0,yaw=-.05,pit=.03,sm=-.3+.55*ease((u-1)/1.2),up=.10,lo=.3,p12=[.14,-.06],p17=tear(t,q-.3+0*u,2.4),p18=.97,p32=COAT,p38=1)],OUT,[0,-.04,9,4.8],()),rain=1)
def duo(sa,sb):
    return lambda t,u:([act(0,t,sa,pos=(1.42,.10,0),body=-.62,yaw=-.42,sm=.35,up=.18,gx=-.12,gy=-.05,p12=[.06,-.02]),act(1,t,sb,pos=(-1.42,-.22,.1),body=.62,yaw=.42,sm=.2,up=.10,gx=.12,gy=.05,p12=[.08,-.03],p32=COAT,p38=1)],TWO,[0,-.85,9,2.62],())
shot(A(15)-.25,'hall',duo(1,0))
q=A(15)+(B(15)-A(15))*.52
shot(q,'hall',lambda t,u:([act(0,t,1,yaw=.05,sm=.25,up=.20,lo=.15,p12=[.10,-.05],p18=.95)],WARM,[0,-.15,9,4.4],()))
shot(A(16)-.20,'rain',lambda t,u:([act(1,t,1,yaw=-.05,sm=.35,up=.16,lo=.35,p12=[.13,-.05],p17=.97,p18=.97,p32=COAT,p38=1)],OUT,[0,-.12,9,4.5],()),rain=1)
shot(A(17)-.28,'hall',duo(1,1))
shot(A(19)-.22,'hall',lambda t,u:([act(0,t,1,yaw=.02,rol=-.05,sm=.50,up=.24,lo=.30,p12=[.08,-.04],p18=.95)],WARM,[0,-.06,9,4.8],()))
q=B(19)-.05
shot(q,'rain',lambda t,u:([act(1,t,0,yaw=-.04,pit=.02,sm=.2+.55*ease(u/.7),up=.22,lo=.45,p14=.03*ease(u/.6),p12=[.13,-.05],p17=tear(t,q,1.6),p18=.97,p32=COAT,p38=1)],OUT,[0,-.05,9,4.8],()),rain=1)
TB=[[0,0,-3.40,1.0,3.4,.85,1.5,.06,.30,.15,.07,0],[1,-.80,-2.10,1.45,.44,.14,0,0,.80,.76,.68,0],[1,.80,-2.10,1.45,.44,.14,0,0,.30,.42,.60,0]]
shot(A(20)-.35,'kit',lambda t,u:([act(0,t,0,pos=(1.36,.0,-.3),body=-.50,yaw=-.40,sm=.75,up=.24,lo=.3,gx=-.1,p14=.04*(math.sin(t*3)>0)),act(1,t,0,pos=(-1.36,-.25,-.2),body=.50,yaw=.40,sm=.85,up=.20,lo=.35,gx=.1,p14=.05)],TWO,[0,-.80,9,2.55],TB),txt='end',z=(1.05,1.0))
def tone(x):
    x=x*1.02;x=np.clip((x*(2.51*x*.62+.03))/(x*(2.43*x*.62+.59)+.14),0,1);return x**(1/2.2)
# ---- captions
F='Poppins'
def chunks():
    out=[]
    for l in LN:
        ws=l['s'].split();wt=[len(w.strip('.,?'))+1.6+(3.2 if w[-1] in '.?' else 2.0 if w[-1]==',' else 0) for w in ws];tot=sum(wt)-(3.2 if ws[-1][-1] in '.?' else 0);t=l['a'];it=[]
        for w,q in zip(ws,wt):d=(l['b']-l['a'])*q/tot;it.append((w,t));t+=d
        cur=[]
        for j,(w,tt) in enumerate(it):
            cur.append((w,tt))
            if w[-1] in '.?' or (w[-1]==',' and len(cur)>2) or (sum(len(a)+1 for a,_ in cur)>=20 and j<len(it)-2):out.append(cur);cur=[]
        if cur:out.append(cur)
    r=[]
    for i,c in enumerate(out):r.append((c[0][1],(out[i+1][0][1] if i+1<len(out) else T),c))
    ends=[l['b'] for l in LN]
    return [(a,min([b]+[e+.45 for e in ends if e>c[-1][1]-.01][:1]),c) for a,b,c in r]
CH=chunks();OW,OH=1080,1920
def caps(img,t):
    c_=[x for x in CH if x[0]-.03<=t<x[1]]
    if not c_:return img
    ws=c_[-1][2];y0,h=1370,300;s,c=cv_(OW,h);c.select_font_face(F,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(76);sp=c.text_extents('a a')[4]-2*c.text_extents('a')[4]
    w=[c.text_extents(a)[4] for a,_ in ws];tot=sum(w)+sp*(len(w)-1);rows=[list(range(len(w)))]
    if tot>900:
        best=min(range(1,len(w)),key=lambda k:abs(sum(w[:k])-sum(w[k:])));rows=[list(range(best)),list(range(best,len(w)))]
    y=100 if len(rows)==2 else 140
    for r_ in rows:
        x=(OW-sum(w[i] for i in r_)-sp*(len(r_)-1))/2
        for i in r_:
            on=t>=ws[i][1]-.03;pop=1+.07*max(0,1-(t-ws[i][1])/.16) if on else 1
            c.save();c.translate(x+w[i]/2,y);c.scale(pop,pop);c.translate(-w[i]/2,0);c.move_to(0,0);c.text_path(ws[i][0]);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgba(.05,.03,.01,.95);c.set_line_width(17);c.stroke_preserve();c.set_source_rgba(*((1,.84,.10) if on else (.93,.86,.62)),1);c.fill();c.restore();x+=w[i]+sp
        y+=94
    a=np.frombuffer(s.get_data(),np.uint8).reshape(h,OW,4).astype(np.float32);al=a[...,3:]/255;img[y0:y0+h]=(img[y0:y0+h]*(1-al)+a[...,:3]*al).astype(np.uint8);return img
def seg(t):
    k=0
    for i,s in enumerate(S):
        if t>=s[0]:k=i
    return k,(S[k+1][0] if k+1<len(S) else T)
yy,xx=np.mgrid[0:OH,0:OW].astype(np.float32);VIG=(1-.42*np.clip((((xx/OW-.5)/.72)**2+((yy/OH-.47)/.74)**2),0,1.4)**1.3)[...,None]
GR=[np.random.default_rng(i).normal(0,2.2,(OH//2,OW//2,1)).astype(np.float32) for i in range(6)];GR=[cv2.resize(g,(OW,OH))[...,None] for g in GR]
def overlay(kind,im,t,u,z):
    s,c=cv_(OW,OH);M=lambda x,y:((x-BW/2)*OW/864*z+OW/2,(y-BH/2)*OW/864*z+OH/2)
    if kind=='clock':
        c.select_font_face('DejaVu Sans Mono',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);x,y=M(480,890);q=ease((u-1.05)/.01);txt='9:00' if u<1.0 else '9:04' if u<1.45 else '9:11' if u<1.9 else '9:20'
        for a,lw in((.10,60),(.16,30),(1,0)):
            c.set_font_size(218*z);e=c.text_extents(txt);c.move_to(x-e[2]/2-e[0],y+e[3]/2);c.text_path(txt);c.set_line_join(cairo.LINE_JOIN_ROUND);c.set_source_rgba(1,.30,.16,a)
            if lw:c.set_line_width(lw);c.stroke()
            else:c.fill()
    if kind=='photo':
        m=74;c.rectangle(0,0,OW,OH);c.rectangle(OW-150,300,-(OW-300),1000);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);g=cairo.LinearGradient(0,0,0,OH);g.add_color_stop_rgb(0,.30,.18,.10);g.add_color_stop_rgb(1,.14,.08,.05);c.set_source(g);c.fill()
        c.rectangle(150-m/2,300-m/2,OW-300+m,1000+m);c.set_line_width(m);g=cairo.LinearGradient(100,250,1000,1350);g.add_color_stop_rgb(0,.86,.62,.30);g.add_color_stop_rgb(.5,.48,.28,.12);g.add_color_stop_rgb(1,.72,.48,.22);c.set_source(g);c.stroke();c.rectangle(150,300,OW-300,1000);c.set_line_width(8);c.set_source_rgba(.1,.05,.02,.8);c.stroke()
        c.move_to(150,300);c.line_to(430,300);c.line_to(210,1300);c.line_to(150,1300);c.close_path();c.set_source_rgba(1,1,1,.08);c.fill()
        c.select_font_face('Caveat');c.set_font_size(96);e=c.text_extents('Rosie');c.move_to(OW/2-e[2]/2,1262);c.set_source_rgba(1,.95,.85,.95);c.show_text('Rosie')
    if kind=='end':
        for i in range(2):
            for j in range(4):
                p=(u*.45+j*.25)%1;x=(OW*.265 if i==0 else OW*.735)+22*math.sin(p*6+j+i);y=1330-190*p;g=cairo.RadialGradient(x,y,0,x,y,46);g.add_color_stop_rgba(0,1,1,1,.13*math.sin(p*3.14));g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.arc(x,y,46,0,7);c.fill()
    a=np.frombuffer(s.get_data(),np.uint8).reshape(OH,OW,4).astype(np.float32);al=a[...,3:]/255;return im*(1-al)+a[...,2::-1]*al
memo={}
def raw(k,tq,sc=.85):
    key=(k,round(tq,4))
    if key not in memo:
        memo.clear();a,n,f,rain,txt,z=S[k];cs,L,cam,pr=f(tq,tq-a);memo[key]=ren(cs,L,cam,int(W*sc),int(H*sc),pr) if cs else np.zeros((int(H*sc),int(W*sc),4),np.float32)
    return memo[key]
def frame(n,sc=.85):
    t=n/FPS;k,e=seg(t);a,nm,f,rain,txt,z=S[k];u=t-a;D=e-a;tq=max(a,(n//ST*ST)/FPS);o=raw(k,tq,sc);p=ease(.15+.7*u/D) if D>0 else 0;q=z[0]+(z[1]-z[0])*(u/D)
    b=BG(nm);zb=1+(q-1)*.55;M=np.float32([[OW/864*zb,0,0],[0,OW/864*zb,0]]);M[0,2]=OW/2-BW/2*M[0,0]-10*(u/D-.5);M[1,2]=OH/2-BH/2*M[1,1];im=cv2.warpAffine(b,M,(OW,OH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if nm=='door' or rain:im=im.copy()
    r=OW/(W*sc);C=np.float32([[r*q,0,OW/2-W*sc/2*r*q],[0,r*q,OH/2-H*sc*.42*r*q-OH*.08]]);c=cv2.warpAffine(o,C,(OW,OH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);al=np.clip(c[...,3:],0,1);im=np.maximum(c[...,:3],0)+im*(1-al)
    if rain:
        w=0
        for s_,v,g in((1.0,1500,.34),(1.9,2300,.50)):
            off=int((t*v/s_)%1024);R_=RAIN[1024-off:1024-off+int(OH/s_)+2,int(40*s_):int(40*s_)+int(OW/s_)+2];w=w+cv2.resize(R_,(OW,OH))*g
        im=im+w[...,None]*np.float32([.35,.42,.55])
    im=tone(im);im=im*VIG*255
    if txt:im=overlay(txt,im,t,u,1+(q-1)*.55)
    im=im+GR[n%6]
    fl=min(1,t/.0001 if t>0 else 1)*min(1,max(0,(T-t)/.35));im=im*fl
    if t>A(20)-.35: im=im*min(1,.15+(t-(A(20)-.35))/.35)
    img=np.clip(im,0,255).astype(np.uint8)[...,::-1].copy();return caps(img,t)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='stills':
        ts=[float(x) for x in sys.argv[2:]] or [s[0]+min(1.2,(seg(s[0]+.001)[1]-s[0])*.6) for s in S]
        ims=[cv2.resize(frame(int(t*FPS),.5),(270,480),interpolation=cv2.INTER_AREA) for t in ts];n=9
        rows=[np.hstack(ims[i:i+n]+[np.zeros_like(ims[0])]*(n-len(ims[i:i+n]))) for i in range(0,len(ims),n)];cv2.imwrite('sheet.jpg',np.vstack(rows));print(len(S),'shots',T)
    if m=='part':
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s {OW}x{OH} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p tmp_{out}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();p.wait();os.rename('tmp_'+out,out)
    if m=='n':print(int(T*FPS))
