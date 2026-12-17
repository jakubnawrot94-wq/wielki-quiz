# duże dane: 1200 partii, prawie wszystkie pytania zadane, 50 zapisów; telefon spowolniony 6x
from sy1 import *
import time
T0=int(time.time()*1000);random.seed(4)
def r(i):
    w=random.choice(['Kuba','Mikołaj']);x=rek(format(T0-i*3600000,'x')[-9:]+'%04x'%random.randrange(65536),T0-i*3600000,w)
    for q in x['pl']:q['a']=[random.randint(0,9) for _ in range(6)];q['k']=[random.randint(0,a) for a in q['a']];q['A']=sum(q['a']);q['K']=sum(q['k'])
    return x
with sync_playwright() as p:
    b=tl.chrom(p);rel('czysc');k=tl.komputer(b,18832,E=E,nm='kom');t=tl.telefon(b,18832,E=E,nm='tel')
    D={'wrduel':[r(i) for i in range(1200)],'wrduelimp':'1','wrcareer':{'pl':{f'gracz{i}':gracz(f'Gracz{i}',[50]*6,[30]*6,f=20,w=4) for i in range(20)},'h':[]},'wrsaves':[dict(id='s%d'%i,name='Zapis numer %d'%i,t=T0-i*99999,cur=0,v='3.21.0',p=[dict(n=n,c='#2f7fd8',w=random.randrange(63),pos=random.randrange(60),st=dict(a=[random.randint(0,9) for _ in range(6)],c=[1]*6,s=1,b=4,tm=random.randrange(10**6)),gid=format(random.getrandbits(50),'x'),t0=T0-i*99999,pt=random.randrange(10**7)) for n in('Kuba','Mikołaj','Ala','Ola')]) for i in range(50)]}
    for c in range(6):D['wrh%d'%c]=random.sample(range(2200),1900)
    przyg(k,D);przyg(t)
    kod=k.evaluate("SY.nowyKod()");t0=time.time();k.evaluate("k=>SY.ustaw(k,1)",kod);print('komputer, pierwsze wysłanie: %.1f s'%(time.time()-t0))
    s=rel('')['19201'];print('dokumentów',s['n'],'łącznie KB',s['na']//1024,'największy KB',s['naj']//1024);ok('mieści się w limicie serwerów',s['naj']<60000,s['naj'])
    cd=t.context.new_cdp_session(t);cd.send('Emulation.setCPUThrottlingRate',{'rate':6})
    t.evaluate("()=>{window.__lt=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push(Math.round(e.duration)))).observe({type:'longtask'})}")
    t0=time.time();t.evaluate("k=>SY.ustaw(k,0)",kod);print('telefon 6x wolniejszy, pierwsze pobranie: %.1f s, długie zadania ms:'%(time.time()-t0),t.evaluate("__lt.splice(0)"))
    ok('wszystko dotarło',t.evaluate(KAR)==k.evaluate(KAR) and t.evaluate("WD.partie().length")==1200 and t.evaluate("getSaves().length")==50,(t.evaluate("WD.partie().length"),t.evaluate("getSaves().length")))
    ok('pytania',t.evaluate("HIST.map(h=>h.length).join()")==k.evaluate("HIST.map(h=>h.length).join()"))
    t.wait_for_timeout(500);t.evaluate("__lt.splice(0)");t0=time.time();t.evaluate(SYN);print('kolejna synchronizacja: %.2f s'%(time.time()-t0),t.evaluate("__lt.splice(0)"))
    t.evaluate("stat({n:'Kuba',st:null},1,true)");t0=time.time();t.evaluate(SYN);print('po odpowiedzi: %.2f s'%(time.time()-t0),t.evaluate("__lt.splice(0)"))
    print('czas liczenia widoku ms',t.evaluate("()=>{wqVer++;const a=performance.now();WD.kariera();return Math.round(performance.now()-a)}"),'imiona na ekranie startowym ms',t.evaluate("()=>{const a=performance.now();kpLoad();return Math.round(performance.now()-a)}"))
    print('pamięć przeglądarki KB',t.evaluate("Object.keys(localStorage).reduce((s,k)=>s+localStorage[k].length,0)>>10"));print('tekst do Claude KB',k.evaluate("SY.wydaj().then(x=>x.length>>10)"))
    print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
