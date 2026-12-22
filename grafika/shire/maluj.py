# malarski wygląd: anizotropowy filtr Kuwahary (C), światło późnego popołudnia, chłodniejsze cienie
import cv2,numpy as np,sys,subprocess,ctypes,os
C=r'''
#include <math.h>
void kuw(const float*I,const float*T,float*O,int W,int H,float R,float q){
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  const float*t=T+3*(y*W+x);float c=t[0],s=t[1],A=t[2];float a=R*(1+A),b=R/(1+A);if(a>2*R)a=2*R;
  float m[8][3]={{0}},v[8]={0},w[8]={0};int r=(int)ceilf(a);
  for(int j=-r;j<=r;j++)for(int i=-r;i<=r;i++){float u=(c*i+s*j)/a,z=(-s*i+c*j)/b,d=u*u+z*z;if(d>1)continue;
   int X=x+i,Y=y+j;X=X<0?0:X>=W?W-1:X;Y=Y<0?0:Y>=H?H-1:Y;const float*p=I+3*(Y*W+X);float g=expf(-2*d);float l=.114f*p[0]+.587f*p[1]+.299f*p[2];
   float an=atan2f(z,u)*(4/(float)M_PI)+8;int k=((int)(an+.5f))&7;
   for(int e=-0;e<1;e++){int K=(k+e)&7;if(d<1e-6){for(int n=0;n<8;n++){w[n]+=g;m[n][0]+=g*p[0];m[n][1]+=g*p[1];m[n][2]+=g*p[2];v[n]+=g*l*l;}}else{w[K]+=g;m[K][0]+=g*p[0];m[K][1]+=g*p[1];m[K][2]+=g*p[2];v[K]+=g*l*l;}}}
  float S=0,o[3]={0,0,0};for(int k=0;k<8;k++){if(w[k]<=0)continue;float b0=m[k][0]/w[k],b1=m[k][1]/w[k],b2=m[k][2]/w[k];float l=.114f*b0+.587f*b1+.299f*b2;float V=v[k]/w[k]-l*l;if(V<0)V=0;float al=1/(1+powf(V*q,4));S+=al;o[0]+=al*b0;o[1]+=al*b1;o[2]+=al*b2;}
  float*P=O+3*(y*W+x);if(S>0)for(int n=0;n<3;n++)P[n]=o[n]/S;else for(int n=0;n<3;n++)P[n]=I[3*(y*W+x)+n];}
}'''
def lib():
    if not os.path.exists('/tmp/kuw.so'):open('/tmp/kuw.c','w').write(C);subprocess.check_call('gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC /tmp/kuw.c -o /tmp/kuw.so -lm',shell=True)
    return ctypes.CDLL('/tmp/kuw.so')
def kuwahara(I,R=5.0,q=.012,sig=2.5):
    I=np.ascontiguousarray(I.astype(np.float32));H,W=I.shape[:2];g=cv2.cvtColor(I/255,cv2.COLOR_BGR2GRAY)
    gx,gy=cv2.Sobel(g,-1,1,0),cv2.Sobel(g,-1,0,1);E,F,G=[cv2.GaussianBlur(a,(0,0),sig) for a in(gx*gx,gx*gy,gy*gy)]
    d=np.sqrt((E-G)**2+4*F*F);l1,l2=(E+G+d)/2,(E+G-d)/2;th=.5*np.arctan2(2*F,E-G)+np.pi/2;A=(l1-l2)/(l1+l2+1e-6)
    T=np.ascontiguousarray(np.dstack([np.cos(th),np.sin(th),A]).astype(np.float32));O=np.zeros_like(I);f=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
    lib().kuw(f(I),f(T),f(O),W,H,ctypes.c_float(R),ctypes.c_float(q));return O
if __name__=='__main__':
    I=cv2.imread(sys.argv[1]);P=kuwahara(I,float(sys.argv[3]),float(sys.argv[4]));cv2.imwrite(sys.argv[2],np.clip(P,0,255).astype(np.uint8))
