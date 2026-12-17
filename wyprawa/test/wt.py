# narzędzia testów osobnej gry „Wyprawa przez Śródziemie”: komputer (file://), telefon (adres i most aplikacji), Claude (http, osobne pliki, atrapa bazy)
import os,mimetypes,json,functools,http.server,threading
from playwright.sync_api import sync_playwright
R='/home/claude/wielki-quiz/';G=R+'wyprawa/gra/';ADR='https://appassets.androidplatform.net/gra/';UA='Mozilla/5.0 (Linux; Android 14; SM-A546B; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/131.0.0.0 Mobile Safari/537.36'
STUB="""(()=>{const L=window.__app=[];const t=(n,r)=>(...a)=>{L.push([n,...a]);return r};window.WQApp={wersja:t('wersja','1.0'),online:t('online'),powiadom:t('powiadom'),czytaj:t('czytaj'),cicho:t('cicho'),glos:()=>1,udostepnij:t('udostepnij'),ekran:t('ekran'),uruchomNowa:t('uruchomNowa'),muzyka:t('muzyka')}})()"""
BAZA="""(()=>{const W=s=>({exists:s!==null,metadata:{fromCache:false},data:()=>JSON.parse(s)});const kl='__baza';
 const db={collection:c=>({doc:i=>({get:async()=>W(localStorage.getItem(kl+c+'/'+i)),set:async v=>{localStorage.setItem(kl+c+'/'+i,JSON.stringify(v));window.__zap=(window.__zap||0)+1}})})};
 window.claude={use:async n=>n=='db'?db:n=='user'?{id:async()=>'u1'}:null}})()"""
E=[]
def audio(route,u):
    p=R+'game/audio/'+u.split('/audio/')[1].split('?')[0];return route.fulfill(path=p,content_type='audio/mpeg',headers={'access-control-allow-origin':'*'}) if os.path.isfile(p) else route.fulfill(status=404)
def _pg(cx,adr,nm,cz):
    pg=cx.new_page();pg.on('pageerror',lambda e:E.append((nm,str(e)[:250])));pg.on('console',lambda m:E.append((nm,m.text[:200])) if m.type=='error' and 'ERR_FAILED' not in m.text else None);pg.goto(adr);pg.wait_for_timeout(cz);return pg
def telefon(b,w=360,h=740,nm='telefon',cz=1200,init=''):
    cx=b.new_context(viewport=dict(width=w,height=h),has_touch=True,is_mobile=True,device_scale_factor=2,user_agent=UA)
    def rt(route):
        u=route.request.url
        if u.startswith(ADR):
            p=G+(u[len(ADR):].split('?')[0].split('#')[0] or 'index.html');return route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream') if os.path.isfile(p) else route.fulfill(status=404,body='')
        return audio(route,u) if '/game/audio/' in u else route.abort()
    cx.route('**/*',rt);cx.add_init_script(STUB+init);return _pg(cx,ADR+'index.html',nm,cz)
def komputer(b,w=1366,h=700,nm='komputer',cz=1200):
    cx=b.new_context(viewport=dict(width=w,height=h));cx.route('**/*',lambda r:audio(r,r.request.url) if '/game/audio/' in r.request.url else r.continue_() if r.request.url.startswith('file:') else r.abort());return _pg(cx,'file://'+G+'index.html',nm,cz)
def claude(b,w=720,h=800,nm='claude',cz=1500,cx=None,tel=False):
    L={x['as']:x['path'] for x in json.load(open(R+'wyprawa/pliki-claude.json'))}
    def rt(route):
        p=L.get(route.request.url.split('artefakt.test/')[-1].split('?')[0] or 'index.html');return route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0]) if p and route.request.url.startswith('https://artefakt.test/') else route.abort()
    if not cx:
        cx=b.new_context(viewport=dict(width=w,height=h),**(dict(has_touch=True,is_mobile=True,device_scale_factor=2) if tel else {}));cx.route('**/*',rt);cx.add_init_script(BAZA)
    return _pg(cx,'https://artefakt.test/',nm,cz)
def chrom(p):return p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
DOBRA="()=>{const q=document.querySelector('#qov .qt').textContent;for(const L of MEQ)for(const x of L)if(x[0]===q){const o=[...document.querySelectorAll('#qov .o')];if(o.some(b=>b.lastChild.textContent===x[1])&&o.every(b=>x.slice(1).includes(b.lastChild.textContent)))return x[1]}return null}"
def odp(pg,dobrze=True):
    pg.wait_for_selector('#qov .o',timeout=5000);d=pg.evaluate(DOBRA);assert d,pg.inner_text('#qov .qt');q=pg.inner_text('#qov .qt')
    pg.evaluate("([d,t])=>{const o=[...document.querySelectorAll('#qov .o')];(t?o.find(b=>b.lastChild.textContent===d):o.find(b=>b.lastChild.textContent!==d)).click()}",[d,dobrze]);pg.wait_for_selector('#dalej');return q
def etap(pg,bledy=0):
    W=[];pg.click('#go');n=None;i=0
    while True:
        pg.wait_for_selector('#qov:not(.out) .o',timeout=6000);n=pg.evaluate("WYP.MES[WYP.stan().S.st].q");W.append(odp(pg,i>=bledy));i+=1;pg.evaluate("document.getElementById('dalej').click()")
        if i>=n:break
        pg.wait_for_function("()=>!document.querySelector('#qov.out')&&document.querySelector('#qov .o')&&!document.querySelector('#dalej')",timeout=6000)
    pg.wait_for_selector('.wyn',timeout=5000);return W
def ok(t,w,*x):print('OK  ' if w else 'ŹLE ',t,*( [] if w else x))
