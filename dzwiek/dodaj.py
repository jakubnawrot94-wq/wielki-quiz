#!/usr/bin/env python3
"""Dokłada albo podmienia pojedyncze dźwięki bez kompletu plików roboczych (pakuj.py potrzebuje wszystkich) i wstawia dzwiek/modul.html do gry.
Użycie: python3 dzwiek/dodaj.py [o:ulewa=plik.wav] [j:grzmot1=plik.wav:112] …    (o – pętla otoczenia, j – pojedynczy dźwięk, m – muzyka; po dwukropku kb/s). Bez argumentów: tylko wstawia moduł."""
import sys,json,re,hashlib,pathlib,os
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent));import pakuj as P
f=P.G/'index.html';s=f.read_text(encoding='utf8');a,b='<!-- DŹWIĘK: początek','<!-- DŹWIĘK: koniec -->\n';st=s[s.index(a):s.index(b)]
w=re.search(r'const MUZ=(\{.*?\}),OTO=(\{.*?\}),JED=(\{.*?\}),GRA=(\{.*?\});',st,re.S);D=dict(zip('mojg',map(json.loads,w.groups())))
import numpy as np,soundfile as sf
for x in sys.argv[1:]:
    kl,p=x.split('=');typ,k=kl.split(':');br=None
    if re.search(r':\d+$',p):p,br=p.rsplit(':',1)
    if br:
        o=P.mp3;P.mp3=lambda x_,b_,*c,**d:o(x_,int(br),*c,**d)
        try:_,_,n,q=P.jeden((typ,k,p))
        finally:P.mp3=o
    else:_,_,n,q=P.jeden((typ,k,p))
    st_=D[typ].get(k);D[typ][k]=[n]+q if q else n;print(k,n,q,os.path.getsize(P.A/n),'B',('zamiast '+str(st_)) if st_ else 'nowy')
m=(P.R/'modul.html').read_text(encoding='utf8')
for n,t in dict(muz='m',oto='o',jed='j',gra='g').items():m=m.replace(f'@@{n}@@',json.dumps(D[t],separators=(',',':')))
assert '@@' not in m
uz=set(re.findall(r'"([a-z_0-9]+)"',re.search(r'const SCENY=\{.*?\n \};',m,re.S).group(0)));zle=uz-set(D['o'])-set(D['j'])-set(D['m']);assert not zle,zle
s=s[:s.index(a)]+m+s[s.index(b)+len(b):];f.write_text(s,encoding='utf8')
wsz={v[0] if isinstance(v,list) else v for t in 'moj' for v in D[t].values()};print('pliki bez użycia (zostawić, póki gracze mają starsze wersje):',sorted({p.name for p in P.A.glob('*.mp3')}-wsz) or 'żadne','| brakujące:',sorted(wsz-{p.name for p in P.A.glob('*.mp3')}) or 'żadne')
