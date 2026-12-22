"""Składa motywy z noc/: python3 grafika/noc/zloz.py jezioro|meteory <render .npz> <wynik>. Niebo i gwiazdy liczone osobno (ostre), mgła według głębi, poświata, krzywa AgX.
meteory: dwa obrazy – meteory.png (nieruchomy, ze smugami) i noc-meteory.png (bez smug, pod ruch; smugi rysuje AKTY.meteory)."""
import sys,os,json;import numpy as np,cv2
H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,os.path.dirname(H_)+'/pociag'];import niebo as N;from barwy import agx
K,WE,OUT=sys.argv[1:4];os.makedirs(OUT,exist_ok=True);f32=np.float32;W,Hh=1600,900
d=np.load(WE+f'/{K}.npz');a=d['a'].astype(f32);z=d['z'].astype(f32);R=json.load(open(WE+'/rzut.json'))
if a.shape[1]!=W:a=cv2.resize(a,(W,Hh),interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,(W,Hh),interpolation=cv2.INTER_LINEAR)
al=np.clip(a[...,3:],0,1);F,HO,OKO=R['f'],R['ho'],R['oko'];Y,X=np.mgrid[0:Hh,0:W].astype(f32);z=np.where(np.isfinite(z),np.maximum(z,.1),500)
def poswiata(o,prog,ile,r=((2,.5),(6,.3),(16,.2),(40,.12)),lim=14):
    b=np.minimum(np.maximum(o-prog,0),lim);s=cv2.resize(b,(W//4,Hh//4),interpolation=cv2.INTER_AREA);acc=0
    for q,k in r:acc=acc+cv2.GaussianBlur(s,(0,0),q)*k
    return o+cv2.resize(acc,(W,Hh),interpolation=cv2.INTER_LINEAR)*ile*4
def mgla(o,gest,kol,ile=1.):f=np.clip(gest,0,1)[...,None]*ile;return o*(1-f)+kol*f
def koniec(o,n,exp,vig=.26,sat=1.05):
    r=np.hypot((X/W-.5)*1.1,Y/Hh-.5)/.74;o=o*2**exp*(1-vig*np.clip(r,0,1)[...,None]**2.4);o=agx(np.maximum(o,0));l=o.mean(-1,keepdims=True);o=l+(o-l)*sat;o=np.clip(o+np.random.RandomState(1).normal(0,.003,o.shape[:2])[...,None],0,1);cv2.imwrite(f'{OUT}/{n}.png',(o[...,::-1]*255+.5).astype(np.uint8))
def ksiezyc(o,x,y,r,kol='#fff2d6',moc=5.5):
    q=np.hypot(X+.5-x,Y+.5-y);t=np.clip(r+.7-q,0,1)[...,None];D=np.stack([(X-x)/r,(Y-y)/r,np.sqrt(np.clip(1-((X-x)**2+(Y-y)**2)/r**2,0,1))],-1).astype(f32)
    m=N.fbm(D,1.35,5,71,.5);p=np.clip(.86-.62*np.clip(m*2.6+.12,0,1)+.22*N.fbm(D,6,4,5),.30,1.05);p=p*(.80+.20*D[...,2]);h=N.H(kol);o=o+(np.exp(-(q/(r*2.0))**1.15)*.34+np.exp(-(q/(r*6))**1.1)*.10)[...,None]*N.H('#c8dcff');return o*(1-t)+(p[...,None]*h*moc)*t
if K=='jezioro':
    G=[(0,'#3d6c86'),(.045,'#2b5678'),(.16,'#163058'),(.42,'#0b1a3e'),(1,'#070f2a')];P=(N.biegun(((900-800)/F,1,(HO-300)/F),((560-800)/F,1,(HO+60)/F)),N.norm(np.array((.05,1,.05),f32)))
    s,L=N.obraz(F,800,HO,G,None,0,90000,.62,9);s=ksiezyc(s,105,128,27)
    # cienkie chmury podświetlone księżycem
    D=N.kadr(F,800,HO);zz=np.maximum(D[...,2],.015);C=np.stack([D[...,0]/(zz+.10)*1.0,D[...,1]/(zz+.10)*1.0,0*zz+.7],-1).astype(f32);c=np.clip(N.fbm(C,.62,7,12,.56)*2.0-.18,0,1)*np.clip(zz/.05,0,1);q=np.hypot(X-105,(Y-128)*1.3);s=s*(1-.42*c[...,None])+(c*(.045+.55*np.exp(-(q/150)**1.2)+.10*np.exp(-q/520)))[...,None]*N.H('#d2e2ff')
    # mgła: daleki brzeg i pasma nad wodą
    o=a[...,:3]/np.maximum(al,1e-3);km=N.H('#4a7690')*1.0;hh=OKO-(Y-HO)/F*z;f=(1-np.exp(-np.maximum(z-20,0)/210))*np.exp(-np.maximum(hh,0)/26);o=mgla(o,f,km,.66);o=o*al+s*(1-al)
    n=.5+.9*N.fbm(np.stack([X/260,(Y-HO)/26,0*X+.4],-1).astype(f32),1.,5,31);p=np.exp(-((Y-(HO-3))/13)**2)*.85+np.exp(-((Y-(HO+17))/17)**2)*.62+np.exp(-((Y-(HO+58))/26)**2)*.22;blisk=np.clip((z-26)/40,0,1);o=mgla(o,np.clip(p*n,0,1)*np.maximum(blisk,al[...,0]*0),N.H('#7fa9bf')*.80,.50)
    np.save(OUT+'/lin.npy',o.astype(np.float16));koniec(poswiata(o,1.0,.15,lim=5),'jezioro',.76);json.dump(dict(gwiazdy=[[round(x),round(y),round(v,2)] for x,y,v in L if y<290]),open(OUT+'/gwiazdy.json','w'))
if K=='meteory':
    ka=lambda x,y:((x-800)/F,1,(HO-y)/F);P=(N.biegun(ka(40,560),ka(560,0)),N.norm(np.array(ka(150,420),f32)));G=[(0,'#2e5470'),(.05,'#23466a'),(.2,'#142a56'),(.5,'#0b1739'),(1,'#070d26')]
    s,L=N.obraz(F,800,HO,G,P,1.45,150000,1.);o=a[...,:3]/np.maximum(al,1e-3);km=N.H('#4d7896');hh=OKO-(Y-HO)/F*z
    f=(1-np.exp(-np.maximum(z-34,0)/190))*np.exp(-np.maximum(hh,0)/22);o=mgla(o,f,km,.74);o=o*al+s*(1-al)
    n=.55+.9*N.fbm(np.stack([X/240,(Y-HO)/22,0*X+.4],-1).astype(f32),1.,5,31);p=np.exp(-((Y-(HO+4))/11)**2)*.75+np.exp(-((Y-(HO+24))/13)**2)*.45;o=mgla(o,np.clip(p*n,0,1)*np.clip((z-40)/50,0,1),N.H('#86abc4')*.8,.5)
    baza=o;koniec(poswiata(baza,.9,.18),'noc-meteory',.55)
    def smuga(o,x0,y0,x1,y1,sz,moc,kol='#d8f0ff'):      # głowa w (x1,y1)
        dx,dy=x1-x0,y1-y0;Lg=np.hypot(dx,dy);t=((X-x0)*dx+(Y-y0)*dy)/Lg**2;q=np.abs((X-x0)*dy-(Y-y0)*dx)/Lg;u=np.clip(t,0,1);w=sz*(.25+.75*u**1.4);j=u**2.0*np.exp(-(q/w)**2)*(t>0)*np.exp(-np.maximum(t-1,0)*Lg/(sz*1.4));k=N.H(kol)*(u[...,None])+N.H('#7fffd0')*(1-u[...,None]);return o+(j*moc)[...,None]*k*np.clip(1-al[...],0,1)
    m=baza
    for q in((300,150,96,262,2.6,3.6),(214,60,120,112,1.6,1.8),(420,70,250,164,2.,2.4),(1010,90,1216,196,2.8,4.0),(1120,40,1262,92,1.7,2.0),(1296,210,1452,300,2.2,2.6),(820,46,850,8,1.4,1.2),(1180,20,1420,96,1.8,1.6),(560,220,470,300,1.5,1.4)):m=smuga(m,*q)
    koniec(poswiata(m,.9,.18),'meteory',.55);json.dump(dict(gwiazdy=[[round(x),round(y),round(v,2)] for x,y,v in L if y<560 and al[int(y),int(x),0]<.05]),open(OUT+'/gwiazdy.json','w'))
