"""Odgłosy otoczenia: z nagrań (ElevenLabs + wolne nagrania CC0/PD) robi pętle i pojedyncze odgłosy o równej głośności."""
import os,sys,numpy as np,soundfile as sf,librosa;from petla import wczytaj,petla;from silnik import SR,filt,zapisz,glosn,polka,limit,kolo
E='/home/claude/audio/el/';Z='/home/claude/audio/zr/';B=Z+'blanket/data/resources/sounds/';K=Z+'CC0-Public-Domain-Sounds/';OUT=os.environ.get('WQ_OTO','/home/claude/audio/oto');os.makedirs(OUT,exist_ok=True)
def ton(x,hp=60,lp=None,g=None):
    x=filt(x,'highpass',hp);x=filt(x,'lowpass',lp) if lp else x
    return x
def rowno(x,okno=.4,ile=.6):
    """lagodna kompresja: wyskoki (petardy, gwizdki, pszczola) blizej tla"""
    n=int(okno*SR);e=np.sqrt(np.convolve((x**2).mean(1),np.ones(n)/n,'same')+1e-12);m=np.median(e);g=np.minimum(1,(m*1.6/np.maximum(e,1e-9)))**ile;g=np.convolve(g,np.ones(n//2)/(n//2),'same');return x*g[:,None]
def szerzej(x):
    """mono -> szerokie stereo bez zmiany barwy"""
    if np.abs(x[:,0]-x[:,1]).max()>.002:return x
    d=int(.013*SR);y=x.copy();h=filt(np.roll(x,d,0),'highpass',300);y[:,0]+=.45*h[:,0];y[:,1]-=.45*h[:,1];return y
P=dict( # petle: zrodlo, poczatek, dlugosc (None = calosc), dol, gora, kompresja
 ogien=(B+'fireplace.ogg',0,None,120,None,.4),zegar=(E+'zegar.mp3',0,None,80,None,0),kasyno=(E+'kasyno.mp3',0,None,100,9000,.5),neon=(E+'neon.mp3',0,None,60,None,0),plaza=(E+'plaza.mp3',0,None,80,9000,.45),arcade=(E+'arcade.mp3',0,None,120,5000,.6),
 fajerwerki=(E+'fajerwerki.mp3',0,None,50,2600,.7),ptaki=(B+'birds.ogg',4,26,300,None,.4),bryza=(Z+'wind-breeze.wav',20,24,120,6500,.3),laka=(E+'laka.mp3',0,None,180,None,.7),liscie=(E+'liscie.mp3',0,None,140,None,.3),zima=(E+'zima.mp3',0,None,70,None,.2),
 swierszcze=(B+'summer-night.ogg',3,22,250,None,.2),puszcza=(E+'puszcza.mp3',0,None,70,None,.2),lorien=(E+'lorien.mp3',0,None,200,9000,.5),deszcz_morze=(E+'deszcz_morze.mp3',0,None,90,None,.5),skaly=(E+'skaly.mp3',0,None,70,None,.5),mars=(E+'mars.mp3',0,None,80,3800,.3),
 cyber=(E+'cyber.mp3',0,None,50,None,.2),deszcz_miasto=(E+'deszcz_miasto.mp3',0,None,90,None,.2),strumien=(Z+'water-stream.wav',10,22,200,None,.2),karnawal=(E+'karnawal.mp3',0,None,120,1700,.9),studio=(E+'studio.mp3',0,None,90,None,.4),maszyny=(E+'maszyny.mp3',0,None,90,7500,.2),
 jarmark=(E+'jarmark.mp3',0,None,110,None,.3),las_dzien=(Z+'nature-forest-day.wav',12,28,220,None,.3),wodospad=(Z+'water-river.wav',20,22,140,7000,.1),karczma=(E+'karczma.mp3',0,None,110,None,.6),jaskinia=(E+'jaskinia.mp3',0,None,60,None,.3),lawa=(E+'lawa.mp3',0,None,45,None,.2),
 choragwie=(E+'choragwie.mp3',0,None,80,None,.3),port=(E+'port.mp3',0,None,80,None,.4),kuznia=(E+'kuznia.mp3',0,None,60,2400,.5),bagno=(E+'bagno.mp3',0,None,50,None,.2))
J=dict( # pojedyncze: zrodlo, dol, gora
 grzmot=(E+'grzmot.mp3',35,1600),mewa=(E+'mewa.mp3',300,6000),sowa=(E+'sowa.mp3',200,None),wilk=(E+'wilk.mp3',200,None),kruk=(E+'kruk.mp3',250,5000),kon=(E+'kon.mp3',120,None),dzwon=(E+'dzwon.mp3',80,4000),sanie=(E+'sanie.mp3',600,9000),szept=(E+'szept.mp3',200,None),wies=(E+'wies.mp3',250,7000),
 strona1=(K+'kenney_rpgaudio/Audio/bookFlip1.ogg',120,7000),strona2=(K+'kenney_rpgaudio/Audio/bookFlip3.ogg',120,7000),karty=(K+'kenney_casinoaudio/Audio/cardShuffle.ogg',200,8000),zetony=(K+'kenney_casinoaudio/Audio/chipsHandle3.ogg',200,8000),komputer=(K+'sci-fi-sounds/Audio/computerNoise_002.ogg',200,2600),przelot=(K+'sci-fi-sounds/Audio/forceField_004.ogg',60,1500),skrzyp=(K+'kenney_rpgaudio/Audio/creak1.ogg',120,5200))
def na(x,l):return x*10**((l-glosn(x))/20)
def petle():
    for k,(f,a,d,hp,lp,c) in P.items():
        x=wczytaj(f);x=x[int(a*SR):int((a+d)*SR)] if d else x;x=ton(x,hp,lp);x=rowno(x,ile=c) if c else x
        if k=='zegar':
            o=librosa.onset.onset_strength(y=x.mean(1),sr=SR,hop_length=240);o=o-o.mean();ac=np.correlate(o,o,'full')[len(o)-1:];q=np.arange(120,500);T=(q[np.argmax(ac[q])])*240/SR*1.;n=int((len(x)/SR-.6)//(T*2))*2
            m=x.mean(1);L0=int(n*T*SR);w=int(1.5*SR);best=max(range(L0-int(.06*SR),L0+int(.06*SR),24),key=lambda l:np.dot(m[int(.3*SR):int(.3*SR)+w],m[int(.3*SR)+l:int(.3*SR)+l+w]) if int(.3*SR)+l+w<=len(m) else -1);A=int(.3*SR);xf=int(.06*SR);y=x[A:A+best].copy();r=np.linspace(0,1,xf)[:,None];y[-xf:]=y[-xf:]*(1-r)+x[A-xf:A]*r;i=dict(tyk=round(T,3),n=n)
        else:y,i=petla(x,muz=False,xf=min(2,len(x)/SR*.12))
        y=szerzej(y);y=na(y,-30);y=limit(y,.5);zapisz(y,f'{OUT}/{k}.ogg',40);sf.write(f'{OUT}/{k}.wav',y,SR);print(k,round(len(y)/SR,2),i,os.path.getsize(f'{OUT}/{k}.ogg')//1024,'kB',flush=True)
def synt():
    """cichy szum statku i glebia kosmosu z nagran silnikow (Kenney, CC0)"""
    for k,f,r,lp in(('statek','spaceEngineLow_003',.5,420),('stacja','spaceEngineLow_000',.7,700)):
        x=wczytaj(K+f'sci-fi-sounds/Audio/{f}.ogg');x=np.stack([librosa.resample(x[:,c],orig_sr=int(SR*r),target_sr=SR) for c in(0,1)],1).astype(np.float32);x=ton(x,35,lp);y,i=petla(x,muz=False,xf=1.5);n=len(y);t=np.arange(n*2)/SR;y=np.concatenate([y,y]);y*=(.8+.2*np.sin(2*np.pi*t/(n*2/SR)))[:,None];y=szerzej(y);y=y+.5*kolo(y,'hala');y=limit(na(y,-30),.5);zapisz(y,f'{OUT}/{k}.ogg',40);sf.write(f'{OUT}/{k}.wav',y,SR);print(k,len(y)/SR,flush=True)
def jedn(tylko=None):
    for k,(f,hp,lp) in J.items():
        if tylko and k not in tylko:continue
        x=wczytaj(f);x=ton(x,hp,lp);e=np.abs(x).max(1);i=np.where(e>e.max()*.01)[0];x=x[max(0,i[0]-960):i[-1]+4800];
        if k in('strona1','strona2','karty','zetony','komputer','przelot','mewa','kruk','wies','skrzyp'):
            p=np.concatenate([x,np.zeros((int(1.5*SR),2),np.float32)]);x=p*.8+.35*kolo(p,'plener' if k in('mewa','kruk','wies') else 'salon')
        if k=='komputer':x=x[:int(1.6*SR)]
        n=int(.01*SR);x[:n]*=np.linspace(0,1,n)[:,None];n=min(len(x)//3,int(.6*SR));x[-n:]*=np.linspace(1,0,n)[:,None]**2
        h=int(.4*SR);m=np.sqrt(np.convolve((x**2).mean(1),np.ones(h)/h,'same').max());x=x*(10**(-26/20)/m);x=limit(x,.8);w=f'{OUT}/{k}.wav';sf.write(w,x,SR);os.system(f'ffmpeg -y -loglevel error -i {w} -c:a libopus -b:a 48k {OUT}/{k}.ogg');print('1x',k,round(len(x)/SR,2),os.path.getsize(f'{OUT}/{k}.ogg')//1024,'kB',flush=True)
if __name__=='__main__':
    import sys
    if sys.argv[1:]:jedn(sys.argv[1:])
    else:petle();synt();jedn()
