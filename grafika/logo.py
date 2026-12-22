"""Logo i ikony aplikacji (3D, Blender). python logo.py <katalog> [-w px] [-s próbek] [warianty: kolo ikony kolo_tlo ikony_tlo]"""
from plansza_kit import *
import argparse
P_=argparse.ArgumentParser();P_.add_argument('o');P_.add_argument('n',nargs='*');P_.add_argument('-w',type=int,default=512);P_.add_argument('-s',type=int,default=48);P_.add_argument('--bez-tla',action='store_true')
A=P_.parse_args() if __name__=='__main__' else None
G=lambda r=.18,c='#ffcf6a':zloto(c,r)
def kontur(a,n=5.2,m=240):
    """superelipsa w równych odstępach (gęste punkty przy osiach psuły złotą rurkę)"""
    t=np.linspace(0,2*pi,6001);x=a*np.sign(np.cos(t))*np.abs(np.cos(t))**(2/n);y=a*np.sign(np.sin(t))*np.abs(np.sin(t))**(2/n);d=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(y)))]);u=np.linspace(0,d[-1],m,endpoint=False);return list(zip(np.interp(u,d,x),np.interp(u,d,y)))
def pierscien(P,r,k=16):
    """zamknięta rurka po płaskiej krzywej (bez szwu)"""
    P=np.array(P,float);T_=np.roll(P,-1,0)-np.roll(P,1,0);T_/=np.linalg.norm(T_,axis=1)[:,None];N_=np.stack([T_[:,1],-T_[:,0],0*T_[:,0]],1);m=len(P)
    V=[P[i]+N_[i]*r*math.cos(2*pi*j/k)+np.array([0,0,1])*r*math.sin(2*pi*j/k) for i in range(m) for j in range(k)];return np.array(V),[(i*k+j,((i+1)%m)*k+j,((i+1)%m)*k+(j+1)%k,i*k+(j+1)%k) for i in range(m) for j in range(k)]
def promien(c1,c2,c3,R=5.2,**k):
    """barwa przechodząca od środka do brzegu"""
    m=mat(c1,.3,0,Coat_Weight=1.0,Coat_Roughness=.05,**k);t=m.node_tree;N=t.nodes.new;L=t.links.new;b=K._bsdf(m);tc=N('ShaderNodeTexCoord');le=N('ShaderNodeVectorMath');le.operation='LENGTH';L(tc.outputs['Object'],le.inputs[0]);d=N('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=R;L(le.outputs['Value'],d.inputs[0]);r=ramp(t,[(0,c1),(.55,c2),(1,c3)]);L(d.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);return m
def poduszka2(a,h,wyp,m,z=0,n=5.2):
    """zaokrąglony kwadrat (jak ikona telefonu) z łagodnie wypukłym wierzchem"""
    K_=kontur(a,n);k=len(K_);f=[0,.12,.25,.4,.55,.7,.82,.9,.95,.98,1.0];V=[(0,0,z+h+wyp)];F=[]
    for q in f[1:]:V+=[(x*q,y*q,z+h+wyp*(1-q**3)-.16*max(0,(q-.9)/.1)**2) for x,y in K_]
    V+=[(x,y,z-.3) for x,y in K_];F=[(0,1+i,1+(i+1)%k) for i in range(k)];r=len(f)-1
    for j in range(r):F+=[(1+j*k+i,1+(j+1)*k+i,1+(j+1)*k+(i+1)%k,1+j*k+(i+1)%k) for i in range(k)]
    return one((np.array(V,float),F),m)
def obwod(a,r,m,z,n=5.2):
    return one(pierscien([(x,y,z) for x,y in kontur(a,n)],r),m)
def tlo_ikony(c=('#8a4fe0','#5b2aa8','#33156e')):
    if A.bez_tla:return
    poduszka2(4.88,.5,.25,G(.2,'#ffcf6a'));poduszka2(4.5,.62,.30,promien(*c),.02);obwod(4.56,.15,G(.14,'#ffe09a'),.64)
def kolo(R=3.55,z=.8,srodek=True,tarcza='#1d0f38'):
    """sześć szkliwionych trójkątów w kolorach kategorii w złotej obręczy"""
    one(cyl(R*1.06,R*1.06,.42,128),mat(tarcza,.4),(0,0,z-.2));f=R/2.93
    for k in range(6):a0=pi/2-(k+1)*pi/3;o=klin(a0,a0+pi/3,.3*f,2.80*f,.30*f,.36*f,emalia(KOL[k],1.06),z+.1)
    g=G(.16)
    for k in range(6):a=pi/2-k*pi/3;one(tube([(.3*f*math.cos(a),.3*f*math.sin(a),z+.46*f),(2.92*f*math.cos(a),2.92*f*math.sin(a),z+.42*f)],.085*f,12),g)
    one(torus(R*1.015,.23*f,160,18),g,(0,0,z+.34*f))
    if srodek is True:one(torus(.98*f,.17*f,96,18),g,(0,0,z+.74*f));one(sph(.95*f,64,32,.42),mat('#fff6e0',.12,Coat_Weight=1,Subsurface_Weight=.2),(0,0,z+.62*f))
def ikonki(R,z,roz=1.62,gr=.085,r_=.63):
    """ikony kategorii na trójkątach, kość słoniowa; ustawione prosto"""
    m=mat('#fff8ea',.2,0,Coat_Weight=1,Coat_Roughness=.05,Emission_Color='#fff8ea',Emission_Strength=.08);b=MB();f=R/2.93
    for k in range(6):
        a=pi/2-(k+.5)*pi/3;d=r_*R
        for vf in ikona(k,roz*f,gr*f):b.add(T(vf,(d*math.cos(a),d*math.sin(a),z+.80*f)),m)
    b.obj()
def srodek(R,z):
    """środek: złota obręcz i kremowa kopuła jak na planszy"""
    f=R/2.93;g=G(.15,'#ffdc8a');one(torus(.86*f,.17*f,96,18),g,(0,0,z+.76*f));one(sph(.82*f,64,32,.5),mat('#f6eedd',.12,0,Coat_Weight=1,Coat_Roughness=.03),(0,0,z+.62*f))
def w_kolo(): kolo(4.5,srodek=False);srodek(4.5,.8)
def w_ikony(): kolo(4.5,srodek=False);srodek(4.5,.8);ikonki(4.5,.8)
def w_kolo_tlo(): tlo_ikony();kolo(3.86,srodek=False);srodek(3.86,.8)
def w_ikony_tlo(): tlo_ikony();kolo(3.86,srodek=False);srodek(3.86,.8);ikonki(3.86,.8)
W={'kolo':w_kolo,'ikony':w_ikony,'kolo_tlo':w_kolo_tlo,'ikony_tlo':w_ikony_tlo}
if __name__=='__main__':
    os.makedirs(A.o,exist_ok=True)
    for n in A.n or list(W):
        K.reset(5);otoczenie(1.25);swiatla(1.05,52,10);kamera(10.0);W[n]();zdjecie(A.w,A.s,f'{A.o}/{n}.png');print(n,flush=True)
