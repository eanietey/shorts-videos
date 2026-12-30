import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
W='/home/claude/work/'; k=Kokoro(W+'kokoro-v1.0.onnx',W+'voices-v1.0.bin'); g=k.get_voice_style
v=g('am_michael')*.6+g('am_fenrir')*.4; UP=.96; SR=48000
# scene, text, pause after, speed
L=[('hook',"Why do your fingers go wrinkly in water?",.35,1.1),
('wrong',"Most people think your skin soaks up water, and swells. That's not the real reason.",.35,1.08),
('clue',"Here's the clue. When a finger's nerves are damaged, it can stay smooth.",.35,1.08),
('nerve',"So it isn't just the water. It's your nervous system.",.35,1.06),
('pore',"After a few minutes, water slips in through your sweat pores, and thins out the salt. Your nerves notice.",.3,1.08),
('squeeze',"They tell tiny blood vessels under the skin to squeeze. The vessels shrink, and pull the skin down with them. Wrinkles.",.45,1.08),
('tire',"But why do it at all? One idea: grip. Like the tread on a tire, the grooves may push water out of the way.",.35,1.08),
('marble',"In one study, people moved wet marbles faster with wrinkly fingers.",.25,1.08),
('argue',"Another study found no difference. So scientists still argue about it.",.4,1.08),
('same',"And here's the strange part. Next time, your wrinkles come back in almost the same pattern.",.45,1.06),
('dry',"Then you dry off, the blood comes back, and your fingers smooth out again. Until the next bath.",.45,1.06),
('end',"Stay curious. There's always more to know.",.3,1),
('follow',"Follow for more.",1.9,1)]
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
