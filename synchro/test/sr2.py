from sy1 import *
from srodek import gra
from PIL import Image
PO=[38,44,50,56,62,5,8]
def zdj(b,G0,tlt,tel=0):
    tl.G=G0;k=tl.telefon(b,18832,E=E,nm='t') if tel else tl.komputer(b,18832,E=E,nm='k')
    if not tel:k.set_viewport_size(dict(width=1600,height=900));k.evaluate("setTbl('kosmos')")
    gra(k);k.evaluate("t=>setTilt(t,1)",tlt);k.wait_for_timeout(1100);R=[]
    for i in PO:
        k.evaluate("i=>{G.p[0].pos=i;G.p[0].w=2;G.p[1].pos=(i+9)%N.length;document.querySelectorAll('.pw').forEach(x=>x.style.transition='none');board()}",i);k.wait_for_timeout(150);r=k.evaluate("()=>{const r=document.getElementById('pw0').getBoundingClientRect();return [r.left,r.top]}");w=24 if tel else 42
        k.screenshot(path='/tmp/q.png',clip=dict(x=r[0]-w,y=r[1]-w,width=2*w,height=2*w));R.append(Image.open('/tmp/q.png').convert('RGB').resize((200,200),Image.LANCZOS))
    k.context.close();return R
with sync_playwright() as p:
    b=tl.chrom(p);W=Image.new('RGB',(len(PO)*204,6*204+30),'#fff');y=0
    for t,tel in((0,0),(38,0),(20,1)):
        for g in('/tmp/lt/st3/','/home/claude/wielki-quiz/game/'):
            for j,im in enumerate(zdj(b,g,t,tel)):W.paste(im,(j*204,y))
            y+=204
        y+=15
    W.save('/tmp/sr.png');print(E);b.close()
