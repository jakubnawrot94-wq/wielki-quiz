from wt import *
import sys,collections
with sync_playwright() as p:
    b=chrom(p);k=komputer(b);zad=[];N=k.evaluate("WYP.MES.map(m=>m.n)")
    # cała wyprawa bez błędów, z jednym nieudanym etapem po drodze
    for e in range(9):
        if e==3:
            zad+=etap(k,3);ok('nieudana Moria zabiera serce',k.evaluate("WYP.stan().S.lv")==2 and 'nie tym razem' in k.inner_text('.wyn h2'),k.inner_text('.wyn'));k.screenshot(path='/tmp/z1.png');k.click('#na')
        zad+=etap(k,1 if e in(1,8) else 0);k.wait_for_timeout(900)
        if e<8:
            t=k.inner_text('.wyn h2');ok(f'etap {e+1} {N[e]} zaliczony',N[e] in t and 'zaliczony' in t,t);
            if e==1:k.screenshot(path='/tmp/z2.png')
            k.click('#na');k.wait_for_timeout(900);k.screenshot(path=f'/tmp/m{e+1}.png')
    ok('koniec: Pierścień zniszczony','zniszczony' in k.inner_text('.wyn h2'));ok('wynik 25 z 27 gwiazdek','25 z 27' in k.inner_text('.wyn'),k.inner_text('.wyn'));k.wait_for_timeout(800);k.screenshot(path='/tmp/z3.png')
    print(collections.Counter(TYPY));ok('są wszystkie rodzaje zadań',set(TYPY)>={'w','pf','kto','kol','par'},set(TYPY));ok('pytania bez powtórek',len(zad)==len(set(zad)),len(zad),len(set(zad)));n1=set(zad)
    k.click('#mp');k.wait_for_timeout(500);ok('mapa pokazuje rekord','25 z 27' in k.inner_text('.pan') and 'ukończona' in k.inner_text('.pan'),k.inner_text('.pan'))
    # druga wyprawa: pytania inne niż w pierwszej, trzy porażki = koniec
    w=[]
    for e in range(3):w+=etap(k,3);k.wait_for_timeout(300);(k.click('#na') if e<2 else None)
    ok('trzy porażki kończą wyprawę','przerwana' in k.inner_text('.wyn h2'));k.screenshot(path='/tmp/z4.png');ok('druga wyprawa: żadne pytanie z pierwszej nie wróciło',not(set(w)&n1),set(w)&n1);k.click('#na');k.wait_for_timeout(300);ok('nowa wyprawa od Shire','Etap 1 z 9' in k.inner_text('.pan'))
    # czas i klawiatura
    k.click('#go');k.wait_for_selector('#start');k.keyboard.press('Enter');k.wait_for_selector('#qov .o');k.keyboard.press('b');k.wait_for_selector('#dalej');ok('klawisz B wybiera odpowiedź',k.evaluate("document.querySelectorAll('#qov .o')[1].className").split()[-1] in('good','bad'));k.keyboard.press('Enter');k.wait_for_timeout(700);ok('Enter: następne pytanie',k.evaluate('WYP.stan().R.i')==1);k.evaluate('WYP.stan().R.plan[1]={}');k.evaluate('WYP.stan().S.po=[1,1,2]');k.evaluate("document.querySelector('[data-p=\"2\"]').click()");k.wait_for_timeout(900);ok('pomoc: inne pytanie',k.evaluate('WYP.stan().S.po')==[1,1,1] and k.evaluate('WYP.stan().R.i')==1)
    k.click('[data-p="0"]');ok('pomoc: dwie odpowiedzi mniej',k.evaluate("document.querySelectorAll('#qov .o.nie').length")==2 and k.evaluate('WYP.stan().S.po')==[0,1,1]);t1=int(k.inner_text('.tmr span'));k.click('[data-p="1"]');k.wait_for_timeout(250);ok('pomoc: 15 sekund więcej',int(k.inner_text('.tmr span'))>=t1+13,t1,k.inner_text('.tmr span'))
    k.wait_for_function("!!document.querySelector('.hurry')",timeout=36000);ok('ostatnie 5 s: zegar czerwienieje',True);k.wait_for_selector('#dalej',timeout=9000);ok('po czasie odpowiedź przepada','Czas minął' in k.inner_text('.res'),k.inner_text('.res'))
    k.click('#wroc');k.wait_for_timeout(200);ok('powrót na mapę pyta o potwierdzenie',k.evaluate("WYP.stan().widok")=='gra' and 'jeszcze raz' in k.inner_text('#toast'));k.click('#wroc');k.wait_for_timeout(300);ok('drugi klik: mapa, serca bez zmian',k.evaluate("WYP.stan().widok")=='mapa' and k.evaluate("WYP.stan().S.lv")==3 and not k.query_selector('#qov'))
    ok('muzyka: '+str(k.evaluate("DZW.stan().cur")),k.evaluate("DZW.stan().cur")=='shire' and k.evaluate("DZW.stan().warstwy")>0,k.evaluate("DZW.stan()"));ok('bez błędów',not E,E);b.close()
