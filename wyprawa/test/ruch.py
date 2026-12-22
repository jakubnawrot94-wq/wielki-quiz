# czy na telefonie obraz żyje: na mapie i w trakcie pytania (porównanie dwóch klatek, z zatrzymaną kamerą)
from wt import *
from PIL import Image,ImageChops
import io
def roz(t,kadr):
    a=[]
    for i in range(2):a.append(Image.open(io.BytesIO(t.screenshot(clip=kadr))).convert('L'));t.wait_for_timeout(1400)
    d=ImageChops.difference(*a);h=d.histogram();return round(100*sum(h[2:])/sum(h),1)
with sync_playwright() as p:
    b=chrom(p);t=telefon(b,390,844,cz=3000);r=roz(t,dict(x=0,y=70,width=390,height=360));ok(f'mapa żyje ({r}% pikseli)',r>1)
    for i,k in enumerate(t.evaluate("WYP.MES.map(m=>m.k)")):
        t.evaluate(f"WYP.skacz({i})");t.wait_for_timeout(200);wejdz(t);t.add_style_tag(content='#kamera{transition:none!important}#dryf{animation:none!important}');t.wait_for_selector('#qov .qc');t.wait_for_timeout(1800);r=roz(t,dict(x=0,y=110,width=390,height=230));ok(f'{k}: obraz rusza się w trakcie pytania ({r}% pikseli)',r>4);t.evaluate("document.getElementById('wroc').click()")
    ok('bez błędów',not E,E);b.close()
