import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'.');from lines import L
from kokoro_onnx import Kokoro
import subprocess
k=Kokoro('/home/claude/wisdom/kokoro-v1.0.onnx','/home/claude/wisdom/voices-v1.0.bin')
SR=24000;out=[];t=.12;J=[];out.append(np.zeros(int(.12*SR),np.float32))
for i,(w,s,m,sp,g) in enumerate(L):
    v={'M':'bf_emma','W':'bm_george'}[w]
    a,_=k.create(s,voice=v,speed=sp*1.04,lang='en-gb')
    if w=='W':   # older: a touch lower
        sf.write('/tmp/a.wav',a,SR);subprocess.run('ffmpeg -nostdin -v error -y -i /tmp/a.wav -af "asetrate=22200,aresample=24000,atempo=1.05" /tmp/b.wav',shell=True);a=sf.read('/tmp/b.wav',dtype='float32')[0]
    e=np.abs(a);on=np.where(e>.012)[0];a=a[max(0,on[0]-400):on[-1]+1200]
    a=a/np.sqrt((a**2).mean())*.085;a=np.clip(a,-.95,.95)
    if m=='n':a=a*.95
    J.append(dict(i=i,w=w,n=m=='n',s=s,a=round(t,3),b=round(t+len(a)/SR,3)));out+=[a,np.zeros(int(g*SR),np.float32)];t+=len(a)/SR+g
x=np.concatenate(out).astype(np.float32);sf.write('voice.wav',x,SR);json.dump(dict(L=J,T=round(t,3)),open('t.json','w'),indent=0)
for j in J:print(j['a'],j['b'],j['s'][:40])
print('T',t)
