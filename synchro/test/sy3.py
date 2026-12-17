# gra w Claude: dwie przeglądarki na jednej bazie + przenoszenie danych z aplikacjami wklejeniem
from sy1 import *
import time
T0=int(time.time()*1000);DB={};ZAP=[0]
def baza(op,k,v=None):
    if op=='get':return [x for n,x in DB.items() if n.startswith(k+'/')]
    ZAP[0]+=1;DB[k]=json.loads(json.dumps(v));return None
STUB="""(()=>{const doc=k=>({id:k.split('/').pop(),set:async v=>{await dbx('set',k,v)},get:async()=>({exists:false,data:()=>null}),onSnapshot:()=>()=>{}});
const col=k=>({get:async()=>({docs:(await dbx('get',k)).map(d=>({data:()=>d}))}),doc:i=>doc(k+'/'+i),onSnapshot:()=>()=>{},where(){return this},orderBy(){return this},limit(){return this}});
window.claude={use:async n=>n=='db'?{collection:col,doc}:n=='user'?{id:async()=>'u1',can:async()=>true}:null}})()"""
def klod(b,nm,tel=0):
    cx=b.new_context(viewport=dict(width=390,height=800) if tel else dict(width=1300,height=800));cx.expose_function('dbx',baza);cx.add_init_script(STUB)
    def rt(r):
        u=r.request.url;import os,mimetypes
        if u.startswith('https://gra.claudeusercontent.com/'):
            f=u.split('/',3)[3].split('?')[0] or 'index.html';p=tl.G+f if not f.startswith('grafika/') else '/home/claude/wielki-quiz/grafika/artefakt/'+f
            if os.path.isfile(p):return r.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/octet-stream')
            return r.fulfill(status=404,body='')
        return r.abort()
    cx.route('**/*',rt);pg=cx.new_page();pg.on('pageerror',lambda e:E.append((nm,str(e)[:250])));pg.goto('https://gra.claudeusercontent.com/index.html');pg.wait_for_timeout(900);return pg
with sync_playwright() as p:
    b=p.chromium.launch(args=['--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests'])
    rel('czysc')
    c=klod(b,'cl1');ok('tryb Claude',c.evaluate("SY.stan().nm")=='Claude' and c.evaluate("SY.stan().wl"));
    c.evaluate("o=>{for(const k in o)localStorage.setItem(k,JSON.stringify(o[k]))}",{'wrduel':[rek('c1',T0,'Kuba')],'wrcareer':{'pl':{'kuba':gracz('Kuba',[1]*6,[1]*6,f=1,w=1),'mikołaj':gracz('Mikołaj',[1]*6,[0]*6,f=1)},'h':[]},'wrh1':[9]});c.reload();c.wait_for_timeout(4000)
    ok('zapis w bazie',len(DB)>=2,DB.keys());print({k:len(json.dumps(v)) for k,v in DB.items()})
    c2=klod(b,'cl2',1);c2.wait_for_timeout(4500);ok('drugi Claude widzi to samo',c2.evaluate(KAR)==c.evaluate(KAR),(c2.evaluate(KAR),c.evaluate(KAR)))
    z=ZAP[0];
    for _ in range(3):c.evaluate(SYN);c2.evaluate(SYN)
    z2=ZAP[0]
    for _ in range(2):c.evaluate(SYN);c2.evaluate(SYN)
    ok('baza: spokój',ZAP[0]==z2,(z,z2,ZAP[0]))
    # aplikacja na komputerze z kodem, telefon z tym samym
    k=tl.komputer(b,18832,E=E,nm='kom');t=tl.telefon(b,18832,E=E,nm='tel');przyg(k,{'wrduel':[rek('k1',T0-5,'Mikołaj')],'wrcareer':{'pl':{'kuba':gracz('Kuba',[2]*6,[1]*6,f=1),'mikołaj':gracz('Mikołaj',[2]*6,[1]*6,f=1,w=1)},'h':[]}});przyg(t)
    kod=k.evaluate("SY.nowyKod()");k.evaluate("k=>SY.ustaw(k,1)",kod);t.evaluate("k=>SY.ustaw(k,0)",kod)
    # komputer -> Claude przez okno
    k.context.grant_permissions(['clipboard-read','clipboard-write']);k.evaluate("SY.okno()");k.click('#svm summary');k.click('#sywy');k.wait_for_timeout(600);txt=k.evaluate("SY.wydaj()");print('tekst do wklejenia:',len(txt),txt[:12])
    k.screenshot(path='/tmp/c_kom.png')
    c.evaluate("SY.okno()");c.wait_for_timeout(200);c.fill('#syta','bzdury');c.click('#sywc');c.wait_for_timeout(200);ok('zły tekst',"nie są dane" in c.inner_text('#svm .syo'));c.fill('#syta',txt[:200]);c.click('#sywc');c.wait_for_timeout(200);ok('ucięty tekst',"niepełne" in c.inner_text('#svm .syo'),c.inner_text('#svm .syo'))
    c.fill('#syta',txt);c.click('#sywc');c.wait_for_timeout(700);print(c.inner_text('#svm .syo'));c.screenshot(path='/tmp/c_cl.png');a=c.evaluate(KAR);ok('Claude ma partie z komputera',a['p']==2 and a['pl']['kuba']['f']==2,a)
    c.wait_for_timeout(800);c2.evaluate(SYN);ok('drugi Claude też',c2.evaluate(KAR)==a,c2.evaluate(KAR));c2.evaluate("SY.okno()");c2.wait_for_timeout(200);c2.screenshot(path='/tmp/c_cl2.png')
    # Claude -> telefon -> sam trafia na komputer
    tx=c.evaluate("SY.wydaj()");r=t.evaluate("x=>SY.wczytaj(x)",tx);t.wait_for_timeout(900);t.evaluate(SYN);k.evaluate(SYN);ok('z Claude na telefon, a stamtąd samo na komputer',k.evaluate(KAR)==t.evaluate(KAR)==a,(r,k.evaluate(KAR),t.evaluate(KAR),a))
    r=t.evaluate("x=>SY.wczytaj(x)",tx);ok('powtórne wklejenie nic nie psuje',t.evaluate(KAR)==a,r)
    print('lista na komputerze:',k.evaluate("SY.urz().map(x=>x.nm)"));print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
