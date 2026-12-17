# rewanż online: dwa rewanże z rzędu, wyjścia z pokoju, przerwa w połączeniu, trzech graczy
from sy1 import *
import time
co=sys.argv[1] if len(sys.argv)>1 else 'wszystko'
def final(L,ms=70):
    t1=time.time();zr=0
    while time.time()-t1<ms and not all(x.evaluate("!!(G&&G.rec)&&!!document.getElementById('pod')") for x in L):
        for x in L:
            if x.evaluate("!!G.rec"):continue
            if not zr and x.evaluate("()=>{if(G.cur===ONL.me&&/Rzuć kostką/.test(document.getElementById('act').textContent)&&!document.getElementById('qov')){G.p[G.cur].w=63;ask(2,'final');return 1}return 0}"):zr=1
            tl.krok(x,1)
        L[0].wait_for_timeout(200)
    return all(x.evaluate("!!G.rec") for x in L)
def graj(L,s):
    t0=time.time()
    while time.time()-t0<s:
        for x in L:tl.krok(x,.6)
        L[0].wait_for_timeout(150)
RWZ="()=>[...document.querySelectorAll('#pod .rwz')].map(e=>e.innerText.trim()).join('|')"
GID="()=>G&&G.p&&G.p[0].gid"
def nowa(L,g,ms=9000):
    t0=time.time()
    while time.time()-t0<ms/1000:
        a=[x.evaluate(GID) for x in L]
        if len(set(a))==1 and a[0]!=g:return True
        L[0].wait_for_timeout(100)
    return False
with sync_playwright() as p:
    b=tl.chrom(p);[tl.tryb(x,'ok') for x in(19001,19002,19003)]
    def para():
        t=tl.telefon(b,19001,E=E,nm='tel');m=tl.komputer(b,19002,E=E,nm='miko');tl.pokoj(t,m);tl.start(t,t,m);return t,m
    if co in('wszystko','dwa'):
        t,m=para();t.evaluate("G.p[0].tm=45");graj([t,m],8);ok('koniec partii 1',final([t,m]));t.wait_for_timeout(500);g1=t.evaluate(GID);print('okno:',t.evaluate(RWZ),'//',m.evaluate(RWZ));t.screenshot(path='/tmp/r_tel1.png');m.screenshot(path='/tmp/r_kom1.png')
        m.click('#pod .rwz button');m.wait_for_timeout(700);print('po kliknięciu Mikołaja:',t.evaluate(RWZ),'//',m.evaluate(RWZ));ok('telefon widzi zaproszenie','chce rewanżu' in t.evaluate(RWZ));ok('Mikołaj czeka','Czekam na zgodę' in m.evaluate(RWZ));t.screenshot(path='/tmp/r_tel2.png');m.screenshot(path='/tmp/r_kom2.png')
        t.click('#pod .rwz button');ok('rewanż ruszył na obu',nowa([t,m],g1));t.wait_for_timeout(700);ok('okna zamknięte',not t.evaluate("!!document.getElementById('pod')") and not m.evaluate("!!document.getElementById('pod')"));ok('czysta plansza',t.evaluate("G.p.every(p=>p.w===0&&!p.st&&p.pos===0)") and m.evaluate("G.p.every(p=>p.w===0)"));ok('ten sam czas na odpowiedź',m.evaluate("G.p[0].tm")==t.evaluate("G.p[0].tm"));t.screenshot(path='/tmp/r_tel3.png');m.screenshot(path='/tmp/r_kom3.png')
        graj([t,m],10);ok('gra się toczy zgodnie',tl.zgodne(t,m),(t.evaluate(tl.STAN),m.evaluate(tl.STAN)));ok('są odpowiedzi w rewanżu',t.evaluate("G.p.some(p=>p.st)"));ok('koniec partii 2',final([t,m]));t.wait_for_timeout(400);g2=t.evaluate(GID)
        t.click('#pod .rwz button');t.wait_for_timeout(500);t.click('#pod .rwz button');t.wait_for_timeout(500);ok('anulowanie zgody','Rewanż' in t.evaluate(RWZ) and 'Rewanż' in m.evaluate(RWZ) and 'chce' not in m.evaluate(RWZ),(t.evaluate(RWZ),m.evaluate(RWZ)))
        m.click('#pcl');m.wait_for_timeout(200);t.click('#pod .rwz button');m.wait_for_timeout(700);ok('zaproszenie też w panelu tury po zamknięciu okna','chce rewanżu' in m.evaluate("document.querySelector('#act .rwz').innerText"),m.evaluate("document.getElementById('act').innerText"));m.screenshot(path='/tmp/r_kom4.png');m.click('#act .rwz button');ok('trzecia partia',nowa([t,m],g2))
        graj([t,m],6);ok('koniec partii 3',final([t,m]));t.wait_for_timeout(500)
        for x,n in((t,'telefon'),(m,'Mikołaj')):
            d=x.evaluate("()=>({p:WD.partie().length,f:WD.kariera().pl.kuba.f,f2:WD.kariera().pl['mikołaj'].f,ost:WQO.lista().filter(e=>e.f).length})");ok(n+': trzy partie policzone raz',d=={'p':3,'f':3,'f2':3,'ost':3},d)
        W=t.evaluate("WQO.lista().filter(e=>e.f).map(e=>e.q.match(/.{5}/g))");al=sum(W,[]);ok('pytania nie powtórzyły się między rewanżami',len(al)==len(set(al)),len(al));print(t.inner_text('#pod .szw'));t.screenshot(path='/tmp/r_tel5.png');m.screenshot(path='/tmp/r_kom5.png')
        # gość wychodzi
        m.click('#pmm');t.wait_for_timeout(1500);ok('gość wyszedł: organizator widzi','wyszedł z pokoju' in t.evaluate(RWZ),t.evaluate(RWZ));ok('Mikołaj jest w menu',m.evaluate("!document.body.classList.contains('ingame')"));t.context.close();m.context.close()
    if co in('wszystko','wyj'):
        t,m=para();graj([t,m],4);final([t,m]);t.wait_for_timeout(300);m.click('#pod .rwz button');t.wait_for_timeout(400);t.click('#pmm');m.wait_for_timeout(1800);ok('organizator wyszedł: gość widzi','zamknięty' in m.evaluate(RWZ),m.evaluate(RWZ));ok('bez banera o przerwanej grze',not m.evaluate("!!document.getElementById('netst')"));t.context.close();m.context.close()
    if co in('wszystko','siec'):
        t,m=para();graj([t,m],4);final([t,m]);t.wait_for_timeout(300);g=t.evaluate(GID);tl.tryb(19002,'freeze-zgub');m.wait_for_timeout(500);m.click('#pod .rwz button');m.wait_for_timeout(3000);t.click('#pod .rwz button');t.wait_for_timeout(3000);print('w przerwie:',repr(t.evaluate(RWZ)),'//',repr(m.evaluate(RWZ)));ok('w przerwie nic nie rusza',t.evaluate(GID)==g==m.evaluate(GID) and 'Czekam' in t.evaluate(RWZ));tl.tryb(19002,'drop');m.wait_for_timeout(300);tl.tryb(19002,'ok');ok('przerwa w internecie: rewanż rusza po powrocie',nowa([t,m],g,40000),(t.evaluate(RWZ),m.evaluate(RWZ)));graj([t,m],6);ok('zgodne po przerwie',tl.zgodne(t,m));t.context.close();m.context.close()
    if co in('wszystko','trzech'):
        t=tl.telefon(b,19001,E=E,nm='tel');m=tl.komputer(b,19002,E=E,nm='miko');a=tl.komputer(b,19003,E=E,nm='ala');k=tl.pokoj(t,m);tl.dolacz(a,k,'Ala',3);t.wait_for_timeout(800);tl.start(t,t,m,a);graj([t,m,a],5);ok('trzech: koniec',final([t,m,a],90));t.wait_for_timeout(400);g=t.evaluate(GID)
        m.click('#pod .rwz button');t.wait_for_timeout(500);t.click('#pod .rwz button');t.wait_for_timeout(500);print('trzech:',t.evaluate(RWZ),'//',a.evaluate(RWZ));ok('czekamy na Alę','Ala' in t.evaluate(RWZ) and 'Zacznij bez czekania' in t.evaluate(RWZ) and 'Zacznij' not in m.evaluate(RWZ));t.click('#pod .rwz button:has-text("Zacznij")');ok('ruszyło bez Ali',nowa([t,m],g) and t.evaluate("G.p.length")==2,t.evaluate("G.p.length"));a.wait_for_timeout(600);ok('Ala wie','bez Ciebie' in a.evaluate(RWZ),a.evaluate(RWZ));graj([t,m],6);ok('zgodne we dwóch',tl.zgodne(t,m));ok('Ala nadal w swojej partii',a.evaluate(GID)==g)
    print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
