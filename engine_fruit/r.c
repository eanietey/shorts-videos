// small 3D renderer (signed distance shapes) for fruit people
#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <omp.h>
typedef struct{float x,y,z;}V;
#define NP 48
static inline V v(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V nrm(V a){return mul(a,1/(len(a)+1e-9f));}
static inline V mixv(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static inline V mulv(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float smin(float a,float b,float k){float h=fmaxf(k-fabsf(a-b),0)/k;return fminf(a,b)-h*h*k*.25f;}
static inline float smax(float a,float b,float k){return -smin(-a,-b,k);}
static inline float caps(V p,V a,V b,float r){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-r;}
static inline float cone(V p,V a,V b,float r0,float r1){V pa=sub(p,a),ba=sub(b,a);float h=cl(dot(pa,ba)/dot(ba,ba),0,1);return len(sub(pa,mul(ba,h)))-(r0+(r1-r0)*h);}
static inline float ell(V p,V r){float k0=len(v(p.x/r.x,p.y/r.y,p.z/r.z)),k1=len(v(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-6f);}
static inline float box(V p,V b,float r){V q=v(fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r);return len(v(fmaxf(q.x,0),fmaxf(q.y,0),fmaxf(q.z,0)))+fminf(fmaxf(q.x,fmaxf(q.y,q.z)),0)-r;}
static inline V rx(V p,float c,float s){return v(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
static inline V ry(V p,float c,float s){return v(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
static inline V rz(V p,float c,float s){return v(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
static inline float hs(float n){float s=sinf(n)*43758.5453f;return s-floorf(s);}
static float ns(V p){V i=v(floorf(p.x),floorf(p.y),floorf(p.z)),f=sub(p,i);f=v(f.x*f.x*(3-2*f.x),f.y*f.y*(3-2*f.y),f.z*f.z*(3-2*f.z));float n=i.x+i.y*57+i.z*113;
 #define H(a) hs(n+a)
 #define MX(a,b,t) ((a)+((b)-(a))*(t))
 return MX(MX(MX(H(0),H(1),f.x),MX(H(57),H(58),f.x),f.y),MX(MX(H(113),H(114),f.x),MX(H(170),H(171),f.x),f.y),f.z);}
enum{SKIN,EYE,LID,BROW,MOU,LEAF,STEM,CLOTH,HAIR,GOLD,TEAR,HAND,PHONE,LASH,BOW,PROP=30};
typedef struct{const float*P;int k;float cb,sb,cy,sy,cp,sp,cr,sr;float ez,bz[2],mz,nz,mo;V tr[2];}Ch;
typedef struct{Ch c[3];int n;const float*pr;int np;}Sc;
static float headbase(int k,V p){if(k==1){float a=len(sub(p,v(0,-.16f,0)))-.97f,b=len(sub(p,v(0,.62f,0)))-.62f;return smin(a,b,.62f);}
 V q=v(p.x,p.y/.95f,p.z);float d=len(q)-1.f;float t=sqrtf(p.x*p.x+p.z*p.z);return d+ .10f*expf(-t*t*22)*(p.y>0);}
static float surf(int k,float x,float y){float z=1.6f;for(int i=0;i<40;i++){float d=headbase(k,v(x,y,z));z-=d*.9f;if(d<.002f)break;}return z;}
static void prep(Ch*c,const float*P){c->P=P;c->k=(int)P[0];c->cb=cosf(-P[4]);c->sb=sinf(-P[4]);c->cy=cosf(-P[5]);c->sy=sinf(-P[5]);c->cp=cosf(P[6]);c->sp=sinf(P[6]);c->cr=cosf(-P[7]);c->sr=sinf(-P[7]);
 int k=c->k;c->ez=surf(k,.33f,.10f)-.13f;c->bz[0]=surf(k,.17f,.46f);c->bz[1]=surf(k,.54f,.42f);c->mo=k==0?-.50f:-.46f;c->mz=surf(k,0,c->mo);c->nz=surf(k,0,-.12f);
 for(int i=0;i<2;i++){float t=P[17+i];float x=(i?1:-1)*(.36f+.10f*t),y=-.12f-.62f*t;c->tr[i]=v(x,y,surf(k,x,y)+.004f);}}
static inline V tohead(const Ch*c,V p){p=add(p,v(0,.85f,0));p=ry(p,c->cy,c->sy);p=rx(p,c->cp,c->sp);p=rz(p,c->cr,c->sr);return sub(p,v(0,.85f,0));}
static inline V tobody(const Ch*c,V p){p=sub(p,v(c->P[1],c->P[2],c->P[3]));return ry(p,c->cb,c->sb);}
#define U(d2,m2) {float _d=(d2);if(_d<d){d=_d;*m=(m2);}}
static inline float leaf(V p,V a,V b,float w,float th){V d=sub(b,a);float L=len(d);V u=mul(d,1/L);V q=sub(p,a);float h=dot(q,u);float t=cl(h/L,0,1);float ww=w*powf(sinf(3.1416f*powf(t,.75f)+.0001f)+.02f,.8f);V r=sub(q,mul(u,cl(h,0,L)));V o=nrm(v(a.x+b.x,(a.y+b.y)*.4f,a.z+b.z));float n=dot(r,o);V s=sub(r,mul(o,n));float ds=len(s);return (sqrtf(powf(ds/(ww+.02f),2)+powf(n/th,2))-1)*th*.8f;}
static float head(const Ch*c,V p,int*m){const float*P=c->P;int k=c->k;float d=headbase(k,p);*m=SKIN;V ap=v(fabsf(p.x),p.y,p.z);float sg=p.x<0?-1:1;
 // ears of light: cheeks
 d=smin(d,len(sub(ap,v(.55f,-.26f,c->mz-.20f)))-.20f-.05f*cl(P[16],0,1),.22f);
 d=smin(d,ell(sub(p,v(0,-.13f,c->nz+.02f)),k==0?v(.15f,.13f,.13f):v(.085f,.075f,.09f)),.08f);
 // mouth
 {V q=sub(p,v(0,c->mo,c->mz));q.y-=P[16]*(q.x*q.x*1.9f-.03f);float w=P[15],h=.022f+P[14];float e=ell(q,v(w,h,.26f));if(e<.3f){float d2=smax(d,-e,.035f);if(d2>d+.004f&&e<.02f)*m=MOU;d=d2;}}
 // eyes
 V eq=sub(ap,v(.33f,.10f,c->ez));float le=len(eq);
 if(le<.6f){float r=k==1?.245f:.225f;
  float up=P[10],lo=P[11];V n1=nrm(v(.10f,1,.0f));float cut=r*(.86f-1.50f*up);float ly=dot(eq,n1)+.16f*eq.z*0;float lid=fmaxf(le-(r+.028f),cut-ly);float cut2=r*(.70f-.55f*lo);float lid2=fmaxf(le-(r+.022f),cut2+ly);
  float L=fminf(lid,lid2);d=smax(d,-(le-(r+.005f)),.03f);if(L<d){*m=LID;}d=smin(d,L,.045f);U(le-r,EYE)
  if(k!=0){for(int i=0;i<3;i++){float a=.35f+.33f*i;float yy=cut-.015f;V b0=v(cosf(a)*r*.98f+.0f,yy+.01f+.012f*i,sinf(a)*r*.98f);V b1=v(b0.x*1.32f+.02f,yy+.055f,b0.z*1.22f);U(caps(eq,b0,b1,.012f),LASH)}}}
 // brows
 {V a=v(.16f,.47f+P[12],c->bz[0]+.0f),b=v(.52f,.45f+P[13],c->bz[1]+.0f),md=v(.34f,.52f+(P[12]+P[13])*.5f,(c->bz[0]+c->bz[1])*.5f+.035f);float r=k==0?.058f:.030f;float e=smin(cone(ap,a,md,r,r*1.05f),cone(ap,md,b,r*1.05f,r*.5f),.03f);if(k==1){a.y-=.04f;}U(e,k==0?HAIR:BROW)}
 // tears
 for(int i=0;i<2;i++)if(P[17+i]>=0){U(ell(sub(p,c->tr[i]),v(.042f,.060f,.035f)),TEAR)}
 if(k==0){ // moustache, side hair, glasses
  V q=sub(ap,v(.17f,-.30f,c->mz+.05f));q=rz(q,.94f,.34f);float mm=ell(q,v(.24f,.085f,.10f));mm=smin(mm,ell(sub(ap,v(.36f,-.36f,c->mz-.02f)),v(.12f,.06f,.08f)),.08f);U(mm+.006f*sinf(p.x*70+p.y*20),HAIR)
  float h=len(sub(ap,v(.93f,.20f,-.18f)))-.22f;h=smin(h,len(sub(ap,v(.97f,-.04f,-.12f)))-.19f,.08f);h=smin(h,len(sub(ap,v(.86f,.42f,-.22f)))-.17f,.08f);U(h+.012f*sinf(p.x*24)*sinf(p.y*26)*sinf(p.z*22),HAIR)
  V g=sub(ap,v(.34f,.09f,c->ez+.27f));float t=sqrtf(g.x*g.x+g.y*g.y)-.285f;U(sqrtf(t*t+g.z*g.z)-.017f,GOLD) U(caps(ap,v(0,.13f,c->ez+.30f),v(.07f,.12f,c->ez+.28f),.016f),GOLD) U(caps(ap,v(.62f,.12f,c->ez+.25f),v(.90f,.15f,.36f),.014f),GOLD)
  U(cone(p,v(0,.88f,0),v(.06f,1.10f,0),.055f,.04f),STEM) U(leaf(p,v(.04f,1.02f,0),v(.62f,1.20f,.12f),.17f,.035f),LEAF)}
 else if(k==1){ // leaf hair
  U(cone(p,v(0,1.15f,0),v(-.07f,1.52f,-.02f),.06f,.045f),STEM)
  float rg=.022f*sinf((p.x*1.0f+p.y*.55f+p.z*.4f)*15)+.012f*sinf((p.y*1.3f-fabsf(p.x))*23);float hb=headbase(1,p)-.10f;hb=smin(hb,ell(sub(p,v(0,-.42f,-.34f)),v(1.12f,.98f,.86f)),.25f);hb=smin(hb,ell(sub(ap,v(.95f,-.40f,.10f)),v(.24f,.72f,.42f)),.14f);
  V fo=v(p.x+.10f*(p.y>0?p.y:0),p.y+.10f,0);float fe=.84f-len(v(fo.x*1.02f,fmaxf(fo.y,0)*.95f,0))+.05f*sinf(p.x*9+1);fe=p.z>0?fe:fe-1.6f*(-p.z)-.0f;hb=smax(hb+rg,fe,.07f);U(hb,LEAF)
  U(leaf(p,v(.05f,1.30f,0),v(.72f,1.62f,.10f),.20f,.04f),LEAF)
  U(len(sub(ap,v(1.0f,-.80f,.40f)))-.055f,GOLD)}
 else{U(cone(p,v(0,.88f,0),v(.03f,1.05f,0),.05f,.04f),STEM) V b=sub(ap,v(.24f,1.05f,.1f));U(ell(b,v(.24f,.16f,.10f)),BOW) U(len(sub(p,v(0,1.04f,.14f)))-.09f,BOW)}
 return d;}
static float hand(V p,V h,V dir,float s){float d=ell(sub(p,h),v(.17f,.17f,.15f));V side=nrm(v(-dir.y,dir.x,.2f));for(int i=0;i<4;i++){V a=add(h,mul(side,(i-1.5f)*.075f));V b=add(a,add(mul(dir,.20f-.02f*fabsf(i-1.5f)),v(0,0,.10f)));d=smin(d,caps(p,a,b,.047f),.04f);}d=smin(d,caps(p,h,add(h,add(mul(side,.19f*s),mul(dir,.07f))),.05f),.05f);return d;}
static float body(const Ch*c,V p,int*m){const float*P=c->P;float d=caps(p,v(0,-.75f,0),v(0,-1.35f,-.02f),.27f);*m=SKIN;
 float t=ell(sub(p,v(0,-2.95f,0)),v(c->k==0?.98f:.80f,1.95f,.62f));t=smin(t,caps(p,v(-.52f,-1.55f,0),v(.52f,-1.55f,0),.26f),.30f);
 V sl=v(-.72f,-1.62f,0),sr=v(.72f,-1.62f,0),el=v(P[19],P[20],P[21]),hl=v(P[22],P[23],P[24]),er=v(P[25],P[26],P[27]),hr=v(P[28],P[29],P[30]);
 V wl=mixv(el,hl,.80f),wr=mixv(er,hr,.80f);float a=smin(cone(p,sl,el,.25f,.20f),cone(p,el,wl,.20f,.165f),.06f);a=fminf(a,smin(cone(p,sr,er,.25f,.20f),cone(p,er,wr,.20f,.165f),.06f));t=smin(t,a,.07f);
 // collar
 {V q=sub(p,v(0,-1.22f,.02f));float r=sqrtf(q.x*q.x+q.z*q.z)-.34f;t=smin(t,sqrtf(r*r+(q.y+.25f*q.z)*(q.y+.25f*q.z))-.075f,.05f);}
 t+=.010f*sinf(p.y*9+sinf(p.x*5)*1.5f);U(t,CLOTH)
 U(caps(p,wl,hl,.105f),HAND) U(caps(p,wr,hr,.105f),HAND)
 V dl=nrm(sub(hl,el)),dr=nrm(sub(hr,er));if(len(sub(p,hl))<.7f){U(hand(p,hl,dl,-1),HAND)}else U(len(sub(p,hl))-.45f,HAND) if(len(sub(p,hr))<.7f){U(hand(p,hr,dr,1),HAND)}else U(len(sub(p,hr))-.45f,HAND)
 if(P[31]>.5f){V q=sub(p,add(hr,P[31]<1.5f?v(-.10f,.12f,.02f):v(-.02f,.20f,-.13f)));if(P[31]<1.5f){q=rz(q,.94f,.34f);q=ry(q,.3f,.95f);U(box(q,v(.19f,.42f,.03f),.03f),PHONE)}else{q=rx(q,.90f,.43f);U(box(q,v(.22f,.42f,.03f),.03f),PHONE)}}
 return d;}
static float map(const Sc*s,V p,int*m,int*w){float d=1e9f;*m=0;*w=0;
 for(int i=0;i<s->n;i++){const Ch*c=&s->c[i];V q=tobody(c,p);int mm=0;float hb=len(sub(q,v(0,.12f,0)))-1.75f;float e;
  if(hb>.25f)e=hb;else e=head(c,tohead(c,q),&mm);if(e<d){d=e;*m=mm;*w=i;}
  float bb=box(sub(q,v(0,-1.95f,.3f)),v(2.1f,2.4f,1.7f),.1f);int m2=0;if(bb>.25f)e=bb;else e=body(c,q,&m2);if(e<d){d=e;*m=m2;*w=i;}
  if(i==0||1){}}
 for(int i=0;i<s->np;i++){const float*q=s->pr+i*12;V r=sub(p,v(q[1],q[2],q[3]));float e;int t=(int)q[0];
  if(t==0)e=box(r,v(q[4],q[5],q[6]),q[7]);
  else if(t==1){float o=len(r)-q[4];e=fmaxf(fabsf(o)-.025f,r.y-q[5]);e=smin(e,fmaxf(sqrtf(r.x*r.x+r.z*r.z)-q[4]*.45f,fabsf(r.y+q[4]*.95f)-.05f),.04f);float so=fmaxf(len(r)-q[4]*.97f,r.y-(q[5]-.10f));if(so<e){e=so;t=3;}}
  else e=caps(r,v(0,0,0),v(q[4],q[5],q[6]),q[7]);
  if(e<d){d=e;*m=PROP+t;*w=i;}}
 return d;}
static float mapd(const Sc*s,V p){int a,b;return map(s,p,&a,&b);}
static V nor(const Sc*s,V p,float e){V a=v(e,-e,-e),b=v(-e,-e,e),c=v(-e,e,-e),d=v(e,e,e);return nrm(add(add(mul(nrm(a),mapd(s,add(p,a))),mul(nrm(b),mapd(s,add(p,b)))),add(mul(nrm(c),mapd(s,add(p,c))),mul(nrm(d),mapd(s,add(p,d))))));}
typedef struct{float r,g,b,a;int id;float z;V n;}Px;
static V L3(const float*q){return v(q[0],q[1],q[2]);}
static Px shade(const Sc*s,const float*L,V ro,V rd){Px o;memset(&o,0,sizeof o);o.id=-1;float t=ro.z-3.2f;if(t<.5f)t=.5f;int m,w;float d=0;int hit=0;float tmax=ro.z+3.5f;
 for(int i=0;i<90&&t<tmax;i++){V p=add(ro,mul(rd,t));d=map(s,p,&m,&w);if(d<.0024f){hit=1;break;}t+=d*.82f;}
 if(!hit)return o;for(int i=0;i<3;i++)t+=map(s,add(ro,mul(rd,t)),&m,&w)*.9f;V p=add(ro,mul(rd,t));V n=nor(s,p,.006f);V kd=nrm(L3(L)),kc=L3(L+3),rdv=nrm(L3(L+6)),rc=L3(L+9),at=L3(L+12),ab=L3(L+15);
 V al=v(.8f,.8f,.8f);float sp=.25f,gl=24,sss=0;V em=v(0,0,0);const float*P=m<PROP?s->c[w].P:0;V q,h;int k=0;if(P){q=tobody(&s->c[w],p);h=tohead(&s->c[w],q);k=s->c[w].k;}
 float bump=0;
 V skin=k==1?v(.70f,.72f,.20f):v(.93f,.42f,.06f);
 if(m==SKIN||m==LID||m==HAND){V z=m==HAND||q.y<-.95f?q:h;al=skin;sss=.55f;sp=.35f;gl=26;
  if(k==1){float f=ns(mul(z,26));al=mixv(al,v(.45f,.40f,.10f),ss(.70f,.84f,f)*.55f);al=mixv(al,v(.80f,.55f,.18f),ss(.25f,-.7f,z.y)*.30f+.25f*ns(mul(z,2.2f)));if(z.y>.4f)al=mixv(al,v(.60f,.72f,.20f),ss(.4f,1.1f,z.y)*.6f);bump=.05f;}
  else{float f=ns(mul(z,17));al=mixv(al,v(.98f,.55f,.12f),ns(mul(z,2.0f))*.5f);al=mul(al,.86f+.20f*f);bump=.30f;if(k==0)al=mixv(al,v(.80f,.36f,.10f),.22f);if(k==2)al=v(.98f,.52f,.10f);}
  if(m!=HAND&&q.y>-.95f){float b=expf(-(powf(fabsf(h.x)-.58f,2)+powf(h.y+.24f,2))*16)*(h.z>0);al=mixv(al,v(.95f,.26f,.16f),b*(k==1?.50f:.34f));float e=expf(-powf(len(sub(v(fabsf(h.x),h.y,0),v(.33f,.04f,0)))-.27f,2)*260)*(h.z>0);e*=ss(.10f,-.04f,h.y);al=mixv(al,mulv(al,v(.80f,.55f,.45f)),e*.5f);
   if(k!=0){float mo=s->c[w].mo;V z2=sub(h,v(0,mo,0));z2.y-=P[16]*(z2.x*z2.x*1.9f-.03f);float r=sqrtf(powf(z2.x/(P[15]+.05f),2)+powf(z2.y/(.075f+P[14]),2));if(h.z>0)al=mixv(al,v(.82f,.22f,.20f),ss(1.08f,.86f,r)*.75f);}}}
 else if(m==EYE){V e=sub(h,v((h.x<0?-1:1)*.33f,.10f,s->c[w].ez));e=nrm(e);V g=nrm(v(sinf(P[8]),sinf(P[9]),cosf(P[8])*cosf(P[9])));float a=acosf(cl(dot(e,g),-1,1));al=mixv(v(.93f,.91f,.88f),v(.80f,.62f,.55f),ss(.9f,1.4f,a)*.5f);V ic=k==1?v(.28f,.17f,.07f):k==0?v(.20f,.34f,.42f):v(.25f,.16f,.08f);float ir=.60f;if(a<ir){V x=sub(e,g);float an=atan2f(x.y,x.x);al=mixv(mul(ic,.9f+.5f*ns(v(an*6,a*4,1))),mul(ic,2.1f),ss(.0f,-.35f,x.y)*.8f*ss(ir,ir*.4f,a)+.1f);al=mul(al,1-.75f*ss(ir*.80f,ir,a));}al=mixv(al,v(.012f,.010f,.012f),ss(.33f,.29f,a));sp=.9f;gl=140;V c1=nrm(v(-.30f,.38f,.88f)),c2=nrm(v(.30f,-.28f,.92f));em=add(mul(v(1,1,1),ss(.965f,.978f,dot(e,c1))*1.1f),mul(v(1,1,1),ss(.984f,.992f,dot(e,c2))*(.35f+.6f*P[38])));float sh=ss(.02f,.20f,e.y)*.45f;al=mul(al,1-sh);}
 else if(m==MOU){float mo=s->c[w].mo;V z=sub(h,v(0,mo,0));z.y-=P[16]*(z.x*z.x*1.9f-.03f);float H=.022f+P[14];al=v(.16f,.025f,.03f);if(P[14]>.03f){float dp=s->c[w].mz-h.z;if(z.y>H*.30f&&dp<.30f)al=v(.90f,.88f,.82f);else if(z.y<-H*.25f)al=v(.70f,.20f,.20f);}sp=.3f;}
 else if(m==BROW||m==LASH){al=m==LASH?v(.05f,.04f,.03f):v(.13f,.15f,.05f);sp=.1f;}
 else if(m==HAIR){al=mul(v(.78f,.76f,.73f),.72f+.4f*ns(v(h.x*14,h.y*42,h.z*14)));sp=.12f;gl=10;sss=.3f;}
 else if(m==LEAF){float f=ns(v(h.x*4,h.y*4,h.z*4));if(k==1)f=f*.6f+.4f*(sinf((h.x+h.y*.55f+h.z*.4f)*15)*.5f+.5f);al=k==1?mixv(v(.075f,.20f,.05f),v(.16f,.34f,.07f),f):v(.18f,.42f,.08f);float vn=fabsf(sinf((h.y*1.3f+fabsf(h.x))*17));al=mul(al,k==1&&h.y<1.25f?.94f:.80f+.28f*ss(.0f,.25f,vn));sp=.45f;gl=22;sss=.35f;}
 else if(m==STEM)al=v(.26f,.15f,.07f);
 else if(m==GOLD){al=v(.55f,.38f,.12f);sp=1.4f;gl=60;}
 else if(m==TEAR){al=mixv(skin,v(.95f,.97f,1),.45f);sp=2.4f;gl=90;em=v(.05f,.06f,.07f);}
 else if(m==BOW){al=v(.85f,.16f,.22f);sp=.4f;}
 else if(m==PHONE){al=v(.03f,.03f,.035f);sp=1;gl=80;if(P[31]>1.5f&&n.z<-.3f)em=v(.35f,.45f,.6f);}
 else if(m==CLOTH){al=L3(P+32);V c2=L3(P+35);float y=-1.18f-q.y;int fr=q.z>0;if(k==0){if(fr&&fabsf(q.x)<.36f*(1-ss(0,1.15f,y))+.0f&&y>-.2f&&y<1.1f)al=c2;else{float kn=sinf(q.x*62)*.5f+.5f;al=mul(al,.80f+.26f*kn*(.6f+.4f*sinf(q.y*70)));if(fr&&y>1.0f&&powf(q.x,2)+powf(sinf(q.y*7.f+1.5708f)/7.f,2)<.0036f)al=v(.30f,.18f,.08f);}}else if(fr&&fabsf(q.x)<.24f*(1-ss(0,.50f,y))&&y>-.1f&&y<.5f)al=skin;else al=mul(al,.94f+.06f*sinf(q.x*90)*sinf(q.y*90));sp=P[38]>.5f&&k==1?.55f:.06f;gl=P[38]>.5f&&k==1?30:8;sss=.15f;}
 else{const float*r=s->pr+w*12;al=L3(r+8);if(m==PROP+0){V z=sub(p,L3(r+1));al=mul(al,.72f+.42f*ns(v(z.x*1.5f,z.y*9,z.z*16)));sp=.35f;}if(m==PROP+3){al=v(.80f,.36f,.08f);al=mul(al,.85f+.3f*ns(mul(p,9)));sp=.8f;gl=50;}if(m==PROP+1)sp=.8f;}
 if(bump>0){V z=h;float e=.03f,f=17;float a=ns(mul(z,f));V g=v(ns(mul(add(z,v(e,0,0)),f))-a,ns(mul(add(z,v(0,e,0)),f))-a,ns(mul(add(z,v(0,0,e)),f))-a);n=nrm(sub(n,mul(g,bump*.55f)));}
 // light
 float ao=0;{float sc=1;for(int i=1;i<=4;i++){float hh=.05f+.11f*i;ao+=(hh-mapd(s,add(p,mul(n,hh))))*sc;sc*=.62f;}ao=cl(1-.75f*ao,.25f,1);}
 float sh=1;{float tt=.06f;for(int i=0;i<12&&tt<3.0f;i++){float dd=mapd(s,add(add(p,mul(n,.02f)),mul(kd,tt)));sh=fminf(sh,7*dd/tt);if(sh<.01f)break;tt+=cl(dd,.09f,.5f);}sh=cl(sh,0,1);sh=sh*sh*(3-2*sh);}
 float nl=dot(n,kd),wr=cl((nl+sss*.55f)/(1+sss*.55f),0,1),df=cl(nl,0,1);V dc=mul(kc,(wr*(1-0)+0)*(sh*.92f+.08f));V te=mulv(kc,v(.55f,.14f,.05f));dc=add(dc,mul(te,sss*fmaxf(wr-df,0)*1.6f*(sh*.7f+.3f)));
 float up=n.y*.5f+.5f;V am=mul(add(mul(at,up),mul(ab,1-up)),ao);float fr=powf(cl(1+dot(n,rd),0,1),3.0f);float rl=cl(dot(n,rdv)*.75f+.25f,0,1);V c=mulv(al,add(dc,am));c=add(c,mul(rc,rl*(fr*1.5f+.12f*df)*ao*(m==EYE?.3f:1)));
 V hv=nrm(sub(kd,rd));c=add(c,mul(kc,sp*powf(cl(dot(n,hv),0,1),gl)*sh*.55f));V hr=nrm(sub(rdv,rd));c=add(c,mul(rc,sp*powf(cl(dot(n,hr),0,1),gl)*.5f));c=add(c,em);
 o.r=c.x;o.g=c.y;o.b=c.z;o.a=1;o.id=w*64+m;o.z=t;o.n=n;return o;}
// out: W*H*4 float, premultiplied linear
void render(const float*chars,int nc,const float*props,int np,const float*L,const float*cam,int W,int H,int x0,int y0,int x1,int y1,int aa,float*out){
 Sc s;s.n=nc;s.pr=props;s.np=np;for(int i=0;i<nc;i++)prep(&s.c[i],chars+i*NP);Px*b=calloc(W*H,sizeof(Px));for(int i=0;i<W*H;i++)b[i].id=-1;V ro=v(cam[0],cam[1],cam[2]);float f=cam[3];
 #define RAY(X,Y) nrm(v(((X)-W*.5f)/(H*.5f),-((Y)-H*.5f)/(H*.5f),-f))
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++)b[y*W+x]=shade(&s,L,ro,RAY(x+.5f,y+.5f));
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){Px*q=&b[y*W+x];float*o=out+(y*W+x)*4;float r=q->r,g=q->g,bb=q->b,a=q->a;
  if(aa&&x>x0&&y>y0&&x<x1-1&&y<y1-1){int e=0;Px*nb[4]={q-1,q+1,q-W,q+W};for(int i=0;i<4;i++)if(nb[i]->id!=q->id||(q->a>0&&(fabsf(nb[i]->z-q->z)>.06f||dot(nb[i]->n,q->n)<.82f)))e=1;
   if(e){r=g=bb=a=0;static const float ox[4]={.125f,.625f,.375f,.875f},oy[4]={.375f,.125f,.875f,.625f};for(int i=0;i<4;i++){Px z=shade(&s,L,ro,RAY(x+ox[i],y+oy[i]));r+=fminf(z.r,1.6f)*.25f;g+=fminf(z.g,1.6f)*.25f;bb+=fminf(z.b,1.6f)*.25f;a+=z.a*.25f;}}}
  o[0]=r;o[1]=g;o[2]=bb;o[3]=a;}
 free(b);}
