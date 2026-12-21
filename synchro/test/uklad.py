# plansza sięga od górnej krawędzi czarnego paska do dolnej krawędzi paneli, a tytuł z „szybki” nie wchodzi na planszę
from pathlib import Path
from playwright.sync_api import sync_playwright
GRA='file://'+str(Path(__file__).resolve().parents[2]/'game/index.html');Z=[]
with sync_playwright() as p:
    b=p.chromium.launch();E=[]
    for w,h,tx,pelna in((1920,1000,0,1),(1920,1000,20,1),(1920,1000,42,0),(1920,1080,0,1),(1536,730,0,1),(1366,768,0,1),(1366,768,20,1),(1600,900,0,1),(2560,1300,0,1),(3440,1300,0,1),(1280,960,0,0),(1024,768,0,0)):
        pg=b.new_page(viewport=dict(width=w,height=h));pg.on('pageerror',lambda e:E.append(str(e)[:200]));pg.add_init_script(f"localStorage.setItem('wrruch','0');localStorage.setItem('wrtilt','{tx}')");pg.goto(GRA);pg.evaluate("setTbl('jarmark');setQM(1);start(2)");pg.wait_for_timeout(150)
        pg.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()})}");pg.evaluate("go(2)");pg.wait_for_timeout(1700)
        r=pg.evaluate("()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),s=q('#stage'),l=q('.logo'),t=q('.top .tools'),P=Math.max(...[...document.querySelector('.game').children[1].children].filter(e=>e.offsetHeight).map(e=>e.getBoundingClientRect().bottom));const x=document.elementsFromPoint(l.right+6,l.bottom-2).some(e=>e.closest('#stage'));const R=document.body.classList.contains('p3')?Math.max(13,Math.round((innerHeight-24)*.0184)):13;return{gora:s.top-R-t.top,dol:s.bottom+R-P,naTytule:x,p3:R}}")
        ok=not r['naTytule'] and (not pelna or abs(r['gora'])<=1.5 and abs(r['dol'])<=1.5);Z.append(ok);print('OK  ' if ok else 'ŹLE ',w,h,'pochylenie',tx,r);pg.close()
    print(E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
