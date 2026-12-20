# wspólne narzędzia: „telefon” = ten sam adres i most WQApp co w aplikacji na Androida
import socket,os,mimetypes,random,time
G='/home/claude/wielki-quiz/game/';ADR='https://appassets.androidplatform.net/gra/'
STUB="""(()=>{const L=window.__app=[];const t=(n,r)=>(...a)=>{L.push([n,...a]);return r};
window.WQApp={wersja:t('wersja','1.0'),online:t('online'),powiadom:t('powiadom'),czytaj:t('czytaj'),cicho:t('cicho'),glos:()=>1,udostepnij:t('udostepnij'),ekran:t('ekran'),uruchomNowa:t('uruchomNowa')}})()"""
UA='Mozilla/5.0 (Linux; Android 14; SM-A546B; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/131.0.0.0 Mobile Safari/537.36'
def tryb(port,t):
    s=socket.create_connection(('127.0.0.1',19100));s.sendall(f'{port} {t}\n'.encode());s.recv(9);s.close()
def telefon(b,port,w=360,h=740,rtc=False,E=None,nm=''):
    cx=b.new_context(viewport=dict(width=w,height=h),has_touch=True,is_mobile=True,device_scale_factor=2,user_agent=UA)
    def rt(route):
        u=route.request.url
        if u.startswith(ADR):
            f=u[len(ADR):].split('?')[0].split('#')[0] or 'index.html';p=G+f
            if os.path.isfile(p):return route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
            return route.fulfill(status=404,body='')
        if 'raw.githubusercontent.com' in u and '/game/audio/' in u:
            p=G+'audio/'+u.split('/game/audio/')[1].split('?')[0]
            return route.fulfill(path=p,content_type='audio/mpeg',headers={'access-control-allow-origin':'*'}) if os.path.isfile(p) else route.fulfill(status=404)
        if u.startswith('http://127.0.0.1'):return route.continue_()
        return route.abort()
    cx.route('**/*',rt);cx.add_init_script(STUB)
    return _str(cx,ADR+'index.html',port,rtc,E,nm)
def komputer(b,port,w=1366,h=700,rtc=False,E=None,nm=''):
    cx=b.new_context(viewport=dict(width=w,height=h));cx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','http://127.0.0.1')) else r.abort())
    return _str(cx,'file://'+G+'index.html',port,rtc,E,nm)
def _str(cx,adr,port,rtc,E,nm):
    pg=cx.new_page();pg.on('pageerror',lambda e:(E if E is not None else []).append((nm,str(e)[:250])))
    P='{"host":"127.0.0.1","port":9000,"path":"/","secure":false,"debug":0,"config":{"iceServers":[]}}' if rtc else '{"host":"127.0.0.1","port":9009,"path":"/","secure":false,"debug":0}'
    cx.add_init_script("if(!localStorage.getItem('wrruch')){localStorage.setItem('wrruch','0');localStorage.setItem('wrmqb','[\"ws://127.0.0.1:%s/\"]');localStorage.setItem('wrpeer','%s')}"%(port,P))
    pg.goto(adr);pg.wait_for_timeout(900);return pg
def pokoj(a,g,na='Kuba',ng='Mikołaj'):
    a.evaluate("lobby()");a.wait_for_timeout(300);a.fill('#on',na);a.click('#oc');a.wait_for_function("()=>/Kod pokoju/.test(document.getElementById('ol').textContent)",timeout=30000);k=a.evaluate("ONL.code")
    dolacz(g,k,ng);return k
def dolacz(g,k,ng,ci=1):
    g.evaluate("lobby()");g.wait_for_timeout(300);g.fill('#on',ng);g.evaluate("c=>{OC=c;swatches()}",ci);g.fill('#ok',k.lower());g.click('#oj');g.wait_for_function("()=>/Kod pokoju/.test(document.getElementById('ol').textContent)",timeout=30000)
def start(a,*p,los=True):
    a.wait_for_timeout(400);a.evaluate("[...document.querySelectorAll('#ol button')].find(b=>/Start gry/.test(b.textContent)).click()")
    for x in p:x.wait_for_function("()=>document.body.classList.contains('ingame')",timeout=15000)
    if los:losuj(*p)
# losowanie „Kto zaczyna?” (od 3.27.0): każdy klika „Rzuć kostką”, aż okno zniknie u wszystkich
def losuj(*p,ms=40000):
    import time;t0=time.time()
    for x in p:x.wait_for_function("()=>document.getElementById('rov')||!document.body.classList.contains('ingame')||(G&&ONL&&ONL.st&&ONL.st.ph&&ONL.st.ph.t!='ro')",timeout=15000)
    while time.time()-t0<ms/1000:
        if not any(x.evaluate("!!document.getElementById('rov')") for x in p):return
        for x in p:x.evaluate("()=>{const b=document.querySelector('#rov button.kzb');if(b)b.click()}")
        p[0].wait_for_timeout(300)
    raise Exception('losowanie się nie skończyło')
KROK="""()=>{const rz=document.querySelector('#rov button.kzb');if(rz){rz.click();return 'los'}if(document.getElementById('rov'))return '';const a=document.getElementById('act'),B=[...a.querySelectorAll('button')];const nx=document.getElementById('nx');if(nx){nx.click();return 'dalej'}
 const o=[...document.querySelectorAll('#qov button.o')].filter(x=>x.onclick);if(o.length){const z=o.find(x=>Q.some(k=>k.some(q=>q[1]===x.dataset.o&&document.querySelector('#qov .qt')&&document.querySelector('#qov .qt').textContent.includes(q[0]))));(Math.random()<%s&&z?z:o[Math.floor(Math.random()*o.length)]).click();return 'odp'}
 const r=B.find(b=>/Rzuć kostką/.test(b.textContent));if(r){r.click();return 'rzut'}
 const t=B.find(b=>/Odpowiadam tutaj|Zaczynamy/.test(b.textContent))||B.find(b=>!/Statystyki|menu|Nowa/i.test(b.textContent));if(t){t.click();return 'wyb:'+t.textContent.slice(0,20)}
 const c=document.querySelector('#qov .fpk button,#qov [data-c]');if(c){c.click();return 'kat'}
 if(G&&G.R&&G.R.size&&(!ONL||G.cur===ONL.me)){const h=[...document.querySelectorAll('#bd .hl')];if(h.length){const e=h[Math.floor(Math.random()*h.length)],q=e.getBoundingClientRect();return {x:q.left+q.width/2,y:q.top+q.height/2}}}
 return ''}"""
def krok(pg,traf=.7,dotyk=True):
    s=pg.evaluate(KROK%traf)
    if isinstance(s,dict):
        if dotyk and pg.viewport_size['width']<700:pg.touchscreen.tap(s['x']+random.uniform(-9,9),s['y']+random.uniform(-9,9))
        else:pg.mouse.click(s['x'],s['y'])
        return 'pole'
    return s
STAN="()=>G&&G.p?JSON.stringify([G.cur,G.p.map(p=>[p.n,p.pos,p.w])]):''"
def zgodne(*p,ms=6000):
    t=time.time()
    while time.time()-t<ms/1000:
        s=[x.evaluate(STAN) for x in p]
        if len(set(s))==1:return True
        p[0].wait_for_timeout(200)
    return s
def chrom(p):return p.chromium.launch(args=['--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests,WebRtcHideLocalIpsWithMdns','--autoplay-policy=no-user-gesture-required'])
