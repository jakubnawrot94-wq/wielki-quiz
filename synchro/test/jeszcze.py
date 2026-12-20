# po wygranej: samemu „Zagraj jeszcze raz” (bez „Nowa gra”, bo to było to samo), przy 2+ graczach na jednym urządzeniu „Rewanż”; oba przyciski zaczynają nową partię z tymi samymi graczami
import sys;sys.path.insert(0,'/home/claude/shots');import tl
from playwright.sync_api import sync_playwright
Z=[]
def ok(t,w,*x):Z.append(bool(w));print('OK  ' if w else 'ŹLE ',t,*([] if w else x))
with sync_playwright() as p:
    b=tl.chrom(p);E=[]
    for nm,mk in(('komputer',lambda:tl.komputer(b,18832,E=E,nm='k')),('telefon',lambda:tl.telefon(b,18832,E=E,nm='t'))):
        for n in(1,2,3):
            for skad in('okno','panel'):
                g=mk();g.evaluate("n=>start(n)",n);g.wait_for_timeout(200);g.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()})}");g.evaluate("n=>go(n)",n);g.wait_for_timeout(500);g.evaluate("()=>{turn()}");g.wait_for_timeout(400);im=g.evaluate("G.p.map(p=>p.n).join()");gid=g.evaluate("G.p[0].gid||''")
                g.evaluate("()=>{G.p[G.cur].w=63;win()}");g.wait_for_timeout(1500);tx=g.inner_text('#pod #prm').strip();pn=g.evaluate("[...document.querySelectorAll('#act button')][0].textContent.trim()");cz='Rewanż' if n>1 else 'Zagraj jeszcze raz'
                ok(f'{nm}, graczy {n}: okno „{cz}”',tx.endswith(cz),tx);ok(f'{nm}, graczy {n}: panel „{cz}”',pn.endswith(cz),pn);ok('słowo „rewanż” tylko przy 2+ graczach',('rewan' in g.evaluate("document.getElementById('pod').innerText+document.getElementById('act').innerText").lower())==(n>1))
                oz,pz=g.evaluate("['#pod .qa button','#act button'].map(s=>[...document.querySelectorAll(s)].map(b=>b.textContent.replace(/[^a-ząćęłńóśźż ]/gi,'').trim()))");ng=['Nowa gra'] if n>1 else []
                ok('przyciski w oknie: '+', '.join(oz),[x for x in oz if x!='Statystyki partii']==[cz]+ng+['Menu główne','Zamknij'],oz);ok('przyciski w panelu: '+', '.join(pz),pz==[cz,'Statystyki partii']+ng+['Menu główne'],pz)
                if skad=='okno' and n==1:g.screenshot(path=f'/tmp/j_{nm}.png')
                g.evaluate("s=>{s=='okno'?document.getElementById('prm').click():(document.getElementById('pod').remove(),document.querySelector('#act button').click())}",skad);g.wait_for_timeout(2600)
                r=g.evaluate("()=>({n:G&&G.p.map(p=>p.n).join(),w:G&&G.p.map(p=>p.w).join(),g:G&&G.p[0].gid||'',t:(document.getElementById('toast')||{}).textContent||'',i:document.body.classList.contains('ingame')})");ok(f'nowa partia ({skad}), ci sami gracze, czysty stan',r['i'] and r['n']==im and set(r['w'].split(','))=={'0'} and r['g']!=gid,r);ok('dymek: '+r['t'],('Rewanż' in r['t'])==(n>1) and r['t'],r['t']);g.context.close()
    print(E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
