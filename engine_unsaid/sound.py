"""Voice, music and sound effects. All music and effects are made here from scratch, so nothing is licensed."""
import numpy as np,json,os,random,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000
def make(ST,LN):
    from kokoro_onnx import Kokoro
    M=os.environ.get('MODEL','/home/claude/wisdom');k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');S=k.get_voice_style;st=S('bf_emma')*.65+S('af_heart')*.35   # this channel's own voice
    rg=np.random.default_rng(3);seg=[np.zeros(int(.10*SR))];t=.10;T=[];CUT=[]
    for i,(si,l) in enumerate(LN):
        a,sr=k.create(l['t'],voice=st,speed=ST.get('speed',.93),lang='en-gb');a=resample_poly(np.asarray(a,float),2,1);z=np.where(abs(a)>.01)[0];a=a[max(0,z[0]-700):z[-1]+3800];T.append((t,t+len(a)/SR));seg+=[a,np.zeros(int(l['pause']*SR))];t+=len(a)/SR+l['pause']
        if i==0 or LN[i-1][0]!=si: CUT.append(max(0,T[-1][0]-.30))
    a=np.concatenate(seg);a=sosfilt(butter(2,85,'high',fs=SR,output='sos'),a);a=a+.22*sosfilt(butter(1,220,fs=SR,output='sos'),a)+.16*sosfilt(butter(1,5000,'high',fs=SR,output='sos'),a);a/=abs(a).max();e=np.sqrt(np.convolve(a*a,np.ones(1200)/1200,'same'))+1e-4;a*=np.minimum(1,(.18/e)**.38);v=np.tanh(1.3*a)/np.tanh(1.3);v/=abs(v).max()
    N=len(v);D=N/SR;json.dump({'T':T,'end':D},open('t.json','w'));tt=np.arange(N)/SR;L=np.zeros(N);R=np.zeros(N);hz=lambda m:440*2**((m-69)/12);rr=random.Random(5)
    def add(x,at,g,p=.5):
        i=int(at*SR)
        if i<0 or i>=N:return
        x=x[:N-i];L[i:i+len(x)]+=x*g*(1-p)*1.4;R[i:i+len(x)]+=x*g*p*1.4
    n=lambda s:np.arange(int(s*SR))/SR
    def keys(m,s=2.6): u=n(s);f=hz(m);return (np.sin(2*np.pi*f*u+1.1*np.exp(-u*5)*np.sin(2*np.pi*f*2*u))*np.exp(-u*1.7)+.18*np.sin(2*np.pi*f*3*u)*np.exp(-u*5))*(1-np.exp(-u*300))
    # music: warm electric keys at 80 bpm, soft pad and a round bass
    K=1-(ST.get('speed',.93)-.93)*.625;bt=60/80;ch=[(50,57,61,64,66),(47,54,57,61,64),(43,50,54,57,61),(45,52,57,59,64)];bar=4*bt
    for b in range(int(D/bar)+1):
        c=ch[b%4];s0=b*bar;lift=1+.35*(s0>D*.80)
        for m in c[1:]:
            u=n(bar+1.2);en=np.clip(u/1.0,0,1)*np.clip((bar+1.2-u)/1.2,0,1)
            for d,p in((-.7,.25),(.7,.75)): add(np.sin(2*np.pi*(hz(m)+d*.4)*u)*en,s0,.022*lift,p)
        u=n(bar);add(np.sin(2*np.pi*hz(c[0]-12)*u)*np.clip(u/.03,0,1)*np.exp(-u*.7),s0,.13)
        for q,o in((0,1),(1.5,3),(2.5,2),(3.5,4)): add(keys(c[o]+12*(o>2)*(b%2)),s0+q*bt+rr.uniform(-.01,.02),.050*lift,.35+.3*rr.random())
        if s0>CUT[2]-1 and s0<D-6:
            for q in range(4): u=n(.09);add(rg.normal(0,1,len(u))*np.exp(-u*70),s0+(q+.5)*bt,.010,.62);
    # effects
    if os.environ.get('MUSIC'):   # the music on its own, to listen to
        m=np.stack([L,R],1);ir=rg.normal(0,1,(int(1.9*SR),2))*np.exp(-np.arange(int(1.9*SR))/SR*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));m=m*.8+.33*np.stack([fftconvolve(m[:,i],ir[:,i])[:N] for i in(0,1)],1);m*=(np.clip((D-tt)/2.5,0,1)*np.clip(tt/.05,0,1))[:,None];sf.write(os.environ['MUSIC'],m/abs(m).max()*.9,SR);return
    def whoosh(s=.5): u=n(s);x=rg.normal(0,1,len(u));x=sosfilt(butter(2,[350,2600],'band',fs=SR,output='sos'),x);return x*np.sin(np.pi*u/s)**2
    def chime(m): u=n(1.8);return sum(np.sin(2*np.pi*hz(m)*r*u)*np.exp(-u*q)*g for r,q,g in((1,2.6,1),(2.0,4,.4),(3.01,6,.2)))*(1-np.exp(-u*500))
    def pop(f=420): u=n(.13);return np.sin(2*np.pi*(f*u+f*1.8*u*u))*np.exp(-u*26)
    def thump(): u=n(.28);return np.sin(2*np.pi*(62*u-40*u*u))*np.exp(-u*13)
    def brick(): u=n(.12);return (np.sin(2*np.pi*150*u)*.8+rg.normal(0,.35,len(u)))*np.exp(-u*42)
    ty=[s['type'] for s in ST['scenes']];first={};q=0
    for i,s in enumerate(ST['scenes']): first[s['type']]=T[q:q+len(s['lines'])];q+=len(s['lines'])
    for c in CUT[1:]: add(whoosh(),c-.06,.055,.5)
    num=[s for s in ST['scenes'] if s.get('n')]
    for i,s in enumerate(num): add(chime([74,76,78,81,83][i]),first[s['type']][0][0]-.02,.075,.5)
    add(chime(86),.15,.05,.6)
    def beats(a,b,g=.20):
        x=a
        while x<b: add(thump(),x,g);add(thump(),x+.20,g*.6);x+=1.12
    beats(.4,2.2,.16)
    if 'leak' in first:
        a=first['leak'][0][0]-K*.3
        for j in range(12): add(brick(),a+.04+j*.055,.05,.3+.04*j)
        add(whoosh(1.4),a+1.6,.05)
    if 'gaze' in first: add(pop(620),first['gaze'][0][0]+K*1.40,.10,.7);beats(first['gaze'][1][0]+K*1.9,first['gaze'][1][1],.15)
    if 'near' in first:
        for d_ in(.45,1.55,3.05): add(brick(),first['near'][1][0]+K*d_,.10,.6)
    if 'mirror' in first: add(pop(520),first['mirror'][1][0]+K*.3,.05,.3);add(pop(520),first['mirror'][1][0]+K*.72,.05,.7);add(chime(88),first['mirror'][1][0]+K*2.3,.02,.3);add(chime(88),first['mirror'][1][0]+K*2.72,.02,.7)
    if 'words' in first: add(pop(330),first['words'][1][0]+K*.62,.08,.6);add(pop(560),first['words'][1][0]+K*2.1,.11,.55);add(chime(90),first['words'][2][0]+K*.3,.04,.6)
    if 'wall' in first:
        a=first['wall'][0][0]+K*1.0
        for j in range(12): add(brick(),a+.1+j*.055,.085,.5)
        beats(first['wall'][1][0]+K*1.6,first['wall'][1][1]+K*.4,.24)
    if 'crowd' in first: add(chime(81),first['crowd'][1][0]+K*2.2,.07);add(chime(86),first['crowd'][1][0]+K*2.45,.05,.7)
    if 'sign' in first: add(chime(78),first['sign'][0][0]-K*.1,.05,.4);add(pop(520),first['sign'][2][0]+K*.74,.12)
    ir=rg.normal(0,1,(int(1.9*SR),2))*np.exp(-np.arange(int(1.9*SR))/SR*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));m=np.stack([L,R],1);m=m*.8+.33*np.stack([fftconvolve(m[:,i],ir[:,i])[:N] for i in(0,1)],1)
    e=np.convolve(abs(v),np.ones(9600)/9600,'same');duck=1-.42*np.clip(e/.06,0,1);x=v[:,None]*.80+.022*np.stack([fftconvolve(v,ir[:,i])[:N] for i in(0,1)],1)+m*.95*duck[:,None];x*=(np.clip((D-tt)/.9,0,1)*np.clip(tt/.02,0,1))[:,None];sf.write('mix.wav',x/abs(x).max()*.9,SR);print('length %.1f s'%D,'music/voice rms',round(float(np.sqrt((m**2).mean())/np.sqrt((v**2).mean())),3))
