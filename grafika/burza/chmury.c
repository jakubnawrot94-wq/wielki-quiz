/* Chmury burzowe do motywu „Burza”: marsz promienia przez warstwę chmur (szum Perlina i Worleya), smugi deszczu pod podstawą chmur.
   Trzy niezależne oświetlenia (liniowo, można je potem dowolnie dodawać): dzienne światło zza chmur, piorun z lewej, piorun z prawej.
   gcc -O3 -march=native -ffast-math -fopenmp chmury.c -lm -o chmury;  ./chmury <wynik.raw> W H rzedy ogniskowa_px pochylenie_stopnie probki ziarno
   Wynik: float32 [rzedy][W][10] = RGB dzienne, RGB lewy, RGB prawy, przezroczystość */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define N 128
#define M 64
static float B[N][N][N],D[M][M][M];
static inline uint32_t hh(int x,int y,int z,int s){uint32_t h=x*374761393u+y*668265263u+z*2147483647u*3u+s*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;h*=2246822519u;return h^(h>>13);}
static inline float r01(int x,int y,int z,int s){return (hh(x,y,z,s)&0xffffff)/16777216.f;}
static float worley(float x,float y,float z,int p,int s){ /* x,y,z w 0..p, okresowo */
  int X=floorf(x),Y=floorf(y),Z=floorf(z);float d=9;for(int k=-1;k<2;k++)for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){int a=X+i,b=Y+j,c=Z+k,A=((a%p)+p)%p,Q=((b%p)+p)%p,C=((c%p)+p)%p;float u=a+r01(A,Q,C,s)-x,v=b+r01(A,Q,C,s+1)-y,w=c+r01(A,Q,C,s+2)-z,e=u*u+v*v+w*w;if(e<d)d=e;}
  d=sqrtf(d);return d>1?0:1-d;}
static float grad(int x,int y,int z,int s,float u,float v,float w){float a=r01(x,y,z,s)*6.2832f,b=r01(x,y,z,s+7)*2-1,c=sqrtf(1-b*b);return u*cosf(a)*c+v*sinf(a)*c+w*b;}
static float perlin(float x,float y,float z,int p,int s){int X=floorf(x),Y=floorf(y),Z=floorf(z);float u=x-X,v=y-Y,w=z-Z;
#define F(t) ((t)*(t)*(t)*((t)*((t)*6-15)+10))
#define G(i,j,k) grad((X+i)%p,(Y+j)%p,(Z+k)%p,s,u-i,v-j,w-k)
#define L(a,b,t) ((a)+((b)-(a))*(t))
  float a=F(u),b=F(v),c=F(w);return L(L(L(G(0,0,0),G(1,0,0),a),L(G(0,1,0),G(1,1,0),a),b),L(L(G(0,0,1),G(1,0,1),a),L(G(0,1,1),G(1,1,1),a),b),c);}
static float zak(float x,float a,float b){x=(x-a)/(b-a);return x<0?0:x>1?1:x;}
static float gl(float a,float b,float x){x=zak(x,a,b);return x*x*(3-2*x);}
static inline float pr(const float*T,int n,float x,float y,float z){x-=floorf(x);y-=floorf(y);z-=floorf(z);x*=n;y*=n;z*=n;int X=x,Y=y,Z=z;float u=x-X,v=y-Y,w=z-Z;X&=n-1;Y&=n-1;Z&=n-1;int X1=(X+1)&(n-1),Y1=(Y+1)&(n-1),Z1=(Z+1)&(n-1);
#define Q(a,b,c) T[((c)*n+(b))*n+(a)]
  return L(L(L(Q(X,Y,Z),Q(X1,Y,Z),u),L(Q(X,Y1,Z),Q(X1,Y1,Z),u),v),L(L(Q(X,Y,Z1),Q(X1,Y,Z1),u),L(Q(X,Y1,Z1),Q(X1,Y1,Z1),u),v),w);}
/* świat w km: x w prawo, y w głąb, z w górę */
static float baza(float x,float y){return .95f+.42f*(pr(&B[0][0][0],N,x*.045f+.2f,y*.045f+.7f,.31f)-.5f)*2-.42f*gl(8.5f,3.f,y+.35f*x+2.4f*(pr(&B[0][0][0],N,x*.07f,y*.07f,.8f)-.5f)*2);}
static float gest(float x,float y,float z,int tani){float b=baza(x,y),h=(z-b)/2.4f;if(h<-.22f||h>1)return 0;
  float q=pr(&B[0][0][0],N,x*.21f,y*.21f,z*.26f+.13f),w=pr(&B[0][0][0],N,x*.052f+.5f,y*.052f+.1f,.6f);
  float c=.47f+.95f*(w-.42f)+.42f*gl(-.02f,.40f,h);float d=q-(1-c);d-=.62f*(1-gl(-.22f,.13f,h));if(d<=0)return 0;
  if(!tani){float e=pr(&D[0][0][0],M,x*.80f+z*.1f,y*.80f,z*.9f);d-=(1-e)*.26f*(1-zak(d,0,.6f));e=pr(&D[0][0][0],M,x*2.7f,y*2.7f,z*2.9f);d-=(1-e)*.09f*(1-zak(d,0,.4f));if(d<=0)return 0;}
  return (d>.30f?.30f:d)*26.f;}
static float ulewa(float x,float y,float z){float b=baza(x,y);if(z>b+.25f)return 0;float s=x+.35f*(b-z)*.6f;float w=pr(&B[0][0][0],N,s*.052f+.37f,y*.045f+.21f,.43f),p=pr(&D[0][0][0],M,s*.45f,y*.3f,z*.045f);return gl(.50f,.74f,w+.10f*(p-.5f))*(.30f+.70f*p)*.42f*gl(-.1f,.35f,z+.12f);}
int main(int c,char**v){int W=atoi(v[2]),H=atoi(v[3]),R=atoi(v[4]);float f=atof(v[5]),po=atof(v[6])*M_PI/180;int S=atoi(v[7]),sd=atoi(v[8]);
#pragma omp parallel for
  for(int k=0;k<N;k++)for(int j=0;j<N;j++)for(int i=0;i<N;i++){float x=(float)i/N,y=(float)j/N,z=(float)k/N,p=0,a=.5f,w=0;for(int o=0,q=4;o<5;o++,q*=2,a*=.5f)p+=a*perlin(x*q,y*q,z*q,q,sd+o*31);p=.5f+p*1.15f;
    w=.625f*worley(x*5,y*5,z*5,5,sd+300)+.25f*worley(x*10,y*10,z*10,10,sd+310)+.125f*worley(x*20,y*20,z*20,20,sd+320);float m=zak(p,(1-w)*.62f-.12f,1.02f);B[k][j][i]=m;}
#pragma omp parallel for
  for(int k=0;k<M;k++)for(int j=0;j<M;j++)for(int i=0;i<M;i++){float x=(float)i/M,y=(float)j/M,z=(float)k/M;D[k][j][i]=.55f*worley(x*4,y*4,z*4,4,sd+400)*1.3f+.3f*worley(x*8,y*8,z*8,8,sd+410)*1.3f+.15f*worley(x*16,y*16,z*16,16,sd+420)*1.3f;}
  float*O=calloc((size_t)W*R*10,4);
  /* pioruny: x,y,z (km) i moc */
  float PI_[2][3][4]={{{-3.6f,5.2f,1.25f,1.f},{-4.4f,6.4f,1.7f,.9f},{-2.3f,7.4f,1.5f,.6f}},{{3.7f,6.6f,1.3f,1.f},{5.0f,7.6f,1.75f,.9f},{2.2f,8.6f,1.5f,.6f}}};
  float sl[3]={-.80f,.42f,-.09f};{float n=sqrtf(sl[0]*sl[0]+sl[1]*sl[1]+sl[2]*sl[2]);for(int i=0;i<3;i++)sl[i]/=n;}
#pragma omp parallel for schedule(dynamic,4)
  for(int r=0;r<R;r++)for(int x=0;x<W;x++){float*o=O+((size_t)r*W+x)*10;
    for(int s=0;s<S;s++){float jx=(s+.5f)/S,jy=((s*7)%S+.5f)/S,a=(x+jx-W*.5f)/f,b=-(r+jy-H*.5f)/f,dx=a,dy=cosf(po)+b*sinf(po),dz=-sinf(po)+b*cosf(po),n=1/sqrtf(dx*dx+dy*dy+dz*dz);dx*=n;dy*=n;dz*=n;if(dz<.0015f)dz=.0015f;
      float T=1,C[9]={0},t=1.1f,far=46;float jit=r01(x,r,s,sd+900);t+=jit*.05f;
      for(int k=0;k<420&&t<far&&T>.012f;k++){float dt=.045f+t*.0105f,X=dx*t,Y=dy*t,Z=dz*t;if(Z>3.6f)break;
        float g=gest(X,Y,Z,0),u=ulewa(X,Y,Z);
        if(g+u>0){float ex=g*.95f+u*.22f,A=1-expf(-ex*dt*1.0f);
          /* światło zza chmur: nisko, z głębi po lewej */
          float o1=0,o2=0;if(g>0){float q=.05f;for(int i=0;i<6;i++){o1+=gest(X+sl[0]*q,Y+sl[1]*q,Z+sl[2]*q,i>2)*q*.55f;q*=1.7f;}q=.10f;for(int i=0;i<5;i++){o2+=gest(X+.05f*q,Y+.1f*q,Z+q,1)*q*.5f;q*=1.6f;}}
          float s1=.8f*expf(-o1*.70f)+.2f*expf(-o1*.15f),s2=.7f*expf(-o2*.38f)+.3f*expf(-o2*.10f),am=.035f+.10f*gl(10,40,t);if(g<=0){s1=.35f;s2=.3f;}
          C[0]+=T*A*(s1*.34f*.92f+s2*.30f*.72f+am*.85f);C[1]+=T*A*(s1*.34f*1.0f+s2*.30f*.95f+am);C[2]+=T*A*(s1*.34f*1.02f+s2*.30f*1.25f+am*1.12f);
          for(int l=0;l<2;l++){float e=0;for(int q=0;q<3;q++){float*p=PI_[l][q],ax=p[0]-X,ay=p[1]-Y,az=p[2]-Z,d2=ax*ax+ay*ay+az*az,d=sqrtf(d2)+1e-3f,ol=0;if(p[3]/(d2+.35f)<.004f)continue;
              if(g>0){int K=5;float st=(d<2.2f?d:2.2f)/K;for(int i=0;i<K;i++){float w=(i+.5f)*st/d;ol+=gest(X+ax*w,Y+ay*w,Z+az*w,i>1)*st*.30f;}}e+=p[3]*(expf(-ol*.8f)*.8f+.2f*expf(-ol*.18f))/(d2+.35f);}
            C[3+l*3]+=T*A*e*.86f;C[4+l*3]+=T*A*e*.93f;C[5+l*3]+=T*A*e*1.12f;}
          T*=1-A;}
        t+=dt*((g>0)?1.f:1.35f);}
      for(int i=0;i<9;i++)o[i]+=C[i]/S;o[9]+=T/S;}}
  FILE*F_=fopen(v[1],"wb");fwrite(O,4,(size_t)W*R*10,F_);fclose(F_);return 0;}
