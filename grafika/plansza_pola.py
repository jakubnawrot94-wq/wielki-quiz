"""Warstwa pól planszy (przezroczysta): python plansza_pola.py <emalia|neon> <wynik.png> [px] [spp]"""
from plansza_kit import *
BOK=59.0   # 56 planszy + 1.5 ramy z każdej strony
def emalia_pola():
    kit_reset(4);otoczenie(1.0);swiatla();kamera(BOK);cien()
    G=zloto('#ffd27a',.24);GC=zloto('#f0b850',.3)
    for i,(x,y,c,t) in enumerate(wezly()):
        if not i:continue
        px,py,_=P(x,y);a=-math.atan2(y-280,x-280);hq=t=='h';w,l=(5.0,5.0) if hq else (3.2,3.4);k=KOL[c]
        b=MB();b.add(rbox(w,l,.72 if not hq else .95,.42),G,False);b.obj((px,py,0),(0,0,a),bevel=.13,seg=4)
        if hq:
            one(poduszka(w-.42,l-.42,.42,.34,.0,z=.75),emalia(k),(px,py,0),(0,0,a))
            one(rbox(w-1.18,l-1.18,.22,.26,z=1.0),mat('#f7f1e2',.3,Coat_Weight=.8,Coat_Roughness=.05),(px,py,0),(0,0,a),bevel=.09,seg=4,smooth=False)
            m=emalia(k,.92);q=MB()
            for vf in ikona_w_polu(c,4.0,.19,a,l-1.18,.2):q.add(vf,m)
            q.obj((px,py,1.25))
        elif t=='t':
            one(poduszka(w-.46,l-.46,.3,.42,.12,z=.5),mat('#1a0b33',.16,Coat_Weight=1,Coat_Roughness=.03),(px,py,0),(0,0,a))
            pol=[(.2,1.12),(-.62,-.15),(-.06,-.15),(-.26,-1.12),(.62,.15),(.06,.15)]
            one(prism([(u*1.22,v*1.12) for u,v in pol],.22,.86),zloto('#ffe9b0',.2),(px,py,0),bevel=.05,seg=3,smooth=False)
            one(prism([(u*1.0,v*.94) for u,v in pol],.12,1.04),mat(k,.25,0,Emission_Color=k,Emission_Strength=.75,Coat_Weight=.6),(px,py,0),bevel=.04,seg=3,smooth=False)
        else:
            one(poduszka(w-.46,l-.46,.42,.42,.34,z=.5),emalia(k),(px,py,0),(0,0,a))
    one(torus(3.3,.36,128,20),G,(0,0,.3));one(torus(2.93,.1,128,12),GC,(0,0,.42))
def neon_pola():
    """ciemne szkło z rurkami w kolorze kategorii (Noc – neony, Synthwave, Automat arcade, Cyberpunk)"""
    kit_reset(4);otoczenie(.7);swiatla(.55);kamera(BOK);cien();B=mat('#14121e',.25,.6,Coat_Weight=.6)
    for i,(x,y,c,t) in enumerate(wezly()):
        if not i:continue
        px,py,_=P(x,y);a=-math.atan2(y-280,x-280);hq=t=='h';w,l=(5.0,5.0) if hq else (3.2,3.4);k=KOL[c] if c!=3 else '#c07a3a';hk=H(k)
        one(rbox(w,l,.7,.42),B,(px,py,0),(0,0,a),bevel=.13,seg=4,smooth=False)
        one(poduszka(w-.3,l-.3,.3,.4,.2,z=.5),mat(tuple(v*(.42 if t!='t' and not hq else .06)+.004 for v in hk),.1,0,Coat_Weight=1,Coat_Roughness=.03,Emission_Color=k,Emission_Strength=.22 if t!='t' and not hq else .02),(px,py,0),(0,0,a))
        r=rbox(w-.36,l-.36,1,.42,6)[0];m=len(r)//2;Q=[(u,v,.92) for u,v in r[:m,:2]];Q+=[Q[0],Q[1]];one(tube(Q,.115,8),em(k,1.15),(px,py,0),(0,0,a))
        if hq:
            q=MB();[q.add(vf,em(k,1.1)) for vf in ikona_w_polu(c,3.5,.15,a,l-.36,.62)];q.obj((px,py,1.15))
        elif t=='t':
            pol=[(.2,1.12),(-.62,-.15),(-.06,-.15),(-.26,-1.12),(.62,.15),(.06,.15)];one(prism([(u*1.05,v) for u,v in pol],.14,.95),em(k,1.3),(px,py,0),bevel=.04,seg=2,smooth=False)
    one(torus(3.3,.3,128,20),B,(0,0,.3));one(torus(3.3,.13,128,14),em('#ffffff',1.8),(0,0,.62))
def poswiata(p,sila=.62):
    """delikatna poświata wokół rurek, wpisana w przezroczystość obrazka"""
    import cv2;im=cv2.imread(p,-1).astype(np.float32)/255;a=im[...,3:];c=im[...,:3]*a;j=np.clip((c.max(-1,keepdims=True)-.62)/.38,0,1);e=c*j;k=im.shape[0]/1640;g=sum(cv2.GaussianBlur(e,(0,0),r*k)*w for r,w in((4,.6),(11,.7),(26,.6)))*sila;ga=np.clip(g.max(-1,keepdims=True),0,.85);oa=a+ga*(1-a);oc=c+g*(1-c*.6);oc=np.minimum(oc,oa);im=np.concatenate([np.where(oa>1e-3,oc/np.maximum(oa,1e-3),0),oa],-1);cv2.imwrite(p,(np.clip(im,0,1)*255+.5).astype(np.uint8))
def kit_reset(s): K.reset(s)
if __name__=='__main__':
    n,out=sys.argv[1],sys.argv[2];px=int(sys.argv[3]) if len(sys.argv)>3 else 900;spp=int(sys.argv[4]) if len(sys.argv)>4 else 24
    dict(emalia=emalia_pola,neon=neon_pola)[n]();zdjecie(px,spp,out)
    if n=='neon':poswiata(out)
