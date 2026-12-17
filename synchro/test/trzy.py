import tl,json
from PIL import Image
from playwright.sync_api import sync_playwright
def ok(t,w,*x):print('OK  ' if w else 'ŹLE ',t,*([] if w else x))
M="()=>[...document.querySelectorAll('#setup .mdr.trzy button')].map(b=>{const r=b.getBoundingClientRect();return[b.textContent.trim().slice(0,16),Math.round(r.width*10)/10,Math.round(r.height*10)/10,Math.round(r.top)]})"
with sync_playwright() as p:
    b=tl.chrom(p);E=[];P=[]
    for n,w,h in(('k',1366,700),('k2',1920,1080),('k3',1000,640)):
        k=tl.komputer(b,18832,w,h,E=E,nm=n);k.evaluate("setTbl('%s')"%('plaza' if n=='k' else 'night' if n=='k2' else 'shire'));k.wait_for_timeout(1300);k.screenshot(path=f'/tmp/s_{n}.png');m=k.evaluate(M);ok(f'{w}x{h}: trzy równe przyciski',len(m)==3 and len({(x[1],x[2],x[3]) for x in m})==1,m)
        ok('panel mieści się na ekranie',k.evaluate("document.getElementById('startrow').getBoundingClientRect().bottom<=innerHeight+1"),k.evaluate("document.getElementById('startrow').getBoundingClientRect().bottom"))
    k.evaluate("()=>{localStorage.setItem('wrme',JSON.stringify({v:1,st:3,lv:2,stars:[3,2,1],ok:16,tot:21,used:[[1,2],[3],[],[],[],[]],t0:1}));localStorage.setItem('wrmebest',JSON.stringify({stars:9,done:false,ok:30,tot:40,t:5}))}")
    k.evaluate("document.getElementById('set').click()");k.wait_for_timeout(400);ok('Ustawienia: wiersz kopiowania postępu wyprawy',k.evaluate("!!document.getElementById('wpk')"));k.evaluate("window.__t='';navigator.clipboard.writeText=async t=>{window.__t=t}");k.evaluate("document.getElementById('wpk').click()");k.wait_for_timeout(200);open('/tmp/wp1.txt','w').write(k.evaluate("__t"));k.evaluate("document.getElementById('wpk').scrollIntoView()");k.screenshot(path='/tmp/s_u.png')
    for n,w,h in(('t1',360,740),('t2',412,915),('t3',320,600)):
        t=tl.telefon(b,18832,w,h,E=E,nm=n);t.wait_for_timeout(900);t.screenshot(path=f'/tmp/s_{n}.png');m=t.evaluate(M);ok(f'telefon {w}: trzy równe przyciski',len({(x[1],x[2],x[3]) for x in m})==1,m);ok('nic nie wystaje',t.evaluate("document.documentElement.scrollWidth<=innerWidth&&[...document.querySelectorAll('.mdr.trzy button')].every(b=>b.scrollWidth<=b.clientWidth+1)"))
        ok('bez wyprawy: nie ma wiersza w Ustawieniach',t.evaluate("()=>{document.getElementById('set').click();const r=!document.getElementById('wpk');document.getElementById('setp').remove();return r}"))
    t.evaluate("[...document.querySelectorAll('.mdr.trzy button')][2].click()");t.wait_for_timeout(600);t.screenshot(path='/tmp/s_o.png');ok('przycisk otwiera „Gra online”',t.evaluate("!!document.getElementById('oc')"));ok('liczba pytań 13200',k.evaluate("document.getElementById('qn').textContent")=='13200',k.evaluate("document.getElementById('qn').textContent"));ok('wyprawy nie ma',t.evaluate("typeof meOpen=='undefined'&&typeof MEQ=='undefined'"));ok('stoły ze Śródziemia są: '+str(k.evaluate("Object.keys(TNAMES).filter(x=>'shire rivendell bree lorien moria mordor rohan gondor ithilien przystanie isengard helmowy puszcza emynmuil bagna'.split(' ').includes(x)).length")),k.evaluate("!!TNAMES.mordor&&!!TNAMES.shire"));print(E);b.close()
W=Image.new('RGB',(1366*2+10,700*2+10));W.paste(Image.open('/tmp/s_k.png').convert('RGB'),(0,0));W.paste(Image.open('/tmp/s_k2.png').convert('RGB').resize((1244,700)),(1376,0));W.paste(Image.open('/tmp/s_k3.png').convert('RGB'),(0,710));W.paste(Image.open('/tmp/s_u.png').convert('RGB'),(1376,710));W.save('/tmp/s1.png')
W=Image.new('RGB',(4*420,920),'#555');x=0
for n in('t1','t2','t3','o'):i=Image.open(f'/tmp/s_{n}.png').convert('RGB');i=i.resize((i.width//2,i.height//2));W.paste(i,(x,0));x+=420
W.save('/tmp/s2.png')
