# Gra online (telefon ↔ komputer, w obie strony): ten, kto patrzy, ma widzieć te same reakcje co grający –
# lot trójkąta, konfetti, powiększony pionek i fanfarę, świętowanie po „Dalej”, teleport, konfetti przy dobrej odpowiedzi.
# Przed testem: net/broker.py, net/proxy.py i peerjs na porcie 9000 (jak w on2.py); pomocnik tl z /home/claude/shots.
import sys,os;sys.path[:0]=['/home/claude/shots'];import tl
from playwright.sync_api import sync_playwright
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'efekty.py')).read();POM=src[src.index('POM="""')+7:src.index(';0"""')+2]
Z=[]
def ok(t,w,*x):Z.append(bool(w));print('OK  ' if w else 'ŹLE ',t,*([] if w else x),flush=True)
with sync_playwright() as p:
    b=tl.chrom(p);E=[];t=tl.telefon(b,19001,E=E,nm='tel');m=tl.komputer(b,19002,E=E,nm='kom');tl.pokoj(t,m);tl.start(t,t,m);t.wait_for_timeout(1500)
    for x in(t,m):x.evaluate(POM);x.evaluate("()=>{window.B0=document.querySelector('#pw0 .pb').getBoundingClientRect().width}")
    for gra,pat,i in((t,m,0),(m,t,1)):
        n='telefon' if gra is t else 'komputer'
        for x in(t,m):x.evaluate("i=>{closeQ();G.cur=i;G.p[i].w=0;G.p[i].pos=31+12;board();pls()}",i)
        gra.wait_for_timeout(600);gra.evaluate("()=>{ask(2,'h')}");gra.wait_for_timeout(900)
        for x in(t,m):x.evaluate("()=>{LG.length=0;window._m=mierz(2400)}")
        gra.evaluate("klik(true)");gra.wait_for_timeout(1200);a=gra.evaluate("_m");c=pat.evaluate("_m")
        for kto,r in(('grający',a),('patrzący',c)):ok(f'{n} zdobywa trójkąt – {kto}: lot, konfetti, pionek, dźwięk',r['fw'] and r['fx']>=15 and r['sk']>=1.6 and r['sfx']=='wedge',r)
        ok('patrzący ma policzony trójkąt',pat.evaluate("i=>G.p[i].w",i));tx=pat.evaluate("(document.querySelector('#qov')||{}).innerText||''");ok('patrzący: napis z imieniem, nie „Zdobywasz”','Zdobywasz' not in tx and 'zdobywa trójkącik' in tx,tx[-120:])
        for x in(t,m):x.evaluate("()=>{window._m=mierz(2900)}")
        gra.evaluate("document.getElementById('nx').click()");a=gra.evaluate("_m");c=pat.evaluate("_m")
        for kto,r in(('grający',a),('patrzący',c)):ok(f'{n}, po „Dalej” – {kto}: świętowanie',r['fx']>=25 and r['sk']>=1.6 and 'wedge' in r['sfx'],r)
        gra.wait_for_timeout(700);n0=gra.evaluate("N.findIndex(x=>x.t=='t')")
        for x in(t,m):x.evaluate("([i,n])=>{closeQ();G.cur=i;G.p[i].pos=n;board();LG.length=0;window._m=mierz(2300)}",[i,n0])
        gra.evaluate("n=>teleport(n)",n0);a=gra.evaluate("_m");c=pat.evaluate("_m")
        for kto,r in(('grający',a),('patrzący',c)):ok(f'{n}, teleport – {kto}',r['tpo'] and r['tpi'] and r['sfx']=='tp',r)
        gra.wait_for_timeout(900)
        for x in(t,m):x.evaluate("closeQ()")
        gra.evaluate("()=>{ask(3,'')}");gra.wait_for_timeout(800)
        for x in(t,m):x.evaluate("()=>{LG.length=0;window._m=mierz(900)}")
        gra.evaluate("klik(true)");a=gra.evaluate("_m");c=pat.evaluate("_m")
        for kto,r in(('grający',a),('patrzący',c)):ok(f'{n}, zwykła dobra odpowiedź – {kto}',r['fx']>=8 and r['sfx']=='ok',r)
        ow=pat.evaluate("()=>{const o=document.querySelector('#qov .qc'),r=o.getBoundingClientRect();return [...o.querySelectorAll('.o')].every(x=>{const q=x.getBoundingClientRect();return q.left>=r.left-1&&q.right<=r.right+1})}");ok('patrzący: odpowiedzi mieszczą się w oknie',ow)
        gra.evaluate("document.getElementById('nx').click()");gra.wait_for_timeout(900)
    b.close()
ok('bez błędów strony',not E,E)
print('WSZYSTKO OK' if all(Z) else 'SĄ BŁĘDY')
