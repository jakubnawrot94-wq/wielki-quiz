# puchar roku: liczy dopiero od 1 stycznia 2027, wynik porównany z niezależnym liczeniem w Pythonie; zegar strony ustawiany
import sys;sys.path.insert(0,'/home/claude/shots');import tl,random,json,datetime as dt
from zoneinfo import ZoneInfo
from playwright.sync_api import sync_playwright
ZL=ZoneInfo('Europe/Warsaw');Z=[];E=[];random.seed(5);i=0
def ok(t,w,*x):Z.append(bool(w));print('OK  ' if w else 'ŹLE ',t,*([] if w else x))
def r(t,win,unf=0):
    global i;i+=1;pl=[]
    for n in('Kuba','Mikołaj'):
        a=[random.randint(2,5) for _ in range(6)];k=[random.randint(1,x) for x in a];pl.append(dict(n=n,c='#2f7fd8' if n=='Kuba' else '#2fa86a',w=6 if n==win else 3,a=a,k=k,A=sum(a),K=sum(k)))
    return dict(t=int(t.timestamp()*1000),gid='r%04d'%i,o=i%2,q=0,unf=unf,win='' if unf else win,d=9e5,pl=pl)
D=[r(dt.datetime(2026,12,d,20,tzinfo=ZL),'Kuba') for d in range(1,18)]
D+=[r(dt.datetime(2026,12,31,23,59,59,tzinfo=ZL),'Kuba'),r(dt.datetime(2027,1,1,0,0,1,tzinfo=ZL),'Mikołaj')]  # granica roku
t=dt.datetime(2027,1,2,19,tzinfo=ZL)
while t.year==2027:D.append(r(t,'Kuba' if random.random()<(.65 if t.month%3 else .3) else 'Mikołaj',unf=random.random()<.06));t+=dt.timedelta(hours=random.randint(20,190))
D+=[r(dt.datetime(2027,12,31,23,59,59,tzinfo=ZL),'Mikołaj'),r(dt.datetime(2028,1,1,0,0,1,tzinfo=ZL),'Kuba')];D28=D.pop()
def licz(rok,do):
    F=sorted([x for x in D+[D28] if not x['unf'] and dt.datetime.fromtimestamp(x['t']/1000,ZL).year==rok and x['t']<=do.timestamp()*1000],key=lambda x:x['t']);w=[0,0];A=[0,0];K=[0,0];m=[[0,0] for _ in range(12)];s=[0,0];c=0;p=-1
    for x in F:
        j=x['win']!='Kuba';j=int(j);w[j]+=1;m[dt.datetime.fromtimestamp(x['t']/1000,ZL).month-1][j]+=1;c=c+1 if p==j else 1;p=j;s[j]=max(s[j],c)
        for q in(0,1):A[q]+=x['pl'][q]['A'];K[q]+=x['pl'][q]['K']
        x['_']=1
    def mlid(mm):
        X=[x for x in F if dt.datetime.fromtimestamp(x['t']/1000,ZL).month==mm+1];a=[sum(x['pl'][q]['A'] for x in X) for q in(0,1)];k=[sum(x['pl'][q]['K'] for x in X) for q in(0,1)];u=m[mm]
        return None if not X else 0 if u[0]>u[1] else 1 if u[1]>u[0] else 0 if k[0]/a[0]>k[1]/a[1] else 1
    zam=12 if do.year>rok else do.month-1;mw=[sum(mlid(q)==j for q in range(zam)) for j in(0,1)]
    return dict(w=w,pr=[f'{int(100*K[q]/A[q]+.5)}%' if A[q] else '–' for q in(0,1)],s=s,m=m,mw=mw)
CZ="()=>{const q=document.querySelector('#pod .rok');const T=[...q.querySelectorAll('.dut tr')].map(x=>[...x.querySelectorAll('td')].map(y=>y.textContent));return{t:q.innerText,w:[...q.querySelectorAll('.szm b')].map(x=>+x.textContent),mw:T[0]&&T[0].map(Number),pr:T[1],s:T[2]&&T[2].map(Number),m:[...q.querySelectorAll('.rkm>div')].map(x=>{const u=[...x.querySelectorAll('u')].map(y=>+y.textContent);return u.length?u:[0,0]}),sc:document.documentElement.scrollWidth<=innerWidth&&q.scrollWidth<=q.clientWidth+1}}"
def strona(b,kiedy,tel=False,dane=None):
    cx=b.new_context(viewport=dict(width=360,height=740) if tel else dict(width=1366,height=900),timezone_id='Europe/Warsaw',**(dict(has_touch=True,is_mobile=True,device_scale_factor=2) if tel else {}))
    cx.clock.install(time=kiedy);cx.route('**/*',lambda q:q.continue_() if q.request.url.startswith('file:') else q.abort());g=cx.new_page();g.on('pageerror',lambda e:E.append(str(e)[:300]));g.goto('file://'+tl.G+'index.html');g.wait_for_timeout(500)
    g.evaluate("o=>{localStorage.setItem('wrduelimp','1');localStorage.setItem('wrtbl','plaza');localStorage.setItem('wrduel',JSON.stringify(o));wqVer=(window.wqVer||0)+1}",sorted([x for x in (D+[D28] if dane is None else dane) if x['t']<=kiedy.timestamp()*1000],key=lambda x:-x['t']));g.evaluate("duelStats()");g.wait_for_timeout(400);return g
def por(n,g,rok,kiedy):
    a=g.evaluate(CZ);o=licz(rok,kiedy);ok(f'{n}: wynik, miesiące, procent, seria i słupki jak w niezależnym liczeniu {o["w"]} {o["mw"]} {o["pr"]} {o["s"]}',all(a[q]==o[q] for q in('w','mw','pr','s','m')),a,o);ok(n+': nic nie wystaje',a['sc']);return a
with sync_playwright() as p:
    b=tl.chrom(p)
    d=dt.datetime(2026,12,17,19,30,tzinfo=ZL);g=strona(b,d);t=g.evaluate(CZ)['t'];print('  ',t.replace('\n',' | '));ok('grudzień 2026: zapowiedź, start za 15 dni','Rok 2027' in t and 'za 15 dni' in t and 'nie liczą' in t,t);ok('miesiąc grudzień 2026 liczy się dalej',g.evaluate("[...document.querySelectorAll('.sez>div:nth-child(2) .szm b')].map(x=>+x.textContent)")==[16,0]);ok('nie ma jeszcze korony w pucharach','👑' not in g.inner_text('.szu'));g.evaluate("document.querySelector('.sez').scrollIntoView({block:'center'})");g.screenshot(path='/tmp/r1.png')
    g=strona(b,dt.datetime(2026,12,31,23,0,tzinfo=ZL));ok('31 grudnia: „już jutro”','już jutro' in g.evaluate(CZ)['t'])
    g=strona(b,dt.datetime(2027,1,1,0,0,0,500000,tzinfo=ZL));t=g.evaluate(CZ)['t'];ok('1 stycznia, przed pierwszą grą: zero, 2026 pominięty','0' in t and 'jeszcze nie graliście' in t and 'jeszcze 365 dni' in t,t)
    d=dt.datetime(2027,8,20,12,tzinfo=ZL);g=strona(b,d);a=por('sierpień 2027',g,2027,d);ok('trwa, 134 dni do końca','jeszcze 134 dni' in a['t'] and 'na razie dla' in a['t'],a['t']);g.evaluate("document.querySelector('.sez').scrollIntoView({block:'center'})");g.screenshot(path='/tmp/r2.png')
    g=strona(b,dt.datetime(2027,12,31,23,50,0,0,tzinfo=ZL));ok('31 grudnia 2027: ostatni dzień','ostatni dzień' in g.evaluate(CZ)['t'])
    d=dt.datetime(2028,1,1,0,0,0,200000,tzinfo=ZL);g=strona(b,d);a=por('Nowy Rok 2028, jeszcze bez gry',g,2027,d);ok('od razu widać podsumowanie 2027 i mistrza','Mistrz roku: ' in a['t'] and 'zakończony' in a['t'],a['t']);o=licz(2027,d);m='Kuba' if o['w'][0]>o['w'][1] else 'Mikołaj';H=g.inner_text('#pod');ok(f'historia mistrzów: Rok 2027 {m}',f'👑 Rok 2027\t{m}\t{o["w"][0]} : {o["w"][1]}' in H);ok('korona w pucharach',g.evaluate("[...document.querySelectorAll('.szu div')].map(x=>x.innerText.split('👑')[1].trim())")==(['1','0'] if m=='Kuba' else ['0','1']))
    g.evaluate("document.querySelector('[data-r=\"2028\"]').click()");ok('przełącznik na 2028','jeszcze nie graliście' in g.evaluate(CZ)['t'])
    d=dt.datetime(2028,2,10,12,tzinfo=ZL);g=strona(b,d,tel=True);a=por('telefon, luty 2028, rok 2028',g,2028,d);g.evaluate("document.querySelector('[data-r=\"2027\"]').click()");por('telefon, powrót do 2027',g,2027,d);g.evaluate("document.querySelector('.rok').scrollIntoView({block:'center'})");g.wait_for_timeout(200);g.screenshot(path='/tmp/r3.png')
    # remis rozstrzyga procent dobrych odpowiedzi
    R=[r(dt.datetime(2027,3,1,20,tzinfo=ZL),'Kuba'),r(dt.datetime(2027,3,2,20,tzinfo=ZL),'Mikołaj')]
    for x in R:x['pl'][0].update(A=20,K=10);x['pl'][1].update(A=20,K=15)
    d=dt.datetime(2027,3,5,tzinfo=ZL);g=strona(b,d,dane=R);t=g.evaluate(CZ)['t'];ok('remis 1:1 rozstrzyga lepszy procent','na razie dla: Mikołaj' in t,t)
    # dużo gier: rok nie zostaje ucięty
    N=[r(dt.datetime(2027,1,1,10,tzinfo=ZL)+dt.timedelta(hours=3*j),'Kuba' if j%2 else 'Mikołaj') for j in range(2500)];d=dt.datetime(2027,12,30,tzinfo=ZL);g=strona(b,d,dane=N);g.evaluate("()=>{document.getElementById('pod').remove();start(2)}");g.wait_for_timeout(300);g.evaluate("()=>{[...document.querySelectorAll('#setup .prow')].forEach((r,i)=>{const q=[...r.querySelectorAll('.sw')].filter(x=>!x.disabled);q[i]&&q[i].click()});NM[0]='Kuba';NM[1]='Mikołaj';go(2);G.p[0].n='Kuba';G.p[1].n='Mikołaj';stat(G.p[0],0,true);stat(G.p[1],0,true);G.p[0].w=63;G.cur=0;podium(0)}");g.wait_for_timeout(700);x=g.evaluate("()=>{document.getElementById('pod').remove();const a=performance.now();duelStats();const c=performance.now()-a;return[[...document.querySelectorAll('.rok .szm b')].map(x=>+x.textContent),Math.round(c),JSON.parse(localStorage.getItem('wrduel')).length]}");ok('2501 pojedynków w roku: nic nie ginie po kolejnej grze',x[0]==[1251,1250] and x[2]==2501,x);print('   otwarcie okna ms',x[1])
    print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
