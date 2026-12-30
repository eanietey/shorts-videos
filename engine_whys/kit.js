const L=require('./lib');const{createCanvas,W,H,PI,cl,mix,seg,ease,out,back,S,col,rgba,rnd,lg,rg,glow,rr,el,tube,text,pop,P,pmix,wob,fig,xray,brain,headProfile,buf}=L;
const TM=require('./time.json'),K={};TM.lines.forEach(l=>K[l.s]=l);const st=k=>Math.max(0,K[k].t-.14);
const cache={};const once=(k,f,w=W,h=H)=>cache[k]||(cache[k]=(()=>{const b=createCanvas(w,h);f(b.getContext('2d'));return b})());
const Y='#ffd23f',R='#ff5d4d',B='#7fd8ff';
/* ---- room seen from above ---- */
const vig=c=>{c.drawImage(once('vig',k=>{k.fillStyle=rg(k,540,900,1250,[[0,'rgba(5,3,25,0)'],[.55,'rgba(5,3,25,.12)'],[1,'rgba(5,3,25,.8)']]);k.fillRect(0,0,W,H)}),0,0)};
const title=(c,a,b,f,o={})=>{if(f<=0)return;const y=o.y||300;c.save();c.globalAlpha=cl(f*2);pop(c,540,y,mix(.75,1,back(f)),()=>{text(c,a,540,y-62-Math.max(0,(o.s2||124)-124)*.8,o.s1||70,{w:'ExtraBold',max:930});text(c,b,540,y+58,o.s2||124,{c:o.c||Y,max:940})});c.restore()};
const night=(k,a,b)=>once(k,c=>{c.fillStyle=lg(c,0,0,0,H,[[0,a],[1,b]]);c.fillRect(0,0,W,H);for(let i=0;i<90;i++){c.globalAlpha=.15+.5*rnd(i);el(c,rnd(i+100)*W,rnd(i+200)*H,1+rnd(i+300)*3,1+rnd(i+300)*3);c.fillStyle='#cfdcff';c.fill()}});
const grid=c=>c.drawImage(once('grid',k=>{k.strokeStyle='rgba(120,170,255,.07)';k.lineWidth=2;for(let x=0;x<=W;x+=90){k.beginPath();k.moveTo(x,0);k.lineTo(x,H);k.stroke()}for(let y=0;y<=H;y+=90){k.beginPath();k.moveTo(0,y);k.lineTo(W,y);k.stroke()}}),0,0);
const pill=(c,s,x,y,k,f=1)=>pop(c,x,y,back(f),()=>{c.font='46px PopExtraBold';const w=c.measureText(s).width+76;c.save();c.shadowColor='rgba(0,0,20,.5)';c.shadowBlur=20;rr(c,x-w/2,y-44,w,84,42);c.fillStyle=k;c.fill();c.restore();c.fillStyle='#10102c';c.textAlign='center';c.fillText(s,x,y+15)});
const nerve=(J)=>[[[0,-330],[0,-200],[0,40]],...['al','ar'].map(k=>[[0,-215],[J[k].x,J[k].y],[J[k].jx,J[k].jy],[J[k].ex,J[k].ey]]),...['ll','lr'].map(k=>[[0,20],[J[k].x,J[k].y+10],[J[k].jx,J[k].jy],[J[k].ex,J[k].ey]])];
const along=(q,f)=>{let d=[],s=0;for(let i=1;i<q.length;i++){const l=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);d.push(l);s+=l}let x=cl(f)*s;for(let i=0;i<d.length;i++){if(x<=d[i]||i===d.length-1){const u=d[i]?x/d[i]:0;return[mix(q[i][0],q[i+1][0],u),mix(q[i][1],q[i+1][1],u)]}x-=d[i]}};
const bub=(c,t,n,x0,x1,y0,y1,a=.6)=>{for(let i=0;i<n;i++){const f=(rnd(i)+t*(.12+.14*rnd(i+5)))%1,x=mix(x0,x1,rnd(i+20))+Math.sin(t*2+i)*10,y=mix(y0,y1,f),r=6+16*rnd(i+40);c.save();c.globalAlpha=a*Math.sin(f*PI);el(c,x,y,r,r);c.strokeStyle='#d8f6ff';c.lineWidth=3.5;c.stroke();el(c,x-r*.3,y-r*.35,r*.24,r*.24);c.fillStyle='#fff';c.fill();c.restore()}};
const wave=(c,y,t,amp,k)=>{c.beginPath();c.moveTo(-20,H+20);for(let x=-20;x<=W+20;x+=20)c.lineTo(x,y+Math.sin(x*.012+t*2.2)*amp+Math.sin(x*.023-t*1.6)*amp*.5);c.lineTo(W+20,H+20);c.closePath();c.fillStyle=k;c.fill()};
const D='#9a4a36',M_='#e79a74',L_='#ffdcc2';
/* wrinkles on a fingertip pad: w wide, h tall, f how deep, s = seed for the pattern */
function folds(c,w,h,f,sd=0,k='#8a3a2c'){if(f<=0)return;c.save();el(c,0,0,w,h);c.clip();c.lineCap='round';for(let i=0;i<7;i++){const x=(i-3)*w*.29+Math.sin(i*2.1+sd)*w*.06,b=Math.sin(i*1.7+sd)*w*.16,t0=-h*(.86-.1*Math.abs(i-3)*.6),t1=h*(.8-.08*((i*3)%4));const d=o=>{c.beginPath();c.moveTo(x+o,t0);c.bezierCurveTo(x+b+o,t0*.35,x-b*1.2+o,t1*.35,x+b*.5+o,t1);c.stroke()};c.globalAlpha=f*.75;c.strokeStyle='#fff0e2';c.lineWidth=w*.10*f;d(w*.065);c.globalAlpha=f;c.strokeStyle=k;c.lineWidth=w*.085*f;d(0)}c.restore()}
/* open hand, palm to us, fingers up. origin = middle of the palm */
const FG=[[-118,-120,-205,-372,86],[-42,-150,-72,-462,92],[42,-150,54,-448,90],[120,-118,176,-352,78]];
function hand(c,o){const wr=o.wr||0;c.save();c.translate(o.x,o.y);c.rotate(o.r||0);c.scale(o.s||1,o.s||1);const sw=(i)=>Math.sin((o.t||0)*2.2+i*.8)*(o.sway??6);
 tube(c,k=>{k.moveTo(0,120);k.lineTo(0,900)},196,D,L_,12);
 tube(c,k=>{k.moveTo(120,110);k.quadraticCurveTo(235,30,302+sw(5),-98)},100,D,L_,12);
 FG.forEach((g,i)=>tube(c,k=>{k.moveTo(g[0],g[1]+70);k.lineTo(g[2]+sw(i),g[3])},g[4],D,L_,12));
 c.beginPath();c.moveTo(-168,-110);c.bezierCurveTo(-120,-176,120,-176,166,-104);c.bezierCurveTo(196,0,178,130,104,190);c.bezierCurveTo(40,214,-60,214,-104,186);c.bezierCurveTo(-176,110,-190,-10,-168,-110);c.closePath();c.fillStyle=rg(c,0,20,250,[[0,L_],[.55,'#f6bb98'],[1,'#cf7c5a']],-40,-30);c.fill();
 c.strokeStyle='rgba(160,74,54,.5)';c.lineWidth=7;c.lineCap='round';for(const q of[[-150,-50,-40,-110,120,-72],[-150,10,-20,-40,120,40],[90,-60,10,20,50,170]]){c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);c.stroke()}
 FG.forEach((g,i)=>{const X=g[2]+sw(i),a=Math.atan2(g[2]-g[0],g[1]-g[3]);for(const u of[.36,.7]){c.save();c.translate(mix(g[0],X,u),mix(g[1],g[3],u));c.rotate(a);c.strokeStyle='rgba(160,74,54,.42)';c.lineWidth=5;c.beginPath();c.moveTo(-g[4]*.3,0);c.quadraticCurveTo(0,8,g[4]*.3,0);c.stroke();c.restore()}
  c.save();c.translate(X-4,g[3]+8);c.rotate(a);glow(c,0,0,g[4]*.7,'#ff8a70',.22);folds(c,g[4]*.42,g[4]*.62,wr,i*1.3);c.restore()});
 c.save();c.translate(298+sw(5),-88);c.rotate(.5);folds(c,42,58,wr,7);c.restore();c.restore()}
/* one big finger, tip up. origin = middle of the pad */
function finger(c,o){const s=o.s||1;c.save();c.translate(o.x,o.y);c.rotate(o.r||0);c.scale(s*(o.sx||1),s);const w=250;tube(c,k=>{k.moveTo(0,0);k.lineTo(0,1500)},w,D,L_,16);c.strokeStyle='rgba(160,74,54,.4)';c.lineWidth=9;c.lineCap='round';for(const y of[215,240]){c.beginPath();c.moveTo(-92,y);c.quadraticCurveTo(0,y+22,92,y);c.stroke()}
 if(o.print!==0){c.save();el(c,0,20,96,122);c.clip();c.strokeStyle='rgba(170,84,62,.30)';c.lineWidth=5;for(let i=1;i<10;i++){el(c,0,44,i*13,i*17);c.stroke()}c.restore()}
 folds(c,100,132,o.wr||0,o.sd||0);if(o.over)o.over(c);c.restore()}
const bath=(c,t,deep=0)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#1f8fc4'],[.5,'#0f5f9e'],[1,'#08305f']]);c.fillRect(0,0,W,H);c.drawImage(once('tile',k=>{k.strokeStyle='rgba(255,255,255,.10)';k.lineWidth=5;for(let x=0;x<=W;x+=154){k.beginPath();k.moveTo(x,0);k.lineTo(x,H);k.stroke()}for(let y=0;y<=H;y+=154){k.beginPath();k.moveTo(0,y);k.lineTo(W,y);k.stroke()}}),0,0);glow(c,250,260,700,'#aef0ff',.35)};
const water=(c,t,y)=>{wave(c,y,t,16,'rgba(120,225,255,.34)');wave(c,y+26,t+2,14,'rgba(40,150,220,.42)');c.save();c.strokeStyle='rgba(235,252,255,.8)';c.lineWidth=7;c.beginPath();for(let x=-20;x<=W+20;x+=20)c.lineTo(x,y+Math.sin(x*.012+t*2.2)*16+Math.sin(x*.023-t*1.6)*8);c.stroke();c.restore()};
const skinbg=(c)=>{c.fillStyle=lg(c,0,0,0,H,[[0,'#0c4f86'],[.36,'#1477b0'],[.4,'#1477b0'],[1,'#3a0f22']]);c.fillRect(0,0,W,H)};
/* the skin cut open. f = how far the vessels have squeezed */
const top_=(x,f)=>720+f*(58*Math.pow(.5+.5*Math.cos((x-540)/W*PI*8),2.2)*1.7-22);
function skin(c,t,f,o={}){c.save();c.beginPath();c.moveTo(-20,H+20);for(let x=-20;x<=W+20;x+=10)c.lineTo(x,top_(x,f));c.lineTo(W+20,H+20);c.closePath();c.fillStyle=lg(c,0,700,0,1500,[[0,'#ffcfae'],[.16,'#f2a27e'],[.34,'#dd6f68'],[1,'#7a2238']]);c.fill();c.clip();
 c.strokeStyle='rgba(255,240,225,.55)';c.lineWidth=16;c.beginPath();for(let x=-20;x<=W+20;x+=10)c.lineTo(x,top_(x,f)+12);c.stroke();c.strokeStyle='rgba(150,50,50,.28)';c.lineWidth=7;for(const d of[70,130]){c.beginPath();for(let x=-20;x<=W+20;x+=10)c.lineTo(x,top_(x,f*(1-d/420))+d);c.stroke()}
 // sweat pores
 for(const x of[135,540,945]){const y=top_(x,f);tube(c,k=>{k.moveTo(x,y-20);k.bezierCurveTo(x-34,y+90,x+36,y+160,x,y+240)},34,'#7a2c3c','#c8606a',5);el(c,x,y+250,42,34);c.fillStyle='#b9505e';c.fill()}
 // vessels
 const bw=mix(74,26,f);for(const[y,ph]of[[1140,0],[1290,2]]){const d=k=>{k.moveTo(-60,y);for(let x=-60;x<=W+80;x+=40)k.lineTo(x,y+Math.sin(x*.0085+ph)*34)};tube(c,d,bw,'#8a1026','#ff6a66',10);for(let i=0;i<11;i++){const q=((i/11+t*.10*(1-.6*f))%1)*(W+120)-60;c.save();c.translate(q,y+Math.sin(q*.0085+ph)*34);c.rotate(.2);el(c,0,0,bw*.27,bw*.18);c.fillStyle='rgba(255,215,205,.75)';c.fill();c.restore()}}
 for(const x of[270,675]){tube(c,k=>{k.moveTo(x,1150);k.quadraticCurveTo(x+30,1020,x,top_(x,f)+130)},bw*.5,'#8a1026','#ff6a66',7)}
 if(o.nerve){c.strokeStyle='#ffe07a';c.lineWidth=13;c.lineCap='round';c.shadowColor='#ffb52e';c.shadowBlur=26*o.nerve;c.beginPath();c.moveTo(540,960);c.bezierCurveTo(610,1040,760,1010,820,1080);c.bezierCurveTo(900,1180,860,1330,1110,1400);c.stroke();c.shadowBlur=0}c.restore()}
const SC=[];const add=(k,f)=>SC.push({k,a:st(k),f});
const end_=(k)=>{const i=TM.lines.findIndex(l=>l.s===k);return st(TM.lines[i+1].s)-st(k)};
