"""Sowa do dziupli dębu: 3 klatki (oczy otwarte, przymknięte, zamknięte), noc, światło księżyca z prawej."""
import cv2,numpy as np
def sowa(st,w=66,h=88,Z=6):
    W,H=w*Z,h*Z;R=np.random.default_rng(2);im=np.zeros((H,W,4),np.float32);S=Z*w/66.
    def el(x,y,a,b,k,c,al=1.):
        m=np.zeros((H,W),np.uint8);cv2.ellipse(m,(int(x*S*16),int(y*S*16)),(int(a*S*16),int(b*S*16)),k,0,360,255,-1,cv2.LINE_AA,4);m=m.astype(np.float32)/255*al;im[...,:3]=im[...,:3]*(1-m[...,None])+np.array(c,np.float32)*m[...,None];im[...,3]=np.maximum(im[...,3],m) if al>=1 else im[...,3]
    def pl(P,c,al=1.):
        m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[(np.array(P)*S*16).astype(np.int32)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255*al;im[...,:3]=im[...,:3]*(1-m[...,None])+np.array(c,np.float32)*m[...,None];im[...,3]=np.maximum(im[...,3],m)
    c0,c1,c2=(.20,.19,.19),(.11,.11,.12),(.36,.35,.34)
    el(33,58,21,29,0,c0);pl([(13,14),(21,24),(13,32)],c0);pl([(53,14),(45,24),(53,32)],c0);el(33,31,21.5,17.5,0,c0)
    for i in range(210):   # pióra na piersi
        y=R.uniform(44,84);x=33+R.normal(0,9);
        if abs(x-33)>20*np.sqrt(max(0,1-((y-58)/29)**2)):continue
        el(x,y,1.5,3.1,R.uniform(-14,14),[c1,c2,(.27,.26,.26)][i%3],.62)
    el(15.5,60,6,22,8,(.13,.13,.14),.75);el(50.5,60,6,22,-8,(.19,.185,.18),.75)
    for x in(24.2,41.8):
        el(x,31,10.4,11.6,0,(.33,.315,.30));el(x,31,9,10.2,0,(.255,.25,.25))
        for k in range(26):a=k/26*6.283;el(x+8*np.cos(a),31+9*np.sin(a),.55,1.9,np.degrees(a)-90,(.17,.17,.175),.6)
        el(x,31,6.9,6.9,0,(.05,.05,.06));el(x,31,6.1,6.1,0,(.10,.52,.92));el(x,31,5.1,5.1,0,(.16,.66,1.));el(x,31,3.2,3.2,0,(.02,.02,.03));el(x+1.7,29,1.1,1.1,0,(1,.98,.95))
        if st:o=(31-7.4)+[0,8.5,14.8][st];pl([(x-7.6,22),(x+7.6,22),(x+7.6,o-1),(x+4,o+1.4),(x,o+2.2),(x-4,o+1.4),(x-7.6,o-1)],(.235,.225,.225));el(x,o+.4,6,.7,0,(.09,.09,.10)) if st==2 else 0
    pl([(33,33),(36,37.5),(33,44),(30,37.5)],(.17,.25,.32));pl([(16.5,20.5),(31,28.5),(32,26),(20,17)],c2,.9);pl([(49.5,20.5),(35,28.5),(34,26),(46,17)],(.46,.45,.43),.9)
    y,x=np.mgrid[0:H,0:W].astype(np.float32);sw=np.clip(.72+.45*(x/W-.45)-.35*(y/H-.4),.35,1.15);oko=(im[...,2]>.8)&(im[...,0]<.3);im[...,:3]*=np.where(oko,1.,sw)[...,None];o=im[...,:3]*np.array([1.18,1.0,.86]);o=np.where(oko[...,None],im[...,:3],o)
    a=im[...,3]*(1-np.clip((y/H-.80)/.18,0,1));f=lambda q:cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA);A=f(a);return np.clip(f(o*a[...,None])/np.maximum(A,1e-3)[...,None],0,1),A
if __name__=='__main__':
    T=[]
    for i in range(3):c,a=sowa(i);T.append(c*a[...,None]+.05*(1-a[...,None]))
    cv2.imwrite('sowa.png',cv2.resize((np.hstack(T)*255).astype(np.uint8),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC))
