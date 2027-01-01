process.chdir('/home/claude/love');
const {ch,rr,el,F,ST,tx,createCanvas}=require('/home/claude/love/cast.js');const fs=require('fs');
const INK='#17131f';
function sticker(w,h,f,name,sc=1){const a=createCanvas(w,h);f(a.getContext('2d'));const ring=(r,k)=>{const b=createCanvas(w,h),c=b.getContext('2d');for(let i=0;i<48;i++){const t=i/48*Math.PI*2;c.drawImage(a,Math.cos(t)*r,Math.sin(t)*r)}c.globalCompositeOperation='source-in';c.fillStyle=k;c.fillRect(0,0,w,h);return b};
 const o=createCanvas(w*sc,h*sc),c=o.getContext('2d');c.scale(sc,sc);c.drawImage(ring(15,INK),0,0);c.drawImage(ring(9,'#fff'),0,0);c.drawImage(a,0,0);fs.writeFileSync('/home/claude/dz/yk/'+name+'.webp',o.toBuffer('image/webp',86));fs.writeFileSync('/home/claude/dz/yk/'+name+'.png',o.toBuffer('image/png'))}
const P='people';
sticker(640,760,c=>ch(c,P,'M',280,275,1.06,'day',{m:'yell',brow:.9,lid:.12,look:.9,rot:.03},0,[[1,250,330,262,120],[-1,-215,330,-150,395]]),'him',.8);
sticker(620,790,c=>ch(c,P,'W',300,310,1.06,'day',{m:'smirk',lid:.42,quirk:1,look:-.8,rot:-.02},0,[[-1,-220,330,-120,420],[1,225,330,128,420]]),'her',.8);
const duo=(n,out,m,w)=>sticker(760,640,c=>{ch(c,P,'M',225,255,.88,out,{rot:-.03,...m});ch(c,P,'W',530,265,.88,out,{rot:.03,...w})},n,.55);
duo('court','court',{m:'sad',brow:-1,look:.5,lid:0},{m:'yell',brow:1,quirk:0,lid:.1,look:-.7});
duo('date','date',{m:'flat',lid:.5,brow:.4,look:.8,quirk:0},{m:'smile',lid:.1,quirk:0,look:-.3});
duo('bed','bed',{m:'wave',brow:-1,big:1.1,lid:0,look:.7},{m:'flat',lid:.5,quirk:0,brow:.7,look:-.8});
duo('day','day',{m:'wave',brow:-1,lid:0,look:.9},{m:'flat',lid:.45,quirk:0,brow:.8,look:0});
