"""Petle z utworow ElevenLabs (katalog WQ_EL/*.mp3) -> WQ_OUT/<motyw>.ogg"""
import sys,os;from petla import *
EL=os.environ.get('WQ_EL','/home/claude/audio/el_muz');OUT=os.environ.get('WQ_OUT','/home/claude/audio/muz');os.makedirs(OUT,exist_ok=True)
KONIEC=dict(rivendell=1,lorien=1,moria=1,halloween=1)   # utwory z wlasnym zakonczeniem: wybrzmienie zachodzi na poczatek
BPM=dict(burza=84,gondor=72,halloween=132,helmowy=88,karnawal=112,kupala=92,mordor=70,plaza=100,pustynia=84,rohan=76,shire=100)
def konc(x):
    m=x.mean(1);h=2400;r=20*np.log10(np.sqrt(np.convolve(m**2,np.ones(h)/h,'same'))[::h]+1e-6);lv=np.percentile(r,70);k=np.where(r>lv-17)[0];a=max(0,k[0]*h-h*4);b=k[-1]*h+int(.35*SR);y=x[a:b].copy();t=x[b:b+int(6*SR)].copy();n=min(len(t),len(y));w=np.linspace(1,0,n)[:,None]**.5;y[:n]+=t[:n]*w;i=int(.03*SR);y[:i]*=np.linspace(0,1,i)[:,None];y[:i]+=x[b:b+i]*np.linspace(1,0,i)[:,None]*0;return y,dict(a=a/SR,b=b/SR,L=(b-a)/SR,tryb='koniec')
DOL=dict(mordor=.68,moria=.72,helmowy=.62,pustynia=.58,kupala=.35,plaza=.35)   # ile odjac ponizej ~120 Hz, zeby bylo slychac na malych glosnikach
def dol(x,k):
    return x-DOL[k]*filt(x,'lowpass',115,1) if k in DOL else x
def jeden(k):
    import json
    x=wczytaj(f'{EL}/{k}.mp3')
    if k in KONIEC:y,i=konc(x);z=mistrz(dol(filt(y,'highpass',32),k),-19);sa=0
    else:y,i=petla(x,bpm=BPM.get(k),minu=.66,miara=3 if k=='halloween' else 4);sa=i['sa'];z=np.concatenate([x[:sa],y]);z=mistrz(dol(filt(z,'highpass',32),k),-19);n=int(.4*SR);z[:n]*=np.linspace(0,1,n)[:,None] if sa>SR else 1
    sf.write(f'{OUT}/{k}.wav',z,SR,subtype='PCM_16');json.dump(dict(petla_od=sa/SR),open(f'{OUT}/{k}.json','w'));return f"{k} {({a:(round(float(b),2) if not isinstance(b,str) else b) for a,b in i.items()})}"
if __name__=='__main__':
    from multiprocessing import Pool
    J=sys.argv[1:] or sorted(f[:-4] for f in os.listdir(EL) if f.endswith('.mp3'))
    with Pool(2) as p:
        for r in p.imap(jeden,J):print(r,flush=True)
