import sys;sys.path.insert(0,'/home/claude/wisdom')
import film as F,cairocffi as C,numpy as np,cv2,math
from film import ss,glow,bg,txt,candle,head,rim,flame,AM,CW,INK,W,H,T,END
CAP=[[["Most of what","*frightened* you today"],["never happened."]],[["The message that said,"],["\u201cwe need to talk.\u201d"]],[["The reply that","took *too* *long.*"]],
[["Your mind finished","the *story*"],["before life did."]],[["Nearly two thousand","years ago,"],["Seneca wrote to","a friend about *fear.*"]],
[["We suffer more often","in *imagination*","than in reality."]],[["He never said","the danger isn\u2019t real."],["He said, do not be","unhappy before"],["the *crisis* comes."]],
[["So before you run","from the *shadow,*"]],[["look at what is standing","by the *candle.*"]],[["Some fears are only","small things","standing close","to the *light.*"]]]
CH=[]
for (a,b,s),chs in zip(T,CAP):
    n=[sum(len(r.replace('*','')) for r in ch) for ch in chs];tot=sum(n);p=0
    for ch,m in zip(chs,n): CH.append([a+(b-a)*p/tot,a+(b-a)*(p+m)/tot,ch]);p+=m
for i in range(len(CH)-1): CH[i].append(min(CH[i+1][0]-.04,CH[i][1]+.9))
CH[-1].append(END+1);F.CH=CH
g=lambda i:T[i][0]
CUT=F.CUT=[0,g(1)-.35,g(3)-.4,g(4)-.4,g(5)-.35,g(7)-.5,g(9)-.7,END]
def rabbit(c,x,b,s,k=1,ear=0,m=0):   # m=0 rabbit, m=1 horned beast (the same thing, badly lit)
    L=lambda a,z:a+(z-a)*m
    c.save();c.translate(x,b);c.scale(s,s*k);c.new_path()
    for ex,ey,rx,ry in((0,L(-.27,-.12),L(.27,.60),L(.28,.36)),(-.17,-.05,.15,.06),(.17,-.05,.15,.06),(0,L(-.60,-.62),L(.185,.165),L(.165,.21))):
        c.save();c.translate(ex,ey);c.scale(rx,ry);c.new_sub_path();c.arc(0,0,1,0,2*math.pi);c.close_path();c.restore()
    A=[(.03,-.70),(L(.04,.07),L(-.95,-.86),L(.12,.40)+ear,L(-1.18,-.80),L(.23,.44)+ear,L(-1.36,-1.24)),(L(.30,.62)+ear,L(-1.12,-.86),L(.24,.40),L(-.88,-.62),L(.155,.13),L(-.68,-.58))]
    p0=A[0];a,q=A[1],A[2]
    c.move_to(*p0);c.curve_to(*a);c.curve_to(*q);c.close_path()
    n=lambda *v:tuple(-z if i%2==0 else z for i,z in enumerate(v))       # left side drawn backwards so the shapes join
    c.move_to(*n(*q[4:6]));c.curve_to(*n(q[2],q[3],q[0],q[1],a[4],a[5]));c.curve_to(*n(a[2],a[3],a[0],a[1],p0[0],p0[1]));c.close_path()
    # neck and jagged shoulders of the beast
    if m>.02:
        c.move_to(.13,-.60);c.curve_to(.15,-.42,.42*m,-.45,.58*m+.03,-.16);c.line_to(-.58*m-.03,-.16);c.curve_to(-.42*m,-.45,-.15,-.42,-.13,-.60);c.close_path()
    c.restore()
def wall(c,x,y,a=1,r=1150):
    c.set_source_rgb(.03,.026,.03);c.paint();glow(c,x,y,r,(.80,.50,.22),.80*a);glow(c,x,y+120,r*.55,(1,.72,.38),.38*a)
def shadow(c,x,b,s,t,a=1,k=1.25,m=1):
    w=math.sin(t*6.7)*.012+math.sin(t*10.9+1)*.008
    for j,q in((1.05,.16),(1.035,.2),(1.02,.26),(1.005,.34),(.99,.55)):
        rabbit(c,x+math.sin(t*3.1)*5,b,s*j*(1+w),k,.02*math.sin(t*1.7),m);c.set_source_rgba(.018,.013,.016,q*a);c.set_fill_rule(0);c.fill()
def stage(c,b):
    q=C.LinearGradient(0,b,0,b+520);q.add_color_stop_rgb(0,.17,.095,.05);q.add_color_stop_rgb(.25,.05,.032,.028);q.add_color_stop_rgb(1,.014,.013,.016);c.set_source(q);c.rectangle(0,b,W,H-b);c.fill()
    c.set_source_rgba(1,.75,.45,.28);c.rectangle(0,b,W,3);c.fill()
def scene(c,k,t):
    u=t-CUT[k];fl=1+.05*math.sin(t*8.3)+.03*math.sin(t*13.1)
    if k==0:
        wall(c,560,640,fl);shadow(c,560,1240,800+26*u,t)
        c.set_source_rgb(.016,.014,.018);c.new_path();c.move_to(0,1130);c.curve_to(200,1085,330,1120,430,1135);c.curve_to(640,1160,820,1090,1080,1120);c.line_to(1080,1920);c.line_to(0,1920);c.close_path();c.fill()
        head(c,235,905,150,1);c.set_source_rgb(.012,.011,.015);c.fill();rim(c,235,905,150,1,.9)
    if k==1:
        bg(c,540,640,(.10,.16,.28),.8);r2=t>g(2)-.3;glow(c,540,640,620,(.35,.52,.85),.42)
        c.save();c.translate(540,650);c.rotate(-.05);x,y,w,h,r=-250,-470,500,940,62
        c.new_path();c.arc(x+w-r,y+r,r,-1.571,0);c.arc(x+w-r,y+h-r,r,0,1.571);c.arc(x+r,y+h-r,r,1.571,3.142);c.arc(x+r,y+r,r,3.142,4.712);c.close_path()
        c.set_source_rgb(.045,.06,.095);c.fill_preserve();c.set_line_width(7);c.set_source_rgba(.45,.58,.82,.55);c.stroke()
        txt(c,"23:48",0,-285,120,(.86,.9,.98),.9,'Wise Serif')
        def bub(x,y,w,h,col,a):
            c.new_path();q=34;c.arc(x+w-q,y+q,q,-1.571,0);c.arc(x+w-q,y+h-q,q,0,1.571);c.arc(x+q,y+h-q,q,1.571,3.142);c.arc(x+q,y+q,q,3.142,4.712);c.close_path();c.set_source_rgba(*col,a);c.fill()
        a=ss(.3,.8,u);bub(-210,-130,400,104,(.17,.23,.36),a);txt(c,"We need to talk.",-10,-62,48,(.93,.95,1),a,'Wise Serif')
        v=ss(g(2)-CUT[1]-.4,g(2)-CUT[1]+.1,u);bub(-60,20,265,104,(.80,.52,.24),v);txt(c,"About what?",72,88,46,(.08,.05,.03),v,'Wise Serif')
        if v>.5:
            for i in range(3):
                c.arc(-165+i*34,205+6*math.sin(t*5-i*.8),9,0,7);c.set_source_rgba(.6,.7,.9,.35+.35*math.sin(t*5-i*.8));c.fill()
            txt(c,"Read 23:21",150,170,28,(.6,.68,.82),.8*ss(.0,.8,t-g(2)-.4),'Wise Serif')
        c.restore()
    if k==2:
        wall(c,640,560,fl);shadow(c,690,1290,640+190*ss(0,4,u),t);head(c,330,560,520,1);c.set_source_rgb(.012,.011,.015);c.fill();rim(c,330,560,520,1,.9)
    if k==3:
        bg(c,540,600,(.12,.12,.17),.8);glow(c,560,820,760,AM,.42*fl)
        for x in(110,330,750,970):
            q=C.LinearGradient(x-55,0,x+55,0);q.add_color_stop_rgb(0,.03,.03,.04);q.add_color_stop_rgb(.5 if x<540 else .35,.15,.115,.09);q.add_color_stop_rgb(1,.025,.025,.035);c.set_source(q);c.rectangle(x-52,170,104,900);c.fill()
            c.set_source_rgba(0,0,0,.35);c.set_line_width(5)
            for d in(-32,-11,11,32): c.move_to(x+d,190);c.line_to(x+d,1070);c.stroke()
            c.set_source_rgb(.10,.08,.07);c.rectangle(x-74,140,148,34);c.fill()
        stage(c,1090);head(c,335,640,300,1);c.set_source_rgb(*INK);c.fill();rim(c,335,640,300,1,1)
        c.set_source_rgb(.62,.47,.30);c.new_path();c.move_to(470,1090);c.line_to(815,1090);c.line_to(780,1040);c.line_to(505,1040);c.close_path();c.fill()
        c.set_source_rgba(.2,.12,.07,.7);c.set_line_width(4)
        for i in range(3): c.move_to(535+i*4,1053+i*11);c.line_to(535+i*4+210*ss(i*.8+.3,i*.8+1.6,u),1053+i*11);c.stroke()
        candle(c,880,1090,190,66,t)
    if k==4:
        c.set_source_rgb(.02,.019,.025);c.paint();glow(c,540,780,980,(.55,.34,.16),.55*fl);shadow(c,540,1500,1000,t,.45)
        txt(c,"SENECA",520,470,58,AM,ss(.2,1,u),'Wise Serif',track=22);c.set_source_rgba(*AM,.6*ss(.4,1.2,u));c.rectangle(440,510,160,3);c.fill()
        txt(c,"Letters to Lucilius, 13. Translated by R. M. Gummere",520,1560,33,(.80,.77,.73),.85*ss(.8,1.6,u),'Wise Serif')
    if k==5:
        p=ss(.5,T[8][1]-CUT[5]+.3,u);c.save();z=1+.0*p;c.translate(0,-0*p)
        wall(c,540,640,fl);b=1090;shadow(c,540,b+30,880-90*p,t,1-.2*p,1.2,1-ss(g(8)-CUT[5]+.2,g(8)-CUT[5]+2.6,u));stage(c,b)
        a=ss(g(8)-CUT[5]-.5,g(8)-CUT[5]+.9,u);candle(c,790,b+70,210,70,t,1)
        rabbit(c,560,b+75,185);c.set_source_rgb(.10,.055,.035);c.fill()
        c.save();rabbit(c,560,b+75,185);c.clip();q=C.LinearGradient(470,0,660,0);q.add_color_stop_rgba(0,.25,.13,.07,.6*a);q.add_color_stop_rgba(.62,.86,.56,.30,.9*a);q.add_color_stop_rgba(1,1,.82,.55,a);c.set_source(q);c.paint();c.restore()
        if a>.05:
            c.set_source_rgba(.05,.03,.02,a)
            for e in(-15,15): c.arc(560+e,b+75-185*.61,5,0,7);c.fill()
            c.arc(560,b+75-185*.555,3.6,0,7);c.fill()
        c.restore()
    if k==6:
        c.set_source_rgb(.013,.012,.017);c.paint();b=1500;glow(c,540,b-60,520,AM,.30*fl)
        q=C.LinearGradient(300,0,780,0);q.add_color_stop_rgba(0,1,.7,.4,0);q.add_color_stop_rgba(.5,1,.7,.4,.5);q.add_color_stop_rgba(1,1,.7,.4,0);c.set_source(q);c.rectangle(300,b,480,2);c.fill()
        candle(c,605,b,150,50,t);rabbit(c,455,b,125);q=C.LinearGradient(395,0,520,0);q.add_color_stop_rgb(0,.20,.11,.06);q.add_color_stop_rgb(1,.93,.64,.36);c.set_source(q);c.fill()
        c.set_source_rgb(.05,.03,.02)
        for e in(-10,10): c.arc(455+e,b-125*.61,3.6,0,7);c.fill()
        txt(c,"THE WISER DARK",520,1650,36,CW,.8*ss(T[9][1]-CUT[6]+.1,T[9][1]-CUT[6]+.9,u),'Wise Serif',track=9)
F.scene=scene
if __name__=='__main__':
    if sys.argv[1]=='s':
        ims=[cv2.resize(F.frame(int(float(x)*30)),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];q=len(ims)//2;cv2.imwrite('sheet.jpg',np.vstack([np.hstack(ims[:q]),np.hstack(ims[q:2*q])]))
    else:
        import subprocess;a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(np.ascontiguousarray(F.frame(n)).tobytes())
        p.stdin.close();p.wait()
