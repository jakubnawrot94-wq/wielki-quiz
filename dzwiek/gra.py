"""Dźwięki gry: kostka, kroki pionka zależne od planszy, dobra/zła odpowiedź, trójkącik, teleport, wygrana."""
from silnik import *;from petla import wczytaj
K=os.environ.get('WQ_KENNEY','/home/claude/audio/zr/CC0-Public-Domain-Sounds')+'/';OUT=os.environ.get('WQ_GRA','/home/claude/audio/gra');os.makedirs(OUT,exist_ok=True)
def dopisz(x,k,db,kb=56):
    h=int(.12*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=limit(x*10**(db/20)/m,.85);e=np.abs(x).max(1);i=np.where(e>.002)[0];x=x[:i[-1]+1200];n=min(len(x)//3,2400);x[-n:]*=np.linspace(1,0,n)[:,None];w=f'{OUT}/{k}.wav';sf.write(w,x,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-c:a','libopus','-b:a',f'{kb}k',f'{OUT}/{k}.ogg'],check=True);print(k,round(len(x)/SR,2),'s',os.path.getsize(f'{OUT}/{k}.ogg')//1024,'kB')
def kl(f,g=1,r=1.,hp=80,lp=None):
    x=wczytaj(K+f);x=np.stack([np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x[:,c]) for c in(0,1)],1).astype(np.float32) if r!=1 else x;e=np.abs(x).max(1);x=x[max(0,np.where(e>e.max()*.04)[0][0]-60):];x=filt(x,'highpass',hp);x=filt(x,'lowpass',lp) if lp else x;return x/np.abs(x).max()*g
def zloz(L,dl,sala='pokoj',wet=.25):
    o=np.zeros((int(dl*SR),2),np.float32)
    for t,x,p in L:a=int(t*SR);n=min(len(x),len(o)-a);o[a:a+n]+=x[:n]*np.array([1-max(0,p),1+min(0,p)],np.float32)
    return o+wet*kolo(o,sala)
def raz(sek,f,sala,wet):
    u=U(120,1,int(sek*2),hum=.004);f(u);return u.render(sala=sala,wet=wet,lufs=-18)
def main():
    c='kenney_casinoaudio/Audio/'
    dopisz(zloz([(0,kl(c+'dieShuffle2.ogg',.30,1.05,200,7000)[:int(.42*SR)],-.1),(.44,kl(c+'diceThrow2.ogg',.9,1.0,70),.1),(.60,kl(c+'dieThrow3.ogg',.5,1.08,70),.2),(.86,kl(c+'dieThrow1.ogg',.28,1.1,90),.3)],2,'salon',.22),'kostka',-13)
    i='kenney_impactsounds/Audio/';KR=dict(drewno=[('impactWood_light_000',1.15),('impactWood_light_002',1.1),('impactWood_light_003',1.2)],kamien=[('impactPlate_light_000',1.0),('impactPlate_light_002',1.05),('impactGeneric_light_001',1.1)],miekko=[('impactSoft_medium_000',1.3),('impactSoft_medium_002',1.25),('impactSoft_medium_003',1.35)],snieg=[('footstep_snow_000',1.1),('footstep_snow_002',1.1),('footstep_snow_003',1.15)],metal=[('impactTin_medium_000',1.2),('impactTin_medium_002',1.25),('impactTin_medium_003',1.2)])
    for k,L in KR.items():
        o=[]
        for q,(f,r) in enumerate(L):o.append((q*.4,kl(i+f+'.ogg',.8,r,120,6500)[:int(.22*SR)],0))
        x=zloz(o,1.4,'pokoj',.18);x=x[:int(1.2*SR)];dopisz(np.concatenate([x,np.full((1200,2),.0025,np.float32)]),'krok_'+k,-21)   # trzy warianty co 0,4 s
    A=lambda n,v=.6,d=.5:(lambda t:(t,N(n),d,v))
    def ok(u):u.tr(46,[(0,N('G4'),1,.6),(.14,N('C5'),1,.62),(.28,N('E5'),1,.65),(.42,N('G5'),2,.75)],0,0,.35);u.tr(8,[(.28,N('E6'),1,.5),(.42,N('G6'),2,.6)],-5,.2,.5);u.tr(45,[(0,N('C4'),.3,.5),(.42,N('C4')+12,.3,.5)],-7,-.2,.2)
    dopisz(raz(4,ok,'salon',.8),'dobrze',-15)
    def zle(u):u.tr(70,[(0,N('Eb3'),.32,.6),(.36,N('D3'),.32,.55),(.72,N('C3'),.9,.55)],0,0,.25);u.tr(45,[(0,N('Eb2'),.3,.55),(.36,N('D2'),.3,.5),(.72,N('C2'),.5,.55)],-3,0,.2)
    dopisz(raz(4,zle,'salon',.7),'zle',-17)
    def klin(u):
        g=['C4','D4','E4','G4','A4','C5','D5','E5','G5','A5','C6','E6'];u.tr(46,[(i*.085,N(n),1.4,.45+.03*i) for i,n in enumerate(g)],0,-.1,.4);u.tr(9,[(1.02,N('C6'),1,.5),(1.02,N('G6'),1,.5),(1.3,N('E6'),1.5,.5)],-4,.2,.5);u.tr(48,[(.95,N(n),1.8,.5) for n in('C4','G4','E5')],-7,0,.4);u.tr(56,[(1.02,N('G4'),.2,.5),(1.25,N('C5'),.9,.55)],-6,.1,.35)
    dopisz(raz(5,klin,'hala',.6),'trojkat',-15)
    def tp(u):g=[N('D5')+x for x in(0,2,4,7,9,12,14,16,19,21,24)];u.tr(46,[(i*.06,n,.8,.35+.03*i) for i,n in enumerate(g)],0,.1,.6);u.tr(119,[(0,60,.9,.5)],-6,0,.4);u.tr(8,[(.66,N('D7')-12,1,.5)],-6,.2,.6)
    dopisz(raz(4,tp,'plyta',.6),'teleport',-17)
    def win(u):
        u.tr(56,[(0,N('G4'),.22,.6),(.33,N('G4'),.22,.6),(.66,N('G4'),.22,.6),(1,N('C5'),.9,.75),(2,N('A4'),.45,.65),(2.5,N('C5'),.45,.7),(3,N('D5'),.9,.75),(4,N('E5'),3.2,.8)],0,.1,.4);u.tr(60,[(1,N('E4'),.9,.65),(2,N('F4'),.9,.6),(3,N('G4'),.9,.65),(4,N('G4'),3.2,.7),(1,N('G3'),.9,.6),(3,N('B3'),.9,.6),(4,N('C4'),3.2,.7)],-3,-.2,.4)
        u.tr(48,[(a,N(n),d,.6) for a,d,q in((1,.95,'C3 G3 E4'),(2,.95,'F3 C4 A4'),(3,.95,'G3 D4 B4'),(4,3.4,'C3 G3 E4 C5')) for n in q.split()],-5,0,.4);u.tr(47,[(1,N('C3'),.5,.6),(3,N('G2'),.5,.6)]+[(3.5+i*.0625,N('G2'),.1,.3+.04*i) for i in range(8)]+[(4,N('C3'),2,.75)],-4,0,.3);u.tr(46,[(4+i*.07,N('C4')+x,1.5,.5) for i,x in enumerate((0,4,7,12,16,19,24,28,31,36))],-6,.2,.5);u.tr(0,[(4,49,2,.5)],-9,0,.4,dr=True);u.tr(9,[(4.7,N('G6'),1,.5),(4.85,N('C7'),1.5,.5)],-9,.2,.5)
    dopisz(raz(8,win,'hala',.7),'wygrana',-14,72)
    x=kl(i+'impactWood_light_001.ogg',.8,1.9,500,6000)[:int(.06*SR)];dopisz(np.concatenate([x,np.zeros((600,2),np.float32)]),'tyk',-27,40)
if __name__=='__main__':main()
