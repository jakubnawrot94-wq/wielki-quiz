#!/usr/bin/env python3
"""Pakuje dźwięk do gry: WAV -> game/audio/*.mp3 (nazwa ze skrótem treści) i wstawia moduł z dzwiek/modul.html do game/index.html.
Użycie: python3 dzwiek/pakuj.py <muzyka> <otoczenie> <gra>   (katalogi z plikami .wav)"""
import sys,os,json,hashlib,subprocess,tempfile,base64,pathlib,re
from multiprocessing import Pool
import numpy as np,soundfile as sf
R=pathlib.Path(__file__).resolve().parent;G=R.parent/'game';A=G/'audio';SR=48000;Z=.12
PETLE='ogien zegar kasyno neon statek stacja plaza arcade fajerwerki ptaki bryza laka liscie zima swierszcze puszcza lorien deszcz_morze skaly mars cyber deszcz_miasto strumien karnawal studio maszyny jarmark las_dzien wodospad karczma jaskinia lawa choragwie port kuznia bagno ulewa wagon'.split()
JED='grzmot grzmot1 grzmot2 grzmot3 grzmot4 daleki1 daleki2 gwizd lyzeczka przejazd mewa sowa wilk kruk kon dzwon sanie szept wies strona1 strona2 karty zetony komputer przelot skrzyp'.split()
GRA='kostka krok_drewno krok_kamien krok_miekko krok_snieg krok_metal dobrze zle trojkat teleport wygrana tyk'.split()
K="wood felt biblioteka kosmos kosmos2 czarnadziura nocne mars stacja wiosna lato jesien szaruga zima gory swieta jarmark mikolajki sylwester walentynki karnawal marzanna wielkanoc kupala zaduszki plaza las zorza burza pustynia night retro synthwave arcade cyberpunk teleturniej szachy steampunk shire rivendell bree lorien moria mordor rohan helmowy isengard emynmuil bagna gondor ithilien puszcza przystanie grabow halloween niepodleglosc fantasy pociag korytarz jezioro meteory starylas starylasnoc peron wydmy tundra".split()
def mp3(x,br,sr=44100,mono=False):
    with tempfile.TemporaryDirectory() as d:
        sf.write(d+'/a.wav',x,SR,subtype='PCM_16');subprocess.run(['ffmpeg','-y','-loglevel','error','-i',d+'/a.wav','-ar',str(sr)]+(['-ac','1'] if mono else [])+['-c:a','libmp3lame','-abr','1','-b:a',f'{br}k','-compression_level','0','-map_metadata','-1',d+'/a.mp3'],check=True);return open(d+'/a.mp3','rb').read()
def jeden(t):
    typ,k,p=t;x,_=sf.read(p,dtype='float32',always_2d=True);z=int(Z*SR)
    if typ=='m':
        j=p[:-4]+'.json';od=json.load(open(j))['petla_od'] if os.path.exists(j) else 0
        if od:a=int(round(od*SR));y=np.concatenate([x,x[a:a+2*z]]);b=mp3(y,88);q=[round(od+Z,4),round(len(x)/SR+Z,4)]
        else:y=np.concatenate([x[-z:],x,x[:z]]);b=mp3(y,88);q=[.06,round(.06+len(x)/SR,4)]
    elif typ=='o':y=np.concatenate([x[-z:],x,x[:z]]);b=mp3(y,64);q=[.06,round(.06+len(x)/SR,4)]
    elif typ=='j':b=mp3(x,56);q=[]
    else:b=mp3(x,64);return typ,k,b,[]
    n=f'{typ}-{k}.{hashlib.sha256(b).hexdigest()[:8]}.mp3';(A/n).write_bytes(b);return typ,k,n,q
def main():
    M,O,S=sys.argv[1:4];A.mkdir(exist_ok=True);[f.unlink() for f in A.glob('*.mp3')];brak=[k for k in K if not os.path.exists(f'{M}/{k}.wav')];print('BRAK MUZYKI:',brak) if brak else 0
    T=[('m',k,f'{M}/{k}.wav') for k in K if k not in brak]+[('o',k,f'{O}/{k}.wav') for k in PETLE]+[('j',k,f'{O}/{k}.wav') for k in JED]+[('g',k,f'{S}/{k}.wav') for k in GRA];D=dict(m={},o={},j={},g={})
    with Pool(2) as p:
        for typ,k,n,q in p.imap(jeden,T):D[typ][k]=[n]+q if q else n
    D['g']={k:base64.b64encode(v).decode() for k,v in D['g'].items()};m=(R/'modul.html').read_text(encoding='utf8');J=lambda x:json.dumps(x,separators=(',',':'))
    for a,v in dict(muz=J(D['m']),oto=J(D['o']),jed=J(D['j']),gra=J(D['g'])).items():m=m.replace(f'@@{a}@@',v)
    assert '@@' not in m
    uz=set(re.findall(r'"([a-z_0-9]+)"',re.search(r'const SCENY=\{.*?\n \};',m,re.S).group(0)));zle=uz-set(PETLE)-set(JED)-set(K);assert not zle,zle;print('nieużywane:',set(PETLE+JED)-uz)
    f=G/'index.html';s=f.read_text(encoding='utf8');a,b='<!-- DŹWIĘK: początek','<!-- DŹWIĘK: koniec -->\n'
    if a in s:i=s.index(a);s=s[:i]+s[s.index(b)+len(b):]
    j=s.index('<!-- GRAFIKA 3D: początek');s=s[:j]+m+s[j:]
    x='function start(){if(!armed||document.hidden||level()<=0){stop();return}';y='function start(){if(window.DZW){const r=DZW.start(armed);if(r){if(bus)stop();return}}if(!armed||window.wqUkryta()||level()<=0){stop();return}'
    if x in s:s=s.replace(x,y)
    assert y in s;f.write_text(s,encoding='utf8');w=sum(p.stat().st_size for p in A.glob('*.mp3'));print(len(list(A.glob('*.mp3'))),'plików,',round(w/1e6,1),'MB, index',round(f.stat().st_size/1e6,2),'MB')
if __name__=='__main__':main()
