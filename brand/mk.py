import subprocess
K='#17141a';R='#e79aa6';RL='#f8dfe3';W='#fff'
def eyes(cx,cy,r,lx,ly,closed=False):
    o=''
    for s in(-1,1):
        x=cx+s*r*.34+lx*r;y=cy+r*.08+ly*r
        o+=f'<path d="M{x-r*.12} {y}q{r*.12} {r*.13} {r*.24} 0" fill="none" stroke="{K}" stroke-width="{r*.07}" stroke-linecap="round"/>' if closed else f'<ellipse cx="{x}" cy="{y}" rx="{r*.085}" ry="{r*.12}" fill="{K}"/>'
        o+=f'<path d="M{x-r*.14} {y-r*.27}q{r*.14} {-r*.08} {r*.28} 0" fill="none" stroke="{K}" stroke-width="{r*.055}" stroke-linecap="round"/>'
    return o
def heart(x,y,s,f=R,st=''):return f'<path transform="translate({x} {y}) scale({s})" d="M0 9C-14-1-11-11-5-11C-2-11 0-9 0-6.500C0-9 2-11 5-11C11-11 14-1 0 9Z" fill="{f}" {st}/>'
def mouth(cx,cy,r,lx,m):
    x=cx+lx*r;y=cy+r*.5
    if m=='smile':return f'<path d="M{x-r*.2} {y-r*.03}q{r*.2} {r*.2} {r*.4} 0" fill="none" stroke="{K}" stroke-width="{r*.065}" stroke-linecap="round"/>'
    if m=='flat':return f'<path d="M{x-r*.15} {y}h{r*.3}" stroke="{K}" stroke-width="{r*.065}" stroke-linecap="round"/>'
    if m=='heart':return heart(x,y+r*.1,r*.026)
    return ''
def her(cx,cy,r,lx=0,ly=0,m='smile',closed=False,body=True,top=R):
    o=''
    if body:o+=f'<path d="M{cx-r*1.02} {cy+r*3}C{cx-r*1.02} {cy+r*1.75} {cx-r*.75} {cy+r*1.42} {cx} {cy+r*1.38}C{cx+r*.75} {cy+r*1.42} {cx+r*1.02} {cy+r*1.75} {cx+r*1.02} {cy+r*3}Z" fill="{top}" stroke="{K}" stroke-width="{r*.09}"/>'
    o=f'<path d="M{cx} {cy-r*1.17}C{cx+r*1.0} {cy-r*1.17} {cx+r*1.2} {cy-r*.45} {cx+r*1.2} {cy+r*.2}C{cx+r*1.2} {cy+r*.9} {cx+r*1.3} {cy+r*1.35} {cx+r*1.2} {cy+r*1.72}Q{cx+r*.9} {cy+r*1.86} {cx+r*.6} {cy+r*1.7}L{cx-r*.6} {cy+r*1.7}Q{cx-r*.9} {cy+r*1.86} {cx-r*1.2} {cy+r*1.72}C{cx-r*1.3} {cy+r*1.35} {cx-r*1.2} {cy+r*.9} {cx-r*1.2} {cy+r*.2}C{cx-r*1.2} {cy-r*.45} {cx-r} {cy-r*1.17} {cx} {cy-r*1.17}Z" fill="{K}"/>'+(f'<path d="M{cx-r*.15} {cy+r*.8}h{r*.3}v{r*.8}h{-r*.3}z" fill="{W}"/>' if body else '')+o
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{K}" stroke-width="{r*.09}"/>'
    o+=f'<path d="M{cx+r*.02} {cy-r*1.04}C{cx-r*.1} {cy-r*.55} {cx-r*.55} {cy-r*.3} {cx-r*1.02} {cy+r*.12}C{cx-r*1.12} {cy-r*.6} {cx-r*.6} {cy-r*1.1} {cx+r*.02} {cy-r*1.04}C{cx+r*.1} {cy-r*.55} {cx+r*.55} {cy-r*.3} {cx+r*1.02} {cy+r*.12}C{cx+r*1.12} {cy-r*.6} {cx+r*.6} {cy-r*1.1} {cx} {cy-r*1.04}Z" fill="{K}"/>'
    return o+eyes(cx,cy,r,lx,ly,closed)+mouth(cx,cy,r,lx,m)
def him(cx,cy,r,lx=0,ly=0,m='smile',closed=False,body=True,top=W):
    o=''
    if body:o+=f'<path d="M{cx-r*1.22} {cy+r*3}C{cx-r*1.22} {cy+r*1.75} {cx-r*.9} {cy+r*1.42} {cx} {cy+r*1.36}C{cx+r*.9} {cy+r*1.42} {cx+r*1.22} {cy+r*1.75} {cx+r*1.22} {cy+r*3}Z" fill="{top}" stroke="{K}" stroke-width="{r*.09}"/><path d="M{cx-r*.17} {cy+r*.8}h{r*.34}v{r*.66}q{-r*.17} {r*.12} {-r*.34} 0z" fill="{W}" stroke="{K}" stroke-width="{r*.08}"/>'
    o+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{K}" stroke-width="{r*.09}"/>'
    o+=f'<path d="M{cx-r*1.05} {cy-r*.02}C{cx-r*1.22} {cy-r*.75} {cx-r*.7} {cy-r*1.28} {cx+r*.05} {cy-r*1.24}C{cx+r*.8} {cy-r*1.26} {cx+r*1.2} {cy-r*.7} {cx+r*1.05} {cy-r*.02}C{cx+r*.92} {cy-r*.2} {cx+r*.88} {cy-r*.36} {cx+r*.84} {cy-r*.5}C{cx+r*.3} {cy-r*.4} {cx-r*.2} {cy-r*.5} {cx-r*.5} {cy-r*.68}C{cx-r*.62} {cy-r*.45} {cx-r*.85} {cy-r*.3} {cx-r*1.05} {cy-r*.02}Z" fill="{K}"/>'
    return o+eyes(cx,cy,r,lx,ly,closed)+mouth(cx,cy,r,lx,m)
def bub(x,y,w,h,f,tx,ty,bx,sw=16,s=K):
    rr=h/2;return f'<path d="M{x+rr} {y}H{x+w-rr}A{rr} {rr} 0 0 1 {x+w-rr} {y+h}H{bx+44}L{tx} {ty}L{bx-34} {y+h}H{x+rr}A{rr} {rr} 0 0 1 {x+rr} {y}Z" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round"/>'
dots=lambda x,y,g,r,f:''.join(f'<circle cx="{x+i*g}" cy="{y}" r="{r}" fill="{f}"/>' for i in(-1,0,1))
D={}
D[1]=f'<rect width="1000" height="1000" fill="{W}"/>'+him(690,560,148,-.13,0,'flat')+her(318,560,148,.13,0,'flat')+bub(330,150,340,170,R,500,385,500)+dots(500,235,84,24,W)
D[2]=f'<rect width="1000" height="1000" fill="{RL}"/>'+her(500,470,265,0,0,'heart',top=W)
D[3]=f'<rect width="1000" height="1000" fill="{R}"/>'+bub(120,215,760,500,W,330,860,390,18)+him(655,452,122,-.1,0,'smile',body=False)+her(350,430,122,.1,0,'smile',body=False)
D[4]=f'<rect width="1000" height="1000" fill="{K}"/>'+bub(170,270,660,370,W,350,800,410,0,W)+f'<circle cx="345" cy="455" r="48" fill="{K}"/><circle cx="500" cy="455" r="48" fill="{K}"/>'+heart(655,462,5.4)
def lean(s,a,x,y):return f'<g transform="rotate({a} {x} {y})">{s}</g>'
D[5]=f'<rect width="1000" height="1000" fill="{W}"/><circle cx="500" cy="500" r="405" fill="{RL}"/>'+lean(him(690,470,170,0,0,'smile',True),-6,690,470)+lean(her(345,540,162,0,0,'smile',True),9,345,540)+heart(500,190,5.2,R,f'stroke="{K}" stroke-width="2.4" stroke-linejoin="round"')
for i,s in D.items():
    open(f'{i}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{s}</svg>')
