from wt import *
from PIL import Image
with sync_playwright() as p:
    b=chrom(p)
    # Claude: pliki osobno, baza prywatna
    c=claude(b);ok('Claude: tło jest',c.evaluate("document.body.classList.contains('tlo')"));etap(c);c.wait_for_timeout(1300);d=c.evaluate("JSON.parse(localStorage.getItem('__bazadata/users/u1/wyprawa')||'null')");ok('Claude: postęp w bazie',d and json.loads(d['s'])['st']==1,d)
    c.evaluate("()=>{['wrme','wrmebest','wrmeu','wrmet'].forEach(k=>localStorage.removeItem(k))}");c.reload();c.wait_for_timeout(1800);ok('Claude: na nowym urządzeniu postęp wraca z bazy','Etap 2 z 9' in c.inner_text('.pan'),c.inner_text('.pan')[:60]);c.screenshot(path='/tmp/c1.png')
    ok('Claude: dźwięk gra',c.evaluate("DZW.stan()")['cur']=='bree',c.evaluate("DZW.stan()"))
    c.click('#bust');c.click('#pk');c.wait_for_timeout(200);T=c.inner_text('#toast');ok('kopiowanie postępu','Skopiowano' in T,T);w="WP1."+c.evaluate("btoa(JSON.stringify({s:JSON.parse(localStorage.getItem('wrme')),b:JSON.parse(localStorage.getItem('wrmebest'))}))")
    # telefon: wklejenie, most, Wstecz
    t=telefon(b);J=lambda x:t.evaluate(x);J("document.getElementById('bust').click()");t.screenshot(path='/tmp/t1.png');J("document.getElementById('pw').click()");t.fill('#pt','bla');J("document.getElementById('po').click()");ok('zły tekst odrzucony','To nie jest' in t.inner_text('#toast'));t.fill('#pt',' '+w+'\n');J("document.getElementById('po').click()");t.wait_for_timeout(300);ok('wklejony postęp działa','Etap 2 z 9' in t.inner_text('.pan') and 'Wczytano' in t.inner_text('#toast'),t.inner_text('#toast'))
    t.reload();t.wait_for_timeout(1200);ok('telefon: postęp przeżywa zamknięcie','Etap 2 z 9' in t.inner_text('.pan'));J("document.getElementById('go').click()");t.wait_for_selector('#qov .o');t.wait_for_timeout(600);A=J("JSON.stringify(__app)");ok('telefon: ekran nie gaśnie w etapie','["ekran",true]' in A,A[-300:])
    odp(t);ok('Wstecz w etapie: pytanie o potwierdzenie',J("wqWstecz()")==1 and J("WYP.stan().widok")=='gra');J("wqWstecz()");t.wait_for_timeout(200);ok('drugi Wstecz: mapa',J("WYP.stan().widok")=='mapa');r=[J("wqWstecz()"),J("wqWstecz()")];ok('na mapie Wstecz dwa razy zamyka grę',r==[1,0],r);t.wait_for_timeout(1800);A=J("JSON.stringify(__app)");ok('telefon: muzyka w tle zgłoszona','["muzyka",true]' in A)
    J("wqNowaWersja('9.9.9')");t.wait_for_timeout(1900);ok('nowa wersja uruchamia się z mapy','uruchomNowa' in J("JSON.stringify(__app)"));ok('telefon: ruch w tle domyślnie wyłączony',not J("document.documentElement.classList.contains('ruchwl')"))
    J("localStorage.setItem('wrtts','1')");t.reload();t.wait_for_timeout(1000);J("document.getElementById('go').click()");t.wait_for_selector('#qov .o');t.wait_for_timeout(700);ok('telefon: lektor czyta','"czytaj"' in J("JSON.stringify(__app)"))
    # etapy na telefonie: obrazki
    P=[]
    for i in(0,3,5,6,8):
        J("i=>{const s=JSON.parse(localStorage.getItem('wrme'));s.st=i;s.stars=Array(i).fill(2);localStorage.setItem('wrme',JSON.stringify(s))}".replace('i=>','()=>').replace('=i;','=%d;'%i).replace('Array(i)','Array(%d)'%i));t.reload();t.wait_for_timeout(1500);t.screenshot(path=f'/tmp/p{i}.png');P.append(f'/tmp/p{i}.png')
        ok(f'telefon etap {i+1}: nic nie wystaje',J("document.documentElement.scrollWidth<=innerWidth"))
    for w,h in((320,568),(412,915),(768,1024),(1920,1080),(900,600)):
        q=telefon(b,w,h,nm=f't{w}') if w<700 else komputer(b,w,h,nm=f'k{w}');q.evaluate("document.getElementById('go').click()");q.wait_for_selector('#qov .o');odp(q,False);q.wait_for_timeout(500);m=q.evaluate("()=>{const r=document.getElementById('dalej').getBoundingClientRect();return[document.documentElement.scrollWidth<=innerWidth,r.bottom<=innerHeight+1,Math.round(r.bottom),innerHeight]}");ok(f'{w}x{h}: „Dalej” widoczne, nic nie wystaje',m[0] and m[1],m);q.screenshot(path=f'/tmp/q{w}.png')
    ok('bez błędów',not E,E);b.close()
W=Image.new('RGB',(6*370,740));[W.paste(Image.open(f).convert('RGB').resize((360,740)),(i*370,0)) for i,f in enumerate(P+['/tmp/t1.png'])];W.save('/tmp/p.png')
