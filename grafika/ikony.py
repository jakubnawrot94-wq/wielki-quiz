"""Ikony aplikacji z rendera logo. python3 grafika/ikony.py <kolo.png 1024×1024 z logo.py>
Zapisuje: game/icon.png, app/build/icon.png i icon.ico (Windows), app-android/res (Android: zwykłe i „adaptive” z fioletowym tłem)."""
import sys,io,struct,pathlib
from PIL import Image,ImageFilter
import numpy as np
R=pathlib.Path(__file__).resolve().parent.parent;I=Image.open(sys.argv[1]).convert('RGBA');I=I.crop(I.getbbox())
def ramka(w,mar=.0):
    """koło na środku kwadratu, zmniejszone z zachowaniem przezroczystych brzegów i lekko wyostrzone"""
    d=round(w*(1-2*mar));a=np.asarray(I).astype(np.float32)/255;p=Image.fromarray((np.dstack([a[...,:3]*a[...,3:],a[...,3]])*255+.5).astype('uint8'),'RGBA').resize((d,d),Image.LANCZOS)
    if w<=64:p=p.filter(ImageFilter.UnsharpMask(.6,70,0))
    b=np.asarray(p).astype(np.float32);k=np.clip(b[...,:3]/np.maximum(b[...,3:],1)*255,0,255);p=Image.fromarray(np.dstack([k,b[...,3]]).astype('uint8'),'RGBA');o=Image.new('RGBA',(w,w));o.paste(p,((w-d)//2,)*2);return o
def png(im):b=io.BytesIO();im.save(b,'PNG',optimize=True);return b.getvalue()
for f in('game/icon.png','app/build/icon.png'):(R/f).write_bytes(png(ramka(512,.012)))
S=[16,20,24,32,40,48,64,96,128,256];D=[png(ramka(s,.0)) for s in S];h=struct.pack('<HHH',0,1,len(S));p=6+16*len(S)
for s,d in zip(S,D):h+=struct.pack('<BBBBHHII',s%256,s%256,0,0,1,32,len(d),p);p+=len(d)
(R/'app/build/icon.ico').write_bytes(h+b''.join(D))
A=R/'app-android/res'
for d,w in(('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)):(A/f'mipmap-{d}/ic_launcher.png').write_bytes(png(ramka(w,.02)))
# „adaptive”: z 432 px telefon pokazuje środkowe 288 px, przycięte do koła lub zaokrąglonego kwadratu
k=ramka(262);prz=Image.new('RGBA',(432,432));cien=Image.new('RGBA',(432,432));m=Image.new('RGBA',k.size,(12,2,34,255));m.putalpha(k.getchannel('A').point(lambda v:v*150//255));cien.paste(m,(85,93));prz.alpha_composite(cien.filter(ImageFilter.GaussianBlur(9)));prz.alpha_composite(k,(85,85));(A/'mipmap-xxxhdpi/ic_przod.png').write_bytes(png(prz))
y,x=np.mgrid[0:432,0:432];r=np.clip(np.hypot(x-190,y-170)/300,0,1)[...,None];c=[np.array(v,float) for v in((140,84,226),(91,42,168),(45,18,100))];t=np.where(r<.5,c[0]*(1-2*r)+c[1]*2*r,c[1]*(2-2*r)+c[2]*(2*r-1));Image.fromarray(t.astype('uint8')).save(A/'mipmap-xxxhdpi/ic_tlo.png',optimize=True)
print('ikony gotowe',(R/'game/icon.png').stat().st_size,(R/'app/build/icon.ico').stat().st_size)
