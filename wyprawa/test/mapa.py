# mapa: szczypanie, przeciąganie, dwuklik, kółko, granice, przyciski, panel na telefonie; klik w etap nadal działa
from wt import *
V="(()=>{const s=document.querySelector('.swiat'),r=s.getBoundingClientRect();return[r.width,r.left,r.top,r.right,r.bottom]})()"
def palce(c,typ,pts):c.send('Input.dispatchTouchEvent',dict(type=typ,touchPoints=[dict(x=x,y=y,id=i) for i,(x,y) in enumerate(pts)]))
with sync_playwright() as p:
    b=chrom(p);t=telefon(b,390,844,cz=2500);t.evaluate("WYP.skacz(4)");t.wait_for_timeout(900);c=t.context.new_cdp_session(t);a=t.evaluate(V)
    palce(c,'touchStart',[(150,400),(240,400)]);[(palce(c,'touchMove',[(150-i*6,400),(240+i*6,400)]),t.wait_for_timeout(16)) for i in range(1,13)];palce(c,'touchEnd',[]);t.wait_for_timeout(500);d=t.evaluate(V);ok('szczypanie przybliża',d[0]>a[0]*1.6,a,d)
    palce(c,'touchStart',[(200,420)]);[(palce(c,'touchMove',[(200-i*9,420-i*5)]),t.wait_for_timeout(16)) for i in range(1,12)];t.wait_for_timeout(120);palce(c,'touchEnd',[]);t.wait_for_timeout(900);e=t.evaluate(V);ok('przeciąganie przesuwa',e[1]<d[1]-60 and abs(e[0]-d[0])<2,d,e)
    ok('przeciąganie nie uruchamia etapu',t.evaluate("WYP.stan().widok")=='mapa')
    t.tap('[data-l="c"]');t.wait_for_timeout(1000);f=t.evaluate(V);ok('cała mapa mieści się na ekranie',f[1]>=-1 and f[3]<=391 and f[2]>=0,f)
    t.tap('[data-l="e"]');t.wait_for_timeout(1000);r=t.evaluate("(()=>{const r=document.querySelector('.men.cur').getBoundingClientRect();return[(r.left+r.right)/2,(r.top+r.bottom)/2]})()");ok('„Mój etap” pokazuje bieżący etap',30<r[0]<360 and 90<r[1]<690,r)
    t.evaluate("document.getElementById('wiec').click()");ok('szczegóły na telefonie się rozwijają','Do zaliczenia' in t.inner_text('.pan'));t.evaluate("document.getElementById('wiec').click()");t.tap('.men.cur');t.wait_for_timeout(700);ok('dotknięcie etapu otwiera miejsce',t.evaluate("WYP.stan().widok")=='wejscie')
    k=komputer(b,1440,810,cz=2500);g=k.evaluate(V);k.mouse.move(600,420);[(k.mouse.wheel(0,-120),k.wait_for_timeout(40)) for _ in range(2)];k.wait_for_timeout(500);h=k.evaluate(V);ok('kółko przybliża',h[0]>g[0]*1.2,g,h)
    k.mouse.dblclick(520,430);k.wait_for_timeout(900);i=k.evaluate(V);ok('dwuklik przybliża',i[0]>h[0]*1.2,h,i)
    for _ in range(40):k.mouse.wheel(0,120);k.wait_for_timeout(8)
    k.wait_for_timeout(500);j=k.evaluate(V);ok('oddalenie zatrzymuje się na całej mapie',j[1]>=70 and j[3]<=1090 and j[4]<=811,j)
    s0=k.evaluate("document.querySelector('.statek').style.transform");k.wait_for_timeout(2500);ok('statki płyną',s0!=k.evaluate("document.querySelector('.statek').style.transform"));ok('bez błędów',not E,E);b.close()
