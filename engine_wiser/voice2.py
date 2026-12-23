from kokoro_onnx import Kokoro
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');S=k.get_voice_style;sr=48000;rg=np.random.default_rng(5)
st=S('bm_george')*.7+S('bm_lewis')*.3;p=.94
L=[("They liked you more than you think.",.8),("You leave a conversation, and your mind begins the trial.",.4),("Why did I say that? Why did I laugh like that?",.8),
("In 2018, psychologists paired up strangers, and let them talk.",.5),("Then each person guessed how much the other had liked them.",.5),("On average, they guessed too low.",.85),
("It's called, the liking gap.",.55),("You heard every one of your doubts. The other person never did.",.85),("So when tonight's replay begins, remember who is telling the story.",1.3),
("You are the only one in the room, who can hear your critic.",3.1)]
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
