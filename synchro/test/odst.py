# odstęp 5 ukończonych partii online między wystąpieniami pytania
from sy1 import *
import time
SYM="""(o)=>{Q.forEach((L,c)=>{L.length=o.n;HIST[c]=[]});localStorage.setItem('wronq','[]');
 const G1=[];const LOG=[];for(let g=1;g<=o.gier;g++){ONL={uid:'ja',pl:[{id:'ja'},{id:'on',pq:''}],me:0};G={p:[{n:'Kuba',c:'#111',w:0,pos:0,gid:'p'+g,t0:1e6*g},{n:'Mikołaj',c:'#222',w:0,pos:0}],cur:0};
  const T=[];for(let i=0;i<o.pyt;i++){const c=i%6;T.push(uqK(c,nextQ(c)))}LOG.push(T);const unf=(o.unf||[]).includes(g);if(!unf)WQO.notuj(1);G1.push(unf?0:1)}
 const ost={};let min=99,wr=0,wew=0;const odst={};LOG.forEach((T,g)=>{if(new Set(T).size!=T.length)wew++;T.forEach(k=>{if(k in ost){let d=0;for(let j=ost[k]+1;j<g;j++)d+=G1[j];odst[d]=(odst[d]||0)+1;min=Math.min(min,d);wr++}ost[k]=g})});
 ONL=null;G=null;return {min,powtorek:wr,wTejSamej:wew,odst,wpisow:WQO.lista().length,bajtow:localStorage.getItem('wronq').length}}"""
with sync_playwright() as p:
    b=tl.chrom(p);k=tl.komputer(b,18832,E=E,nm='kom')
    r=k.evaluate(SYM,dict(n=100,gier=40,pyt=60));print(r);ok('40 partii: między powtórkami zawsze co najmniej 5 partii, a po 5 pytania naprawdę wracają',r['min']==5 and r['powtorek']>100 and r['wTejSamej']==0,r)
    k.reload();k.wait_for_timeout(900);r=k.evaluate(SYM,dict(n=100,gier=40,pyt=48,unf=[3,4,9,15,16,17,28]));print(r);ok('partie przerwane nie skracają odstępu',r['min']>=5 and r['wTejSamej']==0,r)
    k.reload();k.wait_for_timeout(900);r=k.evaluate(SYM,dict(n=8,gier=12,pyt=48));ok('za mała pula: gra się nie zacina, bez powtórek w partii',r['wTejSamej']==0,r)
    k.reload();k.wait_for_timeout(900);k.evaluate("()=>{HIST.forEach((H,c)=>HIST[c]=[...Array(60).keys()]);localStorage.removeItem('wronq')}");
    k.evaluate("()=>{HIST.forEach((H,c)=>localStorage.setItem('wrh'+c,JSON.stringify(H)))}");k.wait_for_timeout(200);k.reload();k.wait_for_timeout(900)
    ok('start: ostatnio widziane pytania są już odłożone',k.evaluate("WQO.moje().length/5")==240 and k.evaluate("WQO.lista().length")==1,k.evaluate("WQO.moje().length/5"))
    ok('gra na jednym urządzeniu: najpierw niewidziane, jak dotąd',k.evaluate("()=>{G={p:[{n:'A',gid:'l1',t0:5}],cur:0};let z=0;for(let i=0;i<200;i++)if(nextQ(1)<60)z++;G=null;return z}")==0)
    # prawdziwe partie online: telefon z małą pulą, dwie gry pod rząd, historia rywala
    [tl.tryb(x,'ok') for x in(19001,19002)]
    t=tl.telefon(b,19001,E=E,nm='tel');m=tl.komputer(b,19002,E=E,nm='miko');WSZ=[]
    MALO="()=>{Q.forEach((L,c)=>{L.length=45;HIST[c]=HIST[c].filter(i=>i<45)});window.__z=[];const s=window.sync;window.sync=function(ph){if(ph&&ph.t=='ask')__z.push(ph.c+':'+ph.q+'|'+(ph.img||''));return s.apply(this,arguments)}}"
    przyg(t,{'wronq':[]});przyg(m,{'wronq':m.evaluate("()=>[{g:'zania',t:Date.now()-9e5,o:1,f:1,q:[...Array(20).keys()].map(i=>uqK(1,i)).join('')}]")})
    ok('lista Mikołaja przygotowana',m.evaluate("WQO.moje().length/5")==20,m.evaluate("WQO.lista()"))
    zania=set(m.evaluate("[...Array(20).keys()].map(i=>'1:'+Q[1][i][0]+'|'+(Q[1][i].img||''))"))
    for nr in(1,2,3):
        for x in(t,m):x.wait_for_timeout(250);x.reload();x.wait_for_timeout(1300);x.evaluate(MALO)
        tl.pokoj(t,m);tl.start(t,t,m);t0=time.time()
        while time.time()-t0<38:
            for x in(t,m):tl.krok(x,.5)
            t.wait_for_timeout(110)
        t1=time.time();zr=0
        while time.time()-t1<60 and not t.evaluate("!!G.rec"):
            for x in(t,m):
                if not zr and x.evaluate("()=>{if(G.cur===ONL.me&&/Rzuć kostką/.test(document.getElementById('act').textContent)&&!document.getElementById('qov')){G.p[G.cur].w=63;ask(2,'final');return 1}return 0}"):zr=1
                tl.krok(x,1)
            t.wait_for_timeout(250)
        t.wait_for_timeout(1500);W=t.evaluate("__z")+m.evaluate("__z");WSZ.append(W);print('partia',nr,'pytań',len(W),'lista telefonu',t.evaluate("WQO.lista().map(e=>[e.q.length/5,e.f])"),'lista Mikołaja',m.evaluate("WQO.lista().map(e=>[e.q.length/5,e.f])"))
    R=sum(WSZ,[]);ok('3 partie online pod rząd: ani jednej powtórki u żadnego z graczy',len(set(R))==len(R)>=30,[x for x in set(R) if R.count(x)>1]);ok('pytania z innej gry Mikołaja też odłożone',not zania&set(R),zania&set(R));ok('obie strony pamiętają te same partie',t.evaluate("WQO.lista().filter(e=>e.f).length")==3)
    print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
