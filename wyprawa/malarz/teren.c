/* wspólne narzędzia malarza terenu: szum, rzut ukośny mapy, cienie */
#include <math.h>
#include <stdlib.h>
#define P(n) for(int n=0;n<H;n++)
static inline float hs(int x,int y,int s){unsigned n=(unsigned)x*374761393u+(unsigned)y*668265263u+(unsigned)s*2246822519u;n=(n^(n>>13))*1274126177u;n^=n>>16;return (n&0xffffff)/16777215.f;}
static inline void nd(float x,float y,int s,float*v,float*dx,float*dy){int i=(int)floorf(x),j=(int)floorf(y);float f=x-i,g=y-j,u=f*f*f*(f*(f*6-15)+10),w=g*g*g*(g*(g*6-15)+10),du=30*f*f*(f*(f-2)+1),dw=30*g*g*(g*(g-2)+1);float a=hs(i,j,s),b=hs(i+1,j,s),c=hs(i,j+1,s),d=hs(i+1,j+1,s),k1=b-a,k2=c-a,k3=a-b-c+d;*v=a+k1*u+k2*w+k3*u*w;*dx=du*(k1+k3*w);*dy=dw*(k2+k3*u);}
/* fbm: tryb 0 zwykły, 1 zerodowany (pochodne), 2 grzbietowy */
void szum(float*O,int W,int H,float k,float ox,float oy,int okt,int tryb,int s){
 #pragma omp parallel for schedule(static)
 P(j)for(int i=0;i<W;i++){float x=i*k+ox,y=j*k+oy,a=0,b=1,sx=0,sy=0,n=0,p=1;for(int o=0;o<okt;o++){float v,dx,dy;nd(x,y,s+o,&v,&dx,&dy);
   if(tryb==1){sx+=dx;sy+=dy;a+=b*v/(1+sx*sx+sy*sy);}else if(tryb==2){float r=1-fabsf(2*v-1);r*=r;a+=b*r*p;p=r;}else a+=b*v;n+=b;b*=.5f;float t=2.02f*(.8f*x-.6f*y);y=2.02f*(.6f*x+.8f*y)+3.7f;x=t+1.3f;}O[j*W+i]=a/n;}}
/* komórki Worleya: odległość do najbliższego punktu, numer komórki */
void komorki(float*D,float*N,float*E,int W,int H,float k,int s){
 #pragma omp parallel for schedule(static)
 P(j)for(int i=0;i<W;i++){float x=i*k,y=j*k,d1=9,d2=9;int X=(int)floorf(x),Y=(int)floorf(y);float id=0;for(int b=-1;b<2;b++)for(int a=-1;a<2;a++){float px=X+a+.1f+.8f*hs(X+a,Y+b,s),py=Y+b+.1f+.8f*hs(X+a,Y+b,s+1),d=hypotf(px-x,py-y);if(d<d1){d2=d1;d1=d;id=hs(X+a,Y+b,s+2);}else if(d<d2)d2=d;}D[j*W+i]=d1;N[j*W+i]=id;E[j*W+i]=d2-d1;}}
static inline float bil(const float*A,int W,int H,float x,float y){if(x<0)x=0;if(y<0)y=0;if(x>W-1.001f)x=W-1.001f;if(y>H-1.001f)y=H-1.001f;int i=(int)x,j=(int)y;float f=x-i,g=y-j;const float*p=A+j*W+i;return (p[0]*(1-f)+p[1]*f)*(1-g)+(p[W]*(1-f)+p[W+1]*f)*g;}
/* miękki cień słońca: kierunek (dx,dy) w siatce, tangens wysokości na 1 komórkę */
void cien(const float*A,float*O,int W,int H,float dx,float dy,float tg,float mx,float mk){
 #pragma omp parallel for schedule(dynamic,8)
 P(j)for(int i=0;i<W;i++){float h0=A[j*W+i],s=1;for(float t=2;t<mx;t*=1.045f,t+=.7f){float x=i+dx*t,y=j+dy*t;if(x<0||y<0||x>=W-1||y>=H-1)break;float d=(h0+t*tg-bil(A,W,H,x,y));float q=.5f+mk*d/t;if(q<s)s=q;if(s<=0)break;}O[j*W+i]=s<0?0:s>1?1:s;}}
/* rzut ukośny: ekran (w,h) -> współrzędne w siatce świata; sp=sin, cp=cos kąta patrzenia; sk = komórek świata na piksel ekranu */
void rzut(const float*A,float*U,float*V,int W,int H,int w,int h,float sk,float sp,float cp,float mxh){
 #pragma omp parallel for schedule(dynamic,8)
 for(int i=0;i<w;i++){float x=i*sk;for(int j=0;j<h;j++){float sy=j*sk;/* promień: y=(sy+z*cp)/sp ; idziemy z góry w dół */
   float z=mxh,pz=mxh,y=0;float st=.6f;for(;;){y=(sy+z*cp)/sp;float a=bil(A,W,H,x,y);if(a>=z||z<=-60){float lo=z,hi=pz;for(int b=0;b<7;b++){float m=.5f*(lo+hi);y=(sy+m*cp)/sp;if(bil(A,W,H,x,y)>=m)lo=m;else hi=m;}break;}pz=z;float d=(z-a)*.35f;z-=d>st?d:st;}
   U[j*w+i]=x;V[j*w+i]=y;}}}
/* kreska: szum przeciągnięty wzdłuż pola kierunków (LIC) – daje pociągnięcia kredki i kreskowanie stoków */
void kreska(const float*N,const float*DX,const float*DY,float*O,int W,int H,int n){
 #pragma omp parallel for schedule(dynamic,8)
 P(j)for(int i=0;i<W;i++){float s=N[j*W+i],m=1;for(int k=-1;k<2;k+=2){float x=i,y=j;for(int t=1;t<=n;t++){int a=(int)(x+.5f),b=(int)(y+.5f);if(a<0||b<0||a>=W||b>=H)break;x+=k*DX[b*W+a];y+=k*DY[b*W+a];a=(int)(x+.5f);b=(int)(y+.5f);if(a<0||b<0||a>=W||b>=H)break;float w=1-(float)t/(n+1);s+=w*N[b*W+a];m+=w;}}O[j*W+i]=s/m;}}
