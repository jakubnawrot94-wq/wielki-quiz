import sys,json,urllib.request,random
sys.path.insert(0,'/home/claude/shots');import tl
from playwright.sync_api import sync_playwright
E=[];Z=[]
def ok(n,w,i=''):
    print(('OK   ' if w else 'ŹLE  ')+n,i if not w else '');Z.append(bool(w))
def rel(s):return json.loads(urllib.request.urlopen('http://127.0.0.1:19200/'+s).read())
SERW='["ws://127.0.0.1:19201","ws://127.0.0.1:19202","ws://127.0.0.1:19203"]'
INI="if(!localStorage.getItem('wrsyn'))localStorage.setItem('wrsyn','%s')"%SERW
def przyg(pg,pre=None):
    # skrypt startowy z tl.py dotyka pamięci przy otwarciu file:// i Chromium gubi wtedy zapisy sprzed przeładowania (także na pustej stronie) – sprawdź i powtórz
    d=dict(pre or {},wrsyn=SERW)
    for _ in range(12):
        pg.evaluate("o=>{for(const k in o)localStorage.setItem(k,typeof o[k]=='string'?o[k]:JSON.stringify(o[k]))}",d);pg.wait_for_timeout(200);pg.reload();pg.wait_for_timeout(700)
        if pg.evaluate("k=>k.every(x=>localStorage.getItem(x)!==null)",list(d)):return
    raise SystemExit('test: nie udało się przygotować danych')
def gracz(n,a,c,**k):return dict(dict(n=n,a=a,c=c,tm=1000*sum(a),q=sum(a),b=5,cur=1,g=0,f=0,w=0,last=1,pt=60000),**k)
def rek(gid,t,win,o=1,unf=0,nn=('Kuba','Mikołaj')):
    return dict(t=t,gid=gid,o=o,q=0,unf=unf,win='' if unf else win,pl=[dict(n=n,c='#2f7fd8' if i==0 else '#2fa86a',w=6 if n==win else 3,a=[2,2,2,2,2,2],k=[1,1,1,1,1,1],A=12,K=6) for i,n in enumerate(nn)])
SYN="async o=>{const r=await SY.teraz(o);return [r,SY.stan().blad]}"
KAR="()=>{const k=WD.kariera();return {pl:Object.fromEntries(Object.entries(k.pl).map(([a,b])=>[a,{g:b.g,f:b.f,w:b.w,a:b.a.reduce((x,y)=>x+y,0),c:b.c.reduce((x,y)=>x+y,0),pt:b.pt}])),h:k.h.length,p:WD.partie().length}}"
