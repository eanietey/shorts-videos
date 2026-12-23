from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');S=k.get_voice_style;sr=48000;rg=np.random.default_rng(5)
st=S('bm_george')*.7+S('bm_lewis')*.3;p=.94
L=[("Most of what frightened you today, never happened.",.8),("The message that said, we need to talk.",.5),("The reply that took too long.",.75),
("Your mind finished the story, before life did.",.95),("Nearly two thousand years ago, Seneca wrote to a friend, about fear.",.7),
("We suffer more often in imagination, than in reality.",1.1),("He never said the danger isn't real. He said, do not be unhappy, before the crisis comes.",.95),
("So before you run from the shadow,",.45),("look at what is standing by the candle.",1.7),("Some fears are only small things, standing close to the light.",3.2)]
ir=rg.normal(0,1,int(.9*sr))*np.exp(-np.arange(int(.9*sr))/sr*7);ir/=np.sqrt((ir**2).sum())
seg=[np.zeros(int(.12*sr))];T=[];t=.12
for s,pa in L:
    a,_=k.create(s,voice=st,speed=.87/p,lang='en-gb');a=resample_poly(np.asarray(a,float),200,int(100*p))
    z=np.where(abs(a)>.01)[0];a=a[max(0,z[0]-900):z[-1]+4500];T.append((t,t+len(a)/sr,s));seg+=[a,np.zeros(int(pa*sr))];t+=len(a)/sr+pa
a=np.concatenate(seg);a=sosfilt(butter(2,70,'high',fs=sr,output='sos'),a)
lo=sosfilt(butter(1,200,fs=sr,output='sos'),a);hi=sosfilt(butter(1,5500,'high',fs=sr,output='sos'),a);a=a+.5*lo+.2*hi;a/=abs(a).max()
e=np.sqrt(np.convolve(a*a,np.ones(1200)/1200,'same'))+1e-4;a*=np.minimum(1,(.16/e)**.4);a=np.tanh(1.4*a)/np.tanh(1.4);a=a+.08*fftconvolve(a,ir)[:len(a)];a/=abs(a).max()
sf.write('voice.wav',a,sr);json.dump(T,open('t.json','w'));json.dump(len(a)/sr,open('end.json','w'))
for q in T: print(round(q[0],2),round(q[1],2),q[2][:40])
print(len(a)/sr)
