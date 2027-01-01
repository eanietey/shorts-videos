import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
from scipy.signal import butter, sosfilt, resample_poly
E='/home/claude/work/'; k=Kokoro(E+'kokoro-v1.0.onnx',E+'voices-v1.0.bin')
V={'N':('BLEND',1.0,'en-us'),'M':('am_puck',1.12,'en-us'),'W':('af_bella',1.06,'en-us'),'A':('af_nicole',1.0,'en-us')}
# key, who, words, pause after, speed factor, radio?
L=[('h1','M',"New year. No more fighting.",.06,1.04,0),
('h2','W',"I don't fight. You fight.",.34,1.02,0),
('h3','N',"It lasted, eleven seconds.",.40,1,0),
('h3b','N',"A personal best.",.36,1,0),
('h4','N',"So this time, they made rules.",.30,1,0),
('r1','N',"Rule one. Nobody says, I'm fine.",.16,1,0),('r1w','W',"Fine.",.62,.95,0),
('r2','N',"Rule two. Nobody brings up the past.",.14,1,0),('r2w','W',"What, like Cancun?",.10,1,0),('r2m','M',"We don't talk about Cancun!",.55,1.06,0),
('r3','N',"Rule three. Nobody goes to bed angry.",.38,1,0),
('r4','N',"Rule four. Nobody rolls their eyes.",.30,1,0),('r4w','W',"I didn't say anything!",.12,1.04,0),('r4m','M',"I heard it.",.55,1,0),
('b1','N',"It is now, four in the morning.",.30,1,0),('b2','M',"Are you still mad?",.16,.96,0),('b3','W',"I'm not mad. I'm awake.",.16,.96,0),
('b4','M',"That's your mad voice.",.12,1,0),('b5','W',"This, is my nice voice.",.28,.92,0),
('b6','M',"Want to talk about it?",.14,.98,0),('b7','W',"I already did. In my head. You lost.",.50,.96,0),
('x0','N',"So they settled it, like adults.",.45,1,0),
('x1','M',"You said, five minutes!",.14,1.06,0),('x2','W',"I was dressed! In my head!",.16,1.06,0),
('x3','M',"You ate my leftovers!",.14,1.06,0),('x4','W',"They were mine. Spiritually.",.16,1.02,0),
('x4n','N',"Round two.",.22,1,0),('x7','M',"You said nothing was wrong!",.12,1.06,0),('x8','W',"And you believed me?",.16,1.04,0),
('x5','M',"You missed our midnight kiss!",.14,1.06,0),('x6','W',"I was winning an argument!",.62,1.06,0),
('n1','N',"Then she found his list.",.34,1,0),
('n2','W',"Go to the gym. Save money. Let her win?",.34,.98,0),('n3','M',"It's going great.",.30,1,0),('n4','W',"You didn't let me. I won.",.38,.96,0),
('n5','N',"Days without a fight. One.",.40,1,0),
('e1','M',"See? I told you so.",.62,1,0),('e1w','W',"You started it.",.40,.96,0),
('e2','N',"Send this, to the one who started it.",1.35,1,0)]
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
W={'n5':.78,'r1w':.3}
for l in T:
    e=l['env'];f=W.get(l['s'],.5)*(len(e)-3);lo=int(max(2,f-7));hi=int(min(len(e)-4,f+5));q=min(range(lo,hi+1),key=lambda j:e[j]+abs(j-f)*.012)
    while q<hi and e[q+1]<.12:q+=1
    l['g']=round((q+1)/30,3)
    if l['s'] in W:print(l['s'],l['d'],l['g'],e)
json.dump(dict(total=round(t,3),lines=T),open('time.json','w')); print('total',t)
