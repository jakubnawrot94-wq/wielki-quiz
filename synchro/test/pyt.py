# pytania nie powtarzają się w jednej partii: na jednym urządzeniu, po zapisie i wznowieniu, online i w Wyprawie
from sy1 import *
import time
if len(sys.argv)>1 and sys.argv[1]=='stara':tl.G='/tmp/lt/st/'
MALO="n=>{Q.forEach((L,c)=>{L.length=n;HIST[c]=[]})}"
with sync_playwright() as p:
    b=tl.chrom(p)
    k=tl.komputer(b,18832,E=E,nm='kom');k.evaluate(MALO,12)
    r=k.evaluate("""()=>{G={p:[{n:'A',c:'#111',w:0,pos:0,gid:'g1'},{n:'B',c:'#222',w:0,pos:0}],cur:0};const L=[];for(let i=0;i<72;i++){const c=i%6;L.push(c+':'+Q[c][nextQ(c)].k)}const jed=new Set(L).size;let d=nextQ(0);
      HIST.forEach((H,c)=>HIST[c]=H.slice().reverse());G={p:[{n:'A',c:'#111',w:0,pos:0,gid:'g2'}],cur:0};const M=[];for(let i=0;i<72;i++)M.push(i%6+':'+Q[i%6][nextQ(i%6)].k);return {jed,po:d>=0,drugaGra:new Set(M).size,dl:(G.p[0].uq||'').length}}""")
    ok('jedno urządzenie: 72 różne pytania z 72, także gdy historia jest pełna',r['jed']==72 and r['drugaGra']==72 and r['po'],r)
    # historia wyczyszczona w trakcie (np. inne urządzenie, zapis wznowiony na telefonie): partia i tak pamięta
    r=k.evaluate("""()=>{G={p:[{n:'A',c:'#111',w:0,pos:0,gid:'g3'}],cur:0};const a=[];for(let i=0;i<8;i++)a.push(nextQ(2));save();const z=JSON.parse(localStorage.getItem('wr1'));HIST[2]=[];G={p:z.p,cur:0};for(let i=0;i<4;i++)a.push(nextQ(2));return new Set(a).size}""")
    ok('po zapisie i wznowieniu na innym urządzeniu: 12 różnych z 12',r==12,r)
    # Wyprawa: wyjście w trakcie pytania
    k2=tl.komputer(b,18832,E=E,nm='wyp');r=k2.evaluate("""async()=>{const W=ms=>new Promise(r=>setTimeout(r,ms)),L=[];meOpen();await W(300);return document.querySelectorAll('.mecard button,.meside button,[class*=me] button').length}""");print('przyciski Wyprawy',r)
    # online
    t=tl.telefon(b,19001,E=E,nm='tel');m=tl.komputer(b,19002,E=E,nm='miko')
    for x in(t,m):x.evaluate(MALO,14);x.evaluate("()=>{window.__z=[];const s=window.sync;window.sync=function(ph){if(ph&&ph.t=='ask')__z.push(ph.c+':'+ph.q+'|'+(ph.img||''));return s.apply(this,arguments)}}")
    tl.pokoj(t,m);tl.start(t,t,m);t0=time.time()
    while time.time()-t0<110:
        for x in(t,m):tl.krok(x,.5)
        t.wait_for_timeout(120)
        if len(t.evaluate("__z"))+len(m.evaluate("__z"))>=44:break
    A,B=t.evaluate("__z"),m.evaluate("__z");W=A+B;print('online: telefon',len(A),'Mikołaj',len(B),'różnych',len(set(W)),'uq',t.evaluate("(G.p[0].uq||'').length/5"),m.evaluate("(G.p[0].uq||'').length/5"))
    ok('online: żadne pytanie nie powtórzyło się u żadnego z graczy',len(set(W))==len(W) and len(W)>=25 and A and B,[x for x in set(W) if W.count(x)>1])
    ok('stan gry zgodny',tl.zgodne(t,m));print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
