# „Stary Las nocą” (3.44.0): czy drzewa naprawdę się ruszają, a gdy ruch jest niemożliwy, widać nieruchomy obraz z drzewami.
# Wymaga serwera plików gry z CORS na 127.0.0.1:8099 (jak efekty.py). Użycie: python3 synchro/test/las.py
import sys,pathlib,io
from playwright.sync_api import sync_playwright
import numpy as np;from PIL import Image
F=str(pathlib.Path(__file__).resolve().parents[2]/'game/index.html');Z=[]
def ok(n,w,x=''):Z.append(bool(w));print('OK  ' if w else 'ŹLE ',n,'' if w else x)
STAN="()=>{const c=document.querySelectorAll('#tlo canvas'),i=document.querySelector('#tlo i.on');return{ile:c.length,on:[...c].map(x=>x.classList.contains('on')),bg:i?i.style.backgroundImage.length:0,lx:window.LASY?LASY.D.filter(t=>t.typ==0).map(t=>[t.n,t.x,...t.K.map(k=>k.a)]):null}}"
def foto(pg):pg.evaluate("()=>{let s=document.getElementById('tst');if(!s){s=document.createElement('style');s.id='tst';s.textContent='.wrap{visibility:hidden!important}';document.head.append(s)}}");a=np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('L')).astype(float);pg.evaluate("()=>document.getElementById('tst').remove()");return a
def strona(b,E,w=1600,h=900,ini='',mob=False,**k):
    c=b.new_context(viewport=dict(width=w,height=h),**(dict(has_touch=True,is_mobile=True,device_scale_factor=2) if mob else {}),**k);pg=c.new_page();pg.on('pageerror',lambda e:E.append(str(e)[:300]))
    pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','http://127','data:','blob:')) else r.abort());pg.add_init_script("window.LASTEST=1;window.PLBAZA='http://127.0.0.1:8099/plansze/';"+(ini or 'window.WOLNO=9e9;'));pg.goto('file://'+F);pg.wait_for_timeout(900);pg.evaluate("setTbl('starylasnoc')");pg.wait_for_timeout(5500);return c,pg
def pnie(a):   # jasny pień dębu na lewym brzegu i pień wierzby po prawej: na tle bez drzew jest tu gładka mgła
    return a[250:470,0:90].std(),a[330:520,1330:1480].std()
with sync_playwright() as p:
    E=[];b=p.chromium.launch(channel='chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    c,pg=strona(b,E);s0=pg.evaluate(STAN);a0=foto(pg);pg.wait_for_timeout(6000);s1=pg.evaluate(STAN);a1=foto(pg)
    ok('dwa płótna (tło i drzewa), oba włączone',s0['on']==[True,True],s0['on']);ok('obraz się zmienia',abs(a1-a0).mean()>2,abs(a1-a0).mean());ok('drzewa na miejscu',min(pnie(a0))>12,pnie(a0))
    d={x[0]:(abs(x[1]-y[1]),max(abs(u-v) for u,v in zip(x[2:],y[2:]))) for x,y in zip(s0['lx'],s1['lx'])};ok('któreś z drzew idzie',max(v[0] for v in d.values())>8,d);ok('każde drzewo porusza konarami',min(v[1] for v in d.values())>.01,d)
    for t in('wood','starylas','starylasnoc','peron','starylasnoc'):pg.evaluate("t=>setTbl(t)",t);pg.wait_for_timeout(1800)
    pg.wait_for_timeout(2500);s=pg.evaluate(STAN);ok('zmiana stołu tam i z powrotem: nadal jedno płótno drzew',s['on']==[True,True],s['on']);pg.evaluate("setTbl('wood')");pg.wait_for_timeout(1500);s=pg.evaluate(STAN);ok('na innym stole drzew nie ma',s['on'][1] is False,s['on'])
    pg.evaluate("setTbl('starylasnoc')");pg.wait_for_timeout(2500);pg.evaluate("()=>document.querySelector('#tlo canvas.on+canvas.on').getContext('webgl').getExtension('WEBGL_lose_context').loseContext()");pg.wait_for_timeout(3500);a=foto(pg);ok('utrata karty graficznej: nieruchomy obraz z drzewami',min(pnie(a))>12,pnie(a));c.close()
    c,pg=strona(b,E,ini='window.WOLNO=1;');pg.wait_for_timeout(4000);s=pg.evaluate(STAN);a=foto(pg);ok('za wolny komputer: nieruchomy obraz z drzewami',not any(s['on']) and min(pnie(a))>12,(s['on'],pnie(a)));c.close()
    c,pg=strona(b,E,reduced_motion='reduce');s=pg.evaluate(STAN);a=foto(pg);ok('ograniczony ruch w systemie: nieruchomy obraz z drzewami',not any(s['on']) and min(pnie(a))>12,(s['on'],pnie(a)));c.close()
    c,pg=strona(b,E,390,800,mob=True);s=pg.evaluate(STAN);a=foto(pg);ok('telefon (ruch wyłączony): nieruchomy obraz',not any(s['on']) and a.std()>12,(s['on'],a.std()));pg.evaluate("localStorage.setItem('wrruch','1')");pg.wait_for_timeout(700);pg.reload();pg.wait_for_timeout(900);pg.evaluate("setTbl('starylasnoc')");pg.wait_for_timeout(6000);s=pg.evaluate(STAN);ok('telefon (ruch włączony): drzewa się ruszają',s['on']==[True,True],s['on']);c.close()
    for w,h in((1366,700),(2560,1300),(1024,768)):c,pg=strona(b,E,w,h);s=pg.evaluate(STAN);ok(f'{w}×{h}',s['on']==[True,True],s['on']);c.close()
    b.close();b=p.chromium.launch(channel='chrome',args=['--disable-gpu','--disable-3d-apis','--disable-webgl']);c,pg=strona(b,E);s=pg.evaluate(STAN);a=foto(pg);ok('bez WebGL: nieruchomy obraz z drzewami',not any(s['on']) and min(pnie(a))>12,(s['on'],pnie(a)));c.close();b.close()
ok('bez błędów strony',not E,E);print('WSZYSTKO OK' if all(Z) else 'SĄ BŁĘDY')
