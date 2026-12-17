# bez skryptów testowych (jak w aplikacji): lista ostatnich partii ma przetrwać każde przeładowanie
import tempfile
from playwright.sync_api import sync_playwright
z=n=0
with sync_playwright() as p:
    for i in range(3):
        cx=p.chromium.launch_persistent_context(tempfile.mkdtemp());g=cx.pages[0];g.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort());g.goto('file:///home/claude/wielki-quiz/game/index.html');g.wait_for_timeout(700)
        for j in range(20):
            g.evaluate("j=>{G={p:[{n:'Kuba',c:'#111',w:0,pos:0,gid:'p'+j,t0:Date.now()}],cur:0};ONL={uid:'a',pl:[]};for(let i=0;i<9;i++)nextQ(i%6);WQO.notuj(1);ONL=null}",j)
            if j%2:g.reload()
            else:
                with g.expect_navigation(wait_until='load'):g.evaluate("location.reload()")
            n+=1;r=g.evaluate("WQO.lista().filter(e=>e.f).map(e=>e.g).join()");z+=r!=','.join('p%d'%x for x in range(j,max(-1,j-5),-1));g.wait_for_timeout(120)
        cx.close()
print('przeładowań',n,'niezgodnych',z)
