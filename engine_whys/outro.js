/* The Little Whys: the ending of every video. outro(c,u,{D,f,under}) u = seconds since it starts, D = its length, f = when the voice says "Follow", under(c) draws the scene below */
const L=require('./lib');const{W,H,PI,cl,mix,seg,ease,out,back,S,col,rgba,el,rnd}=L;const N='#17123a',Y='#ffd23f',R='#ff4d5e';
const spring=(t,k=7,w=17)=>t<=0?0:1-Math.exp(-k*t)*Math.cos(w*t);
function mark(c,x,y,s,o={}){const g=o.grow??1,a=o.arms??1,sq=o.sq||0;c.save();c.translate(x,y);c.scale(s*(1+sq),s*(1-sq));c.translate(-540,-600);c.lineCap='round';c.lineJoin='round';c.strokeStyle=c.fillStyle=o.k||N;const J=[540,719],ln=(p,q,w=128)=>{c.lineWidth=w;c.beginPath();c.moveTo(...p);c.lineTo(...q);c.stroke()};
 if(g>0){const b=[mix(540,430,cl(g)),mix(719,870,cl(g))];ln(J,b);const arm=(ex,ey,sd)=>{const dx=ex-J[0],dy=ey-J[1],l=Math.hypot(dx,dy)*cl(g*1.1),A=Math.atan2(dy,dx),r=A+sd*(1-a)*1.75+sd*(o.wave||0);ln(J,[J[0]+Math.cos(r)*l,J[1]+Math.sin(r)*l])};arm(330,430,-1);arm(750,430,1)}
 el(c,540,330-(o.hd||0),92,92);c.fill();c.restore()}
const heart=(c,x,y,s)=>{c.save();c.translate(x,y);c.scale(s,s);c.beginPath();c.moveTo(0,34);c.bezierCurveTo(-62,-8,-44,-52,-18,-46);c.bezierCurveTo(-6,-44,0,-32,0,-26);c.bezierCurveTo(0,-32,6,-44,18,-46);c.bezierCurveTo(44,-52,62,-8,0,34);c.closePath();c.restore()};
const word=(c,s,x,y,sz,k,a=1,al='center')=>{c.save();c.globalAlpha*=a;c.font=`${sz}px PopBlack`;c.textAlign=al;c.fillStyle=k;c.fillText(s,x,y);c.restore()};
function outro(c,u,{D,f,under}){const cx=540,cy=1065,k=.5,hit=.4,bye=S(u,D-.45,D-.05),a=1-bye;under(c);
 c.fillStyle=`rgba(8,5,34,${.34*S(u,0,.4)*a})`;c.fillRect(0,0,W,H);
 // Little y drops onto the blanket, opens its arms, and gives one small hop when the heart is tapped
 const q=seg(u,.05,hit),fall=(1-q*q)*-1250,tap=f+.62,hop=u>tap?Math.max(0,Math.sin(cl((u-tap)/.4)*PI))*46:0,land=Math.exp(-Math.abs(u-hit-.07)*15)*.22+(u>tap+.4?Math.exp(-(u-tap-.4)*13)*.1:0),o={grow:1,arms:mix(.55,1,spring(u-hit-.1,6,14)),sq:u<hit?-.1:land,wave:u>1.4?Math.sin(u*5)*.04:0,hd:Math.sin(u*2.6)*3};
 if(u>.05){c.save();c.globalAlpha=a;const y=cy+fall-hop+bye*60;c.fillStyle='rgba(20,5,40,.35)';el(c,cx-38,cy+150,(105-hop*.7)*q,15*q);c.fill();const[O,x]=L.buf('mk');mark(x,cx,y,k,{...o,k:Y});c.save();c.shadowColor='rgba(15,5,40,.6)';c.shadowBlur=26;c.shadowOffsetY=10;c.drawImage(O,0,0);c.restore();c.restore()}
 // one line: follow for more, and the heart
 const p=back(seg(u,f-.08,f+.26));if(p>0){c.save();c.globalAlpha=a;c.translate(cx,1318);c.scale(p,p);const bw=520,hw=124,L0=-(bw+28+hw)/2;c.shadowColor='rgba(15,5,40,.5)';c.shadowBlur=26;c.shadowOffsetY=10;c.beginPath();c.roundRect(L0,-62,bw,124,62);c.fillStyle='#fff';c.fill();const hx=L0+bw+28+hw/2;el(c,hx,0,62,62);c.fill();c.shadowColor='transparent';word(c,'Follow for more',L0+bw/2,20,56,N);
  const on=u>=tap;heart(c,hx,5,.95*(on?1+.5*Math.exp(-(u-tap)*8)*Math.cos((u-tap)*17):1));if(on){c.fillStyle=R;c.fill()}else{c.strokeStyle='#b9b4cf';c.lineWidth=8;c.stroke()}c.restore()}}
module.exports={outro,mark};
