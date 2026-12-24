import re
src=open('mk.py').read();exec(src[:src.index('D={}')])
E={}
# 1 face, no mouth, looking sideways
E[1]=f'<rect width="1000" height="1000" fill="{R}"/><circle cx="500" cy="500" r="300" fill="{W}" stroke="{K}" stroke-width="26"/><ellipse cx="455" cy="475" rx="30" ry="46" fill="{K}"/><ellipse cx="635" cy="475" rx="30" ry="46" fill="{K}"/><path d="M405 372q46-30 92-6M592 366q46-24 90 6" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/>'
# 2 profile head with the words still inside
head='M610 850L610 742C690 752 742 738 748 690C752 662 740 648 744 632C764 622 764 604 752 590C764 580 766 564 756 548L800 520C812 510 806 496 796 482C770 444 758 420 754 380C742 250 630 170 490 170C330 170 215 285 215 440C215 545 262 610 306 662C332 696 336 760 328 850Z'
E[2]=f'<rect width="1000" height="1000" fill="{W}"/><path d="{head.replace("850","1040")}" fill="{K}"/>'+bub(330,310,320,190,R,430,585,470,0,R)+dots(490,405,78,23,W)
# 3 two bubbles, one looks, one looks away
def bb(x,y,w,h,f,tx,ty,bx,ex,ey,lx):
    o=bub(x,y,w,h,f,tx,ty,bx,20)
    for s in(-1,1):o+=f'<ellipse cx="{ex+s*46}" cy="{ey}" rx="30" ry="38" fill="{W}" stroke="{K}" stroke-width="12"/><circle cx="{ex+s*46+lx}" cy="{ey+4}" r="15" fill="{K}"/>'
    return o
E[3]=f'<rect width="1000" height="1000" fill="{W}"/><g transform="translate(500 500) scale(1.06) translate(-497 -505)">'+bb(150,215,450,270,R,235,600,320,385,345,-15)+bb(400,470,450,270,K,765,860,655,625,605,15).replace(f'fill="{K}" stroke="{K}" stroke-width="20"',f'fill="{K}" stroke="{W}" stroke-width="22"')+'</g>'
# 4 quote marks as eyes
q=lambda x,y,s,a=0:f'<path transform="translate({x} {y}) rotate({a}) scale({s})" d="M0 0A28 28 0 1 1 28 28C28 52 14 70-10 80L-18 66C-4 58 4 46 4 26A28 28 0 0 1 0 0Z" fill="{K}"/>'
E[4]=f'<rect width="1000" height="1000" fill="{RL}"/>'+q(432,520,1.75,180)+q(312,520,1.75,180)+q(600,455,1.75)+q(720,455,1.75)
E[4]=f'<rect width="1000" height="1000" fill="{RL}"/><g transform="translate(500 500) scale(1.32) translate(-516 -487)">'+E[4].split('/>',1)[1]+'</g>'

# 5 the line that got crossed out
E[5]=f'<rect width="1000" height="1000" fill="{K}"/>'+bub(120,270,760,350,W,320,800,390,0,W)+f'<text x="482" y="488" text-anchor="middle" font-family="Inter" font-weight="800" font-size="150" letter-spacing="-5" fill="{K}">I’m fine</text><circle cx="757" cy="471" r="19" fill="{R}"/>'
for i,s in E.items():open(f'b{i}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">{s}</svg>')
