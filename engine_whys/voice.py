import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
import os; W=os.environ['LW']+'/'; k=Kokoro(W+'kokoro-v1.0.onnx',W+'voices-v1.0.bin'); g=k.get_voice_style
v=g('am_michael')*.6+g('am_fenrir')*.4; UP=.96; SR=48000
# scene, text, pause after, speed
exec(open('lines.py').read())   # L = [(key, words, pause after, speed)]
t=.12; out=[]; T=[]
for s,tx,p,sp in L:
    x,sr=k.create(tx,voice=v,speed=sp,lang='en-us')
    sr=int(sr*UP); i=np.where(np.abs(x)>.012)[0]; x=x[max(0,i[0]-200):i[-1]+1200]
    n=int(len(x)*SR/sr); y=np.interp(np.arange(n)*sr/SR,np.arange(len(x)),x); y=y*.13/np.sqrt(np.mean(y[np.abs(y)>.02]**2))
    # pauses inside the line, to time the words
    out.append((t,y)); e=np.sqrt(np.convolve(y**2,np.ones(960)/960,'same')); q=e<.012; gaps=[];a=None
    for j in range(0,len(q),240):
        if q[j] and a is None:a=j
        if not q[j] and a is not None:
            if (j-a)/SR>.09 and a>4800:gaps.append((round(a/SR,3),round(j/SR,3)))
            a=None
    T.append(dict(s=s,t=round(t,3),d=round(len(y)/SR,3),text=tx,gaps=gaps)); t+=len(y)/SR+p
N=int(t*SR); b=np.zeros(N)
for a,y in out: i=int(a*SR); b[i:i+len(y)]+=y[:N-i]
sf.write('voice.wav',b,SR); json.dump(dict(total=t,lines=T),open('time.json','w'),indent=1)
print(round(t,2)); [print(x['s'],x['t'],x['d'],x['gaps']) for x in T]
