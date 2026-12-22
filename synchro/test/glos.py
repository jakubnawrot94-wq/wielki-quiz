# Rozmowa głosowa w grze online (3.32.0): dzwonienie, odbieranie, odrzucanie, dźwięk przez przekaźnik i bezpośrednio, wyciszenie, brak mikrofonu,
# wyjście z rozmowy, zamknięcie pokoju, przerwa w sieci, 6 osób naraz. Każda osoba „mówi” innym tonem, a test słucha, co naprawdę wychodzi z głośnika.
# Wymaga net/broker.py i net/proxy.py (droga bezpośrednia dodatkowo nic). Użycie: python3 synchro/test/glos.py [dwa|rtc|bez|szesc|wszystko]
import sys,time,json
from playwright.sync_api import sync_playwright
import tl
co=sys.argv[1] if len(sys.argv)>1 else 'wszystko';Z=[];E=[]
def ok(n,w,d=''):
    Z.append(bool(w));print(('OK   ' if w else 'BŁĄD ')+n+('' if w else f'   {d}'),flush=True)
MIK="""(()=>{const F=%d;window.__mowi=1;const AC=window.AudioContext;
navigator.mediaDevices.getUserMedia=async c=>{window.__gum=(window.__gum||0)+1;if(window.__brak)throw new DOMException('x',window.__brak);const a=new AC({sampleRate:48000});await a.resume();const d=a.createMediaStreamDestination(),g=a.createGain();g.gain.value=.22;g.connect(d);
 [1,2].forEach(h=>{const o=a.createOscillator();o.frequency.value=F*h;const w=a.createGain();w.gain.value=1/h;o.connect(w);w.connect(g);o.start()});window.__gl=g;setInterval(()=>{g.gain.setTargetAtTime(window.__mowi?.22:0,a.currentTime,.005)},20);return d.stream};
const con=AudioNode.prototype.connect;AudioNode.prototype.connect=function(x){if(x instanceof AudioDestinationNode&&this instanceof GainNode&&this.context.sampleRate==48000&&this.context!==window.__ac0){const c=this.context;if(!c.__an){c.__an=c.createAnalyser();c.__an.fftSize=8192;c.__an.smoothingTimeConstant=.3}con.call(this,c.__an);(window.__an=window.__an||[]).push(c.__an)}return con.apply(this,arguments)};
const pl=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){if(this.srcObject){const c=new AC({sampleRate:48000});c.resume();const s=c.createMediaStreamSource(this.srcObject),n=c.createAnalyser();n.fftSize=8192;con.call(s,n);(window.__rt=window.__rt||[]).push([this,n])}return pl.apply(this,arguments)};
/* poziom danego tonu w dB na wyjściu: przekaźnik + bezpośrednio (tylko niewyciszone elementy) */
window.__ton=f=>{let m=-200;const cz=n=>{const u=new Float32Array(n.frequencyBinCount);n.getFloatFrequencyData(u);const i=Math.round(f/(48000/8192));for(let k=i-2;k<=i+2;k++)m=Math.max(m,u[k])};(window.__an||[]).forEach(cz);(window.__rt||[]).forEach(([e,n])=>{if(!e.muted&&e.srcObject)cz(n)});return Math.round(m)}})()"""
TON={'Kuba':440,'Mikołaj':620,'Ola':820,'Ewa':1040,'Jan':1300,'Iza':1560}
def osoba(b,n,port,tel=False,rtc=False,brak=None):
    p=(tl.telefon if tel else tl.komputer)(b,port,E=E,nm=n);p.context.add_init_script(MIK%TON[n]);p.evaluate(MIK%TON[n])
    # bez rtc=True droga bezpośrednia jest zablokowana (jak u Jakuba i Mikołaja): tylko przez serwer TURN, którego nie ma
    p.evaluate("r=>localStorage.setItem('wrpeer',JSON.stringify({host:'127.0.0.1',port:9009,path:'/',secure:false,debug:0,config:r?{iceServers:[]}:{iceServers:[],iceTransportPolicy:'relay'}}))",rtc)
    if brak:p.evaluate("b=>{window.__brak=b}",brak)
    p.n=n;return p
def czekaj(x,js,ms=12000,arg=None):
    try:x.wait_for_function(js,arg=arg,timeout=ms);return True
    except Exception:return False
def slyszy(x,kogo,ms=9000,prog=-55):return czekaj(x,"([f,p])=>window.__ton(f)>p",ms,[TON[kogo],prog])
def cisza(x,kogo,ms=6000,prog=-80):return czekaj(x,"([f,p])=>window.__ton(f)<p",ms,[TON[kogo],prog])
WID="id=>{const e=document.getElementById(id);return !!e&&getComputedStyle(e).display!='none'}"
def opoz(a,c,f):  # opóźnienie „z ust do ucha”: włączenie tonu u nadawcy → pierwszy dźwięk u odbiorcy
    W=[]
    for _ in range(5):
        a.evaluate("window.__mowi=0");c.wait_for_timeout(900)
        c.evaluate("()=>{window.__t=0;const L=(window.__an||[]).concat((window.__rt||[]).filter(([e])=>!e.muted).map(x=>x[1])),b=new Float32Array(1024);const i=setInterval(()=>{for(const n of L){n.getFloatTimeDomainData(b);let m=0;for(const v of b)m=Math.max(m,Math.abs(v));if(m>.03){window.__t=Date.now();clearInterval(i);return}}},5)}")
        t=a.evaluate("()=>{window.__mowi=1;return Date.now()}");czekaj(c,"()=>window.__t",3000);W.append(c.evaluate("window.__t")-t)
    W.sort();return W
def dwa(b,rtc=False):
    k=osoba(b,'Kuba',19001,rtc=rtc);m=osoba(b,'Mikołaj',19002,tel=True,rtc=rtc);tl.pokoj(k,m);k.wait_for_timeout(600)
    ok('poczekalnia: przycisk „Zadzwoń” u obu',all(x.evaluate("()=>{const e=document.getElementById('gld');return e.offsetParent&&/Zadzwoń/.test(e.textContent)}") for x in(k,m)))
    tl.start(k,k,m);k.wait_for_timeout(600)
    ok('w grze: słuchawka obok czatu',all(x.evaluate(WID,'glb') for x in(k,m)))
    k.click('#glb');ok('dzwoni u Mikołaja',czekaj(m,"()=>GLOS.dzwoni"));m.wait_for_timeout(400)
    ok('okienko „Kuba dzwoni”','Kuba dzwoni' in m.inner_text('#gli'),m.inner_text('#gli'));k.screenshot(path=f'/tmp/glos_k_dzwoni.png');m.screenshot(path=f'/tmp/glos_m_dzwoni.png')
    m.click('#gli [data-gl="n"]');ok('odrzucone: Kuba się dowiaduje',czekaj(k,"()=>/Mikołaj nie może teraz/.test((document.getElementById('toast')||{}).textContent||'')",5000));ok('okienko zniknęło',not m.evaluate(WID,'gli'))
    k.click('#glw [data-gl="k"]');k.wait_for_timeout(500);ok('Kuba rozłączony',not k.evaluate("GLOS.trwa") and k.evaluate(WID,'glb'))
    k.click('#glb');ok('drugi raz też dzwoni',czekaj(m,"()=>GLOS.dzwoni"));m.click('#gli [data-gl="o"]')
    ok('Mikołaj słyszy Kubę',slyszy(m,'Kuba'),m.evaluate("[JSON.stringify(GLOS.stan()),__ton(440)]"));ok('Kuba słyszy Mikołaja',slyszy(k,'Mikołaj'),k.evaluate("[JSON.stringify(GLOS.stan()),__ton(620)]"))
    ok('nikt nie słyszy siebie',k.evaluate("__ton(440)")<-70 and m.evaluate("__ton(620)")<-70,(k.evaluate("__ton(440)"),m.evaluate("__ton(620)")))
    if rtc:ok('przełączenie na drogę bezpośrednią',all(czekaj(x,"()=>GLOS.stan().r[0].rtc",15000) for x in(k,m)),(k.evaluate("JSON.stringify(GLOS.stan())")))
    else:k.wait_for_timeout(3000);ok('droga bezpośrednia zablokowana, gra przekaźnik',not any(x.evaluate("GLOS.stan().r[0].rtc") for x in(k,m)))
    k.wait_for_timeout(1500);ok('po chwili nadal się słyszą',slyszy(m,'Kuba') and slyszy(k,'Mikołaj'));W=opoz(k,m,440);print('     opóźnienie z ust do ucha (ms):',W);ok('opóźnienie poniżej 0,5 s',W[2]<500,W)
    ok('widać, kto mówi',czekaj(m,"()=>document.querySelector('#glw .glo.mowi')",4000));k.screenshot(path=f'/tmp/glos_k_{"rtc" if rtc else "mq"}.png');m.screenshot(path=f'/tmp/glos_m_{"rtc" if rtc else "mq"}.png')
    m.click('#glw [data-gl="m"]');ok('wyciszony Mikołaj milknie',cisza(k,'Mikołaj'),k.evaluate("__ton(620)"));ok('Kuba widzi znaczek wyciszenia',czekaj(k,"()=>document.querySelector('#glw .glo u')",4000));m.click('#glw [data-gl="m"]');ok('po włączeniu znowu go słychać',slyszy(k,'Mikołaj'))
    if not rtc:
        k.evaluate("window.__mowi=0");m.evaluate("window.__mowi=0");k.wait_for_timeout(2500);a=k.evaluate("GLOS.stan().wys");k.wait_for_timeout(4000);d=k.evaluate("GLOS.stan().wys")-a;ok('w ciszy prawie nic nie leci',d<=16,d);k.evaluate("window.__mowi=1");m.evaluate("window.__mowi=1")
    for _ in range(14):[tl.krok(x) for x in(k,m)];k.wait_for_timeout(450)
    ok('gra toczy się dalej zgodnie',tl.zgodne(k,m));ok('i nadal się słyszą',slyszy(m,'Kuba') and slyszy(k,'Mikołaj'))
    if not rtc:
        tl.tryb(19002,'drop');m.wait_for_timeout(2500);tl.tryb(19002,'ok');ok('po przerwie w sieci rozmowa wraca',cisza(k,'Mikołaj',500) is not None and slyszy(k,'Mikołaj',25000) and slyszy(m,'Kuba',25000),(k.evaluate("JSON.stringify(GLOS.stan())"),m.evaluate("JSON.stringify(GLOS.stan())")))
        m.click('#chb');m.wait_for_timeout(400);ok('czat: lista rozmówców i głośność',m.evaluate("!!document.querySelector('#glp.on .osoby .glo')&&document.querySelector('#glp input').offsetWidth>40"),m.inner_text('#glp'));m.screenshot(path='/tmp/glos_m_czat.png');m.evaluate("()=>{const r=document.querySelector('#glp input');r.value=0;r.oninput({target:r})}");ok('głośność 0 = cisza',cisza(m,'Kuba'),m.evaluate("__ton(440)"));m.evaluate("()=>{const r=document.querySelector('#glp input');r.value=100;r.oninput({target:r})}");m.click('#chx')
    m.click('#glw [data-gl="k"]');ok('Mikołaj wychodzi, Kuba zostaje sam',czekaj(k,"()=>GLOS.trwa&&!GLOS.stan().r.length",5000));ok('mikrofon Mikołaja wyłączony',not m.evaluate("GLOS.trwa"))
    ok('Mikołaj widzi, że rozmowa trwa',czekaj(m,"()=>document.getElementById('glb').classList.contains('trwa')&&/Dołącz/.test(document.getElementById('glb').title)",4000));m.click('#glb');ok('i może wrócić',slyszy(k,'Mikołaj') and slyszy(m,'Kuba'))
    k.evaluate("wyjdz()");ok('organizator zamyka pokój: rozmowa się kończy',czekaj(m,"()=>!GLOS.trwa&&!wqRozmowa",9000));m.context.close();k.context.close()
def bez(b):
    k=osoba(b,'Kuba',19001);m=osoba(b,'Mikołaj',19002,tel=True,brak='NotAllowedError');tl.pokoj(k,m);k.wait_for_timeout(500);k.click('#gld');czekaj(m,"()=>GLOS.dzwoni");m.click('#gli [data-gl="o"]')
    ok('bez zgody na mikrofon: słucha',slyszy(m,'Kuba'));ok('Kuba widzi, że Mikołaj tylko słucha',czekaj(k,"()=>/tylko słucha/.test(document.getElementById('glp').innerText)",5000),k.inner_text('#glp'));m.screenshot(path='/tmp/glos_m_bezmik.png');k.screenshot(path='/tmp/glos_k_poczek.png')
    tl.start(k,k,m);ok('rozmowa przechodzi z poczekalni do gry',k.evaluate(WID,'glw') and m.evaluate(WID,'glw') and slyszy(m,'Kuba'));m.reload();m.wait_for_timeout(1500);ok('po zamknięciu gry znika z rozmowy',czekaj(k,"()=>!GLOS.stan().r.length||Date.now()&&GLOS.stan().r[0].ost>8000",15000));m.context.close();k.context.close()
def szesc(b):
    N=list(TON);O=[osoba(b,N[0],19001)];O+=[osoba(b,n,19001+i%3,tel=i in(1,3)) for i,n in enumerate(N) if i];tl.pokoj(O[0],O[1]);kod=O[0].evaluate("ONL.code")
    for i in range(2,6):tl.dolacz(O[i],kod,N[i],ci=1)
    O[0].wait_for_timeout(800);O[0].click('#gld')
    for x in O[1:]:ok(x.n+': dzwoni',czekaj(x,"()=>GLOS.dzwoni"));x.click('#gli [data-gl="o"]');x.wait_for_timeout(300)
    zle=[]
    for x in O:
        for y in O:
            if x is not y and not slyszy(x,y.n,12000):zle.append((x.n,y.n,x.evaluate("f=>__ton(f)",TON[y.n])))
    ok('6 osób: każdy słyszy każdego (30 par)',not zle,zle);O[0].screenshot(path='/tmp/glos_6_poczek.png');tl.start(O[0],*O);O[0].wait_for_timeout(1500);O[0].screenshot(path='/tmp/glos_6_kom.png');O[1].screenshot(path='/tmp/glos_6_tel.png')
    ok('w grze nadal wszyscy',all(slyszy(x,y.n) for x in(O[1],O[5]) for y in O if x is not y))
    for x in O:x.context.close()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests,WebRtcHideLocalIpsWithMdns','--autoplay-policy=no-user-gesture-required'],channel='chrome');[tl.tryb(x,'ok') for x in(19001,19002,19003)]
    if co in('dwa','wszystko'):dwa(b)
    if co in('rtc','wszystko'):dwa(b,True)
    if co in('bez','wszystko'):bez(b)
    if co in('szesc','wszystko'):szesc(b)
    b.close()
ok('bez błędów strony',not E,E)
print('WSZYSTKO OK' if all(Z) else 'SĄ BŁĘDY')
