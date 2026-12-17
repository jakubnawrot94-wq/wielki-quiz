# sezony i odznaki: wynik gry porównany z niezależnym liczeniem; zgodność między urządzeniami
from sy1 import *
import time,datetime as dt
random.seed(11);ZL=dt.timezone(dt.timedelta(hours=1))
def r(i,t,win,q=0,o=1,unf=0,wl=3,blad=1,A=24):
    x=dict(t=int(t*1000),gid='s%03d'%i,o=o,q=q,unf=unf,win='' if unf else win,d=1500000,pl=[])
    for n in('Kuba','Mikołaj'):
        a=[A//6]*6;k=[A//6 if (n==win and not blad) else A//6-1 for _ in range(6)];x['pl'].append(dict(n=n,c='#2f7fd8' if n=='Kuba' else '#2fa86a',w=6 if n==win else wl,a=a,k=k,A=sum(a),K=sum(k),b=4))
    return x
D=[];i=0
for rok,m,n,p in((2026,9,6,.5),(2026,10,14,.7),(2026,11,17,.35)):
    for j in range(n):
        D.append(r(i,dt.datetime(rok,m,1+(j*27)//n,18,j,tzinfo=ZL).timestamp(),'Kuba' if random.random()<p else 'Mikołaj'));i+=1
# remis w sierpniu 2026 i przerwana partia
for w in('Kuba','Mikołaj'):D.insert(0,r(90+i,dt.datetime(2026,8,5 if w=='Kuba' else 6,20,tzinfo=ZL).timestamp(),w));i+=1
D.append(r(200,dt.datetime(2026,11,28,20,tzinfo=ZL).timestamp(),'Kuba',unf=1))
D.append(r(201,dt.datetime(2026,12,2,1,30,tzinfo=ZL).timestamp(),'Kuba',blad=0,wl=0,q=1));D.append(r(202,dt.datetime(2026,12,3,20,tzinfo=ZL).timestamp(),'Kuba',wl=6));D.append(r(203,dt.datetime(2026,12,4,20,tzinfo=ZL).timestamp(),'Kuba'))
F=sorted([x for x in D if not x['unf']],key=lambda x:x['t'])
# niezależne liczenie
S=[];c=[0,0];M={}
for x in F:
    j=0 if x['win']=='Kuba' else 1;c[j]+=1
    if c[j]==10:S.append((c[0],c[1],x['win']));c=[0,0]
    d=dt.datetime.fromtimestamp(x['t']/1000,ZL);M.setdefault((d.year,d.month),[0,0])[j]+=1
mies={k:(v,'Kuba' if v[0]>v[1] else 'Mikołaj' if v[1]>v[0] else 'remis') for k,v in M.items()}
wr=lambda n:max((len(g) for g in ''.join('1' if x['win']==n else '0' for x in F).split('0')),default=0)
print('Python: serie',S,'trwa',c,'miesiące',mies,'najdłużej z rzędu',wr('Kuba'),wr('Mikołaj'))
with sync_playwright() as p:
    b=tl.chrom(p);rel('czysc')
    ctx=b.new_context(viewport=dict(width=1366,height=900),timezone_id='Europe/Warsaw');ctx.route('**/*',lambda q:q.continue_() if q.request.url.startswith(('file:','http://127','ws://127')) else q.abort());k=ctx.new_page();k.on('pageerror',lambda e:E.append(str(e)[:300]));k.goto('file://'+tl.G+'index.html');k.wait_for_timeout(700)
    KAR0={'pl':{n.lower():dict(n=n,a=[60]*6,c=[c0]*6,tm=0,q=0,b=bb,cur=0,g=0,f=len(F),w=sum(x['win']==n for x in F),last=1,pt=9) for n,c0,bb in(('Kuba',51,12),('Mikołaj',40,21))},'h':[]}
    k.evaluate("o=>{for(const q in o)localStorage.setItem(q,typeof o[q]=='string'?o[q]:JSON.stringify(o[q]))}",{'wrduel':D,'wrduelimp':'1','wrcareer':KAR0,'wrsyn':SERW,'wrtbl':'plaza'});k.wait_for_timeout(300);k.reload();k.wait_for_timeout(900)
    k.evaluate("duelStats()");k.wait_for_timeout(500);T=k.inner_text('#pod');k.screenshot(path='/tmp/z_poj.png')
    H=[l for l in T.split('\n') if 'Seria ' in l and '\t' in l or '2026\t' in l];print('\n'.join(H))
    for n,(a1,b1,w) in enumerate(S,1):ok(f'seria {n}: {a1}:{b1} {w}',any(f'Seria {n}\t{w}\t{a1} : {b1}' in l for l in H))
    MI={8:'Sierpień',9:'Wrzesień',10:'Październik',11:'Listopad'}
    for (y,m),(v,w) in mies.items():
        if m<12:ok(f'{MI[m]} {v} {w}',any(f'{MI[m]} {y}\t{w}\t{v[0]} : {v[1]}' in l for l in H),H)
    pas=k.evaluate("[...document.querySelectorAll('.szp b')].map(x=>+x.textContent)");ok('trwająca seria',pas==c,(pas,c));ok('bieżący miesiąc',k.evaluate("[...document.querySelectorAll('.szm b')].map(x=>+x.textContent)")==M[(2026,12)])
    ok('puchary',k.evaluate("[...document.querySelectorAll('.szu div')].map(x=>x.innerText.replace(/\\s+/g,' '))")==[f"{n} 🥇 {sum(s[2]==n for s in S)} 🏆 {sum(w==n for (q,(v,w)) in mies.items() if q[1]<12)}" for n in('Kuba','Mikołaj')],k.evaluate("[...document.querySelectorAll('.szu div')].map(x=>x.innerText)"))
    OD="k=>Object.fromEntries(ODZ.lista(k).map(x=>[x.id,x.ma?1:0]))";o=k.evaluate(OD,'kuba');q=k.evaluate(OD,'mikołaj');print('Kuba',[a for a in o if o[a]],'Mikołaj',[a for a in q if q[a]])
    W={n:sum(x['win']==n for x in F) for n in('Kuba','Mikołaj')}
    for n,z in(('Kuba',o),('Mikołaj',q)):
        dob=sum(sum(y['k']) for x in D for y in x['pl'] if y['n']==n);kar=6*(51 if n=='Kuba' else 40);K=max(dob,kar);kat=max(dob//6,51 if n=='Kuba' else 40)
        ocz=dict(s5=1,s10=1,s20=int(n=='Mikołaj'),bez=int(n=='Kuba'),snaj=0 if n=='Mikołaj' else 1,zero=int(n=='Kuba'),wlos=int(n=='Kuba'),blysk=int(n=='Kuba'),noc=1,mar=0,w1=1,w10=int(W[n]>=10),w50=0,wr3=int(wr(n)>=3),wr5=int(wr(n)>=5),onl=int(W[n]>=10),ser=int(any(s[2]==n for s in S)),mie=int(any(w==n for (q_,(v,w)) in mies.items() if q_[1]<12)),k100=1,k500=int(K>=500),k2000=0,omni=int(kat>=50),g10=1,g50=int(len(F)>=50),g100=0,**{f'c{j}':int(kat>=50) for j in range(6)})
        ok('odznaki '+n,ocz==z,{a:(ocz[a],z[a]) for a in ocz if ocz[a]!=z.get(a)})
    k.evaluate("document.getElementById('pod').remove();careerStats()");k.wait_for_timeout(400);k.screenshot(path='/tmp/z_sta.png');k.click('#odw');k.wait_for_timeout(200);ok('wszystkie odznaki na liście',k.evaluate("document.querySelectorAll('.odk').length")==31)
    k.evaluate("document.getElementById('pod').remove()")
    # po partii: koniec serii i nowa odznaka; ta sama wiedza na telefonie
    c2=10-max(c);nn='Kuba' if c[0]>=c[1] else 'Mikołaj'
    k.evaluate("([n,l])=>{const u=JSON.parse(localStorage.getItem('wrduel'));for(let i=0;i<l;i++)u.unshift({t:Date.now()-9e5+i*1000,gid:'x'+i,o:0,q:0,unf:0,win:n,pl:['Kuba','Mikołaj'].map(m=>({n:m,c:'#2f7fd8',w:m==n?6:2,A:20,K:12}))});localStorage.setItem('wrduel',JSON.stringify(u));wqVer=(window.wqVer||0)+1}",[nn,c2-1])
    k.evaluate("()=>{start(2)}");k.wait_for_timeout(300);k.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()});NM[0]='Kuba';NM[1]='Mikołaj';go(2);G.p[0].n='Kuba';G.p[1].n='Mikołaj'}");k.wait_for_timeout(400)
    k.evaluate("n=>{const i=G.p.findIndex(p=>p.n==n);for(let j=0;j<7;j++)stat(G.p[i],j%6,true);stat(G.p[1-i],0,false);G.p[i].w=63;G.cur=i;podium(i)}",nn);k.wait_for_timeout(900);print(k.inner_text('#pod .szw').replace('\n',' '),'|',(k.evaluate("(document.querySelector('#pod .odn')||{}).innerText")or'').replace('\n',' '));ok('koniec serii ogłoszony',f'wygrywa serię {len(S)+1}' in k.inner_text('#pod .szw'));k.screenshot(path='/tmp/z_pod.png')
    ok('rewanż na jednym urządzeniu nadal jest',k.evaluate("!!document.getElementById('prm')"))
    kod=k.evaluate("SY.nowyKod()");k.evaluate("k=>SY.ustaw(k,1)",kod);t=tl.telefon(b,18832,E=E,nm='tel');przyg(t);t.evaluate("k=>SY.ustaw(k,0)",kod);ok('telefon: te same odznaki',t.evaluate(OD,'kuba')==k.evaluate(OD,'kuba') and t.evaluate(OD,'mikołaj')==k.evaluate(OD,'mikołaj'));t.evaluate("duelStats()");t.wait_for_timeout(500);t.evaluate("document.querySelector('#pod .sez').scrollIntoView()");t.wait_for_timeout(200);t.screenshot(path='/tmp/z_tel1.png');t.evaluate("document.getElementById('pod').remove();careerStats()");t.wait_for_timeout(300);t.evaluate("document.querySelector('#pod .odz').scrollIntoView()");t.wait_for_timeout(200);t.screenshot(path='/tmp/z_tel2.png')
    print('czas liczenia odznak ms',t.evaluate("()=>{const a=performance.now();ODZ.lista('kuba');return Math.round(performance.now()-a)}"));print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
