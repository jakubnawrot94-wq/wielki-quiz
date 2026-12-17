from sy1 import *
import time
T0=int(time.time()*1000)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--disable-features=LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests'])
    rel('czysc')
    k=tl.komputer(b,18832,E=E,nm='kom');t=tl.telefon(b,18832,E=E,nm='tel')
    # komputer: 5 partii z Mikołajem (dane sprzed wersji 3.22), telefon: 2 partie + jedna wspólna z komputerem (online na obu)
    przyg(k,{'wrcareer':{'pl':{'kuba':gracz('Kuba',[10]*6,[7]*6,f=5,w=3,g=3),'mikołaj':gracz('Mikołaj',[10]*6,[6]*6,f=5,w=2,g=3)},'h':[dict(t=T0-1000*i,gid='k%d'%i,q=0,d=600000,win='Kuba' if i%2==0 else 'Mikołaj',pl=[dict(n='Kuba',c='#2f7fd8',w=6,a=12,k=6),dict(n='Mikołaj',c='#2fa86a',w=3,a=12,k=6)]) for i in range(5)]},
        'wrduel':[rek('k%d'%i,T0-1000*i,'Kuba' if i%2==0 else 'Mikołaj') for i in range(5)],'wrduelimp':'1','wrh0':[1,2,3],'wrkp':[dict(n='Ala',ci=2,t=5)],'wrtbl':'plaza','wrsaves':[dict(id='s1',name='Gra z komputera',t=T0-9999,p=[dict(n='Kuba',c='#2f7fd8',w=3,pos=5,gid='zz1')],cur=0)]})
    przyg(t,{'wrcareer':{'pl':{'kuba':gracz('Kuba',[2]*6,[1]*6,f=3,w=1,g=0),'mikołaj':gracz('Mikołaj',[1]*6,[1]*6,f=3,w=2)},'h':[]},'wrduel':[rek('t1',T0-50,'Mikołaj'),rek('t2',T0-60,'Kuba'),rek('k0',T0+20,'Kuba')],'wrduelimp':'1','wrh0':[3,4],'wrh5':[7],'wrtbl':'auto'})
    ok('bez kodu: telefon widzi tylko swoje',t.evaluate(KAR)['pl']['kuba']['f']==3,t.evaluate(KAR));ok('bez kodu nic nie wysłano',rel('')['19201']['req']==0)
    # kod przez okno
    k.evaluate("settings()");k.wait_for_timeout(300);ok('wiersz w ustawieniach',k.evaluate("!!document.querySelector('#setp .syust')"));k.screenshot(path='/tmp/s_ust.png');k.click('#setp .syust .b');k.wait_for_timeout(200);k.screenshot(path='/tmp/s_okno0.png')
    k.click('#synk');k.wait_for_selector('#svm .syk',timeout=20000);kod=k.inner_text('#svm .syk');print('kod',kod);k.wait_for_timeout(300);k.screenshot(path='/tmp/s_okno1.png')
    t.evaluate("SY.okno()");t.fill('#sykod','AAAA-BBBB');t.click('#sypo');ok('za krótki kod',  '12 znak' in t.inner_text('#svm .syo'))
    zl=kod[:-1]+('2' if kod[-1]!='2' else '3');t.fill('#sykod',zl);t.click('#sypo');ok('literówka w kodzie','sprawdź' in t.inner_text('#svm .syo'));t.screenshot(path='/tmp/s_tel0.png')
    t.fill('#sykod',kod.lower().replace('-',' '));t.click('#sypo');t.wait_for_selector('#svm .syk',timeout=20000);t.wait_for_timeout(500);t.screenshot(path='/tmp/s_tel1.png')
    a=t.evaluate(KAR);ok('telefon: partie z komputera',a['p']==7 and a['pl']['kuba']['f']==7 and a['pl']['kuba']['w']==3 and a['pl']['kuba']['a']==72,a)
    print(k.evaluate(SYN));c=k.evaluate(KAR);ok('komputer = telefon',a==c,(a,c))
    ok('motyw z komputera na telefonie',t.evaluate("localStorage.getItem('wrtbl')+TPREF")=='plazaplaza',t.evaluate("localStorage.getItem('wrtbl')"))
    ok('pytania razem',t.evaluate("JSON.stringify([HIST[0].slice().sort(),HIST[5]])")=='[[1,2,3,4],[7]]'==k.evaluate("JSON.stringify([HIST[0].slice().sort(),HIST[5]])"),k.evaluate("JSON.stringify([HIST[0],HIST[5]])"))
    ok('zapis gry na telefonie',t.evaluate("getSaves().map(s=>s.name).join()")=='Gra z komputera');ok('zapamiętany gracz',t.evaluate("kpLoad().some(x=>x.n=='Ala')"))
    s=rel('');print({q:(v['n'],v['wy'],v['na'],v['naj']) for q,v in s.items()})
    for _ in range(3):k.evaluate(SYN);t.evaluate(SYN)
    s2=rel('');ok('bez zmian nic nie jest wysyłane w kółko',s2['19201']['na']==s['19201']['na'] or s2['19201']['na']-s['19201']['na']<9000,(s['19201']['na'],s2['19201']['na']))
    for _ in range(2):k.evaluate(SYN);t.evaluate(SYN)
    ok('spokój',rel('')['19201']['na']==s2['19201']['na'])
    # pojedynki okno
    t.evaluate("document.getElementById('svm').remove();duelStats()");t.wait_for_timeout(300);print(t.inner_text('#pod .dub').replace('\n',' '),'|',t.inner_text('#pod .mut').replace('\n',' '));t.screenshot(path='/tmp/s_poj.png')
    # łączenie graczy na telefonie, cofnięcie na komputerze
    k.evaluate("()=>{const d=JSON.parse(localStorage.getItem('wrcareer'));d.pl['miki']={n:'Miki',a:[1,0,0,0,0,0],c:[1,0,0,0,0,0],tm:0,q:1,b:1,cur:1,g:1,f:1,w:1,last:9,pt:0};localStorage.setItem('wrcareer',JSON.stringify(d));wqVer++;const u=JSON.parse(localStorage.getItem('wrduel'));u.unshift({t:Date.now(),gid:'mk',o:0,q:0,unf:0,win:'Miki',pl:[{n:'Kuba',c:'#111',w:1,A:1,K:0},{n:'Miki',c:'#222',w:6,A:1,K:1}]});localStorage.setItem('wrduel',JSON.stringify(u))}")
    k.evaluate(SYN);t.evaluate(SYN);ok('Miki na telefonie','miki' in t.evaluate(KAR)['pl'],t.evaluate(KAR))
    t.evaluate("careerStats()");t.wait_for_timeout(200);t.click('#crm');t.evaluate("()=>{document.querySelectorAll('.mgl input').forEach(x=>x.checked=/mik/.test(x.value));document.getElementById('mgname').value='Mikołaj'}");t.click('#mgok');t.wait_for_timeout(200)
    a=t.evaluate(KAR);ok('połączono na telefonie',list(sorted(a['pl']))==['kuba','mikołaj'] and a['pl']['mikołaj']['f']==8 and a['pl']['mikołaj']['w']==5 and a['p']==8,a)
    t.wait_for_timeout(2500);k.evaluate(SYN);c=k.evaluate(KAR);ok('połączenie dotarło do komputera',a==c,(a,c));t.evaluate(SYN);ok('i nadal zgodne',t.evaluate(KAR)==k.evaluate(KAR))
    # nowa gra pod starym imieniem po połączeniu liczy się osobno
    k.evaluate("()=>{G={p:[{n:'Miki',c:'#111',w:0,pos:0}],cur:0};stat(G.p[0],0,true);G=null}");k.evaluate(SYN);t.evaluate(SYN);ok('nowe odpowiedzi „Miki” osobno',t.evaluate(KAR)['pl'].get('miki',{}).get('a')==1,t.evaluate(KAR))
    t.evaluate("document.querySelector('#pod')&&document.querySelector('#pod').remove();careerStats()");ok('jest „Cofnij połączenie”',t.evaluate("!!document.getElementById('cru')"));t.click('#cru');t.wait_for_timeout(200);t.evaluate(SYN);k.evaluate(SYN);a=t.evaluate(KAR);ok('cofnięte wszędzie',a==k.evaluate(KAR) and a['pl']['miki']['a']==2 and a['pl']['mikołaj']['f']==7,(a,k.evaluate(KAR)))
    # usunięcie zapisu na telefonie i nowy zapis
    t.evaluate("putSaves([{id:'s2',name:'Z telefonu',t:Date.now(),p:[{n:'Kuba',c:'#111',w:1,pos:1}],cur:0}])");t.evaluate(SYN);k.evaluate(SYN);ok('zapisy: usunięty i nowy',k.evaluate("getSaves().map(s=>s.name).join()")=='Z telefonu',k.evaluate("getSaves().map(s=>s.name).join()"))
    # motyw zmieniony na telefonie
    t.evaluate("setTbl('mars')");t.evaluate(SYN);k.evaluate(SYN);ok('motyw z telefonu na komputerze',k.evaluate("TPREF")=='mars')
    # praca bez internetu
    for q in('19201','19202','19203'):rel('off?v=1&p='+q)
    t.evaluate("()=>{const u=JSON.parse(localStorage.getItem('wrduel'));u.unshift({t:Date.now(),gid:'off1',o:0,q:0,unf:0,win:'Kuba',pl:[{n:'Kuba',c:'#111',w:6,A:1,K:0},{n:'Mikołaj',c:'#222',w:2,A:1,K:1}]});localStorage.setItem('wrduel',JSON.stringify(u));wqVer++}")
    r=t.evaluate(SYN);ok('bez internetu: komunikat, bez awarii',r[0]==False and r[1],r)
    for q in('19201','19202'):rel('off?v=0&p='+q)
    t.evaluate(SYN);k.evaluate(SYN);ok('po powrocie internetu partia dotarła',k.evaluate("WD.partie().some(x=>x.gid=='off1')"))
    rel('off?v=0&p=19203')
    # serwery zgubiły dane
    rel('zgub?p=19201');rel('zgub?p=19202');rel('zgub?p=19203');k.evaluate(SYN,{'pelna':1});s=rel('');ok('komputer odtworzył dane wszystkich urządzeń',len(set(x.split('.')[0] for x in s['19201']['d']))==2,s['19201']['d'])
    # nowe urządzenie (np. nowy telefon) dostaje wszystko
    n=tl.telefon(b,18832,E=E,nm='nowy');przyg(n);n.evaluate("SY.okno()");n.fill('#sykod',kod);n.click('#sypo');n.wait_for_selector('#svm .syk',timeout=20000);n.wait_for_timeout(300);ok('nowe urządzenie widzi całość',n.evaluate(KAR)==k.evaluate(KAR),(n.evaluate(KAR),k.evaluate(KAR)));k.evaluate(SYN);t.evaluate(SYN);ok('3 urządzenia na liście',k.evaluate("SY.urz().length")==2)
    # zły kod = nic
    x=tl.telefon(b,18832,E=E,nm='obcy');przyg(x);x.evaluate("SY.okno()");x.fill('#sykod',x.evaluate("SY.nowyKod()"));x.click('#sypo');x.wait_for_selector('#svm .syk',timeout=20000);x.wait_for_timeout(300);ok('inny kod nie pokazuje cudzych danych',x.evaluate(KAR)['p']==0);print(x.inner_text('#svm p.systan'))
    # czyszczenie
    t.evaluate("WD.wyczysc()");t.evaluate(SYN);k.evaluate(SYN);ok('czyszczenie wszędzie',k.evaluate(KAR)=={'pl':{},'h':0,'p':0}==t.evaluate(KAR),(k.evaluate(KAR),t.evaluate(KAR)))
    n.evaluate(SYN);k.evaluate(SYN);ok('czyszczenie też na trzecim',n.evaluate(KAR)['p']==0==k.evaluate(KAR)['p'])
    k.evaluate("SY.okno()");k.click('#syod');k.click('#syod');k.wait_for_timeout(200);ok('odłączone',k.evaluate("SY.stan().wl")==False)
    print('błędy',E);b.close()
print('WSZYSTKO OK' if all(Z) and not E else 'SĄ BŁĘDY')
