# reads lines.py in the film folder, writes voice.wav and time.json
import numpy as np, soundfile as sf, json, os
from kokoro_onnx import Kokoro
from scipy.signal import butter, sosfilt, resample_poly
W=os.environ['WH']+'/'; k=Kokoro(W+'kokoro-v1.0.onnx',W+'voices-v1.0.bin')
V={'N':('BLEND',1.0,'en-us'),'M':('am_puck',1.12,'en-us'),'W':('af_bella',1.06,'en-us'),'A':('af_nicole',1.0,'en-us')}
exec(open('lines.py').read())
SR=24000; out=[]; t=.04; T=[]; out=np.zeros(int(SR*90))
bp=butter(4,[380,3300],'bandpass',fs=SR,output='sos'); rng=np.random.default_rng(1)
for row in L:
    key,w,s,p,f,rad=row[:6]; cap=row[6] if len(row)>6 else None
    v,sp,lg=V[w]; v=k.get_voice_style('af_kore')*.45+k.get_voice_style('af_aoede')*.55 if v=='BLEND' else v; a,sr=k.create(s,voice=v,speed=sp*f,lang=lg); assert sr==SR
    z=np.where(np.abs(a)>.012)[0]; a=a[max(0,z[0]-200):z[-1]+900]
    a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
    if w=='N':   # softer: a little warmth, less edge
        lo=sosfilt(butter(2,260,'lowpass',fs=SR,output='sos'),a); hi=sosfilt(butter(2,3600,'highpass',fs=SR,output='sos'),a); a=a+.22*lo-.30*hi; a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
    if rad:
        a=sosfilt(bp,a); a=np.tanh(a*7)/7*1.5+rng.normal(0,.0035,len(a)); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.125
    i=int(t*SR); out[i:i+len(a)]+=a; d=len(a)/SR
    n=int(d*30)+1; e=[float(np.sqrt(np.mean(a[int(j*SR/30):int((j+1)*SR/30)]**2)+1e-9)) if int(j*SR/30)<len(a) else 0 for j in range(n)]; m=max(e)
    q=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'))<.012; gaps=[];i0=None
    for j in range(0,len(a),120):
        if q[j] and i0 is None:i0=j
        if (not q[j] or j+120>=len(a)) and i0 is not None:
            if (j-i0)/SR>.07 and i0>SR*.1 and j<len(a)-SR*.1:gaps.append([round(i0/SR,3),round(j/SR,3)])
            i0=None
    T.append(dict(s=key,w=w,x=s,cap=cap,gaps=gaps,g=gaps[0][1] if gaps else round(d*.5,3),t=round(t,3),d=round(d,3),env=[round(x/m,2) for x in e])); print(key,round(t,2),round(d,2),gaps); t+=d+p
sf.write('voice.wav',np.clip(resample_poly(out[:int(t*SR)],2,1),-1,1),48000); 
json.dump(dict(total=round(t,3),lines=T),open('time.json','w')); print('TOTAL',round(t,2),'seconds (must be 62 to 68)')
