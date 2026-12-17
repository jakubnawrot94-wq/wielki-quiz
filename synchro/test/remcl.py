# rewanż w grze w Claude: dwie przeglądarki na jednej bazie (atrapa z powiadomieniami o zmianach), bez sieci P2P
from sy1 import *
import time,os,mimetypes
DB={};NR=[0]
def baza(op,k,v=None):
    if op=='set':DB[k]=json.loads(json.dumps(v));NR[0]+=1
    if op=='del':DB.pop(k,None);NR[0]+=1
    if op=='get':return DB.get(k)
    if op=='kol':return [[n[len(k)+1:],x] for n,x in DB.items() if n.startswith(k+'/') and '/' not in n[len(k)+1:]]
    return None
STUB="""(()=>{const uid=%r,S=[];const snap=(p,v)=>({exists:v!=null,id:p.split('/').pop(),data:()=>v==null?undefined:JSON.parse(JSON.stringify(v))});
const sluch=(f,cb)=>{const s={f,cb,l:null};S.push(s);tik(s);return()=>{S.splice(S.indexOf(s),1)}};const tik=async s=>{const v=await s.f(),j=JSON.stringify(v);if(j!==s.l){s.l=j;s.cb(v)}};setInterval(()=>S.forEach(tik),90);
const doc=p=>({get:async()=>snap(p,await dbx('get',p)),set:async v=>{await dbx('set',p,v)},delete:async()=>{await dbx('del',p)},onSnapshot:cb=>sluch(()=>dbx('get',p),v=>cb(snap(p,v)))});
const col=p=>({doc:i=>doc(p+'/'+i),get:async()=>({docs:(await dbx('kol',p)).map(([i,v])=>snap(p+'/'+i,v))}),onSnapshot:cb=>sluch(()=>dbx('kol',p),L=>cb({docs:L.map(([i,v])=>snap(p+'/'+i,v))})),where(){return this},orderBy(){return this},limit(){return this}});
window.claude={use:async n=>n=='db'?{collection:col,doc}:n=='user'?{id:async()=>uid,can:async()=>true}:null}})()"""
def klod(b,uid,w,h):
    cx=b.new_context(viewport=dict(width=w,height=h),has_touch=w<700);cx.expose_function('dbx',baza);cx.add_init_script(STUB%uid)
    def rt(r):
        u=r.request.url
        if u.startswith('https://gra.claudeusercontent.com/'):
            f=u.split('/',3)[3].split('?')[0] or 'index.html';q=tl.G+f if not f.startswith('grafika/') else '/home/claude/wielki-quiz/grafika/artefakt/'+f
            if os.path.isfile(q):return r.fulfill(path=q,content_type=mimetypes.guess_type(q)[0] or 'application/octet-stream')
            return r.fulfill(status=404,body='')
        return r.abort()
    cx.route('**/*',rt);pg=cx.new_page();pg.on('pageerror',lambda e:E.append((uid,str(e)[:250])));pg.goto('https://gra.claudeusercontent.com/index.html');pg.wait_for_timeout(900);return pg
src=open('/home/claude/sync/rem.py',encoding='utf8').read();exec(src[src.index('def final('):src.index('with sync_playwright()')])
with sync_playwright() as p:
    b=tl.chrom(p);a=klod(b,'uA',1300,800);m=klod(b,'uB',390,800);tl.pokoj(a,m);ok('tryb Claude',a.evaluate("!ONL.p2p"));a.wait_for_timeout(500);tl.start(a,a,m);graj([a,m],6);ok('koniec 1',final([a,m]));a.wait_for_timeout(600);g=a.evaluate(GID)
    m.click('#pod .rwz button');a.wait_for_timeout(700);ok('zaproszenie','chce rewanżu' in a.evaluate(RWZ),a.evaluate(RWZ));a.click('#pod .rwz button');ok('rewanż ruszył',nowa([a,m],g));graj([a,m],7);ok('zgodne',tl.zgodne(a,m));ok('koniec 2',final([a,m]));a.wait_for_timeout(600)
    for x in(a,m):ok('policzone raz',x.evaluate("[WD.partie().length,WD.kariera().pl.kuba.f].join()")=='2,2',x.evaluate("[WD.partie().length,WD.kariera().pl.kuba.f].join()"))
    a.click('#pmm');m.wait_for_timeout(1800);ok('drugi widzi wyjście','wyszedł z pokoju' in m.evaluate(RWZ),m.evaluate(RWZ));print(E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
