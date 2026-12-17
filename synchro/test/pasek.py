from sy1 import *
R="""()=>{const r=q=>{const e=[...document.querySelectorAll(q)].find(x=>x.offsetParent);if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.right),Math.round(b.height)]};const b=[...document.querySelectorAll('#nb .b')].map(x=>Math.round(x.getBoundingClientRect().width));return {panel:r('#startrow'),tryb:r('.mdr'),czasEt:r('.rczas h3'),czas:r('.rczas .seg'),osobEt:r('#setup .rz h3'),osob:r('#nb'),guziki:b,onl:r('#omode .otm'),onlSeg:r('#omode .otm .seg'),przew:document.documentElement.scrollHeight-innerHeight}}"""
with sync_playwright() as p:
    b=tl.chrom(p)
    for w,h,m in((1920,950,'auto'),(1366,700,'plaza'),(1100,760,'retro'),(820,1000,'night')):
        k=tl.komputer(b,18832,E=E,nm='kom');k.set_viewport_size(dict(width=w,height=h));k.evaluate("m=>setTbl(m)",m);k.evaluate("dispatchEvent(new Event('resize'))");k.wait_for_timeout(700);print(w,m,k.evaluate(R));k.screenshot(path=f'/tmp/p{w}.png')
        if w==1366:
            k.evaluate("lobby()");k.wait_for_timeout(700);print('online',k.evaluate(R));k.screenshot(path='/tmp/ponl.png')
        k.context.close()
    t=tl.telefon(b,18832,E=E,nm='tel');t.wait_for_timeout(500);print('telefon',t.evaluate(R));t.screenshot(path='/tmp/ptel.png');print(E);b.close()
from PIL import Image
A=[Image.open(f'/tmp/{n}.png').convert('RGB') for n in('p1920','p1366','ponl','p1100','p820','ptel')];H=620;A=[a.resize((a.width*H//a.height,H)) for a in A]
W=Image.new('RGB',(max(sum(a.width+8 for a in A[:2]),sum(a.width+8 for a in A[2:])),H*2+8),'#222');x=0
for i,a in enumerate(A):
    if i==2:x=0
    W.paste(a,(x,0 if i<2 else H+8));x+=a.width+8
W.save('/tmp/pasek.png')
