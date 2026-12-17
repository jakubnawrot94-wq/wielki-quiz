# jak daleko środek pionka leży od środka pola (w pikselach ekranu i w % szerokości pola), dla wszystkich pól, pochyleń i motywów
from sy1 import *
JS="""()=>{const P=document.getElementById('pawns'),B=document.getElementById('bd');const W=[];const s=e=>{const r=e.getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2,r.width,r.height]};
 board(new Set(N.map((_,i)=>i)));const H={};document.querySelectorAll('#bd .hl').forEach(e=>H[+e.dataset.i]=s(e));
 for(let i=0;i<N.length;i++){if(!H[i])continue;G.p[0].pos=i;G.p.slice(1).forEach(p=>p.pos=(i+20)%N.length);board();const e=document.getElementById('pw0');e.style.transition='none';document.querySelectorAll('.pw').forEach(x=>x.style.transition='none');const b=s(e.querySelector('.pb')),o=e.getBoundingClientRect();const bok=b[3]*4/34/2;W.push([i,b[0]-H[i][0],b[1]+bok-H[i][1],o.left-H[i][0],o.top-H[i][1],H[i][2],b[2]])}
 return {W,tag:document.querySelector('#bd .hl')?1:0,pw:[P.clientWidth,P.clientHeight],bd:[B.clientWidth,B.clientHeight],hl:Object.keys(H).length,st:getComputedStyle(document.getElementById('stage')).transform.slice(0,60)}}"""
def gra(k,n=2):
    k.evaluate("n=>start(n)",n);k.wait_for_timeout(300);k.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()})}");k.evaluate("n=>go(n)",n);k.wait_for_timeout(300);k.evaluate("()=>{G.cur=0;turn()}");k.wait_for_timeout(2500)
def opis(nm,r):
    W=r['W'];ax=[abs(w[1]) for w in W];ay=[abs(w[2]) for w in W];sx=sum(w[1] for w in W)/len(W);sy=sum(w[2] for w in W)/len(W);z=max(W,key=lambda w:abs(w[1])+abs(w[2]));print(f"{nm:26} śr. przesunięcie x {sx:+.1f} y {sy:+.1f} px | najgorsze pole {z[0]}: x {z[1]:+.1f} y {z[2]:+.1f} | sama pozycja (bez wysokości) x {max(abs(w[3]) for w in W):.1f} y {max(abs(w[4]) for w in W):.1f} | pole {z[5]:.0f} pionek {z[6]:.0f} px",r['pw'],r['bd'],r['hl']);return max(max(ax),max(ay))
if len(sys.argv)>1 and sys.argv[1]=='stara':tl.G='/tmp/lt/st3/'
if __name__=='__main__':
    with sync_playwright() as p:
        b=tl.chrom(p)
        for mot in('kosmos','plaza'):
            k=tl.komputer(b,18832,E=E,nm='kom');k.set_viewport_size(dict(width=1600,height=900));k.evaluate("m=>setTbl(m)",mot);gra(k)
            for tlt in(0,20,38,55):
                k.evaluate("t=>{const e=document.getElementById('tilt')||document.querySelector('[id*=tilt]');localStorage.setItem('wrtilt',t);document.documentElement.style.setProperty('--tx',t+'deg');const s=document.getElementById('stage');s.style.setProperty('--tx',t+'deg')}",tlt);k.wait_for_timeout(1100);opis(f'{mot} pochylenie {tlt}',k.evaluate(JS))
            k.context.close()
        t=tl.telefon(b,18832,E=E,nm='tel');gra(t);opis('telefon',t.evaluate(JS));print(E);b.close()
