# Gra online 2–6 osób (3.32.0): pełny pokój, różne kolory i imiona, start dopiero od 2 osób, gracz bez połączenia nie zatrzymuje reszty,
# powrót do gry, wyjście z gry, pomijanie kolejki, wybór kategorii finałowej, gdy przeciwnika nie ma, cała partia w 5 osób i rewanż.
# Wymaga net/broker.py i net/proxy.py. Użycie: python3 synchro/test/szesc.py [pokoj|przerwa|partia|wszystko]
import sys,time,json
from playwright.sync_api import sync_playwright
import tl
co=sys.argv[1] if len(sys.argv)>1 else 'wszystko';Z=[];E=[]
def ok(n,w,d=''):
    Z.append(bool(w));print(('OK   ' if w else 'BŁĄD ')+n+('' if w else f'   {d}'),flush=True)
def czekaj(x,js,ms=12000,arg=None):
    try:x.wait_for_function(js,arg=arg,timeout=ms);return True
    except Exception:return False
TO="()=>(document.getElementById('toast')||{}).textContent||''"
def cur(x):return x.evaluate("G.p[G.cur].n")
def stan(x):return x.evaluate("JSON.stringify({c:G.p[G.cur].n,ph:ONL.st.ph.t,nie:ONL.nie})")
def pokoj(b):
    a=tl.komputer(b,19001,E=E,nm='Kuba');a.evaluate("lobby()");a.wait_for_timeout(300);a.fill('#on','Kuba');a.click('#oc');a.wait_for_function("()=>/Kod pokoju/.test(document.getElementById('ol').textContent)");k=a.evaluate("ONL.code")
    st=lambda:a.evaluate("[...document.querySelectorAll('#ol button')].map(b=>[b.textContent,b.disabled]).filter(x=>/Start gry|Czekam/.test(x[0]))[0]")
    ok('sam w pokoju: startu nie ma',st()==['Czekam na graczy – podaj im kod',True],st())
    O=[a]
    for i,n in enumerate(['Mikołaj','Kuba','Ola','Ewa','Jan']):
        x=tl.telefon(b,[19002,19003][i%2],E=E,nm=n+str(i)) if i%2==0 else tl.komputer(b,19003,w=1000,h=720,E=E,nm=n+str(i));tl.dolacz(x,k,n,ci=0);O.append(x)  # każdy wybiera ten sam kolor
    a.wait_for_timeout(700)
    pl=a.evaluate("ONL.pl.map(x=>[x.n,x.ci])");ok('6 osób w pokoju, sześć różnych kolorów',len(pl)==6 and len({c for _,c in pl})==6,pl)
    ok('to samo imię dostaje numer',sorted(n for n,_ in pl)==sorted(['Kuba','Mikołaj','Kuba 2','Ola','Ewa','Jan']),pl);ok('start dla 6 graczy',st()==['▶ Start gry (6 graczy)',False],st())
    s=tl.komputer(b,19002,E=E,nm='siodma');s.evaluate("lobby()");s.wait_for_timeout(300);s.fill('#on','Siódma');s.fill('#ok',k);s.click('#oj');ok('siódma osoba: pokój pełny',czekaj(s,"()=>/pełny/.test(document.getElementById('oe').textContent)",15000),s.inner_text('#oe'));ok('i nadal jest sześć',len(a.evaluate("ONL.pl"))==6);s.context.close()
    a.screenshot(path='/tmp/sz_kom.png');O[1].screenshot(path='/tmp/sz_tel.png')
    O[5].evaluate("backHome()");ok('ktoś wychodzi z poczekalni: jest 5',czekaj(a,"()=>ONL.pl.length===5",9000));w=a.evaluate("[0,1,2,3,4,5].find(i=>!ONL.pl.some(x=>x.ci===i))");O[2].evaluate("w=>[...document.querySelectorAll('#osw button')][w].click()",w);ok('w pokoju można jeszcze zmienić kolor',czekaj(a,"w=>ONL.pl.find(x=>x.n==='Kuba 2').ci===w",5000,w))
    tl.start(a,*O[:5]);ok('gra w 5 osób ruszyła u wszystkich',all(x.evaluate("G.p.length")==5 for x in O[:5]) and tl.zgodne(*O[:5]));O[1].screenshot(path='/tmp/sz_tel_gra.png');[x.context.close() for x in O]
def graj(L,ile):
    for _ in range(ile):
        [tl.krok(x) for x in L];L[0].wait_for_timeout(420)
def az(L,imie,ms=90000):  # gra toczy się, aż kolej ma dana osoba (faza „turn”)
    t=time.time()
    while time.time()-t<ms/1000:
        if L[0].evaluate("[G.p[G.cur].n,ONL.st.ph.t]")==[imie,'turn']:return True
        for x in L:
            if x.evaluate("ONL.me===G.cur")and cur(x)!=imie:
                # źle odpowiadamy, żeby kolejka szła dalej
                r=x.evaluate("""()=>{const nx=document.getElementById('nx');if(nx){nx.click();return}const o=[...document.querySelectorAll('#qov button.o')].filter(x=>x.onclick);if(o.length){const P=document.querySelector('#qov .qt').textContent;const q=[].concat(...Q).find(q=>P.includes(q[0])&&o.some(b=>b.dataset.o===q[1]));const z=o.find(b=>!q||b.dataset.o!==q[1])||o[0];z.click();return}return 1}""")
                if r:tl.krok(x)
        L[0].wait_for_timeout(300)
    return False
def przerwa(b):
    a=tl.komputer(b,19001,E=E,nm='Kuba');m=tl.telefon(b,19002,E=E,nm='Mikołaj');o=tl.komputer(b,19003,w=1000,h=760,E=E,nm='Ola');e=tl.telefon(b,19003,E=E,nm='Ewa');k=tl.pokoj(a,m);tl.dolacz(o,k,'Ola',ci=2);tl.dolacz(e,k,'Ewa',ci=3);L=[a,m,o,e]
    tl.start(a,*L);ok('4 osoby, kolej dochodzi do Mikołaja',az(L,'Mikołaj'),stan(a))
    tl.tryb(19002,'drop');ok('organizator: baner z przyciskiem',czekaj(a,"()=>/Mikołaj – brak połączenia/.test((document.getElementById('netst')||{}).textContent||'')&&document.querySelector('#netst button')",45000),a.evaluate(TO))
    ok('inni też widzą, na kogo czeka gra, ale bez przycisku',all(czekaj(x,"()=>/Mikołaj – brak połączenia/.test((document.getElementById('netst')||{}).textContent||'')&&!document.querySelector('#netst button')",5000) for x in(o,e)));a.screenshot(path='/tmp/sz_brak.png')
    a.click('#netst button');ok('kolejka idzie dalej do Oli',all(czekaj(x,"()=>G.p[G.cur].n==='Ola'",6000) for x in(a,o,e)),stan(a));ok('baner zniknął, Mikołaj przygaszony',all(czekaj(x,"()=>!document.getElementById('netst')&&document.querySelectorAll('#pls .tok.poza').length===1",4000) for x in(a,o,e)))
    ok('kolejne tury omijają Mikołaja',az([a,o,e],'Ewa') and az([a,o,e],'Kuba') and az([a,o,e],'Ola'),stan(a))
    tl.tryb(19002,'ok');ok('Mikołaj wraca do gry',czekaj(a,"()=>!(ONL.nie.out||[]).length",40000) and czekaj(m,"()=>!NET.lost&&!document.querySelector('#pls .tok.poza')",20000),(stan(a),stan(m)));m.wait_for_timeout(1500);ok('i ma ten sam stan gry',tl.zgodne(a,m,o,e));ok('znowu dostaje kolej',az(L,'Mikołaj',150000) and czekaj(m,"()=>/Twoja kolej/.test(document.getElementById('act').innerText)",5000),stan(a))
    # odszedł od telefonu, ale jest połączony: organizator pomija kolejkę
    a.evaluate("window.AFKMS=1500");m.wait_for_timeout(200);m.evaluate("roll()");ok('po chwili bez ruchu: „Pomiń kolejkę”',czekaj(a,"()=>/Pomiń kolejkę: Mikołaj/.test(document.getElementById('act').innerText)",9000),a.inner_text('#act'));ok('inni nie mają tego przycisku',not o.evaluate("!!document.querySelector('#act .afk')"));a.click('#act .afk');ok('kolej na Olę u wszystkich, Mikołaj też to widzi',all(czekaj(x,"()=>G.p[G.cur].n==='Ola'",6000) for x in L) and not m.evaluate("(ONL.nie.out||[]).length"))
    # finał: kategorię wybiera następna obecna osoba, a gdy jej nie ma – losowanie
    ok('do Ewy',az(L,'Ewa'));e.evaluate("()=>{G.p[G.cur].w=63;G.p[G.cur].pos=0;finalPick()}");ok('finał Ewy: wybiera Kuba',czekaj(a,"()=>[...document.querySelectorAll('#act button')].length===6",5000),a.inner_text('#act'))
    e.evaluate("window.AFKMS=1000");a.evaluate("[...document.querySelectorAll('#act button')][2].click()");ok('Ewa dostaje pytanie finałowe',czekaj(e,"()=>!!document.querySelector('#qov button.o')",6000));e.evaluate("()=>{const o=[...document.querySelectorAll('#qov button.o')],P=document.querySelector('#qov .qt').textContent,q=[].concat(...Q).find(q=>P.includes(q[0])&&o.some(b=>b.dataset.o===q[1]));o.find(b=>b.dataset.o!==q[1]).click()}");e.wait_for_timeout(400);e.click('#nx')
    ok('do Oli',az(L,'Ola'));o.evaluate("window.AFKMS=1500");o.evaluate("()=>{G.p[G.cur].w=63;G.p[G.cur].pos=0;finalPick()}");ok('wybiera Ewa; nic nie robi, więc Ola może wylosować',czekaj(o,"()=>!!document.getElementById('pkl')",6000),o.inner_text('#act'));o.click('#pkl');ok('Ola ma pytanie finałowe',czekaj(o,"()=>!!document.querySelector('#qov button.o')",6000));o.evaluate("()=>{const x=[...document.querySelectorAll('#qov button.o')],P=document.querySelector('#qov .qt').textContent,q=[].concat(...Q).find(q=>P.includes(q[0])&&x.some(b=>b.dataset.o===q[1]));x.find(b=>b.dataset.o!==q[1]).click()}");o.wait_for_timeout(400);o.click('#nx')
    # ktoś wychodzi na dobre
    ok('do Mikołaja',az(L,'Mikołaj',150000));m.evaluate("wyjdz()");ok('Mikołaj wychodzi: gra idzie dalej sama',czekaj(a,"()=>G.p[G.cur].n==='Ola'&&ONL.nie.out.length===1",9000),stan(a));m.wait_for_timeout(1500);m.evaluate("netWrocDoGry()");ok('i może wrócić z menu',czekaj(m,"()=>document.body.classList.contains('ingame')",25000) and czekaj(a,"()=>!ONL.nie.out.length",9000));ok('stan zgodny u czterech',tl.zgodne(*L))
    # zostaje dwoje: bez wyrzucania, gra czeka
    tl.tryb(19003,'drop');czekaj(a,"()=>ONL.nie.brak.length===2",45000);ok('gdy wypadną dwie z czterech, można grać we dwoje',a.evaluate("pomMozna(ONL.nie.brak)"));tl.tryb(19003,'ok');ok('wszyscy wracają',czekaj(a,"()=>!ONL.nie.brak.length&&!document.getElementById('netst')",40000),stan(a));[x.context.close() for x in L]
def partia(b):
    N=['Kuba','Mikołaj','Ola','Ewa','Jan'];O=[tl.komputer(b,19001,E=E,nm='Kuba')]+[tl.telefon(b,19002,E=E,nm='Mikołaj'),tl.komputer(b,19003,w=1000,h=760,E=E,nm='Ola'),tl.komputer(b,19001,w=1000,h=760,E=E,nm='Ewa'),tl.telefon(b,19003,E=E,nm='Jan')];k=tl.pokoj(O[0],O[1]);[tl.dolacz(O[i],k,N[i],ci=i) for i in(2,3,4)]
    tl.start(O[0],*O);t=time.time();kto=set()
    # szybciej do końca: od czasu do czasu dokładamy trójkąciki temu, kto właśnie rzuca
    while time.time()-t<240 and not O[0].evaluate("ONL.st.ph.t==='win'"):
        for x in O:
            if x.evaluate("ONL.me===G.cur&&!!document.querySelector('#act .big')"):
                kto.add(cur(x))
                if len(kto)==5:x.evaluate("()=>{const p=G.p[G.cur];p.w=63;p.pos=0;finalPick()}");x.wait_for_timeout(300);continue
            tl.krok(x,.9 if len(kto)==5 else .2)
        O[0].wait_for_timeout(300)
    ok('grał każdy z pięciu',len(kto)==5,kto);ok('partia dobiega końca u wszystkich',all(czekaj(x,"()=>!!document.getElementById('pod')",9000) for x in O),stan(O[0]));O[0].wait_for_timeout(1500);O[1].screenshot(path='/tmp/sz_podium_tel.png');O[0].screenshot(path='/tmp/sz_podium.png')
    g=O[0].evaluate("rwGid()");[x.evaluate("rwChce(1)") for x in O[1:]];O[0].wait_for_timeout(900);O[0].evaluate("rwChce(1)");ok('rewanż w 5 osób',all(czekaj(x,"g=>rwGid()!==g&&G.p.length===5",9000,g) for x in O));O[1].wait_for_timeout(700);O[1].screenshot(path='/tmp/sz_los_tel.png');tl.losuj(*O);ok('stan zgodny',tl.zgodne(*O));[x.context.close() for x in O]
with sync_playwright() as p:
    b=tl.chrom(p);[tl.tryb(x,'ok') for x in(19001,19002,19003)]
    if co in('pokoj','wszystko'):pokoj(b)
    if co in('przerwa','wszystko'):przerwa(b)
    if co in('partia','wszystko'):partia(b)
    b.close()
ok('bez błędów strony',not E,E)
print('WSZYSTKO OK' if all(Z) else 'SĄ BŁĘDY')
