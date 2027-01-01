import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
from scipy.signal import butter, sosfilt, resample_poly
E='/home/claude/work/'; k=Kokoro(E+'kokoro-v1.0.onnx',E+'voices-v1.0.bin')
V={'N':('BLEND',1.0,'en-us'),'M':('am_puck',1.12,'en-us'),'W':('af_bella',1.06,'en-us'),'A':('af_nicole',1.0,'en-us')}
# key, who, words, pause after, speed factor, radio?
L=[('what','M',"What do you want to eat?",.10,1.06,1),
('any','W',"Anything. I'm not picky.",.22,1,1),
('crash','N',"Two hours later, they crashed.",.42,1.02,0),
('notfine','N',"She was, picky.",.34,.95,0),
('pizza','M',"Pizza?",.12,1,1),('p2','W',"Again? What are we, nine?",.16,1.04,1),
('sushi','M',"Sushi?",.12,1,1),('s2','W',"From where? The gas station?",.16,1.04,1),
('june','M',"Okay, food critic.",.12,1.04,1),
('taco','M',"Tacos?",.12,1,1),('t2','W',"I had tacos, in March.",.18,1.02,1),
('nots','M',"Fine. What don't you want?",.14,1.04,1),('nw','W',"Whatever you say next.",.26,1,1),
('burger','M',"Burgers?",.18,1,1),('ify','W',"Wow. If you want.",.42,.94,1),
('expert','N',"Experts agree. If you want, means no.",.34,1,0),
('fine','N',"It's fine, means run.",.62,1,0),('nothun','N',"I'm not hungry, means starving.",.78,1,0),
('alt','N',"Seven fifteen. Losing altitude.",.2,1.04,0),
('low','A',"Low snacks. Low snacks.",.10,1.05,1),
('said','M',"I said pizza!",.08,1.08,1),('wrong','W',"You said it wrong!",.10,1.06,1),
('you','M',"Then you pick, your highness!",.08,1.1,1),('last','W',"I picked you! Look how that's going!",.14,1.08,1),('when','M',"Okay, that was personal.",.15,1.04,1),
('lost','N',"Seven fifty one. Contact lost.",.7,.98,0),
('sink','N',"They were found at the sink. Eating cereal. From the box. Like raccoons.",.35,1,0),
('star','M',"Five stars.",.14,1,0),('serv','W',"The service is terrible.",.4,1,0),
('phone','N',"Then investigators opened his phone.",.32,1,0),
('tue','N',"On Tuesday, she sent him the exact restaurant.",.28,1,0),
('thumb','N',"He replied, with a thumbs up.",.30,.96,0),
('read','N',"He did not read it.",.5,.96,0),
('rem','W',"Oh, I remembered. I was just enjoying the show.",.28,1,0),
('evil','M',"You're evil.",.14,1,0),('pay','W',"You're paying.",.16,.95,0),
('card','M',"With what? You have my card.",.16,1.04,0),('know','W',"I know.",.55,.92,0),
('cause','N',"Cause of crash. Pilot error.",.95,.97,0),
('send','N',"Send this to the pilot.",1.25,1,0)]
SR=24000; out=[]; t=.04; T=[]; out=np.zeros(int(SR*90))
bp=butter(4,[380,3300],'bandpass',fs=SR,output='sos'); rng=np.random.default_rng(1)
for key,w,s,p,f,rad in L:
    v,sp,lg=V[w]; v=k.get_voice_style('af_kore')*.45+k.get_voice_style('af_aoede')*.55 if v=='BLEND' else v; a,sr=k.create(s,voice=v,speed=sp*f,lang=lg); assert sr==SR
    z=np.where(np.abs(a)>.012)[0]; a=a[max(0,z[0]-200):z[-1]+900]
    a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
    if w=='N':   # softer: a little warmth, less edge
        lo=sosfilt(butter(2,260,'lowpass',fs=SR,output='sos'),a); hi=sosfilt(butter(2,3600,'highpass',fs=SR,output='sos'),a); a=a+.22*lo-.30*hi; a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
    if rad:
        a=sosfilt(bp,a); a=np.tanh(a*7)/7*1.5+rng.normal(0,.0035,len(a)); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.125
    i=int(t*SR); out[i:i+len(a)]+=a; d=len(a)/SR
    n=int(d*30)+1; e=[float(np.sqrt(np.mean(a[int(j*SR/30):int((j+1)*SR/30)]**2)+1e-9)) if int(j*SR/30)<len(a) else 0 for j in range(n)]; m=max(e)
    T.append(dict(s=key,w=w,x=s,t=round(t,3),d=round(d,3),env=[round(x/m,2) for x in e])); print(key,round(t,2),round(d,2)); t+=d+p
sf.write('voice.wav',np.clip(resample_poly(out[:int(t*SR)],2,1),-1,1),48000); 
W={'cause':.60,'expert':.74,'thumb':.45}   # where the key word starts, as a share of the line
for l in T:
    e=l['env'];f=W.get(l['s'],.5)*(len(e)-3);lo=int(max(2,f-7));hi=int(min(len(e)-4,f+5));q=min(range(lo,hi+1),key=lambda j:e[j]+abs(j-f)*.012)
    while q<hi and e[q+1]<.12:q+=1
    l['g']=round((q+1)/30,3)
    if l['s'] in W:print(l['s'],l['d'],l['g'],e)
json.dump(dict(total=round(t,3),lines=T),open('time.json','w')); print('total',t)
