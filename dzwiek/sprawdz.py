"""Kontrola bez sluchania: czy dlugie nuty melodii pasuja do akordow (szuka polutonowych zgrzytow)."""
import sys,importlib;from silnik import *
NM='C C# D Eb E F F# G Ab A Bb B'.split()
def ostatnie(u):
    return u._A
def spr(mod):
    m=importlib.import_module(mod)
    for k,f in m.M.items():
        AK=[];oa=U.ak
        def ak(s,p):
            r=oa(s,p);AK.append(r) if not AK else 0;return r
        U.ak=ak;u,_=f();U.ak=oa
        if not AK:continue
        B=u.bars*u.beats;out=[]
        def ch(t):
            for a,d,c in AK[0]:
                if a<=t%B<a+d:return c
        for i,p in enumerate(u.P+u.syn):
            if p.get('dr') or p.get('fn') is beben:continue
            e=p['ev'];mono=len({round(t,3) for t,*_ in e})>len(e)*.95
            if not mono:continue
            for t,n,d,v in e:
                if d<.9:continue
                c=ch(t+.01);b,r,q=CH(c);x=(n-r)%12;S={y%12 for y in q}
                if x in S or (n-b)%12==0:continue
                if (x-1)%12 in S and d>=1.4 or ((x-1)%12 in S and t%u.beats==0):out.append(f"takt {int(t//u.beats)+1}.{t%u.beats+1:g} {NM[n%12]}{n//12-1}/{c} ({d:g})")
        print(k,'|',' ; '.join(out[:14]) or 'ok')
for a in sys.argv[1:]:spr(a)
