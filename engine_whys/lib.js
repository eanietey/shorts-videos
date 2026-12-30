const {createCanvas,GlobalFonts,Path2D}=require('@napi-rs/canvas');
for(const[k,p]of Object.entries({'Black': '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 'ExtraBold': '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 'Bold': '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'}))console.error(k,!!GlobalFonts.registerFromPath(p,'Pop'+k));
const W=1080,H=1920,PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,f)=>a+(b-a)*f;
const seg=(t,a,b)=>cl((t-a)/(b-a)),ease=x=>{x=cl(x);return x*x*(3-2*x)},out=x=>1-Math.pow(1-cl(x),3),
 back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},S=(t,a,b)=>ease(seg(t,a,b));
const hx=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16)),col=(a,b,f)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(mix(v,B[i],cl(f))).toString(16).padStart(2,'0')).join('')},
 rgba=(c,a)=>{const v=hx(c);return `rgba(${v[0]},${v[1]},${v[2]},${cl(a)})`};
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const lg=(c,x0,y0,x1,y1,st)=>{const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach(([p,k])=>g.addColorStop(p,k));return g},
 rg=(c,x,y,r,st,x0=x,y0=y,r0=0)=>{const g=c.createRadialGradient(x0,y0,r0,x,y,r);st.forEach(([p,k])=>g.addColorStop(p,k));return g};
const glow=(c,x,y,r,k,a)=>{if(a<=0||r<=0)return;c.save();c.globalCompositeOperation='lighter';c.fillStyle=rg(c,x,y,r,[[0,rgba(k,a)],[.35,rgba(k,a*.42)],[1,rgba(k,0)]]);c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const rr=(c,x,y,w,h,r)=>{c.beginPath();c.roundRect(x,y,w,h,r)};
const el=(c,x,y,a,b,r=0)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,2*PI)};
/* a soft clay-like tube along a path */
function tube(c,draw,w,dk,lt,n=8){c.lineCap='round';c.lineJoin='round';for(let i=0;i<n;i++){const f=i/(n-1);c.save();c.translate(-w*.15*f,-w*.13*f);c.strokeStyle=col(dk,lt,Math.pow(f,.75));c.lineWidth=w*(1-f*.86);c.beginPath();draw(c);c.stroke();c.restore()}}
function text(c,s,x,y,size,o={}){c.save();c.font=`${size}px Pop${o.w||'Black'}`;c.textAlign=o.al||'center';c.textBaseline='alphabetic';let m=c.measureText(s).width;if(o.max&&m>o.max){size*=o.max/m;c.font=`${size}px Pop${o.w||'Black'}`}
 c.lineJoin='round';if(o.sh!==0){c.shadowColor='rgba(4,4,20,.65)';c.shadowBlur=size*.22;c.shadowOffsetY=size*.07}
 if(o.st!==0){c.strokeStyle=o.sc||'#0b0a24';c.lineWidth=size*.17;c.strokeText(s,x,y);c.shadowColor='transparent'}c.fillStyle=o.c||'#fff';c.fillText(s,x,y);c.restore()}
const pop=(c,x,y,s,f)=>{if(s<=0)return;c.save();c.translate(x,y);c.scale(s,s);c.translate(-x,-y);f();c.restore()};

/* ===== the sleeper: one figure, any pose. origin = hips ===== */
const P={sleep:{al:[.32,.12],ar:[.42,.25],ll:[.06,.02],lr:[.1,.05],h:.12},jump:{al:[2.15,2.6],ar:[2.0,2.75],ll:[.62,.1],lr:[.48,.95],h:-.06},
 fall:{al:[2.0,2.5],ar:[1.9,1.55],ll:[.6,.95],lr:[.45,.15],h:.16},stand:{al:[.16,.06],ar:[.16,.06],ll:[.1,.06],lr:[.1,.06],h:0},loose:{al:[.5,.36],ar:[.5,.36],ll:[.2,.16],lr:[.2,.16],h:.2},grab:{al:[2.5,2.95],ar:[2.5,2.95],ll:[.7,1.0],lr:[.6,.9],h:-.1}};
const pmix=(a,b,f)=>{const o={h:mix(a.h,b.h,f)};for(const k of['al','ar','ll','lr'])o[k]=[mix(a[k][0],b[k][0],f),mix(a[k][1],b[k][1],f)];return o};
const wob=(p,t,a)=>{const o={h:p.h+Math.sin(t*5)*a*.4};['al','ar','ll','lr'].forEach((k,i)=>o[k]=[p[k][0]+Math.sin(t*7+i*1.7)*a,p[k][1]+Math.sin(t*9+i*2.1)*a*1.4]);return o};
function joints(p){const J={};for(const[k,sd,x,y,l1,l2]of[['al',-1,-94,-190,142,128],['ar',1,94,-190,142,128],['ll',-1,-46,28,190,180],['lr',1,46,28,190,180]]){const[a,b]=p[k],jx=x+sd*Math.sin(a)*l1,jy=y+Math.cos(a)*l1;J[k]={x,y,jx,jy,ex:jx+sd*Math.sin(b)*l2,ey:jy+Math.cos(b)*l2,a:b*sd,sd}}return J}
const lp=(j,f=1)=>c=>{c.moveTo(j.x,j.y);const mx=mix(j.x,j.jx,.8),my=mix(j.y,j.jy,.8);c.lineTo(mx,my);c.quadraticCurveTo(j.jx,j.jy,mix(j.jx,j.ex,.2),mix(j.jy,j.ey,.2));c.lineTo(j.ex,j.ey)};
const torsoP=(c,d=0)=>{c.beginPath();c.moveTo(-112+d,-196);c.bezierCurveTo(-108+d,-232+d,-50,-238+d,0,-238+d);c.bezierCurveTo(50,-238+d,108-d,-232+d,112-d,-196);c.bezierCurveTo(104-d,-110,92-d,-60,92-d,38);c.bezierCurveTo(88-d,74-d,-88+d,74-d,-92+d,38);c.bezierCurveTo(-92+d,-60,-104+d,-110,-112+d,-196);c.closePath()};
const SK={d:'#9a5a3c',m:'#d08f63',l:'#f0b98c'},PJ={d:'#17646e',m:'#2fa3a3',l:'#6fdcd0'},SK0={...SK},PJ0={...PJ};let HR='#231528',H2='#4a3050',H3='#2e1c34';
function headG(c,o){const{eyes='closed',mouth='calm',blink=0}=o;c.save();c.translate(0,-300);c.rotate(o.h||0);c.translate(0,-42);
 // back hair
 c.fillStyle=HR;for(let i=0;i<13;i++){const a=PI+PI*i/12;el(c,Math.cos(a)*92,Math.sin(a)*96-14,40+5*rnd(i),40+5*rnd(i+9));c.fill()}
 for(const s of[-1,1]){el(c,s*98,12,19,27);c.fillStyle=lg(c,0,-10,0,40,[[0,SK.m],[1,SK.d]]);c.fill()}
 c.beginPath();c.moveTo(-95,-30);c.bezierCurveTo(-100,55,-62,112,0,112);c.bezierCurveTo(62,112,100,55,95,-30);c.bezierCurveTo(92,-110,-92,-110,-95,-30);c.fillStyle=rg(c,0,0,170,[[0,SK.l],[.55,SK.m],[1,SK.d]],-38,-34);c.fill();
 c.save();c.clip();// curls on the forehead
 for(let i=0;i<9;i++){const x=-96+i*24;el(c,x,-82+Math.abs(x)*.18-6*Math.sin(i*1.9),27,30);c.fillStyle=i%2?H3:HR;c.fill()}c.restore();
 for(let i=0;i<12;i++){const a=PI*1.02+PI*.96*i/11,r=88+10*rnd(i+3);el(c,Math.cos(a)*r,Math.sin(a)*96-16,31,31);c.fillStyle=rg(c,Math.cos(a)*r,Math.sin(a)*96-16,34,[[0,H2],[1,HR]],Math.cos(a)*r-9,Math.sin(a)*96-28);c.fill()}
 for(const s of[-1,1]){glow(c,s*58,42,34,'#ff6a50',.22)}
 const E=eyes==='wide'?1:eyes==='half'?.45:0,e=E*(1-blink);
 for(const s of[-1,1]){const x=s*40,y=4;if(e<.12){c.strokeStyle='#3a1d20';c.lineWidth=6.5;c.lineCap='round';c.beginPath();c.moveTo(x-21,y);c.quadraticCurveTo(x,y+17,x+21,y);c.stroke();c.lineWidth=4;for(const q of[-14,0,14]){c.beginPath();c.moveTo(x+q,y+9-Math.abs(q)*.2);c.lineTo(x+q*1.25,y+18-Math.abs(q)*.2);c.stroke()}}
  else{c.save();el(c,x,y,27,31*e+2);c.fillStyle='#fff';c.fill();c.clip();const px=x+(o.look||0)*9;el(c,px,y+2,13,13);c.fillStyle='#4b2a1a';c.fill();el(c,px,y+2,7,7);c.fillStyle='#120a10';c.fill();el(c,px-5,y-4,4.5,4.5);c.fillStyle='#fff';c.fill();c.fillStyle='rgba(60,20,40,.18)';c.fillRect(x-30,y-34,60,14);c.restore()}
  c.strokeStyle=HR;c.lineWidth=10;c.lineCap='round';const by=y-34-E*20;c.beginPath();c.moveTo(x-s*20,by+(E?-3:5));c.quadraticCurveTo(x,by-9,x+s*22,by+3);c.stroke()}
 c.strokeStyle=rgba(SK.d,.8);c.lineWidth=6;c.beginPath();c.moveTo(-9,34);c.quadraticCurveTo(0,44,10,34);c.stroke();
 if(mouth==='o'){el(c,0,72,17,22);c.fillStyle='#5b1a24';c.fill();el(c,0,83,10,8);c.fillStyle='#e0697a';c.fill()}else if(mouth==='smile'){c.strokeStyle='#7a2f30';c.lineWidth=7;c.beginPath();c.moveTo(-24,64);c.quadraticCurveTo(0,86,24,64);c.stroke()}else{c.strokeStyle='#8a4038';c.lineWidth=6;c.beginPath();c.moveTo(-13,70);c.quadraticCurveTo(0,76,13,70);c.stroke()}
 c.restore()}
function hand(c,j,op){c.save();c.translate(j.ex,j.ey);c.rotate(-j.a);const s=j.sd;if(op){for(let i=0;i<4;i++){const a=(-.42+i*.28);tube(c,k=>{k.moveTo(0,6);k.lineTo(Math.sin(a)*46,8+Math.cos(a)*46)},17,SK.d,SK.l,5)}tube(c,k=>{k.moveTo(0,4);k.lineTo(-s*34,14)},17,SK.d,SK.l,5)}
 el(c,0,14,27,29);c.fillStyle=rg(c,0,14,44,[[0,SK.l],[1,SK.d]],-10,2);c.fill();if(!op)tube(c,k=>{k.moveTo(-s*14,4);k.lineTo(-s*22,24)},15,SK.d,SK.l,5);c.restore()}
function foot(c,j){c.save();c.translate(j.ex,j.ey);c.rotate(-j.a+j.sd*-.25);tube(c,k=>{k.moveTo(0,4);k.lineTo(0,34)},46,SK.d,SK.l);for(let i=0;i<5;i++){el(c,-20+i*10,56-Math.abs(i-2)*3,7.5,8.5);c.fillStyle=SK.m;c.fill()}c.restore()}
function legs(c,J){for(const k of['ll','lr']){const j=J[k];tube(c,lp(j),84,PJ.d,PJ.l);foot(c,{...j,ex:j.ex+Math.sin(j.a)*36,ey:j.ey+Math.cos(j.a)*36})}}
function arm(c,j,open){const a=j.a,q=30;tube(c,lp(j),62,PJ.d,PJ.l);hand(c,{...j,ex:j.ex+Math.sin(a)*q,ey:j.ey+Math.cos(a)*q},open);c.save();c.translate(j.ex,j.ey);c.rotate(-a);rr(c,-33,12,66,22,10);c.fillStyle='#d9fff6';c.fill();c.restore()}
function torso(c){tube(c,k=>{k.moveTo(0,-262);k.lineTo(0,-215)},56,SK.d,SK.m,5);torsoP(c);c.fillStyle=lg(c,-120,-200,120,60,[[0,PJ.l],[.4,PJ.m],[1,PJ.d]]);c.fill();c.save();torsoP(c);c.clip();c.fillStyle='rgba(255,255,255,.09)';for(let i=-4;i<5;i++)c.fillRect(i*30-3,-250,6,340);c.restore();
 c.strokeStyle='rgba(8,50,60,.55)';c.lineWidth=4;c.beginPath();c.moveTo(0,-196);c.lineTo(0,64);c.stroke();for(let i=0;i<4;i++){el(c,0,-150+i*54,7,7);c.fillStyle='#eafffb';c.fill()}
 c.fillStyle='#d9fff6';for(const s of[-1,1]){c.beginPath();c.moveTo(0,-196);c.lineTo(s*14,-240);c.quadraticCurveTo(s*48,-236,s*52,-214);c.closePath();c.fill()}}
function fig(c,o){const p=o.p,J=joints(p);if(o.look2){Object.assign(SK,o.look2.sk);Object.assign(PJ,o.look2.pj);[HR,H2,H3]=o.look2.hr}c.save();c.translate(o.x,o.y);c.rotate(o.r||0);c.scale(o.s,o.s*(o.sy||1));if(!o.noLegs)legs(c,J);if(o.mid){torso(c);o.mid(c,J)}else torso(c);headG(c,{...o,h:p.h});if(!o.noArms){arm(c,J.al,o.open);arm(c,J.ar,o.open)}c.restore();if(o.look2){Object.assign(SK,SK0);Object.assign(PJ,PJ0);HR='#231528';H2='#4a3050';H3='#2e1c34'}return J}
/* silhouette used for the see-through body */
function sil(c,p,d){const J=joints(p);c.strokeStyle=c.fillStyle='#fff';c.lineCap='round';c.lineJoin='round';const ln=(f,w)=>{c.lineWidth=w-2*d;c.beginPath();f(c);c.stroke()};
 for(const k of['ll','lr']){const j=J[k];ln(lp(j),84);ln(q=>{q.moveTo(j.ex,j.ey);q.lineTo(j.ex+j.sd*10,j.ey+40)},52)}for(const k of['al','ar']){const j=J[k];ln(lp(j),62);el(c,j.ex+Math.sin(j.a)*14,j.ey+Math.cos(j.a)*14,29-d,31-d);c.fill()}
 torsoP(c,d);c.fill();ln(q=>{q.moveTo(0,-262);q.lineTo(0,-200)},60);c.save();c.translate(0,-300);c.rotate(p.h);el(c,0,-44,96-d,112-d);c.fill();c.restore()}
const off={};const buf=(k,w=W,h=H)=>{const b=off[k]||(off[k]=createCanvas(w,h));const c=b.getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';c.globalAlpha=1;c.shadowColor='transparent';c.clearRect(0,0,w,h);return[b,c]};
function xray(c,o,inside){const T=k=>{k.translate(o.x,o.y);k.rotate(o.r||0);k.scale(o.s,o.s)};
 const[A,a]=buf('xa');a.save();T(a);sil(a,o.p,0);a.restore();a.globalCompositeOperation='source-in';a.fillStyle=lg(a,0,o.y-420*o.s,0,o.y+420*o.s,[[0,'#7fd8ff'],[1,'#4f7dff']]);a.fillRect(0,0,W,H);
 const[B,b]=buf('xb');b.drawImage(A,0,0);b.globalCompositeOperation='destination-out';b.save();T(b);sil(b,o.p,7/o.s*1);b.restore();
 c.save();c.globalAlpha=.24;c.drawImage(A,0,0);c.globalAlpha=1;c.shadowColor='rgba(90,190,255,.95)';c.shadowBlur=38;c.drawImage(B,0,0);c.restore();
 c.save();T(c);inside(c,joints(o.p));c.restore()}

/* ===== brain, side view, about 560 x 470 round (0,0) ===== */
const cere=c=>{c.beginPath();c.moveTo(-250,60);c.bezierCurveTo(-300,-10,-275,-120,-200,-150);c.bezierCurveTo(-150,-215,-50,-225,10,-205);c.bezierCurveTo(90,-225,190,-190,220,-120);c.bezierCurveTo(285,-85,295,10,250,55);c.bezierCurveTo(230,100,160,95,120,88);c.bezierCurveTo(100,150,-10,150,-60,110);c.bezierCurveTo(-130,130,-210,120,-250,60);c.closePath()};
const GY=[[-215,40,-150,-20,-210,-70,-140,-110],[-170,80,-90,50,-140,-10,-80,-50],[-110,-170,-60,-130,-110,-90,-40,-80],[-20,-195,-10,-140,-60,-120,10,-90],[60,-200,40,-150,90,-120,40,-70],[140,-180,110,-130,160,-100,120,-50],[200,-120,170,-80,220,-50,180,0],[-80,90,-30,50,-60,10,20,0],[20,120,40,60,0,30,80,10],[110,75,100,40,150,30,130,-10],[210,60,190,30,240,10,225,-30],[-30,-60,30,-40,0,-10,90,-30],[-225,-30,-190,-40,-200,-100,-175,-120],[60,90,110,60,160,80,200,40]];
function brain(c,o={}){const pk=o.pk||['#7a3560','#e58aa6','#ffc4cf'];
 tube(c,k=>{k.moveTo(-25,80);k.bezierCurveTo(-20,150,-40,190,-42,260)},62,'#7a3d62','#f0a8b4');
 el(c,-150,140,98,68,-.12);c.fillStyle=rg(c,-150,140,120,[[0,pk[2]],[.5,pk[1]],[1,pk[0]]],-180,105);c.fill();c.save();c.clip();c.strokeStyle=rgba(pk[0],.55);c.lineWidth=5;for(let i=0;i<7;i++){c.beginPath();c.ellipse(-150,70+i*8,120,20+i*14,-.12,0,PI);c.stroke()}c.restore();
 cere(c);c.fillStyle=rg(c,0,0,330,[[0,pk[2]],[.5,pk[1]],[1,pk[0]]],-70,-120);c.fill();
 c.save();cere(c);c.clip();if(o.under)o.under(c);c.lineCap='round';for(const g of GY){const d=k=>{k.beginPath();k.moveTo(g[0],g[1]);k.bezierCurveTo(...g.slice(2))};c.strokeStyle='rgba(255,235,240,.38)';c.lineWidth=9;c.save();c.translate(5,6);d(c);c.stroke();c.restore();c.strokeStyle=rgba(pk[0],.78);c.lineWidth=9;d(c);c.stroke()}if(o.over)o.over(c);c.restore();
 cere(c);c.strokeStyle='rgba(255,225,232,.35)';c.lineWidth=4;c.stroke()}
const headProfile=c=>{c.beginPath();c.moveTo(-190,760);c.bezierCurveTo(-190,620,-190,560,-240,470);c.bezierCurveTo(-360,330,-370,60,-250,-90);c.bezierCurveTo(-130,-240,130,-260,250,-130);c.bezierCurveTo(320,-50,322,30,318,100);c.bezierCurveTo(330,150,370,220,398,262);c.bezierCurveTo(400,290,360,296,342,300);c.bezierCurveTo(362,330,366,345,346,362);c.bezierCurveTo(366,382,350,404,336,410);c.bezierCurveTo(348,470,300,510,240,506);c.bezierCurveTo(170,508,130,520,120,600);c.lineTo(122,760);c.closePath()};
module.exports={armDraw:arm,createCanvas,W,H,PI,cl,mix,seg,ease,out,back,S,col,rgba,rnd,lg,rg,glow,rr,el,tube,text,pop,P,pmix,wob,joints,lp,fig,legs,xray,brain,headProfile,buf,torsoP,cere};
