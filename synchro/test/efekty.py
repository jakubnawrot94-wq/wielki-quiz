# Reakcje gry na każdym motywie: lot trójkąta, konfetti, powiększony pionek, fanfara po „Dalej”,
# dobra i zła odpowiedź, baner tury, ślad ruchu, teleport, kostka, finał, wygrana – w trybie normalnym i szybkim.
# Do tego telefon w trybie lekkim (1 gracz i tryb szybki).
# Użycie: python3 synchro/test/efekty.py [adres gry] [motywy po przecinku]
import sys,os
from playwright.sync_api import sync_playwright
ADR=sys.argv[1] if len(sys.argv)>1 else 'file://'+os.path.abspath(os.path.join(os.path.dirname(__file__),'../../game/index.html'))
# pomocnicze funkcje wstrzykiwane do strony (używa ich też efekty_online.py)
POM="""window.LG=[];{const o=sfx;sfx=function(k){LG.push(k);return o.apply(this,arguments)}}
window.mierz=(ms)=>new Promise(R=>{const t0=performance.now(),W={fx:0,kan:0,fw:0,pu:0,sk:0,trl:0,tpo:0,tpi:0,finfx:0,pod:0,hub:0,baner:0,kl:0};const b0=window.B0||1;(function f(){W.kl++;W.fx=Math.max(W.fx,FX.p.length);if(FX.c&&FX.c.style.display!='none'&&FX.p.length)W.kan=1;const q=s=>document.querySelector(s);if(q('.fw'))W.fw=1;const e=q('#pw'+(G?G.cur:0)+' .pb')||q('#pw0 .pb');if(e){W.sk=Math.max(W.sk,e.getBoundingClientRect().width/b0);if(e.classList.contains('tpo'))W.tpo=1;if(e.classList.contains('tpi'))W.tpi=1}
 W.trl=Math.max(W.trl,document.querySelectorAll('.trl').length);if(q('.stage.finfx'))W.finfx=1;if(q('#pod'))W.pod=1;if(q('.hubw.spin1'))W.hub=1;if(q('.tb'))W.baner=1;performance.now()-t0<ms?requestAnimationFrame(f):R((W.sk=+W.sk.toFixed(2),W.sfx=LG.splice(0).join(),W))})()});
window.gra=(t,qm)=>{document.querySelectorAll('#qov,#pod,.fw,.tb,.trl').forEach(e=>e.remove());clearInterval(TMR);FX.p.length=0;setTbl(t);G.p.forEach(p=>{p.w=0;p.pos=0;delete p.uq});G.p[0].qm=qm;G.cur=0;LB=0;G.R=null;board();pls();LG.length=0;const pb=document.querySelector('#pw0 .pb');pb.classList.remove('pu','tpi','tpo');pb.style.transition='none';window.B0=pb.getBoundingClientRect().width};
window.dobrze=(c,m)=>{G.p[0].pos=m=='h'?31+c*6:1;board();ask(c,m);};
window.klik=ok=>{const o=document.querySelector('#qov'),q=o.querySelector('.qt').textContent,c=CATS.findIndex(k=>k[0]==o.querySelector('.qh span').textContent),z=Q[c].find(x=>x[0]==q),b=[...o.querySelectorAll('.o')].find(x=>(x.dataset.o==z[1])==ok);b.click()};0"""
Z=[]
def ok(t,w,*x):
    Z.append(bool(w))
    if not w:print('ŹLE',t,*x,flush=True)
def gracze(pg,n):
    pg.evaluate("n=>start(n)",n);pg.wait_for_timeout(200);pg.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()})}");pg.evaluate("n=>go(n)",n);pg.wait_for_timeout(900);pg.evaluate(POM)
def trojkat(pg,t,qm,nm):
    pg.evaluate("([t,q])=>gra(t,q)",[t,qm]);pg.wait_for_timeout(700);pg.evaluate("dobrze(2,'h')");pg.wait_for_timeout(350);pg.evaluate("()=>{window._m=mierz(1900);klik(true)}");pg.wait_for_timeout(1180)
    a=pg.evaluate("_m");w=pg.evaluate("G.p[0].w");pg.evaluate("()=>{window._m=mierz(2700);document.getElementById('nx').click()}");pg.wait_for_timeout(1230);c=pg.evaluate("_m");pg.wait_for_timeout(600)
    ok(f'{nm}: trójkąt leci, konfetti, pionek rośnie, dźwięk',a['fw'] and a['fx']>=15 and a['sk']>=1.6 and a['sfx']=='wedge' and w,a)
    ok(f'{nm}: świętowanie po „Dalej”',c['fx']>=25 and c['sk']>=1.6 and c['sfx']=='wedge',c)
M0=sys.argv[2].split(',') if len(sys.argv)>2 else None
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);E=[]
    pg=b.new_page(viewport=dict(width=1366,height=768));pg.on('pageerror',lambda e:E.append(str(e)[:200]));pg.add_init_script("localStorage.setItem('wrruch','0')");pg.goto(ADR);pg.wait_for_timeout(800);gracze(pg,2)
    M=M0 or pg.evaluate("Object.keys(TNAMES).filter(k=>k!='auto')");print('motywów:',len(M),flush=True)
    for t in M:
        for qm in(0,1):trojkat(pg,t,qm,f'{t} ({"szybki" if qm else "normalny"})')
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("dobrze(4,'')");pg.wait_for_timeout(350);pg.evaluate("()=>{window._m=mierz(700);klik(true)}");r=pg.evaluate("_m");ok(f'{t}: dobra odpowiedź',r['fx']>=8 and r['sfx']=='ok',r)
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("dobrze(4,'')");pg.wait_for_timeout(350);pg.evaluate("()=>{window._m=mierz(400);klik(false)}");r=pg.evaluate("_m");r['oz']=pg.evaluate("document.querySelectorAll('#qov .o.bad,#qov .o.good').length");ok(f'{t}: zła odpowiedź',r['oz']>=2 and r['sfx']=='bad',r)
        pg.evaluate("()=>{window._m=mierz(1200);document.getElementById('nx').click()}");r=pg.evaluate("_m");ok(f'{t}: baner zmiany tury',r['baner'],r);pg.wait_for_timeout(300)
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("()=>{window._m=mierz(1500);hopTo(0,pathTo(0,[...reach(0,5)][0],5),()=>{})}");r=pg.evaluate("_m");ok(f'{t}: ruch pionka ze śladem',r['trl']>=3 and r['sfx'].count('step')==5,r);pg.wait_for_timeout(1300)
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("()=>{const n=N.findIndex(x=>x.t=='t');G.p[0].pos=n;board();window._m=mierz(1900);teleport(n)}");r=pg.evaluate("_m");ok(f'{t}: teleport',r['tpo'] and r['tpi'] and r['sfx']=='tp',r);pg.wait_for_timeout(1200)
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("()=>{window._m=mierz(900);bdRoll(4)}");r=pg.evaluate("_m");ok(f'{t}: obrót środka przy rzucie',r['hub'],r)
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("()=>{G.p[0].w=63;board();window._m=mierz(900);finalPick()}");r=pg.evaluate("_m");ok(f'{t}: finał',r['finfx'] and r['fx']>=20,r)
        pg.evaluate("t=>gra(t,0)",t);pg.evaluate("()=>{G.p[0].w=63;window._m=mierz(2200);win()}");pg.wait_for_timeout(1900);r=pg.evaluate("_m");ok(f'{t}: wygrana',r['pod'] and r['kan'] and r['sfx']=='win',r)
        print(t,'sprawdzony',flush=True)
    pg.close()
    # telefon w trybie lekkim
    for n,qm in((1,0),(2,1)):
        pg=b.new_page(viewport=dict(width=393,height=852),device_scale_factor=2,is_mobile=True,has_touch=True);pg.on('pageerror',lambda e:E.append(str(e)[:200]));pg.add_init_script("localStorage.setItem('wrlekko','1')");pg.goto(ADR);pg.wait_for_timeout(800);gracze(pg,n)
        ok('telefon: tryb lekki',pg.evaluate("!!window.LEKKO"))
        for t in(M0 or['fantasy','night','retro','zima']):trojkat(pg,t,qm,f'telefon, graczy {n}, {t}')
        pg.close()
    b.close()
ok('bez błędów strony',not E,E)
print('WSZYSTKO OK' if all(Z) else f'SĄ BŁĘDY ({Z.count(False)})')
