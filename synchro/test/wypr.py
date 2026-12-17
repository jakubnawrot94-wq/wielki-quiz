from sy1 import *
with sync_playwright() as p:
    b=tl.chrom(p);k=tl.komputer(b,18832,E=E,nm='wyp');k.evaluate("()=>{MEQ.forEach(L=>L.length=40)}");W=[]
    U="()=>{const s=JSON.parse(localStorage.getItem('wrme')||'null');return s?s.used.map(x=>x.length).reduce((a,b)=>a+b,0):0}"
    k.evaluate("meOpen()");k.wait_for_timeout(500)
    def klik(rx):return k.evaluate("rx=>{const b=[...document.querySelectorAll('button')].filter(x=>x.offsetParent&&new RegExp(rx,'i').test(x.textContent)).pop();if(b)b.click();return b?b.textContent.trim().slice(0,40):''}",rx)
    print(klik('^(Wyrusz|Rozpocznij|Zaczynam|Ruszaj|Nowa wyprawa|Kontynuuj|Wejdź|Start)'));k.wait_for_timeout(700)
    for wej in range(6):
        for _ in range(8):
            if k.evaluate("!!document.querySelector('#qov .qt')"):break
            a=klik('(Wyrusz|Rozpocznij|Ruszaj|Kontynuuj|Wejdź|Próbuj|Dalej|Shire|Graj)');k.wait_for_timeout(600)
        for j in range(2):
            W.append(k.inner_text('#qov .qt'))
            if j==0:k.evaluate("()=>{const o=[...document.querySelectorAll('#qov button.o')];const z=o.find(x=>MEQ.some(L=>L.some(q=>q[1]===x.dataset.o&&document.querySelector('#qov .qt').textContent.includes(q[0]))))||o[0];z.click()}");k.wait_for_timeout(500);k.evaluate("()=>{const n=[...document.querySelectorAll('#qov .qa button,#nx')].find(x=>/Dalej/.test(x.textContent));n&&n.click()}");k.wait_for_timeout(900)
        u=k.evaluate(U);k.reload();k.wait_for_timeout(900);k.evaluate("()=>{MEQ.forEach(L=>L.length=40)}");k.evaluate("meOpen()");k.wait_for_timeout(500)
    print(len(W),'pytań, różnych',len(set(W)),'zapisanych',u,E);ok('Wyprawa: po wyjściu w trakcie pytania nic nie wraca',len(set(W))==len(W)==u,W);b.close()
