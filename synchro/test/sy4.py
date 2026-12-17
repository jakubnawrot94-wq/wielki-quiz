# prawdziwa gra online: telefon Kuby (połączony kodem z komputerem Kuby) przeciw Mikołajowi (osobny komputer, bez kodu)
from sy1 import *
import time
with sync_playwright() as p:
    b=tl.chrom(p);rel('czysc');[tl.tryb(x,'ok') for x in(19001,19002,19003)]
    t=tl.telefon(b,19001,E=E,nm='tel');k=tl.telefon(b,19003,w=1366,h=700,E=E,nm='kom');m=tl.telefon(b,19002,w=1366,h=700,E=E,nm='miko')
    for x in(t,k,m):przyg(x)
    kod=k.evaluate("SY.nowyKod()");k.evaluate("k=>SY.ustaw(k,1)",kod);t.evaluate("k=>SY.ustaw(k,0)",kod)
    for nr in(1,2):
        if nr==2:
            for x in(t,m):x.reload();x.wait_for_timeout(1500)
        tl.pokoj(t,m);tl.start(t,t,m);t0=time.time()
        while time.time()-t0<14:
            for x in(t,m):tl.krok(x)
            t.wait_for_timeout(250)
        # wygrywa gracz, którego jest tura
        t1=time.time();zr=0
        while time.time()-t1<90 and not t.evaluate("!!G.rec"):
            for x in(t,m):
                if not zr and x.evaluate("()=>{if(G.cur===ONL.me&&/Rzuć kostką/.test(document.getElementById('act').textContent)&&!document.getElementById('qov')){G.p[G.cur].w=63;ask(2,'final');return 1}return 0}"):zr=1
                tl.krok(x,1)
            t.wait_for_timeout(300)
        win=t.evaluate("G.p.find(p=>p.w==63)?.n");t.wait_for_timeout(4500);print('gra',nr,'wygrał',win,'stan telefonu',t.evaluate("SY.stan()"))
        ok('telefon wysłał sam po grze',rel('')['19201']['n']>=3,rel('')['19201'])
        # komputer w menu: otwarcie statystyk samo pobiera i odświeża okno
        k.evaluate("()=>{const s=JSON.parse(localStorage.getItem('wrsys'));s.t-=60000;localStorage.setItem('wrsys',JSON.stringify(s))}");k.reload();k.wait_for_timeout(3500);k.evaluate("duelStats()");k.wait_for_timeout(500)
        ok('komputer pokazuje grę z telefonu',k.evaluate("WD.partie().length")==nr,k.evaluate("WD.partie()"));print(k.inner_text('#pod .dub').replace('\n',' '),'|',k.inner_text('#pod .mut').replace('\n',' '));k.screenshot(path='/tmp/d_kom%d.png'%nr)
        a,c=t.evaluate(KAR),k.evaluate(KAR);ok('liczniki zgodne',a==c and a['pl']['kuba']['f']==nr,(a,c));mi=m.evaluate(KAR);ok('Mikołaj ma tę samą grę u siebie',mi['p']==nr and mi['pl']['kuba']['f']==nr,mi)
        print({q:c['pl'][q] for q in c['pl']})
    print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
