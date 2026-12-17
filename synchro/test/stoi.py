# pionek w spoczynku: pozycja i wygląd bez zmian przez 3 s; po rzucie normalnie skacze
from sy1 import *
import hashlib,io
from PIL import Image,ImageChops
if len(sys.argv)>1:tl.G='/tmp/lt/st2/'
with sync_playwright() as p:
    b=tl.chrom(p)
    for mot in('synthwave','plaza'):
        k=tl.komputer(b,18832,E=E,nm='kom');k.set_viewport_size(dict(width=1366,height=720));k.evaluate("m=>{setTbl(m);localStorage.setItem('wrruch','0')}",mot);k.wait_for_timeout(300)
        k.evaluate("start(2)");k.wait_for_timeout(300);k.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()})}");k.evaluate("go(2)");k.wait_for_timeout(300);k.evaluate("()=>{G.cur=0;turn()}");k.wait_for_timeout(3000)
        ok(f'{mot}: gra trwa, aktywny pionek jest',k.evaluate("!!G&&G.p.length==2")and k.evaluate("document.querySelectorAll('.pw.act').length")==1)
        POZ="()=>[...document.querySelectorAll('.pw')].map(e=>{const r=e.querySelector('.pb').getBoundingClientRect(),o=getComputedStyle(e,'::before').transform;return [r.left,r.top,r.width].map(x=>x.toFixed(2)).join()+o}).join(' ; ')"
        L=set()
        for _ in range(30):L.add(k.evaluate(POZ));k.wait_for_timeout(100)
        ok(f'{mot}: pionki stoją (różnych położeń: {len(L)})',len(L)==1,list(L)[:3])
        ok(f'{mot}: żadnej animacji na pionku',k.evaluate("[...document.querySelectorAll('.pw')].flatMap(e=>e.getAnimations({subtree:true})).length")==0)
        r=k.evaluate("()=>{const e=document.querySelector('.pw.act').getBoundingClientRect();return [e.left,e.top]}");k.screenshot(path=f'/tmp/st_{mot}.png',clip=dict(x=max(0,r[0]-110),y=max(0,r[1]-90),width=220,height=170))
        # ruch dalej działa
        x0=k.evaluate("G.p[0].pos");k.evaluate("()=>{window.__m=new Set();(function f(){const e=document.querySelector('#pw0 .pb');if(e){const r=e.getBoundingClientRect();__m.add(Math.round(r.left)+','+Math.round(r.top))}requestAnimationFrame(f)})()}")
        k.locator('#act button').first.click();k.wait_for_function("()=>document.querySelector('#bd .hl')",timeout=9000);k.evaluate("document.querySelector('#bd .hl').dispatchEvent(new MouseEvent('click',{bubbles:true}))");k.wait_for_timeout(2500);M=k.evaluate("[...__m]")
        ok(f'{mot}: po rzucie pionek nadal skacze',len(M)>3,(x0,len(M)));k.context.close()
    print(E);b.close()
