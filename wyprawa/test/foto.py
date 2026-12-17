from wt import *
from PIL import Image
with sync_playwright() as p:
    b=chrom(p);k=komputer(b,cz=2500);k.screenshot(path='/tmp/a1.png');k.click('#go');k.wait_for_timeout(1500);k.screenshot(path='/tmp/a2.png');odp(k);k.wait_for_timeout(500);k.screenshot(path='/tmp/a3.png');k.click('#bust');k.wait_for_timeout(500);k.screenshot(path='/tmp/a4.png')
    t=telefon(b,cz=2500);t.screenshot(path='/tmp/b1.png');t.evaluate("document.getElementById('go').click()");t.wait_for_timeout(1500);t.screenshot(path='/tmp/b2.png');odp(t,False);t.wait_for_timeout(500);t.screenshot(path='/tmp/b3.png');t.evaluate("document.getElementById('bust').click()");t.wait_for_timeout(500);t.screenshot(path='/tmp/b4.png')
    print(E);b.close()
W=Image.new('RGB',(2*1366+10,1410));[W.paste(Image.open(f'/tmp/a{i+1}.png').convert('RGB'),((i%2)*1376,(i//2)*710)) for i in range(4)];W.save('/tmp/a.png')
W=Image.new('RGB',(4*550,1110));[W.paste(Image.open(f'/tmp/b{i+1}.png').convert('RGB').resize((540,1110)),(i*550,0)) for i in range(4)];W.save('/tmp/b.png')
