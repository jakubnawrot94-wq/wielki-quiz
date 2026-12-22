# czy panel startowy, „Gra online” i imiona stoją dokładnie na środku okna (komputer); python3 synchro/test/pulpit.py [katalog zrzutów] [index.html]
import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
O=sys.argv[1] if len(sys.argv)>1 else '/tmp/pulpit';F=sys.argv[2] if len(sys.argv)>2 else str(Path(__file__).resolve().parents[2]/'game/index.html')
os.makedirs(O,exist_ok=True)
M="""()=>{const q=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return[r.left,r.top,r.right,r.bottom].map(v=>Math.round(v*10)/10)};return{h:q('#hero'),h2:q('#hero h2'),r:q('#startrow'),z:document.getElementById('startrow').style.zoom,sh:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth,vh:innerHeight,vw:innerWidth}}"""
Z=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome');E=[]
    for w,h in((1920,1080),(1920,969),(1732,973),(1536,730),(1366,768),(1366,641),(1280,720),(2560,1300),(3440,1300),(1024,768),(1000,640)):
        c=b.new_context(viewport=dict(width=w,height=h));pg=c.new_page();pg.on('pageerror',lambda e:E.append(str(e)[:200]))
        pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
        pg.add_init_script("try{localStorage.wrruch='0'}catch(e){}");pg.goto('file://'+F);pg.wait_for_timeout(1500);pg.evaluate("setTbl('cyberpunk')");pg.wait_for_timeout(900)
        for n,js in(('menu',None),('online','lobby()'),('imiona',"backHome();start(4)")):
            if js:pg.evaluate(js);pg.wait_for_timeout(700)
            r=pg.evaluate(M);pg.screenshot(path=f'{O}/{n}_{w}x{h}.png');q=r['r'];dy=(q[1]+q[3])/2-r['vh']/2;dx=(q[0]+q[2])/2-r['vw']/2;od=q[1]-max(r['h'][3],r['h2'][3]);Z.append((abs(dy)<=1.5 and abs(dx)<=1.5 and od>=6 and r['sh']<=r['vh']+1))
            print('OK ' if Z[-1] else 'ŹLE',n.ljust(7),f'{w}x{h}'.ljust(10),'pion %+.1f poziom %+.1f odstęp od logo %.0f zoom %s logo %s panel %s strona %s'%(dy,dx,od,r['z'],r['h'][1::2],q[1::2],r['sh']),flush=True)
        c.close()
    print(E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
