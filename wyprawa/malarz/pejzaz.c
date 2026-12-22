/* pejzaże liczone promieniami: 0 = skały o zmierzchu nad morzem mgły, 1 = nocne mokradła */
#include <math.h>
#include <string.h>
typedef struct{float x,y,z;}V;
static inline V v(float a,float b,float c){V r={a,b,c};return r;}
static inline V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static inline V mu(V a,float k){return v(a.x*k,a.y*k,a.z*k);}static inline V ml(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline V nm(V a){return mu(a,1/sqrtf(dt(a,a)));}
static inline V mx(V a,V b,float t){return v(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,a.z+(b.z-a.z)*t);}
static inline float cl(float x){return x<0?0:x>1?1:x;}static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float hs(int x,int y){unsigned n=(unsigned)x*374761393u+(unsigned)y*668265263u;n=(n^(n>>13))*1274126177u;n^=n>>16;return (n&0xffffff)/16777215.f;}
static inline V nd(float x,float y){int i=(int)floorf(x),j=(int)floorf(y);float f=x-i,g=y-j,u=f*f*(3-2*f),w=g*g*(3-2*g),du=6*f*(1-f),dw=6*g*(1-g),a=hs(i,j),b=hs(i+1,j),c=hs(i,j+1),d=hs(i+1,j+1),k=a-b-c+d;return v(a+(b-a)*u+(c-a)*w+k*u*w,du*(b-a+k*w),dw*(c-a+k*u));}
static float fb(float x,float y,int o){float a=0,b=.5f;for(;o--;){a+=b*nd(x,y).x;b*=.5f;float t=2.03f*(.8f*x-.6f*y);y=2.03f*(.6f*x+.8f*y)+1.7f;x=t;}return a;}
static float er(float x,float y,int o){float a=0,b=1,p=0,q=0;for(;o--;){V n=nd(x,y);p+=n.y;q+=n.z;a+=b*n.x/(1+p*p+q*q);b*=.5f;float t=2.f*(.8f*x-.6f*y);y=2.f*(.6f*x+.8f*y);x=t;}return a;}
static float rg(float x,float y,int o){float a=0,b=.5f,p=1;for(;o--;){float r=1-fabsf(2*nd(x,y).x-1);r*=r;a+=b*r*p;p=r;b*=.5f;float t=2.1f*(.8f*x-.6f*y);y=2.1f*(.6f*x+.8f*y);x=t;}return a;}
static int SC;static float SEED=0;
static float ter(float x,float z,int o){
 if(SC==0){float X=x+SEED,e=er(X*.42f,z*.42f,o),r=rg(X*.33f+3,z*.33f,o>6?6:o),h=.95f*e*e*1.25f+1.55f*r*r*1.6f-.25f;
  float t=h*5.5f+.5f*nd(X*1.3f,z*1.3f).x,f=floorf(t),s=(f+ss(.35f,.95f,t-f)-.5f*nd(X*1.3f,z*1.3f).x)/5.5f;h=h*.55f+s*.45f;
  float k=ss(2.6f,.3f,z)*ss(-.2f,-1.6f,x+.35f*z);h=h*(1-ss(3.2f,.6f,z))+(.10f+.10f*e)*ss(3.2f,.6f,z);h+=k*.62f;
  float g=expf(-(x*x)/(.55f+.10f*z*z));return h*(1-.62f*g*ss(1.f,4.f,z));}
 float h=.42f*(fb(x*.55f+SEED,z*.55f,o)-.50f);h+=.05f*(fb(x*4,z*4,o>4?4:o)-.45f);float d=ss(13,26,z);h=h*(1-d)+d*(2.6f*er(x*.12f+4,z*.12f,o)-.55f);
 float g=expf(-(x*x)/(1.2f+.30f*z));h-=.085f*g*ss(1.0f,2.6f,z);h-=.030f*ss(2.f,5.f,z);h+=.10f*ss(2.4f,1.0f,z)*ss(.5f,2.0f,fabsf(x+.2f));return h;}
static V SUN;
static V niebo(V d,int ch){float y=d.y<0?0:d.y,s=cl(dt(d,SUN));V c;
 if(SC==0){c=mx(v(.98f,.50f,.22f),v(.46f,.30f,.42f),ss(0,.20f,y));c=mx(c,v(.085f,.13f,.27f),ss(.12f,.62f,y));c=mx(c,mu(v(.42f,.33f,.48f),.9f),.55f*(1-s)*ss(.30f,0,y));
  c=ad(c,mu(v(1.5f,.72f,.25f),.75f*powf(s,14)+.35f*powf(s,4)));c=ad(c,mu(v(9,6.5f,3.6f),ss(.99962f,.99985f,dt(d,SUN))));
  if(ch&&d.y>.01f){float q=1.f/(d.y+.10f),a=fb(d.x*q*1.15f+9,d.z*q*.62f+2,7),b=fb(d.x*q*1.15f+9+SUN.x*.10f,d.z*q*.62f+2+.07f,5);float m=ss(.47f,.72f,a)*ss(.0f,.10f,d.y);V l=mx(v(.23f,.20f,.33f),v(1.45f,.70f,.36f),cl(.42f+(a-b)*5.5f)*(.35f+.65f*powf(s,1.5f)));c=mx(c,l,m*.82f);}}
 else{c=mx(v(.20f,.34f,.33f),v(.055f,.115f,.165f),ss(0,.22f,y));c=mx(c,v(.012f,.028f,.062f),ss(.15f,.7f,y));c=ad(c,mu(v(.40f,.55f,.55f),.55f*powf(s,18)+.20f*powf(s,5)));
  /* księżyc w pierwszej kwadrze */float m=dt(d,SUN);if(m>.9994f){V u=nm(v(SUN.z,0,-SUN.x)),w=v(0,1,0);float a=dt(d,u)/.0315f,b=(dt(d,w)-SUN.y)/.0315f,r=sqrtf(a*a+b*b);float D=ss(1.f,.95f,r)*ss(.0f,.09f,sqrtf((a+.46f)*(a+.46f)+(b-.18f)*(b-.18f))-.93f);c=ad(c,mu(v(2.4f,2.6f,2.3f),D));c=ad(c,mu(v(.06f,.08f,.09f),ss(1.f,.97f,r)));}
  if(ch){float q=1.f/(d.y+.12f),a=fb(d.x*q*.9f+3,d.z*q*.5f,7);float k=ss(.45f,.75f,a)*ss(0,.12f,d.y);c=mx(c,mu(v(.17f,.26f,.29f),.55f+1.1f*powf(s,6)),k*.75f);
   float gx=atan2f(d.x,d.z)*150,gy=d.y*170;int i=(int)floorf(gx),j=(int)floorf(gy);float h=hs(i,j);if(h>.972f){float X=gx-i-.5f,Y=gy-j-.5f;c=ad(c,mu(v(.8f,.95f,1.f),(1-k)*ss(.30f,.0f,sqrtf(X*X+Y*Y))*(h-.965f)*22*ss(.08f,.3f,d.y)));}}}
 return c;}
static float idz(V o,V d,float t,float T,int n){float pt=t,ph=1;for(int i=0;i<n&&t<T;i++){V p=ad(o,mu(d,t));float h=p.y-ter(p.x,p.z,t<6?9:7);if(h<.0004f*t){float a=pt,b=t;for(int k=0;k<6;k++){float m=.5f*(a+b);V q=ad(o,mu(d,m));if(q.y<ter(q.x,q.z,9))b=m;else a=m;}return b;}pt=t;ph=h;t+=fmaxf(.0025f*t,h*(SC?.42f:.24f));if(d.y>0&&p.y>3.4f)return -1;}return -1;}
static float cien(V p){float s=1,t=.02f;for(int i=0;i<46&&t<9;i++){V q=ad(p,mu(SUN,t));float h=q.y-ter(q.x,q.z,6);s=fminf(s,.5f+9*h/t);if(s<=0)return 0;t+=fmaxf(.02f,h*.6f);}return cl(s);}
static V grunt(V p,V d,float t){float e=.0009f*t+.0004f;float a=ter(p.x,p.z,10);V n=nm(v(a-ter(p.x+e,p.z,10),e,a-ter(p.x,p.z+e,10)));V k;float N=fb(p.x*9,p.z*9,5),sh=cien(p),l=cl(dt(n,SUN)),ao=.45f+.55f*n.y;
 if(SC==0){float w=.5f+.5f*sinf(p.y*46+3*fb(p.x*2,p.z*2,3)*6);k=mx(v(.17f,.13f,.125f),v(.36f,.27f,.23f),N*.9f+.10f*w);float tr=ss(.72f,.90f,n.y+.18f*(N-.5f))*ss(1.35f,.75f,p.y);k=mx(k,mx(v(.13f,.14f,.055f),v(.30f,.19f,.13f),fb(p.x*14,p.z*14,4)),tr*.9f);
  V c=ml(k,ad(mu(v(4.4f,2.15f,.95f),l*sh),ad(mu(v(.20f,.25f,.46f),ao*1.35f),mu(v(.55f,.26f,.17f),.40f*cl(.4f-.6f*n.y+.3f)))));float rim=powf(1-cl(-dt(n,d)),4);return ad(c,mu(v(.85f,.42f,.24f),rim*.16f*(.3f+.7f*sh)));}
 k=mx(v(.030f,.048f,.026f),v(.115f,.135f,.055f),fb(p.x*16,p.z*16,4));k=mu(k,.35f+.95f*fb(p.x*42,p.z*24,3)*1.4f);V c=ml(k,ad(mu(v(.95f,1.35f,1.30f),l*sh*1.1f),mu(v(.26f,.44f,.47f),ao)));float mok=ss(.03f,.0f,p.y);return mu(c,1-.45f*mok);}
static V mgla(V c,V o,V d,float t,float X,float Y){float s=cl(dt(d,SUN));
 if(SC==0){V a=mx(v(.36f,.31f,.46f),v(1.15f,.60f,.32f),powf(s,3));float f=1-expf(-powf(t*.062f,1.45f));c=mx(c,a,f*.93f);
  float b=5.2f,y0=.12f,dy=fabsf(d.y)<1e-4f?1e-4f:d.y;V p=ad(o,mu(d,t));float wz=.55f+1.0f*fb(p.x*.55f+2,p.z*.38f,5);float q=1.9f*wz*expf(-(o.y-y0)*b)*(1-expf(-t*dy*b))/(dy*b);q=1-expf(-cl(q/12)*12);return mx(c,mx(v(.55f,.46f,.60f),v(1.55f,.86f,.50f),powf(s,2.2f)*.9f),q*.90f*ss(1.2f,4.5f,t));}
 V a=mx(v(.085f,.165f,.175f),v(.30f,.44f,.43f),powf(s,5));float f=1-expf(-powf(t*.075f,1.35f));c=mx(c,a,f*.94f);V p=ad(o,mu(d,t));float b=7.f,dy=fabsf(d.y)<1e-4f?-1e-4f:d.y,wz=ss(.32f,.74f,fb(p.x*.42f+5,p.z*.30f,5));float q=1.25f*wz*expf(-o.y*b)*(1-expf(-t*dy*b))/(dy*b);q=1-expf(-cl(q/8)*8);return mx(c,mx(v(.17f,.29f,.30f),v(.42f,.58f,.56f),powf(s,3)),q*.80f*ss(2.f,6.f,t));}
void maluj(float*O,float*M,int w,int h,int sc,float seed,float camx,float camy,float pitch,float fov,float sx,float sy){SC=sc;SEED=seed;SUN=nm(v(sx,sy,1));float g=ter(camx,0,8);V o=v(camx,sc?camy:g+camy,0);float cp=cosf(pitch),sp=sinf(pitch);
 #pragma omp parallel for schedule(dynamic,4)
 for(int j=0;j<h;j++)for(int i=0;i<w;i++){float X=(i+.5f-w*.5f)/h*fov,Y=(h*.5f-j-.5f)/h*fov;V d=nm(v(X,Y*cp+sp,cp-Y*sp));V c;float t=idz(o,d,.05f,46,900);int wd=0;
  if(sc==1&&d.y<0){float tw=-o.y/d.y;if(tw>0&&(t<0||tw<t)){wd=1;V p=ad(o,mu(d,tw));float k=.010f*ss(9,1,tw)+.0022f;float a=fb(p.x*7,p.z*17,3)-.44f,b=fb(p.x*8+9,p.z*15,3)-.44f;V n=nm(v(a*k*6,1,b*k*6));V r=ad(d,mu(n,-2*dt(d,n)));if(r.y<.002f)r.y=.002f;r=nm(r);V q=ad(p,v(0,.001f,0));float u=idz(q,r,.02f,40,170);V R;if(u>0){V z=ad(q,mu(r,u));R=mgla(grunt(z,r,tw+u),q,r,u,X,Y);}else R=mgla(niebo(r,1),q,r,46,X,Y);
    float fr=.10f+.90f*powf(1-cl(-d.y),4);float gl=ter(p.x,p.z,6);c=mx(mu(v(.010f,.028f,.026f),1.f),R,fr*.96f);c=mu(c,.80f+.2f*ss(0,-.05f,gl));c=mgla(c,o,d,tw,X,Y);t=tw;}}
  if(!wd){if(t>0){V p=ad(o,mu(d,t));c=mgla(grunt(p,d,t),o,d,t,X,Y);}else{c=niebo(d,1);c=mx(c,mgla(c,o,d,46,X,Y),ss(.10f,-.01f,d.y));}}
  float*q=O+3*(j*w+i);q[0]=c.x;q[1]=c.y;q[2]=c.z;M[2*(j*w+i)]=t<0?99:t;M[2*(j*w+i)+1]=wd;}}
