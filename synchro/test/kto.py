# „Kto zaczyna?” w grze online (3.27.0): każdy rzuca kostką na swoim urządzeniu, zaczyna najwyższy wynik, remis = dogrywka.
# Sprawdza: remis i dogrywkę, rzut w tej samej chwili na obu urządzeniach, trzech graczy (odpadający nie rzuca w dogrywce),
# powrót gościa w trakcie losowania (jego rzut zostaje), rewanż (znowu losowanie) i grę w Claude (wspólna baza zamiast P2P).
# Wymaga net/broker.py i net/proxy.py (jak efekty_online.py). Użycie: python3 synchro/test/kto.py [p2p|trzech|claude|wszystko]
from sy1 import *
import time,os,mimetypes
co=sys.argv[1] if len(sys.argv)>1 else 'wszystko'
H=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(H,'rem.py'),encoding='utf8').read();exec(src[src.index('def final('):src.index('with sync_playwright()')])
OKNO="""()=>{const o=document.getElementById('rov');if(!o)return null;return {w:[...o.querySelectorAll('.kzw')].map(e=>({n:e.querySelector('.kzn b').textContent,ty:e.classList.contains('kzty'),s:e.querySelector('small').textContent,v:e.querySelector('.kzv').textContent,odp:e.classList.contains('kzodp'),win:e.classList.contains('kzwin')})),m:o.querySelector('.kzm').innerText.trim(),h:o.querySelector('.kzh').textContent,b:!!o.querySelector('button.kzb')}}"""
def okno(x):return x.evaluate(OKNO)
def los(x,v):  # następny rzut kostką na tym urządzeniu da v
    x.evaluate("v=>{window.__los=v}",v)   # podstawiane dopiero w chwili kliknięcia, bo tło też używa Math.random
KLIK="(()=>{const v=window.__los;if(v){window.__los=0;const r=Math.random;Math.random=()=>{Math.random=r;return (v-.5)/6}}document.querySelector('#rov button.kzb').click()})()"
def rzuc(*L,naraz=False):
    if naraz:
        T=L[0].evaluate("Date.now()+400")
        for x in L:x.evaluate("T=>{setTimeout(()=>{"+KLIK+"},T-Date.now())}",T)
        L[0].wait_for_timeout(500)
    else:
        for x in L:x.evaluate(KLIK)
def czekaj(x,js,ms=12000):
    try:x.wait_for_function(js,timeout=ms);return True
    except Exception:return False
KONIEC="()=>!document.getElementById('rov')&&!document.body.classList.contains('rolos')"
def start_ok(L,kto):
    ok('okno losowania zamknięte u wszystkich',all(czekaj(x,KONIEC,9000) for x in L))
    c=[x.evaluate("G.cur") for x in L];n=[x.evaluate("G.p[G.cur].n") for x in L]
    ok(f'zaczyna {kto} na każdym urządzeniu',len(set(c))==1 and set(n)=={kto},(c,n))
    for x in L:
        ja=x.evaluate("G.p[ONL.me].n");a=x.evaluate("document.getElementById('act').innerText")
        ok(f'{ja}: '+('ma „Rzuć kostką”' if ja==kto else 'widzi, kto gra'),('Rzuć kostką' in a) if ja==kto else (f'Teraz gra: {kto}' in a and 'Rzuć kostką' not in a),a)
def p2p(b):
    t=tl.komputer(b,19001,E=E,nm='kom');m=tl.telefon(b,19002,E=E,nm='tel');  # gość, który się przeładowuje, to telefon (adres https; na file:// test gubi zapisy)
    tl.pokoj(t,m);tl.start(t,t,m,los=False)
    ok('okno „Kto zaczyna?” u obu',all(czekaj(x,"()=>!!document.getElementById('rov')") for x in(t,m)))
    for x,ja in((t,'Kuba'),(m,'Mikołaj')):
        o=okno(x);ok(f'{ja}: dwa wiersze, „(Ty)” przy sobie, przycisk rzutu',[w['n'] for w in o['w']]==['Kuba','Mikołaj'] and [w['ty'] for w in o['w']]==[ja=='Kuba',ja=='Mikołaj'] and o['b'],o)
        ok(f'{ja}: nikt nie jest wyróżniony jako grający',x.evaluate("!document.querySelector('#pls .tok.cur,.pw.act')"))
    t.screenshot(path='/tmp/kto_kom_0.png');m.screenshot(path='/tmp/kto_tel_0.png')
    los(t,4);los(m,4);rzuc(t,m,naraz=True)
    ok('remis widać u obu',all(czekaj(x,"()=>/Remis/.test((document.querySelector('#rov .kzm')||{}).innerText||'')") for x in(t,m)))
    for x in(t,m):
        o=okno(x);ok('remis 4 : 4, dogrywka dla obu, znowu przycisk',o['m'].startswith('Remis (4 : 4)! Dogrywka: Kuba i Mikołaj.') and o['b'] and [w['v'] for w in o['w']]==['4','4'] and o['h']=='Pierwszy rzut: Kuba 4, Mikołaj 4',o)
    t.screenshot(path='/tmp/kto_kom_remis.png');m.screenshot(path='/tmp/kto_tel_remis.png')
    los(t,6);rzuc(t);t.wait_for_timeout(1900)
    o=okno(t);ok('Kuba po rzucie: czeka na Mikołaja, bez przycisku',not o['b'] and 'Czekamy na rzut: Mikołaj' in o['m'] and o['w'][0]['v']=='6',o)
    o=okno(m);ok('Mikołaj widzi 6 Kuby i ma swój przycisk',o['b'] and o['w'][0]['v']=='6' and o['w'][1]['s']=='Twój rzut!',o)
    los(m,2);rzuc(m)
    ok('„Zaczyna: Kuba!” u obu',all(czekaj(x,"()=>/Zaczyna: Kuba/.test((document.querySelector('#rov .kzm')||{}).innerText||'')",6000) for x in(t,m)))
    o=okno(m);ok('wiersz Kuby wyróżniony',o['w'][0]['win'] and not o['w'][1]['win'] and o['w'][0]['s']=='wyrzucił(a) 6 – zaczyna!',o)
    t.screenshot(path='/tmp/kto_kom_wynik.png');m.screenshot(path='/tmp/kto_tel_wynik.png')
    start_ok((t,m),'Kuba')
    rz=t.evaluate("JSON.stringify(Object.entries(NET.store).filter(([k])=>k.includes('/pl/')).map(([k,v])=>[v.n,v.ro&&v.ro.r]).sort())");ok('rzuty zapisane osobno u każdego',rz=='[["Kuba",[4,6]],["Mikołaj",[4,2]]]',rz)
    graj([t,m],8);ok('gra idzie dalej zgodnie',tl.zgodne(t,m))
    # rewanż: znowu losowanie; tym razem gość rzuca, wychodzi (przeładowanie) i wraca – jego rzut zostaje
    ok('koniec partii',final([t,m]));t.wait_for_timeout(600);g=t.evaluate(GID)
    m.click('#pod .rwz button');t.wait_for_timeout(700);t.click('#pod .rwz button');ok('rewanż ruszył',nowa([t,m],g))
    ok('w rewanżu znowu losowanie',all(czekaj(x,"()=>!!document.getElementById('rov')") for x in(t,m)))
    o=okno(t);ok('w rewanżu stare rzuty się nie liczą',[w['v'] for w in o['w']]==['',''] and o['b'],o)
    los(m,5);rzuc(m);m.wait_for_timeout(600);m.reload();m.wait_for_timeout(1500);m.click('.onw button')
    ok('gość wrócił do losowania',czekaj(m,"()=>!!document.getElementById('rov')",20000));m.wait_for_timeout(1200)
    o=okno(m);ok('po powrocie jego rzut (5) jest, przycisku nie ma',o and o['w'][1]['v']=='5' and not o['b'],o)
    o=okno(t);ok('organizator widzi 5 gościa',o['w'][1]['v']=='5' and o['b'],o)
    los(t,2);rzuc(t);start_ok((t,m),'Mikołaj');graj([t,m],5);ok('rewanż idzie dalej zgodnie',tl.zgodne(t,m))
    t.context.close();m.context.close()
def trzech(b):
    a=tl.komputer(b,19001,E=E,nm='a');m=tl.telefon(b,19002,E=E,nm='m');o=tl.komputer(b,19003,w=1000,h=760,E=E,nm='o');k=tl.pokoj(a,m);tl.dolacz(o,k,'Ola',ci=2);tl.start(a,a,m,o,los=False)
    ok('okno u trzech',all(czekaj(x,"()=>!!document.getElementById('rov')") for x in(a,m,o)))
    los(a,6);los(m,6);los(o,2);rzuc(a,m,o,naraz=True)
    ok('remis dwóch widać u wszystkich',all(czekaj(x,"()=>/Remis/.test((document.querySelector('#rov .kzm')||{}).innerText||'')") for x in(a,m,o)))
    w=okno(o);ok('Ola odpada: przygaszona, bez przycisku, czeka na dogrywkę',w['w'][2]['odp'] and w['w'][2]['s']=='wyrzucił(a) 2 – nie rzuca w dogrywce' and not w['b'] and 'Czekamy na rzut: Kuba i Mikołaj' in w['m'],w)
    ok('Kuba i Mikołaj mają przycisk dogrywki',okno(a)['b'] and okno(m)['b'] and 'Dogrywka: Kuba i Mikołaj' in okno(a)['m'])
    o.screenshot(path='/tmp/kto_trzech.png')
    los(a,3);los(m,5);rzuc(a,m,naraz=True);start_ok((a,m,o),'Mikołaj');graj([a,m,o],5);ok('trzech: gra zgodna',tl.zgodne(a,m,o))
    for x in(a,m,o):x.context.close()
def claude(b):
    s2=open(os.path.join(H,'remcl.py'),encoding='utf8').read();exec(s2[s2.index('DB={}'):s2.index("src=open('/home/claude/sync/rem.py'")],globals())
    a=klod(b,'uA',1300,800);m=klod(b,'uB',390,800);tl.pokoj(a,m);ok('tryb Claude',a.evaluate("!ONL.p2p"));a.wait_for_timeout(500);tl.start(a,a,m,los=False)
    ok('Claude: okno u obu',all(czekaj(x,"()=>!!document.getElementById('rov')") for x in(a,m)))
    los(a,1);los(m,6);rzuc(a,m,naraz=True);start_ok((a,m),'Mikołaj')
    rz=json.dumps(sorted([v['n'],v['ro']['r']] for k,v in DB.items() if '/pl/' in k),ensure_ascii=False);ok('Claude: rzuty w dokumentach graczy',rz=='[["Kuba", [1]], ["Mikołaj", [6]]]',rz)
    graj([a,m],5);ok('Claude: gra zgodna',tl.zgodne(a,m));a.context.close();m.context.close()
with sync_playwright() as p:
    b=tl.chrom(p);[tl.tryb(x,'ok') for x in(19001,19002,19003)]
    if co in('p2p','wszystko'):p2p(b)
    if co in('trzech','wszystko'):trzech(b)
    if co in('claude','wszystko'):claude(b)
    b.close()
ok('bez błędów strony',not E,E)
print('WSZYSTKO OK' if all(Z) else 'SĄ BŁĘDY')
