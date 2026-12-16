"""Sprawdza gotowe mp3: czy w miejscu zapętlenia nie ma trzasku ani skoku głośności (dla kilku możliwych przesunięć dekodera)."""
import json,re,subprocess,numpy as np,pathlib,sys
from multiprocessing import Pool
G=pathlib.Path(__file__).resolve().parent.parent/'game';s=(G/'index.html').read_text(encoding='utf8');M=json.loads(re.search(r'const MUZ=(\{.*?\}),OTO=',s).group(1));O=json.loads(re.search(r',OTO=(\{.*?\}),JED=',s).group(1))
def t(a):
    k,(n,p,q)=a;sr=44100;x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(G/'audio'/n),'-f','f32le','-ac','2','-ar',str(sr),'-'],capture_output=True).stdout,np.float32).reshape(-1,2);w=[]
    for d in(0,.025,.05):
        i,j=int((p+d)*sr),int((q+d)*sr)
        if j+200>len(x):w.append(('za krotki',k));continue
        e=x[j-8820:j].copy();n=882;w_=(np.arange(n)[:,None]+1)/n;e[-n:]=e[-n:]*(1-w_)+x[i-n:i]*w_;y=np.concatenate([e,x[i:i+8820]]);df=np.abs(np.diff(y,axis=0)).max(1);loc=np.sort(np.concatenate([df[8820-2000:8820-20],df[8820+20:8820+2000]]))[-40];se=df[8818:8822].max();r=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-6);w.append((round(float(se/max(loc,1e-5)),2),round(r(y[8820:8820+4410])-r(y[8820-4410:8820]),1)))
    return k,w
if __name__=='__main__':
    with Pool(2) as P:
        Z=P.map(t,[*M.items(),*[('o:'+k,v) for k,v in O.items()]])
    zl=[z for z in Z if any(isinstance(a[0],str) or a[0]>1.6 or abs(a[1])>99 for a in z[1])];print(len(Z),'pętli; do sprawdzenia:',zl or 'żadna')
